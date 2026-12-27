# Mech B1: all screws from two kits

The screws of the first parts list had no single supplier. Here the frame is adapted to two kits that can be
bought, instead of the other way round. **State: request for the 3D model.** The model is not in this repository
and has not been changed: every measure below comes from the thicknesses in the
[parts list](ACwing_Mech_B1_BoM.csv) and must be checked on it. Nothing has been printed or tested.

**Do not print P1, P2, P3, P4, P6, P7, P8 or P12 before the change.** P13 (guard post) and the brass sleeve H13 are no longer needed.

## What to buy

| Kit | Contents | Used for |
|---|---|---|
| **K1**, M2 stainless A2, 800 pieces: [screwsandmore.de](https://www.screwsandmore.de/it/m2-viti-brugola-set-800-pezzi-din-912-a2/912-2-box-2202) | DIN 912 M2 x 4, 6, 8, 10, 12 (40 each), 200 plain nuts, 200 washers, 200 spring washers | everything 30 mm or more from the FC compass |
| **K2**, M3 black nylon: [Adafruit 4685](https://www.adafruit.com/product/4685), also at DigiKey | screws M3 x 4 (80), x 6 (80), x 10 (40), 120 nuts, female-female standoffs 6, 8, 10 (20 each) and 12 mm (10), some male-female | everything near a compass, the stack, the guard posts |

One of each is enough for one outdoor and one indoor drone: 40 M3 x 10 against 35 needed at most, so buy a
second K2 for spares. The contents come from the shop pages: check them before paying.
Still to buy apart: FC grommets (H12), threadlocker that is safe on PETG and nylon, an M2 and an M3 tap.

**Rule:** no steel within 30 mm of the FC compass, or near the GPS compass. A2 becomes slightly magnetic when it is formed.

## Changes to the 3D model

| No. | Joint | Change | Check of the length |
|---|---|---|---|
| 1 | Stack, below (H1, H1b) | 3.2 mm holes in arm, plate and adapter. Head sunk 2 mm in the arm, so 3.0 mm are left. Adapter corner: floor 1.4 mm (was 5.1), then a hex pocket 2.0 mm deep that holds the standoff and stops it turning | 3.0 + 2.4 + 1.4 = 6.8, thread 3.2 mm. Standoff top 1.4 + 10 = 11.4 mm above the plate, as before (5.1 + 6 + washer 0.3) |
| 2 | Stack, above (H1c) | Cover leg under the head 3.0 mm (was 5.8), wider pocket for the M3 head; leg face at least 5 mm wide on the grommet; 3.2 mm hole. No sleeve | 3.0 + 3.8 = 6.8, thread 3.2 mm. Both screws together 6.4 of 10 mm |
| 3 | Outer arm screw, three corners (H2) | Hex pocket for the M2 nut, 2.0 mm deep, below the arm | 0.3 + 2.4 + 6.5 + 1.6 = 10.8 of 12 mm |
| 4 | Rear left corner (H2b, H4b) | 3.2 mm holes in arm, plate and arch foot. Hex pocket for the M3 nut, 4.0 mm deep, below the arm. The two rear arms become a left and a right one | arm: 2.4 + 4.5 + 2.4 = 9.3 of 10 mm; foot: 3 + 2.4 + 2.4 = 7.8 of 10 mm |
| 5 | Battery plug clamp (H3) | Screw ears 6.3 mm (was 7.8) | 0.3 + 6.3 + 2.4 + 1.6 = 10.6 of 12 mm |
| 6 | Guard (H8, H8b, H8c) | 3.2 mm holes in guard and arm lug, lug 6.0 mm thick; the 8 mm standoff replaces P13. Room for the screw head below the lug | above: 6 - 2.8 = 3.2 mm; below: 10 - 6.0 = 4.0 mm; together 7.2 of 8 mm |
| 7 | Flow board (H9) | None if the screws are 30 mm or more from the FC compass. If not, nylon M2 x 8 bought apart | as before |
| 8 | GPS board (H10) | Pilot in the arch pad at least 7 mm deep | 10 - 3.5 = 6.5 mm in the pad |

To be measured on the real kit first, because the shops do not give them: diameter and height of the nylon M3 heads, height of
the nylon nuts, width of the standoffs. Pockets 0.2 to 0.3 mm wider than the part.
The ESC screws (H11) are fixed when the ESC is chosen.

The adapter corner of change 1 is thin. The ESC with its four grommets hangs on it: if the corner bends by hand, make the
wall round the hex pocket thicker, not the floor.

If the ACwing ESC 4-in-1 later replaces the commercial one, the stack has to be computed again.

## The weak point: the stack in nylon also holds the arms

One nylon M3 screw per arm takes the place of a brass M2 one. By estimate it holds **less than half**, and nylon relaxes with time
and heat. At the rear left the outer screw is nylon too, so **that arm is held by nylon only**.

- The loads must pass through the arm saddles of the core. Check on the model that the arm fits without play and cannot turn
  or slide out with the screws only finger tight.
- Pull test before the first flight, on a spare arm at the **rear left**: thrust of one motor at full power, times 3, upwards at the
  motor seat, for one minute. Nothing may crack, slip or open.
- Tightness of every nylon screw after the test, after the first flight and then every ten flights. Change them after any crash.
- If the test fails: brass M3 x 10 in place of the nylon one, in the same holes. It is not magnetic; the four of the stack weigh about 3 g more.

## Order of work

1. Buy the kits and measure heads, nuts and standoffs.
2. Change the model, then print one rear left arm, one adapter and a corner of the core as a test.
3. Pull test. Only then print the rest.
