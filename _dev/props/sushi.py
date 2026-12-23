"""Sushi Express: sushi, crockery and the chef's things. In table units (1 cm = 1.5 or so). Foot at y = 0 unless noted; belt, runner, screens, labels and menu cards come from the game."""
from vh_lib import *
from garden import area, mix, lay, step, wob, sheet, join, paint
from gingerbread import col, facet, bx as _bx
from toybox import cap, chain, extr
from fouer import lit
from watchmaker import loft, slab, at, screw
from watertable import two, cyl
cos, sin = math.cos, math.sin
def bx(c, size, *a, **k): p = _bx(c, size, *a, **k); return lit(p, .85) if sorted(size)[1] > 2.4 else p
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 26 stone, 33 terry cloth, 35/36 smooth wood along X / upright)
MAT.update(any=((1, 1, 1), .6, 0, 0, 0), glaze=((1, 1, 1), .20, 0, .8, 0), glazec=((1, 1, 1), .20, 0, .8, 1), rice=((.975, .965, .92), .5, 0, .15, 0), fish=((1, 1, 1), .22, 0, .85, 0), nori=((.085, .12, .075), .7, 0, .15, 0), food=((1, 1, 1), .42, 0, .3, 0), wet=((1, 1, 1), .05, 0, 1, 0), lacq=((1, 1, 1), .16, 0, .9, 0), lacqc=((1, 1, 1), .16, 0, .9, 1),
           hinoki=((.86, .68, .45), .6, 0, .05, 35), hinokiy=((.86, .68, .45), .6, 0, .05, 36), cedar=((.70, .47, .27), .6, 0, .05, 35), dwood=((.40, .22, .12), .4, 0, .4, 35), steel=((.80, .82, .85), .26, .75, .1, 0), copper=((.80, .47, .25), .3, .7, .2, 0), plast=((1, 1, 1), .32, 0, .5, 0), cloth=((1, 1, 1), .95, 0, 0, 33), flat=((1, 1, 1), .85, 0, 0, 0), stone=((.42, .42, .40), .9, 0, 0, 26), rope=((.80, .68, .46), .9, 0, 0, 0), dark=((.10, .11, .125), .32, 0, .6, 0))
G0 = np.eye(3); SAL, TUN, TAM, SHR, WAS, GAR = [np.array(c) for c in ((1., .47, .25), (.74, .10, .14), (.97, .80, .24), (1., .62, .47), (.52, .72, .22), (.97, .72, .68))]
def sm(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


# ------------------------------------------------------------------ sushi; x is the long side, foot at y = 0
def ricelump(L=2.15, W=1.12, H=1.65, k=0, tris=240):
    f = Field((-L - .4, L + .4), (-.2, H + .5), (-W - .4, W + .4), .10); d = f.box((0, H / 2, 0), (L, H / 2, W), .62); d = d + .055 * wob(f.X + k * 7, f.Y, f.Z, 5.) + .05 * np.sin(f.X * 9 + np.sin(f.Z * 7 + k) * 2) * np.sin(f.Z * 10 + f.Y * 7); p = solid(f, np.maximum(d, .02 - f.Y), 'rice', tris, sym=False, longest=1.2); p.tint(lambda x, y, z: lay(np.tile(MAT['rice'][0], (len(x), 1)), (.86, .84, .78), .8 * step(.5, .0, y))); out = [p]; g = np.random.default_rng(k + 3)
    for i in range(20):      # single grains standing out along the sides
        s = 1 if i % 2 else -1; a, b = (g.uniform(-L * .85, L * .85), s * (W + .01)) if i < 14 else (s * (L + .01), g.uniform(-W * .7, W * .7)); y = g.uniform(.2, H * .72); out.append(lit(col(ball((0, 0, 0), .30, 'rice', 6, 4, (1, .42, .42)), (1, .99, .96)).moved(rot('y', 0 if i < 14 else PI / 2) @ rot('z', g.uniform(-1.4, 1.4)), (a, y, b)), 1))
    return out
def topping(kind, k=0):      # slice lying over the rice, 5 long
    if kind == 'shrimp':
        rows = []
        for u in np.linspace(0, 1, 15): x = -2.45 + 4.3 * u; w = 1.28 * (1 - .28 * u) * (.96 + .05 * (int(u * 14 + .5) % 2)); y = 1.78 - .42 * ((x + .2) / 2.4) ** 2; rows.append([(x, y + .40 * cos(a) - .22 * abs(sin(a)) ** 3 * (cos(a) < .2), w * sin(a)) for a in np.linspace(0, TAU, 15)[:-1]])
        p = loft(rows, 'fish', 50); p.tint(lambda x, y, z: lay(np.tile((1., .93, .87), (len(x), 1)), (.96, .42, .24), np.clip(.75 * step(.15, .75, .5 + .5 * np.sin(x * 4.4)) * step(-.2, .9, 1 - np.abs(z) * .5) + .55 * step(.35, .1, np.abs(z)), 0, 1))); tail = [lit(col(ball((0, 0, 0), 1, 'fish', 9, 5, (.75, .11, .42)).moved(rot('y', s * .42), (2.35, 1.22, s * .42)), (.92, .28, .14)), 1) for s in (-1, 1)]; return [p] + tail
    L = 2.62; f = Field((-2.95, 2.95), (.4, 2.8), (-1.75, 1.75), .075); sag = lambda x, z: 1.92 - .36 * (np.abs(x) / 2.4) ** 2.6 - .16 * (np.abs(z) / 1.3) ** 2.5; q = f.Y - sag(f.X, f.Z); W = 1.36 + .06 * np.sin(f.X * 1.7 + k)
    if kind == 'tamago': d = f.box((0, 2.02, 0), (2.42, .46, 1.18), .22) + .015 * wob(f.X, f.Y, f.Z, 4.)
    else: e = np.maximum(np.abs(f.X + .25 * f.Z) - L, np.abs(f.Z) - W) + .22; d = np.sqrt(np.maximum(e, 0) ** 2 + np.maximum(np.abs(q) - .09, 0) ** 2) - .22
    p = solid(f, d, 'fish' if kind != 'tamago' else 'food', 420, sym=False, longest=1.0)
    if kind == 'salmon': p = paint(p, SAL, [(lambda x, y, z, c=c: x * .92 + .42 * np.sqrt(z * z + .15) - c, (1., .84, .70), .085) for c in np.arange(-2.5 + k * .3, 3.2, .80)])
    elif kind == 'tuna': p.tint(lambda x, y, z: np.tile(TUN, (len(x), 1)) * (1 + .22 * np.sin(x * 3.1 + 1.3 * z) * np.sin(x * 1.3 + .4))[:, None])
    else: p.tint(lambda x, y, z: lay(np.tile(TAM, (len(x), 1)), (.80, .50, .10), .55 * step(.4, .9, .5 + .5 * np.sin(x * 2.3 + np.sin(z * 3) * 1.5)) * step(2.35, 2.47, y)))
    out = [p]
    if kind == 'tamago':
        b = [(1.27 * np.sign(cos(a)) * abs(cos(a)) ** .35, 1.24 + 1.27 * np.sign(sin(a)) * abs(sin(a)) ** .35) for a in np.linspace(0, TAU, 25)[:-1]]; out.append(lit(loft([[(x, max(.03, y), z) for z, y in b] for x in (-.52, .52)], 'nori', 40), .95))
    return out
def nigiri(kind, k=0): return ricelump(k=k) + topping(kind, k)
def maki(c):      # one slice standing up, 1.25 radius, 1.9 high
    g = np.random.default_rng(4); out = [lathe([(0, 1.12), (.06, 1.22), (1.84, 1.22), (1.9, 1.12)], 'nori', 20, 'y', angle=40)]; rows = [[(r * cos(a), 1.80 + h + .05 * sin(a * 7 + r * 9), r * sin(a)) for a in np.linspace(0, TAU, 19)] for r, h in ((1.13, .06), (.95, .16), (.70, .16), (.50, .06))]; p = grid_part(rows, 'rice', 40); t = p.V[p.F]; nn = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); out.append(p if nn[:, 1].sum() > 0 else grid_part(rows, 'rice', 40, True))
    for i in range(16): a, r = g.uniform(0, TAU), g.uniform(.62, 1.02); out.append(lit(col(ball((0, 0, 0), .20, 'rice', 5, 3, (1, .5, .5)).moved(rot('y', g.uniform(0, 3)), (r * cos(a), 1.98, r * sin(a))), (1, .99, .96)), 1))
    c = np.array(c); return out + [lit(col(rbox((-.12, 1.94, .02), (.66, .34, .62), .14, 'fish'), c), 1), lit(col(rbox((.32, 1.93, -.05), (.24, .32, .5), .09, 'fish'), (.97, .82, .30) if c[0] < .6 else (.40, .66, .22)), 1)]
def gunkan(k=0):      # nori wall with salmon roe, 1.9 high, 3.6 x 2.4
    e = lambda r, y: [(1.75 * r * cos(a) * (1 + .12 * sin(a) ** 2), y, 1.2 * r * sin(a)) for a in np.linspace(0, TAU, 25)[:-1]]; out = [loft([e(1, 0), e(1.02, 1.9)], 'nori', 40), lit(col(loft([e(.97, 1.5), e(.93, 2.0), e(.6, 2.16)], 'rice', 40), (1, .55, .25)), .9)]; g = np.random.default_rng(k + 8)
    for i in range(34):
        r = math.sqrt((i + .5) / 34) * .92; a = i * 2.4; x, z = 1.72 * r * cos(a), 1.16 * r * sin(a); out.append(lit(col(ball((x, 2.28 - .28 * r * r + g.uniform(-.04, .08), z), .29, 'wet', 7, 5), np.array((1., .42, .08)) * g.uniform(.86, 1.08)), 1))
    return out
def inari(k=0):      # fried tofu pocket, 4 x 2 x 2.4
    f = Field((-2.3, 2.3), (-.1, 2.4), (-1.5, 1.5), .09); d = f.box((0, 1.02, 0), (1.95 - .12 * f.Y, .98, 1.16 - .10 * f.Y), .5) + .05 * wob(f.X + k, f.Y, f.Z, 2.4) + .03 * np.sin(f.X * 5 + 3 * np.sin(f.Z * 3)); fold = np.abs(f.Y - 1.1 - .2 * np.sin(f.X * 1.2)) - .05; d = smax(d, -np.maximum(fold, 1.02 - np.abs(f.Z)), .08); c = np.array((.80, .50, .18)); p = solid(f, np.maximum(d, .02 - f.Y), 'food', 420, sym=False, longest=1.); return [p.tint(lambda x, y, z: lay(np.tile(c, (len(x), 1)) * (1 + .16 * wob(x, y, z, 3.))[:, None], (.55, .28, .08), .5 * step(1.4, 2.0, y) * step(-.2, .5, wob(x, y, z, 1.7))))]
def dish(kind):      # what stands on a plate of the belt: two pieces (rolls: six), relative to the plate's centre
    y = 1.13; out = []
    if kind == 'maki':
        for k in range(6): a = k / 6 * TAU; out += at(maki((.86, .24, .16) if k % 2 == 0 else (.36, .62, .20)), 2.6 * cos(a), y, 2.6 * sin(a), ry=k * 1.1)
    else:
        fn = dict(gunkan=gunkan, inari=inari).get(kind) or (lambda k: nigiri(kind, k))
        for k, z in enumerate((-1.75, 1.75)): out += at(fn(k), .15 * (1 - 2 * k), y, z, ry=.07 * (1 - 2 * k))
    if kind in ('salmon', 'tuna', 'shrimp'):      # garnish: a shiso leaf's tip and a dab of wasabi
        out += [lit(col(ball((-3.55, y + .28, .1), .5, 'food', 9, 6, (1, .8, 1.1)), WAS), .95)]
    return out
def plate():      # belt plate, 6.6 radius, well at 1.12; outside and rim in the instance's colour
    p = lathe([(0, 3.2), (0, 3.6), (.12, 3.72), (.45, 3.72), (.62, 3.6), (.78, 4.6), (1.25, 5.8), (1.70, 6.5), (1.88, 6.62), (2.02, 6.52), (1.98, 6.3), (1.68, 5.75)], 'glazec', 40, 'y', angle=50); q = lathe([(1.68, 5.76), (1.36, 5.0), (1.17, 4.2), (1.12, 3.2), (1.12, 0)], 'glaze', 40, 'y', angle=50); return [p, lit(col(q, (.96, .94, .89)), 1), lit(lathe([(1.45, 5.24), (1.47, 5.2), (1.43, 5.08), (1.40, 5.05)], 'glazec', 40, 'y', angle=60), 1)]


# ------------------------------------------------------------------ crockery
def teacup():      # yunomi of 3.7 radius, 8.3 high, tea at 6.9; body in the instance's colour with a pale glaze run
    n = 28; t = np.linspace(0, TAU, n + 1); outp = lathe([(0, 2.7), (0, 3.0), (.35, 3.05), (.45, 3.3), (1.3, 3.55), (2.0, 3.62), (2.2, 3.56), (2.45, 3.62), (3.3, 3.66), (3.5, 3.60), (3.75, 3.66), (5.0, 3.7)], 'glazec', n, 'y', angle=60)
    drip = [[(3.70 * cos(a), 5.0 - .38 * (.5 + .5 * sin(a * 5 + 1)) * (.6 + .4 * sin(a * 2)) - .1, 3.70 * sin(a)) for a in t], [(3.735 * cos(a), 5.3, 3.735 * sin(a)) for a in t], [(3.76 * cos(a), 8.1, 3.76 * sin(a)) for a in t], [(3.64 * cos(a), 8.32, 3.64 * sin(a)) for a in t], [(3.44 * cos(a), 8.2, 3.44 * sin(a)) for a in t], [(3.34 * cos(a), 6.7, 3.34 * sin(a)) for a in t]]
    p = grid_part(drip, 'glaze', 50); q = p.V[p.F]; nn = np.cross(q[:, 1] - q[:, 0], q[:, 2] - q[:, 0]); m = q.mean(1); s = m[:, 1] < 7.5; s &= np.hypot(m[:, 0], m[:, 2]) > 3.6; p = p if (nn[s][:, 0] * m[s][:, 0] + nn[s][:, 2] * m[s][:, 2]).sum() > 0 else grid_part(drip, 'glaze', 50, True)
    return [outp, col(p, (.95, .92, .85)), lit(col(lathe([(6.92, 3.40), (6.90, 3.2), (6.90, 0)], 'wet', n, 'y'), (.58, .64, .22)).tint(lambda x, y, z: lay(np.tile((.60, .66, .24), (len(x), 1)), (.36, .42, .10), .7 * step(3.0, 1.0, np.hypot(x - .6, z + .5)))), .95)]
def soydish():      # 4.7 radius, 1.25 high, soy in it and a dab of wasabi on the rim
    b = lathe([(0, 3.0), (0, 3.4), (.2, 3.5), (.3, 3.75), (.75, 4.5), (1.12, 4.72), (1.26, 4.68), (1.2, 4.5), (.85, 4.15), (.62, 3.75)], 'glazec', 36, 'y', angle=55); f = Field((-1.2, 1.2), (-.1, 1.3), (-1.2, 1.2), .08); d = f.ball((0, .2, 0), 1, (.95, .62, .8)) + .06 * wob(f.X, f.Y, f.Z, 4.)
    return [b, lit(col(lathe([(.74, 3.98), (.72, 3.8), (.72, 0)], 'wet', 36, 'y'), (.10, .045, .02)), 1), col(solid(f, np.maximum(d, -f.Y), 'food', 170, sym=False, longest=.8), WAS).moved(G0, (2.6, .62, 1.4))]
def garidish():      # pickled ginger, folded slices
    out = [col(lathe([(0, 2.3), (0, 2.7), (.6, 3.2), (1.35, 3.42), (1.48, 3.35), (1.4, 3.18), (.7, 2.9), (.5, 0)], 'glaze', 30, 'y', angle=50), (.90, .88, .82))]; g = np.random.default_rng(6)
    for i in range(13): a = i * 2.4; r = 1.75 * math.sqrt((i + .3) / 13); ph = g.uniform(0, 6); rows = [[(u * 1.25, .16 * sin(u * 5 + ph) + .20 * sin(v * 3.5 + ph) + .35 * u * u, v * .85 * math.sqrt(max(.05, 1 - u * u * .8))) for u in np.linspace(-1, 1, 7)] for v in np.linspace(-1, 1, 5)]; out += [q.moved(rot('y', g.uniform(0, 6)) @ rot('x', g.uniform(-.35, .35)), (r * cos(a), .95 + .55 * (1 - r / 1.8) + .035 * i, r * sin(a))) for q in two(rows, 'fish', GAR * g.uniform(.93, 1.05), (0, .035, 0), 60)]
    return out
def sakeset():      # lacquer tray 16 x 10 with a flask and two cups
    R = np.array((.60, .07, .06)); K_ = np.array((.10, .04, .035)); out = [lit(col(rbox((0, .30, 0), (15.4, .5, 9.4), .2, 'lacq', 2), R), .8)] + [col(rbox(c, s, .28, 'lacq', 2), K_) for c, s in (((0, .65, 4.75), (16.2, 1.2, .55)), ((0, .65, -4.75), (16.2, 1.2, .55)), ((7.85, .65, 0), (.55, 1.2, 9.8)), ((-7.85, .65, 0), (.55, 1.2, 9.8)))]
    C = (.92, .89, .83); fl = col(lathe([(0, 2.2), (0, 2.6), (.5, 3.2), (3.0, 3.6), (5.2, 3.45), (6.6, 2.9), (8.0, 1.8), (9.0, 1.15), (10.0, 1.02), (10.8, 1.4), (11.1, 1.5), (11.2, 1.35), (10.6, .95), (9.6, .8), (9.5, 0)], 'glaze', 32, 'y', (-4, .55, 0), 60), C); fl = paint(fl, C, [(lambda x, y, z: y - 6.65, (.16, .24, .46), .12), (lambda x, y, z: y - 5.95, (.16, .24, .46), .12), (lambda x, y, z: 2.6 - y + .5 * np.sin(np.arctan2(z, x + 4) * 5), (.30, .40, .56))]); out.append(fl)
    for x, z in ((2.5, -2), (6, 2)): out += [col(lathe([(0, .9), (0, 1.15), (.4, 1.25), (1.4, 1.75), (2.35, 1.95), (2.45, 1.88), (2.35, 1.78), (1.75, 1.6)], 'glaze', 24, 'y', (x, .55, z), 55), C), lit(col(lathe([(1.90, 1.70), (1.88, 1.6), (1.88, 0)], 'wet', 24, 'y', (x, .55, z)), (.95, .92, .80)), 1), lit(col(lathe([(1.0, 1.60), (1.02, 1.63), (1.18, 1.72), (1.2, 1.70)], 'glaze', 24, 'y', (x, .55, z)), (.16, .24, .46)), 1)]
    return out
def kyusu():      # teapot with a side handle (-X) and a spout (+X), 8.6 radius, 12 high
    C = np.array((.30, .20, .165)); f = Field((-9.4, 9.4), (-.2, 10.4), (-9.4, 9.4), .24); q = np.hypot(f.X, f.Z); body = (np.sqrt((q / 8.6) ** 2 + ((f.Y - 5.0) / 4.9) ** 2) - 1) * 4.8; body = smin(body, np.maximum(q - 4.9, np.abs(f.Y - 9.2) - .5), .5); d = np.maximum(body, .0 - f.Y) + .035 * np.sin(f.Y * 9)
    out = [col(solid(f, d, 'any', 1500, sym=False, longest=2.6), C).tint(lambda x, y, z: np.tile(C, (len(x), 1)) * (1 + .10 * wob(x, y, z, .8))[:, None])]
    out += [col(lathe([(9.6, 4.75), (9.75, 4.8), (10.1, 4.6), (10.5, 3.6), (10.75, 2.0), (10.85, .9), (11.0, .7), (11.3, .75), (11.8, 1.1), (12.15, .95), (12.3, 0)], 'any', 32, 'y', angle=50), C * 1.12), col(tube([(6.6, 4.6, 0), (9.0, 5.8, 0), (11.0, 8.0, 0), (12.3, 10.2, 0)], [2.2, 1.55, 1.05, .85], 'any', 14, caps=False), C), lit(col(disc(.62, 0, 'any', 12, 'y').moved(rot('z', -.52), (12.32, 10.2, 0)), (.03, .02, .02)), 1)]
    return out + [col(lathe([(-17.2, 0), (-17.1, 1.35), (-16.6, 1.75), (-13, 1.45), (-9.0, 1.3), (-7.6, 1.7)], 'any', 18, 'x', (0, 6.1, 0), 50), C), lit(col(disc(.9, .02, 'any', 14, 'x').moved(np.diag([-1., 1, -1]), (-17.2, 6.1, 0)), (.05, .03, .03)), 1)]
def handbowl(): return [col(lathe([(0, 3.2), (0, 3.7), (.5, 3.9), (.6, 4.2), (2.2, 5.3), (3.6, 5.72), (3.75, 5.6), (3.5, 5.35), (2.7, 5.05)], 'glaze', 34, 'y', angle=55), (.17, .24, .42)), lit(col(lathe([(2.86, 5.12), (2.84, 4.9), (2.84, 0)], 'wet', 34, 'y'), (.66, .76, .78)), 1)]
def misobowl():      # lacquer bowl with its lid, 5 radius, 7.7 high
    R, K_ = np.array((.55, .07, .05)), np.array((.12, .045, .035)); q = col(lathe([(0, 2.1), (0, 2.6), (.75, 2.7), (.85, 3.0), (2.6, 4.5), (4.3, 5.0), (4.5, 4.95)], 'lacq', 36, 'y', angle=50), K_); l = col(lathe([(4.25, 5.05), (4.35, 5.14), (4.6, 5.1), (5.8, 4.5), (6.6, 3.3), (6.85, 1.9), (6.95, 1.6), (7.55, 1.75), (7.7, 1.65), (7.6, 1.45), (7.05, 1.25), (7.0, 0)], 'lacq', 36, 'y', angle=50), R); out = [q, l]
    for i in range(5): a = -.6 + i * .3; out.append(lit(col(ball((0, 0, 0), .42, 'lacq', 8, 3, (1, .10, .62)).moved(rot('y', -a) @ rot('z', -.52), (4.15 * cos(a), 6.02, 4.15 * sin(a))), (.92, .72, .28)), 1))
    return out
def chopsticks():      # a pair on its rest at +X, 23 long, points at +X; the rest in the instance's colour
    out = [at([loft([[(x, y, z) for y, z in ((0, -.75), (.55, -.72), (.95 - .3 * (1 - abs(x) / 1.7) ** .7, -.4), (.95 - .3 * (1 - abs(x) / 1.7) ** .7, .4), (.55, .72), (0, .75))] for x in np.linspace(-1.7, 1.7, 7)], 'glazec', 50)], x=6, ry=PI / 2)[0]]
    for s in (-1, 1): z = lambda x: s * (.62 - .013 * (x + 11)); L = [(-11.6, 1.02, z(-11.6)), (-6, 1.06, z(-6)), (6, 1.14, z(6)), (11.6, 1.17, z(11.6))]; out += [lit(col(tube(L[:2] + L[2:3], [.42, .42, .32], 'lacq', 8), (.55, .10, .07)), .92), lit(col(tube(L[2:], [.32, .20], 'lacq', 8), (.10, .06, .05)), .95)] + [lit(col(tube([(x, 1.045, z(x)), (x + .5, 1.05, z(x + .5))], .435, 'lacq', 8), (.90, .70, .28)), 1) for x in (-7.4, -6.4)]
    return out


# ------------------------------------------------------------------ at the seats
def tap():      # hot water tap, 9.6 high, spout towards +Z
    out = [lathe([(0, 2.6), (.5, 2.6), (.75, 2.45), (1.1, 1.7), (1.3, 1.32)], 'steel', 24, 'y', angle=40), lathe([(1.3, 1.25), (6.6, 1.25), (6.8, 1.4)], 'steel', 22, 'y'), rbox((0, 7.6, 1.1), (2.7, 1.9, 5.0), .7, 'steel', 3), lathe([(5.4, .42), (5.45, .62), (6.8, .62)], 'steel', 14, 'y', (0, 0, 2.9), 40), lit(col(disc(.4, .0, 'any', 10, 'y').moved(np.diag([1., -1, -1]), (0, 5.42, 2.9)), (.04, .04, .05)), 1)]
    return out + [col(lathe([(8.5, 1.05), (8.6, 1.15), (9.1, 1.15), (9.35, .95), (9.4, 0)], 'plast', 20, 'y', (0, 0, -.1), 40), (.85, .16, .12)), lit(col(rbox((0, 1.35 + 6.25, 3.62), (1.3, .7, .1), .05, 'plast'), (.85, .16, .12)), 1), lit(col(rbox((0, 4.2, 1.28), (.9, 2.4, .08), .04, 'plast'), (.94, .93, .90)), 1)]
def tablet():      # stand and frame; the screen (19.4 x 12.6, tilted by .45) comes from the game
    out = [col(rbox((0, .35, 0), (8.6, .7, 7.2), .3, 'dark', 2), MAT['dark'][0]), lit(tube([(0, .6, -1.6), (0, 3.6, -2.2), (0, 7.6, -1.5)], [1.0, .75, .75], 'steel', 12), .85), lathe([(-1.6, 0), (-1.6, .9), (1.6, .9), (1.6, 0)], 'steel', 14, 'x', (0, 8.0, -1.35), 40)]; M = rot('x', -.45); t = np.array((0, 10.2, -.3)); f = Field((-11, 11), (-7.5, 7.5), (-.8, .8), .16); d = f.box((0, 0, 0), (10.55, 7.05, .5), .42); d = np.maximum(d, -np.maximum(np.maximum(np.abs(f.X) - 9.78, np.abs(f.Y) - 6.38), .44 - f.Z))
    return out + [solid(f, d, 'dark', 520, sym=False, longest=9.).moved(M, t)] + [lit(p.moved(M, t), 1) for p in [col(lathe([(.50, .24), (.52, .18), (.52, 0)], 'wet', 10, 'z', (0, 6.7, 0)), (.05, .08, .14)), col(rbox((10.6, 3.0, 0), (.16, 1.6, .3), .06, 'steel'), (.6, .62, .65))]]
def callbutton():      # 6 x 4.4
    W = np.array((.95, .94, .91)); return [col(rbox((0, 1.15, 0), (6, 2.3, 4.4), .7, 'plast', 3), W), lit(col(lathe([(2.2, 1.75), (2.45, 1.7), (2.5, 1.5)], 'plast', 22, 'y', (-1, 0, 0), 40), W * .82), 1), col(lathe([(2.3, 1.45), (2.85, 1.42), (3.02, 1.2), (3.08, 0)], 'plast', 22, 'y', (-1, 0, 0), 40), (.86, .15, .11)), lit(col(lathe([(2.28, .62), (2.45, .6), (2.52, .4), (2.54, 0)], 'plast', 14, 'y', (1.8, 0, 0), 40), (.20, .78, .38)), 1)] + [lit(col(tube([(-1 + .55 * cos(a), 3.07, .55 * sin(a)) for a in np.linspace(-.9, PI + .9, 9)], .09, 'plast', 5), W), 1), lit(col(ball((-1, 3.08, .62), .14, 'plast', 6, 4), W), 1)]
def caddy():      # wooden tray 18 x 8 with two soy bottles, a box of chopsticks, a tea tin
    out = [rbox((0, .5, 0), (17.6, .8, 7.6), .15, 'dwood', 2)] + [rbox(c, s, .16, 'dwood', 2) for c, s in (((0, 1.2, 3.85), (18.2, 2.2, .5)), ((0, 1.2, -3.85), (18.2, 2.2, .5)), ((8.95, 1.6, 0), (.5, 3.0, 8.1)), ((-8.95, 1.6, 0), (.5, 3.0, 8.1)))]
    for x in (-6.2, -1.9):
        out += [col(lathe([(0, 1.7), (.1, 2.0), (.4, 2.08), (4.2, 2.08), (4.5, 2.02)], 'wet', 24, 'y', (x, .9, 0), 45), (.115, .05, .022)), col(lathe([(4.45, 2.02), (5.8, 2.0), (7.2, 1.45), (8.2, 1.05), (8.7, 1.0)], 'wet', 24, 'y', (x, .9, 0), 50), (.80, .85, .86)), col(lathe([(8.5, 1.2), (8.6, 1.3), (9.6, 1.25), (10.3, 1.0), (10.6, .5), (10.65, 0)], 'plast', 22, 'y', (x, .9, 0), 40), (.86, .15, .11)), col(tube([(x + .7, 10.6, 0), (x + 1.6, 11.0, 0), (x + 2.0, 10.9, 0)], [.45, .32, .26], 'plast', 9), (.86, .15, .11)), lit(col(lathe([(1.4, 2.10), (1.42, 2.13), (3.4, 2.13), (3.42, 2.10)], 'flat', 24, 'y', (x, .9, 0), 40), (.95, .91, .80)), 1), lit(col(lathe([(1.7, 2.14), (1.72, 2.15), (2.2, 2.15), (2.22, 2.14)], 'flat', 24, 'y', (x, .9, 0), 40), (.78, .14, .10)), 1)]
    out += [lit(_bx((3, 3.1, s * 2.25), (4.8, 4.6, .4), 'hinoki'), .92) for s in (-1, 1)] + [lit(_bx((3 + s * 2.2, 3.1, 0), (.4, 4.6, 4.2), 'hinoki'), .92) for s in (-1, 1)] + [lit(col(_bx((3, 3.4, 0), (4.1, .1, 4.1), 'flat'), (.16, .09, .05)), .5)]; g = np.random.default_rng(12)
    for i in range(16): x, z = 1.5 + (i % 4) * 1.0 + g.uniform(-.15, .15), -1.5 + (i // 4) * 1.0 + g.uniform(-.15, .15); h = g.uniform(8.0, 9.2); out += [lit(col(tube([(x, 3.0, z), (x + g.uniform(-.3, .3), h, z + g.uniform(-.3, .3))], [.26, .30], 'flat', 6), np.array((.87, .70, .46)) * g.uniform(.9, 1.06)), .85)]
    G = np.array((.22, .40, .22)); return out + [col(lathe([(.9, 1.85), (1.0, 2.0), (5.9, 2.0), (6.0, 2.08), (6.2, 2.08), (6.3, 2.0), (7.5, 2.0), (7.75, 1.75), (7.8, 0)], 'lacq', 24, 'y', (6.9, 0, 0), 40), G), lit(col(lathe([(2.2, 2.02), (2.22, 2.05), (4.9, 2.05), (4.92, 2.02)], 'flat', 24, 'y', (6.9, 0, 0), 40), (.93, .88, .74)), 1), lit(col(ball((6.9, 3.55, 2.0), .75, 'flat', 12, 4, (1, 1, .12)), (.78, .14, .10)), 1)]
def oshibori():      # rolled wet towel in its basket, 13 x 6
    out = [rbox((0, .35, 0), (12.4, .5, 5.4), .2, 'hinoki', 2)]; ring_ = lambda y, k: [(6.4 * k * np.sign(cos(a)) * abs(cos(a)) ** .5, y, 3.0 * k * np.sign(sin(a)) * abs(sin(a)) ** .5) for a in np.linspace(0, TAU, 33)[:-1]]
    for i in range(4): out.append(lit(col(tube(ring_(.5 + i * .42, .94 + .02 * i), .27, 'any', 6, closed=True), np.array((.66, .47, .25)) * (1 + .12 * (i % 2))), .95))
    out += [lit(col(tube([(p[0] * .97, .25, p[2] * .97), (p[0] * 1.03, 2.1, p[2] * 1.03)], .15, 'any', 5), (.54, .36, .18)), .95) for p in ring_(0, .97)[::2]]
    f = Field((-5.9, 5.9), (.4, 5.4), (-2.5, 2.5), .13); q = np.hypot(f.Y - 2.85, f.Z); a = np.arctan2(f.Z, f.Y - 2.85); d = np.maximum(q - 2.02 - .10 * (a / PI), np.abs(f.X) - 5.4) + .035 * wob(f.X, f.Y, f.Z, 2.); d = smax(d, -(np.maximum(np.abs(np.mod(q - a / TAU * .52, .52) - .26) - .05, 5.15 - np.abs(f.X))), .04); T_ = np.array((.96, .955, .93)); p = solid(f, d, 'cloth', 1300, sym=False, longest=2.2); return out + [paint(p, T_, [(lambda x, y, z: x - 3.6, (.18, .25, .44), .5), (lambda x, y, z: x - 2.75, (.18, .25, .44), .1)])]
def isshobin():      # big sake bottle, 5.4 radius, 40 high; the label (5.45 radius, 7.5 to 16.5) comes from the game
    out = [col(lathe([(0, 4.6), (.1, 5.1), (.6, 5.38), (22, 5.38), (24.0, 5.1), (27, 3.8), (30, 2.65), (33, 2.1), (36.6, 1.9)], 'wet', 36, 'y', angle=45), (.20, .085, .035)), col(lathe([(35.2, 2.02), (35.4, 2.2), (37.0, 2.2), (37.3, 2.35), (38.4, 2.35), (38.8, 2.15), (39.0, 0)], 'plast', 28, 'y', angle=40), (.80, .64, .30))]
    out += [lit(col(tube([(2.3 * cos(a), 34.2 + .1 * sin(3 * a), 2.3 * sin(a)) for a in np.linspace(0, TAU, 17)[:-1]], .34, 'any', 6, closed=True), (.72, .10, .10)), .95)] + [lit(col(tube([(.3 * s, 34.2, 2.5), (.9 * s, 31.5, 3.2), (.5 * s, 28.0, 4.2)], [.26, .24, .30], 'any', 6), (.72, .10, .10)), .95) for s in (-1, 1)]
    return out + [lit(col(lathe([(18.4, 5.40), (18.42, 5.43), (20.4, 5.43), (20.42, 5.40)], 'flat', 36, 'y', angle=40), (.72, .10, .10)), 1)]
def masu():      # wooden measure 7 x 7, filled
    out = []
    for i in range(4): a = i * PI / 2; out.append(lit(rbox((3.2, 3.25, .3), (.62, 6.5, 6.4), .08, 'hinokiy', 2).moved(rot('y', a)), .95))
    out += [lit(_bx((0, .5, 0), (6, .6, 6), 'hinoki'), .8), lit(col(_bx((0, 5.6, 0), (5.8, .1, 5.8), 'wet'), (.93, .89, .72)), .95)]; return out + [lit(col(slab([(1.05 * cos(a), 1.05 * sin(a)) for a in np.linspace(0, TAU, 21)[:-1]], 0, .05, 'flat', .02).moved(rot('x', PI / 2), (0, 3.4, 3.5)), (.70, .12, .08)), 1)]


# ------------------------------------------------------------------ the chef's side
def board():      # cutting board 46 x 27 x 2.6 with the knife, a salmon and a tuna block, slices and a cloth; as in the game: centre at the origin
    out = [rbox((0, 1.3, 0), (46, 2.6, 27), .55, 'hinoki', 2)] + [lit(col(_bx((22.98 * s, 1.3, 0), (.06, 1.7, 26), 'flat', skip=()), (.70, .52, .31)), .9) for s in (-1, 1)]
    K_ = []; P = [(0, -1.5), (24.5, -1.5), (27.5, -1.0), (29.6, 1.15), (26, 1.45), (0, 1.55)]; n = 14; rows = []
    for u in np.linspace(0, 1, n): x = 29.4 * u; back = 1.55; edge = -1.5 + 2.65 * max(0, (u - .78) / .22) ** 2; rows.append([(x, .10, edge), (x, .16 + .18 * (1 - u * .4), edge + .9 * (back - edge) / 3.05), (x, .20 + .22 * (1 - u * .4), back), (x, .02, back), (x, .06, edge)])
    K_.append(loft(rows, 'steel', 25)); K_ += [col(lathe([(-14.0, 0), (-13.9, .95), (-13.5, 1.1), (-1.6, 1.0), (-1.5, 1.0)], 'hinoki', 10, 'x', (0, .95, 0), 40), (.88, .75, .54)), lathe([(-1.6, 1.08), (-1.5, 1.16), (-.1, 1.12), (0, .9), (0, 0)], 'dark', 10, 'x', (0, .95, 0), 40)]; M = rot('y', .18); out += [lit(p.moved(M, (-6.2, 2.62, 7.4)), p.lit) for p in K_]
    f = Field((-7.2, 7.2), (-.2, 3.8), (-3.4, 3.4), .15); d = f.box((0, 1.65, 0), (6.4 - .25 * f.Y, 1.62, 2.75 - .18 * f.Y), .55) + .05 * wob(f.X, f.Y, f.Z, 1.3); p = solid(f, d, 'fish', 900, sym=False, longest=2.); p = paint(p, SAL, [(lambda x, y, z, c=c: x * .80 + .55 * np.sqrt((z - .3) ** 2 + .3) + .25 * y - c, (1., .83, .69), .13) for c in np.arange(-4.6, 7.6, 1.35)]); out.append(p.moved(rot('y', -.1), (6, 2.6, -4.5)))
    f = Field((-5.7, 5.7), (-.2, 3.6), (-2.9, 2.9), .14); d = f.box((0, 1.55, 0), (4.95, 1.52, 2.3), .45) + .05 * wob(f.X, f.Y, f.Z, 1.6); p = solid(f, d, 'fish', 420, sym=False, longest=2.2); out.append(p.tint(lambda x, y, z: np.tile(TUN, (len(x), 1)) * (1 + .20 * np.sin(x * 2.4 + z) * np.sin(y * 2 + x * .8))[:, None]).moved(rot('y', .15), (-9, 2.6, -5)))
    for i in range(3): out += [p.moved(rot('y', .12 * i - .1) @ rot('x', -.18), (15.6 + i * 1.75, 1.55 + .22 * i, -4.6 + .3 * i)) for p in at(topping('salmon', i), ry=PI / 2)]
    return out
def geta():      # serving board 28 x 13 with four nigiri, wasabi and ginger
    out = [rbox((0, 3.0, 0), (28, 1.5, 13), .3, 'cedar', 2)] + [rbox((s, 1.15, 0), (2, 2.3, 12), .25, 'cedar', 2) for s in (-9, 9)]
    for i, k in enumerate(('salmon', 'tuna', 'tamago', 'shrimp')): out += at(nigiri(k, i), -9 + i * 5.6, 3.76, .3, ry=PI / 2 - .12)
    f = Field((-1.6, 1.6), (-.1, 1.3), (-1.9, 1.9), .10); d = f.ball((0, .1, 0), 1, (1.35, 1.0, 1.6)) + .08 * wob(f.X, f.Y, f.Z, 3.); out.append(col(solid(f, np.maximum(d, -f.Y), 'food', 220, sym=False), WAS).moved(G0, (11, 3.76, 3))); g = np.random.default_rng(2)
    for i in range(8): ph = g.uniform(0, 6); rows = [[(u * 1.2, .15 * sin(u * 5 + ph) + .3 * u * u, v * .8 * math.sqrt(max(.05, 1 - u * u * .8))) for u in np.linspace(-1, 1, 6)] for v in np.linspace(-1, 1, 4)]; out += [q.moved(rot('y', g.uniform(0, 6)), (11 + g.uniform(-.9, .9), 3.95 + i * .11, -3 + g.uniform(-.9, .9))) for q in two(rows, 'fish', GAR * g.uniform(.93, 1.05), (0, .035, 0), 60)]
    return out
def hangiri():      # rice tub, 15.2 radius, 8.6 high, staves with copper hoops, rice and a paddle
    out = []; n = 24
    for i in range(n): a0, a1 = i / n * TAU + .006, (i + 1) / n * TAU - .006; out.append(lit(lathe([(.2, 14.6), (0, 14.8), (.1, 15.0), (8.3, 15.3), (8.6, 15.15), (8.6, 14.3), (8.4, 14.15), (5.2, 14.0)], 'hinokiy', 3, 'y', (0, 0, 0), 45, a0, a1).tint(lambda x, y, z, k=1 + .09 * sin(i * 5.3): np.tile(np.array(MAT['hinokiy'][0]) * k, (len(x), 1))), .92))
    out += [lathe([(y - .5, 15.0 + y * .036), (y - .45, 15.38 + y * .036), (y + .45, 15.38 + y * .036), (y + .5, 15.0 + y * .036)], 'copper', 48, 'y', angle=40) for y in (2, 6.5)]
    f = Field((-14.4, 14.4), (3.8, 9.0), (-14.4, 14.4), .32); q = np.hypot(f.X, f.Z); h = 6.4 + .9 * np.cos(np.clip(q / 14, 0, 1) * 1.5) + .40 * wob(f.X, f.Y * 0, f.Z, .35) - 1.5 * np.exp(-(((f.X - 6.5) / 4) ** 2 + ((f.Z - 5) / 5) ** 2)); d = np.maximum(np.maximum(f.Y - h, q - 14.15), 4.6 - f.Y) * .8 + .10 * np.sin(f.X * 3.1 + np.sin(f.Z * 2.3) * 2) * np.sin(f.Z * 3.4); out.append(solid(f, d, 'rice', 1900, sym=False, longest=2.6)); g = np.random.default_rng(9)
    for i in range(70): r = 13.4 * math.sqrt(g.uniform()); a = g.uniform(0, TAU); x, z = r * cos(a), r * sin(a); y = 6.4 + .9 * cos(min(1, r / 14) * 1.5) - 1.5 * math.exp(-(((x - 6.5) / 4) ** 2 + ((z - 5) / 5) ** 2)); out.append(lit(col(ball((0, 0, 0), .38, 'rice', 5, 3, (1, .42, .42)).moved(rot('y', g.uniform(0, 6)) @ rot('z', g.uniform(-.5, .5)), (x, y + .12, z)), (1, .99, .96)), 1))
    pad = [[(w * u, .30 * (1 - u * u) * (s > 0) - .18, z) for s in (1, -1) for u in (np.linspace(-1, 1, 7) if s > 0 else np.linspace(1, -1, 7))] for z, w in ((-4.6, 1.5), (-4.2, 2.1), (-2.5, 2.5), (1.5, 2.4), (3.6, 1.5), (5.0, .8), (16.5, .72), (17.4, .5))]; return out + [lit(col(loft(pad, 'hinoki', 45), (.90, .76, .53)).moved(rot('y', .62) @ rot('x', -.24), (4.2, 7.2, 3.6)), .95)]
def makisu():      # bamboo mat 22 x 22 with a roll in the making: nori with rice, the front lifted over the roll
    out = []; n = 31
    for i in range(n): x = -10.8 + i * .72; out.append(lit(col(tube([(x, .32, -10.8), (x, .32, 10.8)], .34, 'any', 6), np.array((.80, .70, .42)) * (1 + .12 * sin(i * 2.7))), .95))
    out += [lit(col(tube([(-10.9 + j * .72, .62 + .05 * (j % 2), z) for j in range(31)], .09, 'any', 4), (.88, .85, .74)), 1) for z in (-8.5, -3, 3, 8.5)]
    out.append(lit(_bx((2.2, .74, 0), (13.5, .10, 15.5), 'nori', skip=()), 1)); f = Field((-3.2, 9.0), (.6, 1.8), (-7.9, 7.9), .16); d = f.box((3.0, 1.0, 0), (5.2, .30, 7.4), .25) + .07 * wob(f.X, f.Y, f.Z, 2.4) + .05 * np.sin(f.X * 6 + np.sin(f.Z * 5) * 2) * np.sin(f.Z * 6); out.append(solid(f, d, 'rice', 640, sym=False, longest=2.2))
    out += [lit(col(rbox((1.6 + d_, 1.5, 0), (w, .6, 14.6), .2, 'fish'), c), .95) for d_, w, c in ((-.5, .9, SAL), (.5, .7, (.42, .66, .22)), (1.3, .6, TAM))]
    q = lathe([(-7.7, 2.05), (-7.6, 2.25), (7.6, 2.25), (7.7, 2.05)], 'nori', 24, 'z', (-6.2, 2.9, 0), 40); return out + [q] + [lit(p.moved(np.diag([1., 1, 1]) if s > 0 else rot('y', PI), (-6.2, 2.9, s * 7.7)), 1) for s in (-1, 1) for p in [lathe([(0, 2.06), (.07, 1.9), (.09, .8), (.05, 0)], 'rice', 20, 'z'), col(rbox((-.25, 0, .1), (.7, .7, .14), .06, 'fish'), SAL), col(rbox((.45, .1, .1), (.45, .8, .14), .06, 'fish'), (.42, .66, .22))]]
def wasabiroot():      # grater, root and a heap of fresh wasabi; placed as in the game (origin at the grater)
    out = [rbox((0, .45, 0), (4.4, .5, 12.6), .2, 'steel', 2), rbox((0, .45, 8.6), (1.7, .45, 5), .2, 'steel', 2)] + [lit(_bx((-1.6 + i * .53, .76, -4.6 + j * .72), (.20, .16, .20), 'steel'), 1) for i in range(7) for j in range(11)]
    f = Field((-5.6, 6.8), (-1.6, 2.0), (-1.9, 1.9), .12); q = np.hypot(f.Y, f.Z); r = 1.10 + .10 * f.X * .5 + .16 * np.sin(f.X * 4.2 + np.arctan2(f.Z, f.Y)) ** 2; d = np.maximum(q - r, np.abs(f.X - .3) - 5.0); d = smin(d, d + 9, .1) + .05 * wob(f.X, f.Y, f.Z, 2.6); G = np.array((.45, .60, .26)); p = solid(f, d, 'food', 760, sym=False, longest=1.4).tint(lambda x, y, z: lay(np.tile(G, (len(x), 1)) * (1 + .18 * wob(x, y, z, 2.))[:, None], (.30, .36, .14), .7 * step(.5, .9, np.sin(x * 4.2 + np.arctan2(z, y)) ** 2))); out.append(p.moved(rot('y', -.1), (5.6, 1.25, 3)))
    for i in range(6): a = i * 1.05; out.append(lit(col(tube([(10.4, 1.5, 3), (12.2, 2.0 + .7 * cos(a), 3 + .9 * sin(a)), (13.6, 2.2 + 1.4 * cos(a), 3 + 1.9 * sin(a))], [.42, .3, .22], 'food', 6), (.46, .66, .28)), .9))
    f = Field((-2.2, 2.2), (-.1, 1.8), (-2.2, 2.2), .12); d = f.ball((0, .1, 0), 1, (1.7, 1.35, 1.6)) + .10 * wob(f.X, f.Y, f.Z, 3.); return out + [col(solid(f, np.maximum(d, -f.Y), 'food', 260, sym=False), WAS).moved(G0, (0, .7, -3.0))]
def tamagoboard():      # rolled omelette, one end cut; 16 x 8
    out = [rbox((0, .6, 0), (16, 1.2, 8), .25, 'cedar', 2)]
    for i in range(5):
        x, dx, tilt = [(-3.2, 7.2, 0), (2.0, 1.5, 0), (3.9, 1.5, -.12), (5.6, 1.4, -.35), (7.0, 1.3, -1.25)][i]; f = Field((-dx / 2 - .3, dx / 2 + .3), (-.2, 2.9), (-3.0, 3.0), .10); d = f.box((0, 1.3, 0), (dx / 2, 1.28, 2.55), .32) + .03 * wob(f.X, f.Y, f.Z, 2.); p = solid(f, d, 'food', 420 if i == 0 else 240, sym=False, longest=1.8)
        q = lambda y, z: np.maximum(np.abs(y - 1.3) * 1.95, np.abs(z)); p.tint(lambda x_, y, z, dx=dx: lay(lay(np.tile(TAM, (len(x_), 1)), (.80, .52, .12), .55 * step(2.45, 2.6, y) * (.5 + .5 * np.sin(x_ * 2 + z))), (.86, .60, .14), .7 * step(dx / 2 - .12, dx / 2, np.abs(x_)) * step(.70, .95, .5 + .5 * np.cos(q(y, z) * 7.5)))); out.append(p.moved(rot('z', tilt), (x, 1.2 + (0 if i < 3 else .1 * i - .25), 0)))
    return out + [lit(col(tube([(-7.3, 1.45, 3.4), (7.4, 1.45, 3.1)], [.28, .16], 'any', 7), (.86, .70, .45)), .95), lit(col(tube([(-7.4, 1.42, 3.75), (7.2, 1.42, 3.65)], [.28, .16], 'any', 7), (.86, .70, .45)), .95)]
def foldtowel():      # folded cloth 14 x 9
    f = Field((-7.5, 7.5), (-.1, 2.4), (-5.0, 5.0), .14); d = np.full(f.X.shape, 9.)
    for i in range(3): d = np.minimum(d, f.box((.12 * (i - 1), .36 + i * .62, 0), (6.8 - .12 * i, .30, 4.35 - .1 * i), .28))
    d = np.minimum(d, np.maximum(np.hypot(f.Y - .98, (f.Z - 4.0) * .9) - .92, np.abs(f.X) - 6.7) + .12) + .045 * wob(f.X, f.Y, f.Z, 1.2); T_ = np.array((.95, .94, .91)); return [paint(solid(f, np.maximum(d, .02 - f.Y), 'cloth', 1100, sym=False, longest=2.4), T_, [(lambda x, y, z: z - 2.4, (.18, .25, .44), .55), (lambda x, y, z: z - 1.5, (.18, .25, .44), .1)])]
def leafdish():      # the leaf-shaped dish the wasabi slid off, 9.6 long along X, turned over on its edge
    rows = [];
    for u in np.linspace(0, 1, 15): x = -4.8 + 9.6 * u; w = 2.75 * sin(PI * min(1, .06 + u * .93)) ** .75; rows.append([(x, .25 + .85 * (abs(v) ** 2.2) + .25 * abs(2 * u - 1) ** 3 + .05 * sin(u * 30) * abs(v), w * v) for v in np.linspace(-1, 1, 11)])
    P = np.array(rows); G = np.array((.24, .44, .22)); top = grid_part(P + (0, .16, 0), 'glaze', 50); t = top.V[top.F]; nn = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); f = nn[:, 1].sum() < 0; top = grid_part(P + (0, .16, 0), 'glaze', 50, f); bot = grid_part(P, 'glaze', 50, not f); rim = [tuple(P[i, 0] + (0, .08, 0)) for i in range(15)] + [tuple(P[i, 10] + (0, .08, 0)) for i in range(14, -1, -1)]
    return [lit(col(top, G), 1), col(bot, G * .8), lit(col(tube(rim, .14, 'glaze', 6, closed=True), G * 1.1), 1), lit(col(tube([(-4.6, .52, 0), (0, .46, 0), (4.6, .62, 0)], .08, 'glaze', 5), G * 1.35), 1), lit(col(tube([(4.6, .55, 0), (5.6, .9, .2), (6.2, 1.2, .5)], [.24, .2, .22], 'glaze', 7), G * .9), 1), col(ball((-1.2, .75, .5), .6, 'food', 8, 5, (1.3, .6, 1)), WAS)]
def bamboopot():      # stone pot 13 x 13 with three bamboo stalks up to 41
    f = Field((-7.2, 7.2), (-.2, 7.6), (-7.2, 7.2), .22); d = f.box((0, 3.5, 0), (6.5 - .12 * (7 - f.Y) * .8, 3.5, 6.5 - .12 * (7 - f.Y) * .8), .7); d = smax(d, -f.box((0, 7.4, 0), (5.55, 1.1, 5.55), .5), .12) + .05 * wob(f.X, f.Y, f.Z, 1.6); out = [solid(f, d, 'stone', 1100, sym=False, longest=3.)]; g = np.random.default_rng(3)
    out.append(lit(col(_bx((0, 6.55, 0), (11.2, .2, 11.2), 'flat', skip=()), (.20, .14, .09)), .7)); PB = ((.90, .88, .84), (.55, .54, .51), (.24, .24, .23))
    for i in range(34): out.append(lit(col(ball((g.uniform(-5, 5), 6.75, g.uniform(-5, 5)), g.uniform(.55, .95), 'any', 7, 5, (1.1, .62, .9)), PB[i % 3]), .85))
    G = np.array((.42, .60, .24))
    for j, (sx, sz, h) in enumerate(((-2, -1, 34), (2, 1.5, 28), (.5, -3, 22))):
        y = 6.6; lean = (j - 1) * .035; X = lambda y: sx + lean * (y - 7) + .12 * sin(y * .3 + j)
        while y < 7 + h - 1: L = 5.6 + .5 * sin(y); r = 1.02 - .010 * (y - 7); out.append(lit(col(tube([(X(y), y, sz), (X(y + .25), y + .25, sz), (X(y + .6), y + .6, sz), (X(y + L - .4), y + L - .4, sz), (X(y + L - .05), y + L - .05, sz), (X(y + L), y + L, sz)], [r * .92, r * 1.16, r * .97, r * .96, r * 1.06, r * .9], 'any', 11), G * (1 + .10 * sin(y + j))), .95)); y += L
        for k in range(9):
            yb = 7 + h * (.42 + .062 * k); a = k * 2.4 + j; d3 = np.array((cos(a), .35, sin(a))); b = np.array((X(yb), yb, sz)); e = b + d3 * (3.2 + (k % 3)); out.append(lit(col(tube([b, b + d3 * 1.6 + (0, .3, 0), e], [.20, .14, .08], 'any', 5), G * .85), .95))
            for m in range(4):      # leaves in fans at the twig's end
                q = a + (m - 1.5) * .55; dd = np.array((cos(q), 0, sin(q))); ss_ = np.array((-sin(q), 0, cos(q))); L = 5.2 - .5 * (m % 2); rows = [[tuple(e + dd * L * u - np.array((0, 2.6 * u * u + .2 * m * u, 0)) + ss_ * w * s) for s in (-1, 0, 1)] for u, w in ((0, .06), (.22, .50), (.5, .52), (.78, .30), (1, .02))]; out += two(rows, 'flat', np.array((.34, .56, .20)) * (1 + .13 * ((k + m) % 3 - 1)), (0, .02, 0), 60)
    return out


# ------------------------------------------------------------------ express tray
def bullet():      # tray like a bullet train, front +X, 14.4 long, 5 wide; two salmon nigiri on its back
    f = Field((-7.6, 7.6), (-.1, 4.6), (-2.8, 2.8), .11); X, Y, Z = f.X, f.Y, f.Z; u = np.clip((X - .8) / 6.4, 0, 1); top = 2.95 - 2.2 * u ** 1.9; W = 2.45 * np.sqrt(np.clip(1 - .72 * u ** 2.4, .02, 1)); d = np.maximum(np.maximum(np.sqrt(np.maximum(np.abs(Z) - W + .9, 0) ** 2 + np.maximum(Y - top + .9, 0) ** 2) - .9, X - 7.15), np.maximum(-7.15 - X, .25 - Y)); cab = f.ball((1.9, 2.55, 0), 1, (2.3, .95, 1.55)); d = smin(d, cab, .5); d = smax(d, -np.maximum(np.hypot(X + 3, Z) - 2.85, 2.72 - Y), .08)
    W_, B, D = np.array((.96, .965, .975)), np.array((.10, .33, .80)), (.07, .11, .16); p = paint(solid(f, d, 'lacq', 2300, longest=1.4), W_, [(lambda x, y, z: y - 1.25 + .06 * np.maximum(0, x - 2), B, .24), (lambda x, y, z: .55 - y, (.30, .33, .37))]); p = area(p, [lambda x, y, z: x - 2.35, lambda x, y, z: y - 2.0 + .10 * (x - 2.35), lambda x, y, z: 4.15 - x - .25 * z * z, lambda x, y, z: 1.35 - z, lambda x, y, z: 1.35 + z], D); out = [p]; zs = lambda y: 1.55 + math.sqrt(.81 - max(0, y - 2.05) ** 2) + .035
    for s in (-1, 1):      # windows along the side, following its curve
        for x in np.arange(-6.3, .3, 1.3): h = [[(x + q * (.46 - .10 * (abs(v) > .9)), 2.10 + .30 * v, s * zs(2.10 + .30 * v)) for q in ((-1, 1) if s > 0 else (1, -1))] for v in (-1, -.8, 0, .8, 1)]; out.append(lit(col(grid_part(h, 'wet', 50), D), 1))
    out += [lit(col(ball((6.15, 1.10, s * 1.35), .34, 'wet', 9, 6, (1, .7, .8)), (1, .97, .80)), 1) for s in (-1, 1)] + [lit(lathe([(-.35, 0), (-.35, .72), (.35, .72), (.35, 0)], 'dark', 14, 'z', (x, .60, s * 2.15), 40), .8) for x in (-5.2, -1.2, 3.2) for s in (-1, 1)]
    out += at([lit(col(lathe([(2.72, 2.7), (2.8, 2.8), (3.05, 3.0), (3.15, 2.95), (3.0, 2.6), (2.95, 0)], 'glaze', 28, 'y', angle=50), (.22, .60, .34)), .95)], x=-3)
    for k, z in enumerate((-1.05, 1.05)): out += at(nigiri('salmon', k), -3, 2.96, z, s=.72)
    return out
def signal():      # crossing lamp on a post, 9 high, the glass (from the game) at y = 7.6 towards +Z
    out = [col(lathe([(0, 1.5), (.35, 1.5), (.6, 1.2), (.8, .62)], 'dark', 20, 'y', angle=40), MAT['dark'][0]), lathe([(.8, .5), (6.6, .46)], 'steel', 14, 'y'), col(lathe([(-.75, 0), (-.72, 1.0), (-.5, 1.25), (.5, 1.3), (.66, 1.22), (.66, 1.0), (.45, .95)], 'dark', 22, 'z', (0, 7.6, 0), 45), (.09, .10, .115))]; hood = [[(r * cos(a), 7.6 + r * sin(a), z) for a in np.linspace(-.35, PI + .35, 15)] for r, z in ((1.32, .5), (1.40, 1.7), (1.30, 1.7), (1.22, .5))]; p = grid_part(hood, 'dark', 40); t = p.V[p.F]; nn = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); m = t.mean(1) - (0, 7.6, 0); s = np.hypot(m[:, 0], m[:, 1]) > 1.33; out.append(lit(p if np.einsum('ij,ij->i', nn[s][:, :2], m[s][:, :2]).sum() > 0 else grid_part(hood, 'dark', 40, True), .9))
    out.append(col(rbox((0, 5.0, .45), (6.0, 1.25, .35), .1, 'plast', 2), (.95, .94, .91))); return out + [lit(col(slab([(x - .5, -.60), (x + .25, -.60), (x + .5, .60), (x - .25, .60)], 0, .03, 'plast', .01).moved(rot('x', PI / 2), (0, 5.0, .63)), (.85, .17, .12)), 1) for x in (-2.2, -.75, .75, 2.2)]
def bufferstop():      # end of the express lane, 8 wide; post for the sign at x = 5.2
    R, W = np.array((.85, .17, .12)), np.array((.95, .94, .91)); out = [rbox((0, .5, 0), (9.0, 1.0, 2.4), .25, 'dark', 2)] + [rbox((s * 3.2, 1.6, 0), (.9, 2.4, 1.6), .2, 'steel', 2) for s in (-1, 1)] + [col(rbox((0, 2.2, -.7), (8.4, 1.3, .7), .25, 'plast', 2), R)] + [lit(col(slab([(x - .7, -.55), (x + .2, -.55), (x + .7, .55), (x - .2, .55)], 0, .04, 'plast', .01).moved(rot('x', -PI / 2), (0, 2.2, -1.04)), W), 1) for x in (-3, -1, 1, 3)]
    for s in (-1, 1): out += [lathe([(-2.0, 0), (-2.0, .75), (-1.85, .85), (-1.6, .85), (-1.5, .35), (-1.0, .35)], 'steel', 14, 'z', (s * 2.2, 1.3, 0), 40)]
    return out + [lathe([(0, .7), (.3, .7), (.4, .3), (5.9, .28), (6.1, .4), (6.2, 0)], 'steel', 12, 'y', (5.2, 0, .2), 40), rbox((0, 1.9, .75), (6.6, .4, 1.4), .15, 'steel')]


PROPS = dict(plate=plate, **{f'd_{k}': (lambda k=k: dish(k)) for k in ('salmon', 'tuna', 'tamago', 'shrimp', 'maki', 'gunkan', 'inari')}, teacup=teacup, soydish=soydish, garidish=garidish, sakeset=sakeset, kyusu=kyusu, handbowl=handbowl, misobowl=misobowl, chopsticks=chopsticks, tap=tap, tablet=tablet, callbutton=callbutton, caddy=caddy, oshibori=oshibori, isshobin=isshobin, masu=masu,
             board=board, geta=geta, hangiri=hangiri, makisu=makisu, wasabiroot=wasabiroot, tamagoboard=tamagoboard, foldtowel=foldtowel, leafdish=leafdish, bamboopot=bamboopot, bullet=bullet, signal=signal, bufferstop=bufferstop)
