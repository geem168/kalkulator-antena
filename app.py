from pathlib import Path
import re
from flask import Flask, render_template, request, redirect, url_for, jsonify

app = Flask(__name__)
STATIC_ROOT = Path(app.root_path) / "static"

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

    if w_m <= 0:
        raise ValueError("Wf harus lebih besar dari 0.")

    eps_eff = (er + 1) / 2 + (er - 1) / 2 * (1 / ((1 + 12 * (h_m / w_m)) ** 0.5))
    lambda_g_m = C0 / (f_hz * (eps_eff ** 0.5))

    a_m = (2 * C0) / (3 * f_hz * (er ** 0.5))
    wg_m = a_m + (6 * h_m)
    ht_m = ((3 ** 0.5) / 2) * a_m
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
        "wf": 3.0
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
            freq = form["freq"]
            er = form["er"]
            h = form["h"]
            wf = form["wf"]

        if freq in FREQ_OPTIONS_GHZ:
            try:
                hasil = calc(freq, er, h, wf)
            except ValueError:
                hasil = None
            else:
                form.update({"freq": freq, "er": er, "h": h, "wf": wf})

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

    return jsonify({
        "ok": True,
        "hasil": hasil,
    })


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
    title = f"{source.upper()} {'Return Loss' if kind_norm=='return_loss' else 'VSWR'}"
    return jsonify({
        "ok": True,
        "series": series,
        "xLabel": "GHz",
        "yLabel": y_label,
        "title": title,
    })
if __name__ == "__main__":
    app.run(debug=True)
