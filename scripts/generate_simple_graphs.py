#!/usr/bin/env python3
"""
Generate graphs from static data files under static/img/CST/
"""
import re
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


ROOT = Path(__file__).resolve().parents[1]
DATA_ROOT = ROOT / "static" / "img" / "CST"
OUTPUT_ROOT = ROOT / "static" / "graphs"

FLOAT_RE = re.compile(r"[-+]?(?:\d*\.\d+|\d+)(?:[eE][-+]?\d+)?")


def parse_data_file(file_path: Path) -> tuple[list[float], list[float]] | None:
    """
    Parse a data file with two columns of numbers.
    Returns (x_values, y_values) or None if parsing fails.
    """
    try:
        text = file_path.read_text(errors="ignore").splitlines()
    except Exception as e:
        print(f"Error reading {file_path}: {e}")
        return None
    
    x_vals = []
    y_vals = []
    
    for line in text:
        # Skip empty lines and headers
        if not line.strip() or not re.search(r"\d", line):
            continue
        
        # Extract all numbers from the line
        nums = FLOAT_RE.findall(line)
        
        # We need at least 2 numbers
        if len(nums) >= 2:
            try:
                x = float(nums[0])
                y = float(nums[1])
                x_vals.append(x)
                y_vals.append(y)
            except ValueError:
                continue
    
    if not x_vals or not y_vals:
        return None
    
    return x_vals, y_vals


def get_labels(filename: str) -> tuple[str, str]:
    """Get appropriate axis labels based on filename."""
    name = filename.lower()
    
    if "vswr" in name:
        return "Frequency (GHz)", "VSWR"
    elif "rl" in name or "return" in name:
        return "Frequency (GHz)", "Return Loss (dB)"
    elif "pola" in name:
        return "Angle (deg)", "Gain (dB)"
    else:
        return "X axis", "Y axis"


def create_graph(file_path: Path, output_dir: Path, freq_label: str) -> bool:
    """
    Create a graph from data file and save it.
    """
    data = parse_data_file(file_path)
    if data is None:
        print(f"No valid data in {file_path}")
        return False
    
    x_vals, y_vals = data
    x_label, y_label = get_labels(file_path.name)
    
    # Create figure
    fig, ax = plt.subplots(figsize=(10, 6), dpi=100)
    ax.plot(x_vals, y_vals, linewidth=2, color="#1f7a8c", marker="o", markersize=2)
    ax.grid(True, alpha=0.3, linestyle="--")
    ax.set_xlabel(x_label, fontsize=12)
    ax.set_ylabel(y_label, fontsize=12)
    ax.set_title(f"{y_label} - {freq_label} GHz", fontsize=14, fontweight="bold")
    fig.tight_layout()
    
    # Save figure
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / f"{file_path.stem}.png"
    fig.savefig(output_path, dpi=100, bbox_inches="tight")
    plt.close(fig)
    
    print(f"✓ Created: {output_path}")
    return True


def main():
    """Generate graphs for all frequencies."""
    print(f"Looking for data in: {DATA_ROOT}")
    print(f"Output will be saved to: {OUTPUT_ROOT}\n")
    
    # Iterate through frequency directories
    for freq_dir in sorted(DATA_ROOT.iterdir()):
        if not freq_dir.is_dir():
            continue
        
        freq_label = freq_dir.name.replace(",", ".")
        print(f"\nProcessing {freq_label} GHz:")
        
        # Process each txt file in the frequency directory
        for txt_file in freq_dir.glob("*.txt"):
            output_subdir = OUTPUT_ROOT / freq_label
            create_graph(txt_file, output_subdir, freq_label)
    
    print("\n✓ All graphs generated successfully!")


if __name__ == "__main__":
    main()
