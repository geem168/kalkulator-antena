#!/usr/bin/env python3
"""
Generate polar plots (radiation patterns) from CST and AWR data files.
Creates circular radiation pattern plots with proper scaling and styling.
"""

import re
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib import rcParams

# Configure matplotlib for better polar plot rendering
rcParams['figure.figsize'] = (8, 8)
rcParams['font.size'] = 10
rcParams['axes.labelsize'] = 10
rcParams['xtick.labelsize'] = 9
rcParams['ytick.labelsize'] = 9

SCRIPT_DIR = Path(__file__).resolve().parent
PROJECT_ROOT = SCRIPT_DIR.parent
STATIC_ROOT = PROJECT_ROOT / "static"

# Source directories
CST_SRC_DIR = STATIC_ROOT / "img" / "CST"
AWR_SRC_DIR = STATIC_ROOT / "img" / "AWR"

# Output directories
CST_OUT_DIR = STATIC_ROOT / "img" / "grafik" / "cst"
AWR_OUT_DIR = STATIC_ROOT / "img" / "grafik" / "awr"


def parse_awr_pola_radiasi(filepath):
    """
    Parse AWR POLA RADIASI data file.
    Returns: (angles_deg, gain_db)
    """
    angles = []
    gains = []
    
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                
                parts = line.split()
                if len(parts) >= 2:
                    try:
                        angle = float(parts[0])
                        gain = float(parts[1])
                        angles.append(angle)
                        gains.append(gain)
                    except ValueError:
                        continue
        
        return np.array(angles), np.array(gains)
    except Exception as e:
        print(f"Error parsing {filepath}: {e}")
        return None, None


def parse_cst_pola_radiasi(filepath):
    """
    Parse CST POLA RADIASI DAN GAIN data file.
    Returns: (angles_deg, gain_db)
    """
    angles = []
    gains = []
    
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            skip_header = True
            for line in f:
                line = line.strip()
                if not line:
                    continue
                
                # Skip header lines (marked with dashes or starting with non-numeric)
                if skip_header:
                    if line.startswith('-'):
                        skip_header = False
                    continue
                
                # Parse data lines
                parts = line.split()
                if len(parts) >= 3:
                    try:
                        angle = float(parts[0])
                        # For CST, column 3 is the Abs(Gain) in dBi
                        gain_str = parts[2]
                        # Handle scientific notation
                        gain = float(gain_str)
                        angles.append(angle)
                        gains.append(gain)
                    except ValueError:
                        continue
        
        return np.array(angles), np.array(gains)
    except Exception as e:
        print(f"Error parsing {filepath}: {e}")
        return None, None


def parse_awr_pola_gain(filepath):
    """
    Parse AWR POLA RADIASI DAN GAIN data file (linear values).
    Returns: (angles_deg, gain_db)
    """
    angles = []
    gains_linear = []
    
    try:
        with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
            skip_header = True
            for line in f:
                line = line.strip()
                if not line or line.startswith('#'):
                    continue
                
                # Skip header line
                if skip_header:
                    if '|' in line or 'PPC' in line:
                        skip_header = False
                    continue
                
                parts = line.split()
                if len(parts) >= 2:
                    try:
                        angle = float(parts[0])
                        gain = float(parts[1])
                        angles.append(angle)
                        gains_linear.append(gain)
                    except ValueError:
                        continue
        
        # Convert linear values to dB: dB = 20 * log10(x)
        if len(gains_linear) > 0:
            gains_db = 20 * np.log10(np.array(gains_linear) + 1e-10)
        else:
            gains_db = np.array([])
        
        return np.array(angles), gains_db
    except Exception as e:
        print(f"Error parsing {filepath}: {e}")
        return None, None


def generate_polar_plot(angles_deg, gain_db, output_path, title="Pola Radiasi"):
    """
    Generate a polar plot from angle and gain data.
    Uses dB-linear scaling for the radial axis.
    """
    if angles_deg is None or len(angles_deg) == 0:
        print(f"No data for {output_path}")
        return False
    
    # Convert angles to radians
    angles_rad = np.deg2rad(angles_deg)
    
    # Convert dB to linear for better visualization
    # Formula: linear = 10^(dB/20)
    gain_linear = 10 ** (gain_db / 20.0)
    
    # Normalize to 0-1 range for better scaling
    gain_linear = np.abs(gain_linear)
    gain_max = np.max(gain_linear) if len(gain_linear) > 0 else 1
    gain_normalized = gain_linear / gain_max if gain_max > 0 else gain_linear
    
    # Create figure and polar axis
    fig = plt.figure(figsize=(8, 8), dpi=100)
    ax = fig.add_subplot(111, projection='polar')
    
    # Plot the radiation pattern
    ax.plot(angles_rad, gain_normalized, 'b-', linewidth=2.5)
    ax.fill(angles_rad, gain_normalized, alpha=0.25, color='cyan')
    
    # Styling
    ax.set_theta_zero_location('N')  # 0° points up
    ax.set_theta_direction(-1)  # Clockwise
    ax.set_title(title, fontsize=12, fontweight='bold', pad=20)
    
    # Set radial limits
    ax.set_ylim(0, 1.1)
    
    # Grid styling
    ax.grid(True, linestyle='--', alpha=0.7)
    
    # Add radial axis labels
    ax.set_rlabel_position(45)
    
    # Set angular ticks every 30 degrees
    ax.set_xticks(np.linspace(0, 2*np.pi, 12, endpoint=False))
    ax.set_xticklabels(['0°', '30°', '60°', '90°', '120°', '150°', 
                        '180°', '210°', '240°', '270°', '300°', '330°'])
    
    # Adjust layout
    plt.tight_layout()
    
    # Save figure
    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(output_path, dpi=100, bbox_inches='tight', facecolor='white')
        print(f"[OK] Generated: {output_path}")
        plt.close(fig)
        return True
    except Exception as e:
        print(f"[FAIL] Error saving {output_path}: {e}")
        plt.close(fig)
        return False


def process_cst_source():
    """Process CST data files and generate polar plots."""
    print("\n" + "="*60)
    print("[CST] Processing CST Radiation Patterns")
    print("="*60)
    
    frequencies = ["1.8", "2.2", "2.3", "2.4", "3,3"]
    count = 0
    
    for freq in frequencies:
        src_dir = CST_SRC_DIR / freq
        out_dir = CST_OUT_DIR / freq
        
        # Handle file naming for pola radiasi
        pola_file = None
        if freq == "2.4":
            # CST 2.4 uses "POLA RADIASI.txt"
            pola_file = src_dir / "POLA RADIASI.txt"
        else:
            # Others use "POLA RADIASI DAN GAIN.txt"
            pola_file = src_dir / "POLA RADIASI DAN GAIN.txt"
        
        if pola_file.exists():
            print(f"\nProcessing {freq} GHz:")
            
            # Parse the data
            if freq == "2.4":
                angles, gains = parse_awr_pola_radiasi(pola_file)
            else:
                angles, gains = parse_cst_pola_radiasi(pola_file)
            
            if angles is not None and len(angles) > 0:
                # Generate polar plot
                output_file = out_dir / "pola_radiasi_polar.png"
                if generate_polar_plot(angles, gains, output_file, 
                                       title=f"CST Pola Radiasi - {freq} GHz"):
                    count += 1
        else:
            print(f"[WARN] File not found: {pola_file}")
    
    return count


def process_awr_source():
    """Process AWR data files and generate polar plots."""
    print("\n" + "="*60)
    print("[AWR] Processing AWR Radiation Patterns")
    print("="*60)
    
    frequencies = ["1,8", "2,2", "2,3", "2,4", "3,3"]
    count = 0
    
    for freq in frequencies:
        src_dir = AWR_SRC_DIR / freq
        out_dir = AWR_OUT_DIR / freq
        
        # Determine which pola file exists and parse accordingly
        pola_file = None
        angles = None
        gains = None
        
        if freq == "1,8":
            pola_file = src_dir / "POLA RADIASI.txt"
            if pola_file.exists():
                angles, gains = parse_awr_pola_radiasi(pola_file)
        else:
            pola_file = src_dir / "POLA RADIASI DAN GAIN.txt"
            if pola_file.exists():
                angles, gains = parse_awr_pola_gain(pola_file)
        
        if pola_file and pola_file.exists():
            print(f"\nProcessing {freq} GHz:")
            
            if angles is not None and len(angles) > 0:
                # Generate polar plot
                output_file = out_dir / "pola_radiasi_polar.png"
                if generate_polar_plot(angles, gains, output_file, 
                                       title=f"AWR Pola Radiasi - {freq} GHz"):
                    count += 1
        else:
            if pola_file:
                print(f"[WARN] File not found: {pola_file}")
    
    return count


if __name__ == "__main__":
    print("\n>>> Generating Polar Plots for Radiation Patterns...\n")
    
    cst_count = process_cst_source()
    awr_count = process_awr_source()
    
    total = cst_count + awr_count
    print("\n" + "="*60)
    print(f"[OK] Successfully generated {total} polar plots")
    print(f"  - CST: {cst_count}")
    print(f"  - AWR: {awr_count}")
    print("="*60 + "\n")
