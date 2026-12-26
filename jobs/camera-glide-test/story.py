"""Camera test: first 3 lines of Mangkukulam as ONE continuous shot (glide, stop, hold)."""
import math, os
import sets, rig, life, look
from toon import lin, S
import bpy
import set as place

HERE = os.path.dirname(os.path.abspath(__file__))
TOTAL = 354
rig.ROOT = os.path.join(HERE, 'art', 'chars')
P = os.path.join(HERE, 'art', 'p')
YX, YY = -1.15, 14.0

# camera poses: (x, distance, height)
WIDE = (.1, 9.8, 1.8); FACE = (-.55, 7.0, 1.4); YARD = (YX, 9.5 - YY, 1.95)
ANGRY = (-.55, 6.6, 1.42); DOLL = (.74, 4.0, 1.95); VIA = (-3.4, 0.0, 2.8)
# moves: (leave frame, LAND frame = new line, from, to, curve point or None)
MOVES = [(56, 80, WIDE, FACE, None),     # push: "siya ang nangati"
         (95, 133, FACE, YARD, VIA),     # out the window: videoke
         (217, 255, YARD, ANGRY, VIA),   # back inside: "Galit na galit"
         (282, 303, ANGRY, DOLL, None)]  # push: "gumawa siya ng manika"

def ease(u): return u*u*u*(u*(u*6-15)+10)

def cam_at(f):
    p = WIDE
    for a, b, p0, p1, c in MOVES:
        if f >= b: p = p1
        elif f > a:
            u = ease((f-a)/(b-a))
            if c is None: return tuple(x+(y-x)*u for x, y in zip(p0, p1))
            return tuple((1-u)**2*x + 2*u*(1-u)*m + u*u*y for x, m, y in zip(p0, c, p1))
    return p

def card(name, size, tag=None):
    o, _ = rig._card(tag or name, f'{P}/{name}.png', size, (300, 300), 0, W=600)
    s = size/600
    for i, v in enumerate(((-300, -300), (300, -300), (300, 300), (-300, 300))):
        o.data.vertices[i].co = (v[0]*s, 0, v[1]*s)
    o.hide_render = True
    return o

def put(o, on, loc=(0, 0, 0), s=1.0, rot=0.0):
    o.hide_render = not on
    if on: o.location, o.scale, o.rotation_euler = loc, (s, s, s), (0, rot, 0)

def setup():
    global cam, B, M, I
    cam = sets.stage(); place.build(); look.setup(0)
    bpy.data.lights['fill'].energy = 110
    B = rig.Char('bebang', -.5); M = rig.Char('marites', YX - .2); M.y = YY
    B.face(0, 'sus').face(80, 'shock').face(110, 'sus').arms(80, 'cheek').arms(100, 'hip')
    B.face(255, 'sus').arms(255, 'hip').arms(295, 'up').face(318, 'smug')
    B.talk(0, 2)
    for f in (30, 120, 270, 340): B.blink(f)
    M.face(0, 'smug').arms(0, 'point').talk(134, 165).talk(170, 205).talk(212, 250)
    for f in range(110, 250, 24): M.hop(f, .16, 12)
    M.arms(160, 'up').arms(190, 'point').arms(220, 'up')
    life.shadows([B, M])
    I = {n: card(n, s) for n, s in (('doll', 1.15), ('mic', .55))}
    I['notes'] = [card('note', .5, f'note{i}') for i in range(6)]
    I['pop'] = card('burst', 1.0, 'hit')

def pose(f):
    B.y = 0.0; M.y = YY
    for i, ch in enumerate((B, M)): ch.pose(f); life.liven(ch, f, i)
    x, d, z = cam_at(f)
    cam.location = (x, -d, z); cam.rotation_euler = (math.radians(89), 0, 0)
    look_sky()
    put(I['doll'], f >= 288, (.72, -.62, 1.5 + .5*ease(max(0, min(1, (f-292)/11)))))
    put(I['pop'], 288 <= f < 297, (.72, -.55, 1.55), .7 + (f-288)*.09, .2)
    put(I['mic'], True, (M.body[0].location.x + .5, YY - .1, 1.3 + M.body[0].location.z), 1.0, -.45)
    for i, o in enumerate(I['notes']):
        k = ((f + i*13) % 72)/72
        put(o, True, (M.x - .7 + (i % 3)*.65 + .2*math.sin(k*6+i), YY - .3, 2.0 + 1.5*k), .5 + .5*math.sin(math.pi*k), .25*math.sin(f*.2+i))

def look_sky():
    sun = bpy.data.lights['sun']; sun.color = (.55, .65, 1.0); sun.energy = 1.1
    bg = [n for n in S.world.node_tree.nodes if n.type == 'BACKGROUND']
    bg[0].inputs['Color'].default_value = lin((16, 22, 54)); bg[1].inputs['Color'].default_value = lin((140, 130, 180)); bg[1].inputs['Strength'].default_value = .5
