# ACwing Mech B1 rev A – source of the model

| Folder | What |
|---|---|
| `model/` | native source: one text file for each part (`*.part.txt`) and assembly (`*.asm.txt`), all dimensions as named parameters. Language: partdown 2, of the 3D Builds page on which the frame is designed. For any other CAD use the [STEP files](../../00%20-%20Docs/01%20-%20Mech_B1_Docs/STEP) |
| `render/` | scripts of the photorealistic pictures (Blender as a Python module) |

`main.asm.txt` shows everything side by side. `outdoor.asm.txt`, `indoor.asm.txt` (guard B), `indoor_c.asm.txt` (guard C) and `indoor_uwb.asm.txt` are the drones.
The boards are boxes of the real part sizes, taken from the STEP files of ACwing_HW at commit `8a38cac`.

**ESC:** taken from the file of commit `d9e2c88`. The file at `8a38cac` lacked 53 parts (MOSFETs, shunts, drivers, coils and others) because of an export error, corrected by
[ACwing_HW #53](https://github.com/ACwing-UAV/ACwing_HW/pull/53). The corrected file has the same bodies within 0.06 mm: nothing changes for the frame.

## Pictures

1. `maps.py` and `marks.py` of `ACwing_HW/99 - Tools/render` make the surface of each board from its Gerber files.
2. `step2mesh.py` turns the STEP file of a board into coloured meshes. Needs `cadquery-ocp` 7.9.
3. `shot.py` puts frame and boards together and renders one view. Needs `bpy` 5.3. About 5 minutes for 1600 pixels on two cores.
4. `shot.py` reads the frame as a mesh file (`.json`) that is exported from the 3D Builds page. The paths at the top of the scripts are those of the machine
   on which they ran: change them first.
