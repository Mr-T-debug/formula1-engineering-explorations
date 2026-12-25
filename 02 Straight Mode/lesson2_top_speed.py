# ==========================================================
# Project 02: Straight Mode
# Lesson 2: What sets the top speed?
#
# A car stops speeding up when all of its power is being used
# to push against the air. This script finds that speed.
# ==========================================================

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


# ----------------------------------------------------------
# 1. The numbers we choose
#    These are round numbers for learning.
#    They are NOT the values for a real Formula 1 car.
# ----------------------------------------------------------

# Drag area (m^2). Try changing this to 0.8 and run it again
drag_area = 1.0

# Power reaching the wheels (kW)
wheel_power_kw = 500

# Density of air (kg/m^3)
air_density = 1.2


# ----------------------------------------------------------
# 2. Find the top speed
# ----------------------------------------------------------

# The equation needs watts, and 1 kW = 1000 W
wheel_power = wheel_power_kw * 1000

# At top speed: power = 0.5 * density * drag area * speed^3
# Rearranged:   speed^3 = 2 * power / (density * drag area)
speed_cubed = 2 * wheel_power / (air_density * drag_area)

# np.cbrt is the cube root: it undoes "cubed"
top_speed_ms = np.cbrt(speed_cubed)

# Multiply by 3.6 to change m/s into km/h
top_speed_kmh = top_speed_ms * 3.6

print(f"Drag area: {drag_area} m^2")
print(f"Power at the wheels: {wheel_power_kw} kW")
print(f"Top speed: {top_speed_ms:.1f} m/s = {top_speed_kmh:.0f} km/h")


# ----------------------------------------------------------
# 3. Check the answer
# ----------------------------------------------------------

# Put the top speed back into the drag power equation.
# It should give the same power that we started with.
check_power = 0.5 * air_density * drag_area * top_speed_ms**3
print(f"Check: drag uses {check_power / 1000:.0f} kW at that speed")


# ----------------------------------------------------------
# 4. Draw and save the graph
# ----------------------------------------------------------

# Speeds from 0 to 400 km/h, and the drag power at each one
speed_kmh = np.arange(0, 401, 1)
speed_ms = speed_kmh / 3.6
drag_power_kw = 0.5 * air_density * drag_area * speed_ms**3 / 1000

# Save the graph in the "figures" folder beside this script
figure_folder = Path(__file__).resolve().parent / "figures"
figure_folder.mkdir(exist_ok=True)

plt.figure(figsize=(8, 5))
plt.plot(speed_kmh, drag_power_kw, linewidth=2, label="Power needed to push the air")
plt.axhline(wheel_power_kw, color="green", linestyle="--", label="Power at the wheels")
plt.plot(top_speed_kmh, wheel_power_kw, "o", color="red", markersize=9,
         label=f"Top speed: {top_speed_kmh:.0f} km/h")
plt.xlabel("Speed (km/h)")
plt.ylabel("Power (kW)")
plt.title(f"Finding the Top Speed (example car, drag area = {drag_area} m²)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(figure_folder / "lesson2_top_speed.png", dpi=200)

print("Graph saved in the figures folder.")
