"""Stand-in for the loader of the text-to-cad plugin: parts.npz of step2json.py instead of a GLB."""
import json, os
import bpy, numpy as np
class M: pass
def add(name, v, f, colour, parent):
    me = bpy.data.meshes.new(name); me.from_pydata((v * .001).tolist(), [], f.tolist()); me.update()
    key = 'c_%.3f_%.3f_%.3f' % tuple(colour); mat = bpy.data.materials.get(key)
    if not mat:
        mat = bpy.data.materials.new(key); mat.use_nodes = True
        mat.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (*colour, 1)
    me.materials.append(mat); o = bpy.data.objects.new(name, me); o.parent = parent; bpy.context.scene.collection.objects.link(o)
def load(path):
    z = np.load(path.replace('.glb', '.npz')); m = M(); m.root = bpy.data.objects.new('parts', None); bpy.context.scene.collection.objects.link(m.root)
    x0, y0, x1, y1 = json.load(open(os.path.dirname(path) + '/board.json'))['bounds']; T = float(z['thick'])
    for i, (n, c) in enumerate(json.loads(str(z['meta']))):
        v, f = z['v%d' % i] + (((x0 + x1) / 2, (y0 + y1) / 2, 0)), z['f%d' % i]
        if len(f) == 0: continue
        if c == [.5, .5, .5]:
            h = v[f].mean(1)[:, 2]; h = np.where(h > T / 2, h - T, -h); low = h < .32; ic = any(k in n for k in ('TDSON', 'QFN', 'SOP', 'D_S'))
            for g, col in ((f[~low], (.02, .02, .022)), (f[low], (.645, .638, .572))):
                if len(g): add('part', v, g, col if ic else (.02, .02, .022), m.root)
        else: add('part', v, f, c, m.root)
    return m
