"""Opt-in evidence for existing Blender and Godot routes; no installs or new runtime bindings."""
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]

BLENDER = r"""
import bpy, json, math, pathlib, sys
from mathutils import Quaternion
out = pathlib.Path(sys.argv[-1])
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.mesh.primitive_cube_add(size=1)
cube = bpy.context.object
bpy.ops.object.mode_set(mode='EDIT')
bpy.ops.mesh.select_all(action='SELECT')
bpy.ops.uv.smart_project(island_margin=0.03)
bpy.ops.object.mode_set(mode='OBJECT')
uv = cube.data.uv_layers.active.data
coords = [(float(v.uv.x),float(v.uv.y)) for v in uv]
assert all(0 <= a <= 1 and 0 <= b <= 1 for a,b in coords)
areas = []
polygons = []
for poly in cube.data.polygons:
    pts = [coords[i] for i in poly.loop_indices]
    polygons.append(pts)
    areas.append(abs(sum(pts[i][0]*pts[(i+1)%len(pts)][1]-pts[(i+1)%len(pts)][0]*pts[i][1] for i in range(len(pts))))/2)
assert len(areas) == 6 and min(areas) > 0
# Cube faces are convex. Separating axes exclude positive-area intersections.
def interior_overlap(a,b):
    for poly in (a,b):
        for i,p in enumerate(poly):
            q=poly[(i+1)%len(poly)]
            axis=(q[1]-p[1],p[0]-q[0])
            ap=[u*axis[0]+v*axis[1] for u,v in a]
            bp=[u*axis[0]+v*axis[1] for u,v in b]
            if min(max(ap),max(bp))-max(min(ap),min(bp)) <= 1e-7:
                return False
    return True
assert not any(interior_overlap(a,b) for i,a in enumerate(polygons) for b in polygons[i+1:])

mat = bpy.data.materials.new('Original diagnostic PBR')
mat.use_nodes = True
cube.data.materials.append(mat)
nodes = mat.node_tree.nodes
links = mat.node_tree.links
p = nodes.get('Principled BSDF')
p.inputs['Base Color'].default_value = (0.25,0.5,0.75,1)
p.inputs['Roughness'].default_value = 0.4
p.inputs['Metallic'].default_value = 0.2
scene = bpy.context.scene
scene.render.engine = 'CYCLES'
scene.cycles.device = 'CPU'
scene.cycles.samples = 1
scene.render.bake.margin = 1
scene.render.bake.use_clear = True
maps = {}
for channel, kind in [('base_color','DIFFUSE'),('roughness','ROUGHNESS'),('normal','NORMAL'),('metallic','EMIT')]:
    img = bpy.data.images.new(channel, width=32, height=32, alpha=True)
    if channel != 'base_color':
        img.colorspace_settings.name = 'Non-Color'
    tex = nodes.new('ShaderNodeTexImage')
    tex.image = img
    nodes.active = tex
    if channel == 'base_color':
        scene.render.bake.use_pass_direct = False
        scene.render.bake.use_pass_indirect = False
        scene.render.bake.use_pass_color = True
    if channel == 'metallic':
        em = nodes.new('ShaderNodeEmission')
        em.inputs['Color'].default_value = (0.2,0.2,0.2,1)
        links.new(em.outputs['Emission'], nodes.get('Material Output').inputs['Surface'])
        nodes.active = tex
    bpy.ops.object.bake(type=kind)
    pixels = list(img.pixels)
    samples = [pixels[i:i+3] for i in range(0,len(pixels),4) if pixels[i+3]>0.5]
    assert len(samples) > 32, (channel,len(samples))
    assert all(math.isfinite(v) for pix in samples for v in pix)
    # Select values near expected shader response; avoid unused UV texels and edges.
    target = {'base_color':(0.25,0.5,0.75),'roughness':(0.4,)*3,'normal':(0.5,0.5,1.0),'metallic':(0.2,)*3}[channel]
    # Color bake uses image colorspace conversion; data-map values should be linear.
    if channel != 'base_color':
        assert any(max(abs(a-b) for a,b in zip(pix,target)) < .025 for pix in samples), (channel,samples[:3])
    else:
        assert any(pix[2]>pix[1]>pix[0]>0 for pix in samples)
    img.filepath_raw = str(out/(channel+'.png'))
    img.file_format = 'PNG'
    img.save()
    maps[channel]={'size':[32,32],'alpha_positive_texels':len(samples),'channel_min_max':[[round(min(p[i] for p in samples),6),round(max(p[i] for p in samples),6)] for i in range(3)]}
    nodes.remove(tex)
# Two original two-bone rigs with different names and lengths, matching rest axes.
def rig(name,names,length):
    data=bpy.data.armatures.new(name); obj=bpy.data.objects.new(name,data)
    scene.collection.objects.link(obj)
    bpy.context.view_layer.objects.active=obj
    bpy.ops.object.select_all(action='DESELECT');obj.select_set(True)
    bpy.ops.object.mode_set(mode='EDIT')
    parent=None
    for i,n in enumerate(names):
        b=data.edit_bones.new(n);b.head=(0,i*length,0);b.tail=(0,(i+1)*length,0)
        if parent:b.parent=parent;b.use_connect=True
        parent=b
    bpy.ops.object.mode_set(mode='OBJECT')
    return obj
src=rig('Source',['upper','lower'],1.0)
dst=rig('Target',['a','b'],1.5)
for source,target in zip(['upper','lower'],['a','b']):
    s=src.pose.bones[source];s.rotation_mode='QUATERNION'
    for frame,angle in [(1,0),(5,math.pi/4),(9,-math.pi/6)]:
        s.rotation_quaternion=Quaternion((0,0,1),angle)
        s.keyframe_insert('rotation_quaternion',frame=frame)
    t=dst.pose.bones[target];t.rotation_mode='QUATERNION'
    c=t.constraints.new('COPY_ROTATION');c.target=src;c.subtarget=source
    c.owner_space='LOCAL';c.target_space='LOCAL'
poses=[]
for frame in (1,5,9):
    scene.frame_set(frame)
    bpy.context.view_layer.update()
    deps=bpy.context.evaluated_depsgraph_get()
    s=src.evaluated_get(deps);d=dst.evaluated_get(deps)
    angles=[]
    for sn,dn in zip(['upper','lower'],['a','b']):
        sb=s.pose.bones[sn];db=d.pose.bones[dn]
        error=sb.matrix.to_quaternion().rotation_difference(db.matrix.to_quaternion()).angle
        assert min(error,abs(2*math.pi-error)) < 1e-4, (frame,error)
        assert abs(db.length-1.5)<1e-5
        angles.append(round(min(error,abs(2*math.pi-error)),6))
    tip=d.pose.bones['b'].tail
    poses.append({'frame':frame,'orientation_errors':angles,'target_tip':[round(float(x),6) for x in tip]})
assert poses[0]['target_tip'] != poses[1]['target_tip']
(out/'blender.json').write_text(json.dumps({'uv':{'nondegenerate_faces':len(areas),'interior_overlap_pairs':0,'uv_loops':len(coords),'min_face_area':round(min(areas),8),'max_face_area':round(max(areas),8)},'maps':maps,'retarget':{'source_bone_length':1,'target_bone_length':1.5,'frames':poses}},sort_keys=True))
"""

REPLAY = r"""
extends SceneTree
func _initialize():
    call_deferred("check")
func check():
    var scene = load("res://main.tscn").instantiate()
    root.add_child(scene)
    scene.set_process(false)
    var trace = []
    for tick in range(180):
        var direction = Vector2.RIGHT
        if "--changed" in OS.get_cmdline_user_args() and tick == 140:
            direction = Vector2.LEFT
        scene.move_player(direction, 1.0 / 60.0)
        trace.append([tick, scene.player.x, scene.player.y, scene.won])
    print("REPLAY_JSON:" + JSON.stringify(trace))
    scene.queue_free()
    quit(0)
"""


def run(args, marker=None):
    p = subprocess.run([str(x) for x in args], cwd=ROOT, text=True, stdout=subprocess.PIPE,
                       stderr=subprocess.STDOUT, timeout=180)
    if p.returncode or (marker and marker not in p.stdout):
        raise RuntimeError(f"{args[0]} exit={p.returncode}: {p.stdout[-5000:]}")
    return p.stdout


def sha(data):
    return hashlib.sha256(data).hexdigest()


def main():
    blender, godot = shutil.which("blender"), shutil.which("godot")
    if not blender or not godot:
        raise SystemExit("Existing trusted Blender and Godot on PATH required")
    commit = run(["git", "rev-parse", "HEAD"]).strip()
    evidence = {"source_commit":commit, "reproducer_sha256":sha(Path(__file__).read_bytes()),
                "python":sys.version.split()[0], "git":run(["git","--version"]).strip(),
                "blender":run([blender,"--version"]).splitlines()[0], "godot":run([godot,"--version"]).strip(), "runs":[]}
    with tempfile.TemporaryDirectory(prefix="gbd-production-") as work:
        for i in range(2):
            d = Path(work)/str(i);d.mkdir()
            script = d/"blender.py";script.write_text(BLENDER)
            run([blender,"--background","--factory-startup","--threads","1","--python-exit-code","1","--python-expr",f"exec(compile(open({str(script)!r}).read(),{str(script)!r},'exec'))","--",d])
            layout = json.loads((d/"blender.json").read_text())
            pngs = {p.name:sha(p.read_bytes()) for p in sorted(d.glob("*.png"))}
            assert len(pngs)==4
            for png in sorted(d.glob("*.png")):
                run([sys.executable,ROOT/"pipelines/validate_assets.py",png])
            archive = d/"starter.zip"
            # Git archive is a pre-existing acquisition/packaging route; commit timestamp and order are pinned.
            run(["git","archive","--format=zip","--prefix=game/","--output",archive,commit,"templates/2d-top-down"])
            with zipfile.ZipFile(archive) as z:
                entries = {n:sha(z.read(n)) for n in z.namelist() if not n.endswith("/")}
                tracked = run(["git","ls-tree","-r","--name-only",commit,"templates/2d-top-down"]).splitlines()
                assert set(entries)=={"game/"+path for path in tracked}
                for path in tracked:
                    expected=subprocess.check_output(["git","show",f"{commit}:{path}"],cwd=ROOT)
                    assert entries["game/"+path]==sha(expected)
                z.extractall(d)
            project=d/"game/templates/2d-top-down"
            run([godot,"--headless","--path",project,"--","--smoke"],"PLAYTEST PASS")
            replay=project/"replay_probe.gd";replay.write_text(REPLAY)
            def trace(changed=False):
                args=[godot,"--headless","--path",project,"--script",replay]
                if changed:args+=["--","--changed"]
                data=run(args,"REPLAY_JSON:")
                return json.loads(next(line.split("REPLAY_JSON:",1)[1] for line in data.splitlines() if "REPLAY_JSON:" in line))
            original=trace();altered=trace(True)
            assert len(original)==len(altered)==180 and any(row[3] for row in original) and original!=altered
            assert original[:140]==altered[:140] and original[140]!=altered[140]
            evidence["runs"].append({"blender":layout,"map_sha256":pngs,"package_sha256":sha(archive.read_bytes()),
                "package_entries":entries,"package_smoke":"PLAYTEST PASS","replay_ticks":len(original),
                "replay_sha256":sha(json.dumps(original,separators=(",",":")).encode()),"first_changed_tick":140,
                "changed_trace_sha256":sha(json.dumps(altered,separators=(",",":")).encode())})
    a,b=evidence["runs"]
    evidence["identical_runs"]=a==b
    print(json.dumps(evidence,indent=2,sort_keys=True))
    if not evidence["identical_runs"]:raise SystemExit(1)


if __name__=="__main__":main()
