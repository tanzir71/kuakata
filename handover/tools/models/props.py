from kit import *
R=random.Random
def A(name,group='props'): return Asset(name,group)
def one(name,m,group='props',**e):
    a=A(name,group); a.part(name+'_mesh',m); [a.empty(k,v) for k,v in e.items()]; return a
# ---------- hazards
def hyacinth():
    m=M(); r=R(3)
    for i in range(46):
        t=r.random()*6.28; q=2.1*math.sqrt(r.random()); x,y=q*math.cos(t)*1.2,q*math.sin(t); s=.28+.2*r.random()
        for k in range(3): u=t+k*2.1+r.random(); m.add([(x,y,.0),(x+s*math.cos(u-.5)*.8,y+s*math.sin(u-.5)*.8,.16),(x+s*1.25*math.cos(u),y+s*1.25*math.sin(u),.2),(x+s*math.cos(u+.5)*.8,y+s*math.sin(u+.5)*.8,.16)],[(0,1,2,3),(3,2,1,0)],r.choice(('hyacinth','hyacinth','leaf','leaf_l')))
        if r.random()<.22: m.cyl((x,y,.1),(x,y,.5),.02,.02,'leaf',3,False); m.ball((x,y,.55),.1,'hyacinth_f',5,4,(1,1,1.4))
    return one('hyacinth_mat',m,'hazards')
def stakes():
    m=M(); r=R(4)
    for i in range(13): x=-4+i*.66; m.cyl((x,r.uniform(-.1,.1),-1.4),(x+r.uniform(-.12,.12),r.uniform(-.15,.15),1.0+r.random()*.9),.055,.04,'bamboo',5)
    for z in(.25,.7): m.tube([(-4.1,.06,z),(4.1,.06,z)],.035,'bamboo',4)
    m.loft([[(-4,0,-.6),(4,0,-.6)],[(-4,0,.55),(4,0,.55)]],'rope'); return one('bamboo_stakes',m,'hazards')
def katha():
    m=M(); r=R(5)
    for i in range(26): t=r.random()*6.28; q=1.9*math.sqrt(r.random()); x,y=q*math.cos(t),q*math.sin(t); u=r.random()*6.28; l=.8+r.random()*1.1; m.cyl((x,y,-.4),(x+l*.6*math.cos(u),y+l*.6*math.sin(u),l*.75),.05,.02,r.choice(('trunk','wood_d','wood')),4)
    for i in range(7): t=i*.9; m.cyl((2.3*math.cos(t),2.3*math.sin(t),-1),(2.35*math.cos(t),2.35*math.sin(t),1.5),.05,.04,'bamboo',5)
    return one('katha_brush_pile',m,'hazards')
def net():
    m=M()
    for i in range(12): x=-5.5+i; m.ball((x,.15*math.sin(i),.06),.14,'orange' if i%4 else 'white',6,4)
    m.tube([(-5.5+i,.15*math.sin(i),.05) for i in range(12)],.025,'rope',3)
    for x in(-5.9,5.9): m.cyl((x,0,-.6),(x,0,1.7),.04,.03,'bamboo',5); m.add([(x,0,1.7),(x,0,1.25),(x+.6,0,1.45)],[(0,1,2),(2,1,0)],'sig_red')
    return one('net_floats',m,'hazards')
def log():
    m=M(); m.cyl((-.15,1.9,.05),(.1,-1.9,.1),.27,.2,'trunk',7); m.cyl((.05,.3,.15),(.65,.0,.65),.08,.05,'trunk',5); m.cyl((-.1,1.9,.05),(-.11,1.93,.05),.22,.22,'wood_l',7); return one('drift_log',m,'hazards')
def braft():
    m=M(); r=R(6)
    for k in range(3):
        for i in range(11): m.cyl((-1.5+i*.3,6-k*4.2+r.uniform(-.2,.2),.1),(-1.5+i*.3,2.1-k*4.2+r.uniform(-.2,.2),.1),.15,.13,'bamboo' if (i+k)%3 else 'leaf_l',6)
        m.cyl((-1.8,4-k*4.2,.28),(1.8,4-k*4.2,.28),.06,.06,'wood_d',5)
    m.arch(1.4,-.4,1.7,1.1,.25,'thatch',n=6,ribs=1); return one('bamboo_timber_raft',m,'hazards',crew=(0,4.8,.3))
def buoy(c):
    def f():
        m=M(); m.cyl((0,0,-.4),(0,0,.45),.75,.75,c,10); m.cyl((0,0,.45),(0,0,.6),.75,.5,c,10)
        for k in range(4): t=k*math.pi/2+.78; m.cyl((.5*math.cos(t),.5*math.sin(t),.5),(.16*math.cos(t),.16*math.sin(t),2.1),.05,.04,'white',4)
        if c=='sig_red': m.cyl((0,0,2.1),(0,0,2.55),.26,.26,c,8)
        elif c=='sig_green': m.cyl((0,0,2.1),(0,0,2.65),.32,.02,c,8)
        else: m.box((0,0,2.35),(.5,.06,.5),c,ry=.78); m.box((0,0,2.35),(.06,.5,.5),c,rx=.78)
        m.ball((0,0,2.78),.11,'lamp',6,4); return one({'sig_red':'buoy_red','sig_green':'buoy_green','sig_yellow':'buoy_border'}[c],m,'hazards',lamp=(0,0,2.8))
    return f
def marker():
    m=M(); m.cyl((0,0,-1.2),(.08,0,3.0),.07,.045,'bamboo',6); m.box((.1,0,2.55),(.8,.05,.55),'white'); m.box((.1,-.01,2.55),(.82,.05,.16),'sig_red'); return one('channel_marker',m,'hazards')
def wreck():
    m=M(); hull(m,14,[(0,3.0),(.3,4.2),(.8,3.2),(1,.2)],[(0,-.6),(.5,-.9),(1,1.2)],[(0,1.6),(.6,1.5),(1,3.0)],deck=.9,col='rust',band='steel_d',bottom='rust',wl=-9,deckcol='steel_d',lip='rust'); m.box((0,1.5,2.0),(2.8,3.0,2.0),'steel'); m.box((0,0,2.2),(2.2,.06,.6),'black'); m.xf(Matrix.Translation((0,1.0,-.9))@Matrix.Rotation(.42,4,'Y')@Matrix.Rotation(.2,4,'X')); return one('wreck',m,'hazards')
def dredger():
    a=A('dredger','hazards'); m=M(); m.box((0,0,.45),(5.2,11,1.5),'rust'); m.box((0,0,1.23),(5.0,10.8,.08),'steel_d'); m.box((0,2.5,2.5),(3.6,4.2,2.5),'sig_yellow'); m.box((0,2.5,3.85),(4.0,4.8,.14),'steel_d'); m.box((0,.36,2.9),(2.8,.06,.8),'glass')
    for s in(1,-1): m.cyl((s*1.7,-4.6,1.2),(0,-5.6,5.6),.12,.1,'sig_yellow',5); m.cyl((s*2.2,4.8,-1.5),(s*2.2,4.8,6.5),.18,.18,'steel',6)
    m.cyl((0,-5.0,1.2),(0,-9.2,-1.4),.35,.3,'steel',7); m.tube([(0,-5.6,5.6),(0,-8.4,-.7)],.04,'rope',3); a.part('body',m); m=M(); m.ball((0,-9.3,-1.5),.7,'steel_d',7,5); a.part('cutter',m,(0,-9.3,-1.5)); a.empty('pipe_out',(0,5.6,.5)); return a
def pipeline():
    m=M(); m.cyl((0,3,.45),(0,-3,.45),.24,.24,'rust',8); [m.cyl((0,y+.55,.12),(0,y-.55,.12),.48,.48,'steel_d',8) for y in(1.8,-1.8)]; m.cyl((0,3.0,.45),(0,2.85,.45),.34,.34,'steel',8); m.cyl((0,-2.85,.45),(0,-3,.45),.34,.34,'steel',8); return one('dredge_pipe',m,'hazards')
def croc():
    a=A('crocodile','hazards'); m=M(); Rg=[]
    for y,w,h in((2.6,.06,.05),(1.7,.2,.14),(.8,.42,.26),(-.4,.48,.3),(-1.2,.36,.24),(-1.6,.34,.24),(-2.4,.2,.14),(-2.75,.14,.09)): Rg.append([(w*math.cos(t),y,.02+h*math.sin(t)) for t in [2*math.pi*i/8 for i in range(8)]])
    m.loft(Rg,'croc',close=True,cap=True); [m.box((s*.12,1.9-i*.42,.2+.06*min(i,7-i)),(.06,.2,.12),'leaf_d',top=.2) for i in range(8) for s in(1,-1)]; [m.ball((s*.16,-1.55,.26),.08,'sig_yellow',5,4) for s in(1,-1)]; a.part('body',m); return a
def dolphin():
    m=M(); Rg=[]
    for y,z,w,h in((1.35,.1,.05,.03),(1.0,.14,.12,.12),(.3,.2,.27,.27),(-.4,.2,.26,.26),(-.85,.12,.16,.15),(-1.0,.06,.06,.05),(-1.45,.0,.03,.03)): Rg.append([(w*math.cos(t),y,z+h*math.sin(t)) for t in [2*math.pi*i/8 for i in range(8)]])
    m.loft(Rg,'dolphin',close=True,cap=True); m.box((0,1.45,.1),(.75,.3,.05),'dolphin',top=.6); m.add([(0,.45,.44),(0,-.05,.46),(0,.5,.62)],[(0,1,2),(2,1,0)],'dolphin'); [m.box((s*.35,-.35,.08),(.34,.22,.04),'dolphin',rz=s*.5) for s in(1,-1)]; return one('shushuk_dolphin',m,'wildlife')
def tiger():
    m=M(); m.box((0,.1,.02),(.5,1.5,.4),'orange',top=.8); [m.box((0,-.35+i*.28,.06),(.52,.07,.38),'black',top=.8) for i in range(5)]; m.ball((0,-.95,.28),.3,'orange',7,5); m.box((0,-1.22,.2),(.22,.16,.16),'white'); [m.box((s*.2,-.9,.56),(.12,.08,.14),'black') for s in(1,-1)]; m.cyl((0,.8,.1),(.1,1.7,.18),.06,.05,'orange',5); return one('swimming_tiger',m,'wildlife')
# ---------- pickups
def jerry(): m=M(); m.box((0,0,.42),(.5,.3,.7),'sig_red'); m.box((0,0,.8),(.3,.12,.1),'red_d'); m.cyl((.17,0,.76),(.17,0,.9),.06,.06,'black',6); m.box((0,-.16,.42),(.36,.02,.36),'white'); return one('pickup_fuel',m,'pickups')
def tiffin():
    m=M(); [m.cyl((0,0,.02+i*.22),(0,0,.22+i*.22),.26,.26,'alu',10) for i in range(3)]; [m.cyl((0,0,.2+i*.22),(0,0,.235+i*.22),.275,.275,'steel_d',10) for i in range(3)]; m.tube([(-.29,0,.1),(-.29,0,.85),(.29,0,.85),(.29,0,.1)],.025,'steel',5); return one('pickup_food',m,'pickups')
def kolshi(): m=M(); n=10; m.loft([[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),z) for i in range(n)] for r,z in((.12,0),(.28,.12),(.34,.3),(.25,.48),(.12,.56),(.17,.66))],'marigold',close=True,cap=True); return one('pickup_water',m,'pickups')
def daab(): m=M(); [m.ball((x,y,.2),.22,'coco',7,5,(1,1,1.15)) for x,y in((-.2,0),(.22,.05),(0,.3))]; m.ball((0,.1,.5),.22,'coco',7,5,(1,1,1.15)); return one('pickup_coconut',m,'pickups')
def ilish(): m=M(); [m.ball((-.1+.2*i,.05*i,.08+.09*i),.2,'fish',7,5,(.45,1.7,.6)) for i in range(2)]; [m.add([(-.1+.2*i,.32,.08+.09*i),(-.1+.2*i,.55,.22+.09*i),(-.1+.2*i,.55,-.02+.09*i)],[(0,1,2),(2,1,0)],'steel_d') for i in range(2)]; m.box((0,.05,.0),(.9,1.0,.06),'leaf_l'); return one('pickup_hilsa',m,'pickups')
def toolbox(): m=M(); m.box((0,0,.24),(.75,.38,.4),'blue'); m.box((0,0,.47),(.78,.4,.08),'steel'); m.tube([(-.2,0,.5),(-.2,0,.66),(.2,0,.66),(.2,0,.5)],.03,'steel',5); return one('pickup_repair',m,'pickups')
def parcel(): m=M(); m.box((0,0,.35),(.8,.6,.6),'bamboo'); m.box((0,0,.36),(.82,.1,.62),'rope'); m.box((0,0,.36),(.1,.62,.62),'rope'); return one('cargo_crate',m,'pickups')
def jute(): m=M(); [m.box((x,0,.3+z),(.9,1.3,.5),'bamboo',top=.92) for x,z in((-.5,0),(.5,0),(0,.52))]; [m.box((x,y,.3+z),(.94,.08,.54),'wood_d',top=.92) for x,z in((-.5,0),(.5,0),(0,.52)) for y in(-.4,.4)]; return one('cargo_jute',m,'pickups')
# ---------- shore
def palm(h=7.5,seed=1,name='coconut_palm'):
    def f():
        m=M(); r=R(seed); p=(0,0,0); bend=.16
        for i in range(6): q=(bend*(i+1)**1.5*.35,0,h*(i+1)/6); m.cyl(p,q,.24-.02*i,.22-.02*i,'trunk' if i%2 else 'wood_l',6,False); p=q
        for k in range(11):
            t=2*math.pi*k/11+r.random()*.3; L=2.7+r.random()*.6; up=.35+r.random()*.5; pts=[]
            for s in(0,.35,.7,1): d=L*s; pts.append((p[0]+d*math.cos(t),p[1]+d*math.sin(t),p[2]+up*math.sin(s*2.6)*1.3-s*s*1.5))
            wx,wy=-math.sin(t)*.36,math.cos(t)*.36; ww=(.3,1,.9,.1); ra=[[(q[0]-wx*w,q[1]-wy*w,q[2]-.14*w),q,(q[0]+wx*w,q[1]+wy*w,q[2]-.14*w)] for q,w in zip(pts,ww)]; c=r.choice(('palm','palm','leaf_l')); m.loft(ra,c); m.loft([x[::-1] for x in ra],'leaf_d')
        [m.ball((p[0]+.22*math.cos(i*2.1),p[1]+.22*math.sin(i*2.1),p[2]-.2),.17,'coco',5,4) for i in range(3)]; return one(name,m,'shore')
    return f
def banana():
    m=M(); r=R(9)
    for (x,y,h) in((0,0,2.4),(.7,.4,1.8),(-.5,.6,1.6)):
        m.cyl((x,y,0),(x,y,h),.14,.1,'leaf_l',6,False)
        for k in range(6): t=k*1.05+x; pts=[(x+d*math.cos(t),y+d*math.sin(t),h+.75*math.sin(d*1.5)-.22*d*d) for d in(0,.6,1.2,1.7)]; wx,wy=-math.sin(t)*.3,math.cos(t)*.3; ra=[[(q[0]-wx*w,q[1]-wy*w,q[2]+.06*w),q,(q[0]+wx*w,q[1]+wy*w,q[2]+.06*w)] for q,w in zip(pts,(.2,1,1,.2))]; m.loft(ra,'leaf'); m.loft([q[::-1] for q in ra],'leaf_d')
    return one('banana_clump',m,'shore')
def tree(seed=1,name='mango_tree'):
    def f():
        m=M(); r=R(seed); m.cyl((0,0,0),(0,0,2.2),.3,.2,'trunk',6,False); m.cyl((0,0,1.5),(.9,.3,2.8),.13,.08,'trunk',5,False)
        for i in range(6): t=i*1.05; q=1.25 if i else 0; m.ball((q*math.cos(t),q*math.sin(t),3.3+(.9 if not i else r.uniform(-.3,.4))),1.35+r.random()*.35,('leaf','leaf_d','leaf','leaf_l')[i%4],7,5,(1,1,.82),.22,seed*10+i)
        return one(name,m,'shore')
    return f
def mangrove(seed=1,name='sundari_mangrove'):
    def f():
        m=M(); r=R(seed)
        for k in range(7): t=k*.9; m.tube([(.9*math.cos(t),.9*math.sin(t),-.5),(.5*math.cos(t),.5*math.sin(t),.45),(.1*math.cos(t),.1*math.sin(t),.95)],.055,'trunk',4)
        m.cyl((0,0,.7),(.1,0,2.8),.16,.1,'trunk',6,False)
        for i in range(5): t=i*1.26; q=.95 if i else 0; m.ball((q*math.cos(t),q*math.sin(t),2.9+(.75 if not i else r.uniform(-.2,.3))),1.05+r.random()*.3,('mangrove','mangrove_d','mangrove')[i%3],7,5,(1,1,.72),.25,seed*10+i)
        return one(name,m,'shore')
    return f
def golpata():
    m=M(); r=R(8)
    for k in range(9): t=k*.7; L=1.9+r.random()*.7; pts=[(L*s*.62*math.cos(t),L*s*.62*math.sin(t),L*1.15*math.sin(s*1.75)) for s in(0,.4,.75,1)]; wx,wy=-math.sin(t)*.26,math.cos(t)*.26; ra=[[(q[0]-wx*w,q[1]-wy*w,q[2]),(q[0]+wx*w,q[1]+wy*w,q[2])] for q,w in zip(pts,(.3,1,.9,.1))]; m.loft(ra,r.choice(('palm','leaf_l'))); m.loft([q[::-1] for q in ra],'leaf_d')
    return one('golpata_nypa',m,'shore')
def reeds():
    m=M(); r=R(2)
    for i in range(34): x,y=r.uniform(-1.2,1.2),r.uniform(-1.2,1.2); h=.8+r.random()*.9; t=r.random()*6.28; dx,dy=.05*math.cos(t),.05*math.sin(t); m.add([(x-dx,y-dy,0),(x+dx,y+dy,0),(x+r.uniform(-.2,.2),y+r.uniform(-.2,.2),h)],[(0,1,2),(2,1,0)],r.choice(('paddy','leaf_l','bamboo')))
    return one('kash_reeds',m,'shore')
def paddy():
    m=M(); r=R(11); m.box((0,0,.02),(7.6,7.6,.1),'paddy_w')
    for i in range(12):
        for j in range(12): x,y=-3.4+i*.62,-3.4+j*.62; h=.5+.2*r.random(); m.add([(x-.26,y,.05),(x+.26,y,.05),(x+.05,y+.05,h),(x,y-.26,.05),(x,y+.26,.05),(x-.05,y,h)],[(0,1,2),(2,1,0),(3,4,5),(5,4,3)],'paddy' if (i+j)%3 else 'leaf_l')
    for s in(1,-1): m.box((s*3.95,0,.1),(.35,8.2,.3),'leaf'); m.box((0,s*3.95,.1),(8.2,.35,.3),'leaf')
    return one('paddy_plot',m,'shore')
def paddy_flooded():   # deep-water rice standing in monsoon flood: small boats sail straight through it
    m=M(); r=R(12)
    for i in range(70): x,y=r.uniform(-3.8,3.8),r.uniform(-3.8,3.8); h=.35+.35*r.random(); t=r.random()*3.1; dx,dy=.16*math.cos(t),.16*math.sin(t); m.add([(x-dx,y-dy,-.05),(x+dx,y+dy,-.05),(x+r.uniform(-.15,.15),y+r.uniform(-.15,.15),h)],[(0,1,2),(2,1,0)],r.choice(('paddy','leaf_l','paddy')))
    return one('paddy_flooded',m,'shore')
def house(kind):
    def f():
        m=M(); t=kind=='tin'; m.box((0,0,.18),(5.2,3.9,.36),'mud'); m.box((0,0,1.4),(4.6,3.2,2.1),'tin' if t else 'bamboo'); rc='tin_r' if t else 'thatch'
        for s in(1,-1): m.quad([(-2.9,s*2.15,2.25),(2.9,s*2.15,2.25),(2.6,0,3.75),(-2.6,0,3.75)][::s],rc); m.quad([(-2.9,s*2.15,2.2),(2.9,s*2.15,2.2),(2.6,0,3.7),(-2.6,0,3.7)][::-s],'wood_d')
        for s in(1,-1): m.add([(s*2.3,-1.6,2.4),(s*2.3,1.6,2.4),(s*2.45,0,3.6)],[(0,1,2),(2,1,0)],'tin' if t else 'bamboo')
        m.box((0,-1.62,1.25),(.95,.06,1.7),'blue' if t else 'wood_d'); [m.box((x,-1.62,1.55),(.75,.06,.75),'green' if t else 'wood_d') for x in(-1.5,1.5)]; [m.cyl((x,-2.05,.3),(x,-2.05,2.3),.06,.06,'bamboo',5) for x in(-2.4,-.8,.8,2.4)]; return one('house_'+kind,m,'shore')
    return f
def stilt():
    m=M(); [m.cyl((x,y,-1.5),(x,y,1.7),.09,.09,'bamboo',5) for x in(-1.9,0,1.9) for y in(-1.4,1.4)]; m.box((0,0,1.7),(4.4,3.6,.16),'wood'); m.box((0,.2,2.7),(3.6,2.6,1.9),'bamboo')
    for s in(1,-1): m.quad([(-2.3,.2+s*1.8,3.45),(2.3,.2+s*1.8,3.45),(2.1,.2,4.7),(-2.1,.2,4.7)][::s],'thatch'); m.quad([(-2.3,.2+s*1.8,3.4),(2.3,.2+s*1.8,3.4),(2.1,.2,4.65),(-2.1,.2,4.65)][::-s],'wood_d')
    m.box((0,-1.12,2.5),(.8,.05,1.5),'wood_d'); [m.box((1.6,-1.95-i*.28,1.45-i*.3),(.9,.22,.07),'wood_l') for i in range(5)]; return one('stilt_house',m,'shore')
def hideout():   # gang camp on stilts at a creek mouth, hostages wait on its jetty
    m=M(); [m.cyl((x,y,-2),(x,y,1.5),.11,.11,'trunk',5) for x in(-4,-1.3,1.3,4) for y in(-3,0,3)]; m.box((0,0,1.5),(9.4,7.2,.18),'wood'); m.box((0,-6.4,1.2),(2.2,6.2,.16),'wood_l'); [m.cyl((x,y,-2),(x,y,1.9),.09,.09,'trunk',5) for x in(-1,1) for y in(-5,-7.2,-9.2)]
    for cx,w in((-2.4,3.6),(2.5,3.2)):
        m.box((cx,.8,2.6),(w,3.0,2.0),'bamboo')
        for s in(1,-1): m.quad([(cx-w/2-.4,.8+s*2.1,3.4),(cx+w/2+.4,.8+s*2.1,3.4),(cx+w/2+.2,.8,4.7),(cx-w/2-.2,.8,4.7)],'thatch')
        m.box((cx,-.73,2.4),(.9,.05,1.6),'wood_d')
    m.box((3.6,-2.6,1.95),(.8,.8,.7),'sig_red'); m.box((2.6,-2.8,1.85),(.8,.8,.55),'wood_d'); m.cyl((-4.2,-3.2,1.5),(-4.2,-3.2,4.6),.06,.05,'bamboo',5); return one('gang_hideout',m,'shore',mooring=(0,-12,0),hostage_0=(-.6,-5.2,1.3),hostage_1=(.5,-6.4,1.3),hostage_2=(-.4,-7.6,1.3),hostage_3=(.5,-8.6,1.3),lamp=(-4.2,-3.2,4.6),guard=(3.4,-1.2,1.6))
def building(n=4,c='cream',name='town_block',seed=1):
    def f():
        m=M(); r=R(seed); w,d=6.4,5.6
        for k in range(n): z=k*2.6; m.box((0,0,z+1.3),(w,d,2.6),c); m.box((0,0,z+2.6),(w+.3,d+.3,.16),'concrete_d'); [m.box((x,-d/2-.02,z+1.35),(1.0,.06,1.2),'glass') for x in(-2.1,0,2.1)]; [m.box((-w/2-.02,y,z+1.35),(.06,1.0,1.2),'glass') for y in(-1.6,1.6)]; [m.box((w/2+.02,y,z+1.35),(.06,1.0,1.2),'glass') for y in(-1.6,1.6)]; m.box((r.choice((-2.1,0,2.1)),-d/2-.45,z+.65),(1.7,.9,.7),r.choice(('blue_l','pink','green','white')))
        z=n*2.6; m.box((1.6,1.2,z+.8),(1.9,1.9,1.4),'concrete'); m.cyl((-1.8,1.2,z+.1),(-1.8,1.2,z+1.4),.6,.6,'black',8); [m.cyl((x,y,z),(x,y,z+.9),.06,.06,'rust',4) for x in(-2.9,2.9) for y in(-2.5,2.5)]; return one(name,m,'shore')
    return f
def godown():
    m=M(); m.box((0,0,1.7),(13,6.5,3.4),'tin')
    for s in(1,-1): m.quad([(-6.8,s*3.6,3.35),(6.8,s*3.6,3.35),(6.8,0,5.0),(-6.8,0,5.0)][::s],'tin_r')
    for s in(1,-1): m.add([(s*6.5,-3.25,3.4),(s*6.5,3.25,3.4),(s*6.5,0,4.9)],[(0,1,2),(2,1,0)],'tin')
    [m.box((x,-3.28,1.4),(2.2,.06,2.6),'blue') for x in(-4,0,4)]; return one('godown_warehouse',m,'shore')
def kiln(): m=M(); m.cyl((0,0,0),(0,0,16),1.15,.65,'brick',10); m.cyl((0,0,12.6),(0,0,13.6),.82,.78,'white',10); m.cyl((0,0,15.6),(0,0,16.2),.75,.75,'black',10); m.box((0,0,.8),(13,7,1.6),'brick',top=.93); [m.box((x,5.2,.6),(3.2,1.6,1.2),'rust') for x in(-4,0,4)]; return one('brick_kiln',m,'shore',smoke=(0,0,16.4))
def ghat(): 
    m=M(); [m.box((0,-i*.72,1.25-i*.28),(9,.8,.34),'concrete' if i%2 else 'concrete_d') for i in range(8)]; m.box((0,2.4,1.2),(9,4.2,.4),'concrete'); [m.box((s*4.4,-2.2,.75),(.5,6.6,.6),'brick',rx=.36) for s in(1,-1)]; [m.cyl((s*3.6,-4.6,-.4),(s*3.6,-4.6,1.1),.16,.16,'concrete_d',6) for s in(1,-1)]; return one('ghat_steps',m,'shore',mooring=(0,-6.5,0))
def pontoon():
    m=M(); m.box((0,0,.35),(17,5.6,1.2),'rust'); m.box((0,0,1.0),(17.2,5.8,.14),'steel'); [m.box((x,0,2.6),(.16,.16,3.1),'white') for x in(-8,-4,0,4,8)]; m.box((0,.2,4.2),(17.6,6.4,.16),'blue'); m.box((0,-2.95,3.75),(17.4,.1,.7),'white'); [m.cyl((x,-2.9,.5),(x,-3.1,.5),.38,.38,'black',8) for x in(-7,-3.5,0,3.5,7)]; m.box((0,6.6,1.25),(2.6,8,.16),'steel_d',rx=.05); [m.box((s*1.3,6.6,1.7),(.08,8,.8),'white',rx=.05) for s in(1,-1)]
    return one('terminal_pontoon',m,'shore',board=(0,-3.0,3.75),mooring=(0,-6,0))
def fuelbarge():
    m=M(); m.box((0,0,.35),(5.4,10,1.2),'steel_d'); m.box((0,0,1.0),(5.5,10.1,.1),'rust'); m.cyl((-1.1,3.8,1.95),(-1.1,-1.6,1.95),.95,.95,'sig_red',10); m.cyl((1.1,3.8,1.95),(1.1,-1.6,1.95),.95,.95,'cream',10); m.box((0,-3.5,2.1),(2.6,1.9,2.1),'white'); m.box((0,-3.5,3.25),(3.2,2.6,.14),'sig_red'); m.box((2.1,-2.9,1.8),(.6,.6,1.5),'sig_yellow'); m.box((2.1,-3.22,2.1),(.4,.04,.4),'black'); m.cyl((0,-4.4,3.3),(0,-4.4,5.0),.05,.05,'white',5); return one('fuel_barge',m,'shore',pump=(2.6,-2.9,1.6),mooring=(5.0,0,0),board=(0,-4.5,3.0))
def teaboat():
    m=M(); hull(m,7.2,[(0,1.2),(.3,2.1),(.7,2.0),(1,.14)],[(0,.1),(.5,-.28),(1,.7)],[(0,.75),(.5,.5),(1,1.25)],floor=-.05,col='wood_d',band='green'); m.arch(2.4,-.6,1.95,1.3,.5,'tin',n=6,ribs=1,ribcol='steel'); m.box((0,-1.3,.6),(1.4,.8,.5),'wood_l'); m.ball((.3,-1.3,1.0),.2,'alu',7,5); m.cyl((.3,-1.3,1.15),(.3,-1.3,1.24),.05,.05,'black',5); [m.cyl((-.45+i*.16,-1.45,.85),(-.45+i*.16,-1.45,.97),.05,.06,'glass',5) for i in range(4)]; m.box((-.3,-2.2,.45),(.7,.5,.3),'marigold'); return one('tea_boat',m,'shore',keeper=(0,-.5,.35),mooring=(3.5,0,0))
def marketboat():
    m=M(); hull(m,6.6,[(0,.5),(.3,1.5),(.7,1.4),(1,.12)],[(0,.2),(.5,-.24),(1,.6)],[(0,.65),(.5,.36),(1,1.0)],floor=-.1,col='wood',band=None); r=R(4); [m.ball((r.uniform(-.45,.45),r.uniform(-1.6,1.3),.22+r.random()*.18),.17,r.choice(('leaf_l','paddy','coco')),5,4) for i in range(46)]; return one('guava_boat',m,'shore',keeper=(0,2.2,.4))
def tubewell(): m=M(); m.cyl((0,0,0),(0,0,.12),.9,.9,'concrete',10); m.cyl((0,0,.1),(0,0,1.05),.11,.11,'green',7); m.cyl((0,0,1.05),(0,0,1.2),.17,.17,'green',7); m.tube([(0,.1,1.2),(0,.55,1.35),(0,1.0,1.0)],.04,'steel',5); m.cyl((0,-.08,.85),(0,-.42,.78),.05,.05,'green',6); return one('tube_well',m,'shore')
def tower():
    m=M(); [m.cyl((x*1.7,y*1.7,0),(x*1.05,y*1.05,7.4),.13,.11,'steel_d',5) for x in(1,-1) for y in(1,-1)]
    for z in(2.2,4.6): w=1.7-.088*z; m.tube([(w,w,z),(-w,w,z),(-w,-w,z),(w,-w,z),(w,w,z)],.07,'steel_d',4); m.tube([(w,w,z),(-w+.2,w,z+2.2)],.05,'steel_d',3); m.tube([(w,-w,z),(w-.2,w,z+2.2)],.05,'steel_d',3)
    m.box((0,0,7.45),(3.0,3.0,.16),'patrol_d'); m.box((0,0,8.0),(2.8,2.8,.95),'patrol'); [m.cyl((x*1.2,y*1.2,8.4),(x*1.2,y*1.2,9.7),.07,.07,'steel_d',4) for x in(1,-1) for y in(1,-1)]; m.box((0,0,9.8),(3.6,3.6,.2),'patrol_d',top=.75); a=A('border_watchtower','shore'); a.part('tower',m); q=M(); q.cyl((0,-1.3,8.75),(0,-1.75,8.6),.3,.36,'black',9); q.cyl((0,-1.75,8.6),(0,-1.78,8.59),.32,.32,'lamp',9); a.part('searchlight',q,(0,-1.2,8.75)); a.empty('beam',(0,-1.8,8.58),'searchlight'); a.empty('muzzle',(.8,-1.5,8.7)); return a
def lighthouse(): m=M(); m.cyl((0,0,0),(0,0,.8),2.2,2.0,'concrete',10); [m.cyl((0,0,.8+i*2.4),(0,0,3.2+i*2.4),1.35-.1*i,1.25-.1*i,'white' if i%2 else 'red',10) for i in range(5)]; m.cyl((0,0,12.8),(0,0,13.0),1.35,1.35,'concrete_d',10); m.cyl((0,0,13.0),(0,0,14.4),.7,.7,'lamp',8); m.cyl((0,0,14.4),(0,0,15.3),.95,.05,'red',8); return one('lighthouse',m,'shore',lamp=(0,0,13.7))
def crane(): 
    m=M(); [m.box((x,y,5.5),(.6,.6,11),'blue') for x in(-3.6,3.6) for y in(-4,4)]; [m.box((x,0,10.9),(.6,8.8,.7),'blue') for x in(-3.6,3.6)]; m.box((0,-5,12.2),(1.6,30,1.2),'blue'); m.box((0,-5,12.9),(.5,30,.3),'sig_yellow'); m.box((0,4,17),(.5,.5,9),'blue'); m.tube([(0,4,21.4),(0,-17,12.9)],.08,'steel',4); m.tube([(0,4,21.4),(0,9.5,12.9)],.08,'steel',4); m.box((0,-9,11.0),(1.5,1.8,1.2),'white'); m.tube([(0,-9,10.5),(0,-9,6.5)],.05,'black',3); m.box((0,-9,5.2),(2.7,6,2.4),'rust',rz=1.5708); return one('port_gantry_crane',m,'shore')
def pier():
    m=M(); [m.cyl((x,0,-3),(x,0,11.6),1.15,1.0,'concrete',10) for x in(-2.4,2.4)]; m.box((0,0,12.2),(8.4,2.6,1.4),'concrete'); m.box((0,0,.2),(8.2,4.2,1.3),'concrete_d',top=.94); [m.box((x,s*2.12,.5),(1.0,.08,.6),'sig_yellow') for x in(-2.6,0,2.6) for s in(1,-1)]; return one('bridge_pier',m,'shore',deck=(0,0,12.9))
def span(kind):
    L=32.0
    def f():
        m=M(); c={'truss':'steel','truss_red':'red','girder':'concrete'}[kind]; m.box((0,0,.45),(7.6,L,.7),'concrete_d' if kind=='girder' else c); m.box((0,0,.84),(7.0,L,.08),'steel_d'); [m.box((s*3.7,0,1.25),(.16,L,.8),'concrete' if kind!='truss_red' else 'red') for s in(1,-1)]; [m.box((0,y,.9),(.16,1.6,.03),'white') for y in range(-14,16,4)]
        if kind=='girder': m.box((0,0,-.6),(4.2,L,1.6),'concrete',top=1.45)
        else:
            n=8; h=-4.2 if kind=='truss' else 5.2; z0=.1 if kind=='truss' else .9
            for s in(1,-1):
                x=s*3.5; m.box((x,0,z0+h),(.4,L,.4),c)
                for i in range(n): y0=-L/2+L*i/n; y1=-L/2+L*(i+1)/n; m.tube([(x,y0,z0),(x,(y0+y1)/2,z0+h),(x,y1,z0)],.17,c,4)
            [m.tube([(-3.5,-L/2+L*(i+.5)/n,z0+h),(3.5,-L/2+L*(i+.5)/n,z0+h)],.12,c,4) for i in range(n)]
        return one('bridge_span_'+kind,m,'shore')
    return f
def pylon(): m=M(); [m.tube([(s*4.2,0,-3),(s*4.4,0,12),(s*.6,0,34)],.75,'concrete',6) for s in(1,-1)]; m.box((0,0,34),(2.2,1.6,3),'concrete'); m.box((0,0,12),(9.4,1.6,1.2),'concrete'); m.box((0,0,.3),(11,5,1.4),'concrete_d'); return one('bridge_pylon_cable',m,'shore',deck=(0,0,12.9),cable_top=(0,0,33.5))
def coral(): m=M(); r=R(3); [m.ball((r.uniform(-1.8,1.8),r.uniform(-1.4,1.4),-.05),.35+r.random()*.4,r.choice(('concrete_d','mud','steel_d')),6,4,(1.2,1,.7),.35,i) for i in range(11)]; return one('coral_rocks',m,'hazards')
def deer(): m=M(); m.box((0,0,.85),(.36,1.0,.42),'rust',top=.9); [m.cyl((x,y,0),(x,y,.7),.04,.05,'rust',4) for x in(-.12,.12) for y in(-.38,.38)]; m.cyl((0,-.45,.95),(0,-.72,1.35),.11,.08,'rust',5); m.box((0,-.85,1.42),(.15,.34,.16),'rust',top=.8); [m.tube([(s*.05,-.76,1.5),(s*.2,-.72,1.8),(s*.14,-.85,2.0)],.02,'bamboo',3) for s in(1,-1)]; r=R(1); [m.box((s*.185,r.uniform(-.35,.35),r.uniform(.8,1.0)),(.02,.06,.06),'cream') for s in(1,-1) for i in range(5)]; return one('spotted_deer',m,'wildlife')
PROPS=[hyacinth,stakes,katha,net,log,braft,buoy('sig_red'),buoy('sig_green'),buoy('sig_yellow'),marker,wreck,dredger,pipeline,croc,coral,dolphin,tiger,deer,jerry,tiffin,kolshi,daab,ilish,toolbox,parcel,jute,palm(),palm(5.6,4,'date_palm'),banana,tree(1),tree(5,'rain_tree'),mangrove(1),mangrove(6,'keora_mangrove'),golpata,reeds,paddy,paddy_flooded,house('tin'),house('thatch'),stilt,hideout,building(3,'white','town_block_a',1),building(5,'cream','town_block_b',2),building(2,'pink','town_block_c',3),godown,kiln,ghat,pontoon,fuelbarge,teaboat,marketboat,tubewell,tower,lighthouse,crane,pier,span('truss'),span('truss_red'),span('girder'),pylon]
