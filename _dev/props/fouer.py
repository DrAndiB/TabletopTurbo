"""Fouer Frenzy: stalls with canvas roofs and big signs of what they sell, ticket booths, visitors, chestnuts, caravans, truck, beer tent, tables, wine bar, carousel horse, gondola, octopus, tubs, swing chair, mouse car, ducks, sheep, litter. In table units."""
from vh_lib import *
from garden import mix, lay, step, wob, grey, sheet, join, split, paint, cut_base, align, leaves
from gingerbread import col, facet, bx
from toybox import cap, chain, extr, fuzz
from moselle import vleaves
cos, sin = math.cos, math.sin
RNG = np.random.default_rng(41); U = RNG.uniform
# only the rides have lacquer: everything else gets the material without it, which costs less per pixel
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 12 crust, 20 glowing, 33 fur, 36 wood upright)
MAT.update(canvas=((1, 1, 1), .88, 0, 0, 0), under=((.30, .26, .22), .95, 0, 0, 0), board=((1, 1, 1), .8, 0, 0, 0), plank=((.42, .29, .19), .85, 0, 0, 0), top=((.74, .56, .36), .7, 0, 0, 0), any=((1, 1, 1), .8, 0, 0, 0), gloss=((1, 1, 1), .28, 0, 0, 0), tone=((1, 1, 1), .34, 0, .7, 1), toned=((1, 1, 1), .85, 0, 0, 1),
           crust=((.80, .50, .20), .7, 0, 0, 12), floss=((1, .66, .86), .95, 0, 0, 33), flossi=((1, 1, 1), .95, 0, 0, 1), paper=((.95, .92, .85), .85, 0, 0, 0), skin=((.93, .74, .58), .7, 0, 0, 0), hair=((.25, .16, .10), .9, 0, 0, 0), cloth=((1, 1, 1), .85, 0, 0, 1), denim=((.13, .17, .28), .9, 0, 0, 0), shoe=((.07, .065, .06), .7, 0, 0, 0),
           glow=((1, .84, .56), .5, 0, 0, 20), metal=((.80, .81, .83), .34, .8, 0, 0), dkmetal=((.20, .21, .23), .5, .5, 0, 0), brass=((.86, .68, .32), .28, 1, 0, 0), tyre=((.07, .07, .075), .9, 0, 0, 0), dkleaf=((.07, .11, .05), .95, 0, 0, 0), bark=((.29, .21, .15), .95, 0, 0, 0), wool=((.93, .91, .85), .95, 0, 0, 33), face=((.15, .13, .12), .8, 0, 0, 0),
           white=((.95, .94, .91), .30, 0, 0, 0), black=((.05, .05, .055), .22, 0, 0, 0), pane=((.10, .13, .18), .10, 0, 0, 0), horse=((.96, .93, .87), .3, 0, .8, 0), mane=((.86, .66, .30), .4, 0, .5, 0), octo=((.60, .30, .88), .35, 0, .8, 0), beer=((.95, .68, .16), .1, 0, 0, 0), foam=((.98, .96, .90), .8, 0, 0, 0), bottle=((.10, .24, .10), .12, 0, 0, 0))
RED, WHITE, GOLD = (.85, .14, .14), (.96, .93, .86), (1, .82, .22)
def lit(p, k=.35): p.lit = k; return p      # a bar whose ends are both inside other parts would be left out as unlit
srgb = lambda h: np.array([(h >> 16 & 255) / 255, (h >> 8 & 255) / 255, (h & 255) / 255])


# ------------------------------------------------------------------ canvas roofs
def roofing(w, prof, cols, sag=.16, sub=3, x0=None):      # striped canvas along X over the outline prof = (z, y, share of the sag); every stripe hangs between two rafters
    n = len(cols); xs = np.linspace(-w / 2, w / 2, n * sub + 1); P = [[(x, y - sag * s * sin(PI * ((i % sub) / sub)), z) for i, x in enumerate(xs)] for z, y, s in prof]; p = sheet(P, 'canvas', angle=32); p.lit = .35
    p = facet(p, lambda x, y, z: np.array(cols[min(n - 1, int((x + w / 2) / w * n))]) * (.94 + .05 * sin(int((x + w / 2) / w * n) * 2.7)))
    q = sheet([[(a, b - .14, c) for a, b, c in r] for r in P], 'under', up=(0, -1, 0), angle=32); return [p, q]


def valance(w, y, z, cols, drop=.95, M=np.eye(3), t=(0, 0, 0)):      # hanging scallops along X, front towards +Z
    out = []; n = len(cols); s = w / n
    for i, c in enumerate(cols):
        x = -w / 2 + (i + .5) * s; e = [(x + s / 2 * cos(a), y - .28 - (drop - .28) * sin(a), z + .06 * sin(a)) for a in np.linspace(PI, 0, 6)]; V = [(x - s / 2, y, z), (x + s / 2, y, z)] + e; F = [(0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 6), (0, 6, 1), (1, 6, 7)]
        p = smooth_part(V, F, 'canvas', 40); fn = np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]]).sum(0)
        if fn[2] < 0: p = smooth_part(V, [f[::-1] for f in F], 'canvas', 40)
        p.lit = .5; out.append(col(p, np.array(c) * .96))
    return join(out).moved(M, t)


def stall(w, d, h, wall, s1, s2, na, goods, big):      # like the old one: front towards +Z, eaves at h, ridge at h + 1.7 a little behind the middle; awning over the counter
    wall, s1, s2 = srgb(wall), srgb(s1), srgb(s2); cols = [s2 if i % 2 else s1 for i in range(na)]; aw, dr, rz, ry = 2.8, 1.3, -.6, h + 1.7; fe, be = d / 2 + .2, -d / 2 - .3
    prof = [(be, h - .1, 0), ((be + rz) / 2, (h + ry) / 2 - .05, 1), (rz - .12, ry - .03, .1), (rz + .12, ry - .03, .1), ((fe + rz) / 2, (h + ry) / 2 - .05, 1), (fe, h - .02, .25), (fe + aw / 2, h - dr / 2 - .02, 1), (fe + aw - .2, h - dr, 0)]
    out = roofing(w + .3, prof, cols) + [valance(w + .3, h - dr + .02, fe + aw - .18, cols)]
    pl = lambda x, k: wall * (.80 + .22 * abs(sin(k * 2.3 + x)))
    nb = int(w / 1.1); out += [col(bx((-w / 2 + (i + .5) * w / nb, h / 2, -d / 2 + .15), (w / nb - .06, h, .3), 'board', skip=('+y', '-y')), pl(1, i), None) for i in range(nb)]
    ns = int(d / 1.1)
    for s in (-1, 1): out += [col(bx((s * (w / 2 - .15), h / 2, -d / 2 + (i + .5) * d / ns), (.3, h, d / ns - .06), 'board', skip=('+y', '-y')), pl(s, i) * .85) for i in range(ns)] + [col(extr([(be * -s, h - .1), (fe * -s, h - .1), (-rz * s, ry - .15)] if s < 0 else [(fe * -s, h - .1), (be * -s, h - .1), (-rz * s, ry - .15)], 0, .14, 'board').moved(rot('y', s * PI / 2), (s * (w / 2 + .02) - (.14 if s < 0 else 0) * 0, 0, 0)), wall * .7)]
    out += [bx((0, .25, 0), (w, .5, d), 'plank', skip=('-y',)), bx((0, 2.62, d / 2 - .5), (w - .4, .2, 1.6), 'top'), bx((0, 1.5, d / 2 - .8), (w - .8, 2.0, .7), 'plank', skip=('-y', '+y'))]
    m = 2 * na; xs = np.linspace(-(w - .8) / 2, (w - .8) / 2, m * 2 + 1); sk = sheet([[(x, y, d / 2 + .02 + (.10 if i % 2 else 0) * (1.2 if y < 1 else .5)) for i, x in enumerate(xs)] for y in (.5, 2.5)], 'canvas', up=(0, 0, 1), angle=20); out.append(facet(sk, lambda x, y, z: s1 * .95 if int((x + w / 2) / (w - .8) * na) % 2 else s2 * .95))
    for s in (-1, 1): out += [lit(tube([(s * (w / 2 - .1), h - 1.6, fe - .3), (s * (w / 2 - .1), h - dr - .30, fe + aw - .35)], .08, 'metal', 5)), ball((s * (w / 2 + .15), ry + .05, rz), .3, 'brass', 8, 6)]
    for p in out:
        if p.mat == 'board': p.lit = max(p.lit, .30)
    out += goods(w, d, h); T = big(); return out + [p.moved(t=(0, ry - .1, rz - .5)) for p in T]


def fritter(r, seed, n=14):      # ragged potato fritter lying flat
    rg = np.random.default_rng(seed); k = rg.uniform(.86, 1.1, n); P = lambda q, y: [(q * r * k[i % n] * cos(i / n * TAU), y * r, q * r * k[i % n] * sin(i / n * TAU)) for i in range(n + 1)]
    f = lambda x, y, z: lay(mix((.90, .62, .24), (.66, .36, .12), .5 + .6 * wob(x * 3 / r, y, z * 3 / r, .7)), (.45, .22, .08), .8 * step(.75 * r, 1.05 * r, np.hypot(x, z)))
    return [sheet([P(0, .16), P(.55, .19), P(.9, .14), P(1., .0)], 'crust', angle=50).tint(f), sheet([P(0, -.14), P(.9, -.12), P(1., .0)], 'crust', up=(0, -1, 0), angle=50).tint(f)]
def cone_(r, h, c, n=12, stripes=None): p = lathe([(0, .02), (h, r), (h - .1, r * .9), (h - r, 0)], 'paper', n, 'y', angle=30); return facet(p, lambda x, y, z: np.array(stripes if stripes is not None and int((math.atan2(z, x) % TAU) / TAU * n) % 2 else c))
def cloud(r, seed, tris, c, fz=200):      # candy floss
    f = Field((-1.45 * r, 1.45 * r), (-1.45 * r, 1.45 * r), (-1.45 * r, 1.45 * r), r / 13); d = f.ball((0, 0, 0), r, (1, 1.08, 1)) + r * (.16 * wob(f.X * 2.4 / r + seed, f.Y * 2.4 / r, f.Z * 2.4 / r, 1) + .06 * wob(f.X * 6 / r, f.Y * 6 / r + seed, f.Z * 6 / r, 1)); c = np.array(c)
    p = solid(f, d, 'floss', tris, sym=False, longest=r, hard=170).tint(lambda x, y, z: np.clip(np.tile(c, (len(x), 1)) * (.95 + .16 * wob(x * 3 / r, y * 3 / r, z * 3 / r, 1))[:, None], 0, 1)); return [p] + ([fuzz(p, fz, r * .22, .10)] if fz else [])
def scatter(fn, P): return [q.moved(rot('y', a) @ np.diag([k, k, k]), t) for t, a, k in P for q in fn()]


# ------------------------------------------------------------------ big signs on the roofs, standing on y = 0, about 4 high
def big_fritters(): return [cone_(1.7, 3.6, (.95, .90, .80), 14, (.86, .30, .16)).moved(rot('x', .12))] + [p.moved(rot('z', a) @ rot('x', PI / 2 - .3), (x, y, z)) for k, (x, y, z, a) in enumerate(((-.85, 4.0, -.3, .25), (.85, 4.1, -.1, -.3), (0, 3.9, .75, .05))) for p in fritter(1.35, 3 + k)]
def big_floss(): return [q.moved(t=(0, 3.4, 0)) for q in cloud(1.9, 1, 360, (1, .62, .84), 260)] + [lathe([(-.2, .10), (2.4, .34)], 'paper', 8, 'y')]
def wheel_(r=1.9, n=12, c=(RED, (.18, .43, .82), WHITE, GOLD)):
    a = np.arange(n + 1) / n * TAU; out = [col(sheet([[(0, 0, .16)] * 2, [(r * cos(a[i]), r * sin(a[i]), .12), (r * cos(a[i + 1]), r * sin(a[i + 1]), .12)]], 'gloss', up=(0, 0, 1)), c[i % len(c)]) for i in range(n)]
    return out + [lathe([(-.15, 0), (-.15, r + .12), (.22, r + .12), (.22, r - .08), (.12, r - .1)], 'brass', 24, 'z', angle=30), ball((0, 0, .2), .34, 'brass', 10, 6)] + [ball((r * cos(t + .26) * 1.02, r * sin(t + .26) * 1.02, .26), .11, 'white', 5, 4) for t in a[:-1]]
def big_wheel(): return [p.moved(rot('y', -PI / 2)) for p in [p.moved(rot('x', -.45), (0, 2.3, 0)) for p in wheel_()] + [col(extr([(-.28, 1.0), (0, .2), (.28, 1.0)], 0, .12, 'gloss'), RED).moved(rot('x', -.45), (0, 3.7, .0 - 1.0)), tube([(-1, -.2, -.5), (0, 2.1, -.1), (1, -.2, -.5)], .16, 'plank', 5)]]
def almond(k): return ball((0, 0, 0), .42, 'crust', 7, 5, (.62, .45, 1)).tint(lambda x, y, z: np.tile(((.55, .27, .11), (.64, .34, .14), (.48, .22, .09))[k % 3], (len(x), 1)))
def big_almonds():
    out = [cone_(1.55, 3.4, (.96, .92, .82), 14, (.93, .55, .20))]; rg = np.random.default_rng(5)
    for k in range(30): a = k * 2.4; q = 1.35 * math.sqrt((k + .5) / 30); out.append(almond(k).moved(rot('y', rg.uniform(0, 6)) @ rot('x', rg.uniform(-.6, .6)), (q * cos(a), 3.35 + .85 * (1 - (q / 1.5) ** 2), q * sin(a))))
    return out
def duckling(tris=420, fine=True):      # bath duck, 2.9 long, faces +X, stands on y = -.55
    f = Field((-1.35, 1.6), (-.62, 1.6), (-.95, .95), .05); d = smin(f.ball((0, 0, 0), .74, (1.22, .74, .98)), f.ball((.52, .78, 0), .50, (1, .98, .95)), .22); d = smin(d, cap(f, (-.75, .15, 0), (-1.12, .52, 0), .22, .10), .22); d = smin(d, smax(f.ball((-.15, .12, 0), .66, (1.05, .5, 1.28)), .5 * (f.X - .55), .1), .06); d = smax(d, -.52 - f.Y, .06)
    out = [solid(f, d, 'gloss', tris, longest=.8).tint(lambda x, y, z: mix((1, .80, .10), (.96, .62, .05), step(.1, -.5, y)))]; out += [col(ball((1.02, .72, 0), .26, 'gloss', 8, 5, (1.1, .42, 1.0)), (.98, .42, .06))]
    return out + [ball((.84, .98, s * .27), .115, 'white', 7, 5, (.8, 1, .7)) for s in (-1, 1)] * fine + [ball((.89, .98, s * .32), .07, 'black', 6, 4) for s in (-1, 1)]
def big_duck(): return [p.moved(rot('y', -.9) @ np.diag([1.75] * 3), (0, 1.1, .2)) for p in duckling(500)]
def big_target():
    out = [lathe([(-.15, 0), (-.15, 1.95), (.1, 1.95), (.14, 1.9)], 'plank', 24, 'z', angle=30)]; R = [1.9, 1.5, 1.1, .7, .32, 0]
    for i in range(5): out.append(col(lathe([(.14 + i * .004, R[i]), (.144 + i * .004, R[i + 1])], 'gloss', 24, 'z'), RED if i % 2 == 0 else WHITE))
    out = [p.moved(rot('x', -.45), (0, 2.3, 0)) for p in out]; M = rot('x', -.45)
    for x, y in ((.5, .35), (-.3, -.75), (.1, .1)): a, b = M @ np.array((x, y, .1)) + (0, 2.3, 0), M @ np.array((x + .25, y + .35, 1.6)) + (0, 2.3, 0); out += [tube([a, b], .06, 'metal', 4), col(lathe([(0, .02), (.18, .22), (.6, .24), (.62, 0)], 'gloss', 4, 'y').moved(align(b - a), b), (.15, .45, .85))]
    return out + [tube([(-1, -.2, -.5), (0, 2.1, -.1), (1, -.2, -.5)], .16, 'plank', 5)]
def heartline(k=1., n=11):      # (x, y) anticlockwise from the point at the bottom
    t = np.linspace(0, TAU, 2 * n + 1)[:-1] + PI; return [(-k * 1.6 * sin(a) ** 3 * -1, k * (1.3 * cos(a) - .5 * cos(2 * a) - .2 * cos(3 * a) - .1 * cos(4 * a)) * .98) for a in t]
def slabof(P, z0, z1, mat, ang=30):      # outline that is star-shaped around (0, .1)
    n = len(P); V = [(x, y, z0) for x, y in P] + [(x, y, z1) for x, y in P] + [(0, .1, z0), (0, .1, z1)]; F = []
    for i in range(n): j = (i + 1) % n; F += [[i, j, n + j], [i, n + j, n + i], [2 * n + 1, n + i, n + j], [2 * n, j, i]]
    p = smooth_part(V, F, mat, ang); c = p.V[p.F].mean(1) - [0, .1, (z0 + z1) / 2]; fn = np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]])
    if (fn * c).sum() < 0: p = smooth_part(V, [f[::-1] for f in F], mat, ang)
    p.lit = .5; return p
def gheart(k=1., detail=True):      # gingerbread heart with icing, front towards +Z
    out = [slabof(heartline(k), -.12 * k, .14 * k, 'crust').tint(lambda x, y, z: mix((.50, .25, .10), (.62, .33, .14), .5 + .5 * wob(x, y, z, 2)))]; L = heartline(k * .86, 14 if detail else 9)
    out.append(col(tube([(x, y + .02, .15 * k) for x, y in L], .085 * k, 'any', 4, True), (1, .96, .95)))
    if detail: out += [col(ball((x * .9, y * .9 + .02, .17 * k), .13 * k, 'any', 5, 4), (.98, .45, .60) if i % 2 else WHITE) for i, (x, y) in enumerate(heartline(k * .74, 9))] + [col(slabof(heartline(k * .36), .12 * k, .24 * k, 'gloss'), RED)]
    return out
def big_heart(): return [p.moved(rot('x', -.40), (0, 2.2, 0)) for p in gheart(1.35)] + [tube([(-1, -.2, -.4), (0, 1.9, -.2), (1, -.2, -.4)], .16, 'plank', 5)]
def waffle(k=1., rows=5):      # heart-shaped waffle with raised grid
    out = [slabof(heartline(k), -.10 * k, .10 * k, 'crust').tint(lambda x, y, z: mix((.88, .60, .26), (.74, .44, .16), .5 + .5 * wob(x, y, z, 2)))]; H = np.array(heartline(k * .93, 24))
    inside = lambda x, y: (lambda c: c % 2 == 1)(sum(((a[1] > y) != (b[1] > y)) and (x < (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]) + a[0]) for a, b in zip(H, np.roll(H, -1, 0))))
    for q in np.linspace(-1.3 * k, 1.3 * k, rows):
        for v in (0, 1):
            t = [s for s in np.linspace(-1.7 * k, 1.7 * k, 69) if (inside(q, s) if v else inside(s, q))]
            if len(t) > 3: a, b = t[0], t[-1]; out.append(bx((q, (a + b) / 2, .13 * k) if v else ((a + b) / 2, q, .13 * k), (.13 * k, b - a, .14 * k) if v else (b - a, .13 * k, .14 * k), 'crust', skip=('-z',)).tint(lambda x, y, z: np.tile((.93, .68, .33), (len(x), 1))))
    return out
def big_waffle(): return [p.moved(rot('x', -.40), (0, 2.2, 0)) for p in waffle(1.4, 6) + [ball((0, .35, .45), .85, 'any', 12, 6, (1, 1, .55)).tint(lambda x, y, z: np.tile((1, .98, .94), (len(x), 1))), ball((0, .45, .85), .55, 'any', 10, 5, (1, 1, .6)), col(ball((.05, .5, 1.25), .40, 'gloss', 9, 7, (1, 1.15, .9)), (.86, .08, .12))]] + [tube([(-1, -.2, -.4), (0, 1.9, -.2), (1, -.2, -.4)], .16, 'plank', 5)]
def big_fish():      # 8 long, faces -X
    f = Field((-4.3, 4.6), (-2.0, 2.2), (-1.0, 1.0), .11); q = np.clip((f.X + 4) / 6.6, 0, 1); hh = 1.55 * np.sqrt(np.clip(np.sin(PI * q ** .62), 0, 1)) * (1 - .45 * q) + .28; d = (np.sqrt((f.Y / hh) ** 2 + (f.Z / (hh * .50)) ** 2) - 1) * .55; d = smax(d, np.abs(f.X + .7) - 3.4, .3)
    tail = np.maximum(np.maximum(f.X - 4.3, 2.2 - f.X), np.abs(f.Y) - .25 - .85 * np.clip(f.X - 2.4, 0, 3)); tail = np.maximum(np.maximum(tail, np.abs(f.Z) - .13), 1.2 - (4.9 - f.X) - .9 * np.abs(f.Y)); d = smin(d, tail, .25); fin = np.maximum(np.maximum(np.abs(f.Z) - .10, np.abs(f.X - .2) - 1.6), f.Y - 1.9 + .35 * np.abs(f.X + .6)); d = smin(d, np.maximum(fin, .6 - f.Y), .15)
    def tc(x, y, z): c = mix((.93, .94, .92), (.22, .42, .62), step(-.35, .9, y)); c = lay(c, (.14, .28, .46), .75 * (np.sin(x * 3.4 + np.abs(y) * 1.2) > .35) * step(.35, .8, y) * (x < 2.4)); return lay(c, (.90, .55, .20), .9 * np.maximum(step(2.5, 3.2, x), step(1.5, 1.8, y)))
    return [solid(f, d, 'gloss', 700, longest=1.6).tint(tc)] + [ball((-2.9, .42, s * .52), .30, 'white', 9, 6, (1, 1, .5)) for s in (-1, 1)] + [ball((-2.95, .42, s * .64), .17, 'black', 8, 5, (1, 1, .5)) for s in (-1, 1)] + [tube([(-3.95, -.12, 0), (-3.6, -.35, .28)], .05, 'black', 4), tube([(-3.95, -.12, 0), (-3.6, -.35, -.28)], .05, 'black', 4)]
def big_fishy(): return [p.moved(rot('y', PI / 2)) for p in [p.moved(rot('x', .25), (0, 2.6, 0)) for p in big_fish()] + [lit(tube([(s * 1.4, -.3, 0), (s * 1.2, 1.7, 0)], .14, 'metal', 5)) for s in (-1, 1)]]


# ------------------------------------------------------------------ goods on the counters
def tray(x, z, w=1.7): return [bx((x, 2.78, z), (w, .10, 1.0), 'metal', skip=('-y',))]
def g_fritters(w, d, h): z = d / 2 - .5; return sum([tray(x, z) for x in (-3.6, -1.2, 1.2)], []) + scatter(lambda: fritter(.44, 8, 8), [((x + (i % 2 - .5) * .8, 2.92 + .06 * (i // 2), z + (.12 if i % 3 else -.12)), i * 1.7, 1) for x in (-3.6, -1.2, 1.2) for i in range(3)]) + scatter(lambda: [cone_(.32, .8, (.95, .9, .8), 7, RED)], [((3.2 + i * .8, 2.72, z), 0, 1) for i in range(3)])
def g_floss(w, d, h): z = d / 2 - .5; return sum([[q.moved(t=(-w / 2 + 1.2 + i * 1.35, 4.0, z)) for q in cloud(.62, i, 70, ((1, .62, .84), (.62, .84, 1))[i % 2], 0)] + [tube([(-w / 2 + 1.2 + i * 1.35, 2.7, z), (-w / 2 + 1.2 + i * 1.35, 3.6, z)], .05, 'paper', 4)] for i in range(int((w - 1) / 1.35))], [])
def g_gifts(w, d, h): z = d / 2 - .5; C = [(.96, .45, .12), (.52, .30, .84), (.20, .78, .96), (.96, .22, .42)]; return sum([[col(bx((-w / 2 + 1.1 + i * 1.25, 3.1 + .1 * (i % 3), z), (.8, .8 + .2 * (i % 3), .7), 'any', skip=('-y',)), C[i % 4]), col(bx((-w / 2 + 1.1 + i * 1.25, 3.11 + .1 * (i % 3), z), (.16, .84 + .2 * (i % 3), .74), 'any', skip=('-y',)), WHITE)] for i in range(int((w - 1) / 1.25))], [])
def g_almonds(w, d, h): z = d / 2 - .5; return scatter(lambda: [cone_(.38, .95, (.96, .92, .82), 8, (.93, .55, .20)), ball((0, .92, 0), .33, 'crust', 7, 3, (1, .5, 1), 0)], [((-w / 2 + 1.0 + i * .95, 2.72, z + .25 * (i % 2)), 0, 1) for i in range(int((w - 1.2) / .95))])
def g_waffles(w, d, h): z = d / 2 - .5; return sum([tray(x, z) for x in (-3.4, -1.1, 1.2, 3.5)], []) + scatter(lambda: [slabof(heartline(.33, 6), 0, .14, 'crust').tint(lambda x, y, z: np.tile((.86, .58, .24), (len(x), 1))).moved(rot('x', -PI / 2))], [((x + (i - .5) * .8, 2.85 + .02 * i, z), i * .7, 1) for x in (-3.4, -1.1, 1.2, 3.5) for i in range(2)])
def g_hearts(w, d, h): return scatter(lambda: gheart(.40, False), [((-w / 2 + .9 + i * 1.02, h - 2.7 - .15 * (i % 2), d / 2 + 2.2), 0, 1) for i in range(int((w - .8) / 1.02))])
def g_none(w, d, h): return []
def g_bears(w, d, h): z = d / 2 - .4; return sum([[tube([(-4 + i * 4, 2.95, z), (-2.2 + i * 4, 3.0, z + .3)], [.13, .07], 'dkmetal', 5), bx((-4.6 + i * 4, 2.88, z - .1), (1.3, .34, .2), 'plank')] for i in range(3)], [])
def g_fish(w, d, h): z = d / 2 - .5; return scatter(lambda: [lathe([(0, .3), (.08, .62), (.10, .55), (.06, 0)], 'paper', 10, 'y'), ball((0, .14, 0), .4, 'crust', 7, 4, (1.05, .4, .5))], [((-w / 2 + 1.3 + i * 1.5, 2.72, z), i * .9, 1) for i in range(int((w - 1.4) / 1.5))])
STALLS = dict(gromp=(13, 6.5, 7.2, 0x8a3422, 0xffc12a, 0x8a3422, 10, g_fritters, big_fritters), zocker=(12, 6.5, 7.2, 0xf4d8e8, 0xff7ac0, 0xffffff, 10, g_floss, big_floss), tombola=(11, 6.5, 7.2, 0x1f6a45, 0x2fa04a, 0xfff17a, 9, g_gifts, big_wheel), mandel=(10, 6.5, 7.2, 0x6a4522, 0xff9c3a, 0xf4ecdc, 8, g_almonds, big_almonds),
              inten=(13, 6.5, 7.2, 0x234a92, 0x2f6fd2, 0xffffff, 11, g_none, big_duck), scheiss=(14, 6.5, 7.2, 0x4a2a28, 0xe8352a, 0xffd34a, 12, g_bears, big_target), waffel=(12, 6.5, 7.2, 0x7a4518, 0xffb43a, 0xfff2c8, 10, g_waffles, big_waffle), hierz=(11, 6.5, 7.2, 0x8a2030, 0xff7a9a, 0xffffff, 9, g_hearts, big_heart), fesch=(15, 7, 7.2, 0x1a4a80, 0x2f6fd2, 0xffffff, 12, g_fish, big_fishy))


# ------------------------------------------------------------------ booth, people
def booth():      # 3.2 x 4.2 x 3.2 with a pointed striped roof to 6.4; walls and stripes in the instance's colour
    b = bx((0, 2.1, 0), (3.2, 4.2, 3.2), 'toned', skip=('-y', '+y')); n = 16; out = [b]
    R = lambda q, y, k=0.: [(q * max(-1, min(1, 1.42 * cos(a))) , y - k * (.12 if i % 2 else 0), q * max(-1, min(1, 1.42 * sin(a)))) for i, a in enumerate(np.linspace(0, TAU, 2 * n + 1))]; P = [R(.05, 6.1), R(.62, 5.05), R(1.25, 4.52, 1), R(1.95, 4.15, 1)]
    W = lambda p, sel, m: Part(p.V, p.F[sel], p.N[sel], m); p = sheet(P, 'canvas', angle=40); c = p.V[p.F].mean(1); s = (np.floor((np.arctan2(c[:, 2], c[:, 0]) % TAU) / TAU * n) % 2) == 0
    for q in (W(p, s, 'toned'), W(p, ~s, 'canvas')): q.lit = .35; out.append(q)
    out[-1] = col(out[-1], WHITE); u = sheet([R(.05, 5.8), R(.62, 4.85), R(1.25, 4.35), R(1.95, 4.02)], 'under', up=(0, -1, 0)); out.append(u); v = sheet([R(1.95, 4.15, 1), R(1.97, 3.72, -1)], 'canvas', angle=30, up=(0, 0, 1)); f = np.cross(v.V[v.F[:, 1]] - v.V[v.F[:, 0]], v.V[v.F[:, 2]] - v.V[v.F[:, 0]]); m = v.V[v.F].mean(1) * [1, 0, 1]
    if (f * m).sum() < 0: v = Part(v.V, v.F[:, ::-1], -v.N[:, ::-1], 'canvas')
    v.lit = .5; out.append(col(v, WHITE)); out += [ball((0, 6.25, 0), .30, 'brass', 8, 6), bx((0, 2.85, 1.61), (2.2, 1.25, .06), 'glow', skip=('-z',)), bx((0, 2.05, 1.85), (2.7, .16, .65), 'top'), bx((0, 3.55, 1.66), (2.5, .16, .16), 'top'), bx((0, .2, 0), (3.36, .4, 3.36), 'plank', skip=('-y',))]
    return out + [bx((s * 1.18, 2.85, 1.66), (.14, 1.5, .14), 'top') for s in (-1, 1)] + [bx((s * 1.6, 2.1, t * 1.6), (.22, 4.2, .22), 'top', skip=('-y', '+y')) for s in (-1, 1) for t in (-1, 1)]


HAIR = [(.24, .15, .09), (.80, .60, .30), (.10, .08, .07), (.52, .24, .11), (.60, .58, .56)]; SKIN = [(.94, .75, .60), (.95, .80, .66), (.62, .42, .28), (.93, .72, .55), (.86, .64, .48)]
def person(k):      # 4.6 high, faces +Z; the coat takes the instance's colour
    s = (1, .93, 1.02, .96, 1)[k % 5]; skirt = k in (1, 3); out = []
    out.append(lathe([(1.55, .50 if not skirt else .72), (2.0, .52), (2.6, .47), (3.2, .54), (3.45, .46), (3.62, .20)], 'cloth', 12, 'y', angle=60).moved(np.diag([1.06, 1, .74])))
    for q in (-1, 1): out += [tube([(q * .24, 1.75, 0), (q * .26, .95, .05 * q), (q * .27, .16, .02 * q)], [.27, .22, .17], 'denim', 6), ball((q * .28, .13, .14), .22, 'shoe', 6, 4, (.8, .6, 1.45))]
    A = {0: [((-.52, 3.3, 0), (-.72, 2.65, .1), (-.60, 2.1, .35)), ((.52, 3.3, 0), (.74, 2.7, .25), (.45, 2.75, .75))], 1: [((-.52, 3.3, 0), (-.72, 2.6, .05), (-.66, 2.0, .15)), ((.52, 3.3, 0), (.95, 3.4, .35), (.85, 4.0, .6))], 2: [((-.52, 3.3, 0), (-.80, 2.8, .15), (-.35, 2.55, .62)), ((.52, 3.3, 0), (.80, 2.8, .15), (.35, 2.55, .62))], 3: [((-.52, 3.3, 0), (-.74, 2.65, .1), (-.55, 2.3, .55)), ((.52, 3.3, 0), (.72, 2.6, .0), (.66, 2.0, .1))], 4: [((-.52, 3.3, 0), (-.78, 2.7, .1), (-.42, 2.5, .72)), ((.52, 3.3, 0), (.78, 2.7, .1), (.42, 2.5, .72))]}[k % 5]
    sk = SKIN[k % 5]
    for a in A: out += [tube(a, [.19, .16, .13], 'cloth', 6), col(ball(a[-1], .14, 'skin', 6, 4), sk)]
    out += [col(lit(tube([(0, 3.5, 0), (0, 3.8, .02)], .16, 'skin', 6, caps=False), .5), sk), col(ball((0, 4.12, .02), .40, 'skin', 10, 8, (.92, 1.08, 1)), sk)]
    f = Field((-.6, .6), (3.4, 4.8), (-.65, .6), .045); hd = f.ball((0, 4.17, -.05), .47, (.94, 1.03, 1)); hd = smax(hd, -(f.ball((0, 3.90, .42), .47, (1.0, 1.05, 1.0))), .05)
    if skirt: hd = smin(hd, f.ball((0, 3.75, -.24), .40, (1.0, 1.1, .7)), .1)
    out.append(col(solid(f, hd, 'hair', 90, sym=False, longest=.4), HAIR[k % 5]))
    if k == 1: out += [q.moved(t=(.85, 5.0, .75)) for q in cloud(.52, 4, 80, (1, .62, .84), 0)] + [tube([(.85, 3.8, .6), (.85, 4.7, .74)], .04, 'paper', 4)]
    if k == 0: out += [lathe([(-.02, .13), (.42, .17)], 'beer', 7, 'y', (.45, 2.78, .85)), ball((.45, 3.2, .85), .18, 'foam', 7, 4, (1, .6, 1))]
    if k == 2: out += [cone_(.24, .6, (.95, .9, .8), 7, RED).moved(t=(0, 2.45, .8))] + [ball((.1 * cos(a), 3.05, .8 + .1 * sin(a)), .12, 'crust', 5, 3) for a in (0, 2, 4)]
    if k == 3: out += [col(bx((-.62, 1.95, .55), (.22, .5, .6), 'any'), (.42, .24, .13))]
    if k == 4: M = rot('x', PI / 2 - .5); dr = [col(lathe([(-.42, 0), (-.42, .62), (.42, .62), (.42, 0)], 'gloss', 14, 'y', angle=30), (.92, .88, .78))] + [lathe([(q - .06, .62), (q - .06, .67), (q + .06, .67), (q + .06, .62)], 'brass', 14, 'y') for q in (-.38, .38)]; out += [p.moved(M @ np.diag([1, 1, 1]), (0, 2.35, 1.0)) for p in dr] + [col(lathe([(4.45, .44), (4.72, .50), (4.76, 0)], 'any', 10, 'y'), (.10, .12, .24)), lathe([(4.40, .46), (4.50, .46)], 'brass', 10, 'y'), ball((0, 4.42, .42), .30, 'black', 7, 3, (1, .16, .7))]
    return [p.moved(np.diag([s] * 3)) for p in out]


# ------------------------------------------------------------------ trees, caravans, tent
def chestnut(seed):      # 15.5 high, crown radius about 6; foliage in natural colours
    rg = np.random.default_rng(seed); B = [((0, 10, 0), 4.4), ((2.8, 8.6, 1.4), 3.2), ((-2.6, 8.9, -1.5), 3.4), ((.6, 12.6, -.8), 3.0), ((-1.3, 7.9, 2.7), 2.9), ((1.4, 8.4, -2.9), 2.9)]; core = join([ball(c, r * .84, 'dkleaf', 8, 6) for c, r in B]); P, N = [], []
    while len(P) < 460:
        c, r = B[rg.integers(len(B))]; n = rg.normal(size=3); n /= np.linalg.norm(n); p = np.array(c) + n * r
        if n[1] < -.45 or any(np.linalg.norm(p - np.array(q)) < s * .9 for q, s in B if q is not c): continue
        P.append(p); N.append(n * .7 + (p - [0, 8, 0]) * .1)
    N = [n / np.linalg.norm(n) for n in N]; L = vleaves(P, N, .92, [(.24, .40, .14), (.30, .47, .17), (.20, .35, .13), (.36, .50, .17), (.27, .43, .15), (.62, .50, .16)], rg)
    return [core, L, tube([(0, -.1, 0), (.2, 3.2, .1), (0, 7.5, 0)], [1.0, .68, .55], 'bark', 8, caps=False)] + [tube([(0, 5, 0), (2.4 * cos(a), 8.0, 2.4 * sin(a))], [.42, .24], 'bark', 5, caps=False) for a in np.arange(4) / 4 * TAU + seed] + [ball((.95 * cos(a), .12, .95 * sin(a)), .45, 'bark', 5, 3, (1.4, .7, .7)).moved(rot('y', 0)) for a in np.arange(4) / 4 * TAU]


def wheel(x, z, r=.9, w=.55): s = 1 if z > 0 else -1; return [lathe([(z - s * w / 2, r * .6), (z - s * w / 2, r), (z + s * w * .4, r), (z + s * w / 2, r * .86), (z + s * w / 2, r * .55), (z + s * w * .3, r * .5), (z + s * w * .42, .2), (z + s * w * .42, 0)] if s > 0 else [(z + s * w * .42, 0), (z + s * w * .42, .2), (z + s * w * .3, r * .5), (z + s * w / 2, r * .55), (z + s * w / 2, r * .86), (z + s * w * .4, r), (z - s * w / 2, r), (z - s * w / 2, r * .6)], 'tyre', 14, 'z', (x, r, 0)).tint(lambda X, Y, Z: np.where((np.hypot(X - x, Y - r) < r * .56)[:, None], (.72, .73, .75), (.07, .07, .075)))]
def caravan():      # showman's caravan 13 x 5, 6.2 high, lit windows towards +Z; the shell takes the instance's colour
    f = Field((-6.8, 6.8), (.7, 6.6), (-2.8, 2.8), .14); d = f.box((0, 3.55, 0), (6.5, 2.55, 2.5), .55); d = smax(d, -f.box((0, 3.4, 2.62), (6.0, .06, .2), .03), .05); body = solid(f, d, 'toned', 420, longest=6)
    out = [body] + [col(bx((0, y, s * 2.52), (12.6, k, .10), 'any', skip=(('-z' if s > 0 else '+z'),)), c) for s in (-1, 1) for y, k, c in ((2.35, .42, RED), (1.90, .16, GOLD))] + [bx((0, 1.0, 0), (12.9, .5, 4.9), 'dkmetal', skip=('-y',))]
    for x in (-4.6, -1.6, 2.6): out += [bx((x, 4.05, 2.53), (1.9, 1.3, .10), 'metal', skip=('-z',)), bx((x, 4.05, 2.57), (1.66, 1.06, .08), 'glow', skip=('-z',)), bx((x, 4.05, 2.62), (.08, 1.06, .06), 'metal')] + [col(bx((x + s * .62, 4.1, 2.63), (.30, .92, .05), 'any'), (.86, .30, .28)) for s in (-1, 1)]
    out += [bx((5.0, 3.35, 2.54), (1.5, 3.3, .12), 'metal', skip=('-z',)), col(bx((5.0, 3.35, 2.60), (1.3, 3.1, .08), 'any', skip=('-z',)), (.80, .78, .72)), bx((5.0, 4.2, 2.65), (.8, .9, .05), 'glow'), bx((5.0, .9, 3.2), (1.8, .16, 1.2), 'metal')]
    for i in range(6): out.append(bx((-5.2 + i * 2.08, 6.12, 0), (.10, .07, 4.4), 'metal', skip=('-y',)))
    for x in (-3.5, 2.5): out += [rbox((x, 6.32, 0), (1.7, .42, 1.6), .12, 'metal').tint(lambda x, y, z: np.tile((.86, .87, .88), (len(x), 1))), bx((x, 6.55, 0), (1.2, .06, 1.1), 'pane', skip=('-y',))]
    out += [lathe([(0, .22), (.30, .60), (.45, .95), (.42, .88), (.16, 0)], 'white', 14, 'y').moved(rot('x', .9), (-.6, 6.45, -.9)), tube([(-.6, 6.1, -.9), (-.6, 6.6, -.9)], .09, 'metal', 5), tube([(4.6, 6.1, -1.2), (4.6, 8.0, -1.2)], .05, 'metal', 4), tube([(4.1, 7.8, -1.2), (5.1, 7.8, -1.2)], .04, 'metal', 4), tube([(4.25, 7.4, -1.2), (4.95, 7.4, -1.2)], .04, 'metal', 4)]
    A = [(.18, .35, .70), WHITE] * 4; aw = roofing(7.2, [(2.5, 5.55, 0), (3.6, 5.1, 1), (4.7, 4.5, 0)], A, .12, 2); out += [p.moved(t=(-1.2, 0, 0)) for p in aw] + [valance(7.2, 4.5, 4.7, A, .6, t=(-1.2, 0, 0))] + [tube([(x, 0, 4.6), (x, 4.5, 4.6)], .07, 'metal', 5) for x in (-4.7, 2.3)]
    return out + sum([wheel(x, z) for x in (-3.0, -.9) for z in (-2.2, 2.2)], []) + [tube([(6.3, 1.0, -.9), (8.2, 1.0, 0), (6.3, 1.0, .9)], .13, 'dkmetal', 5), lathe([(1.0, 0), (1.0, .42), (2.1, .42), (2.35, .2), (2.5, 0)], 'white', 9, 'y', (7.0, 0, 0)).tint(lambda x, y, z: np.tile((.25, .42, .66), (len(x), 1)))]


def truck():      # generator lorry, 11.6 long, cab towards +X (middle of the box at 0)
    out = [col(rbox((0, 3.2, 0), (9, 4.4, 4.2), .28, 'any'), (.20, .46, .25))] + [col(bx((-4.1 + i * 1.02, 3.2, 0), (.14, 4.5, 4.32), 'any', skip=('-y',)), (.16, .38, .21)) for i in range(9)] + [bx((.6, 1.0, 0), (12.6, .5, 2.6), 'dkmetal')]
    f = Field((4.4, 7.9), (.7, 5.2), (-2.3, 2.3), .10); d = smax(f.box((6.1, 2.8, 0), (1.55, 1.95, 2.05), .35), (f.X - 7.75) * .92 + (f.Y - 2.9) * .38, .15); out.append(solid(f, d, 'white', 320, longest=3).tint(lambda x, y, z: np.tile((.93, .91, .85), (len(x), 1))))
    out += [bx((7.22, 3.65, 0), (.12, 1.15, 3.5), 'pane', rot('z', .39)), bx((7.66, 1.35, 0), (.25, .5, 3.9), 'dkmetal')] + [bx((6.2, 3.55, s * 2.06), (1.5, 1.1, .08), 'pane') for s in (-1, 1)] + [ball((7.66, 1.95, s * 1.5), .28, 'glow', 8, 5, (.5, 1, 1)) for s in (-1, 1)] + [tube([(6.9, 3.9, s * 2.1), (7.1, 3.9, s * 2.6), (7.1, 3.2, s * 2.6)], .09, 'dkmetal', 4) for s in (-1, 1)]
    out += [rbox((-2.4, 5.6, 0), (2.4, .6, 2.6), .1, 'metal')] + [bx((-3.3 + i * .36, 5.93, 0), (.14, .06, 2.2), 'dkmetal') for i in range(6)] + [tube([(3.4, 5.2, -1.2), (3.4, 6.4, -1.2), (3.0, 6.7, -1.2)], .2, 'metal', 7), bx((-4.52, 3.2, 0), (.06, 3.4, .10), 'dkmetal')]
    return out + sum([wheel(x, z) for x in (-3, -1, 5.9) for z in (-1.75, 1.75)], [])


def tent():      # beer tent, 34 x 20, eaves at 7, ridge at 12
    W, D, H, R = 34, 20, 7, 12; n = 12; cols = [(.18, .43, .82) if i % 2 == 0 else (.96, .94, .90) for i in range(n)]; prof = [(-D / 2 - .5, H - .1, 0), (-D / 3, H + 1.45, 1), (-D / 6, H + 3.1, 1), (-.2, R - .05, .2), (.2, R - .05, .2), (D / 6, H + 3.1, 1), (D / 3, H + 1.45, 1), (D / 2 + .5, H - .1, 0)]
    out = roofing(W + .4, prof, cols, .42, 4) + [valance(W + .4, H - .08, D / 2 + .52, sum([[c, c] for c in cols], []), 1.15)]
    for s in (-1, 1):
        g = [(-D / 2 - .4, H - .1), (D / 2 + .4, H - .1), (0, R - .3)]; out.append(col(extr(g, 0, .15, 'canvas').moved(rot('y', s * PI / 2), (s * (W / 2 + .05), 0, 0)), (.92, .90, .86))); out.append(valance(D + .8, H - .08, 0, [(.18, .43, .82), WHITE] * 8, 1.1, rot('y', s * PI / 2), (s * (W / 2 + .24), 0, 0)))
        out += [tube([(s * W / 2, H - .2, z), (s * W / 2, 0, z)], .20, 'metal', 6) for z in (-D / 2, D / 2)] + [tube([(s * (W / 2 - 3), R - .3, 0), (s * (W / 2 - 3), R + 3.2, 0)], .13, 'metal', 5), ball((s * (W / 2 - 3), R + 3.3, 0), .28, 'brass', 7, 5), sheet([[(s * (W / 2 - 3) + .1 + t, R + 3.0 - q * (1 - t / 3.0) * 1.3 - .35 * (1 - (1 - t / 3) ) * .6, .22 * sin(t * 2)) for t in (0, .75, 1.5, 2.25, 3.0)] for q in (0, 1)], 'canvas', up=(0, 0, 1)).tint(lambda x, y, z: np.tile(RED if s < 0 else GOLD, (len(x), 1)))]
    out += [tube([(x, H - .2, z), (x, 0, z)], .20, 'metal', 6) for x in (-W / 4, 0, W / 4) for z in (-D / 2, D / 2)] + [bx((0, .1, 0), (W - 1, .2, D - 1), 'plank', skip=('-y',))]
    for z in (-6, 0, 6): out += [bx((0, 2.2, z), (W - 8, .25, 1.8), 'top')] + [bx((0, 1.3, z + s * 1.6), (W - 8, .2, .8), 'plank') for s in (-1, 1)] + [bx((x, 1.1, z), (.25, 2.0, 1.5), 'plank') for x in (-11, -4, 4, 11)]
    for i in range(16): x = -12 + i * 1.6; z = 6 + (.45 if i % 2 else -.4); out += [lathe([(2.33, .20), (2.95, .26)], 'beer', 7, 'y', (x, 0, z)), ball((x, 2.98, z), .27, 'foam', 7, 3, (1, .5, 1), 0)]
    return out


def table():      # trestle table 6 x 2.2 with benches, along X, top at 2.35
    out = [bx((0, 2.26, -.74 + i * .74), (6, .18, .70), 'top').tint(lambda x, y, z, i=i: np.tile(np.array((.70, .50, .31)) * (.9, 1.05, .97)[i], (len(x), 1))) for i in range(3)]
    for s in (-1, 1):
        out += [bx((0, 1.32, s * 1.9), (6, .16, .85), 'top').tint(lambda x, y, z: np.tile((.62, .43, .26), (len(x), 1)))]
        for x in (-2.3, 2.3): out += [bx((x, 1.1, s * .55), (.14, 2.3, .14), 'dkmetal', rot('x', s * .22)), bx((x, .62, s * 1.9), (.12, 1.24, .7), 'dkmetal')]
    return out + [q.moved(t=(x, 2.35, z)) for x, z in ((-1.1, .5), (1.0, -.5), (2.4, .4)) for q in [lathe([(0, .3), (.08, .55), (.09, .5), (.05, 0)], 'white', 10, 'y'), ball((0, .12, 0), .36, 'crust', 6, 4, (1.05, .4, .5))]]


def bar():      # wine bar 7 x 2 behind the front +Z with a scalloped sunshade, 6.8 across, on a pole; top at 2.6
    out = [bx((0, 2.52, 0), (7.4, .22, 2.4), 'top')] + [col(bx((-3.2 + i * .582, 1.2, 0), (.56, 2.4, 2), 'board', skip=('-y', '+y')), np.array((.94, .90, .80)) * (.9 + .1 * (i % 2))) for i in range(12)]
    n = 8; a = np.linspace(0, TAU, 2 * n + 1); P = [[(q * cos(t), y, q * sin(t)) for t in a] for q, y in ((.05, 7.0), (1.7, 6.6), (3.4, 5.75))]; p = sheet(P, 'canvas', angle=20); f = lambda x, y, z: np.array(RED if int((math.atan2(z, x) % TAU) / TAU * n) % 2 else WHITE); p = facet(p, f); out = [p, sheet([[(x, y - .15, z) for x, y, z in r] for r in P], 'under', up=(0, -1, 0))] + out
    v = [[(3.4 * cos(t), 5.75, 3.4 * sin(t)) for t in a], [(3.43 * cos(t), 5.3 - (.22 if i % 2 else 0), 3.43 * sin(t)) for i, t in enumerate(a)]]; q = grid_part(v, 'canvas', 20); c = q.V[q.F].mean(1) * [1, 0, 1]; fn = np.cross(q.V[q.F[:, 1]] - q.V[q.F[:, 0]], q.V[q.F[:, 2]] - q.V[q.F[:, 0]]); q = q if (fn * c).sum() > 0 else grid_part(v, 'canvas', 20, True); q.lit = .5; out.append(facet(q, f)); out = [p.moved(t=(0, 0, .95)) if p.mat in ('canvas', 'under') else p for p in out]
    bt = [(0, 0), (0, .2), (.85, .21), (1.15, .08), (1.5, .08), (1.52, 0)]; out += [lit(tube([(0, 2.6, .95), (0, 7.0, .95)], .11, 'metal', 6)), ball((0, 7.1, .95), .2, 'brass', 7, 5)] + [lathe([(y + 2.63, r) for y, r in bt], 'bottle', 7, 'y', (-2.7 + i * .62, 0, -.45)) for i in range(8)] + [lathe([(2.63, .3), (3.3, .46), (3.3, .40), (3.0, 0)], 'metal', 10, 'y', (2.9, 0, -.2)), lathe([(3.0, .16), (3.7, .17), (3.95, .07), (4.2, .07)], 'bottle', 7, 'y', (2.9, 0, -.2)).moved(rot('z', .0))]
    return out


def mast():      # floodlight mast 16 high, two lamps at x = -2 and 2
    out = [lathe([(0, 1.0), (.35, .95), (.5, .62), (1.6, .46), (1.75, .52), (1.9, .40), (16.2, .26), (16.3, 0)], 'dkmetal', 10, 'y', angle=35), tube([(-2.4, 16, 0), (2.4, 16, 0)], .16, 'dkmetal', 6), bx((0, 1.1, .5), (.5, .9, .3), 'metal')]
    for s in (-1, 1): out += [extr([(-.55, -.45), (.55, -.45), (.70, -.35), (.45, .38), (-.45, .38), (-.70, -.35)], -.5, .5, 'dkmetal').moved(t=(s * 2, 15.6, 0))] + [bx((s * 2 + x, 16.05, 0), (.06, .22, .8), 'dkmetal') for x in (-.24, 0, .24)] + [tube([(s * .2, 15.0, 0), (s * 1.3, 15.9, 0)], .07, 'dkmetal', 4)]
    return out


# ------------------------------------------------------------------ rides
def horse():      # carousel horse, faces +X, pole through y = 0, 4.2 long
    f = Field((-2.3, 2.75), (-1.9, 2.35), (-.75, .75), .075); d = smin(f.ball((-.75, 0, 0), .66, (1.15, .95, .82)), f.ball((.62, .02, 0), .62, (1.2, 1.0, .86)), .5); d = smin(d, chain(f, [(1.0, .25, 0, .50), (1.45, 1.0, 0, .34), (1.62, 1.55, 0, .30)], .2), .25); d = smin(d, chain(f, [(1.62, 1.62, 0, .30), (2.15, 1.20, 0, .20), (2.35, 1.02, 0, .17)], .12), .12)
    A = np.abs(f.Z); m = type('B', (), {})(); m.X, m.Y, m.Z = f.X, f.Y, A; leg = lambda P: chain(m, P, .08); d = smin(d, leg([(.95, -.25, .30, .24), (1.65, -.55, .30, .15), (1.45, -1.15, .30, .10), (1.25, -1.35, .30, .13)]), .15); d = smin(d, leg([(-.95, -.2, .32, .32), (-1.05, -.85, .32, .17), (-1.65, -1.25, .32, .10), (-1.85, -1.45, .32, .13)]), .15); d = smin(d, cap(m, (1.48, 1.80, .15), (1.42, 2.12, .20), .10, .03), .05)
    def tc(x, y, z): c = np.tile((.97, .95, .90), (len(x), 1)); c = lay(c, (.80, .62, .52), .5 * step(2.15, 2.45, x) * (y > .5)); hoof = np.maximum((y < -1.18) * (x > .9), (y < -1.32) * (x < -1.5)); return lay(c, (.84, .62, .22), hoof)
    out = [solid(f, d, 'horse', 420, longest=1.6).tint(tc)]
    sd = Field((-.75, .75), (-.5, 1.0), (-.85, .85), .06); s = smax(sd.ball((0, -.02, 0), .70, (1.3, 1, .98)), np.abs(sd.X) - .46, .05); s = smax(s, -.25 - sd.Y, .05); out.append(solid(sd, s, 'gloss', 90, longest=1).tint(lambda x, y, z: lay(np.tile((.80, .12, .16), (len(x), 1)), (.90, .70, .25), 1. * (y < -.08)))); out.append(col(rbox((0, .74, 0), (.72, .16, .55), .07, 'gloss'), (.36, .16, .09)))
    for i in range(5): t = i / 4; out.append(col(ball((1.02 + .40 * t, .95 + .85 * t, 0), .26 - .06 * t, 'mane', 6, 4, (1.15, .8, .55)), (.88, .68, .30)))
    out += [col(tube([(-1.45, .25, 0), (-1.95, .15, 0), (-2.15, -.45, 0), (-1.95, -.95, 0)], [.13, .24, .22, .05], 'mane', 6), (.88, .68, .30)), *[lit(tube([(2.2, 1.22, s * .24), (1.75, 1.10, s * .36), (1.2, .85, s * .50), (.6, .72, s * .42)], .035, 'brass', 3), .6) for s in (-1, 1)]] + [ball((1.80, 1.62, s * .25), .07, 'black', 5, 4) for s in (-1, 1)]
    return out + [col(ball((1.28, .35, s * .52), .15, 'gloss', 6, 4, (1, 1, .5)), (.20, .45, .80)) for s in (-1, 1)]


def gondola():      # cabin hanging from y = 0; shell in the instance's colour; the game adds the lit window band (radius 1.58, y -3.42 to -2.48)
    a = np.linspace(0, TAU, 7); s = lathe([(-4.55, 0), (-4.55, 1.0), (-4.35, 1.40), (-3.44, 1.62), (-3.40, 1.70), (-3.32, 1.62)], 'tone', 12, 'y', angle=30); r = lathe([(-2.46, 1.62), (-2.36, 1.95), (-2.22, 1.95), (-1.75, 1.25), (-1.30, .55), (-1.18, .20), (-1.10, 0)], 'tone', 12, 'y', angle=30)
    u = lathe([(-2.40, 1.95), (-2.40, 0)], 'under', 12, 'y'); n = np.cross(u.V[u.F[0, 1]] - u.V[u.F[0, 0]], u.V[u.F[0, 2]] - u.V[u.F[0, 0]]); u = u if n[1] < 0 else Part(u.V, u.F[:, ::-1], -u.N[:, ::-1], 'under')
    return [s, r, u, lathe([(-2.34, 1.97), (-2.34, 2.0), (-2.24, 2.0), (-2.24, 1.97)], 'white', 12, 'y'), lathe([(-3.62, 1.60), (-3.62, 1.65), (-3.52, 1.66), (-3.52, 1.62)], 'white', 12, 'y')] + [bx((1.62 * cos(t), -2.9, 1.62 * sin(t)), (.10, 1.05, .10), 'white', skip=('-y', '+y')) for t in np.arange(12) / 12 * TAU] + [lit(tube([(0, -1.15, 0), (0, -.1, 0)], .11, 'metal', 6)), tube([(0, -.05, -.5), (0, -.05, .5)], .16, 'metal', 7), ball((0, -1.05, 0), .22, 'brass', 7, 5)]


def octohead():      # octopus on the column at y = 0, 6.8 high with its party hat; faces +X
    f = Field((-3.4, 3.4), (-.9, 5.9), (-3.4, 3.4), .15); d = smin(f.ball((-.25, 2.9, 0), 2.75, (1.0, .98, .98)), f.ball((.15, .7, 0), 2.5, (1, .62, 1)), .8)
    for k in range(5): a = (k + .5) / 5 * TAU; d = smin(d, chain(f, [(1.9 * cos(a), .2, 1.9 * sin(a), .60), (2.7 * cos(a), -.3, 2.7 * sin(a), .42), (3.0 * cos(a + .12), .15, 3.0 * sin(a + .12), .26)], .2), .35)
    for s in (-1, 1): d = smin(d, f.ball((2.0, 3.15, s * 1.0), .92, (.8, 1, 1)), .25);
    d = smax(d, -cap(f, (2.9, 1.35, -.75), (2.9, 1.35, .75), .16) , .1)
    S = [(-1.7, 4.6, 1.1, .55), (-2.6, 3.2, -.6, .7), (-.9, 5.3, -1.0, .5), (.7, 5.0, 1.3, .42), (-1.5, 3.4, 2.1, .6), (.2, 3.6, -2.5, .55), (-2.4, 2.2, 1.4, .5), (-1.6, 4.3, -1.7, .45), (.9, 3.3, 2.4, .38), (1.0, 4.9, -1.2, .36)]
    def tc(x, y, z):
        c = mix((.52, .24, .84), (.68, .40, .95), step(0, 5, y)); q = np.stack([x, y, z], 1); s = np.max([step(k * 1.12, k * .9, np.linalg.norm(q - np.array(p), axis=1)) for *p, k in S], 0); c = lay(c, (.86, .66, 1), .8 * s); return lay(c, (.98, .55, .72), .55 * np.max([step(.75, .3, np.linalg.norm(q - np.array((2.45, 1.95, t * 1.75)), axis=1)) for t in (-1, 1)], 0))
    out = [solid(f, d, 'octo', 1300, longest=1.5).tint(tc)] + [ball((2.36, 3.25, s * 1.0), .74, 'white', 12, 8, (.75, 1, 1)) for s in (-1, 1)] + [ball((2.72, 3.20, s * .92), .40, 'black', 10, 7, (.6, 1, 1)) for s in (-1, 1)] + [ball((2.94, 3.38, s * .92 + .13), .12, 'white', 5, 4) for s in (-1, 1)]
    h = lathe([(0, .95), (2.0, .05), (2.02, 0)], 'gloss', 14, 'y', angle=40); h = facet(h, lambda x, y, z: np.array(GOLD if int(((math.atan2(z, x) % TAU) / TAU * 14 + y * 2.0)) % 2 else (.18, .75, .85))); M = rot('z', .22); h.lit = .4
    return out + [p.moved(M, (-.5, 5.45, .2)) for p in (h, ball((0, 2.1, 0), .32, 'any', 8, 6), lathe([(-.05, .9), (-.05, 1.08), (.10, 1.08), (.10, .9)], 'white', 14, 'y'))]


def tentacle():      # arm along +X, 15 long, from the head to the tub; light strip lies on top at y = .8
    P = [(0, 0, 0), (2.5, .12, 0), (6, .15, 0), (10, .1, 0), (13.4, 0, 0), (15, -.05, 0)]; R = [.95, .84, .70, .56, .46, .42]; p = tube(P, R, 'octo', 10); p = p.tint(lambda x, y, z: lay(mix((.52, .24, .84), (.70, .42, .96), step(-.6, .7, y)), (.96, .78, .98), .85 * step(-.25, -.5, y / np.interp(x, [0, 15], [.95, .42]))))
    return [p, bx((7.8, .66, 0), (13.6, .22, .36), 'metal')] + [col(ball((1.4 + i * 1.12, .12, s * (.80 - .036 * (1.4 + i * 1.12))), .22 - .007 * i, 'octo', 6, 4, (1, 1, .5)), (.96, .78, .98)) for i in range(12) for s in (-1, 1)]


def rider(c, k, arms=True, s=1.):      # sitting child from the waist up, y = 0 at the seat
    sk = SKIN[k % 5]; out = [col(lathe([(0, .34), (.5, .30), (.78, .20), (.86, 0)], 'any', 8, 'y'), c), col(ball((0, 1.18, 0), .34, 'skin', 8, 6), sk), col(ball((0, 1.27, -.05), .36, 'hair', 8, 4, (1, 1, 1), -.05), HAIR[(k * 2 + 1) % 5])]
    if arms: out += [tube([(q * .28, .68, 0), (q * .62, 1.1, .1), (q * .62, 1.65, .12)], [.12, .10, .08], 'skin', 5).tint(lambda x, y, z: np.where((y < 1.0)[:, None], np.array(c), np.array(sk))) for q in (-1, 1)]
    return [p.moved(np.diag([s] * 3)) for p in out]


def tub():      # round tub 4.4 across with three riders, instance's colour; hangs from y = 3.9
    out = [lathe([(0, 0), (0, 1.2), (.15, 1.75), (.8, 2.08), (1.55, 2.2), (1.72, 2.2), (1.74, 2.05), (1.5, 1.95)], 'tone', 20, 'y', angle=40), lathe([(1.5, 1.95), (1.05, 1.80), (1.05, 1.0), (.55, .95), (.50, 0)], 'dkmetal', 16, 'y')] + [lathe([(.58, 1.99), (.62, 2.06), (.86, 2.15), (.90, 2.10)], 'white', 20, 'y')]
    fc = np.cross(out[1].V[out[1].F[0, 1]] - out[1].V[out[1].F[0, 0]], out[1].V[out[1].F[0, 2]] - out[1].V[out[1].F[0, 0]]); c = out[1].V[out[1].F[0]].mean(0) * [1, 0, 1]
    out += [lit(tube([(0, .5, 0), (0, 3.8, 0)], .13, 'metal', 6)), lathe([(1.55, 0), (1.60, .75), (1.70, .75), (1.72, 0)], 'metal', 12, 'y'), ball((0, 3.85, 0), .45, 'brass', 9, 7)]
    for k, a in enumerate((0, 2.1, 4.2)): out += [p.moved(rot('y', a), (1.3 * sin(a), 1.02, 1.3 * cos(a))) for p in rider(((.92, .30, .22), (.20, .45, .78), (.96, .76, .24))[k], k, k != 1)]
    return out


def chair():      # swing chair on four chains, 6.8 below y = 0, with a child; seat in the instance's colour, faces +Z
    y = -6.8; out = [col(bx((0, -3.4, 0), (.01, .01, .01), 'metal'), (0, 0, 0))] if False else []
    P = [(z, h) for z, h in ((.62, .02), (.45, .10), (-.35, .0), (-.55, .25), (-.68, 1.15))]; seat = sheet([[(x, y + h, z) for x in (-.68, -.3, .3, .68)] for z, h in P], 'tone', angle=40); und = sheet([[(x, y + h - .12, z - (.10 if h > .2 else 0)) for x in (-.68, -.3, .3, .68)] for z, h in P], 'tone', up=(0, -1, -.6), angle=40); out += [seat, und]
    out += [p.moved(t=(0, y + .12, -.12)) for p in rider((.24, .38, .66), 1, False)] + [tube([(s * .18, y + .28, .05), (s * .20, y + .28, .72), (s * .22, y - .45, .95)], [.17, .15, .10], 'denim', 5) for s in (-1, 1)] + [ball((s * .22, y - .52, 1.02), .14, 'shoe', 5, 4, (.8, .7, 1.4)) for s in (-1, 1)] + [tube([(s * .22, y + .85, -.10), (s * .55, y + 1.0, .15), (s * .62, y + 1.35, -.05)], .09, 'skin', 4) for s in (-1, 1)]
    return out + [tube([(s * .66, y + h, z), (s * .60, 0, z * .3)], .035, 'metal', 3, caps=False) for s in (-1, 1) for z, h in ((.5, .1), (-.62, .9))] + [tube([(-.68, y + .62, .42), (.68, y + .62, .42)], .05, 'metal', 4)]


def mousecar():      # wild mouse, faces +X, 2.9 long, rails at y = 0; shell in the instance's colour
    f = Field((-1.5, 2.0), (.1, 1.8), (-1.0, 1.0), .055); d = f.box((-.05, .78, 0), (1.2, .46, .74), .28); d = smin(d, f.ball((1.05, .98, 0), .66, (1.15, .85, 1.0)), .2); d = smin(d, f.ball((1.72, .88, 0), .20), .1); d = smax(d, -f.box((-.45, 1.4, 0), (.72, .62, .50), .15), .06)
    out = [solid(f, d, 'tone', 460, longest=.9)]
    for s in (-1, 1):
        e = lathe([(-.06, 0), (-.06, .40), (.06, .40), (.10, .33), (.06, 0)], 'tone', 12, 'x').moved(rot('y', -s * .25), (.72, 1.75, s * .56)); out += [e, col(lathe([(.08, .28), (.115, 0)], 'gloss', 10, 'x').moved(rot('y', -s * .25), (.72, 1.75, s * .56)), (1, .62, .74))]; out += [ball((1.48, 1.30, s * .27), .17, 'white', 8, 6, (.7, 1.1, 1)), ball((1.59, 1.30, s * .25), .09, 'black', 6, 5)] + [tube([(1.62, .85, s * .15), (1.75, .85 + q, s * .72)], .022, 'black', 3) for q in (-.12, .10)] + [lathe([(s * .52, 0), (s * .52, .22), (s * .74, .22), (s * .74, 0)] if s > 0 else [(-.74, 0), (-.74, .22), (-.52, .22), (-.52, 0)], 'dkmetal', 8, 'z', (x, .26, 0)) for x in (-.8, .8)]
    out += [col(ball((1.92, .92, 0), .13, 'gloss', 7, 5), (.95, .30, .40)), tube([(-1.2, .8, 0), (-1.7, .95, .15), (-2.1, 1.4, .1), (-2.35, 1.5, -.15)], [.09, .08, .06, .03], 'gloss', 5).tint(lambda x, y, z: np.tile((1, .62, .74), (len(x), 1)))]
    for k, x in enumerate((-.05, -.78)): out += [p.moved(rot('y', PI / 2) @ np.diag([.92] * 3), (x, .72, 0)) for p in rider(((.88, .26, .22), (.22, .48, .80))[k], k + 2)]
    return out


def sheep():      # 4 long, 3.2 high, faces +X
    f = Field((-1.75, 1.75), (.6, 3.1), (-1.25, 1.25), .10); d = f.ball((-.1, 1.95, 0), .98, (1.42, .95, 1.0)) + .10 * wob(f.X * 3, f.Y * 3, f.Z * 3, 1); w = solid(f, d, 'wool', 340, sym=False, longest=.8).tint(lambda x, y, z: mix((.80, .76, .68), (.97, .95, .90), step(1.1, 2.3, y))); out = [w, fuzz(w, 320, .30, .16)]
    h = Field((.9, 2.5), (1.6, 3.2), (-.75, .75), .06); g = smin(h.ball((1.62, 2.55, 0), .42, (1.0, 1, .85)), h.ball((1.98, 2.32, 0), .28, (1.15, .9, .85)), .15); out += [solid(h, g, 'face', 110, longest=.5)] + [ball((1.50, 2.70, s * .52), .16, 'face', 6, 4, (.7, .45, 1.6)) for s in (-1, 1)] + [ball((1.86, 2.66, s * .29), .06, 'white', 5, 4) for s in (-1, 1)] + [w2 for w2 in (ball((1.42, 2.95, 0), .34, 'wool', 7, 5, (1, .7, 1)),)]
    return out + [tube([(x, 1.3, z), (x, .05, z)], [.17, .13], 'face', 5) for x in (.75, -.85) for z in (-.45, .45)] + [tube([(1.25, 1.85, -.5), (1.45, 1.75, 0), (1.25, 1.85, .5)], .09, 'any', 4).tint(lambda x, y, z: np.tile(RED, (len(x), 1))), ball((1.52, 1.60, 0), .17, 'brass', 6, 5)]


# ------------------------------------------------------------------ litter
def cup():      # paper cup lying along X, middle at the origin
    b = lathe([(-.55, 0), (-.55, .33), (-.1, .38), (.22, .42), (.50, .45)], 'toned', 9, 'x'); return [b, lathe([(.48, .43), (.50, .50), (.56, .50), (.57, .44)], 'paper', 9, 'x'), lathe([(-.18, .385), (.12, .418)], 'paper', 9, 'x').moved(np.diag([1, 1.03, 1.03])), lathe([(.52, .45), (.60, .36), (.61, 0)], 'paper', 9, 'x'), tube([(.58, .1, .1), (1.15, .2, .2)], .05, 'cloth', 4)]
def fries():      # paper cone lying along X with some fries falling out
    out = [cone_(.42, 1.1, (.95, .90, .80), 9, RED).moved(rot('z', -PI / 2), (-.55, 0, 0))]; rg = np.random.default_rng(3)
    return out + [bx((x, y, z), (.50, .10, .10), 'crust', rot('y', a)).tint(lambda x, y, z: np.tile((.96, .76, .30), (len(x), 1))) for x, y, z, a in ((.55, -.12, .1, .3), (.62, .05, -.12, -.2), (.60, .18, .05, .1), (.95, -.32, .35, 1.1), (1.15, -.32, -.2, .4), (.85, -.32, -.5, 2.2))]
def tuft(k): return [p for p in cloud(1., 2 + k * 3, 110, (1, 1, 1), 50)]
def tuft_(k):
    out = tuft(k)
    for p in out: p.mat = 'flossi'
    return out
def flossstick(): return [p.moved(rot('z', -PI / 2 + .1), (1.6, 1.0, 0)) for p in cloud(1.35, 7, 260, (1, .60, .84), 240)] + [lathe([(-3.4, .10), (.6, .12)], 'paper', 7, 'x', (0, .35, 0)).moved(rot('z', .06)), lathe([(-1.5, .13), (.8, .42)], 'paper', 9, 'x', (0, .55, 0)).tint(lambda x, y, z: np.tile((.55, .80, .98), (len(x), 1)))]


PROPS = {**{f'st_{k}': (lambda a=a: stall(*a)) for k, a in STALLS.items()}, **{f'person{k}': (lambda k=k: person(k)) for k in range(5)}, **{f'tuft{k}': (lambda k=k: tuft_(k)) for k in range(2)}, **{f'chestnut{k}': (lambda k=k: chestnut(k)) for k in (1, 2)},
         **dict(booth=booth, caravan=caravan, truck=truck, tent=tent, table=table, bar=bar, mast=mast, horse=horse, gondola=gondola, octohead=octohead, tentacle=tentacle, tub=tub, chair=chair, mousecar=mousecar, duck=duckling, ducky=lambda: duckling(150, False), sheep=sheep, cup=cup, fries=fries, flossstick=flossstick)}
