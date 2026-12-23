"""Butter Slide: stand mixer, mixing bowl, whisk, butter, cookies, trays, rolling pin, egg box, flour bag, cutters, small baking things and the piped icing kerb. In table units (about 1 cm)."""
from vh_lib import *
from garden import mix, lay, step, wob, grey, sheet, join, cut_base, align
from gingerbread import col, facet, bx
from toybox import cap, chain, top, extr
RNG = np.random.default_rng(47); U = RNG.uniform; cos, sin = math.cos, math.sin
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 11 lemon peel, 26 egg box pulp, 30 cookie and dough, 31 icing, 35 wood along X)
MAT.update(enamel=((.56, .83, .75), .20, 0, 1, 0), steel=((.80, .82, .85), .24, 1, 0, 0), satin=((.78, .79, .81), .40, 1, 0, 0), alu=((.80, .81, .83), .44, .9, 0, 0), nonstick=((.17, .18, .20), .38, .4, .4, 0), ceram=((.95, .95, .93), .14, 0, 1, 0),
           choc=((.23, .115, .06), .32, 0, .55, 0), chocb=((.27, .135, .07), .17, 0, 1, 0), cream=((.94, .85, .64), .28, 0, .7, 0), butter=((.97, .87, .55), .34, 0, .45, 0), dough=((.90, .77, .52), .80, 0, .05, 30), cookie=((.80, .54, .27), .84, 0, .03, 30),
           pulp=((.72, .68, .61), .96, 0, 0, 26), egg=((.86, .66, .48), .46, 0, .2, 0), kraft=((.93, .89, .80), .9, 0, 0, 0), flour=((.98, .97, .95), .97, 0, 0, 0), redp=((.82, .20, .15), .24, 0, .9, 0), whitep=((.95, .94, .90), .3, 0, .6, 0), sili=((.86, .22, .17), .48, 0, .25, 0),
           wood=((.80, .60, .37), .55, 0, .15, 35), bris=((.92, .84, .62), .9, 0, 0, 0), lemon=((.96, .80, .14), .40, 0, .45, 11), pith=((.97, .95, .82), .7, 0, 0, 0), flesh=((.97, .85, .34), .18, 0, .9, 0), honey=((.88, .52, .07), .07, 0, 1, 0), gold=((.86, .66, .28), .30, .9, .2, 0),
           pink=((.95, .50, .63), .46, 0, .35, 31), case=((1, 1, 1), .85, 0, 0, 1), eshell=((1, 1, 1), .6, 0, .1, 1), blue=((.18, .43, .70), .42, 0, .5, 0), lead=((.12, .12, .13), .5, 0, 0, 0), dark=((.05, .05, .055), .5, 0, .3, 0))


def turned(prof, mat, n, fn, angle=50):      # turned about Y like lathe(), radius times fn(height, radius, angle)
    t = np.linspace(0, TAU, n + 1); return grid_part([np.stack([r * np.sin(t) * fn(h, r, t), np.full(n + 1, h), r * np.cos(t) * fn(h, r, t)], 1) for h, r in prof], mat, angle)


def surface(R, y, mat, h, rings=13, n=48, tint=None):      # round pool of batter, height h(r, angle) over y
    rr = np.linspace(.001, R, rings); t = np.linspace(0, TAU, n + 1); P = [np.stack([r * np.cos(t), y + h(r, t), r * np.sin(t)], 1) for r in rr]; p = sheet(P, mat, None); p.lit = .45
    return p if tint is None else p.tint(tint)


def swirl(R, amp, pitch):      # folds left by a spoon: a spiral that fades out in the middle and climbs the wall
    return lambda r, t: amp * (np.sin(TAU * r / pitch - 2 * t + .8 * np.sin(t * 3 + r * .5)) * min(1, r / 2.5) * min(1, (R - r) / 1.5) + .4 * np.sin(3 * t + r * 1.3)) * (r > .1) + .35 * max(0, r - R + 1) ** 2


def mixer():      # tilt-head stand mixer, 44 high, head towards +Z; the bowl stands at z = 7
    f = Field((-12.4, 12.4), (-.3, 44.4), (-17.6, 17.6), .34); X, Y, Z = f.X, f.Y, f.Z
    base = smax(f.plan(rrect(0, 0, 11, 16, 7)), np.abs(Y - 2.1) - 2.1, 2.2); base = smin(base, smax(f.cyl_y(0, 7, 6.6), np.abs(Y - 3) - 1.5, .5), .8)
    c = smax(f.front([(-15.6, 1), (-5.4, 1), (-4.6, 9), (-5.4, 20), (-6.6, 31), (-15.2, 33), (-16.2, 18)], 2.5), np.abs(X) - 6.4 + .03 * np.abs(Y - 14), 4.5); t = np.clip((Z + 16.5) / 30.3, 0, 1); r = 8.1 * np.maximum(1 - np.abs(2 * t - 1) ** 3.0, 0) ** .42
    hd = (np.sqrt((X / .86) ** 2 + (Y - 35.4) ** 2) - r) * .72; hd = np.where((Z < -16.5) | (Z > 13.8), np.maximum(hd, np.abs(Z + 1.35) - 15.15), hd); d = smin(smin(base, c, 5), hd, 3.2); d = np.maximum(d, -np.maximum(np.maximum(np.abs(Y - 28.9) - .16, -(d + .4)), Z + 4.2))
    out = [solid(f, d, 'enamel', 4600, sym=False, longest=5)]; rz = lambda z: 8.1 * (1 - abs(2 * (z + 16.5) / 30.3 - 1) ** 3.0) ** .42
    out.append(lathe([(-5.6, rz(-5.6) - .3), (-5.5, rz(-5.5) + .14), (-4.6, rz(-4.6) + .16), (-4.5, rz(-4.5) - .3)], 'steel', 44, 'z').moved(np.diag([.86, 1, 1]), (0, 35.4, 0)))
    out += [lathe([(12.9, 0), (12.9, 2.6), (14.6, 2.5), (14.9, 2.2), (14.9, 1.2), (14.6, 1.0), (14.6, 0)], 'steel', 24, 'z', (0, 35.4, 0)), lathe([(25.6, 0), (25.6, 1.5), (26.4, 2.3), (27.4, 2.5), (29.0, 3.3)], 'steel', 24, 'y', (0, 0, 7))]
    out += [rbox((7.7, 31.6, -9), (.5, .7, 3.6), .22, 'steel', M=rot('x', .2)), ball((7.9, 31.9, -7), .72, 'dark', 12, 8)]      # speed lever
    bowl = [(4.7, 0), (4.7, 5.2), (4.9, 5.6), (6.0, 7.4), (8.4, 9.4), (11.4, 10.6), (15, 11.2), (18.2, 11.4), (18.5, 11.75), (18.8, 11.7), (18.85, 11.35), (18.5, 11.1), (15, 10.9), (11.4, 10.3), (8.6, 9.0), (6.4, 7.0), (5.4, 4)]
    b = lathe(bowl, 'steel', 52, 'y', (0, 0, 7)); b.lit = .3; out.append(b); a = .75; u = np.array([cos(a), 0, sin(a)]); out.append(tube([np.array([0, y, 7]) + u * k for k, y in ((10.4, 9.6), (13.2, 9.8), (14.3, 11.4), (14.1, 14.4), (12.8, 16.0), (11.0, 16.1))], .48, 'steel', 8, round_=1.2))
    out.append(surface(10.75, 14.1, 'cream', swirl(10.75, .34, 3.6), tint=lambda x, y, z: mix((.90, .78, .54), (.98, .92, .76), step(13.8, 14.5, y))).moved(t=(0, 0, 7))); return out


def beater():      # flat beater on its shaft, turns about Y
    f = Field((-5.6, 5.6), (6.2, 17.2), (-.6, .6), .09); P = [(0, 6.6, .5), (2.6, 7.0, 1.2), (4.5, 9.2, 2), (4.3, 12.5, 2), (2.4, 16.2, .8), (0, 16.6, .3)]; H = [(0, 7.9, .5), (2.2, 8.2, 1), (3.3, 9.7, 1.5), (3.1, 12.2, 1.5), (1.7, 15.2, .5), (0, 15.3, .2)]
    e = f.look(fillet(mf(P), .5), f.X, f.Y); i = f.look(fillet(mf(H), .5), f.X, f.Y); g = np.maximum(e, -i); bars = np.minimum(np.abs(f.X) - .5, np.abs(f.Y - 10.6 - np.abs(f.X) * .5) - .42); g = np.minimum(g, np.maximum(bars, e)); d = smax(g, np.abs(f.Z) - .36, .3)
    p = solid(f, d, 'whitep', 1100, longest=2).tint(lambda x, y, z: lay(np.tile((.95, .94, .90), (len(x), 1)), (.94, .84, .62), step(15.4, 14.2, y + .4 * np.sin(x * 2)))); return [p, lathe([(15.6, 0), (15.6, .95), (18.4, .95), (18.6, .5), (27, .5), (27, 0)], 'steel', 14, 'y')]


def bowl():      # big ceramic bowl of chocolate batter with a spatula
    P = [(.5, 0), (0, 6.6), (0, 8.4), (.7, 9.3), (3.3, 12.0), (5.4, 13.3), (7.4, 14.2), (7.9, 14.4), (8.4, 14.55), (8.7, 14.65), (11.0, 15.2), (11.1, 15.75), (12.2, 15.85), (12.75, 15.45), (12.6, 14.9), (11.9, 14.6), (8.2, 13.6), (4.4, 11.4), (2.0, 7.5), (1.8, 0)]
    b = lathe(P, 'ceram', 64, 'y'); BLU, WHT = (.56, .75, .89), (.96, .955, .93); b = facet(b, lambda x, y, z: BLU if math.hypot(x, z) > np.interp(y, [0, 3.3, 7.4, 11], [8, 11.75, 13.9, 15.0]) and y < 11.05 and not 7.9 < y < 8.4 else WHT); b.lit = .25
    s = surface(14.05, 9.4, 'chocb', swirl(14.05, .42, 4.4), 18, 60, lambda x, y, z: mix((.20, .095, .05), (.36, .19, .105), step(9.0, 9.9, y))); f = Field((-3.6, 4), (-.7, .7), (-2.5, 2.5), .07)
    d = smax(f.plan([(-3.3, -1.7, .9), (2.2, -2.2, .8), (3.6, -.6, .4), (3.6, .6, .4), (2.2, 2.2, .8), (-3.3, 2.2, .3)]), np.abs(f.Y) - .16 - .05 * np.clip(f.X + 3.3, 0, 7), .2); h = solid(f, d, 'sili', 700, sym=False, longest=.9)
    h.tint(lambda x, y, z: lay(np.tile((.88, .24, .18), (len(x), 1)), (.27, .135, .07), step(.35, -.2, x + .5 * np.sin(z * 2.1) + .3 * np.sin(z * 5)))); g = Field((2.6, 20.2), (-.8, .8), (-1.1, 1.1), .09); d = smax(np.sqrt(((g.Y) / .62) ** 2 + (g.Z / .92) ** 2) * .62 - .62 + .012 * np.abs(g.X - 15), np.abs(g.X - 11.3) - 8.3, .7); d = smax(d, -g.cyl_y(18.2, 0, .42), .15)
    w = solid(g, d, 'whitep', 420, longest=2.5); M = rot('y', -.55) @ rot('z', .42); return [b, s] + [q.moved(M, (4, 10.2, 3)) for q in (h, w)]


def whisk():      # balloon whisk along X, balloon at +X
    out = [lathe([(-11.4, 0), (-11.4, .5), (-11.1, .85), (-10.2, 1.0), (-6, 1.12), (-2.5, 1.3), (-1.2, 1.3), (-.9, 1.12), (.6, 1.05), (1.0, .8), (1.0, 0)], 'satin', 20, 'x'), tube([(-11.2 - 1.3 * (1 - cos(t)), 1.05 * sin(t), 0) for t in np.linspace(0, TAU, 13)[:-1]], .2, 'steel', 6, True)]
    for i in range(6):
        th = i / 6 * PI; P = []
        for t in np.linspace(0, TAU, 25)[1:-1]: x = 13.4 * (1 - cos(t)) / 2; s = 3.7 * sin(t) * math.sqrt((1 - cos(t)) / 2); P.append((x, s * cos(th), s * sin(th)))
        q = tube(P, .15, 'steel', 5, caps=False); q.lit = .4; out.append(q)
    return out


def butter():      # the bare half of the block, a slice cut off, curls on top
    f = Field((-1.4, 11.4), (-.1, 7.4), (-4.7, 4.7), .1); w = .07 * wob(f.X, f.Y, f.Z, .7); d = f.box((3.3, 3.1, 0), (4.5, 3.1, 4.2), .32) + w; d = smax(d, -(np.abs(f.Y - 6.3 - .12 * f.X * .3) - .16 + np.maximum(np.abs(f.Z - 1.2) - 1.7, 0)), .15)
    a = .42; x, y = f.X - 8.5, f.Y; u, v = x * cos(a) - (y) * sin(a) * .6, y * cos(a * .6) + x * sin(a * .4); s = np.maximum(np.maximum(np.abs(u - .45) - .42, np.abs(v - 2.9) - 2.9), np.abs(f.Z - .3) - 4.1) + w; d = np.minimum(d, smax(s, -f.Y, .1))
    out = [solid(f, d, 'butter', 1200, sym=False, longest=2.4).tint(lambda x, y, z: mix((.95, .80, .42), (.99, .92, .66), .5 + .5 * wob(x, y, z, .6)))]
    for x, z, k, n in ((1.4, -1.8, .4, 1.6), (4.2, 1.0, 1.9, 1.3), (6.2, -2.0, 3.0, 1.5)):
        P = [(x + (.35 + .16 * t) * cos(t + k) + .10 * t * cos(k), 6.65 + .55 + (.35 + .1 * t) * sin(t + k) * .8, z + .16 * t) for t in np.linspace(0, TAU * n, 18)]; out.append(tube(P, [.1, .3, .34, .3, .08], 'butter', 7))
    return out


def knife():      # table knife along X, blade at +X, some butter on it
    f = Field((-.6, 9.8), (-.35, .35), (-1.3, 1.3), .05); d = smax(f.plan([(-.4, -.42, .2), (1.2, -.5, .5), (2.4, -.85, .8), (8.2, -.95, 1.2), (9.5, .2, .8), (8.4, .72, 1), (-.4, .5, .2)]), np.abs(f.Y) - .11, .1); b = solid(f, d, 'steel', 420, sym=False, longest=2); b.lit = .4
    h = Field((-9.4, .2), (-.8, .8), (-1, 1), .07); e = smax(np.sqrt((h.Y / .52) ** 2 + (h.Z / (.70 + .06 * np.sin(h.X * .7))) ** 2) * .52 - .52, np.abs(h.X + 4.55) - 4.5, .5); w = solid(h, e, 'wood', 420, longest=2).tint(lambda x, y, z: np.tile((.50, .30, .16), (len(x), 1)))
    g = Field((4.2, 9.2), (-.2, .9), (-1, .9), .06); s = g.ball((6.7, .12, -.05), .8, (2.4, .52, .85)) + .07 * wob(g.X, g.Y, g.Z, 1.6); return [b, w] + [disc(.16, 1.12, 'steel', 8, 'y', (x, 0, 0)) for x in (-6.5, -4.4, -2.3)] + [solid(g, s, 'butter', 260, sym=False)]


def cookie(k):      # radius 3.6, cracked, with chunks of chocolate
    rng = np.random.default_rng(70 + k); f = Field((-4.1, 4.1), (-.1, 1.7), (-4.1, 4.1), .075); o = k * 9.; t = np.arctan2(f.Z, f.X); r = np.hypot(f.X, f.Z); R = 3.55 + .10 * np.sin(3 * t + o) + .07 * np.sin(7 * t + 2 * o); h = 1.02 - .42 * np.clip(r / R, 0, 1.2) ** 3 + .07 * wob(f.X + o, 0, f.Z, 1.5)
    d = smax(r - R, f.Y - h, .8); crack = 9.
    for _ in range(8):
        a, q = rng.uniform(0, TAU), rng.uniform(.6, 2.6); p = np.array([q * cos(a), q * sin(a)]); b = a + rng.uniform(.9, 2.2)
        for _ in range(3): e = p + rng.uniform(.5, 1.0) * np.array([cos(b), sin(b)]); s = np.clip(((f.X - p[0]) * (e - p)[0] + (f.Z - p[1]) * (e - p)[1]) / ((e - p) @ (e - p)), 0, 1); crack = np.minimum(crack, np.hypot(f.X - p[0] - s * (e - p)[0], f.Z - p[1] - s * (e - p)[1])); p = e; b += rng.uniform(-.9, .9)
    d = smax(d, -np.maximum(crack - .10, h - .30 - f.Y), .08); d = smax(d, -f.Y, .2)
    def tc(x, y, z): r = np.hypot(x, z); c = mix((.87, .64, .35), (.70, .42, .18), step(.45, 1.0, r / 3.6 + .10 * wob(x + o, y, z, 1.1))); return lay(c, (.93, .76, .48), .6 * step(.86, .70, y) * (r < 2.9))
    out = [solid(f, d, 'cookie', 1300, sym=False, longest=1.2).tint(tc)]
    for i in range(7): a, q = i * 2.4 + k, .5 + 2.5 * ((i + .3) / 7) ** .6; s = rng.uniform(.75, 1.1); out.append(rbox((q * cos(a), .98 - .42 * (q / 3.55) ** 3, q * sin(a)), (s, .62, s * .8), .16, 'choc', M=rot('y', a * 3) @ rot('x', rng.uniform(-.4, .4)) @ rot('z', rng.uniform(-.3, .3))))
    return out


def rack():      # cooling rack 26 x 44 on feet, top at 1.75
    a, b, r = 13, 22, 2.; P = [(cx + r * cos(t), 1.45, cz + r * sin(t)) for cx, cz, t0 in ((a - r, b - r, 0), (-a + r, b - r, PI / 2), (-a + r, -b + r, PI), (a - r, -b + r, PI * 1.5)) for t in np.linspace(t0, t0 + PI / 2, 4)]; out = [tube(P, .30, 'steel', 7, True)]
    bars = [tube([(x, 1.62, -b + .1), (x, 1.62, b - .1)], .15, 'steel', 5, caps=False) for x in np.linspace(-a, a, 14)[1:-1]] + [tube([(-a + .1, 1.36, z), (a - .1, 1.36, z)], .20, 'steel', 5, caps=False) for z in np.linspace(-b, b, 6)[1:-1]]; [setattr(q, 'lit', .5) for q in bars]
    return out + [join(bars)] + [tube([(sx * (a - .2), 1.4, z - 1.1), (sx * (a - .5), .2, z - .7), (sx * (a - .5), .2, z + .7), (sx * (a - .2), 1.4, z + 1.1)], .2, 'steel', 6, round_=.5) for sx in (-1, 1) for z in (-b + 4, b - 4)]


def tray(a, b, mat, rim=2.5):      # rimmed baking tray, half sizes a (X) and b (Z), rolled edge
    def ring(o, y, r=2.2):
        A, B, R = a + o, b + o, max(r + o, .3); return [(cx + R * cos(t), y, cz + R * sin(t)) for cx, cz, t0 in ((A - R, B - R, 0), (-A + R, B - R, PI / 2), (-A + R, -B + R, PI), (A - R, -B + R, PI * 1.5)) for t in np.linspace(t0, t0 + PI / 2, 6)]
    prof = [(-1.5, .0), (-1.0, .15), (-.75, .6), (-.35, rim - .75), (-.05, rim - .72), (.12, rim - .5), (.10, rim - .2), (-.10, rim - .02), (-.35, rim - .05), (-.55, rim - .25), (-.95, .75), (-1.2, .38), (-1.7, .25)]; rows = [ring(o, y) for o, y in prof] + [[(p[0] * .5, .25, p[2] * .5) for p in ring(-1.7, 0)], [(0, .25, 0)] * 24]; rows = [r + r[:1] for r in rows]
    p = grid_part(rows, mat, 50, flip=True); p.lit = .45; return [p]


def saddle():      # two sets of boards over the rim of the tray: up from the worktop (x = -10), down into the tray
    out = []
    for x0, y0, x1, y1 in ((-10, 0, 0, 2.9), (0, 2.9, 10, .25)):
        L = math.hypot(x1 - x0, y1 - y0); a = math.atan2(y1 - y0, x1 - x0)
        for i in range(5): z = (i - 2) * 4.92; k = U(.86, 1.08); q = rbox(((x0 + x1) / 2 + .42 * sin(a), (y0 + y1) / 2 - .42 * cos(a), z), (L + .35, .84, 4.80), .14, 'wood', M=rot('z', a)).tint(lambda x, y, z: np.clip(np.tile(np.array((.83, .63, .39)) * k, (len(x), 1)), 0, 1)); q.lit = .5; out.append(q)
    return out


def pin():      # rolling pin along X: barrel 33 long, 2.8 thick, handles
    h = [(-24, 0), (-24, .7), (-23.7, 1.05), (-22.8, 1.25), (-20.5, 1.32), (-18.4, 1.05), (-17.7, 1.0), (-17.5, 1.35), (-17.0, 1.35), (-16.9, .9), (-16.6, .9), (-16.6, 2.3), (-16.3, 2.7), (-15.8, 2.8)]; P = h + [(-7.9, 2.8), (0, 2.8), (7.9, 2.8)] + [(-x, r) for x, r in reversed(h)]
    p = lathe(P, 'wood', 28, 'x').tint(lambda x, y, z: lay(lay(np.tile((.86, .67, .43), (len(x), 1)), (.66, .42, .22), (np.abs(x) > 16.75) * .7), (.97, .95, .91), .55 * step(.1, .8, wob(x, y, z, .5)) * (np.abs(x) < 16.5))); p.lit = .3; return [p]


def eggbox():      # pulp box for six eggs, open; the lid lies behind it (z = -14), four eggs left
    f = Field((-11, 11), (-.15, 7.3), (-21.8, 7.6), .2); X, Y, Z = f.X, f.Y, f.Z; cups = hol = 99.
    for x in (-6.6, 0, 6.6):
        for z in (-3.3, 3.3): r = np.hypot(X - x, Z - z); cups = smin(cups, (r - 2.75 - .13 * Y) * .95, .6) if np.ndim(cups) else (r - 2.75 - .13 * Y) * .95; hol = np.minimum(hol, f.ball((x, 5.7, z), 3.02, (1, 1.25, 1)))
    b = smax(cups, np.abs(Y - 2.3) - 2.3, .5); b = smin(b, f.box((0, 4.35, 0), (10.6, .32, 7.0), .28), .5); b = smax(b, -hol, .3)
    for x in (-3.3, 3.3): b = smin(b, cap(f, (x, 2.5, 0), (x, 6.2, 0), 1.35, .75), .7)
    l = smax(f.box((0, 1.6, -14.4), (10.6, 1.6, 7.0), 1.3), -f.box((0, 3.0, -14.4), (9.7, 2.45, 6.1), 1.2), .3); l = smin(l, f.box((0, 2.95, -14.4), (10.75, .2, 7.15), .18), .3); l = np.where(np.abs(X) < 9.4, np.maximum(l, -f.box((0, 3.4, -14.4), (9.5, 2.8, 5.9), 1.2)), l)
    for x in (-6.6, 0, 6.6): l = smin(l, smax(f.ball((x, -.1, -14.4), 2.2, (1, .55, 1.6)), .3 - Y, .1), .5)
    d = np.minimum(b, l); d = smin(d, f.box((0, 2.6, -7.2), (9.2, .22, .6), .2), .3) + .03 * wob(X, Y, Z, 1.7); out = [solid(f, d, 'pulp', 5200, sym=False, longest=3).tint(lambda x, y, z: mix((.60, .56, .50), (.78, .74, .67), .5 + .4 * wob(x, y, z, .9)))]
    E = [(0, 0), (.10, .85), (.42, 1.62), (.95, 2.22), (1.7, 2.52), (2.4, 2.55), (3.3, 2.36), (4.3, 1.92), (5.2, 1.28), (5.75, .68), (5.95, .25), (6.0, 0)]
    for i, (x, z) in enumerate([(-6.6, -3.3), (0, -3.3), (0, 3.3), (6.6, 3.3)]): k = (.94, 1.02, 1.0, .97)[i]; out.append(lathe(E, 'egg', 20, 'y').tint(lambda a, y, b: np.clip(mix((.90, .72, .55), (.80, .57, .39), .5 + .5 * wob(a + i * 5, y, b, .7)) * k, 0, 1)).moved(rot('x', (.10, -.08, .06, -.1)[i]), (x, 2.75, z)))
    return out


def flourbag():      # paper bag on its back, 21 long, open end at +X; drawn with the two-sided material
    f = Field((-11, 11.4), (-.2, 9.9), (-7.9, 7.9), .2); k = step(5., 11., f.X); w = .22 * wob(f.X, f.Y, f.Z, .55) + .10 * np.sin(f.Z * 2.4 + 2 * np.sin(f.X * .5)) * k + .08 * np.sin(f.X * 1.7 + f.Z) * step(-7, -10, f.X)
    d = f.box((0, 4.45, 0), (10.2, 4.35, 7.1), 2.0) + w; d = smax(d, -(f.box((13, 4.7, 0), (4.8, 3.6, 6.2), 1.6) + w), .25)
    def tc(x, y, z): c = mix((.90, .85, .74), (.97, .94, .87), .5 + .5 * wob(x, y, z, .6)); return c
    b = solid(f, d, 'kraft', 3000, sym=False, longest=1.6).tint(tc); n = 44; rows = []
    for j, x in enumerate((9.6, 11.0, 12.6, 14.2)):
        t = np.linspace(0, TAU, n + 1); q = 1 + .035 * j * np.sin(t * 9 + j) + .05 * j * np.sin(t * 3 + 1); rows.append(np.stack([x + .5 * j * np.sin(t * 4 + 2) * .5 - (j == 3) * .5 * np.abs(np.sin(t * 7)), np.maximum(4.5 + 4.15 * np.sign(np.sin(t)) * np.abs(np.sin(t)) ** .7 * q - .25 * j, .12), 6.9 * np.sign(np.cos(t)) * np.abs(np.cos(t)) ** .7 * q], 1))
    lip = grid_part(rows, 'kraft', 40).tint(lambda x, y, z: mix((.88, .83, .72), (.97, .94, .87), .5 + .5 * np.sin(np.arctan2(y - 4.5, z) * 9))); lip.lit = .4; g = Field((3, 14.4), (.0, 7), (-6.4, 6.4), .25); fl = smax(g.ball((8.4, .6, 0), 5.6, (1.1, .95, 1.05)) + .15 * wob(g.X, g.Y, g.Z, .8), .05 - g.Y, .1); return [b, lip, solid(g, fl, 'flour', 420, sym=False, longest=3)]


def timer():      # kitchen timer without its dial, 4.7 high
    b = turned([(0, 0), (0, 4.1), (.35, 4.5), (.9, 4.65), (1.0, 4.45), (1.2, 4.45), (1.3, 4.7), (3.2, 4.7), (3.4, 4.45), (3.6, 4.4), (3.7, 4.55), (4.3, 4.3), (4.62, 3.95), (4.66, 3.75), (4.5, 3.72), (4.5, 0)], 'redp', 96, lambda h, r, t: 1 - .022 * (1 + np.cos(t * 24)) * (1.25 < h < 3.3), 62); b.lit = .3
    return [b, extr([(-.42, 0), (.42, 0), (0, .95)], 0, .1, 'whitep').moved(rot('x', -PI / 2), (0, 4.36, 4.62))]


def timerknob(): f = Field((-3.2, 3.2), (-.1, 1.5), (-1.1, 1.1), .08); d = smax(smax(np.abs(f.Z) - .30 - .28 * (1 - f.Y / 1.4), np.sqrt((f.X / 2.9) ** 2 + ((f.Y) / 1.35) ** 2) * 1.35 - 1.35, .25), -f.Y, .05); return [solid(f, d, 'whitep', 420, longest=1), rbox((2.3, .62, 0), (.9, .3, .16), .06, 'redp')]


def cup():      # measuring cup of radius 1, height .82, handle at +X
    c = lathe([(0, 0), (0, .74), (.03, .86), (.12, .93), (.78, 1.0), (.82, 1.05), (.80, 1.0), (.76, .965), (.14, .885), (.07, .80), (.06, 0)], 'steel', 36, 'y'); c.lit = .3
    return [c, rbox((1.72, .775, 0), (1.44, .035, .36), .015, 'steel', taper=lambda V: V * np.array([1, 1, 1]) * np.c_[np.ones(len(V)), np.ones(len(V)), 1 - .22 * np.cos(V[:, 0] * 2.2)]), disc(.09, .05, 'dark', 10, 'y', (2.2, .775, 0))]


def spoons():      # four measuring spoons on a ring at the origin
    out = [tube([(1.6 * cos(t), .3, 1.6 * sin(t)) for t in np.linspace(0, TAU, 17)[:-1]], .16, 'steel', 6, True)]
    for i in range(4):
        a, r = -.6 + i * .42, 1.2 + i * .25; M = rot('y', a); S = [(0, 0), (.05, .42), (.20, .78), (.42, .96), (.60, 1.0), (.63, 1.10), (.60, 1.10), (.57, .93), (.40, .86), (.22, .68), (.10, .36), (.08, 0)]; b = lathe(S, 'steel', 20, 'y').moved(np.eye(3) * r, (9 + r, 0, 0)); b.lit = .35
        h = rbox((4.9, .60 * r - .02 + .05, 0), (8.6, .14, .95), .06, 'satin', taper=lambda V: V * np.c_[np.ones(len(V)), np.ones(len(V)), 1 - .28 * np.cos(V[:, 0] * .72)]); h.lit = .4; g = Field((-.1, 9.4), (0, 1.6), (-.7, .7), .1); out += [b.moved(M), h.moved(M)]
    return out


def woodspoon():      # along X, bowl at +X, handle end at -24
    f = Field((-24.8, 7.4), (-.1, 2.1), (-3.2, 3.2), .1); h = cap(f, (-24, .75, 0), (.5, .95, 0), .74, .62); b = f.ball((3.1, 1.15, 0), 3.8, (1, .30, .74)); d = smin(h, b, 1.4); d = smax(d, -f.ball((3.2, 1.95, 0), 3.05, (1, .36, .70)), .2); d = smax(d, -f.Y, .1)
    return [solid(f, d, 'wood', 1300, longest=3).tint(lambda x, y, z: lay(mix((.72, .50, .28), (.84, .63, .39), .5 + .5 * wob(x * .3, y, z, .8)), (.50, .28, .15), .5 * step(1.5, .4, np.hypot((x - 3.2) / 3, z / 2.2) + (y - .3))))]


def case():      # paper cake case with 24 pleats, in the instance's colour; two-sided
    t = np.linspace(0, TAU, 97); rows = [np.stack([r * (1 + k * np.cos(24 * t)) * np.cos(t), np.full(97, y), r * (1 + k * np.cos(24 * t)) * np.sin(t)], 1) for r, y, k in ((.001, .12, 0), (2.15, .10, 0), (2.36, .3, .02), (2.85, 1.55, .045), (3.32, 2.72, .06))]
    p = grid_part(rows, 'case', 25); a = lambda x, z: np.cos(24 * np.arctan2(z, x)); p.tint(lambda x, y, z: grey(np.clip(.93 + .07 * a(x, z) * (y > .2), 0, 1))); p.lit = .4; return [p]


def brush():      # pastry brush, handle towards -X, lies on the table at y = 0
    h = lathe([(-14.4, 0), (-14.4, .5), (-14.1, .72), (-12.5, .8), (-8, .56), (-3, .62), (-.2, .74), (0, .74)], 'wood', 14, 'x', (0, .8, 0)).tint(lambda x, y, z: mix((.62, .38, .20), (.74, .50, .28), .5 + .5 * wob(x * .3, y, z, .8))); f = Field((1.4, 6.6), (-.05, 1.7), (-2.3, 2.3), .08); k = np.clip((f.X - 1.8) / 4, 0, 1.2)
    d = smax(smax(np.abs(f.Y - .8 + .10 * k) - .52 + .20 * k, np.abs(f.Z) - 1.45 - .32 * k + .05 * np.sin(f.Z * 9 + f.X), .3), f.X - 6.0 - .22 * np.sin(f.Z * 5.3) - .12 * np.sin(f.Z * 13), .15); b = solid(f, d, 'bris', 700, sym=False, longest=1.2).tint(lambda x, y, z: lay(grey(.80 + .16 * np.sin(z * 11 + np.sin(x))) * np.array((1, .92, .68)), (.97, .84, .42), .6 * step(4.4, 5.8, x)))
    return [h, rbox((.95, .8, 0), (2.3, 1.42, 3.0), .32, 'steel', 2), b] + [rbox((x, .8, 0), (.2, 1.52, 3.1), .08, 'satin') for x in (.4, 1.5)]


def lemon(): return [lathe([(-4.6, 0), (-4.55, .35), (-4.2, .62), (-3.6, 1.35), (-2.6, 2.35), (-1.2, 3.0), (.2, 3.1), (1.6, 2.85), (2.8, 2.15), (3.7, 1.15), (4.2, .75), (4.7, .62), (4.95, .3), (5.0, 0)], 'lemon', 26, 'x', (0, 3.05, 0)).tint(lambda x, y, z: lay(np.tile((.97, .81, .14), (len(x), 1)), (.72, .70, .16), .6 * step(4.0, 4.9, x) + .5 * step(-4.0, -4.6, x)))]


def lemonhalf():      # cut face up, 3.2 high
    n = 90; b = lathe([(0, 0), (.12, .9), (.55, 1.85), (1.3, 2.6), (2.3, 3.08), (3.1, 3.2), (3.2, 3.15)], 'lemon', 30, 'y'); R = [(3.15, 3.2), (2.98, 3.22), (2.72, 3.20), (2.45, 3.16), (1.4, 3.14), (.55, 3.16), (.3, 3.2), (.001, 3.2)]; t = np.linspace(0, TAU, n + 1); g = grid_part([np.stack([r * np.sin(t), np.full(n + 1, y), r * np.cos(t)], 1) for r, y in R], 'flesh', 30)
    def c(x, y, z): r = math.hypot(x, z); k = int((math.atan2(x, z) % TAU) / TAU * n) % 10; return (.96, .80, .16) if r > 2.98 else (.98, .96, .84) if r > 2.6 or r < .42 or k == 0 else (.98, .89, .46) if k in (1, 9) else (.96, .83, .30)
    g = facet(g, c); g.lit = .5; return [b, g]


def dough(k):      # ball of cookie dough, radius 2.4, with chips
    rng = np.random.default_rng(90 + k); f = Field((-2.8, 2.8), (-.1, 3.5), (-2.8, 2.8), .08); o = k * 6.; d = f.ball((0, 1.45, 0), 2.35, (1, .82, 1)) + .11 * wob(f.X + o, f.Y, f.Z, 1.5) + .05 * wob(f.X, f.Y + o, f.Z, 3.2); d = smax(d, -f.Y, .5); out = [solid(f, d, 'dough', 700, sym=False, longest=1.4).tint(lambda x, y, z: mix((.86, .71, .45), (.95, .85, .62), .5 + .5 * wob(x + o, y, z, 1.4)))]; G = np.gradient(d, f.h)
    for i in range(7):
        a, e = i * 2.4 + k, (1.45, 1.05, .8, .5, .3, .9, .1)[i]; n = np.array([cos(a) * cos(e), sin(e), sin(a) * cos(e)]); p = np.array([0, 1.45, 0]) + n * 2.0
        for _ in range(4): p = p - n * sample(np.broadcast_to(d, f.shape), f, p[None])[0]
        out.append(lathe([(-.25, .46), (.02, .44), (.28, .22), (.46, .05), (.48, 0)], 'choc', 9, 'y').moved(align(n + rng.normal(size=3) * .35), p))
    return out


def chunk():      # square of chocolate, 3.4 wide, 1.3 thick, centred
    f = Field((-1.85, 1.85), (-.75, .8), (-1.85, 1.85), .05); X, Y, Z = f.X, f.Y, f.Z; m = np.maximum(np.abs(X), np.abs(Z)); d = smax(smax(np.abs(X) - 1.68 + .02 * wob(X, Y, Z, 2.), np.abs(Z) - 1.68, .08), np.abs(Y) - .62, .1); d = smax(d, (m + (Y - .1) * .75 - 1.78) * .8, .1); d = smax(d, -np.maximum(np.maximum(m - .92, .74 - m), .53 - Y), .05)
    rough = 1.70 - .10 * np.abs(wob(X, Y * 2, Z, 2.4)); d = smax(d, np.where(Y < .15, X - rough + .05, d), .03); return [solid(f, d, 'choc', 620, sym=False, longest=1.4).tint(lambda x, y, z: lay(mix((.20, .10, .05), (.29, .155, .085), .5 + .5 * wob(x, y, z, 1.4)), (.36, .20, .115), .7 * step(1.60, 1.68, x)))]


def chip(): p = lathe([(0, .60), (.10, .66), (.30, .60), (.58, .36), (.84, .13), (1.02, .05), (1.08, 0)], 'choc', 9, 'y', angle=60); return [p]


def cutter(P, n=84, r=.12):      # outline (x, y) as seen from above, 2 high; tin strip with a rolled upper edge
    P = fillet(P, r); P = np.r_[P, P[:1]]; s = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; q = np.linspace(0, s[-1], n + 1); x, y = np.interp(q, s, P[:, 0]), np.interp(q, s, P[:, 1]); tx, ty = np.roll(x[:-1], -1) - np.roll(x[:-1], 1), np.roll(y[:-1], -1) - np.roll(y[:-1], 1); k = np.hypot(tx, ty); nx, ny = np.r_[ty / k, ty[0] / k[0]], np.r_[-tx / k, -tx[0] / k[0]]
    rows = [np.stack([x + nx * o, np.full(n + 1, h), -(y + ny * o)], 1) for o, h in ((0, 0), (0, 1.72), (.16, 1.78), (.2, 1.95), (.08, 2.1), (-.1, 2.08), (-.18, 1.95), (-.09, 1.8), (-.09, 0))]; p = grid_part(rows, 'steel', 45)
    p.lit = .4; return [p]


def star(): return [(r * cos(i * PI / 5 - PI / 2), r * sin(i * PI / 5 - PI / 2)) for i, r in ((i, 1.25 if i % 2 else 2.9) for i in range(10))]
def heart(): return [(2.75 * .062 * 16 * sin(t) ** 3, .172 * (13 * cos(t) - 5 * cos(2 * t) - 2 * cos(3 * t) - cos(4 * t)) + .2) for t in np.linspace(TAU, 0, 49)[:-1]]
def flower(): return [((2.4 + .35 * cos(8 * t)) * cos(t), (2.4 + .35 * cos(8 * t)) * sin(t)) for t in np.linspace(0, TAU, 65)[:-1]]
def person(): return [(0, 3, .5), (-.9, 2.7, .5), (-1.1, 1.9, .4), (-.7, 1.4, .15), (-2.4, 1.1, .3), (-2.6, .4, .3), (-1.0, .3, .3), (-1.3, -1.2, .5), (-2.0, -2.6, .3), (-1.1, -2.9, .4), (0, -1.5, .3), (1.1, -2.9, .4), (2.0, -2.6, .3), (1.3, -1.2, .5), (1.0, .3, .3), (2.6, .4, .3), (2.4, 1.1, .3), (.7, 1.4, .15), (1.1, 1.9, .4), (.9, 2.7, .5)]


def eshell():      # half an egg shell with a broken edge, radius 1, tipped over a little; two-sided, instance colour
    n = 22; rng = np.random.default_rng(3); e = rng.uniform(-.22, .22, n); e = np.r_[e, e[:1]]; t = np.linspace(0, TAU, n + 1); rows = [np.stack([np.sin(a) * np.cos(t), 1.12 - 1.12 * np.cos(a), np.sin(a) * np.sin(t)], 1) for a in [np.full(n + 1, k) for k in (.001, .4, .8, 1.15)] + [1.5 + e]]
    p = grid_part(rows, 'eshell', 70); p.lit = .35; return [p.moved(rot('z', .35), (0, .05, 0))]


def honeyfill(): p = lathe([(.55, 0), (.55, 3.3), (.9, 3.72), (2.4, 3.73), (4, 3.74), (5.6, 3.75), (7.15, 3.76), (7.28, 3.64), (7.2, 3.3), (7.16, 0)], 'honey', 32, 'y').tint(lambda x, y, z: mix((.66, .32, .02), (.95, .64, .12), step(.5, 7.2, y))); p.lit = .7; return [p]
def lid(): p = turned([(0, 0), (0, 3.95), (.12, 4.05), (.95, 4.05), (1.12, 3.9), (1.15, 3.5), (1.02, 3.35), (1.02, 1.9), (1.10, 1.8), (1.10, 0)], 'gold', 80, lambda h, r, t: 1 - .012 * (1 + np.cos(t * 20)) * (.05 < h < 1.0 and r > 3.96), 30); p.lit = .3; return [p]


def dipper():      # honey dipper lying along X, head at the origin, honey running off it
    h = [(-15, 0), (-15, .3), (-14.7, .48), (-13.8, .5), (-12, .36), (-3, .34), (-2.2, .5)]; [h.extend([(x, .55), (x + .08, r), (x + .42, r), (x + .5, .55)]) for x, r in zip(np.arange(-2.1, 1.6, .62), (.85, 1.1, 1.22, 1.2, 1.05, .8))]; w = lathe(h + [(1.75, .4), (1.8, 0)], 'wood', 16, 'x', (0, 1.2, 0)); w.lit = .2
    f = Field((-2.6, 3.4), (-.05, 2.8), (-2.2, 2.4), .08); d = f.ball((.1, 1.15, 0), 1.24, (1.35, 1, 1)); d = smin(d, smax(f.ball((.6, .05, .4), 2.0, (1.1, .28, .85)), -f.Y, .1), .8); return [w, solid(f, d, 'honey', 420, sym=False, longest=1.2)]


def pencil(): return [facet(lathe([(-9.2, 0), (-9.2, .38), (-8.4, .40)], 'pith', 10, 'x'), lambda *q: (.90, .52, .50)), lathe([(-8.4, .43), (-7.5, .43)], 'gold', 10, 'x'), lathe([(-7.5, .43), (6.8, .43)], 'blue', 6, 'x', angle=20), lathe([(6.8, .43), (8.3, .14)], 'wood', 10, 'x'), lathe([(8.3, .14), (8.8, 0)], 'lead', 8, 'x')]


def pipe():      # one shell of the piped icing border along X: thick at -X, tail towards +X under the next one
    rows = []; t = np.linspace(0, PI, 13)
    for x, e, h in ((-1.32, .34, .28), (-1.02, .86, .84), (-.45, 1.0, 1.05), (.30, .80, .82), (.95, .52, .5)): q = 1 + .13 * np.cos(6 * t + (x + .3) * .0) - .05; rows.append(np.stack([x + .22 * np.cos(6 * t) * (x > -.9) * .5, .02 + np.sin(t) * h * q, np.cos(t) * .88 * e * q], 1))
    p = grid_part(rows, 'pink', 60); n = np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]]); m = p.V[p.F].mean(1)
    if (n * m).sum() < 0: p = grid_part(rows, 'pink', 60, True)
    p.tint(lambda x, y, z: mix((.86, .36, .50), (.98, .60, .71), step(.05, .85, y))); p.lit = .25; return [p]


def rosette():      # end of the icing line: a swirl with a tip
    rows = []; n = 48
    for y, r in ((0, 1.2), (.2, 1.42), (.55, 1.32), (.9, 1.08), (1.25, .78), (1.6, .46), (1.9, .2), (2.1, .02)): t = np.linspace(0, TAU, n + 1); q = 1 + .10 * np.cos(8 * t + y * 2.6); rows.append(np.stack([r * q * np.sin(t), np.full(n + 1, y), r * q * np.cos(t)], 1))
    p = grid_part(rows, 'pink', 60).tint(lambda x, y, z: mix((.88, .40, .53), (.98, .62, .72), step(.0, 1.5, y))); p.lit = .25; return [p]


PROPS = dict(mixer=mixer, beater=beater, bowl=bowl, whisk=whisk, butter=butter, knife=knife, cookie1=lambda: cookie(0), cookie2=lambda: cookie(1), rack=rack, tray=lambda: tray(28, 20, 'alu'), tray2=lambda: tray(19.5, 27, 'nonstick', 2.4), saddle=saddle, pin=pin, eggbox=eggbox, flourbag=flourbag, timer=timer, timerknob=timerknob, cup=cup, spoons=spoons,
             woodspoon=woodspoon, case=case, brush=brush, lemon=lemon, lemonhalf=lemonhalf, dough1=lambda: dough(0), dough2=lambda: dough(1), chunk=chunk, chip=chip, star=lambda: cutter(star()), heart=lambda: cutter(heart(), r=.02), flower=lambda: cutter(flower(), r=.02), person=lambda: cutter(person(), 110), eshell=eshell, honeyfill=honeyfill, lid=lid, dipper=dipper, pencil=pencil, pipe=pipe, rosette=rosette)
