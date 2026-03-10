import sys
import math
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.widgets import RadioButtons

BASE_DIR = Path("static/File Grafik/CST")
FREQS = [1.8, 2.2, 2.3, 2.4, 3.3]

def load_data(freq):
    folder_name = "3,3" if math.isclose(freq, 3.3) else str(freq)
    file_path = BASE_DIR / folder_name / "POLA RADIASI DAN GAIN.txt"
    if not file_path.exists():
        return None
    
    data_phi90_theta = []
    data_phi90_gain = []
    data_phi270_theta = []
    data_phi270_gain = []
    
    with open(file_path, 'r', encoding='utf-8', errors='ignore') as f:
        lines = f.readlines()
        
    for i, line in enumerate(lines):
        if i < 2: continue # skip header
        parts = line.split()
        if len(parts) >= 3:
            try:
                theta = float(parts[0])
                phi = float(parts[1])
                gain = float(parts[2])
                
                if abs(phi - 90.0) < 1.0:
                    data_phi90_theta.append(theta)
                    data_phi90_gain.append(gain)
                elif abs(phi - 270.0) < 1.0:
                    data_phi270_theta.append(theta)
                    data_phi270_gain.append(gain)
            except ValueError:
                pass
                
    combined_angles = []
    combined_gains = []
    
    # Add Phi=90 (maps to left side -> 360 - theta)
    # Sort backwards so the line is drawn continuously from Top (0) to Bottom (180) on the left side
    phi90_sorted = sorted(zip(data_phi90_theta, data_phi90_gain), key=lambda x: x[0], reverse=True)
    for th, g in phi90_sorted:
        combined_angles.append(360.0 - th)
        combined_gains.append(g)
        
    # Add Phi=270 (maps to right side -> theta)
    # Sort normally from 0 to 180
    phi270_sorted = sorted(zip(data_phi270_theta, data_phi270_gain), key=lambda x: x[0])
    for th, g in phi270_sorted:
        combined_angles.append(th)
        combined_gains.append(g)
        
    if not combined_angles:
        return None
        
    return np.array(combined_angles), np.array(combined_gains)

def calculate_stats(angles, gains, r_min):
    max_idx = np.argmax(gains)
    max_gain = gains[max_idx]
    max_angle = angles[max_idx]
    
    dir_deg = max_angle if max_angle <= 180 else max_angle - 360
    
    thres = max_gain - 3.0
    above_3db = gains >= thres
    width_deg = np.sum(above_3db) * 1.0 # rough estimate since resolution is 1 deg
    
    # Try to find side lobe roughly
    sll = "N/A"
    
    return max_gain, dir_deg, width_deg, sll

# Setup Figure
fig = plt.figure(figsize=(11, 6))
fig.canvas.manager.set_window_title("CST Polar Plot Interactive")
ax = fig.add_axes([0.35, 0.15, 0.6, 0.75], projection='polar')

# Title & orientation
ax.set_theta_zero_location("N")
ax.set_theta_direction(-1) # Clockwise
ax.set_title("Farfield Gain Abs (Phi=90)", pad=30, fontsize=12)

# Radial config
r_min, r_max = -40, 0
ax.set_ylim(r_min, r_max)
ax.set_yticks([0, -20, -40])
ax.set_yticklabels(["0", "-20", "-40"])
ax.set_rlabel_position(0) 

# Angular config
ax.set_xticks(np.deg2rad([0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330]))
ax.set_xticklabels(["0", "30", "60", "90", "120", "150", "180", "150", "120", "90", "60", "30"])

# Plotting elements
line_plot, = ax.plot([], [], color='red', linewidth=1.5, label="")
main_lobe_line, = ax.plot([], [], color='blue', linewidth=1.5)

stats_text = fig.text(0.72, 0.15, "", fontsize=10, family="monospace", va="bottom")

# Legend placeholder
legend = ax.legend(loc='upper right', bbox_to_anchor=(1.35, 1.15), frameon=False, labelcolor='red', fontsize=11)

# Radio buttons
axcolor = 'lightgoldenrodyellow'
rax = fig.add_axes([0.05, 0.4, 0.15, 0.3], facecolor=axcolor)
rax.set_title("PILIH FREK (GHz)")
radio = RadioButtons(rax, [str(f) for f in FREQS])

def update(val):
    freq = float(str(val).replace(',', '.'))
    data = load_data(freq)
    if not data:
        line_plot.set_data([], [])
        main_lobe_line.set_data([], [])
        stats_text.set_text(f"Data for {freq} GHz not found!")
        fig.canvas.draw_idle()
        return
        
    angles_deg, gains = data
    angles_rad = np.deg2rad(angles_deg)
    
    gains_clipped = np.clip(gains, r_min, None)
    
    line_plot.set_data(angles_rad, gains_clipped)
    line_plot.set_label(f"farfield (f={freq}) [1]")
    
    # Update legend
    ax.legend(loc='upper right', bbox_to_anchor=(1.35, 1.15), frameon=False, labelcolor='red', fontsize=11)
              
    max_g, dir_deg, width, sll = calculate_stats(angles_deg, gains, r_min)
    
    # Draw main lobe line
    ml_rad = np.deg2rad(dir_deg if dir_deg >= 0 else 360+dir_deg)
    main_lobe_line.set_data([ml_rad, ml_rad], [r_min, 0])
                            
    txt = (f"Frequency         = {freq} GHz\n"
           f"Main lobe mag.    = {max_g:.2f} dBi\n"
           f"Main lobe dir.    = {abs(dir_deg):.1f} deg.\n"
           f"Ang. width (3 dB) = {width:.1f} deg.")
    stats_text.set_text(txt)
    
    fig.canvas.draw_idle()

radio.on_clicked(update)

# --- Interactive Tooltips ---
try:
    import mplcursors
    cursor = mplcursors.cursor(line_plot, hover=True)
    @cursor.connect("add")
    def on_add(sel):
        ang_rad = sel.target[0]
        r = sel.target[1]
        ang_deg = np.rad2deg(ang_rad) % 360
        if ang_deg > 180:
            disp_deg = 360 - ang_deg
            phi = 90
        else:
            disp_deg = ang_deg
            phi = 270
        sel.annotation.set_text(f"Theta: {disp_deg:.1f}°\nPhi: {phi}°\nGain: {r:.2f} dBi")
        sel.annotation.get_bbox_patch().set(fc="white", alpha=0.9)
except ImportError:
    bbox_props = {"boxstyle": "round", "fc": "w", "alpha": 0.9}
    arrow_props = {"arrowstyle": "->"}
    annot = ax.annotate("", xy=(0,0), xytext=(20,20), textcoords="offset points",
                        bbox=bbox_props,
                        arrowprops=arrow_props)
    annot.set_visible(False)

    def hover(event):
        if event.inaxes == ax:
            cont, ind = line_plot.contains(event)
            if cont:
                idx = ind["ind"][0]
                ang_rad = line_plot.get_xdata()[idx]
                r = line_plot.get_ydata()[idx]
                
                ang_deg = np.rad2deg(ang_rad) % 360
                if ang_deg > 180:
                    disp_deg = 360 - ang_deg
                    phi = 90
                else:
                    disp_deg = ang_deg
                    phi = 270
                    
                annot.xy = (ang_rad, r)
                annot.set_text(f"Theta: {disp_deg:.1f}°\nPhi: {phi}°\nGain: {r:.2f} dBi")
                annot.set_visible(True)
                fig.canvas.draw_idle()
            else:
                if annot.get_visible():
                    annot.set_visible(False)
                    fig.canvas.draw_idle()

    fig.canvas.mpl_connect("motion_notify_event", hover)

# Add side labels
fig.text(0.32, 0.75, "Phi= 90", fontsize=11)
fig.text(0.64, 0.75, "Phi=270", fontsize=11)
fig.text(0.5, 0.08, "Theta / Degree vs. dBi", ha='center', fontsize=11)

update(1.8)
plt.show()
