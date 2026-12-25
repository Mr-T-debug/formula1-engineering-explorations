# Project 02: Straight Mode

Investigating how much speed and time a Formula 1 car gains on a straight when its wings switch to their low-drag position.

**Status:** in progress. Results and conclusions will be added as the project develops.

## Question

**How much speed and time does a car gain on a straight when its wings switch from Corner Mode to Straight Mode?**

## Physics

When a car moves, it has to push air out of the way. The air pushes back. This backward push is called **drag**, and it grows quickly as the car goes faster.

Wings press the car onto the road, which gives the tyres more grip in corners. This downward push is called **downforce**. The cost is extra drag, which slows the car on the straights.

The current rules let the car change its wings to suit both situations:

- **Corner Mode:** the wing flaps are steeper. This gives more downforce and more drag.
- **Straight Mode:** the wing flaps are flatter. This gives less drag and less downforce.

On a straight, the engine pushes the car forwards and drag pushes it backwards. The car speeds up while the forward push is bigger. With less drag, it should keep speeding up for longer.

## Lessons

| Lesson | Question | Code |
|---|---|---|
| [1: Drag](notes/lesson-1-drag.md) | How hard does the air push back? | [`lesson1_drag.py`](lesson1_drag.py) |
| [2: Top speed](notes/lesson-2-top-speed.md) | What sets the top speed? | [`lesson2_top_speed.py`](lesson2_top_speed.py) |

## Results

To be added.

## Sources

- FIA 2027 Formula 1 Regulations, Section C (Technical), Issue 05, 10 December 2026 ([PDF](https://www.fia.com/system/files/documents/fia_2027_f1_regulations_-_section_c_technical_-_iss_05_-_2026-12-10.pdf)):
  - Article C3.10.10, Front Wing Adjuster System: defines Corner Mode and Straight Mode for the front wing flaps.
  - Article C3.11.6, Rear Wing Adjuster System: defines the same two modes for the rear wing flap.
  - Both articles require the change between modes to take no longer than 300 ms.
