import json, subprocess, tempfile, shutil, pathlib, queue, threading, argparse
parser=argparse.ArgumentParser(description='Create and load an MCP scene in an isolated copy of the 2D starter.')
parser.add_argument('config', type=pathlib.Path)
args=parser.parse_args()
root=pathlib.Path(__file__).resolve().parents[1]
cfg=json.loads(args.config.read_text(encoding='utf-8'))['mcpServers']['godot']
p=subprocess.Popen([cfg['command'],*cfg['args']],stdin=subprocess.PIPE,stdout=subprocess.PIPE,text=True)
messages=queue.Queue()
def reader():
 for line in p.stdout: messages.put(line)
threading.Thread(target=reader,daemon=True).start()
def req(i,method,params):
 p.stdin.write(json.dumps(dict(jsonrpc='2.0',id=i,method=method,params=params))+'\n');p.stdin.flush()
 r=json.loads(messages.get(timeout=30))
 if r.get('error') or r.get('id') != i: raise RuntimeError(str(r))
 return r['result']
def call(i,name,args):
 r=req(i,'tools/call',{'name':name,'arguments':args})
 print(name,str(r)[:250])
 if r.get('isError'): raise RuntimeError(str(r))
 return r
try:
 req(1,'initialize',{'protocolVersion':'2024-11-05','capabilities':{},'clientInfo':{'name':'gbd-wiring','version':'1'}})
 p.stdin.write('{"jsonrpc":"2.0","method":"notifications/initialized"}\n');p.stdin.flush()
 with tempfile.TemporaryDirectory() as t:
  dst=pathlib.Path(t)/'project';shutil.copytree(root/'templates/2d-top-down',dst,ignore=shutil.ignore_patterns('.godot'))
  a={'projectPath':str(dst),'scenePath':'mcp_smoke.tscn'}
  call(2,'get_project_info',{'projectPath':str(dst)})
  call(3,'create_scene',{**a,'rootNodeType':'Node2D'})
  call(4,'add_node',{**a,'nodeType':'Sprite2D','nodeName':'Probe'})
  f=dst/'mcp_smoke.tscn'
  if not f.is_file() or 'Probe' not in f.read_text(): raise RuntimeError('MCP did not save expected node')
  subprocess.run(['godot','--headless','--path',str(dst),'res://mcp_smoke.tscn','--quit-after','1'],check=True,timeout=30)
  print('MCP WIRING PASS')
finally:
 p.terminate()
 try: p.wait(timeout=5)
 except subprocess.TimeoutExpired:
  p.kill();p.wait()
