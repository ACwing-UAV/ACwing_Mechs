"""Checks of the stand: free parts, turn to the stops, room round the drone, inertia it adds.
Run: uv run --with build123d --with cad==0.11.32 --with numpy python check.py <STEP file of the drone, outdoor or indoor>"""
import sys

import numpy as np
import build123d as bd

import stand as s

bad = 0


def check(ok, text):
    global bad
    bad += not ok
    print("ok  " if ok else "FAIL", text)


def common(a, b):
    c = a & b
    if c is None:
        return 0.0
    return sum(x.volume for x in c.solids()) if hasattr(c, "solids") else 0.0


def leaves(c):
    kids = getattr(c, "children", None)
    if kids and not any((k.label or "").startswith("solid") for k in kids):
        for k in kids:
            yield from leaves(k)
    else:
        yield c


post = s.post_local()
# without the strips the hinge falls into two parts
p2 = post - s.sector(0, 19.9, 0, 359.9, s.POST_T + 1)
parts = sorted((x for x in p2.solids() if x.volume > 50), key=lambda x: x.volume)   # not the stubs of the strips
check(len(parts) == 2, f"only the strips join hub and post ({len(parts)} parts without them)")
hub, frame = parts[0], parts[-1]
for a in (-25, -24, -12, 12, 24, 25):
    v = common(bd.Rot(0, 0, a) * hub, frame)
    check(v < 1.0, f"hub at {a:+d} deg: {v:.2f} mm3 in the post")
v = common(bd.Rot(0, 0, 27) * hub, frame)
check(v > 5, f"stop: at 27 deg {v:.0f} mm3, so it stops before")
for d in ((0, 3, 0), (0, -2, 0), (2, 0, 0)):
    check(common(bd.Pos(*d) * hub, frame) > 1, f"hub pushed by {d}: caught by the post")

# the two strips bent at the stop: each is a part of a circle, from the fixed end (above) to the hub
def bent(side, deg, n=400):
    al, th, half = np.radians(-side * s.STRIP_A), np.radians(deg), s.STRIP_L / 2
    a = np.array([-np.sin(al), np.cos(al)]) * half                          # fixed end
    d, u = -a / half, np.linspace(0, 1, n)
    nrm = np.array([-d[1], d[0]])
    end = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]]) @ -a
    e = end - a
    q0, q1 = a + d * half * 2 * u[:, None], 0
    lx, ly = e @ d, e @ nrm                                                 # cubic with the slopes of the two blocks
    w = ly * (3 * u ** 2 - 2 * u ** 3) + np.tan(th) * lx * (u ** 3 - u ** 2)
    return a + np.outer(lx * u, d) + np.outer(w, nrm), (u - 0.5) * s.STRIP_L


for deg in (0, 12, 25):
    (p, sp), (q, sq) = bent(1, deg), bent(-1, deg)
    dist = np.linalg.norm(p[:, None] - q[None], axis=2)
    low = dist[:, np.abs(sq) > 3].min() - s.STRIP_T                         # height 0 to 5: the other strip starts 3 mm from the middle
    high = dist[np.abs(sp) > 6].min() - s.STRIP_T                           # above 5: this one starts 6 mm from the middle
    check(min(low, high) > 0.3, f"strips at {deg} deg: {min(low, high):.2f} mm between them")

# the drone in the jaws, both positions
drone = bd.import_step(sys.argv[1])
c = s.cradle_body()
cradles = [c, bd.Rot(0, 0, 180) * c]
posts = [s.to_post(frame), bd.Rot(0, 0, 180) * s.to_post(frame)]
base_half = s.base_body()
other = bd.Rot(0, 0, 180) * base_half
check(common(base_half, other) < 0.01, "halves of the base share nothing")
check(common(base_half, bd.Pos(0, -0.7, 0) * other) > 1, "halves pulled apart by 0.7: the dovetails hold")
base = base_half + other
hubs = [s.to_post(hub), bd.Rot(0, 0, 180) * s.to_post(hub)]
for name, turn in (("roll", 0), ("pitch", 90)):
    near = [(x.label, bd.Rot(0, 0, turn) * x) for x in leaves(drone)]
    worst = 0
    for label, x in near:
        for q in cradles + hubs:
            v = common(x, q)
            if v > 0.05:
                print("    ", name, label, f"{v:.1f} mm3 in the cradle")
                worst = max(worst, v)
    check(worst < 0.5, f"{name}: nothing of the drone in the cradle (largest {worst:.2f} mm3)")
    for a in (-25, 25):
        ax = bd.Axis((0, 0, s.AXIS_Z), (0, 1, 0))
        w = max(common(x.rotate(ax, a), q) for _, x in near for q in posts + [base])
        check(w < 0.01, f"{name} at {a:+d} deg: drone and posts or base share {w:.2f} mm3")
for a in (-25, 0, 25):
    ax = bd.Axis((0, 0, s.AXIS_Z), (0, 1, 0))
    w = max(common(q.rotate(ax, a), p) for q in cradles for p in posts)
    check(w < 0.01, f"cradle at {a:+d} deg against the posts: {w:.2f} mm3")

# the jaws hold: the drone cannot go up, down, left or right, and a cradle cannot go further in
arms = [x for x in leaves(drone) if (x.label or "").startswith("Lite arm")]
check(len(arms) == 4, f"{len(arms)} arms found")
for d in ((0, 0, 0.5), (0, 0, -0.5), (1, 0, 0), (-1, 0, 0)):
    check(sum(common(bd.Pos(*d) * x, q) for x in arms for q in cradles) > 0.3, f"arms pushed by {d}: held by the jaws")
check(sum(common(x, bd.Pos(0, -0.5, 0) * c) for x in arms) > 0.3, "cradle pushed in by 0.5: presses on the arms")

# the wedge pulls: it touches the boss on the side of the drone and the cradle on the side of the post
w = bd.Pos(-10, s.POST_IN - 6.8, s.AXIS_Z - 24.5) * bd.mirror(s.bar_wedge_body(), about=bd.Plane.XZ)
deeper = bd.Pos(-6, 0, 0) * w                                                # driven 6 mm further
check(common(w, hubs[0]) + common(w, c) < 0.5, "wedge fits")
check(common(deeper, hubs[0]) > 0.5 and common(bd.Pos(0, -0.3, 0) * deeper, c) < 0.5, "wedge driven in: presses on the boss, towards the drone")
check(common(hubs[0], c) < 0.01, "hub and cradle share nothing")

cable = [bd.Rot(0, 0, 90) * x for x in leaves(drone) if "XT30" in (x.label or "")]
gap = min(x.distance_to(q) for x in cable for q in cradles)
check(gap > 1.5, f"pitch: battery cable to the cradle: {gap:.1f} mm")

# turning propellers: whole discs, 1 mm larger than the propeller, tilted up to the stops
discs = [bd.Pos(x, y, 2.5) * bd.Cylinder(44.45 + 1, 7) for x in (-60.5, 60.5) for y in (-60.5, 60.5)]
for a in (-25, -15, 0, 15, 25):
    ax = bd.Axis((0, 0, s.AXIS_Z), (0, 1, 0))
    w = max(common(x.rotate(ax, a), q) for x in discs for q in posts + [base])
    check(w < 0.01, f"turning propellers at {a:+d} deg against posts and base: {w:.2f} mm3")
w = max(common(x, q) for x in discs for q in cradles + hubs)
check(w < 0.01, f"turning propellers against cradle and hub: {w:.2f} mm3")
gap = min(x.rotate(bd.Axis((0, 0, s.AXIS_Z), (0, 1, 0)), a).distance_to(q) for a in (-25, 0, 25) for x in discs[1::2] for q in posts[:1]) + 1
check(gap > 8, f"propeller tips to the post: {gap:.1f} mm")

# what turns with the drone; 0.55: part of the volume that is filled with 3 walls and 20 %
rho = 1.27e-6 * 0.55
m = J = mz = 0
for q in cradles + hubs:
    r = rho if q in cradles else 1.27e-6
    g = q.center(bd.CenterOf.MASS)
    I = np.array(q.matrix_of_inertia)[1][1]
    m += r * q.volume
    J += r * (I + q.volume * ((g.X) ** 2 + (g.Z - s.AXIS_Z) ** 2))
    mz += r * q.volume * (g.Z - s.AXIS_Z)
print(f"turning parts: {m * 1e3:.1f} g, J {J * 1e-6:.2e} kg m2, centre {mz / m:.1f} mm from the axis")
for n, b in (("post", post), ("cradle", c), ("base half", base_half)):
    bb = b.bounding_box().size
    print(f"{n}: {b.volume / 1000:.1f} cm3, {bb.X:.0f} x {bb.Y:.0f} x {bb.Z:.0f} mm")
print("failed:", bad)
sys.exit(bad > 0)
