"""Low-poly asset kit: tiny mesh-building helpers on top of bpy.
Units are metres. In Blender the bow points to -Y and Z is up, so in glTF / Three.js the bow points to +Z and Y is up.
Origin of every boat = centre of the hull at the waterline. Origin of every prop = ground or waterline contact point."""
import bpy, math, random
from mathutils import Vector, Matrix
from mathutils.bvhtree import BVHTree

PAL = {
 # timber and hull
 'tar':'#2B2E2F','wood':'#86694B','wood_l':'#AE8D64','wood_d':'#5E4A37','bamboo':'#BFA774','thatch':'#A8925F','rope':'#B9AB8A',
 # paint
 'white':'#EDF0EB','cream':'#DCD9C8','blue':'#2F6C9E','blue_l':'#7FB0CC','red':'#AE4038','red_d':'#7E322E','green':'#3E7C5E','green_d':'#2C5646','marigold':'#D2A040','orange':'#C8662F','teal':'#2F7F84','pink':'#C9A09A',
 # metal, rubber, glass
 'steel':'#8B979B','steel_d':'#566166','rust':'#84503F','black':'#1E2224','glass':'#39525C','patrol':'#74838A','patrol_d':'#4C5A61','alu':'#B8C0C1','concrete':'#B4B5AE','concrete_d':'#8E918B','brick':'#A4604C','tin':'#9FADB0','tin_r':'#8E5B4B',
 # people
 'skin':'#8C5F45','skin_l':'#A57556','hair':'#23201F','lungi':'#3C6480','lungi2':'#DDE2DC','genji':'#EFF1EC','gamcha':'#AF3B36','gamcha2':'#EBE6DA','sari':'#2F7A6B','sari2':'#C6A24C','mathal':'#C2A86E','rain':'#54747A',
 'olive':'#66704F','olive_d':'#4B5540','olive_l':'#7F8864','navy':'#2C3E4C',
 # nature
 'leaf':'#6E8F60','leaf_d':'#4C7550','leaf_l':'#90A871','palm':'#64865A','trunk':'#7C6750','mangrove':'#48704F','mangrove_d':'#365942','hyacinth':'#5F9455','hyacinth_f':'#A795C6','paddy':'#9DB06E','paddy_w':'#8A9B74','sand':'#D8CCAC','mud':'#8D7B61','coco':'#7FA255','fish':'#A9B8BE','croc':'#5B6650','dolphin':'#7C878C',
 # signals
 'sig_red':'#CF4338','sig_green':'#2F9E6B','sig_yellow':'#DDB23E','lamp':'#F4E3A8'}
def lin(h):
    h=h.lstrip('#'); c=[int(h[i:i+2],16)/255 for i in (0,2,4)]
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in c)
LIN={k:lin(v) for k,v in PAL.items()}

class M:
    """A mesh under construction: verts, faces, one palette key per face."""
    def __init__(s): s.v=[]; s.f=[]; s.c=[]
    def add(s,v,f,c):
        cl=c if isinstance(c,list) else [c]*len(f); seen=set(); o=len(s.v); s.v+= [tuple(p) for p in v]
        for q,k in zip(f,cl):          # the material is double sided, so a reversed copy of a face is dropped
            key=tuple(sorted(q))
            if key in seen or len(set(q))<3: continue
            seen.add(key); s.f.append(tuple(i+o for i in q)); s.c.append(k)
        return s
    def box(s,c,size,col,rz=0,rx=0,ry=0,top=1.0,topy=None,cols=None):
        x,y,z=[d/2 for d in size]; ty=top if topy is None else topy
        v=[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x*top,-y*ty,z),(x*top,-y*ty,z),(x*top,y*ty,z),(-x*top,y*ty,z)]
        R=Matrix.Rotation(rz,3,'Z')@Matrix.Rotation(rx,3,'X')@Matrix.Rotation(ry,3,'Y'); v=[R@Vector(p)+Vector(c) for p in v]
        return s.add(v,[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],cols or col)
    def cyl(s,a,b,r0,r1,col,n=8,caps=True):
        a,b=Vector(a),Vector(b); d=(b-a).normalized(); u=d.orthogonal().normalized(); w=d.cross(u); v=[]
        for p,r in((a,r0),(b,r1)):
            for i in range(n):
                t=2*math.pi*i/n; v.append(p+(u*math.cos(t)+w*math.sin(t))*r)
        f=[(i,(i+1)%n,n+(i+1)%n,n+i) for i in range(n)]
        if caps: f+=[tuple(range(n-1,-1,-1)),tuple(range(n,2*n))]
        return s.add(v,f,col)
    def ball(s,c,r,col,seg=7,rings=5,sc=(1,1,1),jit=0,seed=0):
        rnd=random.Random(seed); v=[(0,0,-1)]; 
        for j in range(1,rings):
            ph=-math.pi/2+math.pi*j/rings
            for i in range(seg):
                t=2*math.pi*(i+.5*(j%2))/seg; v.append((math.cos(ph)*math.cos(t),math.cos(ph)*math.sin(t),math.sin(ph)))
        v.append((0,0,1)); f=[]
        for i in range(seg): f.append((0,1+(i+1)%seg,1+i))
        for j in range(rings-2):
            a,b=1+j*seg,1+(j+1)*seg
            for i in range(seg): f.append((a+i,a+(i+1)%seg,b+(i+1)%seg,b+i))
        a=1+(rings-2)*seg; e=len(v)-1
        for i in range(seg): f.append((a+i,a+(i+1)%seg,e))
        v=[tuple(c[k]+q[k]*r*sc[k]*(1+jit*(rnd.random()-.5)) for k in range(3)) for q in v]
        return s.add(v,f,col)
    def loft(s,rings,col,close=False,cap=False,colfn=None):
        n=len(rings[0]); v=[p for r in rings for p in r]; f=[]; c=[]; m=n if close else n-1
        for j in range(len(rings)-1):
            for i in range(m):
                f.append((j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i)); c.append(colfn(j,i) if colfn else col)
        if cap: f+=[tuple(range(n-1,-1,-1)),tuple(range(len(v)-n,len(v)))]; c+=[col]*2
        return s.add(v,f,c)
    def quad(s,p,col): return s.add(p,[tuple(range(len(p)))],col)
    def arch(s,y0,y1,w,h,z,col,n=8,th=.05,ribs=0,ribcol='bamboo',w1=None,h1=None,inner='wood_d'):
        """half-barrel hood (chhoi) running along Y"""
        w1=w1 or w; h1=h1 or h
        def ring(y,ww,hh): return [(ww/2*math.cos(math.pi*i/n),y,z+hh*math.sin(math.pi*i/n)) for i in range(n+1)]
        s.loft([ring(y0,w,h),ring((y0+y1)/2,(w+w1)/2*1.03,(h+h1)/2*1.04),ring(y1,w1,h1)],col)
        i0,i1=[[(x*.95,y,z+(zz-z)*.95) for x,y,zz in r] for r in (ring(y1,w1,h1),ring(y0,w,h))]; s.loft([i0,i1],inner)
        for r in (ring(y0,w,h),ring(y1,w1,h1)): s.tube(r,th,ribcol,4)
        for k in range(1,ribs+1):
            t=k/(ribs+1); s.tube(ring(y0+(y1-y0)*t,(w+(w1-w)*t)*1.03,(h+(h1-h)*t)*1.04),th*.7,ribcol,3)
        return s
    def tube(s,pts,r,col,n=5):
        for a,b in zip(pts[:-1],pts[1:]): s.cyl(a,b,r,r,col,n,False)
        return s
    def xf(s,mat): s.v=[tuple(mat@Vector(p)) for p in s.v]; return s
    def join(s,o,loc=(0,0,0),rz=0,sc=1):
        R=Matrix.Translation(loc)@Matrix.Rotation(rz,4,'Z')@Matrix.Scale(sc,4); return s.add([R@Vector(p) for p in o.v],o.f,list(o.c))

def interp(t,keys):
    for (a,x),(b,y) in zip(keys[:-1],keys[1:]):
        if t<=b:
            u=(t-a)/(b-a) if b>a else 0; u=u*u*(3-2*u); return x+(y-x)*u
    return keys[-1][1]

def hull(m,L,beam,keel,sheer,n=14,round_=.75,band=None,col='wood',inner='wood_l',floor=None,lip='wood_d',lipw=.07,bottom='tar',wl=.0,flare=1.0,trans=False,deck=None,deckcol='wood_l'):
    """Loft a hull. t=0 stern (+Y) .. t=1 bow (-Y). beam/keel/sheer are (t,value) key lists in metres.
    band=(colour,height) paints a stripe under the gunwale. floor=z of the inside floor, deck=z of a closed deck."""
    S=[]; IN=[]; LIPO=[]; LIPI=[]
    prof=[(1.0,1.0),(.985,.78),(.93,.5),(.72,.2),(.36,.03),(0,0)]
    for j in range(n+1):
        t=j/n; y=L/2-L*t; b=interp(t,beam)/2; k=interp(t,keel); h=interp(t,sheer); r=[]
        for sx in (1,-1):
            pr=prof if sx==1 else prof[::-1][1:]
            for px,pz in pr:
                px=px**round_ if px>0 else 0; r.append((sx*b*px*(flare+(1-flare)*pz),y,k+(h-k)*pz))
        S.append(r)
    nn=len(S[0])
    def cf(j,i):
        z=sum(S[a][b][2] for a,b in((j,i),(j,i+1),(j+1,i),(j+1,i+1)))/4
        if band and i in (0,nn-2): return band
        return bottom if z<wl else col
    m.loft(S,col,colfn=cf)
    if trans or True: m.add(S[0],[tuple(range(nn))],[col]); m.add(S[-1],[tuple(range(nn-1,-1,-1))],[col])
    for j in range(n+1):
        t=j/n; y=L/2-L*t; b=interp(t,beam)/2; h=interp(t,sheer); bi=max(.01,b-lipw)
        LIPO.append([(b*1.02,y,h+.05),(bi,y,h+.05)]); LIPI.append([(-bi,y,h+.05),(-b*1.02,y,h+.05)])
        if deck is None:
            k=interp(t,keel); fl=min(h-.03,max(floor if floor is not None else -.1,k+.24*(h-k)+.05)); IN.append([(-bi,y,h+.05),(-bi*.72,y,fl),(bi*.72,y,fl),(bi,y,h+.05)])
    m.loft(LIPO,lip); m.loft(LIPI,lip)
    o=[[(b[0][0],b[0][1],b[0][2]-.1),b[0]] for b in LIPO]; m.loft(o,lip); o=[[b[1],(b[1][0],b[1][1],b[1][2]-.1)] for b in LIPI]; m.loft(o,lip)
    if deck is None: m.loft(IN,inner)
    else:
        D=[]
        for j in range(n+1):
            t=j/n; y=L/2-L*t; b=max(.01,interp(t,beam)/2-lipw); z=deck if not callable(deck) else deck(t); D.append([(-b,y,z),(b,y,z)])
        m.loft(D,deckcol)
        w=[[(-b[0][0]*-1,b[0][1],b[0][2]),( b[0][0],b[0][1],interp(j/n,sheer)+.05)] for j,b in enumerate(D)]; m.loft(w[::-1],col)
        w=[[(b[1][0],b[1][1],b[1][2]),(b[1][0],b[1][1],interp(j/n,sheer)+.05)] for j,b in enumerate(D)]; m.loft(w,col)
    return m

class Asset:
    def __init__(s,name,group): s.name=name; s.group=group; s.nodes=[]; s.emp=[]
    def part(s,name,m,pivot=(0,0,0),parent=None): s.nodes.append((name,m,pivot,parent)); return m
    def empty(s,name,loc,parent=None): s.emp.append((name,loc,parent))

AO_DIRS=[]
_r=random.Random(7)
for i in range(22):
    z=(i+.5)/22; t=i*2.399963; q=math.sqrt(1-z*z); AO_DIRS.append(Vector((q*math.cos(t),q*math.sin(t),z)))

def build(asset,ao=True,ao_dist=None):
    """Create Blender objects with flat normals and COLOR_0 = palette colour x baked AO."""
    root=bpy.data.objects.new(asset.name,None); bpy.context.collection.objects.link(root); objs={}
    allv=[]; allf=[]
    for nm,m,pv,pa in asset.nodes:
        o=len(allv); allv+= [Vector(p) for p in m.v]; allf+=[tuple(i+o for i in f) for f in m.f]
    size=max((max(p[k] for p in allv)-min(p[k] for p in allv)) for k in range(3)) if allv else 1
    dist=ao_dist or max(.6,min(4,size*.22)); tree=BVHTree.FromPolygons(allv,allf) if ao else None
    zmin=min(p.z for p in allv)
    tris=0
    for nm,m,pv,pa in asset.nodes:
        me=bpy.data.meshes.new(asset.name+'_'+nm); P=Vector(pv); me.from_pydata([tuple(Vector(p)-P) for p in m.v],[],m.f); me.validate(clean_customdata=False)
        col=me.color_attributes.new('Color','FLOAT_COLOR','CORNER'); 
        for p in me.polygons: p.use_smooth=False; tris+=len(p.vertices)-2
        for pi,p in enumerate(me.polygons):
            base=LIN[m.c[pi]] if pi<len(m.c) else LIN['wood']; n=p.normal; ce=p.center+P
            T=n.orthogonal().normalized() if n.length>0 else Vector((1,0,0)); Bt=n.cross(T); 
            for li in p.loop_indices:
                co=me.vertices[me.loops[li].vertex_index].co+P; a=1.0
                if ao and n.length>0:
                    q=co.lerp(ce,.12)+n*.012; hit=0
                    for d in AO_DIRS:
                        w=T*d.x+Bt*d.y+n*d.z; h=tree.ray_cast(q,w,dist)
                        if h[0] is not None: hit+=1-(h[3]/dist)*.6
                    a=1-.62*hit/len(AO_DIRS)
                col.data[li].color=(base[0]*a,base[1]*a,base[2]*a,1)
        me.materials.append(shared()); ob=bpy.data.objects.new(nm,me); bpy.context.collection.objects.link(ob); objs[nm]=ob
        par=objs[pa] if pa else root; pp=Vector(next(x[2] for x in asset.nodes if x[0]==pa)) if pa else Vector((0,0,0)); ob.parent=par; ob.location=P-pp
    for nm,loc,pa in asset.emp:
        e=bpy.data.objects.new(nm,None); e.empty_display_size=.3; bpy.context.collection.objects.link(e); e.parent=objs[pa] if pa else root
        pp=Vector(next(x[2] for x in asset.nodes if x[0]==pa)) if pa else Vector((0,0,0)); e.location=Vector(loc)-pp
    return root,tris

def shared():
    mt=bpy.data.materials.get('kit_vertex')
    if mt: return mt
    mt=bpy.data.materials.new('kit_vertex'); mt.use_nodes=True; nt=mt.node_tree; b=nt.nodes['Principled BSDF']; b.inputs['Roughness'].default_value=.85
    a=nt.nodes.new('ShaderNodeVertexColor'); a.layer_name='Color'; nt.links.new(a.outputs['Color'],b.inputs['Base Color']); mt.use_backface_culling=False; return mt

def export(root,path):
    bpy.ops.object.select_all(action='DESELECT')
    def sel(o): o.select_set(True); [sel(c) for c in o.children]
    sel(root); bpy.context.view_layer.objects.active=root
    bpy.ops.export_scene.gltf(filepath=path,export_format='GLB',use_selection=True,export_yup=True,export_apply=False,export_materials='EXPORT',export_vertex_color='ACTIVE',export_all_vertex_colors=False,export_texcoords=False,export_animations=False,export_skins=False,export_morph=False)
