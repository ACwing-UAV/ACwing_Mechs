# ACwing tuning stand – source of the model

| File | What |
|---|---|
| `stand.py` | the parts and the assembly, build123d. All dimensions are at the top or in the function of the part |
| `check.py` | stops, hinge, play of the jaws, turning propellers up to ±25°, room for the drone in both positions, added inertia |

```bash
cad server start
cad run stand.py
```

```bash
uv run --with build123d --with cad==0.11.32 --with numpy python check.py "../../00 - Docs/01 - Mech_B1_Docs/STEP/ACwing_Mech_B1_outdoor.step"
```

Run the check also with `ACwing_Mech_B1_indoor_guard_B.step`. The last line must be `failed: 0`.
The printing check of `cad` reports the strips as thinner than 0.8 mm: they are thin on purpose.

If the arms, the motor positions or the propellers of Mech B1 change, run both checks again: the jaws follow the arm between 60 and 66 mm from the centre.

How to print and use it: [`00 - Docs/02 - Tuning_Stand_Docs`](../../00%20-%20Docs/02%20-%20Tuning_Stand_Docs/README.md).
