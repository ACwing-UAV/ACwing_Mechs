# ACwing tuning stand – one axis free, everything printed

**Project:** ACwing · **Author:** Andrea Cirillo · **Date:** 2027-01-02 · **Fits:** Mech B1 rev A, outdoor and indoor with guard B · **Overview:** [repository README](../../README.md)

![Mech B1 on the stand, roll free](Renders/stand_roll.webp)

The stand lets the drone turn about one axis and holds all the others. It is for the autotuning of roll and pitch
([ADR 0030 of ACwing_FW](https://github.com/ACwing-UAV/ACwing_FW/blob/main/03%20-%20Docs/decisions/0030-attitude-autotune.md)) and for the first check of the gains. Yaw is not covered.

> **Nothing has been printed or measured yet.** All numbers are calculated on the model, with an assumed modulus of 2000 MPa for PETG.
> The firmware has no mode for the stand yet: do not run the motors on it with the flight modes of today.

## Parts

**No bearing, no steel axis, no screw, no insert.** You only need two clamps to hold the base on a table.

| File in `STEP/Parts/` | Pieces | Size, mm | Orientation |
|---|---|---|---|
| `stand_hinge_test` | 1, **print first** | 82 × 82 × 20 | as exported |
| `stand_post` | 2 | 118 × 241 × 31 | as exported, outer face on the bed |
| `stand_cradle` | 2 | 98 × 78 × 26 | as exported, flat face on the bed |
| `stand_base` | 2 | 132 × 151 × 14 | as exported |
| `stand_foot_wedge` | 4 | 22 × 5 × 16 | as exported |
| `stand_bar_wedge` | 2 | 34 × 6 × 4 | as exported |
| `stand_lock_key` | 2 | 14 × 14 × 16 | head on the bed |

14 pieces of 6 kinds, plus the test. All corners that carry load run into each other with a radius: ring and legs are one outline, the cradle climbs in one curve from
the bar to the jaws, and the strips have a 1.2 mm radius at their ends, where they would tear first.

![Cradle half](Renders/cradle.webp)

### Bambu Lab A1, 0.4 mm nozzle

**[`ACwing_Tuning_Stand_A1.3mf`](ACwing_Tuning_Stand_A1.3mf)** is a ready project for Bambu Studio: open it with File → Open Project, slice and print plate by plate.

| Plate | Parts |
|---|---|
| **1** | hinge test: **print it first**, go on only if it is good |
| 2, 3 | one post each |
| 4 | both cradle halves, all wedges and keys |
| 5, 6 | one base half each |

The project was made and sliced with OrcaSlicer 2.3.1, which writes the format of Bambu Studio; it has **not been opened in Bambu Studio itself**. If Bambu Studio says that it loads only the geometry,
or shows other values, set these by hand:

| Setting in Bambu Studio | Value |
|---|---|
| Process | 0.20 mm Strength |
| **Quality → Wall generator** | **Arachne** (the preset has Classic) |
| Wall loops | 4 |
| Sparse infill | 25 % |
| Support | off |
| Brim | no brim: it would fill the gap between hub and ring |
| Plate | Textured PEI |
| Filament | PETG, dry |

**Arachne is not a matter of taste.** The strips of the hinge are one line wide (0.45 mm). Sliced with the A1 profiles of OrcaSlicer 2.3.1:

| Wall generator | Strips in the G-code |
|---|---|
| Classic | the **first layer is missing**, so they start in the air; then partly two lines on top of each other |
| Arachne | one line in every layer, interrupted only where the strips cross, as designed |

Look at the preview in Bambu Studio before you print: layer 1 must show both strips. Do not scale the part. If a strip comes off the bed in the test, clean the plate first; do not use a brim inside the ring.

| | Time, each | PETG, each |
|---|---|---|
| Post | 4 h 00 min | 96 g |
| Cradle half | 1 h 25 min | 30 g |
| Base half | 2 h 25 min | 59 g |
| Hinge test | 1 h 35 min | 34 g |

About 16 hours and 370 g for the stand, without the wedges and keys. Estimates of the slicer. Every part fits the 256 × 256 mm plate; the post takes 241 mm of it.

## How the hinge works

![Hinge](Renders/hinge.webp)

Two thin strips cross without touching and join the moving hub to the post. They bend instead of sliding, so there is no friction and no play. This matters: in the simulation of the
firmware a friction of 1 mN m makes the measured gain wrong by 21 %, and nothing shows it. A spring does much less harm and can be measured.

- The hub meets the post between 25° and 27° on both sides.
- If a strip breaks or buckles, the hub moves 1.5 mm and rests in the ring of the post. The drone stays on the stand.
- The lock key blocks the hub. Leave it in whenever you mount, remove or store the drone.

## Mounting

1. Drop the dovetails of the two base halves into each other. Put the base on a flat table and clamp **both** halves.
2. Battery in the drone, **not plugged in**. Lock keys in both posts.
3. Push each cradle on the boss of its post and drive the cradle wedge in, until nothing moves.
4. First post into the base, foot under the lip, two foot wedges behind it. Put the drone in the jaws: they hold the four arms from outside, just inside the motors.
5. Second post, then its two foot wedges: they push the jaws against the arms. Drive them in by hand only. Move the drone: no play in any direction.
6. Turn the drone by 90° in the same jaws for the other axis.

| Roll free: nose towards a post | Pitch free: nose to the side |
|---|---|
| ![Roll](Renders/stand_roll.webp) | ![Pitch](Renders/stand_pitch.webp) |

## Checks before the motors run

1. **Load.** Motors off: pull the drone upwards with about 10 N (1 kg on a luggage scale). Nothing may crack or come loose.
2. **Free swing.** Keys out, battery not plugged in. Turn the drone by 10° and let go. It must swing several times, evenly to both sides. A swing that dies within one or two turns means that something rubs: cables, strips or stops.
3. **Period.** Time ten swings. Expected: about 0.9 s each outdoor, about 0.75 s indoor.
4. **Spring.** Each cradle has two slots for a 1 euro coin (7.5 g, 26 mm from the axis). One coin gives 1.9 mN m: about 4° outdoor, 2° indoor. Torque divided by angle is the stiffness,
   and with the period it gives the inertia: `J = K (T / 2π)²`. It includes the hubs and cradles (0.81e-4). This is the only measurement of the inertia of the real drone without flying. Take the coin out afterwards.

## Safety

- Nobody in the plane of the propellers, eye protection on, KILL in the hand of a second person or under a finger.
- The plug of the battery sits between two propellers: **never reach for it while the motors turn**.
- Hover throttle only. At full throttle the net pull is about 10 N; the strips buckle at about 18 N, calculated.
- The strips wear and creep. Store the posts with the keys in and without the drone. Print new posts when a strip shows a white line or the period has changed by more than 10 %.

## Calculated numbers

| | Outdoor | Indoor, guard B |
|---|---|---|
| Inertia of the drone, roll, from the model (no battery cable, no screws) | 4.3e-4 kg m² | 5.9e-4 kg m² |
| Inertia added by hubs and cradles | 0.81e-4 kg m² (+19 %) | 0.81e-4 kg m² (+14 %) |
| Spring of the four strips | 22 mN m/rad (18 to 27 for strips of 0.42 to 0.48 mm) | same |
| Spring with gravity (axis at z = −9) | about 28 mN m/rad | about 49 mN m/rad |
| Error of the measured gain from this spring, 95 % of 30 simulated drones | about 9 % | about 12 % |

The spring makes the measured gain of the drone come out high, so the calculated PID gains come out a little low: the harmless direction. The added inertia must be removed by calculation, otherwise
the gains would be 14 to 19 % too high for the free drone.
The battery cable passes 3 mm from the cradle when pitch is free. Propeller tips stay 16 mm away from the posts at every angle. Strain in the strips at the stop: 0.26 %.

## What the stand cannot tell

- Flow near the table and the posts is not that of free flight. The axis is 200 mm above the table, more than four propeller radii.
- Nothing about yaw, about altitude, or about the coupling between axes.
- The gains of the stand are a start for the first hover, not their replacement.

Source and checks: [`03 - Assembly/ACwing_Tuning_Stand`](../../03%20-%20Assembly/ACwing_Tuning_Stand/README.md).
