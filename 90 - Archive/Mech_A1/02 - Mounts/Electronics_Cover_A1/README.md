# Electronics cover A1

> **ARCHIVED: Mech A1 is no longer developed.** The current frame is [Mech B1](../../../../00%20-%20Docs/01%20-%20Mech_B1_Docs/README.md).
> The boards called FC rev A, ESC 1S rev A and GPS rev A on this page are the old ones, in `90 - Archive` of ACwing_HW.
> Mech A1 does **not** fit the rev A boards of today. Folder paths on this page start at `90 - Archive/Mech_A1/`.

A translucent PLA canopy over the electronics stack, with the ACwing logo engraved in the roof. Fits ESC 1S rev A + FC rev A
(indoor) or ESC 1S rev A + FC rev A + GPS rev A (GPS option), all boards **1.0 mm**. Redrawn on 2026-11-08 to follow the
frame; since **2026-11-12** it has a flat roof with a 45° chamfer and prints roof-down without supports (the 45° line
comes back in the bulge of the wave guards).

| File | Variant | Size (board axes) | Height (frame z) | Mass (PLA, solid) | Stack screws |
|---|---|---|---|---|---|
| `ACwing_Cover_A1_indoor.stl` | ESC + FC | 52 × 52 mm, concave sides | z 6.2 → 11.3 | 2.79 g | 4 × M2 × 14 ISO 7380 |
| `ACwing_Cover_A1_gps.stl` | ESC + FC + GPS | 52 × 52 mm, concave sides | z 6.2 → 21.25 | 4.27 g | 4 × M2 × 25 ISO 7380 |

> **Rev M (2026-11-15).** The electronics stack sits **4.5 mm higher** (S0 spacers) so that the ESC USB-C stays free for
> charging. The cover shape is unchanged; it is mounted 4.5 mm higher (indoor z 10.7 → 15.8, GPS z 10.7 → 25.75) with
> **M2 × 18** (indoor) / **M2 × 30** (GPS) stack screws. The meshes below stay at the rev R height; the assembly applies
> the offset. Checks with the cover (handoff §15): FC 1.36 mm, plug housings 0.52 mm, cable A 0.51 mm, ESC USB-C plug 3.55 mm,
> frame and propeller discs > 6 mm.
>
> **Update 2026-11-18 (kit screws).** Counterbores Ø4.0 → **Ø4.4** (kit button heads and nylon DIN 84 heads, dk 3.8) and
> posts Ø5.0 → **Ø6.0** (0.8 mm wall around the counterbore); indoor seat **0.4 mm higher** for the **M2 × 20 nylon**
> stack screws (no M2 × 18 in the kits): seat z 14.3, tip z −5.7, 3 mm in the insert, 0.5 mm above the T800 tray wall.
> Mass indoor 2.9 g, GPS 4.5 g. Checks: FC 1.04 mm (was 1.36), housings 0.52 mm, GPS 0.09 mm (unchanged).

The meshes are in assembly position (frame coordinates: z = 0 propeller plane, +Y forward). (rev R stack height) The print files, on z = 0,
are written by the assembly macro to `00 - Docs/00 - Mech_A1_Docs/Prints/`.

## Shape

- **Plan.** The 52 mm square aligned with the boards (45° to the frame), R7 corners. Each side is **concave**: an arc
  28 mm from the motor axis it faces, 0.5 mm outside the propeller disc, like the deck between the guard rings.
- **Roof.** Flat (2026-11-12; crowned +0.7 mm before), with a **1.8 mm 45° chamfer** into the walls; the walls taper
  0.7 mm toward the roof. Wall and roof 0.8 mm (2 lines of 0.4 mm).
- **Skirt.** Its lower edge is a wave: low at the four corners (z 6.2), high at the side centres (z 9.0 indoor, 17.0 GPS),
  with the smoothstep curve that the S ribbon of the wave guards also follows. The plugs and cables on the board edges stay under the high part.
- **LEDs.** The FC RGB LEDs at the front and rear corner tips show under the skirt.
- **USB-C.** Notch at the frame +X corner for the FC USB-C plug. The ESC USB-C plug (6 mm lower) passes under the
  cover. One plug at a time (the two overmolds overlap, HW handoff §0.19).
- **Posts.** Four Ø5 posts on the 20 × 20 stack columns.
  - Indoor: they sit on the upper damping balls (z 7.43).
  - GPS: they sit on the GPS board (z 12.0) with a Ø3.8 foot, 3.2 mm tall, that clears GPS J1 / J2; full Ø5 above it.
  - Each has a Ø2.3 bore and a Ø4.0 counterbore for the ISO 7380 head (dk 3.5, k 1.1). Head seat z 9.4 indoor
    (head 0.8 mm below the roof), z 20.0 GPS.
- **Logo.** ACwing logo from the ACwing_HW footprint `ACwing_Logo_Full_10mm`, 24 mm wide, **engraved 0.4 mm** in the flat
  roof (2026-11-12; raised 0.6 mm before), aligned with the frame (front = +Y), 1 mm away from the counterbores. Printed on
  the bed side, it takes the texture of the plate.

## Dimensions: where they come from

- **Roof.** Indoor roof underside z 10.5: 1.5 mm above the tallest FC part (L3, z 9.0) and above the top of the FC
  USB-C notch (plug top z 9.83). GPS: 2.25 mm above the SAM-M10Q (z 18.2), as needed by the M2 × 25 screw.
- **Screws.** Head in the counterbore, tip 2.6 mm (indoor, z −4.6) or 3.0 mm (GPS, z −5.0) into the 3 mm boss insert,
  never past the insert seat (z −5.4), clear of the battery.
- **Clearances** (checks 2026-11-12): FC 1.4 mm, plug housings 0.5 mm, cable A 0.5 mm.

## Print

- Translucent (natural) PLA, 0.4 mm nozzle, 0.12–0.16 mm layers, 2 perimeters (walls fully solid), 5–6 top layers.
- Print it **roof down** (as exported since 2026-11-12): the flat roof on the bed, the chamfer and the walls rise at 45°
  or steeper, the skirt arches are the top of the print. **No supports.**
- Smooth PEI plate for a glossy roof, textured PEI for a matte one; the engraved logo reads either way.
- For a clearer finish: slow outer wall, 215–220 °C.

## Use

The cover is part of the stack clamp: the four stack screws go through it, and the screw lengths are chosen for it.
Without the cover: M2 × 12 with a 0.3 mm washer on the upper ball (indoor, tip z −4.3), or M2 × 16 from the GPS top
(tip z −4.0).
