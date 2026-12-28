# Mech B1: all screws from two kits

The screws of the first parts list had no single supplier. Here the frame is adapted to two kits that can be
bought, instead of the other way round. **State: the changes are in the 3D model since 2026-12-27; change 4 was
taken back on 2026-12-28 (owner).** The model is not in this repository. Nothing has been printed or tested.

**Print only from an export of 2026-12-28 09:35 or later, and only after measuring the kits:** the model assumes nylon heads up
to 6.0 mm (pocket 6.4), standoffs 5.5 mm wide (pocket 5.8). The guard post P13 and the brass sleeve H13 are gone.

## What to buy

| Kit | Contents | Used for |
|---|---|---|
| **K1**, M2 stainless A2, 800 pieces: [screwsandmore.de](https://www.screwsandmore.de/it/m2-viti-brugola-set-800-pezzi-din-912-a2/912-2-box-2202) | DIN 912 M2 x 4, 6, 8, 10, 12 (40 each), 200 plain nuts, 200 washers, 200 spring washers | arms, arch feet, motors, plug clamp, flow board |
| **K2**, M3 black nylon: [Adafruit 4685](https://www.adafruit.com/product/4685), also at DigiKey | screws M3 x 4 (80), x 6 (80), x 10 (40), 120 nuts, female-female standoffs 6, 8, 10 (20 each) and 12 mm (10), some male-female | stack, GPS, ESC, guard |

One of each is enough for one outdoor and one indoor drone: 40 M3 x 10 against 32 needed, so buy a
second K2 for spares. The contents come from the shop pages: check them before paying.
Still to buy apart: FC grommets (H12), threadlocker that is safe on PETG and nylon, an M2 and an M3 tap.

**Rule (owner, 2026-12-28):** no steel in the stack (9 mm from the FC compass), in the ESC screws and near the GPS compass. A2
stainless is allowed at the rear left arm and arch foot, with a calibration of the FC compass on the finished drone.
No carbon steel anywhere. Reason and limits: see "Steel near the FC compass".

## Changes to the 3D model, done

| No. | Joint | Change | Check of the length |
|---|---|---|---|
| 1 | Stack, below (H1, H1b) | 3.2 mm holes in arm, plate and adapter. Head sunk 2 mm in the arm, so 3.0 mm are left. Adapter corner: floor 1.4 mm (was 5.1), then a hex pocket 2.0 mm deep that holds the standoff and stops it turning | 3.0 + 2.4 + 1.4 = 6.8, thread 3.2 mm. Standoff top 1.4 + 10 = 11.4 mm above the plate, as before (5.1 + 6 + washer 0.3) |
| 2 | Stack, above (H1c) | Cover leg under the head 3.0 mm (was 5.8), wider pocket for the M3 head; leg face at least 5 mm wide on the grommet; 3.2 mm hole. No sleeve | 3.0 + 3.8 = 6.8, thread 3.2 mm. Both screws together 6.4 of 10 mm |
| 3 | Outer arm screw, all corners (H2) | Hex pocket for the M2 nut, 2.0 mm deep, below the arm | 0.3 + 2.4 + 6.5 + 1.6 = 10.8 of 12 mm |
| 4 | Rear left corner | **Taken back on 2026-12-28:** same M2 screws as the other corners (H2, H4). The two rear arms are equal, and so are the two arches | as change 3; foot 0.3 + 3 + 2.4 + 1.6 = 7.3 of 10 mm |
| 5 | Battery plug clamp (H3) | Screw ears 6.3 mm (was 7.8) | 0.3 + 6.3 + 2.4 + 1.6 = 10.6 of 12 mm |
| 6 | Guard (H8, H8b, H8c) | 3.2 mm holes in guard and arm lug, lug 6.0 mm thick; the 8 mm standoff replaces P13. Room for the screw head below the lug | above: 6 - 2.8 = 3.2 mm; below: 10 - 6.0 = 4.0 mm; together 7.2 of 8 mm |
| 7 | Flow board (H9) | None if the screws are 30 mm or more from the FC compass. If not, nylon M2 x 8 bought apart | as before |
| 8 | GPS board (H10) | Pilot in the arch pad at least 7 mm deep | 10 - 3.5 = 6.5 mm in the pad |

To be measured on the real kit first, because the shops do not give them: diameter and height of the nylon M3 heads, width of
the standoffs. Pockets 0.2 to 0.3 mm wider than the part.
The ESC screws (H11) are fixed when the ESC is chosen.

The adapter corner of change 1 is thin. The ESC with its four grommets hangs on it: if the corner bends by hand, make the
wall round the hex pocket thicker, not the floor.

If the ACwing ESC 4-in-1 later replaces the commercial one, the stack has to be computed again.

### Found on the model

- All lengths of the table are confirmed. The flow board screws are about 50 mm from the FC compass: steel is allowed.
- FC, cover and grommets sit 0.3 mm higher than before.
- The arch feet have a round recess beside the leg for washer and head.
- **Adapter pocket against the arch feet:** the inner toes of the arches are shorter, 0.5 mm of clearance.
- **ESC screws:** M3 x 10. M3 x 6 has only 1.4 mm of thread. The plate window is wider at four points for the tips.
- Electronics cover: the bevel left less than 0.6 mm of orange round the four screw pockets. It is 1.6 mm now, and the BOOT hole has
  a black ring.

| Strength, goal 1.5 | Factor |
|---|---|
| Belly landing / tilted landing, core | 1.56 / 1.62 |
| Arm, 20 N at the motor / at the tip | 1.65 / 1.78 |
| GPS arches, 15 N sideways / fore-aft | 4.48 / 1.98 |
| Plug clamp / plug pull 40 N / strap / snap bar | 4.46 / 2.47 / 2.47 / 1.80 |

These cover the printed parts, **not the nylon screws**, and the guard was not solved again.

## Steel near the FC compass

| Screw | Distance | A2, worst case | Carbon steel |
|---|---|---|---|
| Stack | about 10 mm | 45 uT | 900 uT |
| Rear left arch foot | about 21 mm | 5 uT | 97 uT |
| Rear left arm | about 29 mm | 2 uT | 37 uT |

Estimates for an M2 screw that was touched by a magnet; the horizontal field of the Earth in Italy is about 24 uT. At 2 to 3 cm
the calibration removes the effect of A2. At 9 mm it does not: the FC moves on its grommets, and the firmware corrects an offset
and one scale per axis, not the cross terms.

Test each screw for this corner with a magnet. Calibrate with the drone complete, and again whenever one of the two is touched.

## The weak point: the stack in nylon also holds the arms

One nylon M3 screw per arm takes the place of a brass M2 one. By estimate it holds **less than half**, and nylon relaxes with time
and heat. The outer screw
is steel on all four arms.

- On the model the arm has 0.2 mm of play on each side between two ribs, so it cannot turn, and the plate stops it upwards.
  **Only the screws stop it from sliding out or dropping.** Hand calculation: about 45 N on the nylon screw when the motor is pushed
  up with 20 N, against roughly 250 N for a new nylon M3 screw; less after heat and time.
- Pull test before the first flight, on one arm: thrust of one motor at full power, times 3, upwards at the
  motor seat, for one minute. Nothing may crack, slip or open.
- Tightness of every nylon screw after the test, after the first flight and then every ten flights. Change them after any crash.
- If the test fails: brass M3 x 10 in place of the nylon one, in the same holes. It is not magnetic; the four of the stack weigh about 3 g more.

## Order of work

1. Buy the kits and measure heads, nuts and standoffs.
2. Correct the pocket sizes in the model if needed, then print one arm, one adapter and a corner of the core as a test.
3. Pull test. Only then print the rest.
