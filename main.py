#!/usr/bin/env python3
"""Deterministic editorial cartoon: a golden retriever denies exploding a sofa cushion."""
from PIL import Image, ImageDraw, ImageFont
import math, os, random

W = H = 960
im = Image.new("RGB", (W, H), (244, 233, 210))
d = ImageDraw.Draw(im)
rng = random.Random(20261217)

# Warm editorial-paper background and subtle wall stripes.
for y in range(H):
    t = y / H
    col = (246 - int(10*t), 237 - int(18*t), 218 - int(12*t))
    d.line((0, y, W, y), fill=col)
for x in range(-200, 1100, 120):
    d.line((x, 0, x+250, H), fill=(239, 224, 197), width=5)

# Ground shadow and rug.
d.ellipse((92, 708, 878, 895), fill=(181, 148, 111), outline=(104, 76, 57), width=7)
d.rounded_rectangle((55, 760, 905, 945), 35, fill=(201, 119, 74), outline=(105, 63, 49), width=8)
for x in range(85, 900, 60):
    d.line((x, 800, x-22, 920), fill=(226, 151, 96), width=5)

# Sofa body behind the crime scene.
d.rounded_rectangle((75, 245, 885, 705), 58, fill=(65, 120, 125), outline=(42, 65, 69), width=12)
d.rounded_rectangle((105, 165, 855, 420), 55, fill=(81, 143, 145), outline=(42, 65, 69), width=12)
d.rounded_rectangle((123, 392, 838, 655), 35, fill=(92, 157, 151), outline=(42, 65, 69), width=10)
# sofa seams and arms
d.line((118, 270, 118, 605), fill=(44, 87, 91), width=9)
d.line((842, 270, 842, 605), fill=(44, 87, 91), width=9)
d.line((112, 455, 846, 455), fill=(47, 99, 100), width=8)
d.line((490, 410, 490, 648), fill=(47, 99, 100), width=7)

# Exploded cushion, tilted and with a jagged torn seam.
cushion = [(225, 348), (650, 330), (754, 450), (660, 612), (265, 602), (178, 476)]
d.polygon(cushion, fill=(232, 143, 79), outline=(81, 54, 43), width=10)
# Cushion highlights.
d.line((232, 382, 618, 366), fill=(249, 186, 112), width=12)
d.line((250, 566, 631, 575), fill=(178, 88, 59), width=9)
# Torn opening with black/brown interior and irregular edges.
tear = [(390, 352), (438, 370), (466, 347), (505, 375), (543, 355), (581, 391), (625, 378), (675, 420), (646, 467), (601, 449), (565, 478), (522, 445), (482, 469), (442, 438), (404, 456), (372, 418)]
d.polygon(tear, fill=(55, 39, 38), outline=(73, 40, 30), width=8)
for x, y in [(414,395),(450,414),(488,392),(530,420),(575,399),(615,429)]:
    d.ellipse((x-10,y-6,x+10,y+6), fill=(188, 177, 151))

# Fluff clouds behind and around the dog.
def puff(cx, cy, scale=1.0, color=(255, 252, 237)):
    pts=[]
    for i in range(14):
        a=2*math.pi*i/14
        rr=(34 + (i%3)*10)*scale
        pts.append((cx+math.cos(a)*rr, cy+math.sin(a)*rr*0.72))
    d.polygon(pts, fill=color, outline=(120, 102, 90), width=max(2,int(4*scale)))
    for i in range(5):
        ox=(i-2)*18*scale; oy=((i%2)-.5)*16*scale
        d.ellipse((cx+ox-22*scale,cy+oy-18*scale,cx+ox+22*scale,cy+oy+18*scale), fill=color)

for p in [(180,395,.9),(130,530,.72),(205,665,.8),(725,305,.8),(786,407,.95),(816,548,.8),(707,658,.75),(305,700,.62),(620,710,.75),(745,746,.55),(242,266,.54)]:
    puff(*p)
# loose airborne tufts
for x,y,s in [(110,350,.35),(164,290,.28),(252,215,.24),(720,212,.32),(822,285,.28),(877,390,.22),(112,650,.3),(866,650,.25),(335,260,.2)]:
    puff(x,y,s)

# Dog body, proud and planted in the fluff.
# tail behind torso
d.arc((580,390,840,660), 245, 75, fill=(100,58,31), width=28)
d.arc((592,397,832,650), 245, 75, fill=(194,125,54), width=18)
# haunch and torso
d.ellipse((370,398,690,700), fill=(190,119,47), outline=(66, 48, 37), width=11)
d.ellipse((305,485,500,718), fill=(211,143,62), outline=(66, 48, 37), width=11)
# chest blaze
d.polygon([(484,438),(555,466),(573,590),(535,690),(471,655),(450,528)], fill=(248, 222, 169), outline=(120, 82, 48), width=6)
# front legs, feet planted
d.rounded_rectangle((418,555,502,760), 34, fill=(199,128,51), outline=(66,48,37), width=10)
d.rounded_rectangle((545,550,630,760), 34, fill=(183,111,41), outline=(66,48,37), width=10)
d.ellipse((397,720,516,782), fill=(167,94,39), outline=(66,48,37), width=9)
d.ellipse((526,720,647,782), fill=(154,87,37), outline=(66,48,37), width=9)
# head and ears
d.ellipse((310,225,650,520), fill=(207,139,58), outline=(66,48,37), width=12)
d.polygon([(330,255),(244,184),(214,306),(305,374)], fill=(155,91,40), outline=(66,48,37), width=11)
d.polygon([(601,258),(704,188),(702,332),(632,380)], fill=(147,83,37), outline=(66,48,37), width=11)
# muzzle
d.ellipse((390,360,575,485), fill=(242,201,128), outline=(90,57,39), width=8)
d.ellipse((432,381,522,444), fill=(39,35,34), outline=(25,25,24), width=7)
# eyes and brows, calmly innocent
d.ellipse((368,320,418,370), fill=(27,29,26)); d.ellipse((546,320,596,370), fill=(27,29,26))
d.ellipse((382,329,394,341), fill=(255,255,245)); d.ellipse((560,329,572,341), fill=(255,255,245))
d.line((355,302,422,286), fill=(78,48,33), width=12); d.line((540,286,608,302), fill=(78,48,33), width=12)
# tiny neutral mouth
d.arc((440,409,530,470), 10, 170, fill=(66,40,32), width=7)
# collar and tag
d.line((327,408,602,430), fill=(42,105,105), width=18)
d.ellipse((480,438,528,493), fill=(238,185,48), outline=(103,73,29), width=6)

# Fluff in foreground overlapping paws: makes the setting unmistakable.
for p in [(310,730,.75),(687,730,.85),(766,640,.65),(190,735,.5)]: puff(*p)

# Caption in a hand-lettered editorial-cartoon panel.
font_paths = ["/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf"]
font_path = next((p for p in font_paths if os.path.exists(p)), None)
font = ImageFont.truetype(font_path, 54) if font_path else None
small = ImageFont.truetype(font_path, 25) if font_path else None
panel=(270,36,690,145)
d.rounded_rectangle(panel, 22, fill=(255,249,220), outline=(67,53,44), width=8)
text="WHO, ME?"
bb=d.textbbox((0,0),text,font=font,stroke_width=0); tw=bb[2]-bb[0]
d.text(((W-tw)//2,53), text, font=font, fill=(48,45,41), stroke_width=2, stroke_fill=(255,249,220))
# small visual punchline beneath the panel
d.text((735,68), "...", font=font, fill=(58,48,42))

# Add a few crisp foreground fluff flecks.
for _ in range(22):
    x=rng.randint(90,870); y=rng.randint(220,805); r=rng.randint(3,9)
    if 300 < x < 700 and 230 < y < 780: continue
    d.ellipse((x-r,y-r,x+r,y+r), fill=(255,255,244), outline=(153,132,111), width=2)

os.makedirs("/output", exist_ok=True)
im.save("/output/entry.png", format="PNG", optimize=True)
