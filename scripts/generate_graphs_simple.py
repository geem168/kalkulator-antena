#!/usr/bin/env python3
"""
Generate graphs from CST and AWR data files in static/img/
"""
import re
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA_ROOT = ROOT / "static" / "img"
OUTPUT_ROOT = ROOT / "static" / "img" / "grafik"

# Regex to extract float values
FLOAT_RE = re.compile(r"[-+]?(?:\d*\.\d+|\d+)(?:[eE][-+]?\d+)?")

def parse_data_file(filepath: Path, source: str, filename_stem: str) -> tuple[list[float], list[float]] | None:
    """
    Parse a .txt file and extract X, Y columns.
    Handles different file formats based on content.
    Returns (x_values, y_values) or None if parsing fails.
    """
    try:
        lines = filepath.read_text(encoding="utf-8", errors="ignore").splitlines()
    except Exception as e:
        print(f"Error reading {filepath.name}: {e}")
        return None

    filename_lower = filename_stem.lower()
    
    # For POLA RADIASI DAN GAIN files - check if it's CST format (multi-column with header)
    is_cst_pola_gain = "pola radiasi dan gain" in filename_lower
    
    if is_cst_pola_gain and source.upper() == "CST":
        # CST POLA RADIASI DAN GAIN format: multi-column with dashes header
        rows = []
        skip_header = True
        
        for line in lines:
            if not line.strip():
                continue
            
            # Skip header (dashes line)
            if skip_header:
                if line.startswith('-'):
                    skip_header = False
                continue
            
            # Extract all floating point numbers
            nums = FLOAT_RE.findall(line)
            if len(nums) >= 3:
                # CST format: Theta, Phi, Abs(Gain), ...
                # We want: X=Theta (col 0), Y=Abs(Gain) (col 2)
                try:
                    x = float(nums[0])  # Theta angle
                    y = float(nums[2])  # Abs(Gain) in dBi
                    rows.append([x, y])
                except ValueError:
                    continue
    else:
        # Simple 2-column format (Angle vs Value) for other files
        rows = []
        for line in lines:
            if not re.search(r"\d", line):
                continue
            nums = FLOAT_RE.findall(line)
            if len(nums) < 2:
                continue
            try:
                rows.append([float(n) for n in nums])
            except ValueError:
                continue

    if not rows:
        print(f"No data rows found in {filepath.name}")
        return None

    # Extract X and Y
    x_vals = [row[0] for row in rows]
    y_vals = [row[1] for row in rows]
    
    # For AWR POLA RADIASI DAN GAIN (linear values), convert to dB
    if source.upper() == "AWR" and "pola radiasi dan gain" in filename_lower:
        # Convert linear to dB: dB = 20*log10(x)
        y_vals = [20 * np.log10(max(float(v), 1e-10)) for v in y_vals]
    
    return x_vals, y_vals


def generate_graph(x_vals, y_vals, title: str, xlabel: str, ylabel: str, output_path: Path, freq_ghz=None, marker_style="vertical"):
    """
    Generate and save a single graph with frequency marker.
    
    marker_style options:
      - 'vertical': Red dot only (for plot)
      - 'annotation': Dot + text label with arrow
      - 'dot': Just a red dot
      - 'box': Shaded box around frequency region
    """
    fig, ax = plt.subplots(figsize=(10, 6), dpi=100)
    
    # Main plot
    ax.plot(x_vals, y_vals, color="#1f7a8c", linewidth=2.5, marker="o", markersize=4, alpha=0.8, label="Data")
    ax.grid(True, alpha=0.3, linestyle="--", linewidth=0.6)
    ax.set_xlabel(xlabel, fontsize=11, fontweight="bold")
    ax.set_ylabel(ylabel, fontsize=11, fontweight="bold")
    ax.set_title(title, fontsize=13, fontweight="bold", pad=15)
    
    # Add frequency marker if provided
    if freq_ghz is not None and x_vals and ("frequency" in xlabel.lower() or "ghz" in xlabel.lower()):
        # Find nearest point to target frequency
        min_idx = min(range(len(x_vals)), key=lambda i: abs(x_vals[i] - freq_ghz))
        x_at_freq = x_vals[min_idx]
        y_at_freq = y_vals[min_idx]
        
        if marker_style == "vertical":
            # Red dot only (no line)
            ax.plot(x_at_freq, y_at_freq, 'ro', markersize=10, zorder=5, label=f"Target: {freq_ghz} GHz")
            ax.legend(loc='best', fontsize=10, framealpha=0.95)
            
        elif marker_style == "annotation":
            # Dot + text label with arrow (no line)
            ax.plot(x_at_freq, y_at_freq, 'ro', markersize=10, zorder=5)
            # Add text annotation with arrow
            ax.annotate(f"{freq_ghz} GHz\n{y_at_freq:.2f} {ylabel.split('(')[1].split(')')[0] if '(' in ylabel else ''}",
                       xy=(x_at_freq, y_at_freq), xytext=(10, 20), textcoords='offset points',
                       bbox=dict(boxstyle='round,pad=0.5', fc='yellow', alpha=0.7),
                       arrowprops=dict(arrowstyle='->', connectionstyle='arc3,rad=0', color='red'),
                       fontsize=9, fontweight='bold')
            
        elif marker_style == "dot":
            # Just a red dot
            ax.plot(x_at_freq, y_at_freq, 'ro', markersize=12, zorder=5, label=f"Target: {freq_ghz} GHz")
            ax.legend(loc='best', fontsize=10, framealpha=0.95)
            
        elif marker_style == "box":
            # Shaded box around frequency region (no line)
            freq_width = (max(x_vals) - min(x_vals)) * 0.02
            ax.axvspan(freq_ghz - freq_width, freq_ghz + freq_width, alpha=0.15, color='red', zorder=2)
            ax.plot(x_at_freq, y_at_freq, 'r*', markersize=20, zorder=5, label=f"Target: {freq_ghz} GHz")
            ax.legend(loc='best', fontsize=10, framealpha=0.95)
    
    fig.tight_layout()
    fig.savefig(output_path, dpi=100, bbox_inches="tight", facecolor='white')
    plt.close(fig)
    print(f"    [{output_path.name}] OK")


def process_source(source: str):
    """Process graphs for a specific source (CST or AWR)."""
    print(f"\n[GEN] Generating {source} graphs...")
    
    source_data_root = DATA_ROOT / source
    if not source_data_root.exists():
        print(f"  [ERROR] Source directory not found: {source_data_root}")
        return

    # Ensure output directory exists
    output_base = OUTPUT_ROOT / source.lower()
    output_base.mkdir(parents=True, exist_ok=True)

    freq_dirs = sorted([d for d in source_data_root.iterdir() if d.is_dir()])
    if not freq_dirs:
        print(f"  [WARN] No frequency directories found in {source}")
        return

    for freq_dir in freq_dirs:
        freq_name = freq_dir.name
        print(f"  [{source} {freq_name} GHz]")

        output_freq_dir = output_base / freq_name
        output_freq_dir.mkdir(parents=True, exist_ok=True)

        # Parse frequency value for markers
        try:
            freq_ghz = float(freq_name.replace(",", "."))
        except:
            freq_ghz = None

        # Process each .txt file
        txt_files = list(freq_dir.glob("*.txt"))
        if not txt_files:
            print(f"    [WARN] No .txt files found")
            continue

        for txt_file in txt_files:
            filename_clean = txt_file.stem.lower()
            
            # Normalize filenames: Map RL/RETRUN LOSS/RETURN LOSS -> return_loss, etc
            filename_normalized = filename_clean
            if filename_normalized in ["rl", "return loss", "retrun loss"]:
                filename_normalized = "return_loss"
            elif filename_normalized == "pola radiasi":
                filename_normalized = "pola_radiasi"
            
            # Replace spaces with underscores
            filename_normalized = filename_normalized.replace(" ", "_")
            
            print(f"    [{txt_file.name}]", end=" ")

            data = parse_data_file(txt_file, source, txt_file.stem)
            if not data:
                print("(skip - no data)")
                continue

            x_vals, y_vals = data

            # Determine title and labels based on filename
            title = f"{filename_clean.upper()} - {source} {freq_name} GHz"
            xlabel = "Frequency (GHz)" if any(x in filename_clean for x in ["rl", "return", "vswr"]) else "Angle (deg)"
            ylabel = ""
            if "rl" in filename_clean or "return" in filename_clean:
                ylabel = "Return Loss (dB)"
            elif "vswr" in filename_clean:
                ylabel = "VSWR"
            elif "pola" in filename_clean or "radiasi" in filename_clean or "gain" in filename_clean:
                ylabel = "Gain (dBi)"
            else:
                ylabel = "Value"

            # Choose marker style: use annotation for return loss/vswr, vertical for pola radiasi
            is_freq_dependent = any(x in filename_clean for x in ["rl", "return", "vswr"])
            marker_style = "annotation" if is_freq_dependent else "vertical"

            # Generate graph with frequency marker
            output_name = filename_normalized + ".png"
            output_path = output_freq_dir / output_name
            generate_graph(x_vals, y_vals, title, xlabel, ylabel, output_path, freq_ghz, marker_style)

    print(f"[OK] {source} graphs complete!")


def main():
    print("[START] Generating CST and AWR graphs...\n")

    # Process both CST and AWR
    for source in ["CST", "AWR"]:
        process_source(source)

    print("\n[DONE] All graph generation complete!")


if __name__ == "__main__":
    main()

