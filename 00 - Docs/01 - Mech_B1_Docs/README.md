# ACwing Mech B1 rev A – build pack

**Project:** ACwing · **Author:** Andrea Cirillo · **Date:** 2027-01-02 · **Overview:** [repository README](../../README.md)

![Mech B1 rev A outdoor](Renders/ACwing_Mech_B1_outdoor.webp)

Brushless frame for 3.5 inch propellers and the **rev A boards** (FC, ESC, GPS, Flow). One core, two versions: **outdoor** with
GPS on two arches, **indoor** with a propeller guard and Bluetooth only.

> **Nothing has been printed, built or measured yet.** Strength and mass are calculated on the model.

| Indoor, guard B (main) | Indoor, guard C (alternative) |
|---|---|
| ![Guard B](Renders/ACwing_Mech_B1_indoor_guard_B.webp) | ![Guard C](Renders/ACwing_Mech_B1_indoor_guard_C.webp) |

## Contents

| Path | What |
|---|---|
| [`ACwing_Mech_B1_BoM.csv`](ACwing_Mech_B1_BoM.csv) | parts list with quantities outdoor, indoor and for the UWB option, masses, print settings |
| [`ACwing_Mech_B1_screw_kits.md`](ACwing_Mech_B1_screw_kits.md) | shopping list, every screw with the check of its length |
| `STEP/Parts/` | the 16 printed parts, one of them only for the UWB option. Bambu Studio opens STEP files directly: turn each part as the parts list says |
| `STEP/` | the complete drone, outdoor and indoor with guard B. Boards, motors and propellers are simple envelopes |
| `Renders/` | pictures of this page |
| [`03 - Assembly/ACwing_Mech_B1`](../../03%20-%20Assembly/ACwing_Mech_B1/README.md) | source of the model and of the pictures |

## The boards

All four boards have black solder mask, white legend and the finish OSP (ACwing_HW `8a38cac`, 2027-01-01). Sizes, holes, heights and masses are the same as before.

- OSP is bare copper under a thin protective film: it oxidises. Leave the boards in their bag until you solder, and solder soon after the first heat, with flux.
- Battery and motor pads of the ESC come tinned from the factory, if the paste is printed as the order notes say. Check it when the boards arrive.
- The bare copper rim at the corners is ground and turns brown with time: that is only the look. No metal part of the frame or the harness may touch it.
- No metal washers at the board holes: the white arcs round them are only print on a thin mask over copper.

## Build order

1. Buy the screws ([list](ACwing_Mech_B1_screw_kits.md)), the battery and the XT30. **Measure** nylon heads (6.0 mm or less), nuts and standoffs (5.9 mm or less), the groove of the grommets (1.5 mm), the XT30 body and
   **the free length of the battery lead**.
2. Print one arm, both stack feet and the core. Pull test on one arm: section 5 of the screw plan. Only then print the rest.
3. Thread the motor leads: into the opening on top of the arm, out at its side. Sleeve at both openings. Do not cut them yet.
4. Put the four ESC screws into the stack feet from below, then screw arms, core and feet together.
5. Solder the **plus lead and the capacitor plus to the underside** of the ESC while the board is still free. Cover this joint and the two shunts beside it with
   polyimide tape: the shunts carry battery voltage and get hot. Then the minus leads on the top.
6. ESC on the feet, 12 mm standoffs on its screws. Motor leads through the comb. Cut them to 73 to 82 mm, solder.
7. XT30 into the clamp, clamp under the plate. Flow board and its cover below the floor.
8. Grommets with their spacer rings into the FC, then FC, cables, cover. Then the arches with the GPS, or the guard.
9. Propellers last, after the bench tests.

## Battery and power cable

![Battery lead](Renders/ACwing_Mech_B1_battery.webp)

*The two front arms and the flow cable are left out, to show the pack and its lead.*

| Cable | Route | Length |
|---|---|---|
| Battery lead with XT30 | front end of the pack, round the right strap post, below the front right arm | **76 mm needed** |
| XT30 to ESC, plus | from the plug up to the **underside** of the ESC | 21 mm, AWG16 |
| XT30 to ESC, minus | from the plug up behind the side strip to the **top** of the ESC | 25 mm, AWG16 |
| Capacitor | below the battery pads | plus 6 mm, minus 11 mm, at most 20 mm |
| Balance lead | plug tucked in front of the pack | – |

- The plug points **40° to the front**. Pointing right it would need 88 mm of lead.
- The seller of the 550 mAh pack does not give the lead length. **Measure it before printing the clamp.** If it is shorter, solder a longer lead on
  the pack, one wire at a time, or use a short XT30 extension.
![Power cables on the complete drone](Renders/ACwing_Mech_B1_power_cables.webp)

- **Tie plus and minus together right outside the board.** AWG14 at most: a thicker plus lead touches the capacitor.
- Free space below the ESC: 3.8 mm between shunts and plate, 2.3 mm between shunts and capacitor. Keep both open, nothing may touch the shunts.
- Magnetic field of these cables at the GPS compass: about 2 µT at 34 A (calculated). Compare the heading at rest and at full throttle, propellers off.

## Motor leads

Three AWG24 per motor, twisted, inside the hollow arm for the length that lies under the propeller, then along the plate and through
the comb of the stack foot. The comb takes the pull, not the solder. They stay at least 10 mm below the blades.

![From below](Renders/ACwing_Mech_B1_below.webp)

## Option: UWB board in the stack

![Stack with the UWB level](Renders/ACwing_Mech_B1_option_UWB_stack.webp)

**The drone is complete without it.** For UWB the stack gets one more level between FC and cover, with the outline and the holes of the other
boards. Nothing on the frame changes.

![Indoor with UWB](Renders/ACwing_Mech_B1_option_UWB.webp)

1. Take off the cover. Its four screws come out of the 12 mm standoffs.
2. Foam plug into the barometer tube, tube onto the barometer of the FC, at the left edge behind the Bluetooth module.
3. Cut the heads off four nylon M3 x 10 and screw each 2.7 mm into a 12 mm standoff. Put them through grommets and FC into the lower standoffs.
4. UWB board on top, antenna to the front. Cable from AUX (J6) straight up to the same connector of the UWB board.
5. The same cover and the same four screws on the UWB board.

- **The UWB board does not exist yet.** The one on the picture is a proposal to the electronics: [envelope as STEP](STEP/ACwing_Mech_B1_option_UWB_board_envelope.step).
- The drone is 13 mm taller and about 9 g heavier. The FC stays free on its grommets: the studs pass through them, the new level does not rest on the FC.
- The headless screws hold with 2.7 mm of thread on each side. Check them together with the other nylon screws.
- The antenna lies flat, about 13 mm above the FC. Give the anchors the same orientation, and test the range while the drone turns by 360 degrees.
- The cover no longer closes the FC, so the barometer tube **must** be there with this level. Compare the barometer with the propellers at rest and in hover.
- BOOT button and USB-C of the FC stay reachable from the side.

## Mass (estimate, one capacitor)

| Version | Take-off |
|---|---|
| Outdoor | 246 g |
| Indoor, guard B | **251 g** |
| Indoor, guard C | 252 g |
| Indoor, guard B, with the UWB option | **260 g** |

The spread is about 8 g. **250 g is not secured in any version and is exceeded with UWB.** Weigh the parts and correct the parts list.

## Strength

Goal 1.5 for a typical print and a short load.

| Case | Factor |
|---|---|
| Arm: 20 N sideways at the motor / at the tip / 20 N up / 25 N on the leg | 1.54 / 1.85 / 1.66 / 2.5 (rough) |
| Core: flat landing / landing on one corner / 40 N on the plug / strap | 1.94 / 1.61 / 2.53 / 2.45 |
| Plug clamp 40 N / stack foot / snap bar | 2.37 / 2.29 / 1.80 |
| GPS arches, 15 N sideways / fore-aft | 6.5 / 2.0 |
| Guard B, 20 N: side / corner / **weakest place** | 1.93 / 2.13 / **1.63** |
| Guard B, 20 N, middle of the front: strength / **buckling** | 2.15 / **1.44** |
| Guard C, 20 N: outermost point / corner / **weakest place** | 1.65 / 1.55 / **1.41** |

- Guard C misses the goal by 6 % between two supports, guard B by 4 % against buckling in the middle of the front. Both bend by less than the 6 mm to the blades.
- **Correction of 2027-01-01:** the earlier value 1.42 of guard B came from a calculation that had not been solved to the end; the finished one gave 1.14. The
  guard now has wider pillars behind the corner spokes and a small flare on its foot (+2.3 g). Do not print the STEP file of 2026-12-31.
- With a bad print (layers that bond poorly) these guards can break at about 60 % of 20 N.
- 20 N is about a direct hit at 0.5 m/s: the guards are bumpers for slow contacts, **not crash or finger protection**.
- Not covered: nylon screws, vibration, fatigue, heat.

![Indoor from above](Renders/ACwing_Mech_B1_indoor_top.webp)

## Open

1. Measure: battery lead, XT30, capacitor, nylon heads and nuts, gap beside the FC-ESC plug (0.75 mm on the model).
2. Pull test of one arm, 30 N test of the plug clamp, tap test of the FC grommets (at most 0.8 N/mm per corner).
3. Propeller screws M2 x 7: in the motor bag? Turn the motor by hand after mounting, it must not scrape.
4. UWB board: to be designed by the electronics.

**About the pictures:** path-traced with Blender from the 3D model. Mask, copper and legend of the boards come from the Gerber files that are ordered (ACwing_HW `8a38cac`),
the components from their STEP models. Motors, propeller blades and screws are drawn by hand after the real type; the UWB board is a placeholder; the battery strap, solder and
the filament lines at true size are missing. Do not measure on them.
