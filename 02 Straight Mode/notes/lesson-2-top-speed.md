# Lesson 2: What Sets the Top Speed?

## The idea

Two things happen when a car drives flat out along a straight:

- The engine and electric motor supply power to the wheels.
- Pushing the air out of the way uses power.

At low speed, the air uses only a little of the power. The rest makes the car speed up. As the car goes faster, the air uses more and more.

In the end, the air uses **all** of it. Nothing is left to make the car go faster. That is the **top speed**.

## The equation

[Lesson 1](lesson-1-drag.md) gave us two equations:

- Drag force: F = ½ × ρ × CdA × v²
- Power: P = F × v

Put the first into the second, and we get the power needed to push the air:

P = ½ × ρ × CdA × v³

| Symbol | Meaning | Unit |
|---|---|---|
| P | Power | watts (W) |
| ρ ("rho") | Air density: the mass of one cubic metre of air | kg/m³ |
| CdA | Drag area: how much the car's size and shape disturb the air | m² |
| v | Speed | metres per second (m/s) |

We know the power and want the speed, so we turn the equation around:

v³ = 2 × P ÷ (ρ × CdA)

Then we take the **cube root**, which undoes "cubed". For example, 2 × 2 × 2 = 8, so the cube root of 8 is 2.

## A worked example

This uses round numbers, not values for a real Formula 1 car: P = 500 kW, ρ = 1.2 kg/m³ and CdA = 1.0 m².

1. Change the power to watts: 500 × 1,000 = 500,000 W
2. Find v³: 2 × 500,000 ÷ (1.2 × 1.0) = 833,333
3. Take the cube root: v = 94.1 m/s
4. Change to km/h: 94.1 × 3.6 = **339 km/h**

## Run the code

From the `02 Straight Mode` folder:

```bash
python lesson2_top_speed.py
```

## What the graph shows

![The top speed is where the two lines cross](../figures/lesson2_top_speed.png)

- The curved line is the power needed to push the air.
- The dashed line is the power at the wheels.
- The red dot is where they meet. That is the top speed.

To the left of the dot there is power to spare, so the car can still speed up.

## What we left out

- **Rolling resistance:** the tyres also resist rolling, which uses some power. We ignore it here.
- **Falling electric power:** a real car's electric motor may not give full power at very high speed. Here the power stays the same at every speed.

Both would make the real top speed lower than this simple answer.

## Try it

Straight Mode lowers the drag area. Suppose it falls by 20%, from 1.0 to 0.8 m².

**Does the top speed rise by more than 20%, exactly 20%, or less than 20%?**

1. Write down your guess first.
2. In the script, change `drag_area` from 1.0 to 0.8 and run it again.
3. Compare the new top speed with 339 km/h.
4. Change `drag_area` back to 1.0 and run it once more, so that the saved graph matches this note.
