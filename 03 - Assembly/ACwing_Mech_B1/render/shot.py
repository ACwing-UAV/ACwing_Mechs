"""Photorealistic pictures of the frame. usage: shot.py <json> <view name> <width> <samples> <out.png>"""
import base64, json, math, re, sys
sys.path[:0] = ['/home/claude/rnd', '/home/claude/acwing_hw/99 - Tools/render']
import bpy, bmesh, numpy as np
from mathutils import Matrix, Vector
bpy.ops.wm.read_factory_settings(use_empty=True)
import scene as S
MM = .001; ROOT = '/home/claude/rnd/'
src, view, width, samples, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
D = json.load(open(ROOT + src + '.json')); link = bpy.context.scene.collection.objects.link
lin = lambda h: tuple((lambda c: c / 12.92 if c < .04045 else ((c + .055) / 1.055) ** 2.4)(int(h[i:i + 2], 16) / 255) for i in (1, 3, 5))
mats = {}
def soft(mat, r=.18):
    """Rounds every edge a little, as a real part has it."""
    t = mat.node_tree; sh = t.nodes['Principled BSDF']; b = t.nodes.new('ShaderNodeBevel'); b.samples = 4; b.inputs['Radius'].default_value = r * MM
    old = sh.inputs['Normal'].links
    if old: t.links.new(b.outputs['Normal'], old[0].from_node.inputs['Normal'])
    else: t.links.new(b.outputs['Normal'], sh.inputs['Normal'])
    return mat
def printed(name, colour, axis=2, rough=.42, sss=0.):
    """Filament: thin uneven lines across the print direction."""
    mat = S.material(name, colour, rough=rough); t = mat.node_tree; sh = t.nodes['Principled BSDF']
    co, mp, no, bu = (t.nodes.new(n) for n in ('ShaderNodeTexCoord', 'ShaderNodeMapping', 'ShaderNodeTexNoise', 'ShaderNodeBump'))
    sc = [25., 25., 25.]; sc[axis] = 4200.
    mp.inputs['Scale'].default_value = sc; no.inputs['Scale'].default_value = 1.; no.inputs['Detail'].default_value = 1.
    bu.inputs['Strength'].default_value = .38; bu.inputs['Distance'].default_value = 5e-5
    t.links.new(co.outputs['Object'], mp.inputs['Vector']); t.links.new(mp.outputs['Vector'], no.inputs['Vector']); t.links.new(no.outputs['Fac'], bu.inputs['Height']); t.links.new(bu.outputs['Normal'], sh.inputs['Normal'])
    if sss: sh.inputs['Subsurface Weight'].default_value = sss; sh.inputs['Subsurface Radius'].default_value = (1, .8, .6); sh.inputs['Subsurface Scale'].default_value = .0006
    return soft(mat)
FLAT = ('lite_mast.part', 'pack_bar.part')      # printed lying on a side
def plastic(hexa, body):
    ax = 1 if body['file'] in FLAT else 2; key = (hexa, ax)
    if key not in mats:
        light = sum(lin(hexa)) > 1.; mats[key] = printed('print' + hexa + str(ax), lin(hexa) if light or hexa != '#24282d' else (.017, .019, .022), ax, .40 if hexa == '#24282d' else .46, .15 if hexa != '#24282d' else 0)
    return mats[key]
def simple(key, *a, bevel=.12, **k):
    if key not in mats: mats[key] = soft(S.material(key, *a, **k), bevel) if bevel else S.material(key, *a, **k)
    return mats[key]
RUBBER = lambda c: simple('wire' + c, (.012, .012, .014) if c in ('#17191c', '#24282d', '#3f434a') else lin(c), rough=.42, bevel=0)
NYLON = simple('nylon', (.012, .012, .013), rough=.36, grain=.15, scale=4000); STEEL = simple('steel', (.62, .61, .59), metal=1, rough=.27, bevel=.08)
CREAM = simple('cream', (.70, .66, .55), rough=.42); ALU = simple('alu', (.72, .73, .74), metal=1, rough=.34)
arr = lambda s, k: np.frombuffer(base64.b64decode(s), k)
SRC = {}
def colours(file):
    if file not in SRC:
        try: SRC[file] = dict(re.findall(r'color (\w+)\.\w+ "(#\w+)"', open('/home/claude/b2/project/' + file + '.txt').read()))
        except OSError: SRC[file] = {}
    return SRC[file]
BOARDS = {'esc.part': ('esc', 1.6), 'fc.part': ('fc', 1.0), 'gps.part': ('gps', 1.0), 'flow.part': ('flow', 1.0)}
SKIP = {'motor.part', 'prop.part', *BOARDS}
def look(b, face, kind_z):
    f, name = b['file'], (face.get('features') or [''])
    if b.get('material') in ('PETG', 'ASA', 'TPU', 'PC') or f in ('lite_core.part',) : return plastic('#f2f3f0' if kind_z else b['color'], b)
    if f in ('standoff.part', 'standoff_mf.part'): return NYLON
    if f == 'baro_foam.part': return simple('foam', (.02, .02, .022), rough=.95, bevel=0)
    if f == 'grommet.part': return simple('silicone', (.42, .03, .02), rough=.5)
    if f == 'battery.part': return simple('shrink', (.02, .10, .36), rough=.28, coat=.25, grain=.25, scale=260, bevel=0)
    if f == 'capacitor.part': return ALU if kind_z else simple('sleeve', (.012, .014, .022), rough=.3, coat=.2)
    if f == 'power_plug.part': return S and (simple('gold', S.GOLD, metal=1, rough=.26) if 'pins' in name else simple('xt', (.80, .50, .03), rough=.4))
    if f == 'cable_pack.part' and 'plug' in name: return simple('xt', (.80, .50, .03), rough=.4)
    if f == 'uwb.part':      # proposal: the real board is not designed yet
        return ALU if 'shield' in name else CREAM if {'antenna', 'plug'} & set(name) else simple('uwbmod', (.012, .012, .014), rough=.4) if 'module' in name else simple('uwbpcb', (.004, .03, .17), rough=.28, coat=.5)
    if f == 'receiver.part': return simple('rx', (.012, .012, .014), rough=.35)
    if f.startswith('cable') or f == 'motor_leads.part':
        if 'xh' in name: return CREAM
        c = colours(f).get(name[0])
        if not c: return CREAM if any(k in name[0] for k in ('plug', 'shell', 'conn')) else RUBBER(b['color'])
        return RUBBER(c)
    return simple('other' + b['color'], lin(b['color']), rough=.45)
cache = {}
CUT = view.startswith('battery')      # front right arm, its motor and the right arch legs' screws taken away to show the pack
for b in D['bodies']:
    if b['file'] in SKIP or CUT and (b['file'] in ('lite_arm.part', 'motor_leads.part', 'cable_flow.part')): continue
    key = (b['shape'], b.get('color'))
    if key not in cache:
        s = D['shapes'][b['shape']]; P = arr(s['positions'], '<f4').reshape(-1, 3); Nn = arr(s['normals'], '<f4').reshape(-1, 3); I = arr(s['indices'], '<u4').reshape(-1, 3)
        me = bpy.data.meshes.new(b['file']); me.vertices.add(len(P)); me.vertices.foreach_set('co', (P * MM).ravel()); me.loops.add(I.size); me.loops.foreach_set('vertex_index', I.ravel().astype('i4'))
        me.polygons.add(len(I)); me.polygons.foreach_set('loop_start', np.arange(0, I.size, 3, dtype='i4')); me.polygons.foreach_set('use_smooth', np.ones(len(I), bool)); me.update(calc_edges=True)
        top = P[:, 2].max(); slots = {}; idx = np.zeros(len(I), 'i4'); done = 0
        for fc, meta in zip(s['faces'], b['faces']):
            a, n = fc['first'], fc['count']; up = fc['kind'] == 'plane' and fc.get('normal', [0, 0, 0])[2] > .99; z = P[I[a // 3 if FIRST3 else a]][:, 2].mean() if (FIRST3 := s['faces'][-1]['first'] + s['faces'][-1]['count'] > len(I)) or True else 0
            white = up and ((b['file'].startswith('guard_') and b['file'] != 'guard_post.part' and abs(z - top) < .05) or (b['file'] == 'fc_cover.part' and abs(z - top + .4) < .06))
            can = b['file'] == 'capacitor.part' and up and abs(z - top) < .05
            m = look(b, meta, white or can)
            if m.name not in slots: slots[m.name] = len(slots); me.materials.append(m)
            idx[slice(a // 3, (a + n) // 3) if FIRST3 else slice(a, a + n)] = slots[m.name]
        me.polygons.foreach_set('material_index', idx); me.normals_split_custom_set_from_vertices(Nn.tolist()); cache[key] = me
    o = bpy.data.objects.new(b['file'], cache[key]); m = np.array(b['matrix'], float).reshape(4, 4).T; m[:3, 3] *= MM; o.matrix_world = Matrix(m.tolist()); link(o)
# real boards
for b in D['bodies']:
    if b['file'] in BOARDS:
        k, t = BOARDS[b['file']]; base = S.build(ROOT + k, t); x, y, z = b['matrix'][12:15]
        base.location = Vector((x, y, z)) * MM
        if k == 'flow': base.rotation_euler = (math.pi, 0, 0)
def lathe(prof, mat, at, n=64, name='lathe'):
    me = bpy.data.meshes.new(name); v = [(r * math.cos(2 * math.pi * i / n) * MM, r * math.sin(2 * math.pi * i / n) * MM, z * MM) for r, z in prof for i in range(n)]
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(prof) - 1) for i in range(n)]
    me.from_pydata(v, [], f); me.materials.append(mat); me.polygons.foreach_set('use_smooth', [True] * len(f)); me.set_sharp_from_angle(angle=.6); o = bpy.data.objects.new(name, me); o.matrix_world = at; link(o); return o
def prism(pts, z0, z1, mat, at):
    n = len(pts); me = bpy.data.meshes.new('prism'); me.from_pydata([(x * MM, y * MM, z * MM) for z in (z0, z1) for x, y in pts], [], [tuple(range(n))[::-1], tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)])
    me.materials.append(mat); o = bpy.data.objects.new('prism', me); o.matrix_world = at; link(o); return o
T = lambda x, y, z, a=0., flip=False: Matrix.Translation(Vector((x, y, z)) * MM) @ Matrix.Rotation(a, 4, 'Z') @ (Matrix.Rotation(math.pi, 4, 'X') if flip else Matrix())
hexa = lambda r, a=0: [(r * math.cos(a + i * math.pi / 3), r * math.sin(a + i * math.pi / 3)) for i in range(6)]
DARK = simple('hole', (.002, .002, .002), rough=.8, bevel=0)
def cap2(x, y, z, flip=False):                       # DIN 912 M2: head 3.8 x 2, seat at z, and its shank
    at = T(x, y, z, .3 * x + y, flip); lathe([(1, -4), (1, 0), (1.9, 0), (1.9, 1.75), (1.65, 2), (.87, 2), (.87, 1.0), (0, .95)], STEEL, at, 40); prism(hexa(.86), 1.0, 1.02, DARK, at)
def cap3(x, y, z, flip=False):                       # nylon M3 pan head, about 5.8 x 2.2, cross recess
    at = T(x, y, z, .7 * x + .4 * y, flip); lathe([(1.45, -3), (1.45, 0), (2.9, 0), (2.9, .9), (2.6, 1.6), (1.9, 2.05), (0, 2.2)], NYLON, at, 40)
    for a in (0, math.pi / 2): prism([(-1.5, -.28), (1.5, -.28), (1.5, .28), (-1.5, .28)], 2.0, 2.215, DARK, at @ Matrix.Rotation(a, 4, 'Z'))
def nut(x, y, z, af, h, mat): at = T(x, y, z, .2); prism(hexa(af / 1.732), 0, h, mat, at)
files = {b['file'] for b in D['bodies']}; PL = -12.6; DECK = 13. if 'uwb.part' in files else 0.; C = 60.4576; q = (1, -1)
for sx in q:
    for sy in q:
        cap2(33.234 * sx, 33.234 * sy, PL); nut(22.5 * sx, 22.5 * sy, PL + 1.6, 5.5, 2.3, NYLON); cap3(15.25 * sx, 15.25 * sy, PL + 20.1 + 5.4 + DECK)
        if 'gps.part' in files: cap3(15.25 * sx, 15.25 * sy, PL + 66 + 2.5); cap2(36.5 * sx, 15.75 * sy, PL + 3)
        elif sx > 0: cap2(36.5, 15.75 * sy, PL)
        if any(f.startswith('guard') for f in files): cap3(70.711 * sx, 70.711 * sy, PL - 2.4 + 8 + 2.8); cap3(70.711 * sx, 70.711 * sy, PL - 2.4 - 6, True)
        a = math.atan2(sy, sx)
        for u in q:
            for v in q: d = Vector((C * sx, C * sy)) + Vector((4.5 * u * math.cos(a) - 4.5 * v * math.sin(a), 4.5 * u * math.sin(a) + 4.5 * v * math.cos(a))); CUT and sy > 0 or cap2(d.x, d.y, PL - 2.4 - 4, True)
for sx in q: cap2(8 * sx, -.4 + 6.2, PL - 36.9 + (0), True) if False else None
# motors: open bell, windings, base; envelope of the F1404
RED = simple('anod', (.30, .012, .010), metal=1, rough=.30, bevel=.1); BLACK = simple('anodb', (.02, .02, .022), metal=1, rough=.38, bevel=.1); COPPER = simple('copper', (.62, .20, .06), metal=1, rough=.33, bevel=0); IRON = simple('lam', (.10, .10, .11), metal=1, rough=.5, bevel=0)
def motor(x, y, a):
    at = T(x, y, -15, a); lathe([(0, 0), (6, 0), (6, 1.2), (8.4, 1.2), (8.4, 2.4), (3, 2.4), (3, 13)], BLACK, at)
    lathe([(8.95, 3.4), (8.95, 12.4), (8.3, 13.4), (6.9, 13.5), (6.9, 12.7), (8.1, 12.3), (8.1, 3.4), (8.95, 3.4)], RED, at); lathe([(8.12, 4), (8.12, 11.5), (7.5, 11.5), (7.5, 4), (8.12, 4)], ALU, at)
    lathe([(0, 13.9), (3.1, 13.9), (3.5, 13.5), (3.5, 12.6), (0, 12.6)], RED, at); lathe([(2.5, 13.5), (2.5, 15), (1, 15), (1, 21.5), (.6, 21.9), (0, 21.9)], STEEL, at, 32)
    for i in range(6): prism([(3, -.95), (7.4, -.7), (7.4, .7), (3, .95)], 12.7, 13.5, RED, at @ Matrix.Rotation(i * math.pi / 3, 4, 'Z'))
    for i in range(9):
        r = at @ Matrix.Rotation((i + .5) * 2 * math.pi / 9, 4, 'Z'); prism([(2.8, -.7), (7.2, -.7), (7.2, .7), (2.8, .7)], 5, 10.5, IRON, r)
        for k in range(7): bpy.ops.mesh.primitive_torus_add(major_radius=1, minor_radius=.29 * MM / 1, major_segments=20, minor_segments=6) if False else None
        w = bpy.data.curves.new('w', 'CURVE'); w.dimensions = '3D'; w.bevel_depth = .24 * MM; w.bevel_resolution = 2; sp = w.splines.new('POLY'); pts = []
        for k in range(8 * 8): t = 2 * math.pi * k / 8; pts.append(((3.3 + 3.4 * k / 64) * MM, (1.1 * math.cos(t)) * MM, (7.75 + 3.2 * math.sin(t)) * MM, 1))
        sp.points.add(len(pts) - 1); [setattr(p, 'co', c) for p, c in zip(sp.points, pts)]; w.materials.append(COPPER); o = bpy.data.objects.new('w', w); o.matrix_world = r; link(o)
    nut_at = at @ Matrix.Translation((0, 0, 20 * MM)); prism(hexa(2.3), 0, 0, BLACK, nut_at) if False else None
PROP = S.material('prop', (.86, .88, .90), rough=.16, trans=.62); PROP.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value = 1.45
def prop(x, y, a, hand):
    """Twisted three-blade propeller, 3.5 inch, 2 inch pitch: shape is illustrative, disc and height are those of the model."""
    at = T(x, y, 0, a); lathe([(1, .2), (3.6, .2), (4, .6), (4, 4.6), (3.6, 5), (1, 5), (1, .2)], PROP, at, 48)
    for i in range(3):
        v, f, n, m = [], [], 26, 14
        for j in range(n + 1):
            t = j / n; r = 3.2 + t * (44.45 - 3.2); ch = (5.2 + 7.0 * math.sin(math.pi * min(1, .12 + t * .80)) ** .8) * (1 if t < .93 else math.sqrt(max(0.02, 1 - ((t - .93) / .072) ** 2)))
            tw = math.atan(50.8 / (2 * math.pi * max(r, 7))); th = 1.35 - .8 * t; sweep = 1.2 * math.sin(math.pi * t) - 2.2 * t ** 3
            ring = []
            for k in range(m): u = 2 * math.pi * k / m; cx = .5 * ch * math.cos(u); cz = .5 * th * math.sin(u) * (1 - .35 * math.cos(u)) + .055 * ch * (1 - math.cos(u) ** 2); ring.append((cx, cz))
            for cx, cz in ring: c = hand * (cx + sweep); v.append((r * MM, (hand * (cx * math.cos(tw) - cz * math.sin(tw) + sweep)) * MM, (2.5 + cx * math.sin(tw) + cz * math.cos(tw)) * MM))
        f = [(j * m + k, j * m + (k + 1) % m, (j + 1) * m + (k + 1) % m, (j + 1) * m + k) for j in range(n) for k in range(m)] + [tuple(range(n * m, n * m + m))]
        me = bpy.data.meshes.new('blade'); me.from_pydata(v, [], f); me.materials.append(PROP); me.polygons.foreach_set('use_smooth', [True] * len(f)); bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me)
        o = bpy.data.objects.new('blade', me); o.matrix_world = at @ Matrix.Rotation(i * 2 * math.pi / 3, 4, 'Z'); link(o)
for i, (sx, sy) in enumerate(((1, 1), (-1, 1), (-1, -1), (1, -1))):
    if not (CUT and sy > 0): motor(C * sx, C * sy, .3 + i); prop(C * sx, C * sy, .5 + 1.31 * i, sx * sy)
floor = S.lowest()
V = {  # direction to the camera, centre mm, radius mm, height / width, exposure
 'hero': ((.95, -1.1, .62), (0, 0, 6), 104, .66), 'guard': ((.80, -1.2, .95), (0, 0, -12), 122, .66), 'cables': ((1.25, .62, .30), (30, 6, -16), 45, .66), 'uwb': ((.80, -1.2, .80), (2, -2, -4), 116, .68), 'level': ((1.05, 1.0, .42), (0, 0, 14), 36, .72),
 'top': ((0, -.0001, 1), (0, 0, 0), 122, 1.), 'below': ((.7, 1.1, -.75), (0, 0, -12), 98, .7), 'battery': ((.62, 1.25, .36), (14, 14, -20), 47, .66), 'battery2': ((1.0, 1.0, -.25), (16, 14, -20), 50, .66)}[view]
if view in ('below', 'battery2'): floor = -.6
S.studio(V[0], Vector(V[1]) * MM, V[2] * MM, floor, width, V[3], samples, out, lens=85, stop=0., paper=(.30, .31, .33), exposure=.05)
