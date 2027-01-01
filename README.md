<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/ACwing-UAV/ACwing/main/brand/ACwing_logo_white.png">
    <img alt="ACwing" src="https://raw.githubusercontent.com/ACwing-UAV/ACwing/main/brand/ACwing_logo_black.png" width="260">
  </picture>
</p>

<h1 align="center">ACwing – mechanics</h1>

<p align="center">
  Frames, mounts and printed parts for the ACwing multirotors<br>
  by Andrea Cirillo
</p>

---

<p align="center">
  <img alt="ACwing Mech A1 rev M, 1S indoor drone with the modular frame (guard baskets, motor cups), battery + flow tray T400 and the translucent electronics cover (path-traced render)" src="00%20-%20Docs/00%20-%20Mech_A1_Docs/Renders/ACwing_Mech_A1_T400_drone_raytrace.png" width="720">
  <br>
  <em>Mech A1 rev M: modular frame printed without supports, tray T400, the rev A stack (ESC 1S + FC, 1.0 mm) and the
  translucent electronics cover. Path-traced render (Blender Cycles, one light).</em>
</p>

<p align="center">
  <img alt="ACwing Mech B1 rev A, brushless 3.5 inch frame, outdoor version with GPS (path-traced render)" src="00%20-%20Docs/01%20-%20Mech_B1_Docs/Renders/ACwing_Mech_B1_outdoor.webp" width="720">
  <br>
  <em>Mech B1 rev A: brushless 3.5 inch frame for the rev A boards, outdoor version. Design only, not built yet. Path-traced render.</em>
</p>

**ACwing** is an open project for small multirotors. This repository holds the
mechanical design. The other parts of the project:

| Repository | What |
|---|---|
| [ACwing](https://github.com/ACwing-UAV/ACwing) | system repository: the three repositories below as submodules, compatible versions, releases |
| [ACwing_HW](https://github.com/ACwing-UAV/ACwing_HW) | PCBs: flight controller, ESC 1S, GPS, Flow |
| [ACwing_FW](https://github.com/ACwing-UAV/ACwing_FW) | firmware, PC tools, ACwing Pilot app |
| **ACwing_Mechs** | this repository |

## Interfaces with the electronics

The board outlines, holes and keep-outs are **produced by the hardware
repository** (its generator scripts write them); this repository consumes
them and never keeps a copy. Point to the file in `ACwing_HW` – or to the `hw/`
submodule of the system repository – from the CAD model or the README of the
part that uses it.

| Interface | Source in ACwing_HW |
|---|---|
| FC outline, holes (DXF) | [`00 - Docs/00 - FC_Docs/ACwing_FC_A_outline.dxf`](https://github.com/ACwing-UAV/ACwing_HW/blob/main/00%20-%20Docs/00%20-%20FC_Docs/ACwing_FC_A_outline.dxf) |
| Flow board outline (DXF) | [`00 - Docs/03 - FLOW_Docs/ACwing_Flow_A_mech_outline.dxf`](https://github.com/ACwing-UAV/ACwing_HW/blob/main/00%20-%20Docs/03%20-%20FLOW_Docs/ACwing_Flow_A_mech_outline.dxf) |
| Board 3D models (STEP) | `00 - Docs/<board>_Docs/<board>.step` |
| Stack, handoff and frame answers | [`00 - Docs/04 - System_Docs`](https://github.com/ACwing-UAV/ACwing_HW/tree/main/00%20-%20Docs/04%20-%20System_Docs) |

When a part depends on a board revision, write it in the part README
(for example "fits FC rev A, layout 2026-10-24").

## Repository structure

Same convention as the other ACwing repositories: numbered top-level folders,
one folder per part family, `ACwing_<part>_<rev>` file names.

```
00 - Docs/            per release: print-ready files, BoM, print settings, renders, handoff notes, assembly instructions
01 - Frame/           frames, one subfolder per revision (Frame_A1, …)
02 - Mounts/          board mounts, battery holders, sensor brackets
03 - Assembly/        assembly macros, one subfolder per release, with the non-printed reference parts
```

The print-ready files of a release are **generated** by its assembly macro into `00 - Docs/<release>_Docs/Prints/`
(oriented for printing, on z = 0) from the source meshes in `01 - Frame/` and `02 - Mounts/`.

For every part keep: the **native CAD file**, a **STEP export** (the neutral
format the other repositories and the stack check read), and for printed parts
the **STL/3MF** with material, layer height and orientation.

## Releases

| Release | Contents | Fits | Docs |
|---|---|---|---|
| **Mech A1** | modular frame A1 (body, 4 guard baskets, 4 motor cups; rev M 2026-11-15, printed without supports), battery + flow trays T400 / T800 / T1200, stack spacers, TPU motor sleeves, translucent electronics cover | ESC 1S rev A, FC rev A (layout 2026-11-08, 1.0 mm boards), Flow rev A, GPS rev A (option); frame RM 52 with the wave guards (print-first, 2026-11-12) | [`00 - Docs/00 - Mech_A1_Docs`](00%20-%20Docs/00%20-%20Mech_A1_Docs/README.md) · macro [`03 - Assembly/ACwing_Mech_A1`](03%20-%20Assembly/ACwing_Mech_A1/README.md) |
| **Mech B1 rev A** (design complete, **nothing printed or built yet**) | brushless 3.5 inch frame: outdoor with GPS arches, indoor with propeller guard B (or C); UWB mount as an option | the rev A boards: FC, ESC, GPS, Flow (ACwing_HW `368a190`) | [`00 - Docs/01 - Mech_B1_Docs`](00%20-%20Docs/01%20-%20Mech_B1_Docs/README.md) · source [`03 - Assembly/ACwing_Mech_B1`](03%20-%20Assembly/ACwing_Mech_B1/README.md) |

```
00 - Docs/00 - Mech_A1_Docs/       README (print + build guide), BoM (xlsx/csv), Prints/, STEP/, Renders/, Checks/, design notes
00 - Docs/01 - Mech_B1_Docs/       README (build pack), BoM (csv), screw plan, STEP/ (parts, drones), Renders/
01 - Frame/Frame_A1/               ACwing_Frame_A1_body.stl, _basket_<pos>.stl, _cup_<pos>.stl
02 - Mounts/Battery_Trays_A1/      ACwing_Tray_A1_T400/T800/T1200.stl
02 - Mounts/Stack_Spacers/         ACwing_Stack_Spacers_A1_S0x4_S1x4_S2x4.stl
02 - Mounts/Electronics_Cover_A1/  ACwing_Cover_A1_indoor.stl, ACwing_Cover_A1_gps.stl
02 - Mounts/Motor_Sleeves/         ACwing_Motor_Sleeve_A1_x4.stl
03 - Assembly/ACwing_Mech_A1/      ACwing_Mech_A1.FCMacro, ACwing_Mech_A1_data.json, reference/ (motors, props, leads)
03 - Assembly/ACwing_Mech_B1/      model/ (native source, text), render/ (scripts of the pictures)
```

## Large files (Git LFS)

Native CAD files and print exports are binary: they are stored with
[Git LFS](https://git-lfs.com) (rules in [`.gitattributes`](.gitattributes)).
Install it once before cloning:

```
git lfs install
```

Without Git LFS, a clone gets small pointer files in place of the models.
STEP and DXF are text and stay in plain Git, so their changes show in diffs. Renders of B1 are WebP and stay in plain Git. Renders (PNG), GLB views and
spreadsheets (XLSX) go to Git LFS as well; Markdown, CSV, JSON and the FreeCAD macros are plain text.

## License

The ACwing mechanics are open hardware, licensed under the
[CERN Open Hardware Licence Version 2 – Strongly Reciprocal](LICENSE) (**CERN-OHL-S-2.0**).
This covers the CAD models, STEP/STL/DXF exports, FreeCAD data, renders and documentation.
The FreeCAD macros (`*.FCMacro`) and Python scripts are licensed under the [GNU GPL v3.0 or later](LICENSE-GPL-3.0).

You may use, study, modify, print and sell the parts. If you distribute modified designs, or products made from
them, you must make the modified sources available under the same licence.

Source location: <https://github.com/ACwing-UAV/ACwing_Mechs>

The ACwing name and logo identify the original project: you may keep them on unmodified parts, but please remove
them from modified designs so they are not mistaken for official ACwing parts.

## Author

**Andrea Cirillo** – ACwing mechanical design.
