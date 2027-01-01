# Archive

Frames that are no longer developed. They stay for reference: do not print them for the boards of today. The current frame is
[Mech B1](../00%20-%20Docs/01%20-%20Mech_B1_Docs/README.md).

| Folder | Frame | Fits | Replaced by |
|---|---|---|---|
| [`Mech_A1`](Mech_A1/00%20-%20Docs/00%20-%20Mech_A1_Docs/README.md) | 1S drone, brushed motors 8520, modular frame rev M with battery trays | the archived boards FC rev A (40 x 40 mm), ESC 1S and GPS rev A, in `90 - Archive` of ACwing_HW | Mech B1 |

`Mech_A1` keeps its old inner layout (`00 - Docs`, `01 - Frame`, `02 - Mounts`, `03 - Assembly`), so links and paths inside it still
work. The FreeCAD macro finds the printed parts there as before. It does **not** find the board models any more: they moved in
ACwing_HW too. Without them it leaves the boards out. To see them, change `HW_FILES` and `HW_DIR` at the top of the macro.
