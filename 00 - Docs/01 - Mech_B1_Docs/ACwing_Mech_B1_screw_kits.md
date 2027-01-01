# Mech B1 rev A: all screws from two kits

State 2027-01-01, for Mech B1 rev A with the rev A boards.
Nothing has been printed or tested.

## 1. What to buy

| Kit | Contents | Used for |
|---|---|---|
| **K1**, M2 stainless A2, 800 pieces: [screwsandmore.de](https://www.screwsandmore.de/it/m2-viti-brugola-set-800-pezzi-din-912-a2/912-2-box-2202) | DIN 912 M2 x 4, 6, 8, 10, 12 (40 each), 200 nuts, 200 washers, 200 spring washers | arms, arch feet, motors, plug clamp, flow board |
| **K2**, M3 black nylon: [Adafruit 4685](https://www.adafruit.com/product/4685) | screws M3 x 4 (80), x 6 (80), x 10 (40), 120 nuts, female-female standoffs 6, 8, 10 (20 each) and 12 mm (10), male-female standoffs 6 (20) and 12 mm (10) | stack, GPS, guard, UWB option |

The contents come from the shop pages: check them before paying. Buy apart: FC grommets, threadlocker that is safe on PETG and nylon, an
M2 and an M3 tap.

| Pieces per drone | Outdoor | Indoor | UWB option |
|---|---|---|---|
| Nylon M3 x 10 / M3 x 6 / nut M3 | 16 / – / 4 | 16 / 4 / 4 | – |
| Nylon standoff 12 mm / 8 mm | 4 / – | 4 / 4 | – |
| Nylon standoff 12 mm, male-female | – | – | 4 |
| Steel M2 x 6 / x 8 / x 10 / x 12 | 16 / 2 / 2 / 6 | 16 / 2 / 2 / 4 | – |
| Steel nut M2 and washer | 8 | 6 | – |

One kit of each covers one outdoor and one indoor drone: 32 of 40 M3 x 10. Buy a second K2 for spares.

## 2. Check of the lengths

| Joint | From the head | Thread or rest |
|---|---|---|
| Arm and stack foot, M3 x 10, from below | arm 3.0 + plate 2.4 + foot 1.6 = 7.0 | nut 2.3: ends at 9.3 of 10 mm |
| ESC, M3 x 10, from below | foot 3.8 + ESC 1.6 = 5.4 | 4.6 mm in the 12 mm standoff |
| FC and cover, M3 x 10, from above | cover leg, FC and lower grommet flange = 6.9 | 3.1 mm in the standoff; both together 7.7 of 12 mm |
| GPS, M3 x 10 | cover 2.4 + board 1.0 = 3.4 | 6.6 mm in the arch, hole 8 mm |
| Guard, M3 x 6 above and M3 x 10 below | guard 2.8 / arm lug 6.0 | 3.2 + 4.0 = 7.2 of the 8 mm standoff |
| Outer arm, M2 x 12 | washer 0.3 + plate 2.4 + arm 6.5 + nut 1.6 | 10.8 of 12 mm |
| Left arch feet, M2 x 10 | 0.3 + 3.0 + 2.4 + 1.6 | 7.3 of 10 mm |
| Right side with the plug clamp | M2 x 12 with the arch foot, M2 x 10 without | nut in the clamp |
| Flow board, M2 x 8 | cover 4.8 + board 1.0 | 2.2 mm in the core |
| UWB level, male-female 12 mm, stud 6 mm | grommet and FC = 4.0 | 2.0 mm in the lower standoff |
| UWB board and cover, M3 x 10 | cover leg 2.8 + board 1.0 = 3.8 | 6.2 mm in the upper standoff: check that the hole is that deep |

The model has pockets of 6.4 mm for nylon heads and 5.8 mm for nylon hexagons. **Measure the real kit before printing.**

## 3. Magnetic rule

- **No steel in the stack and near the GPS compass:** nylon only. The FC compass is 7 mm from one stack screw.
- A2 stainless is allowed at arms, arch feet, clamp and flow board. Test the screws at the rear left corner with a magnet and use the ones that are hardly
  attracted. No carbon steel anywhere.
- Calibrate the compass on the finished drone, and again when a screw of the rear left corner was touched. Calibration removes the fixed
  field of a screw that moves with the sensor. It does not remove the field of the battery current.

## 4. Threadlocker

The steel nuts have no locking insert: threadlocker on each. Not the spring washers of the kit, they cut into the PETG.

## 5. The weak point: nylon holds the arms

One nylon M3 and one steel M2 hold each arm. The plate stops the arm upwards; only the screws stop it from sliding out. Hand
calculation: about 45 N on the nylon screw when the motor is pushed up with 20 N, against roughly 250 N for a new screw; less after heat and time.

- **Pull test before the first flight, on one arm:** three times the full thrust of one motor, upwards at the motor seat, one minute. Nothing may
  crack, slip or open.
- Check every nylon screw after the test, after the first flight, then every ten flights. Change them after a crash.
- If the test fails: brass M3 x 10 in the same holes. Not magnetic, about 3 g more for four.
