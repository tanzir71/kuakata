from kit import *
def person(kind='majhi'):
    a=Asset(kind,'people'); w=kind=='majhi_woman'; army=kind=='soldier'; gang=kind=='river_gang'; fish=kind=='fisherman'
    sk='skin'; top={'majhi_woman':'sari','soldier':'olive','river_gang':'navy','fisherman':'blue_l'}.get(kind,'genji')
    def check(j,i,c1='gamcha',c2='gamcha2'): return c1 if (i+j)%2 else c2
    hip=.82
    # lower body
    low,low2={'majhi_woman':('sari','sari2'),'soldier':('olive_d','olive_d'),'river_gang':('steel_d','black'),'fisherman':('green_d','cream')}.get(kind,('lungi','lungi2'))
    m=M(); n=10; R=[]
    for z,rx,ry in ((.20,.29,.24),(.34,.28,.23),(.5,.265,.22),(.66,.25,.21),(hip+.06,.215,.175)):
        R.append([(rx*math.cos(2*math.pi*i/n),ry*math.sin(2*math.pi*i/n)-(.03 if z<.5 else 0),z) for i in range(n)])
    if army:
        for sx in (1,-1): m.cyl((sx*.115,0,.2),(sx*.115,0,hip-.08),.1,.125,low,7)
        m.cyl((0,0,hip-.14),(0,0,hip+.07),.225,.22,low,9)
    else: m.loft(R,low,close=True,cap=True,colfn=(lambda j,i: low2 if j==0 else low) if w else (lambda j,i: low2 if (i%5==0 or j==1) else low))
    a.part('lower_stand',m,(0,0,hip))
    m=M() # seated: thighs forward (toward bow, -Y), knees down
    R=[]
    for y,z,rx,rz in ((.14,hip,.2,.14),(-.12,hip-.02,.26,.15),(-.42,hip-.03,.27,.13),(-.5,hip-.22,.26,.1),(-.5,hip-.5,.25,.09)):
        ax=(0,0,1) if y>-.45 else (0,-1,0); R.append([(rx*math.cos(2*math.pi*i/n),y+(0 if ax[2] else rz*math.sin(2*math.pi*i/n)),z+(rz*math.sin(2*math.pi*i/n) if ax[2] else 0)) for i in range(n)])
    m.loft(R,low,close=True,cap=True); [m.box((s*.12,-.55,.25),(.11,.26,.08),sk) for s in(1,-1)]
    a.part('lower_sit',m,(0,0,hip))
    for s,nm in ((1,'leg_l'),(-1,'leg_r')):
        m=M(); m.cyl((s*.11,0,.34),(s*.11,0,.06),.07,.055,sk,6); m.box((s*.11,-.05,.06 if army else .04),(.14 if army else .11,.28,.14 if army else .08),'black' if army else sk); a.part(nm,m,(s*.11,0,hip))
    # torso
    m=M(); R=[]
    for z,rx,ry in ((hip,.2,.15),(hip+.22,.21,.15),(hip+.45,.26,.16),(hip+.56,.22,.13),(hip+.62,.09,.08)): R.append([(rx*math.cos(2*math.pi*i/8),ry*math.sin(2*math.pi*i/8),z) for i in range(8)])
    m.loft(R,top,close=True,cap=True); m.cyl((0,0,hip+.6),(0,0,hip+.7),.07,.07,sk,6)
    if not w: m.cyl((0,0,hip-.01),(0,0,hip+.05),.225,.215,'black' if army else 'lungi2',10,False)
    if army:
        m.box((0,0,hip+.33),(.46,.38,.36),'olive_l',top=.94); [m.box((x,-.2,hip+.22),(.12,.06,.14),'olive_d') for x in(-.14,0,.14)]; m.box((0,.24,hip+.34),(.34,.16,.4),'olive_d')
    a.part('torso',m,(0,0,hip))
    # gamcha over shoulder / sari anchal
    m=M(); pts=[(.17,-.175,hip+.1),(.17,-.19,hip+.35),(.16,-.12,hip+.585),(.15,.0,hip+.63),(.15,.13,hip+.585),(.16,.185,hip+.35),(.17,.175,hip-.05)]
    if w: 
        pts=[(-.12,-.17,hip+.05),(.0,-.185,hip+.3),(.1,-.12,hip+.585),(.13,.0,hip+.64),(.12,.14,hip+.585),(.1,.185,hip+.3),(.08,.2,hip-.2)]
    W=.1; m.loft([[(x-W+k*W*2/4,y-.012*(1 if y<0 else -1),z+(.02 if 0<k<4 else 0)) for k in range(5)] for x,y,z in pts],'gamcha',colfn=(lambda j,i:'sari2' if i in(0,3) else 'sari') if w else check)
    if not army and not gang: a.part('gamcha_shoulder',m,(0,0,hip),'torso')
    if army or gang:   # slung, pointing down
        m=M(); m.box((-.2,.28,hip+.3),(.07,.07,.78),'black',ry=.45); m.box((-.02,.28,hip+.02),(.07,.08,.24),'wood_d',ry=.45); a.part('slung_rifle',m,(0,0,hip),'torso')
    # head
    hz=hip+.87; m=M(); m.ball((0,0,hz),.185,sk,8,6,(.92,1,1.08)); m.box((0,-.185,hz-.01),(.05,.06,.07),sk); 
    if w:
        m.ball((0,.035,hz+.035),.2,'hair',8,6,(.96,.98,1.02)); m.ball((0,.2,hz-.02),.085,'hair',6,4)
        for s in(1,-1): m.box((s*.07,-.172,hz+.02),(.035,.02,.035),'black')
        m.box((0,-.178,hz+.085),(.025,.02,.025),'sig_red')
    else:
        m.ball((0,.03,hz+.045),.192,'hair',8,6,(.95,.98,1)); m.box((0,-.17,hz-.06),(.12,.03,.022),'hair')
        for s in(1,-1): m.box((s*.07,-.172,hz+.02),(.035,.02,.035),'black')
    if gang: m.box((0,-.1,hz-.07),(.36,.2,.17),'steel_d'); m.box((0,.06,hz+.13),(.38,.36,.1),'black')
    a.part('head',m,(0,0,hz-.16),'torso')
    if army:
        m=M(); n=10; m.loft([[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n)+.01,hz+z) for i in range(n)] for r,z in((.235,.04),(.235,.12),(.19,.215),(.02,.25))],'olive_d',close=True); a.part('hat_helmet',m,(0,0,hz),'head')
    # swappable headwear
    if army or gang:
        for s_,nm in((1,'arm_l'),(-1,'arm_r')): pass
    m=M(); n=10; m.loft([[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n)+.01,hz+z) for i in range(n)] for r,z in((.2,.06),(.225,.12),(.215,.19),(.12,.235),(.02,.24))],'gamcha',close=True,colfn=check); m.box((.12,.2,hz-.0),(.1,.04,.26),'gamcha',rx=.2); (None if army or gang else a.part('hat_gamcha',m,(0,0,hz),'head'))
    m=M(); n=12; m.loft([[(r*math.cos(2*math.pi*i/n),r*math.sin(2*math.pi*i/n),hz+z) for i in range(n)] for r,z in((.46,.06),(.44,.10),(.26,.2),(.1,.33),(.015,.36))],'mathal',close=True,colfn=lambda j,i:'mathal' if (i+j)%3 else 'bamboo'); (None if army or gang else a.part('hat_mathal',m,(0,0,hz),'head'))
    for s,nm in((1,'arm_l'),(-1,'arm_r')):
        m=M(); sh=(s*.27,0,hip+.5); el=(s*.35,-.05,hip+.23); ha=(s*.33,-.22,hip+.06); m.cyl(sh,(s*.31,-.025,hip+.38),.085,.075,top,6); m.cyl((s*.305,-.02,hip+.4),el,.058,.05,sk,6); m.cyl(el,ha,.05,.042,sk,6); m.ball(ha,.06,sk,6,4)
        if w: m.cyl((s*.335,-.16,hip+.115),(s*.332,-.185,hip+.09),.054,.054,'sig_red',6)
        a.part(nm,m,sh,'torso')
        a.empty('hand_'+nm[-1],ha,nm)
    a.empty('label',(0,0,2.35)); return a

def oar(m,L=2.6,col='wood_l'): m.cyl((0,0,0),(0,0,-L*.72),.035,.03,col,5); m.box((0,0,-L*.86),(.2,.035,L*.3),col,top=1.2); return m

def eye(m,x,y,z,s=.16,rz=0):  # painted bow eye
    m.box((x,y,z),(.03,s*1.5,s),'white',rz=rz); m.box((x*1.012,y,z),(.035,s*.6,s*.62),'black',rz=rz)

def dingi():
    a=Asset('dingi','boats'); m=M(); L=6.8
    hull(m,L,[(0,.5),(.2,1.35),(.5,1.75),(.8,1.15),(1,.12)],[(0,.28),(.2,-.18),(.5,-.28),(.8,-.16),(1,.62)],[(0,.78),(.25,.42),(.55,.36),(.8,.52),(1,1.08)],floor=-.12,col='wood',bottom='tar',wl=.08)
    for y in (1.9,.5,-1.0): m.box((0,y,.27),(1.45 if y>-1 else 1.3,.26,.05),'wood_l')
    for y in (-1.6,1.2,-.3): m.box((0,y,-.02),(1.2,.07,.07),'wood_d')
    m.quad([(-.62,2.9,.5),(.62,2.9,.5),(.5,2.2,.4),(-.5,2.2,.4)][::-1],'wood_l'); m.box((0,2.55,.47),(.95,.95,.05),'wood_l')
    a.part('hull',m); o=oar(M(),2.9); o.xf(Matrix.Translation((.55,2.5,1.15))@Matrix.Rotation(.5,4,'Y')@Matrix.Rotation(-.55,4,'X')); a.part('oar',o,(.5,2.4,.75))
    for n,p in dict(seat=(0,2.35,.5),cargo_0=(0,-.4,0),cargo_1=(0,-1.7,.05),wake_l=(.6,3,0),wake_r=(-.6,3,0),lamp=(0,-3.2,1.2)).items(): a.empty(n,p)
    return a
def longtail(a,at,L=4.2):
    x,y,z=at; m=M(); m.box((x,y,z+.28),(.5,.75,.42),'steel_d'); m.box((x,y-.05,z+.55),(.36,.5,.16),'red_d'); m.cyl((x+.18,y-.1,z+.6),(x+.18,y-.1,z+1.25),.045,.045,'black',6); m.cyl((x-.28,y-.1,z+.3),(x-.34,y-.1,z+.3),.24,.24,'black',10); m.box((x,y,z+.03),(.7,.9,.08),'wood_d'); a.part('engine',m,(x,y,z))
    m=M(); e=(x,y+L,-.35); m.cyl((x,y+.3,z+.35),e,.05,.04,'steel',6); m.cyl((x,y+.5,z+.5),(x+.1,y+1.1,z+.95),.03,.03,'wood_l',5); a.part('shaft',m,(x,y+.3,z+.35)); m=M()
    for k in range(3):
        t=2*math.pi*k/3; m.box((x+.11*math.cos(t),y+L,-.35+.11*math.sin(t)),(.2,.04,.09),'marigold',ry=-t)
    a.part('prop',m,(x,y+L,-.35),'shaft'); a.empty('smoke',(x+.18,y-.1,z+1.3))
def nouka():
    a=Asset('engine_nouka','boats'); m=M(); L=12
    hull(m,L,[(0,1.0),(.2,2.2),(.5,2.7),(.8,1.8),(1,.14)],[(0,.3),(.2,-.35),(.5,-.48),(.8,-.3),(1,1.15)],[(0,1.15),(.25,.7),(.55,.62),(.8,.9),(1,1.95)],n=18,floor=-.15,col='wood',band='blue',wl=.06)
    for y in (4.4,2.9,-1.2,-2.8): m.box((0,y,.45),(2.1 if abs(y)<3.5 else 1.6,.28,.06),'wood_l')
    m.box((0,4.9,.72),(1.5,1.1,.06),'wood_l'); m.arch(2.4,-1.4,2.3,1.35,.62,'thatch',n=8,ribs=3)
    for s in(1,-1): eye(m,s*.5,-4.55,1.02,.2,rz=s*.2)
    m.cyl((0,-5.5,1.7),(0,-5.5,2.5),.03,.03,'bamboo',5); m.add([(0,-5.5,2.5),(0,-5.5,2.15),(0,-4.8,2.3)],[(0,1,2),(2,1,0)],'sig_red'); a.part('hull',m); longtail(a,(0,3.7,.2))
    for n,p in dict(seat=(-.45,4.85,.78),cargo_0=(0,-2.1,-.05),cargo_1=(0,-3.4,.05),cargo_2=(0,.5,0),wake_l=(1.1,5,0),wake_r=(-1.1,5,0),lamp=(0,-5.5,2.1)).items(): a.empty(n,p)
    return a
def sampan():
    a=Asset('sampan','boats'); m=M(); L=7.6
    hull(m,L,[(0,1.5),(.12,1.85),(.45,2.15),(.8,1.4),(1,.1)],[(0,.35),(.15,-.1),(.5,-.28),(.8,-.05),(1,1.5)],[(0,1.0),(.2,.62),(.5,.5),(.8,.85),(1,2.1)],floor=-.1,col='wood_d',band='marigold',wl=.06)
    for s in(1,-1):  # two raised stern heads
        pts=[(s*.72,3.3,.75),(s*.78,3.85,1.15),(s*.8,4.2,1.7),(s*.78,4.35,2.25)]; rr=(.15,.14,.11,.06)
        for (p,q,r0,r1) in zip(pts[:-1],pts[1:],rr[:-1],rr[1:]): m.cyl(p,q,r0,r1,'wood_d',6)
        m.box((s*.78,4.36,2.3),(.14,.14,.12),'sig_red')
    m.box((0,-3.95,2.1),(.12,.2,.18),'sig_red'); m.box((0,2.7,.62),(1.65,1.0,.06),'wood_l')
    for y in(.9,-.5,-1.8): m.box((0,y,.36),(1.8 if y>-1 else 1.5,.26,.05),'wood_l')
    m.arch(1.6,-.6,1.95,1.15,.5,'thatch',n=7,ribs=2)
    a.part('hull',m); longtail(a,(0,2.3,.1),3.6)
    for s,nn in((1,'scull_l'),(-1,'scull_r')):
        o=oar(M(),2.7); o.xf(Matrix.Translation((s*.95,2.9,1.35))@Matrix.Rotation(s*.55,4,'Y')@Matrix.Rotation(-.5,4,'X')); a.part(nn,o,(s*.95,2.9,.95))
    for n,p in dict(seat=(0,3.1,.66),cargo_0=(0,-1.3,0),cargo_1=(0,-2.3,.2),wake_l=(.9,3.4,0),wake_r=(-.9,3.4,0),lamp=(0,-3.7,2.2)).items(): a.empty(n,p)
    return a
def moonboat():
    a=Asset('moon_boat','boats'); m=M(); L=9.6
    k=[(0,2.5),(.08,1.35),(.2,.35),(.5,-.28),(.8,.35),(.92,1.35),(1,2.5)]; h=[(0,2.75),(.08,1.85),(.2,1.05),(.5,.55),(.8,1.05),(.92,1.85),(1,2.75)]
    hull(m,L,[(0,.1),(.15,1.2),(.5,2.5),(.85,1.2),(1,.1)],k,h,n=20,floor=-.05,col='tar',band='sig_yellow',bottom='tar',wl=-9)
    for s in(1,-1):
        m.cyl((0,s*4.75,2.6),(0,s*4.55,3.35),.07,.03,'tar',5); m.box((0,s*4.55,3.36),(.13,.13,.13),'sig_red')
    for y in(1.6,0,-1.6): m.box((0,y,.5),(2.2 if y==0 else 1.8,.28,.06),'wood_l')
    m.box((0,0,.15),(1.3,.9,.3),'gamcha2'); m.box((0,0,.33),(1.15,.75,.08),'green')
    a.part('hull',m); longtail(a,(0,2.35,.45),3.4)
    for n,p in dict(seat=(0,3.05,1.0),cargo_0=(0,-.9,.1),cargo_1=(0,.9,.1),wake_l=(.9,2.6,0),wake_r=(-.9,2.6,0),lamp=(0,-4.5,2.9)).items(): a.empty(n,p)
    return a
def speedboat():
    a=Asset('speedboat','boats'); m=M(); L=7.2
    hull(m,L,[(0,2.1),(.4,2.35),(.75,1.8),(1,.15)],[(0,-.22),(.5,-.28),(.8,-.05),(1,.55)],[(0,.72),(.5,.78),(1,1.05)],round_=.5,floor=-.05,col='white',band='red',bottom='blue',wl=.12,lip='steel',flare=.8)
    m.box((0,-1.95,.86),(1.55,1.7,.07),'white',top=.8); m.loft([[(-.95,-.95,.9),(0,-1.25,.9),(.95,-.95,.9)],[(-.8,-.62,1.42),(0,-.85,1.42),(.8,-.62,1.42)]],'glass'); m.loft([[(.95,-.95,.9),(0,-1.25,.9),(-.95,-.95,.9)],[(.8,-.62,1.42),(0,-.85,1.42),(-.8,-.62,1.42)]],'glass')
    for y in(-.1,.95,2.0): m.box((0,y,.38),(1.9,.5,.12),'blue_l'); m.box((0,y+.26,.6),(1.9,.1,.38),'blue_l')
    for s in(1,-1):
        for y in(-.5,2.4): m.cyl((s*.98,y,.8),(s*.92,y,2.05),.03,.03,'alu',5)
    m.box((0,.95,2.1),(2.1,3.3,.07),'blue'); m.box((0,.95,2.15),(1.6,2.8,.05),'blue_l'); a.part('hull',m)
    m=M(); m.box((0,3.75,.95),(.5,.5,.5),'black',top=.8); m.box((0,3.75,.72),(.46,.46,.06),'red'); m.box((0,3.8,.2),(.18,.28,1.1),'steel_d'); a.part('outboard',m,(0,3.65,.7)); m=M()
    for k in range(3): t=2*math.pi*k/3; m.box((.1*math.cos(t),4.0,-.35+.1*math.sin(t)),(.17,.05,.08),'alu',ry=-t)
    a.part('prop',m,(0,4.0,-.35),'outboard')
    for n,p in dict(seat=(.4,-.1,.44),cargo_0=(0,2.9,.1),wake_l=(.9,3.4,0),wake_r=(-.9,3.4,0),lamp=(0,-3.3,1.2)).items(): a.empty(n,p)
    return a
def baich():
    a=Asset('baich_boat','boats'); m=M(); L=22
    hull(m,L,[(0,.2),(.12,1.1),(.5,1.7),(.85,1.0),(1,.12)],[(0,2.0),(.1,.3),(.3,-.25),(.5,-.32),(.75,-.2),(.92,.3),(1,1.0)],[(0,2.35),(.1,.95),(.3,.42),(.5,.38),(.75,.5),(.92,.85),(1,1.35)],n=26,floor=-.1,col='red',band='sig_yellow',wl=.04,bottom='tar')
    for s in(1,-1):
        for i in range(9): m.box((s*(.845-.012*abs(i-4)**1.9),-4.6+i*1.15,.17),(.03,.5,.2),'green' if i%2 else 'white')
        eye(m,s*.42,-8.6,.78,.17,rz=s*.12)
    for i in range(12): m.box((0,-6+i*1.1,.3),(1.35,.2,.05),'wood_l')
    m.ball((0,10.75,2.5),.22,'sig_yellow',6,5); m.ball((0,-10.8,1.5),.16,'sig_yellow',6,5); a.part('hull',m)
    for s,nm in((1,'oars_l'),(-1,'oars_r')):
        q=M()
        for i in range(8):
            o=oar(M(),1.9); o.xf(Matrix.Translation((s*1.15,-5.2+i*1.35,1.0))@Matrix.Rotation(-s*-.75,4,'Y')); q.add(o.v,o.f,list(o.c))
        a.part(nm,q,(s*.85,0,.5))
    for n,p in dict(seat=(0,8.6,.8),wake_l=(.5,8,0),wake_r=(-.5,8,0),lamp=(0,-10.6,1.6),**{f'crew_{i}':((.4 if i%2 else -.4),-5.2+(i//2)*1.35*2,.34) for i in range(8)}).items(): a.empty(n,p)
    return a
def trawler():
    a=Asset('sea_trawler','boats'); m=M(); L=13.5
    hull(m,L,[(0,3.2),(.25,4.1),(.6,4.2),(.85,2.7),(1,.2)],[(0,-.3),(.4,-.85),(.75,-.7),(1,1.4)],[(0,1.75),(.4,1.2),(.7,1.5),(1,3.0)],n=16,deck=.85,col='blue',band='sig_yellow',bottom='red_d',wl=.0,deckcol='wood_l')
    # wheelhouse aft
    m.box((0,3.4,1.95),(2.7,3.2,2.2),'white'); m.box((0,3.4,3.12),(3.1,3.7,.14),'green'); m.box((0,2.9,3.65),(1.8,1.8,.95),'cream'); m.box((0,2.9,4.18),(2.1,2.2,.12),'red')
    m.box((0,1.78,2.35),(2.1,.06,.55),'glass'); [m.box((s*1.37,3.3,2.35),(.04,1.9,.5),'glass') for s in(1,-1)]; m.box((0,1.98,3.75),(1.4,.05,.45),'glass'); m.box((0,3.4,1.25),(2.78,3.28,.35),'red')
    m.cyl((0,-1.2,.85),(0,-1.2,6.2),.09,.06,'wood_d',6); m.cyl((0,-1.2,4.0),(0,-4.4,2.6),.05,.04,'wood_d',5); m.tube([(0,-1.2,6.1),(0,-6.3,3.2)],.02,'rope',3); m.tube([(0,-1.2,6.1),(0,3.2,4.3)],.02,'rope',3)
    m.box((0,-.1,1.05),(1.7,1.4,.42),'wood'); m.box((0,-.1,1.28),(1.5,1.2,.06),'wood_d'); m.ball((-.9,-2.5,1.15),.6,'teal',7,4,(1.2,1.3,.6),.25,3); m.ball((.7,-2.9,1.1),.5,'green',7,4,(1.1,1.2,.6),.25,4)
    for i in range(5): m.ball((1.35-.55*i,-3.6,1.0),.15,'orange',6,4)
    for s in(1,-1): eye(m,s*1.2,-4.75,1.9,.26,rz=s*.42); m.cyl((s*1.95,.6,1.35),(s*2.0,.6,.75),.28,.28,'black',8)
    a.part('hull',m)
    m=M()
    for i,c in enumerate(('sig_red','sig_yellow','green','blue_l','pink')): y=-1.6-i*.95; z=6.1-(abs(y+1.2)*.57); m.add([(0,y,z),(0,y-.55,z-.31),(0,y-.2,z-.75)],[(0,1,2),(2,1,0)],c)
    a.part('flags',m,(0,-1.2,6.1)); m=M(); m.cyl((1.0,4.4,3.1),(1.0,4.4,4.3),.1,.1,'black',6); a.part('stack',m,(1,4.4,3.1))
    for n,p in dict(seat=(0,2.5,3.2),cargo_0=(0,-.1,1.35),cargo_1=(0,-2.4,.9),cargo_2=(0,-3.4,.9),wake_l=(1.5,6,0),wake_r=(-1.5,6,0),lamp=(0,-1.2,6.3),smoke=(1,4.4,4.4)).items(): a.empty(n,p)
    return a
def houseboat():
    a=Asset('haor_houseboat','boats'); m=M(); L=16
    hull(m,L,[(0,2.6),(.2,4.0),(.6,4.1),(.85,2.6),(1,.3)],[(0,-.1),(.4,-.45),(.8,-.35),(1,1.0)],[(0,1.2),(.5,.85),(.8,1.1),(1,2.0)],deck=.72,col='wood',band='green',wl=.0)
    m.box((0,1.0,1.75),(3.3,9.2,2.1),'wood_l')
    for i in range(6):
        for s in(1,-1): m.box((s*1.66,-2.8+i*1.5,1.85),(.05,.8,.9),'glass'); m.box((s*1.68,-2.8+i*1.5,2.34),(.1,.95,.08),'white')
    m.box((0,1.0,2.86),(3.8,9.9,.12),'green_d'); 
    for s in(1,-1):
        for i in range(8): m.cyl((s*1.8,-3.7+i*1.35,2.9),(s*1.8,-3.7+i*1.35,3.5),.03,.03,'white',4)
        m.tube([(s*1.8,-3.7,3.5),(s*1.8,5.75,3.5)],.03,'white',4)
    m.arch(5.4,2.2,3.0,1.4,2.92,'thatch',n=7,ribs=2); m.box((0,-.6,3.15),(1.2,1.2,.35),'blue_l'); m.box((.9,-2.3,3.1),(.6,.6,.3),'sari2'); m.box((0,-5.2,.95),(1.6,1.2,.35),'wood_d'); a.part('hull',m); longtail(a,(0,6.6,.75),3.6)
    for n,p in dict(seat=(0,6.1,.8),cargo_0=(0,-4.2,.75),cargo_1=(0,-5.8,.8),wake_l=(1.2,7,0),wake_r=(-1.2,7,0),lamp=(0,-7.4,2.1),stove=(1.1,6.2,.8)).items(): a.empty(n,p)
    return a
def bulkhead():
    a=Asset('bulkhead','boats'); m=M(); L=24
    hull(m,L,[(0,5.0),(.15,6.0),(.8,6.0),(.94,4.2),(1,1.6)],[(0,-.7),(.5,-1.1),(.9,-1.0),(1,.4)],[(0,1.2),(.2,.62),(.8,.62),(1,1.5)],deck=.35,col='steel_d',band=None,bottom='rust',wl=.15,deckcol='rust',lip='steel')
    m.box((0,-1.2,.62),(5.0,14.4,.62),'rust'); 
    for y in(-5.4,-1.6,2.2): m.ball((0,y,.72),2.3,'sand',9,5,(1.0,1.05,.62),.12,int(y*10)&7)
    m.box((0,9.0,1.65),(4.0,3.6,2.4),'cream'); m.box((0,9.0,2.95),(4.5,4.2,.14),'blue'); m.box((0,8.5,3.7),(2.6,2.0,1.35),'cream'); m.box((0,8.5,4.45),(3.0,2.5,.12),'blue'); m.box((0,7.48,3.85),(2.2,.05,.6),'glass'); m.box((0,7.18,2.0),(3.2,.05,.5),'glass')
    m.cyl((1.4,10.4,3.0),(1.4,10.4,4.6),.16,.16,'black',7); m.cyl((0,-10.6,1.1),(0,-10.6,2.9),.06,.05,'steel',5); [m.cyl((s*3.0,y,.45),(s*3.12,y,.45),.42,.42,'black',8) for s in(1,-1) for y in(-7,-1,5)]
    a.part('hull',m)
    for n,p in dict(seat=(0,8.0,3.05),cargo_0=(0,-5.4,2.0),cargo_1=(0,-1.6,2.0),cargo_2=(0,2.2,2.0),wake_l=(2.2,11,0),wake_r=(-2.2,11,0),lamp=(0,-10.6,3.0),smoke=(1.4,10.4,4.7)).items(): a.empty(n,p)
    return a
def ferry():
    a=Asset('k_type_ferry','boats'); m=M(); L=24
    hull(m,L,[(0,7.2),(.1,8.6),(.9,8.6),(1,7.2)],[(0,.1),(.15,-.9),(.85,-.9),(1,.1)],[(0,1.0),(1,1.0)],deck=.95,col='green_d',band='white',bottom='red_d',wl=.1,deckcol='steel_d',round_=.35)
    for s in(1,-1): m.box((s*4.05,0,1.5),(.18,19,.9),'white'); m.box((s*4.05,0,2.0),(.22,19,.1),'green_d')
    for s,nm in((1,'ramp_aft'),(-1,'ramp_bow')):
        q=M(); q.box((0,s*13.1,1.35),(6.4,2.9,.18),'steel',rx=s*.42); q.box((0,s*13.1,1.46),(5.4,2.5,.04),'steel_d',rx=s*.42); a.part(nm,q,(0,s*11.9,.95))
    for x in(-3.3,3.3):
        for y in(-2.2,2.2): m.box((x,y,2.7),(.5,.5,3.5),'white')
    m.box((0,0,4.5),(7.6,5.6,.2),'white'); m.box((0,0,5.55),(5.4,3.6,1.9),'white'); m.box((0,0,5.85),(5.5,3.7,.6),'glass'); m.box((0,0,6.6),(6.0,4.2,.16),'green_d'); m.cyl((0,0,6.6),(0,0,8.6),.07,.05,'white',5); m.cyl((2.2,1.2,6.6),(2.2,1.2,7.7),.25,.25,'black',7)
    for x,y,c in((-1.7,-7,'blue'),(1.7,-6.4,'sig_yellow'),(-1.6,6.6,'red')): m.box((x,y,1.95),(2.2,3.6,1.5),c); m.box((x,y-2.4,1.75),(2.1,1.1,1.15),'cream'); m.box((x,y-2.97,1.95),(1.8,.05,.5),'glass'); [m.cyl((x+q*.95,y+w,1.25),(x+q*1.12,y+w,1.25),.36,.36,'black',8) for q in(1,-1) for w in(-2.2,1.1)]
    a.part('hull',m)
    for n,p in dict(seat=(0,-1.2,4.65),bay_0=(-1.8,-2.5,1.0),bay_1=(1.8,2.5,1.0),wake_l=(3,11,0),wake_r=(-3,11,0),lamp=(0,0,8.8),smoke=(2.2,1.2,7.9)).items(): a.empty(n,p)
    return a
def launch():
    a=Asset('passenger_launch','boats'); m=M(); L=36
    hull(m,L,[(0,5.6),(.12,7.6),(.7,7.6),(.9,4.6),(1,.3)],[(0,-.6),(.4,-1.3),(.85,-1.2),(1,1.6)],[(0,2.0),(.6,1.8),(.85,2.4),(1,4.0)],n=20,deck=1.5,col='white',band='blue',bottom='red_d',wl=.2,deckcol='steel')
    def deck(y0,y1,w,z,h,c='white',stripe='blue'):
        yc=(y0+y1)/2; l=abs(y1-y0); m.box((0,yc,z+h/2),(w-1.1,l-.8,h),c); m.box((0,yc,z+h),(w+.1,l+.2,.16),'white'); m.box((0,yc,z+h-.16),(w+.14,l+.24,.14),stripe)
        n=int(l/1.45)
        for s in(1,-1):
            for i in range(n+1): m.cyl((s*w/2,y0+(y1-y0)*i/n,z),(s*w/2,y0+(y1-y0)*i/n,z+h),.05,.05,'white',4)
            m.box((s*w/2,yc,z+.42),(.06,l,.78),'blue_l' if stripe=='blue' else 'cream'); m.box((s*(w/2-.58),yc,z+h*.6),(.05,l-1.6,.62),'glass')
    deck(15.5,-9.5,7.5,1.5,2.35); deck(15.5,-8.0,7.2,3.9,2.3,'white','red'); deck(14.5,-6.0,6.6,6.25,2.2)
    m.box((0,-4.2,9.3),(4.2,3.0,1.6),'white'); m.box((0,-5.72,9.5),(3.6,.06,.75),'glass'); [m.box((s*2.12,-4.4,9.5),(.05,2.0,.7),'glass') for s in(1,-1)]; m.box((0,-4.2,10.18),(4.8,3.7,.14),'blue')
    m.box((0,6.5,9.4),(2.4,3.2,1.9),'blue'); m.box((0,6.5,10.0),(2.5,3.3,.4),'sig_yellow'); m.box((0,6.5,10.4),(2.0,2.7,.2),'black')
    for s in(1,-1):
        for i in range(4): m.cyl((s*3.45,12-i*5.2,8.62),(s*3.45,13.1-i*5.2,8.62),.33,.33,'orange',8)
    m.cyl((0,-3.2,10.2),(0,-3.2,13.0),.08,.05,'white',5); m.tube([(0,-3.2,12.9),(0,-17.2,4.4)],.025,'rope',3); m.tube([(0,-3.2,12.9),(0,15,8.8)],.025,'rope',3)
    m.box((0,-11.4,1.75),(3.4,2.8,.5),'steel_d'); [m.box((s*3.82,0,1.15),(.12,24,.5),'black') for s in(1,-1)]
    a.part('hull',m); m=M()
    for s in(1,-1): m.box((s*3.79,-2.5,6.2),(.06,9.5,.62),'sig_red'); m.box((s*3.83,-2.5,6.2),(.04,9.1,.44),'blue')
    a.part('nameboard',m,(0,-2.5,6.2))
    for n,p in dict(seat=(0,-4.6,8.6),name_l=(3.87,-2.5,6.2),name_r=(-3.87,-2.5,6.2),searchlight=(0,-6.2,10.6),wake_l=(3,17,0),wake_r=(-3,17,0),lamp=(0,-3.2,13.2),smoke=(0,6.5,10.8)).items(): a.empty(n,p)
    return a
def steamer():
    a=Asset('paddle_steamer','boats'); m=M(); L=32
    hull(m,L,[(0,4.6),(.15,6.2),(.75,6.2),(.92,3.2),(1,.3)],[(0,-.3),(.4,-.95),(.85,-.9),(1,1.0)],[(0,1.6),(.6,1.4),(.9,1.9),(1,3.0)],n=18,deck=1.25,col='tar',band='orange',bottom='red_d',wl=.1,deckcol='wood_l')
    def dk(y0,y1,w,z,h):
        yc=(y0+y1)/2; l=abs(y1-y0); m.box((0,yc,z+h/2),(w-2,l-2,h),'cream'); m.box((0,yc,z+h+.02),(w,l,.14),'orange'); n=int(l/1.7)
        for s in(1,-1):
            for i in range(n+1): m.cyl((s*w/2*.96,y0+(y1-y0)*i/n,z),(s*w/2*.96,y0+(y1-y0)*i/n,z+h),.05,.05,'white',4)
            m.tube([(s*w/2*.96,y0,z+.85),(s*w/2*.96,y1,z+.85)],.035,'white',4); m.box((s*(w/2-1.02),yc,z+h*.55),(.05,l-3.4,.75),'glass')
    dk(13.6,-10.5,6.4,1.3,2.4); dk(13.0,-10.0,6.8,3.85,2.4); m.box((0,-6.6,7.1),(3.0,2.4,1.6),'orange'); m.box((0,-7.83,7.3),(2.5,.05,.7),'glass'); m.box((0,-6.6,7.98),(3.5,3.0,.12),'white'); m.cyl((0,.6,6.4),(0,.6,10.2),.62,.56,'marigold',10); m.cyl((0,.6,9.4),(0,.6,10.25),.6,.57,'black',10)
    for s in(1,-1):  # paddle boxes
        m.cyl((s*3.1,1.0,1.75),(s*5.0,1.0,1.75),2.55,2.55,'orange',14); m.cyl((s*5.0,1.0,1.75),(s*5.05,1.0,1.75),1.7,1.7,'white',14); m.box((s*4.05,1.0,-1.2),(2.2,5.6,1.5),'tar',top=.9)
    # keep only boxes above water by hiding lower half in hull-coloured sponson
    a.part('hull',m)
    for s,nm in((1,'paddle_l'),(-1,'paddle_r')):
        q=M()
        for k in range(8): t=math.pi*2*k/8; q.box((s*4.05,1.0+2.0*math.cos(t),1.4+2.0*math.sin(t)),(1.7,.1,.75),'wood_d',rx=t+math.pi/2)
        a.part(nm,q,(s*4.05,1.0,1.4))
    for n,p in dict(seat=(0,-7.0,6.4),name_l=(5.08,1,2.6),name_r=(-5.08,1,2.6),searchlight=(0,-8.4,7.6),wake_l=(4.5,5,0),wake_r=(-4.5,5,0),lamp=(0,-8.0,8.6),smoke=(0,.6,10.5)).items(): a.empty(n,p)
    return a
def raft():
    a=Asset('banana_raft','boats'); m=M()
    for i in range(6): m.cyl((-.95+i*.38,1.7-.15*(i%2),.06),(-.95+i*.38,-1.7+.2*(i%3),.06),.2,.17,'leaf_l' if i%2 else 'bamboo',7)
    for y in(1.1,-1.1): m.cyl((-1.2,y,.27),(1.2,y,.27),.05,.05,'bamboo',5)
    a.part('hull',m); o=M(); o.cyl((.9,1.2,-1.2),(1.1,1.5,2.7),.035,.03,'bamboo',5); a.part('pole',o,(1,1.3,.6)); a.empty('seat',(0,.5,.3)); a.empty('wake_l',(.6,1.7,0)); a.empty('wake_r',(-.6,1.7,0)); return a
def patrol():
    a=Asset('patrol_boat','boats'); m=M(); L=13
    hull(m,L,[(0,3.2),(.5,3.6),(.8,2.6),(1,.2)],[(0,-.45),(.5,-.55),(.85,-.2),(1,.9)],[(0,1.15),(.5,1.25),(1,2.0)],round_=.5,deck=.95,col='patrol',band='patrol_d',bottom='tar',wl=.1,deckcol='patrol_d',lip='steel')
    m.box((0,1.1,1.9),(2.5,3.6,1.8),'patrol',top=.92); m.box((0,-.72,2.15),(2.1,.07,.62),'glass',rx=-.08); [m.box((s*1.21,.9,2.15),(.05,2.3,.58),'glass') for s in(1,-1)]; m.box((0,1.1,2.86),(2.6,3.8,.1),'patrol_d')
    m.cyl((0,2.2,2.9),(0,2.2,4.7),.07,.05,'steel',5); m.box((0,2.2,4.1),(1.3,.1,.14),'steel'); [m.box((x,5.9,1.15),(.55,.6,.75),'black') for x in(-.7,.7)]; [m.box((s*1.72,0,.75),(.16,8,.35),'black') for s in(1,-1)]; a.part('hull',m)
    m=M(); m.cyl((0,0,2.9),(0,0,3.2),.12,.12,'steel',6); m.cyl((0,-.18,3.38),(0,.22,3.38),.27,.2,'black',9); m.cyl((0,-.2,3.38),(0,-.17,3.38),.23,.23,'lamp',9); a.part('searchlight',m,(0,0,3.2))
    m=M(); m.cyl((0,-3.4,.95),(0,-3.4,1.65),.1,.08,'steel',6); m.box((0,-3.4,1.75),(.3,.7,.2),'steel_d'); m.cyl((0,-3.7,1.78),(0,-4.9,1.78),.05,.045,'black',6); m.loft([[(-.6,-3.9,1.45),(.6,-3.9,1.45)],[(-.55,-3.85,2.15),(.55,-3.85,2.15)]],'patrol'); m.loft([[(.6,-3.86,1.45),(-.6,-3.86,1.45)],[(.55,-3.81,2.15),(-.55,-3.81,2.15)]],'patrol'); a.part('mount',m,(0,-3.4,1.6)); a.empty('muzzle',(0,-5.0,1.78),'mount'); a.empty('beam',(0,-.25,3.38),'searchlight')
    for n,p in dict(wake_l=(1.2,6,0),wake_r=(-1.2,6,0),lamp=(0,2.2,4.8)).items(): a.empty(n,p)
    return a
def cargo_ship():
    a=Asset('coastal_ship','boats'); m=M(); L=52
    hull(m,L,[(0,8.5),(.1,10),(.82,10),(.95,5.6),(1,.5)],[(0,-1.4),(.8,-1.8),(1,.6)],[(0,4.4),(.75,3.6),(1,6.0)],n=18,deck=3.1,col='blue',band=None,bottom='red_d',wl=.5,deckcol='steel_d',round_=.4)
    cols=['rust','blue_l','green','orange','cream','teal','red','steel']; r=random.Random(5)
    for by in range(5):
        for x in(-3,0,3):
            for z in range(r.choice((1,2,2,3))): m.box((x,-14+by*6.4,4.45+z*2.5),(2.75,6.1,2.42),r.choice(cols))
    m.box((0,20.5,7.4),(8.4,5.2,8.4),'white'); m.box((0,17.86,10.6),(7.6,.08,1.1),'glass'); m.box((0,20.5,11.8),(10.4,5.6,.3),'white'); m.cyl((0,22.5,11.8),(0,22.5,14.4),.9,.8,'red',9); m.cyl((0,-21.5,4.5),(0,-21.5,9),.12,.08,'white',5); a.part('hull',m)
    for n,p in dict(wake_l=(4,25,0),wake_r=(-4,25,0),lamp=(0,-21.5,9.2),smoke=(0,22.5,14.6)).items(): a.empty(n,p)
    return a
BOATS=[dingi,nouka,sampan,moonboat,speedboat,baich,trawler,houseboat,bulkhead,ferry,launch,steamer,raft,patrol,cargo_ship]
def gang_boat():
    a=Asset('gang_trawler','boats'); m=M(); L=12.5
    hull(m,L,[(0,1.6),(.2,2.7),(.6,2.9),(.85,1.9),(1,.16)],[(0,0),(.3,-.45),(.6,-.5),(1,1.1)],[(0,1.2),(.5,.8),(.8,1.1),(1,2.1)],n=16,floor=-.12,col='tar',band='rust',wl=.05)
    m.arch(2.6,-.4,2.4,1.45,.72,'olive_d',n=8,ribs=2,ribcol='steel_d'); m.box((0,-2.2,.7),(1.9,.9,.5),'wood_d'); m.box((0,4.6,.72),(1.6,1.2,.06),'wood_d'); a.part('hull',m); longtail(a,(0,3.6,.2),4.0)
    for n,p in dict(seat=(0,4.7,.78),crew_0=(0,-2.9,.1),crew_1=(.6,3.0,.1),muzzle=(0,-3.4,1.5),wake_l=(1.1,5,0),wake_r=(-1.1,5,0),lamp=(0,-5.6,2.2)).items(): a.empty(n,p)
    return a
BOATS.insert(-1,gang_boat)
PEOPLE=[lambda:person('majhi'),lambda:person('majhi_woman'),lambda:person('soldier'),lambda:person('fisherman'),lambda:person('river_gang')]
