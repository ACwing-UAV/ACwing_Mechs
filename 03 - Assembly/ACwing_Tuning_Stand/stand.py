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
BEAM_W = 16.0          # beams of the base
R_RING = 42.0          # outside of the ring
TIE_V = -122.0         # cross tie of a post
LOW_Z = -24.0          # the cradle may widen under the arms up to here
ROOT_R = 1.2           # fillet at the ends of the strips
FOOT_U = 50.0          # feet of a post, from the axis
CUP_Z = -39.0          # lower face of the cradle
FIT = 0.2              # gap per side of joints that a wedge closes
WHITE, BLACK, ORANGE = "#f2f3f0", "#24282d", "#e8641b"


def polar(r, deg):
    return (r * math.cos(math.radians(deg)), r * math.sin(math.radians(deg)))


def rounded(s, r, pick=lambda v: True):
    """rounds the real corners of a flat shape; points between tangent lines and arcs stay"""
    out = []
    for v in s.vertices():
        p = bd.Vector(v.X, v.Y, v.Z)
        dirs = []
        for e in s.edges():
            for at, sign in ((0, 1), (1, -1)):
                if (e.position_at(at) - p).length < 1e-5:
                    dirs.append(e.tangent_at(at) * sign)
        if len(dirs) == 2 and abs(dirs[0].get_angle(dirs[1]) - 180) > 3 and pick(v):
            out.append(v)
    return bd.fillet(out, r) if out else s


def ring(r1, r2, a1, a2, r=0.0):
    """part of a ring between two angles, in the plane of the post; r rounds its corners"""
    mid, half = math.radians((a1 + a2) / 2), math.radians((a2 - a1) / 2)
    n = max(2, int((a2 - a1) / 30) + 1)
    fan = [(0, 0)] + [(3 * r2 * math.cos(mid - half + 2 * half * i / n), 3 * r2 * math.sin(mid - half + 2 * half * i / n)) for i in range(n + 1)]
    s = bd.Circle(r2) & bd.make_face(bd.Polyline(*fan, close=True))
    if r1 > 0:
        s = s - bd.Circle(r1)
    return rounded(s, r) if r else s


def sector(r1, r2, a1, a2, h):
    return bd.extrude(ring(r1, r2, a1, a2), h)


def soften(part, z_top, z_bed, r_top, c_bed, keep=lambda e: True):
    """round the outline of the upper face, chamfer that of the face on the bed (no spread first layer)"""
    flat = lambda z: [e for e in part.edges() if abs(e.bounding_box().min.Z - z) < 1e-4 and abs(e.bounding_box().max.Z - z) < 1e-4 and keep(e)]
    if r_top:
        part = bd.fillet(flat(z_top), r_top)
    if c_bed:
        part = bd.chamfer(flat(z_bed), c_bed)
    return part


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


def frame_plan():
    """outline of the post: one line round ring and feet, windows with round corners"""
    foot_v, toe_v = -(HEIGHT - BASE_T), -(HEIGHT - BASE_T) - BASE_T + 1.0
    feet = bd.Pos(0, (foot_v + toe_v) / 2) * bd.Rectangle(2 * (FOOT_U + 9), foot_v - toe_v)
    out = bd.make_hull((bd.Circle(R_RING).edges() + feet.edges()))
    leg = 17.5                                              # width of a leg
    slope = (FOOT_U + 9 - R_RING) / (HEIGHT - BASE_T)
    inner = lambda v: R_RING + slope * -v - leg
    hole = lambda v1, v2: bd.make_face(bd.Polyline((-inner(v1), v1), (inner(v1), v1), (inner(v2), v2), (-inner(v2), v2), close=True))
    upper = hole(-20, TIE_V + 7) - bd.Circle(R_RING)
    upper = rounded(upper, 7)
    lower = hole(TIE_V - 7, foot_v) + bd.Pos(0, (foot_v + toe_v) / 2 - 1) * bd.Rectangle(2 * (FOOT_U - 9), foot_v - toe_v + 2)
    lower = bd.fillet([v for v in lower.vertices() if v.Y > TIE_V - 8], 16)
    return out - upper - lower


def moving_plan():
    """hub: block under the strips and two horns that keep it in the ring"""
    s = ring(STRIP_L / 2, R_HUB, -133, -47) + ring(24.0, R_HUB, -215, 35)
    return rounded(s, 1.2)


def neck_plan():
    """fixed end of the strips, runs into the ring"""
    s = ring(STRIP_L / 2, 23.0, 47, 133) + ring(22.5, R_RING - 4, 60.5, 119.5)
    s = s + (bd.Circle(R_RING - 1) - bd.Circle(R_HUB + GAP))
    return rounded(s, 1.2, lambda v: math.hypot(v.X, v.Y) < R_RING - 2)


def roots(plan):
    """widens both strips where they enter a block: the sharp corner there is where a strip would tear"""
    s = plan
    for side in (-1, 1):
        s = s + bd.Rot(0, 0, side * STRIP_A) * bd.Rectangle(STRIP_T, STRIP_L + 2)
    s = rounded(s, ROOT_R, lambda v: STRIP_L / 2 - 0.4 < math.hypot(v.X, v.Y) < STRIP_L / 2 + 0.4 and abs(abs(math.degrees(math.atan2(v.X, abs(v.Y)))) - STRIP_A) < 2)
    return s & (bd.Circle(R_HUB - 4) - bd.Circle(STRIP_L / 2 - 2))


def post_local():
    """as printed: outer face on the bed, axis at the origin, v up in the picture"""
    up = lambda s, h=POST_T: bd.extrude(s, h)
    foot_v = -(HEIGHT - BASE_T)
    outline = lambda e: math.hypot(e.center().X, e.center().Y) > R_RING - 1
    frame = soften(up(frame_plan()), POST_T, 0, 2.0, 0.8, outline)
    frame -= bd.Cylinder(R_HUB + GAP, POST_T * 3)
    frame += up(neck_plan())
    hub = up(moving_plan())
    # round seat for the cradle, 1 mm over the ring, and the boss that carries it
    seat = bd.Pos(0, -20.5, POST_T - 1) * bd.extrude(bd.RectangleRounded(22, 15, 5), 2) & bd.Cylinder(R_HUB - 0.5, 60) - bd.Cylinder(STRIP_L / 2, 60)
    boss = bd.Pos(0, -22.5, 0) * bd.extrude(bd.RectangleRounded(14, 9, 2), POST_T + 17)
    boss = bd.chamfer(boss.faces().sort_by(bd.Axis.Z)[-1].edges(), 1.0)
    hub += seat + boss
    at_seat = [e for e in hub.edges() if abs(e.center().Z - POST_T - 1) < 1e-4 and abs(e.center().X) < 7.01 and -27.01 < e.center().Y < -17.99]
    hub = bd.fillet(at_seat, 0.8)
    hub -= block(-8, 8, -24.7, -20.3, POST_T + 6.0, POST_T + 12.6)
    # lock: a round key half in the hub, half in the ring
    key = bd.Pos(0, -(R_HUB + GAP / 2), 0) * bd.Cylinder(3.0, POST_T * 3)
    hub -= key
    frame -= key
    for s in (-1, 1):                                       # lip of the foot
        lip = bd.Pos(s * FOOT_U, foot_v - BASE_T + 3.5, POST_T - 3) * bd.extrude(bd.Rectangle(18, 5), 7)
        frame += bd.chamfer(lip.faces().sort_by(bd.Axis.Z)[-1].edges(), 0.8)
    fair = up(roots(moving_plan())) + up(roots(neck_plan()))
    return frame + hub + fair + strip(1) + strip(-1)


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
    pts = [(-4.5, LOW_Z - 4), (7.5, LOW_Z - 4), (7.5, -13.0), (2.5, -13.0), (5.7, -16.2), (5.7, low), (-4.5, low)]
    face = bd.make_face(bd.Polyline(*[(q, sg * z) for q, z in pts], close=True))
    # round where nothing touches the arm
    at = lambda q, z, r: bd.fillet([v for v in face.vertices() if abs(v.X - q) < 0.01 and abs(v.Y - sg * z) < 0.01], r)
    face = at(-4.5, low, 1.0)
    body = bd.Plane(origin=pl.origin + pl.z_dir * r1, x_dir=pl.x_dir, z_dir=pl.z_dir) * bd.extrude(face, r2 - r1)
    # the floor follows the slope of the arm
    side = bd.Plane(origin=(0, 0, 0), x_dir=(s * math.sqrt(0.5), math.sqrt(0.5), 0), z_dir=pl.x_dir)
    sz = side.to_local_coords(bd.Vector(0, 0, 1)).Y
    cut = bd.extrude(side * bd.make_face(bd.Polyline((r1 - 1, sz * floor_z(r1 - 1)), (r2 + 1, sz * floor_z(r2 + 1)), (r2 + 1, sz * (low + 1)),
                                                     (r1 - 1, sz * (low + 1)), close=True)), 5.7, both=True)
    return body - cut


def cradle_plan():
    """seen from above: one shape that runs from the bar into both jaws"""
    s = bd.Pos(0, (60 + POST_IN - 1) / 2) * bd.Rectangle(22, POST_IN - 1 - 60)
    for side in (-1, 1):
        pt = lambda r, q: jaw_pt(side, r, q)
        jaw_end = bd.make_face(bd.Polyline(pt(60, 5.7), pt(66, 5.7), pt(66, 15), pt(60, 15), close=True))
        beam = bd.Pos(side * 20, 62) * bd.Rectangle(40, 10)
        s = s + bd.make_hull(jaw_end.edges() + beam.edges())
    s = rounded(s, 16, lambda v: abs(abs(v.X) - 11) < 0.01 and v.Y < 70)
    s = rounded(s, 5, lambda v: abs(v.Y - 67) < 0.01 and abs(v.X) > 30)
    # arch over the battery cable, which comes out to y = 54.6 when the drone is turned for pitch
    s = s - bd.Pos(0, 57.5 - 20) * bd.RectangleRounded(56, 40, 9)
    return rounded(s, 5, lambda v: 20 < abs(v.X) < 30 and v.Y < 56)


def jaw_pt(side, r, q):
    """r along the arm, q across it to the outside"""
    c = math.sqrt(0.5)
    return (side * (r - q) * c, (r + q) * c)


def floor_plan():
    """the cradle under the arms: runs into the two floors of the jaws"""
    s = cradle_plan()
    for side in (-1, 1):
        s = s + bd.make_face(bd.Polyline(*[jaw_pt(side, a, b) for a, b in ((60, -4.5), (66, -4.5), (66, 10), (60, 10))], close=True))
    near = lambda a, b, d: (lambda v: min(math.dist((v.X, v.Y), jaw_pt(k, a, b)) for k in (-1, 1)) < d)
    s = rounded(s, 1.5, near(63, -4.5, 3.2))
    s = rounded(s, 6, near(60, 5.7, 1.5))
    return rounded(s, 6, near(66, 5.7, 1.5))


def rising_body():
    """upper part of the cradle: its back is low at the bar and climbs in one curve to the height of the jaws"""
    low, high = -21.0, -13.0
    x1, x2 = 14.0, 33.0
    half = bd.Line((0, low), (x1, low)) + bd.Spline((x1, low), (x2, high), tangents=[(1, 0), (1, 0)]) + bd.Line((x2, high), (60, high))
    half = half + bd.Line((60, high), (60, LOW_Z - 2)) + bd.Line((60, LOW_Z - 2), (0, LOW_Z - 2)) + bd.Line((0, LOW_Z - 2), (0, low))
    front = bd.Plane(origin=(0, 0, 0), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
    back = bd.extrude(front * bd.make_face(half.edges()), 130, both=True)
    back += bd.mirror(back, about=bd.Plane.YZ)
    body = bd.extrude(bd.Pos(0, 0, LOW_Z - 2) * cradle_plan(), high - LOW_Z + 2) & back

    def on_back(e):
        c, b = e.center(), e.bounding_box()
        q = (c.Y - abs(c.X)) * math.sqrt(0.5)
        if c.Z < low - 0.01 or c.Y > POST_IN - 1.01 or q < 6.2:
            return False
        return not (b.size.X < 1e-3 and b.size.Y > 5 and abs(c.X) < 33 and abs(c.X) > 11.01) and not (b.size.X < 1e-3 and b.size.Y < 1e-3)
    return bd.fillet([e for e in body.edges() if on_back(e)], 1.8)


def cradle_body():
    """half that holds the two arms at the nose; lower face on the bed"""
    top = -21.0
    ends = lambda e: e.center().Y < POST_IN - 1.01
    lower = soften(bd.extrude(bd.Pos(0, 0, CUP_Z) * floor_plan(), LOW_Z - CUP_Z), 0, CUP_Z, 0, 0.8, ends)
    upper = rising_body()
    body = lower + upper
    column = bd.extrude(bd.Pos(0, 0, CUP_Z) * floor_plan(), 40)
    for s in (-1, 1):
        body += jaw(s) & column
        # a 1 euro coin on edge, on one side at a time: known torque for the measurement of the spring
        body -= bd.Pos(s * 26, 62, CUP_Z + 2.5 + 11.9) * bd.Rot(90, 0, 0) * bd.Cylinder(11.9, 2.7)
        body -= block(s * 26 - 11.9, s * 26 + 11.9, 62 - 1.35, 62 + 1.35, CUP_Z + 14.4, 0)
    # socket for the boss of the hub, with a wide mouth for its root fillet, and the slot of the wedge
    z1, z2 = AXIS_Z - 27, AXIS_Z - 18
    body -= block(-7 - FIT, 7 + FIT, POST_IN - 18, 120, z1 - FIT, z2 + FIT)
    mouth = bd.Plane(origin=(0, POST_IN - 1, (z1 + z2) / 2), x_dir=(1, 0, 0), z_dir=(0, -1, 0))
    body -= bd.loft([mouth * bd.Rectangle(14 + 2 * FIT + 3, 9 + 2 * FIT + 3), mouth.offset(1.5) * bd.Rectangle(14 + 2 * FIT, 9 + 2 * FIT)])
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
    s = bd.make_face(bd.Polyline((-2.8 - g, 1), (-2.8 - g, 0), (-6.0 - g, -9 - g), (6.0 + g, -9 - g), (2.8 + g, 0), (2.8 + g, 1), close=True))
    return bd.fillet([v for v in s.vertices() if v.Y < -8], 1.0)


def base_body():
    """half of the base, nose side. The other half is the same part turned by 180 degrees"""
    z0 = AXIS_Z - HEIGHT
    y1, y2 = POST_IN - 11.0, POST_IN + POST_T + 9.0
    full = bd.Rectangle(132, 2 * y2)
    plan = rounded(full, 12) - rounded(bd.Rectangle(2 * (66 - BEAM_W), 2 * y1), 12)
    plan = plan & bd.Pos(0, 100) * bd.Rectangle(200, 200)
    b = soften(bd.extrude(bd.Pos(0, 0, z0) * plan, BASE_T), z0 + BASE_T, z0, 2.0, 0.6, lambda e: e.center().Y > 0.01)
    for s in (-1, 1):
        b -= mortise(s)
    b += bd.Pos(66 - BEAM_W / 2, 0, z0) * bd.extrude(dovetail(0), BASE_T - 2)
    b -= bd.Pos(-66 + BEAM_W / 2, 0, z0 - 1) * bd.Rot(0, 0, 180) * bd.extrude(dovetail(0.15), BASE_T + 2)
    return b


@model
def base():
    b = base_body()
    assert len(b.solids()) == 1, len(b.solids())
    b.label, b.color = "base half", BLACK
    return b


def foot_wedge_body():
    """4.3 to 5.1 mm over 22 mm; flat on the bed"""
    w = prism([(0, 0), (22, 0), (22, 5.1), (0, 4.3)], 16)
    return bd.fillet(w.edges().filter_by(bd.Axis.Z), 0.8)


def bar_wedge_body():
    """5.2 to 6.4 mm over 34 mm: pulls the cradle against the post"""
    w = prism([(0, 0), (34, 0), (34, 6.4), (0, 5.2)], 4.0)
    return bd.fillet(w.edges().filter_by(bd.Axis.Z), 1.0)


def lock_key_body():
    low = (bd.Align.CENTER, bd.Align.CENTER, bd.Align.MIN)
    k = bd.Cylinder(2.8, 16, align=low) + bd.Cylinder(7, 3, align=low)
    k = bd.fillet([e for e in k.edges().filter_by(bd.GeomType.CIRCLE) if abs(e.center().Z - 3) < 1e-4 and e.radius > 5], 1.0)
    return bd.chamfer([e for e in k.edges().filter_by(bd.GeomType.CIRCLE) if abs(e.center().Z - 16) < 1e-4 or e.center().Z < 1e-4], 0.6)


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
