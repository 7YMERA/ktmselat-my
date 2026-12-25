"""Build the Putrajaya Monorail in Blender: soft edges, the train on its beam, low warm sun, renders, .blend and GLB.
Run from blender/ after exporting drafts:  python3 putrajaya.py <name> [samples] [--force]
Names: putrajaya-bridge, putrajaya-train.  Then: node shrink.mjs <name>"""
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
TR = {'putrajaya-bridge': [('putrajaya-train', -10, -2.3)], 'elmina-central-park': [('elmina-train', -3, 5)], 'denai-alam': [('elmina-train', -3, -2.1), ('elmina-train-lime', 5, 12.4)], 'kwasa-damansara': [('elmina-train', -3, 5)], 'semenyih': [('semenyih-train', 6, 5)]}
for name, x, z in TR.get(n, []):
    for o in load(name): o.location += P(x, 8.3, z)
for m in bpy.data.materials:
    if m.name.startswith('glow'):
        for q in m.node_tree.nodes:
            if q.type == 'BSDF_PRINCIPLED': q.inputs['Emission Strength'].default_value = 2
s = bpy.data.lights.new('Sun', 'SUN'); s.energy = 4.4; s.color = (1, .78, .54); s.angle = .03; so = bpy.data.objects.new('Sun', s); so.rotation_euler = (math.radians(50), 0, math.radians(34)); sc.collection.objects.link(so)
w = bpy.data.worlds.new('Sky'); sc.world = w; w.use_nodes = True; bg = w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); bg.inputs[0].default_value = (.74, .62, .90, 1); bg.inputs[1].default_value = .85
VIEWS = {'putrajaya-bridge': [('', (52, 42, 136), (0, 5, -3), 46), ('-platform', (26.2, 11.3, 5), (44, 11.2, -1.5), 22), ('-lake', (-40, 13, 36), (6, 9.5, -2), 32), ('-station', (13, 11, 40), (35, 8.6, 1), 32)],
 'putrajaya-train': [('', (24, 5, 15), (8, .8, 0), 50)], 'elmina-central-park': [('', (46, 44, 128), (1, -2.5, -6), 46), ('-platform', (26, -4.4, 15.4), (-8, -4.2, 4), 24), ('-street', (24, 3.2, -26), (1, 1.6, -5), 30)],
 'denai-alam': [('', (-46, 44, 128), (0, -2.5, -7), 46), ('-platform', (-30, -4.7, 7.8), (4, -4.4, 4.8), 24), ('-street', (-12, 7, -15), (15, -.4, -8), 26)],
 'kwasa-damansara': [('', (50, 44, 132), (0, 0, -8), 46), ('-platform', (30, -4.3, 15.4), (-6, -2.4, 2), 24), ('-street', (-26, 5, -10), (8, 5, -16), 26)],
 'semenyih': [('', (-44, 40, 128), (0, 2, -7), 46), ('-platform', (-20, 3.6, 15.6), (10, 2.8, 2), 22), ('-street', (-49, 9, 15), (-14, 3.4, -4), 24)],
 'semenyih-train': [('', (40, 6.5, 24), (18, 1.7, 0), 50)], 'elmina-train': [('', (40, 6.5, 24), (18, 1.7, 0), 50)], 'elmina-train-lime': [('', (-40, 6.5, 24), (-18, 1.7, 0), 50)]}[n]
cams = []
for suf, at, to, lens in VIEWS:
    c = bpy.data.cameras.new('View' + suf); c.lens = lens; o = bpy.data.objects.new('View' + suf, c); o.location = P(*at); o.rotation_euler = (P(*to) - o.location).to_track_quat('-Z', 'Y').to_euler(); sc.collection.objects.link(o); cams.append((suf, o))
sc.camera = cams[0][1]; sc.render.engine = 'CYCLES'; sc.cycles.samples = sm; sc.cycles.use_denoising = True; sc.cycles.transparent_max_bounces = 24; sc.render.resolution_x, sc.render.resolution_y = 1280, 800; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = .45
bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=os.path.abspath(f'blend/{n}.blend'), compress=True); t1 = time.time()
sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 88
if sm:
    for suf, o in cams: sc.camera = o; sc.render.filepath = os.path.abspath(f'../docs/renders/{n}{suf}.jpg'); bpy.ops.render.render(write_still=True)
print('DONE', n, 'bevelled', bev, 'glb KB', os.path.getsize(f'../models/{n}.glb') // 1024, 'build %.0fs render %.0fs' % (t1 - t0, time.time() - t1))
