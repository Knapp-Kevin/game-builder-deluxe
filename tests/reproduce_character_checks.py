"""Opt-in native Blender qualification; original diagnostic geometry only.
Run: blender -b --factory-startup --python-exit-code 1 --python tests/reproduce_character_checks.py -- /new/output
No downloads, add-ons, external assets or production changes.
"""
import bpy
import hashlib
import json
import math
import struct
import sys
from pathlib import Path

out = Path(sys.argv[sys.argv.index("--") + 1]).resolve()
out.mkdir(parents=True, exist_ok=False)
receipt = {"blender": bpy.app.version_string, "fixture": "original synthetic seam, two-bone sleeve and morph", "checks": {}}

def mesh(name, verts, edges, faces):
    data = bpy.data.meshes.new(name)
    data.from_pydata(verts, edges, faces)
    data.update()
    obj = bpy.data.objects.new(name, data)
    bpy.context.collection.objects.link(obj)
    return obj

def active(obj):
    bpy.ops.object.select_all(action='DESELECT')
    obj.select_set(True)
    bpy.context.view_layer.objects.active = obj

def evaluated(obj):
    obj = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    return [obj.matrix_world @ v.co for v in obj.data.vertices]

def check(name, passed, **metrics):
    receipt["checks"][name] = {"pass": bool(passed), **metrics}

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
scene.gravity = (0, 0, 0)
verts, faces = [], []
for side in range(2):
    for y in range(5):
        for x in range(5):
            verts.append((x * .05 + side * .32, y * .05, 0))
    for y in range(4):
        for x in range(4):
            i = side*25+y*5+x
            faces.append((i, i+1, i+6, i+5))
pairs = [(y*5+4, 25+y*5) for y in range(5)]
panel = mesh("Two flat pattern panels", verts, pairs, faces)
pins = panel.vertex_groups.new(name="Outer pinned edges")
pins.add([y*5 for y in range(5)] + [25+y*5+4 for y in range(5)], 1., 'REPLACE')
cloth = panel.modifiers.new("Native sewing", 'CLOTH')
cloth.settings.use_sewing_springs = True
cloth.settings.sewing_force_max = 10
cloth.settings.vertex_group_mass = pins.name
cloth.settings.quality = 8
cloth.collision_settings.use_collision = False
cloth.collision_settings.use_self_collision = False
def gap():
    v = evaluated(panel)
    return sum((v[a]-v[b]).length for a,b in pairs)/len(pairs)
scene.frame_set(1)
initial = gap()
for frame in range(2, 41):
    scene.frame_set(frame)
final = gap()
check("native_seam_closure", math.isfinite(final) and final < .5*initial,
      initial_mean_m=round(initial, 6), final_mean_m=round(final, 6), frame=40,
      reduction_pct=round(100*(1-final/initial), 2))

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene
def tube(name, radius):
    verts = [(radius*math.cos(2*math.pi*i/16), radius*math.sin(2*math.pi*i/16), j*.25)
             for j in range(9) for i in range(16)]
    faces = [(j*16+i, j*16+(i+1)%16, (j+1)*16+(i+1)%16, (j+1)*16+i)
             for j in range(8) for i in range(16)]
    return mesh(name, verts, [], faces)

body, garment = tube("DiagnosticBody", .2), tube("DiagnosticSleeve", .24)
arm = bpy.data.armatures.new("DiagnosticRig")
rig = bpy.data.objects.new("DiagnosticRig", arm)
bpy.context.collection.objects.link(rig)
active(rig)
bpy.ops.object.mode_set(mode='EDIT')
a = arm.edit_bones.new("Lower")
a.head, a.tail = (0,0,0), (0,0,1)
b = arm.edit_bones.new("Upper")
b.head, b.tail = (0,0,1), (0,0,2)
b.parent, b.use_connect = a, True
bpy.ops.object.mode_set(mode='OBJECT')
for obj in (body, garment):
    for name in ("Lower", "Upper"):
        obj.vertex_groups.new(name=name)
for v in body.data.vertices:
    upper = min(1., max(0., (v.co.z-.75)/.5))
    body.vertex_groups["Lower"].add([v.index], 1-upper, 'REPLACE')
    body.vertex_groups["Upper"].add([v.index], upper, 'REPLACE')
active(garment)
transfer = garment.modifiers.new("Transfer weights", 'DATA_TRANSFER')
transfer.object = body
transfer.use_vert_data = True
transfer.data_types_verts = {'VGROUP_WEIGHTS'}
transfer.vert_mapping = 'NEAREST'
transfer.layers_vgroup_select_src = 'ALL'
transfer.layers_vgroup_select_dst = 'NAME'
transfer.mix_mode = 'REPLACE'
bpy.ops.object.modifier_apply(modifier=transfer.name)
def weights(v):
    return {g.group: g.weight for g in v.groups}
errors = [abs(weights(a).get(i,0)-weights(b).get(i,0))
          for a,b in zip(body.data.vertices,garment.data.vertices) for i in range(2)]
norm = [abs(sum(weights(v).values())-1) for v in garment.data.vertices]
check("independent_garment_weight_transfer", max(errors) < 1e-5 and max(norm) < 1e-5,
      garment_vertices=len(garment.data.vertices), max_weight_error=max(errors), max_normalization_error=max(norm))
for obj in (body, garment):
    mod = obj.modifiers.new("Skin", 'ARMATURE')
    mod.object = rig
    obj.parent = rig
bone = rig.pose.bones["Upper"]
bone.rotation_mode = 'XYZ'
for frame, angle in [(1,0), (12,.7), (24,0)]:
    bone.rotation_euler = (angle,0,0)
    bone.keyframe_insert(data_path="rotation_euler", frame=frame)
scene.frame_set(1)
neutral = evaluated(garment)
scene.frame_set(12)
posed = evaluated(garment)
skin = evaluated(body)
motion = max((a-b).length for a,b in zip(neutral,posed))
clearance = min((a-b).length for a,b in zip(skin,posed))
check("skinned_garment_pose", motion > .3 and clearance > .02,
      max_vertex_motion_m=round(motion,6), min_paired_vertex_separation_m=round(clearance,6),
      note="Paired-vertex separation is not surface collision detection.")
morph = mesh("DiagnosticMorph", [(1,0,0),(1.2,0,0),(1.2,.2,0),(1,.2,0)], [], [(0,1,2,3)])
morph.shape_key_add(name="Basis")
key = morph.shape_key_add(name="jaw_test")
key.data[2].co.z += .08
for frame, value in [(1,0), (12,1), (24,0)]:
    key.value = value
    key.keyframe_insert(data_path="value", frame=frame)
scene.frame_set(1)
bpy.ops.object.select_all(action='SELECT')
glb = out / "diagnostic.glb"
bpy.ops.export_scene.gltf(filepath=str(glb), export_format='GLB', use_selection=True, export_animations=True)
raw = glb.read_bytes()
magic, version, size, chunk_len, chunk_type = struct.unpack_from("<4sIIII", raw)
assert magic == b"glTF" and version == 2 and size == len(raw) and chunk_type == 0x4e4f534a
gltf = json.loads(raw[20:20+chunk_len])
skinned = [n for n in gltf.get("nodes",[]) if "skin" in n and "mesh" in n]
attrs = [p["attributes"] for n in skinned for p in gltf["meshes"][n["mesh"]]["primitives"]]
channels = [c["target"]["path"] for a in gltf.get("animations",[]) for c in a["channels"]]
check("glb_skin_and_morph_animation", len(skinned)==2 and all("JOINTS_0" in a and "WEIGHTS_0" in a for a in attrs)
      and "rotation" in channels and "weights" in channels,
      skinned_nodes=len(skinned), channel_paths=sorted(set(channels)), bytes=len(raw))
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.gltf(filepath=str(glb))
sleeve = bpy.data.objects.get("DiagnosticSleeve")
face = bpy.data.objects.get("DiagnosticMorph")
scene = bpy.context.scene
scene.frame_set(1)
rest = evaluated(sleeve)
scene.frame_set(12)
moved = evaluated(sleeve)
re_motion = max((a-b).length for a,b in zip(rest,moved))
shape = face.data.shape_keys.key_blocks.get("jaw_test") if face and face.data.shape_keys else None
default_shape_value = shape.value if shape else None
# glTF can contain separate animations; import activates only one by default.
# Explicitly bind the imported morph clip and inspect simultaneous motion.
ad = face.data.shape_keys.animation_data
tracks = list(ad.nla_tracks)
morph_actions = [strip.action for track in tracks for strip in track.strips]
assert len(morph_actions) == 1
ad.action = morph_actions[0]
scene.frame_set(1)
scene.frame_set(12)
shape_value = shape.value
check("glb_reimport_motion", sleeve is not None and shape is not None and re_motion > .3 and shape_value > .8,
      max_vertex_motion_m=round(re_motion,6), morph_value=shape_value, default_morph_value=default_shape_value,
      binding="explicit imported shape-key action", vertex_groups=len(sleeve.vertex_groups), actions=len(bpy.data.actions))
receipt["script_sha256"] = hashlib.sha256(Path(__file__).read_bytes()).hexdigest()
receipt["pass"] = all(x["pass"] for x in receipt["checks"].values())
(out / "receipt.json").write_text(json.dumps(receipt, indent=2)+"\n")
print(json.dumps(receipt, indent=2))
if not receipt["pass"]:
    raise SystemExit(1)
