# Mech B1 rev A: screws and what to buy

State 2027-01-02, for Mech B1 rev A with the rev A boards.
Nothing has been printed or tested.

## 1. What to buy

On Amazon.it, chosen on 2027-01-02. Contents come from the product pages as a search engine shows them: **check contents, size variant and price before paying.**

| Article | Choose | Used for |
|---|---|---|
| [M3 nylon standoffs, female-female, 100 pieces](https://www.amazon.it/dp/B071VLNK37) | **12 mm**; for the indoor version also **8 mm** | between ESC and FC, UWB option / guard |
| [M3 nylon set, 300 pieces](https://www.amazon.it/dp/B07BTJBZ4F) | - | 80 screws M3 x 10 and 80 nuts. Its standoffs are male-female: not used |
| [M2 stainless set DIN 912, 410 pieces](https://www.amazon.it/dp/B0C1BF3RM8) | - | M2 x 6, 8, 10, 12 (30 each), 100 nuts, 100 washers, keys. Enough for one drone: 16 M2 x 6 each |
| [FC grommets M3 x 4.6 mm, 24 pieces](https://www.amazon.it/dp/B0BZNWGVDS) | 4.6 mm high, not 6.6 or 8 | FC, with the printed spacer rings |
| [Polyimide tape 10 mm](https://www.amazon.it/dp/B0F3X5ZZ9Q) | - | underside of the ESC |
| [Vibra-Tite VC-3](https://www.amazon.it/dp/B008D6GHY6) | - | threadlocker. The maker names PE and PP, not PETG or nylon: try it on scrap first |

**Propeller screws:** two M2 x 7 for each propeller, 8 for each drone. They often come with the motors; if not, buy them apart, the M2 set has no 7 mm. M2 x 6 holds
by 1.3 mm only, M2 x 8 may reach the winding. Propeller: HQProp T3.5x2x3 with 1.5 mm shaft (T-mount), it fits the F1404.

**No taps.** The two M2 steel screws of the flow board form their own thread in the PETG. For the four nylon screws of the GPS turn any steel M3 screw of
10 mm or more into the hole first and take it out again. Printed threads are no help at this size: the pitch of M3 is 0.5 mm, two or three layers.

**If something is sold out:** M2 stainless A2, 800 pieces, [screwsandmore.de](https://www.screwsandmore.de/it/m2-viti-brugola-set-800-pezzi-din-912-a2/912-2-box-2072);
M3 nylon set [Adafruit 4685](https://www.adafruit.com/product/4685) at Mouser or DigiKey: screws, nuts and standoffs in one box.

| Pieces per drone | Outdoor | Indoor | UWB option |
|---|---|---|---|
| Nylon M3 x 10 / nut M3 | 16 / 4 | 20 / 4, four of the screws cut to 6 mm | 4, heads cut off |
| Nylon standoff 12 mm / 8 mm | 4 / – | 4 / 4 | 4 / – |
| Steel M2 x 6 / x 8 / x 10 / x 12 | 16 / 2 / 2 / 6 | 16 / 2 / 2 / 4 | – |
| Steel nut M2 and washer | 8 | 6 | – |

One set of each M3 article covers two drones with the UWB option: 40 of 80 M3 x 10. For a second drone buy a second M2 set.

## 2. Check of the lengths

| Joint | From the head | Thread or rest |
|---|---|---|
| Arm and stack foot, M3 x 10, from below | arm 3.0 + plate 2.4 + foot 1.6 = 7.0 | nut 2.3: ends at 9.3 of 10 mm |
| ESC, M3 x 10, from below | foot 3.8 + ESC 1.6 = 5.4 | 4.6 mm in the 12 mm standoff |
| FC and cover, M3 x 10, from above | cover leg 2.25 + grommet with FC and ring 4.6 = 6.9 | 3.1 mm in the standoff; both together 7.7 of 12 mm |
| GPS, M3 x 10 | cover 2.4 + board 1.0 = 3.4 | 6.6 mm in the arch, hole 8 mm |
| Guard, M3 x 6 above and M3 x 10 below | guard 2.8 / arm lug 6.0 | 3.2 + 4.0 = 7.2 of the 8 mm standoff |
| Outer arm, M2 x 12 | washer 0.3 + plate 2.4 + arm 6.5 + nut 1.6 | 10.8 of 12 mm |
| Left arch feet, M2 x 10 | 0.3 + 3.0 + 2.4 + 1.6 | 7.3 of 10 mm |
| Right side with the plug clamp | M2 x 12 with the arch foot, M2 x 10 without | nut in the clamp |
| Flow board, M2 x 8 | cover 4.8 + board 1.0 | 2.2 mm in the core |
| UWB level, M3 x 10 without head | grommet with FC and ring 4.6 | 2.7 mm in each standoff |
| UWB board and cover, M3 x 10 | cover leg 2.25 + board 1.0 = 3.3 | 6.7 mm in the upper standoff; with the headless screw 9.4 of 12 mm |

The model has pockets of 6.4 mm for nylon heads and 6.0 mm for nylon hexagons of 5.5 to 5.9 mm. **Measure heads, hexagons and the groove of the grommets before printing.**

**Spacer rings of the grommets.** The groove of the grommets on sale is 1.5 mm wide, the FC 1.0 mm thick. Without the ring (0.5 mm, printed) the board rattles and the
gyroscope measures it. Put the grommet into the FC, then the ring over its upper flange into the groove, above the board. If the groove measures something else, change
the height of the ring to groove minus 1.0 mm.

## 3. Magnetic rule

- **No steel in the stack and near the GPS compass:** nylon only. The FC compass is 7 mm from one stack screw.
- A2 stainless is allowed at arms, arch feet, clamp and flow board. Test the screws at the rear left corner with a magnet and use the ones that are hardly
  attracted. No carbon steel anywhere.
- Calibrate the compass on the finished drone, and again when a screw of the rear left corner was touched. Calibration removes the fixed
  field of a screw that moves with the sensor. It does not remove the field of the battery current.

## 4. Threadlocker

The steel nuts have no locking insert: threadlocker on each. Not the spring washers of a kit, they cut into the PETG.

## 5. The weak point: nylon holds the arms

One nylon M3 and one steel M2 hold each arm. The plate stops the arm upwards; only the screws stop it from sliding out. Hand
calculation: about 45 N on the nylon screw when the motor is pushed up with 20 N, against roughly 250 N for a new screw; less after heat and time.

- **Pull test before the first flight, on one arm:** three times the full thrust of one motor, upwards at the motor seat, one minute. Nothing may
  crack, slip or open.
- Check every nylon screw after the test, after the first flight, then every ten flights. Change them after a crash.
- If the test fails: brass M3 x 10 in the same holes. Not magnetic, about 3 g more for four.
