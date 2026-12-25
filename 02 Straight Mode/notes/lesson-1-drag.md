# Lesson 1: How Hard Does the Air Push Back?

## The idea

Put your hand out of a car window. At low speed you hardly feel the air. On a motorway it pushes your hand back hard. That push is **drag**.

A racing car feels the same thing. The faster it goes, the harder the air pushes back.

## Equation 1: drag force

F = ½ × ρ × CdA × v²

| Symbol | Meaning | Unit |
|---|---|---|
| F | Drag force: how hard the air pushes back | newtons (N) |
| ρ ("rho") | Air density: the mass of one cubic metre of air | kg/m³ |
| CdA | Drag area: one number for how much the car's size and shape disturb the air | m² |
| v | Speed | metres per second (m/s) |

**What is a newton?** Holding up a 1 kg bag of sugar takes a force of about 10 N.

**What is CdA?** It is two numbers multiplied together. A is the car's size seen from the front. Cd describes how smoothly the air flows around its shape. A lower CdA means less drag. Straight Mode works by lowering CdA.

**Why v²?** At twice the speed, the car hits twice as much air every second, and hits it twice as fast. Two times two is four, so the drag is four times bigger.

## A worked example

This uses round numbers, not values for a real Formula 1 car: ρ = 1.2 kg/m³, CdA = 1.0 m² and a speed of 300 km/h.

1. Change the speed to metres per second: 300 ÷ 3.6 = 83.33 m/s
2. Square it: 83.33 × 83.33 = 6,944
3. Multiply everything: ½ × 1.2 × 1.0 × 6,944 = **4,167 N**

That is about the force needed to hold up 425 kg.

## Equation 2: power

Pushing against a force while moving takes **power**, which is energy used every second.

P = F × v

| Symbol | Meaning | Unit |
|---|---|---|
| P | Power | watts (W) |
| F | Drag force | newtons (N) |
| v | Speed | metres per second (m/s) |

At 300 km/h: 4,167 × 83.33 = 347,000 W, or **347 kW**. One kilowatt (kW) is 1,000 watts.

Power contains v three times: twice inside F, and once more here. So at twice the speed, the power needed is 2 × 2 × 2 = 8 times bigger.

## Run the code

The script does the same sums for every speed from 0 to 350 km/h. It needs Python with the packages listed in `requirements.txt`. From the `02 Straight Mode` folder:

```bash
python lesson1_drag.py
```

## What the graphs show

![Drag force rises faster and faster with speed](../figures/lesson1_drag_force.png)

![The power needed rises even more steeply](../figures/lesson1_drag_power.png)

Both lines get steeper as the car goes faster. Going a little faster costs a lot more power at high speed than at low speed.

## Try it

1. Look at the drag force at 150 km/h and at 300 km/h. How many times bigger is it?
2. In the script, change `drag_area` from 1.0 to 0.8 and run it again. What happens to the force at 300 km/h? Change it back to 1.0 afterwards.
