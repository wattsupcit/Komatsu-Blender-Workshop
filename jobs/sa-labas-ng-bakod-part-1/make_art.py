"""New outfits, hair and faces for this series, drawn over the kit cast. Run from repo root."""
import os, random
from PIL import Image, ImageDraw, ImageChops, ImageFilter
J=os.path.dirname(os.path.abspath(__file__)); K=os.path.join(J,'..','..','kit'); A=J+'/art'
INK=(44,30,46,255); R=random.Random(3)
def load(p): return Image.open(f'{K}/{p}.png').convert('RGBA')
def torso_art(mask, c1, c2, detail):
    w,h=mask.size; g=Image.new('RGBA',(w,h))
    d=ImageDraw.Draw(g)
    for x in range(160,600):
        u=(x-160)/440; d.line([(x,640),(x,1190)],fill=tuple(int(a+(b-a)*u) for a,b in zip(c1,c2))+(255,))
    detail(d)
    hard=mask.point(lambda v:255 if v>128 else 0)
    edge=ImageChops.subtract(hard,hard.filter(ImageFilter.MinFilter(15)))
    g.paste(Image.new('RGBA',(w,h),INK),(0,0),edge); g.putalpha(mask); return g
def duster(d):
    for _ in range(70):
        x,y=R.randrange(180,580),R.randrange(690,1150)
        for dx,dy in ((0,-9),(9,0),(0,9),(-9,0)): d.ellipse([x+dx-7,y+dy-7,x+dx+7,y+dy+7],fill=(226,214,190,255))
        d.ellipse([x-5,y-5,x+5,y+5],fill=(214,160,80,255))
    d.polygon([(285,850),(470,850),(505,1190),(250,1190)],fill=(238,228,205,255),outline=INK,width=7)
    d.line([(285,850),(330,670)],fill=INK,width=10); d.line([(470,850),(430,670)],fill=INK,width=10)
def polo(d):
    d.line([(375,690),(375,1190)],fill=INK,width=6)
    for y in (800,890,980,1070): d.ellipse([388,y,404,y+16],fill=INK)
    for s in (-1,1): d.polygon([(375,720),(375+s*85,665),(375+s*75,755)],fill=(255,255,255,255),outline=INK,width=6)
    d.rectangle([430,830,505,910],outline=INK,width=6); d.line([(300,670),(345,850)],fill=(40,100,180,255),width=10)
    d.rectangle([315,840,385,930],fill=(250,250,250,255),outline=INK,width=5)
def toga(d):
    d.polygon([(285,650),(330,650),(385,900),(440,650),(485,650),(385,1000)],fill=(236,186,60,255),outline=INK,width=7)
    d.line([(385,1000),(385,1190)],fill=(70,70,90,255),width=8)
def tie(col):
    def f(d):
        polo_c=d
        for s in (-1,1): d.polygon([(375,710),(375+s*80,665),(375+s*68,745)],fill=(255,255,255,255),outline=INK,width=6)
        d.polygon([(375,715),(400,750),(392,940),(375,985),(358,940),(350,750)],fill=col,outline=INK,width=6)
    return f
# ---- hair
def grey_bun(im):
    px=im.load()
    for y in range(90,420):
        for x in range(740):
            r,g,b,a=px[x,y]
            if a>200 and b>225 and r>215 and b>r+3 and y<360: px[x,y]=(r-52,g-52,b-48,a)
    over=Image.new('RGBA',im.size); d=ImageDraw.Draw(over)
    d.ellipse([295,52,455,185],fill=(176,174,190,255),outline=INK,width=13)
    d.arc([330,80,425,160],200,30,fill=(222,220,232,255),width=8)
    d.line([(300,140),(455,85)],fill=(150,90,50,255),width=14)
    over.alpha_composite(im); return over
def blackhair(extra):
    def f(im):
        px=im.load()
        for y in range(150,400):
            for x in range(740):
                r,g,b,a=px[x,y]
                if a>100 and r>190 and g>140 and b<190 and r-b>55:
                    px[x,y]=(78,70,100,a) if b>100 else (38,30,48,a)
        d=ImageDraw.Draw(im); extra(d); return im
    return f
def fringe(d):
    d.polygon([(170,300),(250,300),(225,375)],fill=(38,30,48,255)); d.polygon([(240,290),(330,290),(285,350)],fill=(38,30,48,255))
def pony(d):
    d.ellipse([560,250,690,520],fill=(38,30,48,255),outline=INK,width=10); d.ellipse([555,270,600,320],fill=(220,70,110,255),outline=INK,width=7)
def side(d):
    d.polygon([(180,290),(520,250),(300,370)],fill=(38,30,48,255))
def cap(d):
    d.polygon([(90,235),(370,130),(660,215),(380,325)],fill=(30,26,38,255),outline=(110,100,130,255),width=10)
    d.line([(375,225),(610,250),(620,400)],fill=(236,186,60,255),width=12); d.ellipse([598,385,645,455],fill=(236,186,60,255),outline=INK,width=6)
# ---- faces: cover eyes/mouth with the shading of row 388, then draw
def wipe(im, boxes, y=392):
    row=im.crop((0,y,740,y+1)).resize((740,200))
    for b in boxes:
        m=Image.new('L',(740,200),0); ImageDraw.Draw(m).rounded_rectangle([b[0],b[1]-390,b[2],b[3]-390],20,fill=255)
        im.paste(row,(0,390),m.filter(ImageFilter.GaussianBlur(3)))
def face(im, kind, glasses):
    im=im.copy()
    eyes=[(303,447),(443,445)] if glasses else [(305,445),(435,440)]
    if glasses:
        d=ImageDraw.Draw(im)
        for x,y in eyes: d.ellipse([x-30,y-30,x+30,y+30],fill=(250,247,246,255))
        wipe(im,[(282,492,475,578)],606)
    else: wipe(im,[(255,402,490,480),(282,492,475,578)])
    d=ImageDraw.Draw(im)
    # worried brows (inner ends raised)
    d.line([(268,372 if glasses else 394),(335,348 if glasses else 378)],fill=INK,width=15)
    d.line([(478,370 if glasses else 390),(412,346 if glasses else 374)],fill=INK,width=15)
    for x,y in eyes:
        if kind=='sad': d.ellipse([x-13,y-10,x+13,y+22],fill=INK); d.ellipse([x-7,y-6,x+1,y+2],fill=(255,255,255,255))
        elif kind=='cry': d.arc([x-27,y-22,x+27,y+20],20,160,fill=INK,width=12)
        else: d.arc([x-27,y-6,x+27,y+34],200,340,fill=INK,width=12)   # brave smile eyes
    if kind=='cry':
        for x,y in eyes:
            for k,(dy,r) in enumerate(((45,13),(95,18))):
                d.ellipse([x-r+4,y+dy-r,x+r+4,y+dy+r+8],fill=(120,190,245,255),outline=(50,100,170,255),width=4)
    if kind=='brave': d.arc([325,495,415,552],25,155,fill=INK,width=13)
    else: d.arc([325,532,415,590],205,335,fill=INK,width=13)
    return im
CAST={ # name: (base, c1, c2, torso detail, hair)
 'lola':('grandma',(130,166,140),(84,118,100),duster,grey_bun),
 'jun':('skater',(255,255,255),(196,204,222),polo,blackhair(fringe)),
 'jungrad':('skater',(62,56,78),(28,24,36),toga,blackhair(lambda d:(fringe(d),cap(d)))),
 'klara':('skater',(246,246,250),(190,200,220),tie((190,50,70,255)),blackhair(pony)),
 'kiko':('skater',(246,246,250),(190,200,220),tie((40,70,140,255)),blackhair(side))}
for n,(b,c1,c2,det,hair) in CAST.items():
    d=f'{A}/chars/{n}'; w=f'{A}/walk/random'; os.makedirs(d,exist_ok=True); os.makedirs(w,exist_ok=True)
    t=load(f'walk/random/{b}_torso'); new=torso_art(t.getchannel('A'),c1,c2,det); new.save(f'{d}/body.png')
    for i in range(8):
        fr=load(f'walk/random/{b}_walk{i}')
        diff=ImageChops.difference(fr,t).convert('RGBA'); px=ImageChops.difference(fr,t)
        same=Image.new('L',fr.size,255)
        for band in px.split(): same=ImageChops.multiply(same,band.point(lambda v:255 if v<30 else 0))
        same=ImageChops.multiply(same,t.getchannel('A').point(lambda v:255 if v>100 else 0))
        fr.paste(new,(0,0),same); hair(fr).save(f'{w}/{n}_walk{i}.png')
    g=b=='grandma'; base=load(f'chars/{b}/h_deadpan')
    heads={k:load(f'chars/{b}/h_{k}') for k in ('deadpan','blink','shock','happy','smug')}
    heads.update(sus=face(base,'sad',g),panic=face(base,'cry',g),talk=face(base,'brave',g))
    for k,im in heads.items(): hair(im).save(f'{d}/h_{k}.png')
if not os.path.exists(f'{A}/chars/poses'): os.symlink('../../../../kit/chars/poses',f'{A}/chars/poses')
