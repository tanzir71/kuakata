"""Build the GLB kit.   pip install bpy==5.3.1
  python build_assets.py --out ../../public/models                      every model in boats.py and props.py
  python build_assets.py --out ../../public/models --only dingi majhi   a few of them
  python build_assets.py --out ../../public/models --from cars houses   your own modules
A module lists its makers in PEOPLE, BOATS, PROPS or MODELS. Each maker returns an Asset."""
import sys, os, json, time, argparse, importlib
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from kit import *
A=argparse.ArgumentParser(); A.add_argument('--out',required=True); A.add_argument('--only',nargs='*',default=[]); A.add_argument('--from',dest='mods',nargs='*',default=['boats','props']); a_=A.parse_args()
OUT=a_.out; want=set(a_.only); man=[]; t0=time.time(); makers=[]
for m in a_.mods:
    mod=importlib.import_module(m); [makers.extend(getattr(mod,k,[])) for k in ('PEOPLE','BOATS','PROPS','MODELS')]
bpy.ops.wm.read_factory_settings(use_empty=True)
for f in makers:
    a=f()
    if want and a.name not in want: continue
    root,tris=build(a); d=os.path.join(OUT,a.group); os.makedirs(d,exist_ok=True); p=os.path.join(d,a.name+'.glb'); export(root,p)
    vs=[v for _,m,_,_ in a.nodes for v in m.v]; bb=[[round(min(v[k] for v in vs),2) for k in range(3)],[round(max(v[k] for v in vs),2) for k in range(3)]]
    man.append(dict(name=a.name,group=a.group,file=f'{a.group}/{a.name}.glb',tris=tris,bytes=os.path.getsize(p),size=dict(length_z=round(bb[1][1]-bb[0][1],2),width_x=round(bb[1][0]-bb[0][0],2),height_y=round(bb[1][2]-bb[0][2],2)),below_origin=round(-bb[0][2],2),meshNodes=[n for n,_,_,_ in a.nodes],sockets=[n for n,_,_ in a.emp]))
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    print(a.name,tris,round(time.time()-t0,1),flush=True)
mf=os.path.join(OUT,'manifest.json'); old=json.load(open(mf)) if want and os.path.exists(mf) else []
new={m['name']:m for m in old}; new.update({m['name']:m for m in man}); json.dump(list(new.values()),open(mf,'w'),indent=1); print('TOTAL',len(new),sum(x['tris'] for x in new.values()),'triangles,',round(sum(x['bytes'] for x in new.values())/1e6,2),'MB')
