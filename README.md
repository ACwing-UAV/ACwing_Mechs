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
  <img alt="ACwing Mech B1 rev A, brushless 3.5 inch frame, outdoor version with GPS (path-traced render)" src="00%20-%20Docs/01%20-%20Mech_B1_Docs/Renders/ACwing_Mech_B1_outdoor.webp" width="720">
  <br>
  <em>Mech B1 rev A: brushless 3.5 inch frame for the rev A boards, outdoor version. Design only, not built yet. Path-traced render.</em>
</p>

**ACwing** is an open project for small multirotors. This repository holds the
mechanical design. The other parts of the project:

| Repository | What |
|---|---|
| [ACwing](https://github.com/ACwing-UAV/ACwing) | system repository: the three repositories below as submodules, compatible versions, releases |
| [ACwing_HW](https://github.com/ACwing-UAV/ACwing_HW) | PCBs: flight controller, 4-in-1 ESC, GPS, Flow |
| [ACwing_FW](https://github.com/ACwing-UAV/ACwing_FW) | firmware, PC tools, ACwing Pilot app |
| **ACwing_Mechs** | this repository |

## Interfaces with the electronics

The board outlines, holes and keep-outs are **produced by the hardware
repository** (its generator scripts write them); this repository consumes
them and never keeps a copy. Point to the file in `ACwing_HW` – or to the `hw/`
submodule of the system repository – from the CAD model or the README of the
part that uses it.

| Board | Outline, holes, keep-outs (DXF) | 3D model (STEP) |
|---|---|---|
| FC | [`ACwing_FC_mech_outline.dxf`](https://github.com/ACwing-UAV/ACwing_HW/blob/main/00%20-%20Docs/00%20-%20FC_Docs/ACwing_FC_mech_outline.dxf) | [`ACwing_FC.step`](https://github.com/ACwing-UAV/ACwing_HW/blob/main/00%20-%20Docs/00%20-%20FC_Docs/ACwing_FC.step) |
| ESC | [`ACwing_ESC_mech_outline.dxf`](https://github.com/ACwing-UAV/ACwing_HW/blob/main/00%20-%20Docs/01%20-%20ESC_Docs/ACwing_ESC_mech_outline.dxf) | [`ACwing_ESC.step`](https://github.com/ACwing-UAV/ACwing_HW/blob/main/00%20-%20Docs/01%20-%20ESC_Docs/ACwing_ESC.step) |
| GPS | [`ACwing_GPS_mech_outline.dxf`](https://github.com/ACwing-UAV/ACwing_HW/blob/main/00%20-%20Docs/02%20-%20GPS_Docs/ACwing_GPS_mech_outline.dxf) | [`ACwing_GPS.step`](https://github.com/ACwing-UAV/ACwing_HW/blob/main/00%20-%20Docs/02%20-%20GPS_Docs/ACwing_GPS.step) |
| Flow | [`ACwing_Flow_mech_outline.dxf`](https://github.com/ACwing-UAV/ACwing_HW/blob/main/00%20-%20Docs/03%20-%20FLOW_Docs/ACwing_Flow_mech_outline.dxf) | [`ACwing_Flow.step`](https://github.com/ACwing-UAV/ACwing_HW/blob/main/00%20-%20Docs/03%20-%20FLOW_Docs/ACwing_Flow.step) |

Rules for the mechanics, board by board: [`ACwing_revA_HANDOVER_MECH.md`](https://github.com/ACwing-UAV/ACwing_HW/blob/main/00%20-%20Docs/04%20-%20System_Docs/ACwing_revA_HANDOVER_MECH.md).

When a part depends on a board revision, write it in the part README
(for example "fits FC rev A, ACwing_HW commit `368a190`").

## Repository structure

Same convention as the other ACwing repositories: numbered top-level folders,
one folder per part family, `ACwing_<part>_<rev>` file names.

```
00 - Docs/            per release: print-ready files, BoM, print settings, renders, handoff notes, assembly instructions
01 - Frame/           frames, print meshes (today only the archived Frame_A1)
02 - Mounts/          mounts, battery trays, covers (today only for the archived Mech A1)
03 - Assembly/        native source of the model, one subfolder per release
```

The printed parts of Mech B1 are STEP files in `00 - Docs/01 - Mech_B1_Docs/STEP/Parts/`; the parts list gives material, orientation and
print settings. Each release keeps all its parts in its own document folder.

For every part keep: the **native CAD file**, a **STEP export** (the neutral
format the other repositories and the stack check read), and for printed parts
a **print file** (STEP, STL or 3MF) with material, layer height and orientation.

## Releases

| Release | Contents | Fits | Docs |
|---|---|---|---|
| **Mech B1 rev A** (in design, **nothing printed or built yet**) | brushless 3.5 inch frame: outdoor with GPS arches, indoor with propeller guard B (or C); UWB mount as an option | the rev A boards: FC, ESC, GPS, Flow (ACwing_HW `368a190`) | [`00 - Docs/01 - Mech_B1_Docs`](00%20-%20Docs/01%20-%20Mech_B1_Docs/README.md) · source [`03 - Assembly/ACwing_Mech_B1`](03%20-%20Assembly/ACwing_Mech_B1/README.md) |

```
00 - Docs/01 - Mech_B1_Docs/       README (build pack), BoM (csv), screw plan, STEP/ (parts, drones), Renders/
03 - Assembly/ACwing_Mech_B1/      model/ (native source, text), render/ (scripts of the pictures)
```

### Archive

**Mech A1**, the 1S drone with brushed motors, is **no longer developed** and does not fit the boards of today. Its files stay
for reference: start at [`00 - Docs/00 - Mech_A1_Docs`](00%20-%20Docs/00%20-%20Mech_A1_Docs/README.md). They are also in
`01 - Frame/Frame_A1`, in all folders of `02 - Mounts` and in `03 - Assembly/ACwing_Mech_A1`.

## Large files (Git LFS)

Native CAD files and print exports are binary: they are stored with
[Git LFS](https://git-lfs.com) (rules in [`.gitattributes`](.gitattributes)).
Install it once before cloning:

```
git lfs install
```

Without Git LFS, a clone gets small pointer files in place of the models.
STEP and DXF are text and stay in plain Git, so their changes show in diffs. The same holds for WebP pictures, Markdown,
CSV, JSON and the model source. Renders as PNG, GLB views and spreadsheets (XLSX) go to Git LFS.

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
