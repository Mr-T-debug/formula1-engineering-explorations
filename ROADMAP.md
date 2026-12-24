# Project Roadmap

Small projects on different parts of a Formula 1 car. Each one asks a single question, connects to a current technical regulation, and runs on a laptop.

Article numbers refer to the **FIA 2027 Formula 1 Regulations, Section C (Technical), Issue 05, 10 December 2026** ([PDF](https://www.fia.com/system/files/documents/fia_2027_f1_regulations_-_section_c_technical_-_iss_05_-_2026-12-10.pdf)). Check for a newer issue on the [FIA regulations page](https://www.fia.com/regulation/category/110) before starting a project.

Hours are rough estimates that include learning and writing up.

## At a glance

| Order | Project | Part of the car | Difficulty | Hours | Tools |
|---:|---|---|---|---:|---|
| 1 | Straight Mode: what is less drag worth? | Wings | Beginner | 12-16 | Python |
| 2 | Spending the battery along a straight | Hybrid system | Beginner | 12-16 | Python or MATLAB |
| 3 | Weight on each axle under braking | Chassis | Beginner | 8-12 | Python |
| 4 | Sharing the braking, and heating the discs | Brakes | Beginner to medium | 14-18 | Python |
| 5 | Choosing eight gear ratios | Gearbox | Medium | 14-18 | Python or MATLAB |
| 6 | Stress where two gear teeth touch | Gearbox | Medium | 16-24 | Python |
| 7 | How a wheel follows a bump | Suspension | Medium | 16-24 | MATLAB/Simulink |
| 8 | How much radiator does the car need? | Cooling | Medium | 16-24 | Python |

## Start here: 1. Straight Mode

**Question:** how much speed and time does a car gain on a straight when its wings switch to their low-drag position?

- **Rule:** the front and rear wing flaps may switch between two fixed positions, Corner Mode and Straight Mode. The switch must take no longer than 300 ms (C3.10.10 and C3.11.6).
- **Skills shown:** Newton's second law, aerodynamic drag, and solving a problem step by step in time.
- **Why first:** it needs only force = mass x acceleration, it covers a major feature of the current cars, and projects 2 and 5 can reuse its code.

## 2. Spending the battery along a straight

**Question:** if a car has a fixed amount of electrical energy, where on the straight should it use it?

- **Rule:** in the race, the electrical power driving the car is limited to 350 kW with Overtake active and 300 kW without it, with further limits in some conditions (C5.2.8). The usable battery range is 4.5 MJ (C5.2.9), and the energy recovered per lap is also limited (C5.2.10).
- **Skills shown:** energy management and comparing strategies. It builds on Project 01.

## 3. Weight on each axle under braking

**Question:** how much load moves from the rear wheels to the front wheels when the car brakes?

- **Rule:** the minimum mass in the race is 724 kg plus the nominal tyre mass (C4.1). In qualifying, the front and rear axles must carry at least 44% and 54% of the minimum mass (C4.2). The wheelbase may be at most 3,400 mm (C2.3.3).
- **Skills shown:** free-body diagrams and vehicle dynamics basics.

## 4. Sharing the braking, and heating the discs

**Question:** how should braking be split between the front discs, the rear discs and the electric motor, and how hot do the discs get?

- **Rule:** front discs must be 325-345 mm in diameter and rear discs 260-280 mm (C11.3.3). A powered system may control the rear brake pressure within limits (C11.6).
- **Skills shown:** energy balance, heat transfer and system thinking. It uses the axle loads from project 3.

## 5. Choosing eight gear ratios

**Question:** which gear ratios keep the engine closest to its best speed as the car accelerates?

- **Rule:** the gearbox must have eight forward gears (C9.6.1). A gear change up may take no longer than 200 ms (C9.8.4).
- **Skills shown:** powertrain matching and simple optimisation. It uses the model from project 1.

## 6. Stress where two gear teeth touch

**Question:** how does the width of a gear tooth change the contact stress on its surface?

- **Rule:** forward gears must be at least 12 mm wide near the root of the tooth (C9.6.3), and the two gearbox shafts must be 90-110 mm apart (C9.5.1).
- **Skills shown:** Hertz contact theory and gear design, using textbook equations only.

## 7. How a wheel follows a bump

**Question:** how do spring stiffness and damping affect how well a tyre stays pressed onto the road?

- **Rule:** the suspension may not be adjusted while the car is moving (C10.2.5), and only certain types of suspension element are allowed (C10.4.3).
- **Skills shown:** vibration, dynamic modelling and Simulink.

## 8. How much radiator does the car need?

**Question:** how large must a radiator be to remove the engine's waste heat, and what does that cost in drag?

- **Rule:** the radiator core must be aluminium alloy, must not be made by additive manufacturing, and its tube walls must be at least 0.18 mm thick (C7.4.1).
- **Skills shown:** heat exchanger design and trading one goal against another.

## What the regulations do not tell us

Teams do not publish values such as drag, downforce, tyre grip or cooling needs. These projects will use published estimates or clearly stated assumptions, and test how much the answer changes when an assumption changes.
