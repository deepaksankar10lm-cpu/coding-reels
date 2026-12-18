"""
ENVELOPE  ->  ROSE   (made of characters)

Install once:   python -m pip install pygame-ce
Run:            press the play button in VS Code, or:  python rose_reveal.py

Controls
  Left click on the envelope : characters snap apart and become the rose
  Left click on the rose     : the rose snaps and settles back
  Right click or SPACE       : rose turns back into the envelope
  ESC                        : quit
"""
import base64
import math
import random
import zlib

import pygame

COLS, ROWS, CELL = 84, 126, 6
W, H = COLS * CELL, ROWS * CELL
FPS = 30

ROSE_DATA = """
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
W3FBjTB0UWcrWtTUQU4HkgZtEyXSSiqpBTZTTnMZh9TqnK88KQJWREuWki0DzdUe113cum/LgRNz2/bvGFg92NDRkK5Px3K+HRiS
xS+fuOnTe7ccPDu3cf9Uy0hD53ilabBY15lMld1o0aie18WrhzaaR/QwNl3kx7lEUanr8ZvG8q1DdUlf8HTGkKH1fzVlWRf8XDjd
EKtrSoxNDew8vHfHod3rtk0NTg61DXbmK7lwylJdcbmAU6mZOTSz8+TuTQc3DU73D2/sbx2pbxspZ5ujQYG6bjOUlqw4Z6dYM8B+
ik2WJNr7Us2h2s5o23ipa12z7T02t47zWKVNjzasx65Pj8heQusYqO+e6OgY6egZ6+0d7+sd6yt3lP1UWDWW7fC2ta9l9ujs/jOH
Nu7fNDk7PrC+u2OssdSVpKSnKyG/oIWzSjhVPbvz42ymQUs3m6kmO9lolboTdd3J5lXFzjVNTux77NWaNVwxWY5lm1PJ2qBKvUrq
ila+Es80JhLFIFEIsrUpLxpSNHEZC3zVmtHzVxcOnTu6+9S+zQc3rd62anBDZ2UgX9tOP7nv1ap+reqmBTvKJPNS52hqaGNHqSed
a/WDokGBFzpi+fZosStheOKPsVshJdOcaR5sLndUb0z7ButaK+setBeETr1y5vCF49uP7TiycHRq74bBDT2V/vpKfylTiSbqQ5Gs
5iQFw2fK3dGWkWys3li9bXB4uruhN1NoiybKTqbFy7XF6rozVuRx3kYiVex2RM23portWS9RvXXlLfk0O2SGPHeFYB/fMnH+2kuv
vHXl+MLJEwunuse7im25bCVZ6sxnKn66MRzOyLGCNj7TO7i5p3OyQpO/eojdX9s5XqbYoyUr2+onGkK55qisk6VDCeL57CPshba0
m1A1nbgq40eVZH2s2FYotdfnGnN22Fxe4OGYfWzh5OUbr9GcpzZ79tCOwfWDa2dXtwxXeiZbsk1eNK81dMaGpjrmzuyf2re+Y7zJ
SUqhjJJvjTcN1uXb4qnGSKzkhKsn2I/1TXe5IMYt5byabowqFmtrJJlQEiW3rr3QMtBS396QLKXcmKuay1npW/bPnLv64vEXT+49
se/l1y9t2L1haGqwfbSl2JFLNvhuQit1Znad2jWxfWx6z7p1u9aUurPhjGpGhSCvpxoite2pQls8XnLdjPLoSOf7m27ftfWq+oXD
YrESKbTEk6VoNB94WT+S9iLJiO0vG/Xdw51nLl+48OrCxeuXTlw8dXB+rmWoeWj9AJ2si+25SNoYXt976OyB4U3DG3atGZnu3zY3
QwdbJylrHufnjWyTbyUkanvoboQzP/k/eYyfzp7RQijXFK+jhZ+yY1m/1FIqNBbiuZgdtRVzeR5FGJsaXbh2ad+JA6+8eXXj7i29
E71NvZVSR12+Je1n7cmZieMLxy7fenXN85NDU71tI409k53JskdnWCsmh7O6X2vpAa/5jOGzT5whazJS5eo7hoRinpApx+o7iw0d
pSAXcWJmJOom8/FEIWFG9GXBTh370fMnTi7M04TfemD72KbVG3ZMz+zb1r+uP11JrNu+9sqta3TKPn3p7NSe6e7xlnJPbetwo5tW
5RBrJ7Rkg2fGxUjWsGOiqD85y2gy1paw+yqJO0yqziu05BOFeKYhE05GRI0PBXYo6ggqJ+nLYGlMV91xZNf8K2dn9s/SaXrX0b3b
53b2jPUl6+IT06Ov3b7+0uuXB9cNH5ifm5gZLbSmU+VoquzT3KYDXbocjZcioYxq+D9rvyn11WxXsKfjWMKpa62raypm6jN+2lct
mUKWl5ZiLIPc2RFj59E9h+aPnLw4v+/EwfU7pkemxio9TV2jXVduXr184+qpl+Z7Vw/Mzm3vneytbc11jra5SdVJKuG0mW4IKO+x
2l9q07pS5d3iYG1QnUmdiOX4luvbZkiTDVE2llPhHU+b2j1F6d5C83zNUNtwZ31HQ/eqnoXrr1y+8erpl88eOXeMuu7xLeOD6wbb
h1sylZjuC9GCGxRCVP+tmCL94tGK9t0o56g/5Ia0dIwvaby0rM/Qhjytb23PyPTYqunxqZ2bJrZMdq3qvvrWa/OXzl98/dKRcy9s
2r118+6Zxu5SuhQfWjdQaM0agZwpx6lxlfR/foRo67902iYv9/PDsWKYcjq5bV33xEBTX8uZS+dfun754JljR188sXnv1oktawfW
DIRSZqacbB1sdhOmHddtX/mfjsPaiv4+SKLkNfdXatuKDV3l/afm5q9cOHNlYc/JuS0Htk9uXUsVgGIvtuRT9YlQwhL/xeMUXV3R
33pzAqW2vTC4fmTj3q0U+P75uZ3H923ZNzu9a3P7SHupo1RsrdVDiu4q/8YvV1fwzfeq1QyMwfUDYzNrjl88M3Po+Q27NvWvG+4e
7aaQE4Uohfzvof5O61b0Nz2dkF4ZqExuX9c91tPc15IvZ6NZn3Zezfp/akCsinkNays75zVLLvfWhdPOf3ae4lVGUFl1ZWPXbUHR
f4P/SfizeBbP4lksY9BxlU7uvyVEgsr9htiRnLBJZ226bN9SbfnR0Yqk/vuUiSt7f1RTNsOG49lu4IRjITfu2oFlRgw9pGmuqjmy
Xr2qovYvHzEpurBic0PWBd3VnMCOJMKhmEtf0GV55qNlhHWKXXUU0RAkUxT/9TuG0kqtccWUKJuUXzfqeMmIn/LC8XA4HqI/UtSU
dCOkP0p7UefFf+tcUdbFZTmQ/EWN4hVHocw+IpoyTvHSRbFHEpFHCUDpVixJteR/Q58fndM+rveVRL1IgVuyETEoRprqFKyXrDLu
BI7lWaFYiC4zYlZTXReqpP+LH15VOOtH85GyknjXbIXKWigajsQ9PxUN0gGFv5TtYdu39ZBuhA26ZMr4v/WxLUfVTeVXBvV/APPv
9cg=
"""

ENV_DATA = """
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
"""

RAMP = ".:-=+*#%@"


def load(data):
    raw = zlib.decompress(base64.b64decode("".join(data.split())))
    cells = []
    for r in range(ROWS):
        for c in range(COLS):
            i = (r * COLS + c) * 3
            R, G, B = raw[i], raw[i + 1], raw[i + 2]
            if R or G or B:
                cells.append((c * CELL + CELL / 2, r * CELL + CELL / 2, (R, G, B)))
    return cells


def lum(cell):
    c = cell[2]
    return 0.299 * c[0] + 0.587 * c[1] + 0.114 * c[2]


rose_cells = load(ROSE_DATA)
env_cells = load(ENV_DATA)

# make both pictures use the same number of characters
N = max(len(rose_cells), len(env_cells))
while len(rose_cells) < N:
    x, y, c = random.choice(rose_cells)
    rose_cells.append((x + random.uniform(-2, 2), y + random.uniform(-2, 2), c))
while len(env_cells) < N:
    x, y, c = random.choice(env_cells)
    env_cells.append((x + random.uniform(-2, 2), y + random.uniform(-2, 2), c))

# bright characters of the envelope fly to bright places of the rose
rose_cells.sort(key=lambda c: lum(c) + random.uniform(0, 10))
env_cells.sort(key=lambda c: lum(c) + random.uniform(0, 10))


class P:
    __slots__ = ("x", "y", "vx", "vy", "ex", "ey", "ec", "rx", "ry", "rc",
                 "ph", "sp", "mix", "wait", "jit")

    def __init__(self, e, r):
        self.ex, self.ey, self.ec = e
        self.rx, self.ry, self.rc = r
        self.x, self.y = self.ex, self.ey
        self.vx = self.vy = 0.0
        self.ph = random.uniform(0, math.tau)
        self.sp = random.uniform(0.9, 2.3)
        self.mix = 0.0
        self.wait = 0.0
        self.jit = random.choice((-1, 0, 0, 0, 1))


parts = [P(e, r) for e, r in zip(env_cells, rose_cells)]

pygame.init()
flags = pygame.SCALED | pygame.RESIZABLE
screen = pygame.display.set_mode((W, H), flags)
pygame.display.set_caption("Click the envelope")
clock = pygame.time.Clock()
font = pygame.font.SysFont("consolas,couriernew,lucidaconsole,monospace", 9, bold=True)
FW, FH = font.size("M")

cache = {}


def glyph(ch, r, g, b):
    key = (ch, r >> 4, g >> 4, b >> 4)
    s = cache.get(key)
    if s is None:
        col = (min(255, (r >> 4 << 4) + 8), min(255, (g >> 4 << 4) + 8), min(255, (b >> 4 << 4) + 8))
        s = font.render(ch, True, col)
        cache[key] = s
    return s


# blue streaks + stars in the background
streaks = [[random.uniform(0, W), random.uniform(0, H), random.uniform(1.0, 3.2),
            "".join(random.choice("-=~>") for _ in range(random.randint(4, 10)))]
           for _ in range(22)]
streak_cache = {}
stars = [(random.randint(0, W), random.randint(0, H)) for _ in range(40)]

mode = "env"      # "env" = envelope, "rose" = rose
swirl = 0.0
t = 0.0


def explode(power=1.0):
    for p in parts:
        a = random.uniform(0, math.tau)
        v = random.uniform(5, 20) * power
        p.vx += math.cos(a) * v
        p.vy += math.sin(a) * v
        p.wait = random.uniform(0.05, 0.7)


def to_rose():
    global mode, swirl
    mode = "rose"
    swirl = 0.02
    explode()
    pygame.display.set_caption("Rose")


def to_envelope():
    global mode, swirl
    mode = "env"
    swirl = 0.02
    explode()
    pygame.display.set_caption("Click the envelope")


def snap(mx, my):
    for p in parts:
        dx, dy = p.x - mx, p.y - my
        d = math.hypot(dx, dy) + 1.0
        f = max(0.0, 1.0 - d / 330.0)
        if f > 0:
            s = f * random.uniform(14, 30)
            p.vx += dx / d * s + random.uniform(-3, 3)
            p.vy += dy / d * s + random.uniform(-3, 3)


print(__doc__)
running = True
while running:
    dt = 1.0 / FPS
    t += dt
    for e in pygame.event.get():
        if e.type == pygame.QUIT:
            running = False
        elif e.type == pygame.KEYDOWN:
            if e.key == pygame.K_ESCAPE:
                running = False
            elif e.key == pygame.K_SPACE and mode == "rose":
                to_envelope()
        elif e.type == pygame.MOUSEBUTTONDOWN:
            if e.button == 1:
                if mode == "env":
                    to_rose()
                else:
                    snap(*e.pos)
            elif e.button == 3 and mode == "rose":
                to_envelope()

    screen.fill((0, 0, 0))

    # background
    for s in streaks:
        s[0] += s[2]
        if s[0] > W + 90:
            s[0] = -90
            s[1] = random.uniform(0, H)
        img = streak_cache.get(s[3])
        if img is None:
            img = font.render(s[3], True, (40, 90, 170))
            streak_cache[s[3]] = img
        screen.blit(img, (s[0], s[1]))
    for (x, y) in stars:
        if random.random() < 0.03:
            screen.set_at((x, y), (200, 200, 255))

    swirl *= 0.975
    tm = 1.0 if mode == "rose" else 0.0
    batch = []
    for p in parts:
        if mode == "rose":
            tx, ty = p.rx, p.ry
        else:
            tx, ty = p.ex, p.ey

        if p.wait > 0:
            p.wait -= dt
            p.vx *= 0.96
            p.vy *= 0.96
        else:
            dx, dy = tx - p.x, ty - p.y
            p.vx += dx * 0.07 - dy * swirl
            p.vy += dy * 0.07 + dx * swirl
            p.vx *= 0.84
            p.vy *= 0.84
            p.mix += (tm - p.mix) * 0.07
        p.x += p.vx
        p.y += p.vy

        m = p.mix
        ec, rc = p.ec, p.rc
        r = ec[0] + (rc[0] - ec[0]) * m
        g = ec[1] + (rc[1] - ec[1]) * m
        b = ec[2] + (rc[2] - ec[2]) * m

        # slow flicker
        f = 0.78 + 0.22 * math.sin(t * p.sp + p.ph)
        if random.random() < 0.004:
            f *= 0.4
        # fast shake while moving
        sp2 = p.vx * p.vx + p.vy * p.vy
        if sp2 > 40:
            f = 1.0

        v = max(r, g, b) / 255.0
        idx = int(v * 8.99) + p.jit
        idx = 0 if idx < 0 else (8 if idx > 8 else idx)
        ch = RAMP[idx]
        surf = glyph(ch, int(r * f), int(g * f), int(b * f))
        batch.append((surf, (p.x - FW / 2, p.y - FH / 2)))

    if hasattr(screen, "fblits"):
        screen.fblits(batch)
    else:
        screen.blits(batch, False)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()