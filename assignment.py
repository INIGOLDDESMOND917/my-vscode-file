import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np
import datetime
import os
from pathlib import Path

# -------- CONFIGURATION --------
LIMITS = {"temperature": 60, "oil": 40, "vibration": 30,"geaoil":20}
LOG_FILE = "machine_history_log.txt"
# This is the "Bridge" file. When this file exists, the app goes LIVE.
HARDWARE_BRIDGE = "hardware_input.txt" 

class HardwareManager:
    def __init__(self):
        self.is_live = False
        self.categories = ["temperature", "oil", "vibration","geaoil"]
        self.current_data = [1, 1, 1, 1]

    def check_connection(self):
        """Checks if the 'Hardware Bridge' file exists on the laptop."""
        return os.path.exists(HARDWARE_BRIDGE)

    def get_data_from_file(self):
        """Reads the data sent by the hardware to the bridge file."""
        try:
            # File format expected: 75,35,15
            with open(HARDWARE_BRIDGE, "r") as f:
                content = f.read().strip()
                if content:
                    parts = content.split(',')
                    if len(parts) == 3:
                        self.current_data = [float(p) for p in parts]
                        self.log_to_history(self.current_data)
        except Exception:
            pass # Stay with last known data if file is being written to
        return self.current_data

    def log_to_history(self, values):
        """Saves every live reading to a permanent history file."""
        timestamp = datetime.datetime.now().strftime("%H:%M:%S")
        entry = f"{timestamp} | T:{values[0]} O:{values[1]} V:{values[2]}\n"
        with open(LOG_FILE, "a") as f:
            f.write(entry)

# -------- VISUALIZATION --------
hw = HardwareManager()
fig, ax = plt.subplots(figsize=(10, 7))

def update(frame):
    ax.clear()
    # Speed of 'breathing' animation
    pulse_factor = (np.sin(frame / 8) + 1) / 2  
    
    connected = hw.check_connection()
    display_vals = []
    colors = []
    warnings = []

    if connected:
        # LIVE MODE
        actual = hw.get_data_from_file()
        for i, cat in enumerate(hw.categories):
            val = actual[i]
            limit = LIMITS[cat]
            display_vals.append(1 + (val - 1) * pulse_factor)
            
            if val > limit:
                colors.append("#ff4d4d") # Warning Red
                warnings.append(f"⚠ {cat.upper()} OVER LIMIT")
            else:
                colors.append("#2ecc71") # Safe Green
        
        status = "LIVE: HARDWARE DATA DETECTED"
        title_color = "red" if warnings else "green"
    else:
        # IDLE MODE
        for cat in hw.categories:
            limit = LIMITS[cat]
            display_vals.append(1 + (limit - 1) * pulse_factor)
            colors.append("#3498db") # Standby Blue
            
        status = "IDLE: WAITING FOR HARDWARE_INPUT.TXT"
        title_color = "black"

    # Rendering
    bars = ax.bar(hw.categories, display_vals, color=colors, edgecolor='black', width=0.6)
    ax.set_ylim(0, 115)
    
    msg = f"{status}"
    if warnings: msg += "\n" + " | ".join(warnings)
    
    ax.set_title(msg, fontsize=12, fontweight='bold', color=title_color)
    ax.bar_label(bars, fmt='%.1f', padding=3)
    
    # Show path info at the b ottom
    ax.text(0.5, -0.12, f"Active Log: {LOG_FILE}", transform=ax.transAxes, ha='center', color='gray')

# Ensure log file exists
if not os.path.exists(LOG_FILE):
    with open(LOG_FILE, "w") as f: f.write("--- LOG START ---\n")

ani = animation.FuncAnimation(fig, update, interval=50, cache_frame_data=False)
plt.show()