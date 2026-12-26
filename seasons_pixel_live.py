# Seasons pixel-art moving animation for Deepak
# Summer -> Autumn -> Winter -> Summer, seamless loop. Original scene.
# Install (copy-paste in PowerShell):
#   & 'C:\Users\dell\AppData\Local\Python\pythoncore-3.15-64\python.exe' -m pip install numpy Pillow
# Save as seasons_pixel_live.py (NOT .txt), then Run in VS Code.
# Black start, auto-starts after 3 seconds. F = fullscreen, R = replay, ESC = close.
import math, random, time
import numpy as np
from PIL import Image, ImageDraw

W, H = 180, 320          # pixel-art canvas, upscaled x4 to 720x1280
CYCLE = 18.0             # seconds for summer->autumn->winter->summer
rng = random.Random(7)

# ---------- season palettes: [summer, autumn, winter] ----------
PAL = {
 'sky_top': [(64,140,214),(86,104,178),(36,54,104)],
 'sky_mid': [(120,190,235),(196,140,150),(96,122,170)],
 'sky_bot': [(205,238,242),(252,196,128),(196,214,236)],
 'hill_far':[(110,175,140),(168,116,92),(150,170,205)],
 'hill_near':[(84,160,96),(150,96,64),(176,196,226)],
 'grass':   [(92,178,84),(196,128,56),(232,240,250)],
 'grass_dk':[(58,140,62),(156,92,40),(196,214,238)],
 'path':    [(214,192,150),(206,164,116),(222,232,246)],
 'canopy1': [(46,132,58),(204,92,36),(120,96,84)],
 'canopy2': [(78,170,72),(232,140,44),(150,124,104)],
 'canopy3': [(128,204,96),(246,188,64),(226,236,248)],
 'trunk':   [(104,72,48),(96,62,42),(84,64,54)],
 'wall':    [(244,228,196),(240,214,178),(228,226,232)],
 'roof':    [(188,74,58),(160,66,52),(120,96,104)],
 'sun':     [(255,226,120),(255,176,92),(238,242,252)],
 'cloud':   [(255,255,255),(252,220,196),(214,226,242)],
 'fence':   [(150,112,76),(138,98,66),(128,104,88)],
 'pond':    [(110,190,226),(232,160,110),(200,224,246)],
}
def weights(s):
    s %= 3.0
    w = [max(0.0, 1-abs(s-i)) for i in range(3)]
    w[0] += max(0.0, s-2.0)          # winter -> summer wrap
    tot = sum(w); w=[x/tot for x in w]
    w=[x*x*(3-2*x) for x in w]; tot=sum(w); return [x/tot for x in w]
def col(name, w):
    c = PAL[name]
    return tuple(int(sum(c[i][k]*w[i] for i in range(3))) for k in range(3))
def mix(a, b, f): return tuple(int(a[k]+(b[k]-a[k])*f) for k in range(3))
def shade(c, f): return tuple(max(0, min(255, int(v*f))) for v in c)

# deterministic detail points
BLOBS = []
for _ in range(260):
    a = rng.uniform(0, 6.283); r = math.sqrt(rng.random())
    BLOBS.append((52+math.cos(a)*r*42, 110+math.sin(a)*r*38, rng.uniform(4,10), rng.random()))
GRASS = [(rng.uniform(0,W), rng.uniform(196,H), rng.random()) for _ in range(1200)]
STARS = [(rng.uniform(0,W), rng.uniform(0,150), rng.uniform(0,6.28)) for _ in range(110)]
PARTS = [(rng.uniform(0,W), rng.uniform(0,H), rng.uniform(.5,1.4), rng.uniform(0,6.28)) for _ in range(240)]
CLOUDS = [(rng.uniform(-30,W), rng.uniform(14,86), rng.uniform(.7,1.5)) for _ in range(7)]
FLOWERS = [(rng.uniform(2,W-2), rng.uniform(210,H-4), rng.random()) for _ in range(160)]

def poly(d, pts, fill): d.polygon(pts, fill=fill)
def ell(d, cx, cy, rx, ry, fill): d.ellipse([cx-rx, cy-ry, cx+rx, cy+ry], fill=fill)

def render(t):
    """t seconds; returns 720x1280 PIL image."""
    s = (t % CYCLE) / CYCLE * 3.0
    w = weights(s)
    img = Image.new('RGB', (W, H))
    d = ImageDraw.Draw(img, 'RGBA')
    # sky gradient (banded = pixel look)
    top, mid, bot = col('sky_top',w), col('sky_mid',w), col('sky_bot',w)
    for y in range(0, 205, 2):
        f = y/205
        c = mix(top, mid, f*2) if f < .5 else mix(mid, bot, (f-.5)*2)
        d.rectangle([0, y, W, y+1], fill=c)
    # stars (winter)
    if w[2] > .05:
        for x, y, ph in STARS:
            a = int(200*w[2]*(0.5+0.5*math.sin(t*2+ph)))
            if a > 30: d.point((x, y), fill=(255,255,255,a))
    # sun / moon
    sx, sy = 138, 52 + 26*w[1] + 6*w[2]
    sun = col('sun', w)
    for r, a in [(26,36),(19,60),(14,255)]:
        ell(d, sx, sy, r, r, sun+(a,) if a < 255 else sun)
    if w[2] > .3:  # moon craters
        for dx, dy, r in [(-4,-3,3),(5,4,2),(2,-6,2)]:
            ell(d, sx+dx, sy+dy, r, r, shade(sun,.86))
    # clouds drifting
    cc = col('cloud', w)
    for i, (cx, cy, sc) in enumerate(CLOUDS):
        x = (cx + t*(1.6+i*.35)) % (W+70) - 35
        for dx, dy, rx, ry in [(0,0,17,6),(-11,2,11,5),(11,2,12,5),(2,-4,11,6)]:
            ell(d, x+dx*sc, cy+dy*sc, rx*sc, ry*sc, cc+(215,))
        ell(d, x, cy+4*sc, 16*sc, 4*sc, shade(cc,.9)+(160,))
    # birds (summer/autumn)
    if w[2] < .6:
        for i in range(7):
            bx = (t*7 + i*26) % (W+40) - 20; by = 44 + i*9 + math.sin(t*2+i)*2
            flap = math.sin(t*7+i*2)*2.2
            d.line([bx-4, by-flap, bx, by], fill=(40,44,60), width=1)
            d.line([bx, by, bx+4, by-flap], fill=(40,44,60), width=1)
    # distant hills + pine silhouettes
    hf, hn = col('hill_far',w), col('hill_near',w)
    poly(d, [(x, 178-14*math.sin(x*.035+1)-8*math.sin(x*.011)) for x in range(0,W+1,6)]+[(W,215),(0,215)], hf)
    for px in range(4, W, 13):
        py = 184-14*math.sin(px*.035+1)-8*math.sin(px*.011)
        hh = 13+((px*7) % 9)
        pine = shade(hf, .72)
        poly(d, [(px,py-hh),(px-4,py),(px+4,py)], pine)
        if w[2] > .2: poly(d, [(px,py-hh),(px-2,py-hh+5),(px+2,py-hh+5)], (240,246,252))
    poly(d, [(x, 202-9*math.sin(x*.028+3)) for x in range(0,W+1,6)]+[(W,H),(0,H)], hn)
    # ground
    gr, gd = col('grass',w), col('grass_dk',w)
    d.rectangle([0, 208, W, H], fill=gr)
    for x, y, r in GRASS:
        if r < w[2]*.75: continue
        c = gd if r < .6 else shade(gr, 1.12)
        d.line([x, y, x+ (1 if r>.5 else -1), y-2-2*r], fill=c)
    if w[2] > .1:  # snow sparkle
        for x, y, r in GRASS[::7]:
            if r < w[2]: d.point((x, y), fill=(255,255,255))
    # flowers summer / fallen leaves autumn
    for x, y, r in FLOWERS:
        if r < w[0]*.9:
            d.point((x,y), fill=[(255,120,160),(255,220,90),(255,255,255)][int(r*10)%3])
        elif r < w[0]*.9 + w[1]*.8:
            d.rectangle([x,y,x+1,y], fill=[(220,110,40),(240,170,60)][int(r*10)%2])
    # pond bottom-right with sky reflection shimmer
    pond = col('pond', w)
    ell(d, 146, 296, 36, 15, pond)
    for i in range(14):
        yy = 286+i*2.4; ln = 8+10*math.sin(i*2.1+t*1.5)**2
        d.line([146-ln, yy, 146+ln, yy], fill=shade(pond,1.18), width=1)
    # winding path from house to bottom
    path = col('path', w)
    poly(d, [(104,238),(118,238),(128,320),(92,320)], path)
    for i in range(7):
        yy = 244+i*11; xx = 111+math.sin(i*1.7)*4
        ell(d, xx, yy, 5+i*.7, 2.2, shade(path,.88))
    # fence across mid-ground
    fc = col('fence', w)
    for fx in range(2, W, 14):
        if 96 < fx < 126: continue
        fy = 226 - fx*.02
        d.rectangle([fx, fy-9, fx+2, fy+3], fill=fc)
        if w[2] > .2: d.rectangle([fx, fy-10, fx+2, fy-9], fill=(242,247,252))
    d.line([0,220,96,218], fill=fc, width=2); d.line([126,218,W,215], fill=fc, width=2)
    d.line([0,226,96,224], fill=shade(fc,.9), width=2); d.line([126,224,W,221], fill=shade(fc,.9), width=2)
    # ---- house (right) ----
    wall, roof = col('wall',w), col('roof',w)
    d.rectangle([112,196,158,240], fill=wall)
    for yy in range(200, 240, 6): d.line([112,yy,158,yy], fill=shade(wall,.93))
    poly(d, [(106,198),(135,172),(164,198)], roof)
    for i in range(5):  # roof tile rows
        yy = 178+i*4.4; inset = 7+i*4.6
        d.line([135-inset, yy, 135+inset, yy], fill=shade(roof,.85), width=1)
    if w[2] > .05:  # snow on roof
        poly(d, [(106,198),(135,172),(164,198),(158,198),(135,178),(112,198)],
             mix(roof,(245,248,253),w[2]))
    d.rectangle([148,176,156,190], fill=shade(wall,.8))       # chimney
    if w[1]+w[2] > .3:                                        # smoke curls
        for i in range(5):
            ph = (t*.35+i*.2) % 1
            ell(d, 152+math.sin(ph*6+t)*3*ph, 172-ph*26, 2+ph*4, 2+ph*3,
                (235,235,240,int(120*(1-ph)*(w[1]+w[2]))))
    glow = int(120+135*(w[1]*.6+w[2]))                        # window glow
    d.rectangle([118,206,130,220], fill=(255,196,92) if glow>170 else (150,190,220))
    d.line([124,206,124,220], fill=shade(wall,.7)); d.line([118,213,130,213], fill=shade(wall,.7))
    d.rectangle([138,212,148,240], fill=shade(roof,.75))      # door
    d.point((146,227), fill=(255,220,120))
    for r,a in [(26,26),(17,44),(10,60)]:
        ell(d,124,213,r,r,(255,190,90,int(a*(0.35+w[1]*0.4+w[2]*0.65))))
    d.rectangle([118,206,130,220], fill=(255,205,105))
    d.line([124,206,124,220], fill=shade(wall,.7)); d.line([118,213,130,213], fill=shade(wall,.7))
    ell(d, 135, 242, 30, 4, shade(gr,.82))                    # house shadow
    # ---- big tree (left) ----
    trunk = col('trunk', w)
    sway = math.sin(t*.8)*1.2
    poly(d, [(46,244),(58,244),(54,168),(50,168)], trunk)
    for yy in range(176, 244, 7): d.line([48,yy,56,yy-3], fill=shade(trunk,.82))
    branches = [(52,172,30,138),(52,168,52,128),(52,170,76,140),(52,180,24,162),(52,178,82,164)]
    for x1,y1,x2,y2 in branches:
        d.line([x1,y1,x2+sway,y2], fill=trunk, width=3)
        d.line([x2+sway,y2,x2+sway+(x2-52)*.4,y2-12], fill=trunk, width=2)
    c1,c2,c3 = col('canopy1',w), col('canopy2',w), col('canopy3',w)
    canopy_scale = 1 - .5*w[2]
    pos_scale = 1 - .12*w[2]
    for bx, by, br, r in BLOBS:
        if r > canopy_scale + .18: continue
        ccx = 52+(bx-52)*pos_scale + sway*(1-abs(by-110)/70)
        ccy = 110+(by-110)*pos_scale
        base = c1 if r < .38 else (c2 if r < .75 else c3)
        if by < 96: base = shade(base, 1.1)
        if by > 126: base = shade(base, .82)
        ell(d, ccx, ccy, br*canopy_scale+1.5, (br*.82)*canopy_scale+1.5, base)
    if w[2] > .15:  # snow caps on canopy
        for bx, by, br, r in BLOBS[::3]:
            if by < 104 and r < w[2]*.7:
                ell(d, 52+(bx-52)*pos_scale, 110+(by-110)*pos_scale-2, br*.6, 2.2, (244,248,253))
    # leaf pile autumn / shadow
    ell(d, 52, 246, 34, 5, shade(gr,.8))
    if w[1] > .1:
        for x, y, r in FLOWERS[::2]:
            if r < w[1]: d.point((20+x*.35, 242+y*.06), fill=(224,120,44))
    # ---- falling particles per season ----
    for x, y, sp, ph in PARTS:
        yy = (y + t*13*sp) % H
        xx = (x + math.sin(t*1.6+ph)*5 + t*2) % W
        if w[1] > .08 and ph < w[1]*6.28:      # autumn leaves
            lc = [(232,120,40),(246,176,60),(204,80,36)][int(ph*3)%3]
            d.rectangle([int(xx),int(yy),int(xx)+1,int(yy)+1], fill=lc)
        if w[2] > .08 and ph > 6.28-w[2]*6.28: # snow
            sz = 1 if sp < 1 else 2
            d.rectangle([int(xx),int(yy),int(xx)+sz-1,int(yy)+sz-1], fill=(255,255,255))
        if w[0] > .3 and yy > 190 and ph < 2:  # summer fireflies/pollen
            a = int(160*w[0]*(0.5+0.5*math.sin(t*3+ph*4)))
            if a > 40: d.point((xx,yy), fill=(255,240,150,a))
    # warm vignette
    vig = Image.new('L', (W,H), 0); vd = ImageDraw.Draw(vig)
    vd.ellipse([-70,-90,W+70,H+70], fill=255)
    dark = Image.new('RGB', (W,H), (18,16,34))
    img = Image.composite(img, Image.blend(img, dark, .45), vig)
    zoom=1.0+0.07*(0.5+0.5*math.sin(t*0.35))
    cw,ch=int(W/zoom),int(H/zoom)
    cx=int((W-cw)/2+math.sin(t*0.22)*4); cy=int((H-ch)/2+math.cos(t*0.18)*3)
    cx=max(0,min(W-cw,cx)); cy=max(0,min(H-ch,cy))
    return img.crop((cx,cy,cx+cw,cy+ch)).resize((720,1280), Image.NEAREST)

def main():
    import tkinter as tk
    from PIL import ImageTk
    root = tk.Tk(); root.title('Seasons - pixel art')
    sh = root.winfo_screenheight(); wh = int(sh*.9); ww = int(wh*9/16)
    root.geometry(f'{ww}x{wh}+{(root.winfo_screenwidth()-ww)//2}+{(sh-wh)//2}')
    root.configure(bg='black')
    label = tk.Label(root, bg='black'); label.pack(expand=True)
    state = {'start': time.time()+3, 'fs': False}
    def key(e):
        if e.keysym == 'Escape': root.destroy()
        elif e.keysym.lower() == 'r': state['start'] = time.time()+1
        elif e.keysym.lower() == 'f':
            state['fs'] = not state['fs']; root.attributes('-fullscreen', state['fs'])
    root.bind('<Key>', key)
    def tick():
        t = time.time()-state['start']
        if t < 0:
            frame = Image.new('RGB', (720,1280), (0,0,0))
        else:
            frame = render(t)
        w_, h_ = root.winfo_width(), root.winfo_height()
        sc = min(w_/720, h_/1280)
        frame = frame.resize((max(1,int(720*sc)), max(1,int(1280*sc))), Image.NEAREST)
        photo = ImageTk.PhotoImage(frame)
        label.configure(image=photo); label.image = photo
        root.after(33, tick)
    tick(); root.mainloop()

if __name__ == '__main__':
    main()
