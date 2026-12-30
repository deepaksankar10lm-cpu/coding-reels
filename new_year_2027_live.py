"""
Happy New Year 2027 - fireworks animation
Run:  python new_year_2027_live.py
No installs needed (tkinter only, works on Python 3.15).
Keys: F = fullscreen, R = replay, ESC = close.
Animation starts on its own after 3 seconds.
"""
import math
import random
import time
import tkinter as tk

TEXT_LINES = ["HAPPY", "NEW YEAR", "2027"]
COLORS = ["#ffd76a", "#ff6eaa", "#6edcff", "#96ffaa", "#ffa05a", "#c48cff"]

# 5x7 pixel font for the letters we need
GLYPHS = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "W": ["10001", "10001", "10001", "10101", "10101", "11011", "10001"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "2": ["01110", "10001", "00001", "00010", "00100", "01000", "11111"],
    "0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"],
    "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    "3": ["11110", "00001", "00001", "01110", "00001", "00001", "11110"],
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    " ": ["00000"] * 7,
}

W, H = 720, 900  # design size, scaled to the window


def text_points(lines, cx, top, cell, density=3):
    """Return spark target points that spell the lines."""
    pts = []
    y = top
    for line in lines:
        width = len(line) * 6 * cell - cell
        x = cx - width / 2
        for ch in line:
            glyph = GLYPHS[ch]
            for r, row in enumerate(glyph):
                for c, bit in enumerate(row):
                    if bit == "1":
                        for _ in range(density):
                            pts.append((x + c * cell + random.uniform(0, cell),
                                        y + r * cell + random.uniform(0, cell)))
            x += 6 * cell
        y += 9 * cell
    return pts


class NewYear:
    def __init__(self, root):
        self.root = root
        root.title("Happy New Year 2027")
        sh = root.winfo_screenheight()
        self.scale = (sh * 0.9) / H
        w, h = int(W * self.scale), int(H * self.scale)
        x = (root.winfo_screenwidth() - w) // 2
        root.geometry(f"{w}x{h}+{x}+10")
        self.canvas = tk.Canvas(root, bg="#04061a", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)
        root.bind("<f>", self.toggle_full)
        root.bind("<F>", self.toggle_full)
        root.bind("<r>", lambda e: self.start())
        root.bind("<R>", lambda e: self.start())
        root.bind("<Escape>", lambda e: root.destroy())
        random.seed(2027)
        self.stars = [(random.uniform(0, W), random.uniform(0, 620),
                       random.uniform(1, 2.6)) for _ in range(220)]
        self.buildings = []
        bx = -10
        while bx < W:
            bw, bh = random.randint(46, 86), random.randint(90, 210)
            wins = [(bx + wx, 782 - bh + wy)
                    for wy in range(14, bh - 12, 18)
                    for wx in range(8, bw - 10, 15) if random.random() < 0.42]
            self.buildings.append((bx, bw, bh, wins))
            bx += bw + random.randint(2, 10)
        self.targets = text_points(TEXT_LINES, 360, 120, 13)
        self.parts = []
        for tx, ty in self.targets:
            ang, rad = random.uniform(0, 6.28), random.uniform(10, 150)
            self.parts.append([360 + math.cos(ang) * rad,
                               285 + math.sin(ang) * rad * 0.8,
                               tx, ty, random.uniform(0, 0.55)])
        self.bursts = [(5.2, 360, 285, "#ffd76a", 300),
                       (7.8, 120, 210, "#ff6eaa", 210),
                       (9.0, 605, 190, "#6edcff", 210),
                       (10.2, 150, 380, "#96ffaa", 185),
                       (11.2, 580, 360, "#ffa05a", 185),
                       (12.15, 360, 150, "#c48cff", 175)]
        self.fall = [(random.uniform(0, W), random.uniform(-80, 700),
                      random.uniform(45, 110)) for _ in range(220)]
        self.t0 = None
        self.canvas.create_text(w / 2, h / 2, text="Starting...",
                                fill="#8a94b8", font=("Arial", 20))
        root.after(3000, self.start)  # auto-start, no key press needed

    def toggle_full(self, _event=None):
        self.root.attributes("-fullscreen",
                             not self.root.attributes("-fullscreen"))

    def start(self):
        self.t0 = time.time()
        self.tick()

    def draw_city(self, c, s, t):
        # rich night-sky gradient: deep blue -> purple -> teal horizon
        bands = ["#030520", "#070b38", "#10104e", "#1d1660", "#2a1a6e",
                 "#123a66", "#0a2a52"]
        for i, col in enumerate(bands):
            c.create_rectangle(0, i * 118 * s, W * s, (i + 1) * 118 * s,
                               fill=col, outline="")
        for k in range(3):  # soft aurora ribbons
            pts = []
            for x in range(-20, 741, 40):
                pts += [x * s, (118 + k * 46 + 30 * math.sin(x / 150 + k)) * s]
            c.create_line(pts, fill="#0a4a52", width=max(2, int(9 * s)),
                          smooth=True)
        for r, col in [(118, "#141a44"), (86, "#1c2454"), (60, "#2a3066")]:
            c.create_oval((630 - r) * s, (86 - r) * s, (630 + r) * s,
                          (86 + r) * s, fill=col, outline="")  # moon glow halo
        for i, (x, y, r) in enumerate(self.stars):
            if math.sin(t * 2.4 + i) > -0.4:
                c.create_oval((x - r) * s, (y - r) * s, (x + r) * s,
                              (y + r) * s, fill="#fff8dc", outline="")
        c.create_oval(596 * s, 52 * s, 664 * s, 120 * s,
                      fill="#f5f0cd", outline="")
        c.create_oval(578 * s, 44 * s, 646 * s, 112 * s,
                      fill="#0a0e3a", outline="")
        # layered snow mountains behind the town
        far=[(-30,560),(70,430),(150,520),(245,385),(340,515),(435,405),(530,525),(625,420),(750,545)]
        mid=[(-40,640),(95,500),(205,610),(320,475),(450,615),(565,505),(680,620),(760,540)]
        near=[(-30,720),(120,625),(270,705),(420,620),(570,710),(750,640)]
        for peaks, base, col, snow in [
                (far,790,"#34447a","#e8f0ff"), (mid,800,"#1e2a58","#cddffa"),
                (near,815,"#0d1636",None)]:
            pts=[]
            for x,y in [(-20,base)]+peaks+[(740,base)]:
                pts += [x*s, y*s]
            c.create_polygon(pts, fill=col, outline="")
            for i in range(1, len(peaks) - 1):  # blue/purple facet shading
                x, y = peaks[i]
                xr, yr = peaks[i + 1]
                facet = []
                for px, py in [(x, y), (xr, yr), ((x + xr) / 2, base)]:
                    facet += [px * s, py * s]
                c.create_polygon(facet, fill="#141c48", outline="")
            c.create_line([v * s for xy in peaks for v in xy],
                          fill="#96b0e6", width=2)  # ridge highlight
            if snow:
                for x,y in peaks[1:-1]:
                    cap=[]
                    for px,py in [(x-52,y+48),(x,y),(x+52,y+48),(x+22,y+34),
                                  (x+6,y+46),(x-14,y+32),(x-30,y+44)]:
                        cap += [px*s, py*s]
                    c.create_polygon(cap, fill=snow, outline="")
        for bx, bw, bh, wins in self.buildings:
            c.create_rectangle(bx * s, (782 - bh) * s, (bx + bw) * s,
                               782 * s, fill="#070a22", outline="")
            for wx, wy in wins:
                warm = "#ffcd6e" if math.sin(t * 1.8 + wx) > -0.6 else "#c98a3e"
                c.create_rectangle(wx * s, wy * s, (wx + 6) * s,
                                   (wy + 8) * s, fill=warm, outline="")
        tx = 512  # clock tower
        c.create_rectangle(tx * s, 470 * s, (tx + 72) * s, 782 * s,
                           fill="#090c28", outline="")
        c.create_polygon((tx - 8) * s, 470 * s, (tx + 36) * s, 392 * s,
                         (tx + 80) * s, 470 * s, fill="#101640", outline="")
        c.create_oval((tx + 14) * s, 492 * s, (tx + 58) * s, 536 * s,
                      fill="#faf0cd", outline="#ffbe50", width=3)
        c.create_line((tx + 36) * s, 514 * s, (tx + 36) * s, 499 * s,
                      fill="#141428", width=3)
        c.create_line((tx + 36) * s, 514 * s, (tx + 47) * s, 519 * s,
                      fill="#141428", width=3)
        c.create_rectangle(0, 782 * s, W * s, H * s, fill="#050c2a",
                           outline="")
        refl = ["#ffcd6e", "#8cc8ff", "#ff96be", "#aaFFc8"]
        for i in range(85):  # colorful shimmering lake reflection
            x = (i * 61 + t * (14 + (i % 5) * 4)) % (W + 40) - 20
            y = 790 + (i * 29) % 102
            c.create_line(x * s, y * s, (x + 14 + (i % 4) * 7) * s, y * s,
                          fill=refl[i % 4], width=2)
        for k in range(22):  # moon reflection column
            y = 788 + k * 5
            x = 628 + math.sin(t * 2.4 + k) * 10
            c.create_line((x - 16) * s, y * s, (x + 16) * s, y * s,
                          fill="#fcf0c8", width=2)

    def burst(self, c, s, t, t0, cx, cy, color, speed):
        dt = t - t0
        if dt < 0 or dt > 1.9:
            return
        for i in range(150):
            ang = 2 * math.pi * i / 150
            sp = speed * (0.55 + 0.45 * ((i * 37) % 10) / 10)
            x = cx + math.cos(ang) * sp * dt
            y = cy + math.sin(ang) * sp * dt + 95 * dt * dt
            px = cx + math.cos(ang) * sp * max(0, dt - 0.09)
            py = cy + math.sin(ang) * sp * max(0, dt - 0.09) \
                + 95 * max(0, dt - 0.09) ** 2
            c.create_line(px * s, py * s, x * s, y * s, fill=color, width=2)

    def tick(self):
        if self.t0 is None:
            return
        t = time.time() - self.t0
        c = self.canvas
        c.delete("all")
        s = min(c.winfo_width() / W, c.winfo_height() / H)
        self.draw_city(c, s, t)
        if t < 3:  # countdown 3, 2, 1 - big bold gold digit, no ring
            n = "321"[int(t)]
            c.create_text(360 * s, 330 * s, text=n, fill="#ffc440",
                          font=("Arial Black", max(10, int(330 * s))))
            for x, y in text_points([n], 360, 150, 52, density=22):
                r = 4.5 * s
                c.create_oval(x * s - r, y * s - r, x * s + r, y * s + r,
                              fill="#ffe296", outline="")
        elif t < 3.8:  # rocket launch
            p = (t - 3) / 0.8
            ry = 760 - (760 - 285) * p ** 1.4
            for k in range(24):
                yy = ry + k * 7
                c.create_oval((360 - 3) * s, yy * s, (360 + 3) * s,
                              (yy + 5) * s, fill="#ffbe5a", outline="")
            c.create_oval(354 * s, (ry - 7) * s, 366 * s, (ry + 7) * s,
                          fill="#fffcf0", outline="")
        else:  # burst, spark text forms, side bursts, golden rain
            ft = t - 3.8
            for sx, sy, tx, ty, delay in self.parts:
                lp = max(0.0, min(1.0, (ft - delay) / 1.55))
                if lp <= 0:
                    continue
                e = 1 - (1 - lp) ** 3
                x = sx + (tx - sx) * e
                y = sy + (ty - sy) * e - math.sin(lp * math.pi) * 26
                r = 2.6 * s
                sweep = ((t * 0.55) % 1.6 - 0.3) * W  # golden shine sweep
                col = "#ffffff" if abs(x - sweep) < 90 else "#ffdc82"
                c.create_oval(x * s - r, y * s - r, x * s + r, y * s + r,
                              fill=col, outline="")
            for t0, cx, cy, color, speed in self.bursts:
                self.burst(c, s, t, t0 - 1.4, cx, cy, color, speed)
            if t > 9.4:  # finale falling golden sparks
                for x, y0, sp in self.fall:
                    y = (y0 + sp * (t - 9.4)) % 760
                    c.create_line(x * s, (y - 9) * s, x * s, y * s,
                                  fill="#ffd678", width=2)
        if t < 14:
            self.root.after(33, self.tick)


if __name__ == "__main__":
    root = tk.Tk()
    NewYear(root)
    root.mainloop()
