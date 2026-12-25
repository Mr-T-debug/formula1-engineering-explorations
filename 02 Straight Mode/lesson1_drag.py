# ==========================================================
# Project 02: Straight Mode
# Lesson 1: How hard does the air push back?
#
# This script calculates the drag force on a car, and the
# power needed to push against it, from 0 to 350 km/h.
# ==========================================================

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


# ----------------------------------------------------------
# 1. The numbers we choose
# ----------------------------------------------------------

# Density of air: the mass of one cubic metre of air (kg/m^3)
air_density = 1.2

# Drag area (m^2): one number for how much the car's size and
# shape disturb the air. This is a round number for learning.
# It is NOT the value for a real Formula 1 car.
drag_area = 1.0


# ----------------------------------------------------------
# 2. The speeds we want to look at
# ----------------------------------------------------------

# Make a list of speeds: 0, 1, 2, ... up to 350 km/h
speed_kmh = np.arange(0, 351, 1)

# The equations need metres per second, so divide by 3.6
speed_ms = speed_kmh / 3.6


# ----------------------------------------------------------
# 3. The two equations
# ----------------------------------------------------------

# Drag force in newtons (N). In Python, ** 2 means "squared"
drag_force = 0.5 * air_density * drag_area * speed_ms**2

# Power in watts (W) needed to push against that force
drag_power = drag_force * speed_ms


# ----------------------------------------------------------
# 4. Print a few values
# ----------------------------------------------------------

print("Speed (km/h)   Drag force (N)   Drag power (kW)")

for speed in [100, 150, 200, 300]:
    # The list starts at 0 and goes up in steps of 1, so the
    # value for 100 km/h is at position 100, and so on.
    # Dividing by 1000 changes watts into kilowatts.
    print(f"{speed:12d}   {drag_force[speed]:14.0f}   {drag_power[speed] / 1000:15.0f}")


# ----------------------------------------------------------
# 5. Draw and save the two graphs
# ----------------------------------------------------------

# Save the graphs in the "figures" folder beside this script
figure_folder = Path(__file__).resolve().parent / "figures"
figure_folder.mkdir(exist_ok=True)

# Graph 1: drag force
plt.figure(figsize=(8, 5))
plt.plot(speed_kmh, drag_force, linewidth=2)
plt.xlabel("Speed (km/h)")
plt.ylabel("Drag force (N)")
plt.title("Drag Force (example car, drag area = 1.0 m²)")
plt.grid(True)
plt.tight_layout()
plt.savefig(figure_folder / "lesson1_drag_force.png", dpi=200)

# Graph 2: drag power
plt.figure(figsize=(8, 5))
plt.plot(speed_kmh, drag_power / 1000, linewidth=2)
plt.xlabel("Speed (km/h)")
plt.ylabel("Power to overcome drag (kW)")
plt.title("Drag Power (example car, drag area = 1.0 m²)")
plt.grid(True)
plt.tight_layout()
plt.savefig(figure_folder / "lesson1_drag_power.png", dpi=200)

print("Graphs saved in the figures folder.")
