"""Models made for Kuakata. Same rules as boats.py and props.py: metres, bow at -Y here (+Z in the game), origin on the waterline or the ground."""
from kit import *
from boats import longtail, oar, eye
R=random.Random
PAL.update({'jhau':'#7F9C78','jhau_d':'#64856A','jhau_l':'#9DB48C','tarp':'#3F7C93','tarp_d':'#2F6076','ash':'#6E6A63','ember':'#E8833A','flame':'#FFC85A','flame_h':'#FFE7A6','crab':'#C9432F','crab_d':'#8F2E22','ice':'#CFE3E6','ice_d':'#A9C6CC','jute':'#A88B5C','net':'#4D8A86','net_d':'#356663','sailc':'#C9B48A','sailp':'#9C5A45',
 'ilish_b':'#5F7C8A','ilish_s':'#D5DEE0','loitta':'#DDBFB2','poa':'#C9B27A','poa_d':'#8F7A4C','rup':'#C5CFD2','rup_d':'#7C8D96','koral':'#8E9A86','koral_d':'#5D6A5A','chhuri':'#CED6DA','lakkha':'#D8C27C','shrimp':'#D98F6C','shrimp_d':'#A65F45','maitta':'#7F9AA6','squid':'#E3C6C2','squid_d':'#A87C86','tuna':'#48606E','turtle':'#6C7A52','turtle_d':'#4B563A','egret':'#F2F3EE'})
LIN.update({k:lin(v) for k,v in PAL.items()})
def one(name,m,group='props',**e):
    a=Asset(name,group); a.part(name+'_mesh',m); [a.empty(k,v) for k,v in e.items()]; return a

# ---------- the boat
def shampan():
    """Three heads: a high sharp bow (anni) and two horns at the stern. Hood, net, lamp and a patched sail that comes down."""
    a=Asset('shampan','boats'); m=M(); L=8.8
    hull(m,L,[(0,1.7),(.12,2.1),(.42,2.45),(.78,1.55),(.93,.62),(1,.08)],[(0,.42),(.14,-.08),(.45,-.32),(.78,-.1),(.93,.75),(1,2.0)],[(0,1.15),(.2,.72),(.5,.56),(.78,.92),(.93,1.85),(1,2.75)],n=20,floor=-.12,col='wood_d',band='marigold',wl=.06)
    for s in(1,-1):
        pts=[(s*.8,3.8,.85),(s*.87,4.4,1.3),(s*.9,4.85,1.95),(s*.88,5.05,2.65)]
        for p,q,r0,r1 in zip(pts[:-1],pts[1:],(.17,.15,.12),(.15,.12,.06)): m.cyl(p,q,r0,r1,'wood_d',6)
        m.box((s*.88,5.06,2.7),(.15,.15,.14),'sig_red'); m.box((s*.885,4.62,1.62),(.2,.2,.1),'marigold',rx=-.5); eye(m,s*.46,-3.15,1.35,.2,rz=s*.28)
    m.box((0,-4.42,2.78),(.12,.18,.2),'sig_red'); m.box((0,3.1,.7),(1.85,1.15,.06),'wood_l')
    for y in(1.15,-.5,-2.0): m.box((0,y,.4),(2.05 if y>-1 else 1.6,.28,.06),'wood_l')
    a.part('hull',m)
    m=M(); m.arch(2.0,-.5,2.2,1.2,.56,'thatch',n=8,ribs=3); m.box((0,.75,1.79),(1.1,1.2,.05),'tarp'); a.part('hood',m,(0,.75,.56))
    m=M(); m.ball((-.1,-1.45,.42),.62,'net',8,4,(1.15,1.0,.55),.3,3); m.ball((.35,-1.75,.5),.36,'net_d',7,4,(1.2,1,.6),.3,5)
    for i in range(6): m.ball((-.62+.25*i,-1.18+.06*(i%2),.74),.1,'orange' if i%3 else 'white',5,3)
    a.part('net_pile',m,(0,-1.5,.3))
    m=M(); m.cyl((.95,-.78,.6),(1.0,-.78,2.5),.035,.03,'bamboo',5); m.cyl((1.0,-.78,2.5),(1.5,-.78,2.5),.025,.02,'bamboo',4); m.cyl((1.45,-.78,2.02),(1.45,-.78,2.3),.11,.11,'lamp',7); m.cyl((1.45,-.78,2.3),(1.45,-.78,2.42),.14,.05,'steel_d',7); m.cyl((1.45,-.78,1.95),(1.45,-.78,2.02),.13,.13,'steel_d',7); a.part('lamp_pole',m,(.95,-.78,.6)); a.empty('lamp',(1.45,-.78,2.15),'lamp_pole')
    m=M(); m.cyl((0,-.95,.4),(0,-.95,5.4),.07,.045,'bamboo',6); a.part('mast',m,(0,-.95,.4))
    m=M(); g=[[(x*(1.75-.2*j),-.98-.42*math.sin(math.pi*(j/5))*(1-abs(x)*.35),1.75+j*.68) for x in(-1,-.5,0,.5,1)] for j in range(6)]; m.loft(g,'sailc',colfn=lambda j,i:'sailp' if (j,i) in((1,2),(3,0)) else 'cream' if (j,i)==(4,3) else 'sailc'); m.cyl((-1.85,-1.0,1.72),(1.85,-1.0,1.72),.045,.045,'bamboo',5); m.cyl((-.85,-1.0,5.16),(.85,-1.0,5.16),.04,.04,'bamboo',5); a.part('sail',m,(0,-.95,1.7),'mast')
    longtail(a,(0,2.65,.16),3.7)
    o=oar(M(),3.6); o.xf(Matrix.Translation((.98,3.5,1.6))@Matrix.Rotation(.6,4,'Y')@Matrix.Rotation(-.5,4,'X')); a.part('scull',o,(.98,3.4,1.05))
    for n,p in dict(seat=(-.5,3.5,.74),bow=(0,-2.7,.5),mid=(0,-.9,.1),cargo_0=(0,-2.2,.2),cargo_1=(.5,1.5,.1),wake_l=(1.0,3.8,0),wake_r=(-1.0,3.8,0),anchor=(0,-4.2,2.2),bail=(0,1.6,.1)).items(): a.empty(n,p)
    return a
# ---------- shore
def jhau(h=9,seed=1,name='jhau_casuarina'):
    m=M(); r=R(seed); m.cyl((0,0,-.2),(.15,0,h*.8),.2,.07,'trunk',6)
    for k in range(10):
        z=h*(.40+.54*k/9); w=(1.45-.95*k/9)*(.8+.35*r.random()); t=k*2.4+r.random(); x,y=.62*w*math.cos(t),.62*w*math.sin(t); m.ball((x+.1,y,z),w*.62,r.choice(('jhau','jhau_l','jhau_d')),6,4,(1.05,1.05,.72),.4,seed*20+k); m.cyl((.05,0,z-.5),(x*.8+.1,y*.8,z),.05,.03,'trunk',4,False)
    m.cyl((.15,0,h*.88),(.2,0,h*1.06),.35,.02,'jhau_l',5); return one(name,m,'trees')
def jhau_small(): return jhau(5.2,7,'jhau_young')
def rack():
    m=M(); r=R(2)
    for x in(-3.2,0,3.2):
        for s in(1,-1): m.cyl((x,s*.7,0),(x,-s*.12,2.1),.05,.04,'bamboo',5)
    for z,y in((2.0,0),(1.35,.22),(1.35,-.22)): m.cyl((-3.6,y,z),(3.6,y,z),.04,.04,'bamboo',5)
    for z,y in((1.98,0),(1.33,.22),(1.33,-.22)):
        for i in range(17): x=-3.3+i*.41; l=.34+.2*r.random(); m.box((x,y,z-l/2-.03),(.1,.04,l),r.choice(('loitta','loitta','chhuri','poa')),top=.6,rz=r.uniform(-.3,.3))
    return one('drying_rack',m,'shore')
def mat():
    m=M(); r=R(8); m.box((0,0,.55),(5,2.2,.06),'bamboo'); [m.cyl((x,y,0),(x,y,.55),.05,.05,'wood_d',4) for x in(-2.3,0,2.3) for y in(-.95,.95)]
    for i in range(16):
        for j in range(6): m.box((-2.3+i*.31,-.85+j*.34,.6),(.09,.26,.03),r.choice(('shrimp','loitta','chhuri','poa')),rz=r.uniform(-.5,.5))
    return one('drying_platform',m,'shore')
def arot():
    m=M(); m.box((0,0,.45),(15,7.5,.9),'concrete'); m.box((0,-3.9,.2),(15,.5,.5),'concrete_d')
    for x in(-7,-3.5,0,3.5,7):
        for y in(-3.2,3.2): m.box((x,y,2.3),(.22,.22,2.9),'teal')
    m.add([(-8,-4.6,3.5),(8,-4.6,3.5),(8,0,5.1),(-8,0,5.1)],[(0,1,2,3)],'tin'); m.add([(-8,4.6,3.5),(8,4.6,3.5),(8,0,5.1),(-8,0,5.1)],[(3,2,1,0)],'tin_r'); m.box((0,0,5.12),(16.2,.3,.1),'steel_d')
    [m.box((x,-4.62,3.5),(.9,.05,.16),'steel_d') for x in range(-7,8,2)]; r=R(5)
    for i in range(9): x=-6.4+i*1.6; m.cyl((x,-1.6+r.uniform(-.5,.5),.9),(x,-1.6,1.25),.42,.52,'bamboo',8); m.ball((x,-1.6,1.22),.42,r.choice(('ilish_s','loitta','rup','shrimp')),6,3,(1,1,.4),.4,i)
    m.box((4.8,1.7,1.5),(1.5,.8,1.2),'wood'); m.box((4.8,1.7,2.15),(1.6,.9,.08),'wood_l'); m.box((-5,1.8,1.5),(1.7,1.4,1.2),'ice'); m.box((-3.2,2.0,1.3),(1.3,1.2,.8),'ice_d'); return one('arot_shed',m,'shore',bid=(0,-2.6,.9),desk=(4.8,.8,.9))
def icebarrow(): m=M(); [m.box((x,y,.45+z),(.55,.4,.4),'ice' if (x>0)^(z>0) else 'ice_d') for x in(-.3,.3) for y in(-.22,.22) for z in(0,.42)]; m.box((0,0,.2),(1.4,1.0,.1),'wood'); [m.cyl((s*.72,.2,.2),(s*.8,.2,.2),.22,.22,'black',8) for s in(1,-1)]; return one('ice_barrow',m,'shore')
def mast(n=1,name='signal_mast'):
    a=Asset(name,'shore'); m=M(); m.cyl((0,0,0),(0,0,8.4),.09,.05,'white',6); m.cyl((-1.1,0,6.6),(1.1,0,6.6),.04,.04,'white',4); m.box((0,0,.25),(1.1,1.1,.5),'concrete'); a.part('pole',m)
    for k in range(3):
        m=M(); z=7.9-k*1.35; m.loft([[(0,0,z),(0,0,z-1.05)],[(.55,.1,z-.06),(.55,.1,z-1.1)],[(1.15,-.06,z),(1.15,-.06,z-1.02)],[(1.7,.1,z-.1),(1.7,.1,z-1.1)]],'sig_red'); m.box((.85,.02,z-.54),(.5,.14,.44),'black'); a.part(f'flag_{k+1}',m,(0,0,z))
    return a
def stakenet():
    m=M(); [m.cyl((x,0,-2),(x+.1,0,2.4),.08,.06,'bamboo',5) for x in(-3.2,3.2)]; m.tube([(-3.2,0,1.0),(0,.25,.62),(3.2,0,1.0)],.035,'rope',4)
    for i in range(9): x=-2.8+i*.7; m.ball((x,.1+.2*math.sin(i*.4),.08),.16,'orange' if i%2 else 'white',6,4)
    m.loft([[(-3.1,.1,.0),(0,.2,-.3),(3.1,.1,.0)],[(-1.4,4.5,-.15),(0,4.6,-.5),(1.4,4.5,-.15)],[(-.3,8.6,0),(0,8.7,-.2),(.3,8.6,0)]],'net'); m.ball((0,8.8,.08),.26,'sig_red',6,4); return one('stake_net',m,'hazards')
# ---------- camp
def tent():
    a=Asset('tarp_tent','camp'); m=M(); [m.cyl((0,y,0),(0,y,1.75),.045,.04,'bamboo',5) for y in(-1.7,1.7)]; m.cyl((0,-1.9,1.74),(0,1.9,1.74),.035,.035,'bamboo',5)
    P=lambda s,o=0:[[(s*x,y*1.95,1.76-abs(x)*.82-.1*math.sin(math.pi*(y+1)/2)*(x>0)+o) for x in(0,.75,1.55)] for y in(-1,-.33,.33,1)]
    m.loft(P(1),'tarp'); m.loft(P(-1),'tarp_d'); [m.tube([(s*1.55,y*1.95,.49),(s*2.1,y*2.2,0)],.015,'rope',3) for s in(1,-1) for y in(-1,1)]; m.box((.25,0,.05),(1.5,3.0,.08),'jute'); m.box((.2,1.0,.16),(.7,.45,.16),'gamcha'); a.part('tent',m); a.empty('bed',(.2,0,.12)); return a
def fire():
    a=Asset('campfire','camp'); m=M(); [m.ball((.52*math.cos(t),.52*math.sin(t),.06),.14,'ash',5,3,(1,1,.8),.3,i) for i,t in enumerate([k*.785 for k in range(8)])]; [m.cyl((.42*math.cos(t),.42*math.sin(t),.06),(-.1*math.cos(t),-.1*math.sin(t),.3),.05,.04,'wood_d',5) for t in(0,1.3,2.5,3.8,5.1)]; m.ball((0,0,.07),.28,'ember',6,3,(1,1,.4)); a.part('logs',m)
    m=M(); m.ball((0,0,.42),.24,'ember',6,4,(1,1,1.7),.2,1); m.ball((.03,0,.46),.17,'flame',6,4,(1,1,1.9),.2,2); m.ball((-.02,-.02,.38),.1,'flame_h',5,4,(1,1,1.6)); a.part('flame',m,(0,0,.1))
    m=M(); [m.cyl((x,0,0),(x*.1,0,1.15),.03,.025,'bamboo',4) for x in(-.75,.75)]; m.cyl((0,.6,0),(0,0,1.15),.03,.025,'bamboo',4); m.tube([(0,0,1.15),(0,0,.95)],.012,'rope',3); m.cyl((0,0,.68),(0,0,.92),.24,.28,'black',8); m.cyl((0,0,.92),(0,0,.95),.3,.3,'alu',8); a.part('pot',m,(0,0,1.1)); a.empty('light',(0,0,.8)); return a
def firewood(): m=M(); r=R(3); [m.cyl((-.5+r.uniform(-.1,.1),-.3+.15*(i%5),.08+.13*(i//5)),(.5+r.uniform(-.1,.1),-.3+.15*(i%5)+r.uniform(-.08,.08),.08+.13*(i//5)),.07,.06,r.choice(('wood','wood_d','trunk')),5) for i in range(12)]; m.tube([(-.05,-.42,.02),(-.05,-.42,.45),(-.05,.4,.45),(-.05,.4,.02)],.02,'rope',3); return one('pickup_firewood',m,'pickups')
def anchor(): m=M(); m.cyl((0,0,.1),(0,0,1.0),.05,.05,'steel_d',6); m.tube([(-.42,0,.42),(-.28,0,.14),(0,0,.04),(.28,0,.14),(.42,0,.42)],.055,'steel_d',5); m.cyl((-.28,0,.84),(.28,0,.84),.035,.035,'steel_d',5); m.tube([(0,0,1.0),(.1,0,1.14),(0,0,1.26),(-.1,0,1.14),(0,0,1.0)],.03,'steel_d',4); [m.cyl((.55,.1,.07+.11*i),(.55,.1,.15+.11*i),.3,.3,'rope' if i%2 else 'jute',9) for i in range(3)]; return one('item_anchor',m,'pickups')
def icebox(): m=M(); m.box((0,0,.36),(1.1,.7,.62),'ice_d'); m.box((0,0,.71),(1.16,.76,.1),'blue_l'); [m.box((x,-.36,.44),(.2,.04,.1),'steel_d') for x in(-.35,.35)]; return one('item_icebox',m,'pickups')
def iceblock(): m=M(); m.box((0,0,.28),(.9,.5,.55),'ice',top=.95); m.box((.3,-.1,.62),(.35,.3,.14),'ice_d'); return one('item_ice',m,'pickups')
def netitem(): m=M(); m.ball((0,0,.32),.5,'net',8,5,(1.2,1,.62),.3,2); [m.ball((-.5+.2*i,-.42+.05*(i%2),.35+.12*math.sin(i)),.1,'orange' if i%3 else 'white',5,3) for i in range(6)]; return one('item_net',m,'pickups')
def lampitem(): m=M(); m.cyl((0,0,0),(0,0,.2),.22,.2,'sig_red',8); m.cyl((0,0,.2),(0,0,.28),.12,.1,'steel_d',8); m.cyl((0,0,.28),(0,0,.62),.14,.12,'lamp',8); m.cyl((0,0,.62),(0,0,.78),.17,.06,'sig_red',8); [m.cyl((s*.2,0,.16),(s*.2,0,.7),.02,.02,'steel_d',4) for s in(1,-1)]; m.tube([(-.2,0,.7),(-.16,0,.98),(.16,0,.98),(.2,0,.7)],.02,'steel_d',4); return one('item_lamp',m,'pickups')
def leditem(): m=M(); m.box((0,0,.5),(1.3,.16,.3),'steel_d'); m.box((0,-.1,.5),(1.16,.04,.2),'flame_h'); [m.box((x,-.12,.5),(.03,.04,.22),'steel_d') for x in(-.3,0,.3)]; m.cyl((0,.02,0),(0,.02,.36),.05,.05,'steel',6); m.box((0,.1,.04),(.5,.4,.08),'black'); m.box((-.1,.45,.3),(.9,.05,.6),'navy',rx=.5); return one('item_led',m,'pickups')
def radioitem(): m=M(); m.box((0,0,.28),(.7,.22,.46),'teal'); m.cyl((-.15,-.12,.28),(-.15,-.14,.28),.15,.15,'black',9); m.box((.18,-.12,.38),(.22,.03,.1),'cream'); m.cyl((.18,-.12,.2),(.18,-.15,.2),.06,.06,'steel',7); m.cyl((.3,.05,.5),(.52,.05,1.1),.014,.01,'steel',4); return one('item_radio',m,'pickups')
def engineitem(): m=M(); m.box((0,0,.3),(.5,.75,.44),'steel_d'); m.box((0,-.05,.58),(.36,.5,.16),'red_d'); m.cyl((.18,-.1,.62),(.18,-.1,1.1),.045,.045,'black',6); m.cyl((-.28,-.1,.34),(-.36,-.1,.34),.26,.26,'black',10); m.cyl((-.36,-.1,.34),(-.38,-.1,.34),.1,.1,'steel',8); return one('item_engine',m,'pickups')
def plank(): m=M(); [m.box((-.3+.2*i,0,.1+.02*i),(.18,1.7,.07),('wood_l','wood','wood_l','wood')[i],rz=.04*i) for i in range(4)]; m.cyl((.45,.2,0),(.45,.2,.3),.16,.16,'black',8); m.cyl((.45,.2,.3),(.45,.2,.34),.17,.17,'steel_d',8); return one('item_planks',m,'pickups')
def tarpitem(): m=M(); m.cyl((-.6,0,.2),(.6,0,.2),.2,.2,'tarp',8); [m.cyl((x-.03,0,.2),(x+.03,0,.2),.215,.215,'rope',8) for x in(-.35,.35)]; return one('item_tarp',m,'pickups')
def basket(): m=M(); m.cyl((0,0,0),(0,0,.4),.42,.56,'bamboo',10); m.cyl((0,0,.36),(0,0,.42),.58,.58,'wood_l',10); r=R(4); [m.ball((.3*math.cos(i),.3*math.sin(i*1.7),.46),.16,r.choice(('ilish_s','ilish_b','rup')),5,3,(1.6,.6,.5),.2,i) for i in range(9)]; return one('fish_basket',m,'pickups')
# ---------- what comes up in the net. Head toward +X so a side-on picture reads at once
def fishy(name,prof,top,belly,tail=(.34,.34),fins=(),wide=.45,group='catch',eye_=.045,extra=None):
    """prof: (x, half height, centre z) from nose to tail root, 1 unit long."""
    def mk():
        m=M(); n=8; G=[[(x,wide*h*math.cos(2*math.pi*i/n),z+h*math.sin(2*math.pi*i/n)) for i in range(n)] for x,h,z in prof]
        m.loft(G,top,close=True,cap=True,colfn=lambda j,i: belly if 4<=i<=7 else top); x,h,z=prof[-1]; L,H=tail; m.add([(x+.02,0,z+h*.8),(x-L,0,z+H),(x-L*.62,0,z),(x-L,0,z-H),(x+.02,0,z-h*.8)],[(0,1,2),(2,3,4),(0,2,4)],top)
        for f,c in fins: m.add(f,[tuple(range(len(f)))],c)
        nx,nh,nz=prof[1]; [m.box((nx-.02,s*wide*nh*.92,nz+nh*.28),(eye_*1.6,.03,eye_*1.6),'white') for s in(1,-1)]; [m.box((nx-.015,s*(wide*nh*.92+.012),nz+nh*.28),(eye_,.03,eye_),'black') for s in(1,-1)]
        if extra: extra(m)
        m.xf(Matrix.Translation((0,0,.35))); return one(name,m,group)
    return mk
F=lambda *p:[(x,0,z) for x,z in p]
CATCH=[
 fishy('ilish',[(.62,.03,.0),(.5,.11,.0),(.28,.2,-.01),(0,.24,-.02),(-.3,.16,0),(-.5,.06,.01)],'ilish_b','ilish_s',(.3,.27),[(F((.02,.2),(-.08,.36),(-.2,.17)),'ilish_b'),(F((.05,-.24),(-.06,-.34),(-.1,-.22)),'ilish_b')]),
 fishy('loitta',[(.7,.06,.02),(.6,.11,.02),(.36,.11,.0),(0,.085,0),(-.4,.05,0),(-.66,.025,0)],'loitta','loitta',(.16,.11),[(F((.1,.08),(0,.26),(-.1,.07)),'pink'),(F((.3,-.08),(.12,-.24),(.16,-.07)),'pink')]),
 fishy('poa',[(.62,.05,-.04),(.5,.13,-.02),(.26,.2,.0),(0,.19,.0),(-.3,.11,0),(-.54,.045,0)],'poa_d','poa',(.2,.15),[(F((.2,.19),(.1,.36),(-.02,.18)),'poa_d'),(F((-.04,.18),(-.1,.28),(-.4,.14),(-.36,.08)),'poa_d')]),
 fishy('rupchanda',[(.42,.08,0),(.32,.2,0),(.12,.36,0),(-.12,.38,0),(-.32,.2,0),(-.42,.06,0)],'rup_d','rup',(.3,.34),[(F((.06,.34),(-.3,.62),(-.26,.22)),'rup_d'),(F((.06,-.34),(-.3,-.62),(-.26,-.22)),'rup_d')],.34),
 fishy('koral',[(.68,.04,-.03),(.52,.12,-.01),(.3,.19,.02),(0,.21,.02),(-.32,.13,0),(-.54,.07,0)],'koral_d','koral',(.2,.17),[(F((.18,.2),(.1,.4),(-.02,.36),(-.06,.2)),'koral_d'),(F((-.14,.18),(-.2,.32),(-.36,.2),(-.36,.1)),'koral_d'),(F((-.16,-.16),(-.26,-.3),(-.34,-.1)),'koral_d')]),
 fishy('chhuri',[(.92,.02,.0),(.8,.07,.0),(.5,.095,.01),(0,.085,-.01),(-.5,.055,.02),(-1.0,.015,.05)],'chhuri','chhuri',(.02,.01),[(F((.6,.09),(.3,.17),(-.3,.13),(-.6,.06)),'rup_d')],.3),
 fishy('lakkha',[(.64,.05,.03),(.5,.12,.02),(.26,.17,.01),(0,.165,0),(-.32,.1,0),(-.54,.045,0)],'lakkha','cream',(.3,.3),[(F((.16,.16),(.04,.34),(-.04,.15)),'poa_d'),(F((-.14,.15),(-.2,.3),(-.36,.1)),'poa_d'),(F((.36,-.12),(.1,-.36),(.3,-.12)),'lakkha'),(F((.32,-.12),(0,-.32),(.26,-.12)),'lakkha')]),
 fishy('maitta',[(.82,.02,.0),(.62,.08,.0),(.3,.13,.0),(0,.13,0),(-.4,.075,0),(-.66,.03,0)],'maitta','ilish_s',(.2,.27),[(F((.3,.12),(.2,.24),(-.06,.13)),'tuna'),(F((-.12,.12),(-.2,.25),(-.28,.1)),'tuna'),(F((-.12,-.12),(-.2,-.25),(-.28,-.1)),'tuna')]),
 fishy('phasa',[(.5,.04,0),(.4,.09,0),(.2,.12,-.01),(-.05,.12,-.01),(-.3,.06,0),(-.44,.03,0)],'lakkha','ilish_s',(.22,.17),[(F((.04,.11),(-.04,.22),(-.12,.1)),'poa_d')]),
 fishy('tuna',[(.64,.04,0),(.5,.13,0),(.24,.21,0),(-.05,.2,0),(-.36,.1,0),(-.56,.03,0)],'tuna','ilish_s',(.17,.32),[(F((.14,.2),(.06,.38),(-.06,.19)),'tuna'),(F((-.16,.17),(-.28,.36),(-.28,.12)),'sig_yellow'),(F((-.16,-.17),(-.28,-.36),(-.28,-.12)),'sig_yellow')],.6)]
def shrimp():
    m=M(); pts=[(.42,.08,.13),(.22,.14,.15),(0,.1,.145),(-.2,0,.12),(-.34,-.14,.09),(-.36,-.3,.06)]; n=7
    m.loft([[(x+r*.3*math.sin(2*math.pi*i/n)*(-z*1.5),r*.75*math.cos(2*math.pi*i/n),z+r*math.sin(2*math.pi*i/n)) for i in range(n)] for x,z,r in pts],'shrimp',close=True,cap=True,colfn=lambda j,i:'shrimp_d' if j%2 else 'shrimp')
    m.add([(-.34,0,-.3),(-.14,0,-.48),(-.36,0,-.5)],[(0,1,2)],'shrimp_d'); m.add([(.4,0,.12),(.66,0,.24),(.4,0,.2)],[(0,1,2)],'shrimp_d'); [m.tube([(.42,s*.05,.1),(.6,s*.1,.4),(.2,s*.14,.62)],.014,'shrimp_d',3) for s in(1,-1)]
    for i in range(5): x=.24-.11*i; m.tube([(x,0,-.02),(x+.06,0,-.2),(x-.04,0,-.3)],.018,'shrimp_d',3)
    m.box((.42,-.1,.15),(.05,.03,.05),'black'); m.xf(Matrix.Translation((0,0,.5))); return one('chingri',m,'catch')
def squid():
    m=M(); n=8; m.loft([[(x,.8*r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n)) for i in range(n)] for x,r in((-.66,.02),(-.4,.12),(0,.17),(.2,.15),(.3,.1),(.42,.12),(.5,.08))],'squid',close=True,cap=True,colfn=lambda j,i:'squid_d' if (i+j)%4==0 else 'squid')
    m.add([(-.62,0,0),(-.3,0,.34),(-.16,0,.12)],[(0,1,2)],'squid_d'); m.add([(-.62,0,0),(-.3,0,-.34),(-.16,0,-.12)],[(0,1,2)],'squid_d'); [m.tube([(.48,.02*k,.02*k),(.68,.04*k,.07*k),(.9+.05*(k%2),.02*k,.05*k+.04)],.022,'squid_d',3) for k in(-2,-1,0,1,2)]; m.box((.42,-.1,.02),(.07,.04,.07),'black'); m.xf(Matrix.Translation((0,0,.4))); return one('squid',m,'catch')
def crab(x=0,y=0,rz=0,sc=1,m=None):
    q=M(); q.ball((0,0,.16),.2,'crab',8,4,(1.25,.95,.6)); [q.ball((s*.09,-.17,.28),.035,'black',4,3) for s in(1,-1)]
    for s in(1,-1):
        for k in range(4): y0=-.1+.08*k; q.tube([(s*.2,y0,.15),(s*.36,y0*1.6,.24),(s*.46,y0*2.0,.0)],.022,'crab_d',3)
        q.tube([(s*.2,-.14,.16),(s*.32,-.3,.2)],.035,'crab_d',4); q.box((s*.3,-.38,.22),(.1,.18,.09),'crab',rz=s*.3)
    m=m or M(); m.join(q,(x,y,0),rz,sc); return m
def crabs():
    m=M(); r=R(11); 
    for i in range(9): crab(r.uniform(-2.2,2.2),r.uniform(-1.6,1.6),r.uniform(0,6.28),r.uniform(.75,1.15),m)
    [m.ball((r.uniform(-2.2,2.2),r.uniform(-1.6,1.6),.0),.07,'mud',4,3) for _ in range(20)]; return one('red_crabs',m,'wildlife')
def kakra(): return one('kakra',crab(rz=0,sc=1.6),'catch')
def gull():
    m=M(); m.ball((0,0,0),.16,'egret',6,4,(1,2.2,.9)); m.ball((0,-.36,.05),.1,'egret',6,4); m.cyl((0,-.44,.04),(0,-.56,.02),.03,.01,'orange',4)
    for s in(1,-1): m.add([(s*.1,-.14,.03),(s*.1,.16,.03),(s*.62,.1,.2),(s*.62,-.14,.2)],[(0,1,2,3)],'egret'); m.add([(s*.62,-.14,.2),(s*.62,.1,.2),(s*1.12,.2,.05)],[(0,1,2)],'steel_d')
    m.add([(-.08,.3,0),(.08,.3,0),(.12,.52,.01),(-.12,.52,.01)],[(0,1,2,3)],'steel'); return one('gull',m,'wildlife')
def egret():
    m=M(); m.ball((0,0,.72),.17,'egret',6,4,(.85,1.6,.9)); m.tube([(0,-.2,.8),(0,-.3,1.0),(0,-.2,1.16),(0,-.28,1.28)],.045,'egret',5); m.ball((0,-.32,1.3),.07,'egret',5,3,(1,1.3,1)); m.cyl((0,-.38,1.3),(0,-.6,1.27),.022,.008,'sig_yellow',4); [m.cyl((s*.05,0,0),(s*.05,.02,.62),.016,.016,'black',3) for s in(1,-1)]; return one('egret',m,'wildlife')
def turtle():
    m=M(); m.ball((0,0,.16),.5,'turtle',9,5,(.92,1.12,.42)); m.ball((0,0,.24),.38,'turtle_d',8,4,(.9,1.1,.42)); m.ball((0,-.68,.16),.15,'turtle',6,4,(.9,1.25,.8))
    for s in(1,-1): m.add([(s*.34,-.34,.12),(s*.92,-.2,.08),(s*.98,.02,.06),(s*.4,-.1,.12)],[(0,1,2,3)],'turtle'); m.add([(s*.3,.36,.1),(s*.55,.62,.06),(s*.3,.6,.08)],[(0,1,2)],'turtle')
    return one('olive_turtle',m,'wildlife')
MODELS=[shampan,jhau,jhau_small,rack,mat,arot,icebarrow,mast,stakenet,tent,fire,firewood,anchor,icebox,iceblock,netitem,lampitem,leditem,radioitem,engineitem,plank,tarpitem,basket,*CATCH,shrimp,squid,kakra,crabs,gull,egret,turtle]
