"""One connected street for part 1: market x0, school gate x12, night room x24, graduation fence x36."""
import math, random
from toon import *
R=random.Random(7)
def M(n,c,g=0.0): return mat(n,c,glow=g)
def build():
    ground=M('grd',(150,128,104)); wood=M('wd',(130,86,52)); wood2=M('wd2',(92,60,40)); white_=M('wh2',(238,232,220))
    red_=M('aw1',(196,70,62)); teal=M('tl',(70,140,140)); yellow=M('yl',(236,196,90)); leaf=M('lf',(70,128,80)); leaf2=M('lf2',(50,100,70))
    steel=M('st',(150,158,170)); fish=M('fs',(160,190,205)); wall=M('wl',(214,176,130)); blue=M('bl',(96,128,170)); gold=M('gd',(236,190,60),.15)
    glow=M('lamp',(255,205,120),2.0); iron_=M('ir',(70,76,92)); curtain=M('cur',(150,44,56))
    box((18,2,-.16),(56,22,.3),ground)
    # houses and trees between places
    for i,x in enumerate((-5,6,18,30,43)):
        box((x,7,1.6),(3.4,.4,3.2),(wall,blue,teal,wall,blue)[i]); cone((x,7,3.1),(x,7,4.6),2.7,.1,(red_,wood,red_,wood,red_)[i],verts=4)
        box((x,6.75,1.8),(.9,.1,.9),white_)
    for x in (-3,3.4,9,15.2,21,32.4,40.6):
        cone((x,5.5,0),(x,5.5,2.2),.16,.11,wood2)
        for dx,dz,r in ((0,2.7,.8),(-.55,2.35,.55),(.55,2.35,.55)): ball((x+dx,5.5,dz),(r,r*.6,r),leaf if dz>2.5 else leaf2)
    # ---- market
    for x in (-2.0,1.9): cone((x,1.9,0),(x,1.9,3.5),.07,.07,wood2)
    for k in range(10): box((-2.0+.44*k,1.7,3.65),(.44,.9,.3),red_ if k%2 else white_)
    box((-.2,1.5,.85),(2.6,.7,.12),wood)
    for x in (-1.4,1.0): box((x,1.5,.4),(.12,.5,.8),wood2)
    for i in range(7): 
        x=-1.3+i*.37; ball((x,1.35,1.0),(.2,.09,.08),fish); cone((x+.17,1.35,1.0),(x+.31,1.35,1.0),.02,.09,fish,verts=4)
    # coin can on a crate
    box((2.6,0,.45),(.8,.6,.9),wood); 
    for z in (.2,.55): box((2.6,-.31,z),(.82,.02,.05),wood2,line=0)
    cone((2.6,-.05,.9),(2.6,-.05,1.45),.24,.24,steel); cone((2.6,-.05,1.05),(2.6,-.05,1.28),.245,.245,red_,line=0)
    for i in range(9): ball((2.6+R.uniform(-.15,.15),-.05+R.uniform(-.1,.1),1.47),(.08,.08,.025),gold,line=.008)
    # ---- school gate
    for x in (9.0,14.9): box((x,2.4,1.6),(.6,.6,3.2),wall); ball((x,2.4,3.45),(.28,.28,.28),yellow)
    box((11.95,2.5,3.75),(6.4,.2,.55),blue)
    for i in range(21): cone((9.45+i*.25,2.6,0),(9.45+i*.25,2.6,1.5),.03,.03,iron_,line=.01,verts=8)
    box((12,5.0,2.2),(6.5,.3,4.4),white_)
    for x in (10,11.3,12.7,14):
        for z in (2.0,3.1): box((x,4.8,z),(.75,.08,.7),blue)
    # ---- night room
    box((24,2.6,2.6),(6.4,.25,5.2),M('room',(120,116,150)))
    box((22.9,2.42,2.9),(1.2,.08,1.2),M('nwin',(30,42,92),.6)); ball((23.15,2.36,3.15),(.18,.04,.18),M('moon',(255,240,190),1.4),line=0)
    for dx,dz,sx,sz in ((0,0,.06,1.2),(0,0,1.2,.06)): box((22.9+dx,2.34,2.9+dz),(sx,.04,sz),wood2)
    stroke([(24.4,1.2,4.9),(24.4,1.2,3.75)],.015,iron_); ball((24.4,1.2,3.6),(.17,.17,.2),glow,line=0)
    l=bpy.data.lights.new('rl','POINT'); l.color=(1,.62,.28); l.energy=110
    o=bpy.data.objects.new('rl',l); S.collection.objects.link(o); o.location=(24.4,.2,3.4)
    box((22.55,.7,.75),(.9,.6,.1),wood); 
    for x in (22.2,22.9): box((x,.7,.35),(.09,.45,.7),wood2)
    ball((22.55,.55,.86),(.3,.22,.05),white_); ball((22.55,.55,.93),(.16,.12,.07),M('rice',(250,245,225)))
    # ironing board with polo
    box((24.75,-.05,.95),(1.35,.45,.08),blue)
    for a,b in ((24.3,25.2),(25.2,24.3)): cone((a,-.05,0),(b,-.05,.92),.035,.035,iron_,verts=8)
    box((24.65,-.08,1.02),(.75,.4,.04),white)
    for s in (-1,1): box((24.65+s*.45,-.08,1.02),(.2,.18,.04),white)
    # ---- graduation
    box((38.4,4.6,.45),(4.4,2.2,.9),wood)
    box((38.4,5.8,2.9),(5.2,.2,4.4),curtain)
    for i in range(11): box((35.9+i*.5,5.65,2.9),(.07,.08,4.4),M('cur2',(116,30,44)),line=0)
    box((38.4,5.6,4.75),(3.2,.1,.5),gold)
    for x,c in ((36.3,yellow),(36.7,teal),(40.1,teal),(40.5,yellow)): ball((x,4.0,4.1),(.26,.26,.32),c); stroke([(x,4.0,3.8),(x,4.2,.9)],.008,iron_)
    for i in range(30):
        x=32.6+i*.25; cone((x,1.6,0),(x,1.6,.72),.035,.035,white_,line=.012,verts=8); cone((x,1.6,.72),(x,1.6,.86),.06,.005,white_,line=.012,verts=4)
    for z in (.25,.6): box((36.2,1.6,z),(7.3,.05,.07),white_)

def empty(n): 
    return pivot((0,0,0))
def banyera():
    e=pivot((0,0,0)); st=M('tub',(170,178,188)); fi=M('fs2',(160,190,205))
    cone((0,0,-.14),(0,0,.14),.28,.42,st,e)
    for x in (-.2,0,.2): ball((x,-.05,.19),(.17,.08,.07),fi,e)
    return e
def sampaguita():
    e=pivot((0,0,0)); w=M('smp',(255,252,240),.35); gr=M('smg',(80,140,80))
    for i in range(20):
        a=i/20*2*math.pi; ball((.2*math.sin(a),0,.24*math.cos(a)),(.045,.045,.045),w,e,line=.009)
    ball((0,0,-.3),(.07,.06,.09),w,e,line=.009); ball((0,0,-.22),(.04,.04,.04),gr,e,line=.008)
    return e
def tsinelas():
    e=pivot((0,0,0)); s=M('sl',(70,150,120)); st=M('sls',(200,60,60))
    ball((0,0,0),(.17,.32,.04),s,e)
    for x in (-.13,.13): stroke([(x,.0,.05),(0,.17,.09)],.022,st,e)
    return e
def iron():
    e=pivot((0,0,0)); b=M('irb',(190,70,70)); s=M('irs',(170,178,188))
    box((0,0,.04),(.34,.2,.07),s,e); ball((-.02,0,.13),(.16,.1,.09),b,e)
    return e
def coin():
    return ball((0,0,0),(.07,.025,.07),M('coinm',(236,190,60),.4),line=.008)
