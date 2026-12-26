"""Build the Tram Melaka stops in Blender: soft edges, a tram at the platform, low warm sun, renders, .blend and GLB.
Run from blender/ after exporting drafts:  python3 melaka.py <name> [samples] [--force]
Names: old-town, kampung-morten, melaka-sentral, al-azim, bukit-beruang, zoo-melaka, melaka-tram.  Then: node shrink.mjs <name>"""
import bpy, sys, os, math, time
from mathutils import Vector
FORCE = '--force' in sys.argv; A = [a for a in sys.argv[1:] if a != '--force']; n = A[0]; sm = int(A[1]) if len(A) > 1 else 64; t0 = time.time()
if os.path.exists(f'blend/{n}.blend') and not FORCE: sys.exit(f'blend/{n}.blend exists and may have been edited by hand. Add --force only if you are sure it was not.')
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def load(name):
    old = set(sc.objects); bpy.ops.import_scene.gltf(filepath=f'draft/{name}.glb'); new = [o for o in sc.objects if o not in old]; ms = [o for o in new if o.type == 'MESH']
    for o in ms: w = o.matrix_world.copy(); o.parent = None; o.matrix_world = w
    for o in [o for o in new if o.type == 'EMPTY']: bpy.data.objects.remove(o)
    return ms
own = load(n); bev = 0
for o in own:
    d = o.dimensions
    if len(o.data.vertices) == 24 and min(d) > .09 and max(d) < 60 and o.data.users == 1:
        bpy.ops.object.select_all(action='DESELECT'); bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
        bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.mesh.remove_doubles(threshold=.001); bpy.ops.object.mode_set(mode='OBJECT')
        try: o.data.normals_split_custom_set([(0, 0, 0)] * len(o.data.loops))
        except Exception: pass
        b = o.modifiers.new('Soft edges', 'BEVEL'); b.width = min(.06, min(d) * .18); b.segments = 2; b.limit_method = 'ANGLE'
        for f in o.data.polygons: f.use_smooth = True
        o.modifiers.new('Weighted normals', 'WEIGHTED_NORMAL'); bev += 1
bpy.ops.object.select_all(action='DESELECT')
for o in own: o.select_set(True)
bpy.ops.export_scene.gltf(filepath=f'../models/{n}.glb', export_format='GLB', use_selection=True, export_apply=True, export_image_format='JPEG', export_jpeg_quality=82, export_vertex_color='MATERIAL')
P = lambda x, y, z: Vector((x, -z, y))   # website axes to Blender axes
TR = {} if n == 'melaka-tram' else {n: [('melaka-tram', -4, 15)]}
for name, x, z in TR.get(n, []):
    for o in load(name): o.location += P(x, .11, z)
for m in bpy.data.materials:
    if m.name.startswith('glow'):
        for q in m.node_tree.nodes:
            if q.type == 'BSDF_PRINCIPLED': q.inputs['Emission Strength'].default_value = 2
s = bpy.data.lights.new('Sun', 'SUN'); s.energy = 4.4; s.color = (1, .78, .54); s.angle = .03; so = bpy.data.objects.new('Sun', s); so.rotation_euler = (math.radians(50), 0, math.radians(34)); sc.collection.objects.link(so)
w = bpy.data.worlds.new('Sky'); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value = (.74, .62, .90, 1); bg.inputs[1].default_value = .85
V0 = lambda sx: ('', (sx * 44, 40, 84), (0, .5, -1), 44)
VIEWS = {'old-town': [V0(1), ('-street', (-9, 2.4, .5), (2, 3.2, -14), 24), ('-square', (-13, 2.6, 6.6), (-24, 4, -7), 22), ('-gates', (28.6, 2.3, 3.6), (12, 1.5, 1), 22)],
 'kampung-morten': [V0(-1), ('-houses', (-17, 3.4, 3.6), (-7.6, 2.6, -12), 26), ('-gates', (28.6, 2.3, 3.6), (12, 1.5, 1), 22)],
 'melaka-sentral': [V0(1), ('-hall', (7, 3.4, -4), (-18, 2, -15), 22), ('-gates', (28.6, 2.3, 3.6), (12, 1.5, 1), 22)],
 'al-azim': [V0(1), ('-hall', (2, 3, 6.4), (-15, 5, -14), 24), ('-gates', (28.6, 2.3, 3.6), (12, 1.5, 1), 22)],
 'bukit-beruang': [V0(1), ('-food', (3, 2.7, 2.4), (-14, 1.8, -9), 24), ('-gates', (28.6, 2.3, 3.6), (12, 1.5, 1), 22)],
 'zoo-melaka': [V0(1), ('-tigers', (-3, 3.4, -3.4), (-15.4, .9, -13), 32), ('-gates', (28.6, 2.3, 3.6), (12, 1.5, 1), 22)],
 'melaka-tram': [('', (22, 4.6, 15), (5, 1.6, 0), 44)]}[n]
cams = []
for suf, at, to, lens in VIEWS:
    c = bpy.data.cameras.new('View' + suf); c.lens = lens; o = bpy.data.objects.new('View' + suf, c); o.location = P(*at); o.rotation_euler = (P(*to) - o.location).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o); cams.append((suf, o))
sc.camera = cams[0][1]; sc.render.engine = 'CYCLES'; sc.cycles.samples = sm; sc.cycles.use_denoising = True; sc.cycles.transparent_max_bounces = 24; sc.render.resolution_x, sc.render.resolution_y = 1280, 800; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = .45
bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'blend/{n}.blend'), compress=True); t1 = time.time()
sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 88
if sm:
    for suf, o in cams: sc.camera = o; sc.render.filepath = os.path.abspath(f'../docs/renders/{n}{suf}.jpg'); bpy.ops.render.render(write_still=True)
print('DONE', n, 'bevelled', bev, 'glb KB', os.path.getsize(f'../models/{n}.glb') // 1024, 'build %.0fs render %.0fs' % (t1 - t0, time.time() - t1))
