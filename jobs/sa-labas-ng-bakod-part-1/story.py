"""Sa Labas ng Bakod, part 1: one continuous shot. Timing from phrases.py."""
import math, os
import bpy
import sets, rig, life, look, moods, glide
from toon import S
import set as place
from phrases import TOTAL, F
HERE=os.path.dirname(os.path.abspath(__file__)); rig.ROOT=os.path.join(HERE,'art','chars')
(hook,alas,tinda,barya,toga,hapon,tawa,lolamo,tingin,hindi,ngiti,opo,tindera,gabi,plantsa,grad,huwag,pumunta,bakod,tawag,samp,tsin)=F

# camera (x, distance, height, subject_y)
MK=(.0,10,1.45); LOLA0=(.65,7.6,1.65); CAN=(2.6,4.4,1.35)
PAIR=(12.85,10,1.5); MATES=(10.15,9.6,1.55); JUN=(12.2,5.0,1.95); LOLA=(13.5,5.0,1.95)
ROOM=(23.7,10.2,1.6); POLO=(24.65,5.4,1.35)
GW=(36.4,12.6,1.85); GJ=(37.7,4.0,2.5,4.0); GL=(35.4,9,1.55); GLC=(35.4,6,1.7); GT=(38.4,1.2,2.85,4.0)
SM=(35.15,3.6,.6); END=(35.55,4.5,.6)
def mv(land,to,n=30,via=None): return (land-n,land,to,via)
MOVES=[mv(alas,LOLA0,34), mv(barya+24,CAN,40), mv(hapon,PAIR,50), mv(tawa,MATES,26), mv(tingin,PAIR,28),
 mv(hindi,JUN,18), mv(ngiti,LOLA,28), mv(gabi,ROOM,46), mv(plantsa,POLO,30), mv(grad,GW,48),
 mv(huwag,GJ,30), mv(pumunta,GL,34), mv(bakod+20,GLC,40), mv(tawag+16,GT,34), mv(samp,SM,36), mv(tsin,END,24)]
GONE=tawag+40   # Lola leaves while the camera is on Jun only

def ch(name,tag,x,y=0.0,H=3.15,facing=1):
    c=rig.Char(name,x,y,H,facing); c.name=tag; return c

def setup():
    global cam,C,CH,P,COINS
    cam=sets.stage(); place.build(); look.setup(0); C=glide.Glide(MK,MOVES,TOTAL)
    CH=dict(
      jun0=ch('jun','jun0',-.7), lola0=ch('lola','lola0',.65,H=3.0),
      klara=ch('klara','klara',9.65,.1,3.0), kiko=ch('kiko','kiko',10.7,0,3.1),
      jun1=ch('jun','jun1',12.2), lola1=ch('lola','lola1',13.5,H=3.0),
      lola2=ch('lola','lola2',23.65,H=3.0),
      grad=ch('jungrad','grad',37.7,4.0,3.15), lola3=ch('lola','lola3',35.4,H=3.0))
    c=CH
    c['jun0'].face(0,'smug').face(alas,'deadpan')
    c['lola0'].face(0,'happy').face(tinda,'deadpan').face(barya,'happy').blink(alas+40).arms(tinda,'point').arms(barya,'hang')
    for f in (tinda,toga+20): c['lola0'].hop(f,.1,10)
    c['lola1'].walk(hapon-20,14.9,13.5,1.0); c['lola1'].arms(hapon+60,'hip').face(hapon,'happy').face(hindi,'shock').face(ngiti,'talk').face(tindera+30,'sus')
    c['klara'].face(hapon,'deadpan').face(tawa,'happy').arms(lolamo,'point').hop(tawa+4,.18).hop(tawa+22,.14)
    c['kiko'].face(hapon,'deadpan').face(tawa+3,'happy').arms(tawa+8,'cheek').arms(lolamo+10,'point').hop(tawa+12,.16)
    c['jun1'].face(hapon,'deadpan').face(tawa,'shock').face(lolamo,'sus').face(hindi,'smug')
    c['lola2'].face(0,'sus').face(plantsa+20,'talk').arms(plantsa,'point')
    c['grad'].face(0,'deadpan').face(huwag,'smug').face(pumunta,'deadpan').face(tawag+30,'shock').face(tawag+68,'sus').arms(tawag+30,'cheek')
    c['lola3'].face(0,'talk').face(bakod+40,'happy').blink(bakod+10)
    life.shadows(list(CH.values()))
    P=dict(tub=place.banyera(),lei=place.sampaguita(),slip=place.tsinelas(),iron=place.iron())
    COINS=[place.coin() for _ in range(4)]

def u(f,a,b): return max(0,min(1,(f-a)/(b-a)))

def pose(f):
    c=CH; c['grad'].facing=-1 if f>=tawag+30 else 1
    for i,x in enumerate(c.values()): x.pose(f); life.liven(x,f,i)
    for o,_ in c['grad'].body and []: pass
    lift=.9
    g=c['grad']
    for o in [o for d in (g.legs,g.arm,g.head) for o,_ in d.values()]+[g.body[0]]+[o for o,_ in g.cycle]: o.location.z+=lift
    life.BLOBS['grad'].location.z=lift+.012
    gone=f>=GONE
    if gone:
        l=c['lola3']
        for o in [o for d in (l.legs,l.arm,l.head) for o,_ in d.values()]+[l.body[0]]+[o for o,_ in l.cycle]: o.hide_render=True
    life.BLOBS['lola3'].hide_render=gone
    C.apply(cam,f)
    x=cam.location.x
    look.apply()
    if x<6: moods.apply('night','gold',.55)
    elif x<12: moods.apply('night','gold',.55+.45*u(x,6,11))
    elif x<18: moods.apply('gold','gold')
    elif x<24: moods.apply('gold','night',u(x,16,22)*.7)
    elif x<30: moods.apply('gold','night',.7)
    else: moods.apply('night','day',.3+.7*u(x,30,34))
    if f>=samp-20: moods.apply('day','gold',u(f,samp-20,tsin)*.8)
    lx=c['lola1'].body[0].location.x
    P['tub'].location=(lx+.5,-.15,1.05+.02*math.sin(f*.5) )
    P['lei'].location=(35.95,-.2,1.15) if not gone else (35.1,-.1,.07)
    P['lei'].rotation_euler=(0,0,0) if not gone else (math.radians(-68),0,math.radians(20))
    P['slip'].location=(36.0,-.1,.06); P['slip'].rotation_euler=(math.radians(8),0,math.radians(-25))
    for o in [P['slip']]+list(P['slip'].children): o.hide_render=not gone
    k=math.sin(f*.11)*.28 if f>=plantsa else 0
    P['iron'].location=(24.7+k,-.12,1.05)
    for i,o in enumerate(COINS):
        t=(f-(barya+34+i*26))/16
        o.hide_render=not (0<=t<1)
        o.location=(2.6+.04*i-.06,-.1,2.9-1.45*t*t); o.rotation_euler=(0,0,f*.4)
