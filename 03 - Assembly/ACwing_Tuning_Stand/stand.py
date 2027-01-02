"""ACwing tuning stand for Mech B1: one axis free, everything printed.

Coordinates are those of the drone model (ACwing_Mech_B1_outdoor.step): x right, y nose, z up, plate top at z = -12.6.
The drone turns about a line parallel to y at z = AXIS_Z. Turned by 90 degrees in the same jaws, the free axis is pitch.

Run: cad run stand.py
Check: cad model dfm "$ID" --process printing --technology fdm --build-volume 256,256,256
"""
import math

import build123d as bd
from cad import model, step

AXIS_Z = -9.0          # between the centres of mass of the versions: -5 outdoor, about -14 indoor
HEIGHT = 200.0         # axis over the table
POST_T = 14.0          # thickness of a post, width of the strips
POST_IN = 119.0        # inner face of a post; the turning propellers reach 105, guard B 114.1
STRIP_L = 40.0         # free length of a strip, crossing at its middle
STRIP_T = 0.45         # one line of a 0.4 mm nozzle
STRIP_A = 30.0         # degrees from the vertical
R_HUB, GAP = 30.0, 1.5 # hub, and how far it can be pushed before it rests on the post
STOP = 25.0            # degrees
BASE_T = 14.0
FOOT_U = 50.0          # feet of a post, from the axis
CUP_Z = -39.0          # lower face of the cradle
FIT = 0.2              # gap per side of joints that a wedge closes
WHITE, BLACK, ORANGE = "#f2f3f0", "#24282d", "#e8641b"


def polar(r, deg):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


def sector(r1, r2, a1, a2, h):
    """ring sector between two angles, seen in the plane of the post"""
    n = max(2, int(abs(a2 - a1) / 3))
    ang = [a1 + (a2 - a1) * i / n for i in range(n + 1)]
    out = r2 / math.cos(math.radians((a2 - a1) / n / 2))
    pts = [polar(out, a) for a in ang]
    pts += [polar(r1 * 0.999, a) for a in reversed(ang)] if r1 > 0 else [(0, 0)]
    s = bd.extrude(bd.make_face(bd.Polyline(*pts, close=True)), h)
    return s & bd.Cylinder(r2, h, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)) - (
        bd.Cylinder(r1, h, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)) if r1 > 0 else bd.Part())


def block(x1, x2, y1, y2, z1, z2):
    return bd.Pos((x1 + x2) / 2, (y1 + y2) / 2, (z1 + z2) / 2) * bd.Box(x2 - x1, y2 - y1, z2 - z1)


def prism(pts, h):
    return bd.extrude(bd.make_face(bd.Polyline(*pts, close=True)), h)


def strip(side):
    """one strip of the hinge. They cross without touching: one is low in the middle, the other stands on a gable over it"""
    L = STRIP_L + 2.0                                   # 1 mm inside the blocks at both ends
    s = block(-STRIP_T / 2, STRIP_T / 2, -L / 2, L / 2, 0, POST_T)
    if side > 0:
        s -= block(-1, 1, -6, 6, 5.0, POST_T + 1)
    else:
        side_view = bd.Plane(origin=(-1, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))
        s -= bd.extrude(side_view * bd.make_face(bd.Polyline((-3, -1), (3, -1), (3, 5.5), (0, 8.5), (-3, 5.5), close=True)), 2)
    return bd.Rot(0, 0, side * STRIP_A) * s


def post_local():
    """as printed: outer face on the bed, axis at the origin, v up in the picture"""
    top = 42.0
    r_in = R_HUB + GAP
    r_s = STRIP_L / 2
    # two legs and a ring
    legs = bd.Part()
    foot_v = -(HEIGHT - BASE_T)
    for s in (-1, 1):
        legs += prism([(s * 24, -22), (s * 41.5, -6), (s * (FOOT_U + 9), foot_v), (s * (FOOT_U - 9), foot_v)], POST_T)
    tie = block(-FOOT_U, FOOT_U, -128, -116, 0, POST_T)
    ring = bd.Cylinder(top, POST_T, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))
    frame = legs + ring - bd.Cylinder(r_in, POST_T * 3)
    # fixed part of the hinge, from above
    neck = sector(r_s, 23.0, 90 - 43, 90 + 43, POST_T) + sector(22.5, top - 2, 60 + 0.5, 120 - 0.5, POST_T)
    # moving part: block below, two horns that keep it in the ring and meet the neck at the stops
    hub = sector(r_s, R_HUB, -90 - 43, -90 + 43, POST_T) + sector(24.0, R_HUB, -215, 35, POST_T)
    boss = block(-7, 7, -27, -18, 0, POST_T + 17)
    # raised seat: the cradle rests on the hub and not on the ring
    seat = block(-10, 10, -28, -12, POST_T - 1, POST_T + 1.0) & bd.Cylinder(R_HUB - 0.5, 60)
    hub += boss + (seat - bd.Cylinder(STRIP_L / 2, 60))
    # wedge through the boss: see cradle()
    hub -= block(-8, 8, -24.7, -20.3, POST_T + 6.0, POST_T + 12.6)
    # lock: a round key half in the hub, half in the ring
    key = bd.Pos(0, -(R_HUB + GAP / 2), 0) * bd.Cylinder(3.0, POST_T * 3)
    hub -= key
    frame -= key
    for s in (-1, 1):
        u1, u2 = sorted((s * (FOOT_U - 9), s * (FOOT_U + 9)))
        frame += block(u1, u2, foot_v - BASE_T + 1.0, foot_v + 0.1, 0, POST_T)
        frame += block(u1, u2, foot_v - BASE_T + 1.0, foot_v - BASE_T + 6.0, 0, POST_T + 4.0)
    body = frame + tie + neck + hub + strip(1) + strip(-1)
    return body


def to_post(shape):
    """from the bed of the post to its place at the nose"""
    return bd.Plane(origin=(0, POST_IN + POST_T, AXIS_Z), x_dir=(1, 0, 0), z_dir=(0, -1, 0)) * shape


@model
def post():
    p = post_local()
    assert len(p.solids()) == 1, len(p.solids())
    p.label, p.color = "post with hinge", WHITE
    return p


def jaw(s):
    """takes the arm from outside: floor under it, and a 45 degree face that presses on its upper edge"""
    def floor_z(r):
        return -15.0 - 8.5 + (r - 57.0) * 3.5 / 18.0
    r1, r2 = 60.0, 66.0
    pl = bd.Plane(origin=(0, 0, 0), x_dir=(-s * math.sqrt(0.5), math.sqrt(0.5), 0), z_dir=(s * math.sqrt(0.5), math.sqrt(0.5), 0))
    flip = 1 if s > 0 else -1
    # section across the arm: q to the outside, z up
    up = pl.to_local_coords(bd.Vector(0, 0, 1)) - pl.to_local_coords(bd.Vector(0, 0, 0))
    sg = up.Y
    low = floor_z(r2)
    pts = [(-4.5, CUP_Z), (19, CUP_Z), (19, -13.0), (2.5, -13.0), (5.7, -16.2), (5.7, low), (-4.5, low)]
    body = bd.Plane(origin=pl.origin + pl.z_dir * r1, x_dir=pl.x_dir, z_dir=pl.z_dir) * bd.extrude(
        bd.make_face(bd.Polyline(*[(q, sg * z) for q, z in pts], close=True)), r2 - r1)
    # the floor follows the slope of the arm
    side = bd.Plane(origin=(0, 0, 0), x_dir=(s * math.sqrt(0.5), math.sqrt(0.5), 0), z_dir=pl.x_dir)
    sz = side.to_local_coords(bd.Vector(0, 0, 1)).Y
    cut = bd.extrude(side * bd.make_face(bd.Polyline((r1 - 1, sz * floor_z(r1 - 1)), (r2 + 1, sz * floor_z(r2 + 1)), (r2 + 1, sz * (low + 1)),
                                                     (r1 - 1, sz * (low + 1)), close=True)), 5.7, both=True)
    return body - cut


def cradle_body():
    """half that holds the two arms at the nose; lower face on the bed"""
    top = -21.0
    beam = block(-47, 47, 57, 67, CUP_Z, top)
    bar = block(-11, 11, 60, POST_IN - 1.0, CUP_Z, top)
    body = beam + bar
    for s in (-1, 1):
        body += jaw(s) - block(-60, 60, 67, 120, -60, 20)
        # a 1 euro coin on edge, on one side at a time: known torque for the measurement of the spring
        body -= bd.Pos(s * 34, 62, CUP_Z + 2.5 + 11.9) * bd.Rot(90, 0, 0) * bd.Cylinder(11.9, 2.7)
        body -= block(s * 34 - 11.9, s * 34 + 11.9, 62 - 1.35, 62 + 1.35, CUP_Z + 14.4, 0)
    # socket for the boss of the hub, and its wedge
    z1, z2 = AXIS_Z - 27, AXIS_Z - 18
    body -= block(-7 - FIT, 7 + FIT, POST_IN - 18, 120, z1 - FIT, z2 + FIT)
    body -= block(-20, 20, POST_IN - 13.5, POST_IN - 6.8, AXIS_Z - 24.7, AXIS_Z - 20.3)
    return body


@model
def cradle():
    c = cradle_body()
    assert len(c.solids()) == 1, len(c.solids())
    c.label, c.color = "cradle half", ORANGE
    return c


def mortise(s):
    """foot of a post: goes in outside, slides in under the lip, a wedge keeps it there"""
    z0 = AXIS_Z - HEIGHT
    x1, x2 = sorted((s * (FOOT_U - 9 - FIT), s * (FOOT_U + 9 + FIT)))
    y_out = POST_IN + POST_T
    return block(x1, x2, POST_IN - 0.01, y_out + 4.8, z0 - 1, z0 + BASE_T + 1) + block(x1, x2, POST_IN - 4.4, POST_IN + 1, z0 - 1, z0 + 6.4)


def dovetail(gap):
    """tongue at the end of a beam, points to -y; dropped in from above"""
    g = gap
    return prism([(-2.8 - g, 1), (-2.8 - g, 0), (-6.0 - g, -9 - g), (6.0 + g, -9 - g), (2.8 + g, 0), (2.8 + g, 1)], 10)


def base_body():
    """half of the base, nose side. The other half is the same part turned by 180 degrees"""
    z0 = AXIS_Z - HEIGHT
    y_end = POST_IN + POST_T + 9.0
    b = block(-66, 66, POST_IN - 11.0, y_end, z0, z0 + BASE_T)
    for s in (-1, 1):
        x1, x2 = sorted((s * 42.0, s * 58.0))
        b += block(x1, x2, 0, POST_IN - 10.0, z0, z0 + 10)
        b -= mortise(s)
    b += bd.Pos(FOOT_U, 0, z0) * dovetail(0)
    b -= bd.Pos(-FOOT_U, 0, z0 - 1) * bd.Rot(0, 0, 180) * bd.extrude(bd.section(dovetail(0.15), bd.Plane.XY.offset(5)), 12, dir=(0, 0, 1)).moved(bd.Location((0, 0, -5)))
    return b


@model
def base():
    b = base_body()
    assert len(b.solids()) == 1, len(b.solids())
    b.label, b.color = "base half", BLACK
    return b


def foot_wedge_body():
    """4.3 to 5.1 mm over 22 mm; flat on the bed"""
    return prism([(0, 0), (22, 0), (22, 5.1), (0, 4.3)], 16)


def bar_wedge_body():
    """5.2 to 6.4 mm over 34 mm: pulls the cradle against the post"""
    return prism([(0, 0), (34, 0), (34, 6.4), (0, 5.2)], 4.0)


def lock_key_body():
    return bd.Cylinder(2.8, 16, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)) + bd.Cylinder(7, 3, align=(bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN))


@model
def foot_wedge():
    w = foot_wedge_body()
    w.label, w.color = "foot wedge", ORANGE
    return w


@model
def bar_wedge():
    w = bar_wedge_body()
    w.label, w.color = "cradle wedge", WHITE
    return w


@model
def lock_key():
    k = lock_key_body()
    k.label, k.color = "lock key", ORANGE
    return k


@model
def hinge_test():
    """the hinge alone, to print first: strips, hub, stops and lock"""
    ring = bd.Cylinder(41, 40)
    p = post_local() & ring
    p = max(p.solids(), key=lambda s: s.volume)
    p = bd.Part() + p
    p.label, p.color = "hinge test", WHITE
    return p


@model
def stand():
    half = []
    p = to_post(post().shape)
    p.label = "post"
    c = cradle().shape.moved(bd.Location((0, 0, 0)))
    c.label = "cradle"
    k = to_post(bd.Pos(0, -(R_HUB + GAP / 2), -3) * lock_key().shape)
    k.label = "lock key"
    # flat side on the cradle, sloped side on the boss: it pulls the two together
    w = bd.Pos(-10, POST_IN - 6.8, AXIS_Z - 24.5) * bd.mirror(bar_wedge().shape, about=bd.Plane.XZ)
    w.label = "cradle wedge"
    b = base().shape.moved(bd.Location((0, 0, 0)))
    b.label = "base half"
    half += [b, p, c, k, w]
    z0 = AXIS_Z - HEIGHT
    for s in (-1, 1):
        # wedge upright behind the foot, thin end down
        f = bd.Plane(origin=(s * FOOT_U - 8, POST_IN + POST_T, z0 + 1.5), x_dir=(0, 0, 1), z_dir=(1, 0, 0)) * bd.Pos(0, 0, 0) * bd.mirror(foot_wedge().shape, about=bd.Plane.XZ)
        f.label = "foot wedge"
        half.append(f)
    front = bd.Compound(label="nose side", children=half)
    rear = front.moved(bd.Location((0, 0, 0), (0, 0, 180)))
    rear.label = "tail side"
    return bd.Compound(label="tuning stand", children=[front, rear])


DRONE = "../../00 - Docs/01 - Mech_B1_Docs/STEP/ACwing_Mech_B1_outdoor.step"


@model
def stand_roll():
    d = step.read(DRONE)
    d.label = "drone"
    return bd.Compound(label="stand, roll", children=[stand().shape, d])


@model
def stand_pitch():
    d = step.read(DRONE).moved(bd.Location((0, 0, 0), (0, 0, 90)))
    d.label = "drone"
    return bd.Compound(label="stand, pitch", children=[stand().shape, d])


if __name__ == "__main__":
    for m in (post, cradle, base, foot_wedge, bar_wedge, lock_key, hinge_test, stand, stand_roll, stand_pitch):
        h = m()
        print("ID", m.__name__, h.id)
