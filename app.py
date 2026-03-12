import functools
import io
from pathlib import Path

import matplotlib
from flask import Flask, Response, jsonify, redirect, render_template, request, url_for

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.figure import Figure

app = Flask(__name__)
STATIC_ROOT = Path(app.root_path) / "static"
AWR_ROOT = Path(app.root_path) / "awr"

C0 = 3e8  # m/s
FREQ_OPTIONS_GHZ = [1.8, 2.2, 2.3, 2.4, 3.3]  # sesuai PDF


def calc(f_ghz: float, er: float, h_mm: float, wf_mm: float = 3.0):
    """
    Rumus (sesuai spesifikasi):
    - a = (2*c) / (3*f*sqrt(er))
    - wg = a + 6h
    - Lg = Ht + 6h
    - ht = (sqrt(3)/2) * a
    - lambda0 = c / f
    - eff = (er+1)/2 + (er-1)/2 * ( 1 / sqrt(1 + 12h/Wf) )
    - lambda_g = c / (f * sqrt(eff))
    - lf = lambda_g / 2

    Catatan:
    - Input f_ghz dalam GHz
    - h_mm dan Wf (wf_mm) dalam mm
    """
    f_hz = f_ghz * 1e9
    h_m = h_mm / 1000.0
    w_m = wf_mm / 1000.0  # Wf (lebar microstrip) dalam mm

    if er <= 0:
        raise ValueError("Konstanta dielektrik harus lebih besar dari 0.")
    if h_m <= 0:
        raise ValueError("Tebal substrat harus lebih besar dari 0.")
    if w_m <= 0:
        raise ValueError("Wf harus lebih besar dari 0.")

    eps_eff = (er + 1) / 2 + (er - 1) / 2 * (1 / ((1 + 12 * (h_m / w_m)) ** 0.5))
    lambda_g_m = C0 / (f_hz * (eps_eff**0.5))

    a_m = (2 * C0) / (3 * f_hz * (er**0.5))
    wg_m = a_m + (6 * h_m)
    ht_m = ((3**0.5) / 2) * a_m
    lg_m = ht_m + (6 * h_m)
    lf_m = lambda_g_m / 2

    return {
        "wf": wf_mm,
        "lf_mm": lf_m * 1000,
        "a_mm": a_m * 1000,
        "wg_mm": wg_m * 1000,
        "lg_mm": lg_m * 1000,
        "ht_mm": ht_m * 1000,
    }


def get_default_form():
    return {
        "freq": 2.4,
        "substrat": "FR-4",
        "h": 1.6,
        "er": 4.4,
        "z0": "50 Ohm",
        "wf": 3.0,
    }


@app.route("/", methods=["GET", "POST"])
def landing():
    if request.method == "POST":
        return redirect(url_for("calculator"))
    return render_template("landing.html")


@app.route("/calculator", methods=["GET", "POST"])
def calculator():
    form = get_default_form()
    hasil = None

    if request.method == "POST":
        try:
            freq = float(request.form.get("freq", form["freq"]))
            er = float(request.form.get("er", form["er"]))
            h = float(request.form.get("h", form["h"]))
            wf = float(request.form.get("wf", form["wf"]))
        except (TypeError, ValueError):
            freq = float(form["freq"])
            er = float(form["er"])
            h = float(form["h"])
            wf = float(form["wf"])

        if freq in FREQ_OPTIONS_GHZ:
            try:
                hasil = calc(float(freq), float(er), float(h), float(wf))
            except ValueError:
                hasil = None
            else:
                form.update(
                    {
                        "freq": float(freq),
                        "er": float(er),
                        "h": float(h),
                        "wf": float(wf),
                    }
                )

    return render_template(
        "index.html",
        freq_options=FREQ_OPTIONS_GHZ,
        form=form,
        hasil=hasil,
    )


@app.route("/api/calculator", methods=["POST"])
def calculator_api():
    form = get_default_form()
    try:
        freq = float(request.form.get("freq", form["freq"]))
        er = float(request.form.get("er", form["er"]))
        h = float(request.form.get("h", form["h"]))
        wf = float(request.form.get("wf", form["wf"]))
    except (TypeError, ValueError):
        return jsonify({"ok": False, "message": "Input tidak valid."}), 400

    if freq not in FREQ_OPTIONS_GHZ:
        return jsonify({"ok": False, "message": "Frekuensi tidak tersedia."}), 400

    try:
        hasil = calc(freq, er, h, wf)
    except ValueError as exc:
        return jsonify({"ok": False, "message": str(exc)}), 400

    return jsonify(
        {
            "ok": True,
            "hasil": hasil,
        }
    )


# -------- Graph data API (from text files) --------


def _freq_folder(tool, freq):
    if tool == "awr":
        return str(freq).replace(".", ",")
    # CST uses comma only for 3.3
    return "3,3" if abs(freq - 3.3) < 1e-9 else str(freq)


def _graph_file(tool, freq, kind):
    base = STATIC_ROOT / "File Grafik" / ("AWR" if tool == "awr" else "CST")
    folder = _freq_folder(tool, freq)
    dirp = base / folder
    if not dirp.exists():
        return None
    if kind == "return_loss":
        candidates = ["RETURN LOSS.txt", "RETRUN LOSS.txt", "RL.txt"]
    elif kind == "vswr":
        candidates = ["VSWR.txt"]
    else:
        return None
    for name in candidates:
        p = dirp / name
        if p.exists():
            return p
    return None


def _parse_graph_file(path):
    raw = path.read_text(encoding="utf-8", errors="ignore").splitlines()
    data = []
    for i, line in enumerate(raw):
        line = line.strip()
        if not line:
            continue
        if i == 0:
            # header
            continue
        # skip separator rows
        if set(line) <= set("- "):
            continue
        if "\t" in line:
            parts = line.split("\t")
        else:
            parts = line.split()
        if len(parts) < 2:
            continue
        try:
            x = float(parts[0].replace(",", "."))
            y = float(parts[1].replace(",", "."))
        except ValueError:
            continue
        data.append([x, y])
    return data


def _awr_gain_file(freq):
    folder = _freq_folder("awr", freq)
    dirp = AWR_ROOT / folder
    if not dirp.exists():
        return None
    candidates = [
        "Data Gain.txt",
        "DATA GAIN.txt",
        "POLA RADIASI DAN GAIN.txt",
    ]
    for name in candidates:
        p = dirp / name
        if p.exists():
            return p
    return None


def _cst_polar_file(freq):
    folder = _freq_folder("cst", freq)
    dirp = STATIC_ROOT / "File Grafik" / "CST" / folder
    if not dirp.exists():
        return None
    candidates = [
        "POLA RADIASI DAN GAIN.txt",
        "POLA RADIASI.txt",
    ]
    for name in candidates:
        path = dirp / name
        if path.exists():
            return path
    return None


def _parse_gain_file(path):
    frame = pd.read_csv(
        path,
        sep=r"\s+|\t+",
        engine="python",
        skiprows=1,
        header=None,
        usecols=[0, 1],
        names=["angle_deg", "gain_db"],
        dtype=str,
    )
    frame["angle_deg"] = pd.to_numeric(
        frame["angle_deg"].str.replace(",", ".", regex=False), errors="coerce"
    )
    frame["gain_db"] = pd.to_numeric(
        frame["gain_db"].str.replace(",", ".", regex=False), errors="coerce"
    )
    frame = frame.dropna(subset=["angle_deg", "gain_db"]).sort_values("angle_deg")
    return frame


@functools.lru_cache(maxsize=10)
def _cst_polar_payload(freq):
    file_path = _cst_polar_file(freq)
    if not file_path:
        return None, "Data CST tidak ditemukan.", 404

    data_phi90_theta = []
    data_phi90_gain = []
    data_phi270_theta = []
    data_phi270_gain = []

    with file_path.open("r", encoding="utf-8", errors="ignore") as file:
        lines = file.readlines()

    for i, line in enumerate(lines):
        if i < 2:
            continue
        parts = line.split()
        if len(parts) < 3:
            continue
        try:
            theta = float(parts[0])
            phi = float(parts[1])
            gain = float(parts[2])
        except ValueError:
            continue
        if abs(phi - 90.0) < 1.0:
            data_phi90_theta.append(theta)
            data_phi90_gain.append(gain)
        elif abs(phi - 270.0) < 1.0:
            data_phi270_theta.append(theta)
            data_phi270_gain.append(gain)

    combined_angles = []
    combined_gains = []

    phi90_sorted = sorted(
        zip(data_phi90_theta, data_phi90_gain), key=lambda item: item[0], reverse=True
    )
    for theta, gain in phi90_sorted:
        combined_angles.append(360.0 - theta)
        combined_gains.append(gain)

    phi270_sorted = sorted(
        zip(data_phi270_theta, data_phi270_gain), key=lambda item: item[0]
    )
    for theta, gain in phi270_sorted:
        combined_angles.append(theta)
        combined_gains.append(gain)

    if not combined_angles:
        return None, "Format data CST tidak valid.", 422

    angles_deg = np.array(combined_angles, dtype=float)
    gains_db = np.array(combined_gains, dtype=float)
    max_idx = int(np.argmax(gains_db))
    max_gain = float(gains_db[max_idx])
    max_angle = float(angles_deg[max_idx])
    main_lobe_dir = max_angle if max_angle <= 180 else max_angle - 360
    threshold = max_gain - 3.0
    width = float(np.sum(gains_db >= threshold))
    marker_mask = [bool((round(float(a)) % 10) == 0) for a in angles_deg]

    # Dynamic radial scale: floor to nearest multiple of 5 below the data minimum
    data_min = float(np.min(gains_db))
    radial_min = max(float(np.floor(data_min / 5.0) * 5.0), -40.0)
    radial_max = max(5.0, float(np.ceil(max_gain / 5.0) * 5.0))

    # Compute side lobe level from phi=90 cut (back lobe vs main lobe)
    side_lobe_level = None
    if data_phi90_theta:
        phi90_pairs = sorted(zip(data_phi90_theta, data_phi90_gain))
        phi90_gains_arr = np.array([g for _, g in phi90_pairs])
        if len(phi90_gains_arr) > 5:
            null_idx = int(np.argmin(phi90_gains_arr))
            if 0 < null_idx < len(phi90_gains_arr) - 1:
                back_lobe_max = float(np.max(phi90_gains_arr[null_idx:]))
                side_lobe_level = round(back_lobe_max - max_gain, 1)

    payload = {
        "ok": True,
        "legend": f"Farfield CST ({freq:g} GHz)",
        "points": [[float(a), float(g)] for a, g in zip(angles_deg, gains_db)],
        "markerPoints": [
            [float(angles_deg[i]), float(gains_db[i])]
            for i, ok in enumerate(marker_mask)
            if ok
        ],
        "radialMin": radial_min,
        "radialMax": radial_max,
        "radialDtick": 5,
        "title": f"Pola Radiasi CST ({freq:g} GHz)",
        "stats": {
            "mainLobeMag": max_gain,
            "mainLobeDir": float(main_lobe_dir),
            "angleWidth3db": width,
            "sideLobe": side_lobe_level,
        },
    }
    return payload, None, 200


@app.route("/api/awr-polar-data", methods=["GET"])
def awr_polar_data():
    freq_s = request.args.get("freq", "2.4")
    try:
        freq = float(freq_s)
    except ValueError:
        return jsonify({"ok": False, "message": "Frekuensi tidak valid."}), 400

    path = _awr_gain_file(freq)
    if not path:
        return jsonify(
            {"ok": False, "message": "Data Gain tidak ditemukan di /awr."}
        ), 404

    frame = _parse_gain_file(path)
    if frame.empty:
        return jsonify(
            {"ok": False, "message": "Isi Data Gain kosong atau tidak valid."}
        ), 422

    angles_deg = frame["angle_deg"].to_numpy(dtype=float)
    gains_db = frame["gain_db"].to_numpy(dtype=float)
    radial_min = -15.0
    radial_max_data = float(np.nanmax(gains_db))
    radial_max = max(10.0, float(np.ceil(radial_max_data / 5.0) * 5.0))
    marker_mask = [bool((round(float(a)) % 10) == 0) for a in angles_deg]

    points = [[float(a), float(g)] for a, g in zip(angles_deg, gains_db)]
    marker_points = [
        [float(angles_deg[i]), float(gains_db[i])]
        for i, ok in enumerate(marker_mask)
        if ok
    ]

    return jsonify(
        {
            "ok": True,
            "legend": "DB(|PPC_TPwr(0,1)|)[*] Rancangan",
            "points": points,
            "markerPoints": marker_points,
            "radialMin": radial_min,
            "radialMax": radial_max,
            "radialDtick": 5,
            "title": f"Pola Radiasi AWR ({freq:g} GHz)",
        }
    )


@app.route("/api/awr-polar-plot", methods=["GET"])
def awr_polar_plot():
    freq_s = request.args.get("freq", "2.4")
    try:
        freq = float(freq_s)
    except ValueError:
        return jsonify({"ok": False, "message": "Frekuensi tidak valid."}), 400

    path = _awr_gain_file(freq)
    if not path:
        return jsonify(
            {"ok": False, "message": "Data Gain tidak ditemukan di /awr."}
        ), 404

    frame = _parse_gain_file(path)
    if frame.empty:
        return jsonify(
            {"ok": False, "message": "Isi Data Gain kosong atau tidak valid."}
        ), 422

    angles_deg = frame["angle_deg"].to_numpy(dtype=float)
    gains_db = frame["gain_db"].to_numpy(dtype=float)
    angles_rad = np.deg2rad(angles_deg)

    radial_min = -15.0
    radial_max_data = float(np.nanmax(gains_db))
    radial_max = max(10.0, float(np.ceil(radial_max_data / 5.0) * 5.0))
    radial_ticks = np.arange(radial_min, radial_max + 0.1, 5.0)
    marker_mask = (np.rint(angles_deg).astype(int) % 10) == 0

    fig = Figure(figsize=(6.2, 6.2), dpi=120)
    ax = fig.add_subplot(111, projection="polar")
    ax.set_theta_zero_location("N")
    ax.set_theta_direction(-1)
    ax.set_rlim(radial_min, radial_max)
    ax.set_yticks(radial_ticks)
    ax.set_yticklabels([f"{int(v)}" for v in radial_ticks])
    ax.set_rlabel_position(135)
    ax.set_facecolor("#f7fbff")
    fig.patch.set_facecolor("#ffffff")

    ax.xaxis.grid(True, color=(0.20, 0.55, 1.00, 0.35), linewidth=0.9)
    ax.yaxis.grid(True, color=(0.00, 0.70, 0.75, 0.30), linewidth=0.9)

    ax.plot(
        angles_rad,
        gains_db,
        color="blue",
        linewidth=2.0,
        linestyle="-",
        label="DB(|PPC_TPwr(0,1)|)[*] Rancangan",
    )
    ax.plot(
        angles_rad[marker_mask],
        gains_db[marker_mask],
        linestyle="None",
        marker="^",
        markersize=5,
        markerfacecolor="blue",
        markeredgecolor="blue",
    )
    ax.legend(
        loc="lower center", bbox_to_anchor=(0.5, -0.16), frameon=False, fontsize=9
    )
    ax.tick_params(colors="#0d3b66")
    ax.spines["polar"].set_color("#4db6ac")
    ax.set_title(f"Pola Radiasi AWR ({freq:g} GHz)", color="#0d3b66", pad=18)

    buf = io.BytesIO()
    fig.savefig(buf, format="svg", bbox_inches="tight")
    svg = buf.getvalue().decode("utf-8")

    return Response(
        svg,
        mimetype="image/svg+xml",
        headers={"Cache-Control": "no-store, max-age=0"},
    )


@app.route("/api/cst-polar-data", methods=["GET"])
def cst_polar_data():
    freq_s = request.args.get("freq", "2.4")
    try:
        freq = float(freq_s)
    except ValueError:
        return jsonify({"ok": False, "message": "Frekuensi tidak valid."}), 400

    payload, err_msg, status_code = _cst_polar_payload(freq)
    if err_msg:
        return jsonify({"ok": False, "message": err_msg}), status_code
    return jsonify(payload)


@functools.lru_cache(maxsize=10)
def _generate_cst_svg(freq):
    payload, err_msg, status_code = _cst_polar_payload(freq)
    if err_msg or payload is None:
        return None, err_msg, status_code

    points = payload["points"]
    stats = payload["stats"]
    angles_deg = np.array([point[0] for point in points], dtype=float)
    gains = np.array([point[1] for point in points], dtype=float)
    angles_rad = np.deg2rad(angles_deg)
    r_min = float(payload["radialMin"])
    r_max = float(payload["radialMax"])
    gains_clipped = np.clip(gains, r_min, None)
    dir_deg = float(stats["mainLobeDir"])
    max_gain = float(stats["mainLobeMag"])
    width = float(stats["angleWidth3db"])
    r_dtick = float(payload.get("radialDtick", 5))
    side_lobe = stats.get("sideLobe")

    fig = Figure(figsize=(6.5, 3.8), dpi=80)

    side_lobe_str = f"{side_lobe:.1f} dB" if side_lobe is not None else "N/A"
    txt = (
        f"Frequency         = {freq} GHz\n"
        f"Main lobe mag.    = {max_gain:.2f} dBi\n"
        f"Main lobe dir.    = {abs(dir_deg):.1f} deg.\n"
        f"Ang. width (3 dB) = {width:.1f} deg.\n"
        f"Side lobe level   = {side_lobe_str}"
    )
    fig.text(0.68, 0.15, txt, fontsize=9, family="monospace", va="bottom")

    ax = fig.add_axes([0.15, 0.1, 0.5, 0.8], projection="polar")
    ax.set_theta_zero_location("N")
    ax.set_theta_direction(-1)
    ax.set_title("Farfield Gain Abs (Phi=90)", pad=20, fontsize=10)

    ax.set_ylim(r_min, r_max)
    ax.set_yticks(np.arange(r_min, r_max + 0.1, r_dtick))
    ax.set_yticklabels([f"{int(v)}" for v in np.arange(r_min, r_max + 0.1, r_dtick)])
    ax.set_rlabel_position(0)

    ax.set_xticks(np.deg2rad([0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330]))
    ax.set_xticklabels(
        ["0", "30", "60", "90", "120", "150", "180", "150", "120", "90", "60", "30"]
    )

    ax.plot(
        angles_rad,
        gains_clipped,
        color="red",
        linewidth=1.5,
        label=f"farfield (f={freq}) [1]",
    )
    ml_rad = np.deg2rad(dir_deg if dir_deg >= 0 else 360 + dir_deg)
    ax.plot([ml_rad, ml_rad], [r_min, r_max], color="blue", linewidth=1.5)

    ax.legend(
        loc="upper right",
        bbox_to_anchor=(1.75, 1.15),
        frameon=False,
        labelcolor="red",
        fontsize=10,
    )

    fig.text(0.12, 0.82, "Phi= 90", fontsize=9)
    fig.text(0.53, 0.82, "Phi=270", fontsize=9)
    fig.text(0.4, 0.02, "Theta / Degree vs. dBi", ha="center", fontsize=9)

    buf = io.BytesIO()
    fig.savefig(buf, format="svg", bbox_inches="tight", transparent=True)

    # Very important: clear the figure explicitly to prevent memory leaks over time
    # even though we are caching it
    fig.clf()
    plt.close(fig) if "plt" in globals() else None

    return buf.getvalue().decode("utf-8"), None, 200


@app.route("/api/cst-polar-plot", methods=["GET"])
def cst_polar_plot():
    freq_s = request.args.get("freq", "2.4")
    try:
        freq = float(freq_s)
    except ValueError:
        return jsonify({"ok": False, "message": "Frekuensi tidak valid."}), 400

    svg_data, err_msg, status_code = _generate_cst_svg(freq)

    if err_msg:
        return jsonify({"ok": False, "message": err_msg}), status_code

    return Response(
        svg_data,
        mimetype="image/svg+xml",
        headers={"Cache-Control": "public, max-age=86400"},
    )


@app.route("/api/graph-data", methods=["GET"])
def graph_data():
    source = (request.args.get("source", "cst") or "").lower()
    kind = (request.args.get("kind", "rl") or "").lower()
    freq_s = request.args.get("freq", "2.4")
    try:
        freq = float(freq_s)
    except ValueError:
        return jsonify({"ok": False, "message": "Frekuensi tidak valid."}), 400
    if source not in ("awr", "cst"):
        return jsonify({"ok": False, "message": "Sumber harus awr/cst."}), 400
    kind_map = {"rl": "return_loss", "return_loss": "return_loss", "vswr": "vswr"}
    kind_norm = kind_map.get(kind)
    if not kind_norm:
        return jsonify({"ok": False, "message": "Jenis grafik tidak valid."}), 400

    p = _graph_file(source, freq, kind_norm)
    if not p:
        return jsonify({"ok": False, "message": "Data tidak ditemukan."}), 404
    series = _parse_graph_file(p)

    y_label = "dB" if kind_norm == "return_loss" else "VSWR"
    title = (
        f"{source.upper()} {'Return Loss' if kind_norm == 'return_loss' else 'VSWR'}"
    )
    return jsonify(
        {
            "ok": True,
            "series": series,
            "xLabel": "GHz",
            "yLabel": y_label,
            "title": title,
        }
    )


if __name__ == "__main__":
    app.run(debug=True)
