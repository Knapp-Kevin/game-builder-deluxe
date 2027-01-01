import bpy,json,math
from mathutils import Vector
from mathutils.geometry import tessellate_polygon
from pathlib import Path
root=Path(__file__).resolve().parent
bpy.ops.wm.read_factory_settings(use_empty=True)
cases={'jaeger':['front','back','side','topsleeve','undersleeve','collar','collarStand','underCollar','frontFacing','pocket','chestPocketWelt'],'simon':['frontLeft','frontRight','back','yoke','sleeve','collar','collarStand','cuff']}
def sample(ops):
 a=[]
 for op in ops:
  typ=op['type']
  if typ in ('move','line'):a.append(tuple(op['to'][k]/1000 for k in ('x','y')))
  elif typ=='curve':
   p=a[-1]; c1=tuple(op['cp1'][k]/1000 for k in ('x','y'));c2=tuple(op['cp2'][k]/1000 for k in ('x','y'));q=tuple(op['to'][k]/1000 for k in ('x','y'))
   for j in range(1,65):
    t=j/64; a.append(tuple((1-t)**3*p[i]+3*t*(1-t)**2*c1[i]+3*t*t*(1-t)*c2[i]+t**3*q[i] for i in range(2)))
  elif typ=='close':a.append(a[0])
 return a
def dist(a,b):return math.hypot(a[0]-b[0],a[1]-b[1])
result=[]
for d,parts in cases.items():
 data=json.loads((root/(d+'.json')).read_text())
 coll=bpy.data.collections.new(d);bpy.context.scene.collection.children.link(coll)
 for n in parts:
  key=d+'.'+n;s=sample(data[key]['paths']['seam']['ops']); end_gap=dist(s[0],s[-1]); a=[]
  for p in s:
   if not a or dist(p,a[-1])>1e-9:a.append(p)
  if dist(a[-1],a[0])<1e-9:a.pop()
  area=abs(sum(p[0]*q[1]-q[0]*p[1] for p,q in zip(a,a[1:]+a[:1])))/2
  v=[Vector((x,y,0)) for x,y in a]; faces=tessellate_polygon([v])
  geo=bpy.data.meshes.new(d+' '+n);geo.from_pydata(v,[],faces);geo.update()
  ob=bpy.data.objects.new(key,geo);coll.objects.link(ob)
  ob.location.x=(len(result)%5)*1.35; ob.location.y=(len(result)//5)*1.2
  actual=sum(p.area for p in geo.polygons)
  err=abs(actual-area)/area if area else float('inf')
  result.append({'part':key,'boundary_vertices':len(v),'triangles':len(faces),'closed_gap_m':end_gap,'shoelace_area_m2':area,'blender_area_m2':actual,'relative_error':err,'pass':end_gap<1e-6 and area>1e-6 and err<1e-5 and len(faces)>0})
out=root/'panels';out.mkdir(exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=str(out/'draft_panels.blend'))
summary={'blender':bpy.app.version_string,'parts':result,'passed':sum(r['pass'] for r in result),'total':len(result),'pass':all(r['pass'] for r in result),'scope':'2D seam polygon tessellation only; boundary sampled cubic Beziers; no seam pairing, cloth draping, or fit qualification'}
(out/'receipt.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps({'passed':summary['passed'],'total':summary['total'],'failed':[r for r in result if not r['pass']]},indent=2))
if not summary['pass']:raise SystemExit(1)
