"""Splash Lagoon Regatta: beach toys, sand castle, lighthouse, water wheel, sluice. In table units (1 cm). Foot at y = 0 unless noted; water, sand, caustics, labels and the ramp's board come from the game."""
from vh_lib import *
from garden import mix, lay, step, wob, sheet, join, paint
from gingerbread import col, facet, bx as _bx
from toybox import cap, chain, extr
from fouer import lit
from watchmaker import loft, slab, at, screw
from bathroom import duck
cos, sin = math.cos, math.sin
def bx(c, size, *a, **k): p = _bx(c, size, *a, **k); return lit(p, .85) if sorted(size)[1] > 2.4 else p
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 20 glowing, 26 stone, 28 weathered wood, 29 sand)
MAT.update(any=((1, 1, 1), .6, 0, 0, 0), plast=((1, 1, 1), .32, 0, .5, 0), rubber=((1, 1, 1), .38, 0, .35, 0), gloss=((1, 1, 1), .20, 0, .8, 0), toy=((1, 1, 1), .32, 0, .5, 1), flat=((1, 1, 1), .75, 0, 0, 0), flatc=((1, 1, 1), .75, 0, 0, 1), sand=((.80, .655, .43), .97, 0, 0, 29), wetsand=((.66, .52, .33), .9, 0, 0, 29), stonec=((1, 1, 1), .8, 0, 0, 1),
           stick=((.90, .82, .66), .8, 0, 0, 0), steel=((.80, .82, .85), .28, .7, .1, 0), glow=((1, .86, .42), .45, 0, 0, 20), black=((.06, .06, .07), .7, 0, 0, 0), nacre=((1, 1, 1), .4, 0, .5, 1), cloth=((1, 1, 1), .85, 0, 0, 0))
G0 = np.eye(3); RED, YEL, BLU, GRN, WHT, ORG, PNK = [np.array(c) for c in ((.86, .20, .13), (1., .76, .13), (.16, .50, .86), (.17, .68, .38), (.97, .96, .93), (1., .50, .08), (.90, .26, .60))]
def sm(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def two(P, mat, c, n=(0, 0, .04), angle=40): P = np.asarray(P, float); q = [grid_part(P + np.array(n), mat, angle), grid_part(P - np.array(n), mat, angle, True)]; return [lit(col(p, c), .95) for p in q]      # thin cloth or leaf, seen from both sides
def cyl(y0, y1, r, mat, c, n=16, axis='y', at_=(0, 0, 0), e=.12): return col(lathe([(y0, 0), (y0, r - e), (y0 + e, r), (y1 - e, r), (y1, r - e), (y1, 0)], mat, n, axis, at_, 40), c)


# ------------------------------------------------------------------ floating toys; the water is at y = 0
def fish(c):      # toy fish, nose +X, 5.4 long
    c = np.array(c); f = Field((-2.6, 2.6), (-1.0, 1.9), (-1.1, 1.1), .075); X, Y, Z = f.X, f.Y, f.Z; k = np.clip((X + 2.3) / 4.6, 0, 1); w = .95 * np.sin(np.clip(k, .02, 1) ** .8 * PI) ** .7
    d = (np.sqrt((X / 2.3) ** 2 + ((Y - .42) / 1.22) ** 2 + (Z / .86) ** 2) - 1) * .85; d = smin(d, f.ball((-1.9, .42, 0), .5, (1.3, .8, .55)), .3); d = smax(d, -(np.sqrt((X - 2.30) ** 2 + ((Y - .28) / .55) ** 2 * .3 + (Z * .5) ** 2) - .20), .05)
    p = solid(f, d, 'rubber', 620, longest=.8); p = paint(p, c, [(lambda x, y, z: .09 - np.abs(np.abs(x - .15 + .30 * (y - .4) ** 2) - .0) + .12, WHT), (lambda x, y, z: .20 - np.abs(x + 1.05 + .3 * (y - .4) ** 2), WHT)]); out = [p]
    tail = [(-2.1, -.18), (-3.1, -1.05), (-3.55, -.95), (-3.15, 0), (-3.55, .95), (-3.1, 1.05), (-2.1, .18)]; Mz = rot('x', PI / 2)
    out += [col(slab(tail, -.13, .13, 'rubber', .07, 40).moved(Mz, (0, .42, 0)), c * .92), col(slab([(-1.2, -.1), (-.9, .75), (.0, .95), (.85, .55), (1.2, -.1)], -.12, .12, 'rubber', .07, 40).moved(rot('x', -PI / 2), (0, 1.45, 0)), c * .92)]
    for s in (-1, 1):
        out += [col(ball((.15, .15, s * .92), .5, 'rubber', 9, 6, (1.1, .28, .75)), c * .88)] + [lit(q.moved(rot('y', -s * .5), (1.42, .78, s * .60)), 1) for q in [col(ball((0, 0, 0), .27, 'gloss', 10, 6, (.5, 1, 1) if False else (1, 1, .5)), WHT), col(ball((.02, 0, s * .07), .17, 'gloss', 8, 5, (1, 1, .5)), (.03, .03, .04))]]
    return out
def yacht():      # toy sailing boat, bow +X, 6.4 long, mast to 7
    def hull(k, y, dx=0): h = [((-2.8 + 6.1 * u) * k + dx, y + .22 * u * u * (y > 0), 1.32 * k * min(1, (1 - u) ** .58 * 1.35) * (.80 + .20 * min(1, u * 4))) for u in np.linspace(0, 1, 13)]; return h + [(x, y_, -z) for x, y_, z in h[-2::-1]]
    out = [col(loft([hull(.72, -.62), hull(.90, -.35), hull(1.0, .25), hull(1.03, .72)], 'rubber', 40), RED), lit(col(loft([hull(.96, .60), hull(.97, .80)], 'any', 30), (.76, .55, .33)), .95), col(tube([(x, y + .02, z) for x, y, z in hull(1.02, .74)], .11, 'rubber', 6, closed=True), WHT), col(tube([(x, y, z) for x, y, z in hull(1.0, .22)], .07, 'rubber', 5, closed=True), WHT)]
    out += [lit(col(tube([(.4, .7, 0), (.4, 7.0, 0)], [.13, .09], 'any', 8), (.86, .70, .46)), .9), col(ball((.4, 7.05, 0), .17, 'rubber', 8, 6), RED), lit(col(tube([(.35, 1.35, 0), (-3.1, 1.25, .25)], .09, 'any', 6), (.86, .70, .46)), .95), col(rbox((-1.2, .95, 0), (1.3, .5, 1.1), .14, 'rubber'), WHT)]
    main = [[(.27 - 3.3 * u * (1 - v) ** .9, 1.5 + 5.1 * v, .26 * u + .75 * sin(u * PI) * (1 - v) * .8) for u in np.linspace(0, 1, 7)] for v in np.linspace(0, 1, 8)]; jib = [[(.60 + 2.35 * (1 - v) * u + .02, 1.25 + 4.4 * v + .1 * (1 - v) * u, .45 * sin(u * PI) * (1 - v)) for u in np.linspace(0, 1, 6)] for v in np.linspace(0, 1, 7)]
    out += two(main, 'cloth', WHT) + two(jib, 'cloth', RED * 1.05); out += [lit(col(tube([(.4, 6.6, 0), (3.0, .95, 0)], .03, 'any', 4), (.9, .88, .8)), 1), lit(col(tube([(.4, 6.8, 0), (-2.7, .8, 0)], .03, 'any', 4), (.9, .88, .8)), 1)]; return out
def beachball():      # 3.4 radius, centre at the origin
    out = []; cs = [RED, WHT, YEL, WHT, BLU, WHT]; R = 3.4
    for i, c in enumerate(cs):
        rows = [[(lambda a, e, r: (r * cos(e) * cos(a), r * sin(e), r * cos(e) * sin(a)))(i * PI / 3 + PI / 3 * u, PI / 2 - .30 - (PI - .60) * v, R * (1 - .012 * (u in (0., 1.)))) for u in np.linspace(0, 1, 7)] for v in np.linspace(0, 1, 15)]; p = grid_part(rows, 'rubber', 60); t = p.V[p.F]; nn = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); p = p if np.einsum('ij,ij->i', nn, t.mean(1)).sum() > 0 else grid_part(rows, 'rubber', 60, True); out.append(col(p, c))
    cp = [(R * cos(e), R * sin(e)) for e in np.linspace(PI / 2 - .31, PI / 2, 5)]; out += [col(lathe([(y + .015, r) for r, y in cp], 'rubber', 24, 'y'), WHT), col(lathe([(y + .015, r) for r, y in cp], 'rubber', 24, 'y').moved(np.diag([1., -1., -1.])), WHT), lit(col(lathe([(3.40, .3), (3.50, .26), (3.50, .1), (3.45, 0)], 'rubber', 10, 'y'), BLU), 1)]; return out


# ------------------------------------------------------------------ sand toys
def bucket(fill=True, M=None, t=(0, 0, 0)):      # 11.9 high, rim radius 6.6, in the instance's colour; with a heap of sand
    W = np.array((1., 1., 1.)); out = [lathe([(.30, 0), (.30, 4.1), (0, 4.35), (.1, 4.75), (.7, 4.9), (2.2, 5.05), (2.4, 5.22), (2.9, 5.27), (3.1, 5.12), (8.3, 5.62), (8.5, 5.80), (9.0, 5.85), (9.2, 5.70), (10.9, 5.95), (11.2, 6.55), (11.5, 6.70), (11.85, 6.62), (11.9, 6.3), (11.3, 5.75), (6.0, 5.1), (1.0, 4.4), (.95, 0)], 'toy', 36, 'y', angle=45)]
    for i in range(10):      # moulded battlements round the belly
        a = i / 10 * TAU; out.append(rbox((5.32, 5.6, 0), (.5, 2.0, 1.5), .16, 'toy').moved(rot('y', a)))
    c = np.array((cos(.4), 0, -sin(.4))); out += [at([lathe([(-.45, 0), (-.45, .75), (.3, .8), (.55, .5), (.6, 0)], 'toy', 12, 'x', angle=40)], *(c * s * 6.55 + np.array((0, 10.3, 0))), ry=.4 + (PI if s < 0 else 0))[0] for s in (-1, 1)]
    arc = [c * 6.95 * cos(q) + np.array((0, 10.3 + 8.0 * sin(q), 0)) for q in np.linspace(0, PI, 23)]; out.append(lit(col(tube(arc, .30, 'plast', 8), WHT), .9)); out.append(lit(col(tube(arc[8:15], .52, 'plast', 10), WHT * .9), 1))
    if fill:
        g = [[((5.62 * r) * cos(a), 9.7 + 1.5 * (1 - r * r) + .28 * sin(a * 3 + r * 5) * r * (1 - r) * 3, (5.62 * r) * sin(a)) for a in np.linspace(0, TAU, 25)] for r in (1, .82, .62, .42, .2, .01)]; p = grid_part(g, 'sand', 60); t_ = p.V[p.F]; nn = np.cross(t_[:, 1] - t_[:, 0], t_[:, 2] - t_[:, 0]); out.append(p if nn[:, 1].sum() > 0 else grid_part(g, 'sand', 60, True))
    else: out += [lit(col(ball((0, 1.4, 0), 1, 'wetsand', 14, 8, (4.4, .9, 4.4)), (.70, .56, .36)), .7)]
    return out if M is None else [lit(p.moved(M, t), p.lit) for p in out]
def spade0(c=None):      # upright: neck at the origin, blade down to -8.6, D-grip at 17.6, face +Z; in the instance's colour
    rows = []
    for v in np.linspace(0, 1, 9): w = 3.25 - .25 * v - 2.6 * max(0, (v - .60) / .40) ** 2.4; b = .95 * (1 - .55 * v); u = np.linspace(-1, 1, 9); y = -8.5 * v; rows.append([(w * q, y - .0 * q, -b * (1 - q * q) + .16) for q in u] + [(w * q, y, -b * (1 - q * q) - .16) for q in u[::-1]])
    out = [loft(rows[::-1], 'toy', 45), lit(lathe([(-2.6, .15), (-1.2, .55), (.3, .85), (1.6, .66), (12.8, .55), (13.8, .62)], 'toy', 14, 'y', (0, 0, -.35)), .9)]
    g = [(-.05, 13.6)] + [(1.95 * math.copysign(abs(cos(q)) ** .8, cos(q)) * (.72 + .28 * sm(13.9, 16.2, 15.6 + 1.95 * sin(q))), 15.6 + 1.95 * sin(q)) for q in np.linspace(PI * 1.36, -PI * .36, 15)] + [(.05, 13.6)]; return out + [tube([(x, y, -.35) for x, y in g], .44, 'toy', 9), lit(tube([(x, -y, z) for x, y, z in ((0, .3, .1), (0, 3.0, -.45), (0, 6.2, -.25))], [.42, .34, .1], 'toy', 7), .95)]
def spade(): return [lit(p.moved(rot('z', -PI / 2) @ rot('y', -PI / 2), (0, .95, 0)), p.lit) for p in spade0()]      # lying face up, grip to +X
def spadeup(): return [lit(p.moved(rot('y', .8) @ rot('x', .35) @ rot('z', .2)), p.lit) for p in spade0()]      # stuck in the sand, neck at the origin
def rake():      # lying: head across Z at the origin, teeth down and forward (+X), handle to -18
    c = GRN; out = [col(rbox((0, .75, 0), (1.1, .8, 8.2), .28, 'plast', 2), c), lit(col(lathe([(-18, .3), (-17.8, .62), (-17, .66), (-13.5, .60), (-13.2, .48), (-1.6, .52), (-.8, .75), (0, .75)], 'plast', 12, 'x', (0, .75, 0), 40), c), .9)]
    for i in range(7): z = -3.45 + i * 1.15; out.append(lit(col(tube([(.3, .75, z), (1.2, .72, z), (1.75, .35, z), (1.95, -.35, z)], [.32, .30, .24, .12], 'plast', 7), c), .9))
    return out + [lit(col(tube([(-17.2, .75, 0), (-17.2, .75, .7)], .2, 'plast', 6), c), 1)]
def sieve():      # 9 radius, 4.2 high, mesh of strips and some sand left in it; already tilted
    out = [col(lathe([(.25, 7.0), (0, 7.2), (.1, 7.6), (1.0, 7.85), (1.15, 8.0), (1.5, 8.05), (1.65, 7.95), (3.4, 8.4), (3.6, 9.0), (4.0, 9.1), (4.25, 8.9), (4.1, 8.2), (.75, 7.35), (.6, 7.05)], 'plast', 44, 'y', angle=45), PNK)]
    for i in range(13):
        q = -6.6 + i * 1.1; h = math.sqrt(max(0, 7.25 ** 2 - q * q)); out += [lit(col(_bx((q, .42, 0), (.34, .16, 2 * h), 'plast', skip=()), PNK * .93), .9), lit(col(_bx((0, .50, q), (2 * h, .16, .34), 'plast', skip=()), PNK * .97), .9)]
    for i in range(3): a = i * TAU / 3 + .5; out.append(col(rbox((8.95, 3.75, 0), (1.6, .55, 2.6), .2, 'plast', 2).moved(rot('y', a)), PNK))
    f = Field((-3.6, 3.6), (.2, 2.4), (-3.2, 3.2), .16); d = f.ball((.3, .5, .2), 1, (2.9, 1.15, 2.3)) + .16 * wob(f.X, f.Y, f.Z, 1.7); out.append(solid(f, np.maximum(d, .56 - f.Y), 'sand', 260, sym=False, longest=1.6))
    return [lit(p.moved(rot('x', .12) @ rot('z', -.18)), p.lit) for p in out]
def crab():      # toy crab, front +X, about 6 across
    c = RED * 1.04; f = Field((-2.3, 2.3), (.3, 2.3), (-2.9, 2.9), .09); d = np.maximum((np.sqrt((f.X / 1.95) ** 2 + ((f.Y - .95) / 1.05) ** 2 + (f.Z / 2.45) ** 2) - 1) * 1.1, .55 - f.Y); d = d + .05 * np.sin(np.abs(f.Z) * 3.2) * sm(1.3, 1.7, f.Y); out = [col(solid(f, d, 'rubber', 520, longest=1.), c)]
    for s in (-1, 1):
        for i in range(4): x = -1.35 + i * .72; k = (i - 1.5) * .35; out.append(lit(col(tube([(x, .95, s * 2.0), (x - .1 + k * .7, 1.35, s * 3.0), (x + k * 1.4, .1, s * 3.7)], [.27, .23, .10], 'rubber', 7), c * .94), .85))
        out += [lit(col(tube([(1.3, .95, s * 1.7), (2.2, 1.05, s * 2.35), (2.8, 1.1, s * 2.2)], [.3, .26, .3], 'rubber', 7), c), .85), col(ball((3.25, 1.12, s * 2.0), 1, 'rubber', 12, 8, (.85, .48, .62)), c), lit(col(tube([(3.5, 1.15, s * 2.35), (4.15, 1.2, s * 2.35), (4.6, 1.15, s * 1.95)], [.30, .24, .06], 'rubber', 7), c), .9), lit(col(tube([(3.5, 1.1, s * 1.65), (4.0, 1.12, s * 1.45), (4.45, 1.1, s * 1.62)], [.26, .2, .05], 'rubber', 7), c), .9)]
        out += [lit(col(tube([(1.45, 1.3, s * .55), (1.75, 2.05, s * .62)], .16, 'rubber', 7), c), .9), lit(col(ball((1.8, 2.3, s * .62), .36, 'gloss', 10, 7), WHT), 1), lit(col(ball((1.98, 2.34, s * .63), .22, 'gloss', 8, 6), (.03, .03, .04)), 1)]
    return out + [lit(col(tube([(1.92, 1.0, -.55), (2.02, .85, 0), (1.92, 1.0, .55)], .07, 'any', 5), (.35, .06, .04)), 1)]
def seastar():      # plastic starfish of 2.7 radius in the instance's colour
    f = Field((-2.9, 2.9), (-.1, .85), (-2.9, 2.9), .085); a = np.arctan2(f.Z, f.X); r = np.hypot(f.X, f.Z); k = np.abs(np.mod(a / TAU * 5 + .5, 1) - .5) * TAU / 5; x, z = r * np.cos(k), r * np.sin(k); d = np.sqrt(np.maximum(x - 2.25, 0) ** 2 + z ** 2) - (.92 - .27 * np.clip(x, 0, 2.3)); h = .62 - .16 * np.clip(x, 0, 2.5); e = np.sqrt(np.maximum(d + .35, 0) ** 2 + (np.maximum(f.Y - h + .35, 0)) ** 2) - .35; p = solid(f, np.maximum(e, -f.Y), 'toy', 420, sym=False, longest=1.2); out = [p]
    for i in range(5):
        for j in range(4): r_ = .45 + j * .52; out.append(lit(ball((r_ * cos(i * TAU / 5), .58 - .14 * r_ + .02, r_ * sin(i * TAU / 5)), .13 - .015 * j, 'toy', 6, 3).tint(lambda x, y, z: np.tile((1.25, 1.25, 1.25), (len(x), 1))), 1))
    return out


# ------------------------------------------------------------------ sand
def grain(p, k=.10): c = np.array(MAT['sand'][0]); return p.tint(lambda x, y, z: lay(np.tile(c, (len(x), 1)) * (1 + k * wob(x, y, z, 1.3))[:, None], c * .74, .7 * step(.9, -.1, y)))
def castle():      # 18 x 13, keep to 10.7: four towers, walls, gate towards +Z, a flag on a lolly stick, shells pressed in
    f = Field((-10.6, 10.6), (-.3, 12.6), (-8.6, 8.6), .20); X, Y, Z = f.X, f.Y, f.Z; d = np.full(X.shape, 9.); er = .10 * wob(X, Y, Z, 1.1) + .05 * wob(X, Y, Z, 3.3)
    def tower(x, z, r, h, n):
        q = np.hypot(X - x, Z - z); rr = r * (1.12 - .22 * np.clip(Y / h, 0, 1)) + .16 * np.exp(-((Y - h * .62) / .28) ** 2) + .34 * sm(h - .9, h - .3, Y); t = np.maximum(q - rr, Y - h); a = np.arctan2(Z - z, X - x); cr = np.abs(np.mod(a / TAU * n, 1) - .5) * TAU / n * r; ring_ = np.maximum(np.maximum(np.abs(q - r * .98) - .42, cr - r * PI / n * .52), np.abs(Y - h) - .95); return np.minimum(smax(t, -np.maximum(q - r * .62, h - .45 - Y), .1), ring_)
    for x, z, r, h, n in ((-6, -4, 2.7, 7.3, 8), (6, -4, 2.7, 7.3, 8), (-6, 4, 2.7, 6.5, 8), (6, 4, 2.7, 6.5, 8), (0, -1, 3.7, 10.6, 10)): d = np.minimum(d, tower(x, z, r, h, n))
    for c, h in (((0, 2.1, -4), (6, 2.3, .8)), ((0, 2.1, 4), (6, 2.3, .8)), ((-6, 2.1, 0), (.8, 2.3, 4)), ((6, 2.1, 0), (.8, 2.3, 4))):
        d = smin(d, f.box(c, h, .3), .25); L = X if h[0] > 1 else Z; W = np.abs(Z - c[2]) if h[0] > 1 else np.abs(X - c[0]); d = np.minimum(d, np.maximum(np.maximum(np.maximum(np.abs(np.mod(L, 1.9) - .95) - .48, np.abs(L) - max(h[0], h[2])), W - .62), np.maximum(Y - 5.15, 4.0 - Y)))
    d = np.maximum(d, -d * 0 + -99); gate = f.box((0, 2.4, 4.7), (2.1, 2.9, 1.0), .35); d = smin(d, gate, .2); hole = np.maximum(np.where(Y < 1.9, np.abs(X) - 1.15, np.hypot(X, Y - 1.9) - 1.15), np.maximum(4.9 - Z, Z - 7)); d = smax(d, -hole, .08)
    for x, y, z, sx, sz in ((0, 7.0, 2.6, 1, 0), (-6, 4.6, 6.6, 1, 0), (6, 4.6, 6.6, 1, 0), (0, 4.9, 2.7, 1, 0)): d = smax(d, -(np.maximum(np.maximum(np.where(Y < y, np.abs(X - x) - .36, np.hypot(X - x, Y - y) - .36), y - .8 - Y), np.abs(Z - z) - .55)), .06)
    base = f.ball((0, -.9, 0), 1, (10.3, 1.7, 8.2)) * 1.; d = smin(d, base, .5) + er; d = np.maximum(d, -.25 - Y); out = [grain(solid(f, d, 'sand', 5200, sym=False, longest=1.6, hard=45))]
    out += [lit(col(tube([(0, 10, -1), (0, 17, -1)], .16, 'any', 7), (.88, .80, .62)), .95)] + two([[(3.5 * u, 14.75 + 2.15 * v - .1 * u, -1 + .3 * sin(u * 5)) for u in np.linspace(0, 1, 8)] for v in (0, .5, 1)], 'cloth', RED * 1.05)
    out.append(lit(col(_bx((0, 1.2, 4.95), (2.2, 2.4, .1), 'wetsand', skip=('-y',)), (.22, .16, .09)), 1))
    for i, (x, y) in enumerate(((-3.6, 1.6), (-2.9, 3.0), (3.0, 1.5), (3.7, 2.9), (0, 4.4), (-4.2, 3.6), (4.3, 1.9))): out += [lit(col(p.moved(rot('z', (i % 3 - 1) * .4) @ rot('x', PI / 2) * .55, (x, y, 4.86 if x else 5.75)), ((.97, .90, .86), (.95, .79, .71), (1, 1, 1))[i % 3]), .95) for p in scallop()]
    return out
def sandpie():      # turned out of a castle bucket: 5.3 high, 3.9 radius
    f = Field((-4.4, 4.4), (-.2, 5.9), (-4.4, 4.4), .15); X, Y, Z = f.X, f.Y, f.Z; q = np.hypot(X, Z); a = np.arctan2(Z, X); r = 3.95 - .13 * Y + .13 * np.exp(-((Y - 2.35) / .22) ** 2) ; d = np.maximum(q - r, Y - 4.55); mer = np.maximum(np.maximum(np.abs(q - 2.95) - .42, np.abs(np.mod(a / TAU * 8, 1) - .5) * TAU / 8 * 2.95 - .62), np.abs(Y - 4.6) - .72); d = np.minimum(d, mer); d = smin(d, f.ball((0, -.25, 0), 1, (4.35, .8, 4.35)), .35)
    w = np.abs(np.mod(a / TAU * 4, 1) - .5) * TAU / 4 * 3.5; d = smax(d, -np.maximum(np.maximum(np.where(Y < 3.0, w - .32, np.hypot(w, Y - 3.0) - .32), 2.2 - Y), 3.2 - q), .08); d = d + .06 * wob(X, Y, Z, 1.6) + .03 * wob(X, Y, Z, 4.); return [grain(solid(f, np.maximum(d, -.15 - Y), 'sand', 760, sym=False, longest=1.6, hard=45))]
def mould(kind):      # shapes turned out of sand moulds, 1.9 high
    f = Field((-7.0, 7.0), (-.2, 2.6), (-7.0, 7.0), .16); X, Y, Z = f.X, f.Y, f.Z
    if kind == 'star': a = np.arctan2(Z, X) + PI / 2; r = np.hypot(X, Z); k = np.abs(np.mod(a / TAU * 5 + .5, 1) - .5) * TAU / 5; n = np.array((sin(.62), cos(.62))); x, z = r * np.cos(k), r * np.sin(k); s = (x - 4.5) * n[0] + z * n[1]; rel = .22 * np.exp(-(z / .16) ** 2) * sm(3.8, 3.0, x)
    elif kind == 'fish': s = np.minimum((np.sqrt((X / 3.9) ** 2 + (Z / 2.15) ** 2) - 1) * 2.0, np.maximum(np.maximum(np.abs(Z) - .35 - .75 * (-2.6 - X), X + 2.6), -4.9 - X)); s = np.minimum(s, 9); rel = .16 * np.exp(-(np.abs(np.mod(X * 1.1 + .35 * np.abs(Z), 1) - .5) / .16) ** 2) * sm(1.6, 1.2, X) * sm(-2.6, -2.2, X) + .3 * np.exp(-((X - 2.5) ** 2 + (Z - .6) ** 2) / .06)
    else: r = np.hypot(X, Z - 3.0); a = np.arctan2(X, -(Z - 3.0)); s = np.maximum(np.maximum(r - 6.3 - .16 * np.cos(a * 13), np.abs(X) * cos(1.22) - (3.0 - Z) * sin(1.22) * 1.0), -9); s = np.minimum(s, f.box((0, 0, 3.0), (1.6, 9, .7), .2)); rel = .18 * (.5 - .5 * np.cos(a * 13)) * sm(1.2, 2.4, r)
    h = 1.9; e = np.sqrt(np.maximum(s + .5, 0) ** 2 + np.maximum(Y - h + .5, 0) ** 2) - .5; e = np.maximum(e, np.minimum(np.maximum(s, Y - h), 0)) ; e = smax(e, s - .0 + .18 * (Y - 1), .1); d = e + rel * sm(1.2, 1.7, Y) + .05 * wob(X, Y, Z, 1.8); return [grain(solid(f, np.maximum(d, -.15 - Y), 'sand', 620, sym=False, longest=1.8, hard=45))]
def scallop():      # shell, ribbed fan of 1.25, hinge at the origin, opening to -Z, in the instance's colour
    P = []; n = 15
    for k, (r, y) in enumerate(((1.27, .03), (1.10, .26), (.78, .46), (.40, .44), (.05, .22))): P.append([(r * sin(a) * (1 + .03 * (i % 2)), y + (.05 if i % 2 else 0) * (r > .3), -r * cos(a) * (1 + .05 * (i % 2)) + .1) for i, a in enumerate(np.linspace(-1.15, 1.15, n))])
    p = grid_part(P, 'nacre', 25); t = p.V[p.F]; nn = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); p = p if nn[:, 1].sum() > 0 else grid_part(P, 'nacre', 25, True); p.tint(lambda x, y, z: np.tile((1., 1., 1.), (len(x), 1)) * (1 - .16 * (.5 + .5 * np.sin(np.hypot(x, z) * 14)))[:, None]); return [p, col(_bx((0, .13, .14), (.46, .13, .18), 'nacre'), (.95, .95, .95))]
def pebble(): p = ball((0, .02, 0), 1, 'stonec', 8, 5, (1.05, .62, .86)); p.V = p.V * (1 + .10 * np.sin(p.V[:, :1] * 3 + 1) * np.cos(p.V[:, 2:] * 2.6)); return [p]
def rock(k):      # boulder of about 1 radius in the instance's colour
    g = np.random.default_rng(70 + k); f = Field((-1.35, 1.35), (-.8, 1.1), (-1.35, 1.35), .05); d = f.ball((0, 0, 0), 1, (1.12, .80, .98))
    for i in range(9): n = g.normal(size=3); n[1] *= .7; n /= np.linalg.norm(n); d = smax(d, f.X * n[0] + f.Y * n[1] + f.Z * n[2] - g.uniform(.66, .86), .09)
    d = d + .035 * wob(f.X, f.Y, f.Z, 3.) + .015 * wob(f.X, f.Y, f.Z, 8.); return [solid(f, d, 'stonec', 230, sym=False, longest=.8, hard=35).tint(lambda x, y, z: np.tile((1., 1., 1.), (len(x), 1)) * (1 + .14 * wob(x, y, z, 2.5) - .22 * step(.1, -.4, y))[:, None])]


# ------------------------------------------------------------------ the island
def lighthouse():      # 20 high, base radius 3.1; door towards +Z
    r = lambda y: 2.72 - (y - 1) * .037; out = [col(lathe([(-.6, 3.5), (.3, 3.45), (.55, 3.2), (.9, 3.15), (1.0, 2.8)], 'plast', 36, 'y', angle=40), (.60, .59, .57))]
    for i in range(4): y0, y1 = 1 + i * 3.4, min(14.6, 4.4 + i * 3.4); out.append(col(lathe([(y0, r(y0)), (y0 + .05, r(y0) + .03), (y1 - .05, r(y1) + .03), (y1, r(y1))], 'plast', 36, 'y', angle=40), RED if i % 2 == 0 else WHT))
    out += [col(lathe([(14.2, r(14.2)), (14.7, 2.75), (14.75, 2.95), (15.1, 2.95), (15.15, 2.8), (15.15, 0)], 'plast', 36, 'y', angle=40), WHT)] + [col(rbox((2.45, 14.35, 0), (.5, .5, .22), .05, 'plast').moved(rot('y', a)), WHT) for a in np.linspace(0, TAU, 13)[:-1]]
    ring = lambda R, y, w, c: lit(col(tube([(R * cos(a), y, R * sin(a)) for a in np.linspace(0, TAU, 29)[:-1]], w, 'plast', 6, closed=True), c), .95); BK = (.10, .11, .13)
    out += [ring(2.72, 16.35, .10, BK), ring(2.72, 15.8, .06, BK)] + [lit(col(tube([(2.72 * cos(a), 15.1, 2.72 * sin(a)), (2.72 * cos(a), 16.35, 2.72 * sin(a))], .07, 'plast', 5), BK), .95) for a in np.linspace(0, TAU, 15)[:-1]]
    out += [lit(lathe([(15.15, .5), (15.4, .85), (16.0, 1.0), (16.9, 1.0), (17.3, .7), (17.5, 0)], 'glow', 18, 'y'), 1), ring(1.55, 15.3, .16, WHT), ring(1.55, 17.55, .16, WHT)] + [lit(col(tube([(1.55 * cos(a), 15.2, 1.55 * sin(a)), (1.55 * cos(a), 17.6, 1.55 * sin(a))], .08, 'plast', 5), WHT), .95) for a in np.linspace(0, TAU, 9)[:-1]]
    out += [col(lathe([(17.45, 0), (17.5, 2.05), (17.65, 2.12), (17.8, 2.0), (18.6, 1.25), (19.3, .5), (19.5, .28), (19.55, 0)], 'plast', 28, 'y', angle=35), RED), col(ball((0, 19.85, 0), .38, 'gloss', 12, 8), BK), lit(col(tube([(0, 20, 0), (0, 21.4, 0)], [.06, .03], 'any', 5), BK), 1)]
    door = [(-.75, 0), (.75, 0), (.75, 1.9)] + [(.75 * cos(a), 1.9 + .75 * sin(a)) for a in np.linspace(0, PI, 9)[1:-1]] + [(-.75, 1.9)]; Mz = rot('x', PI / 2)
    out += [lit(col(slab([(x * 1.32, -y * 1.1 + .1) for x, y in door], 0, .34, 'plast', .08, 40).moved(Mz, (0, .75, 2.55)), WHT), .95), lit(col(slab([(x, -y) for x, y in door], 0, .42, 'plast', .06, 40).moved(Mz, (0, .8, 2.55)), BLU * .9), 1), lit(col(ball((.45, 2.0, 3.02), .11, 'gloss', 8, 5), YEL), 1)]
    for y, a in ((5.9, 0), (9.4, 0), (12.6, 0), (7.6, PI / 2), (7.6, -PI / 2), (11.2, PI / 2), (11.2, -PI / 2)):
        out += [lit(q.moved(rot('y', a), (r(y) * sin(a), y, r(y) * cos(a))), 1) for q in (col(lathe([(-.1, .62), (.12, .60), (.16, .5), (.10, .42)], 'plast', 16, 'z', angle=40), WHT if y not in (9.4,) else WHT * .9), col(disc(.46, .10, 'gloss', 16, 'z'), (.10, .16, .24)))]
    for i in range(3): out.append(lit(col(rbox((0, .15 + .0 * i - .28 * i, 3.6 + .55 * i), (2.0, .34, .7), .08, 'plast'), (.66, .65, .62)), .95))
    return out
def palm():      # 9.5 high, crown over x = 1.9
    c = lambda t: np.array((1.95 * t * t, 8.1 * t, 0)); out = []
    for i in range(11): t0, t1 = i / 11, (i + 1.25) / 11; a, b = c(t0), c(min(t1, 1.02)); q = lerp_(.56, .34, t0); out.append(lit(col(tube([a, a + (b - a) * .2, b], [q * .86, q * .9, q * 1.12], 'flat', 10), np.array((.62, .45, .27)) * (1 + .10 * (i % 2))), .9))
    top = c(1.0)
    for i in range(10):
        a = i / 10 * TAU + .2 * (i % 2); d = np.array((cos(a), 0, sin(a))); s = np.array((-sin(a), 0, cos(a))); L = 4.9 if i % 2 else 5.5; up = 1.5 if i % 2 else .7; spine = lambda u: top + d * L * u * (1 - .12 * u) + np.array((0, up * 2.0 * u - (up * 2 + 2.6) * u * u, 0)); w = lambda u: 1.0 * sin(PI * min(1, u * .92 + .08)) ** .7
        L_ = [[tuple(spine(u)) , tuple(spine(u + .05) + s * w(u) * k * (.62 if j % 2 else 1.) - np.array((0, .38 * w(u), 0)))] for k in (1,) for j, u in enumerate(np.linspace(.04, .96, 17))]; R_ = [[tuple(spine(u)), tuple(spine(u + .05) - s * w(u) * (.62 if j % 2 else 1.) - np.array((0, .38 * w(u), 0)))] for j, u in enumerate(np.linspace(.04, .96, 17))]
        G = np.array((.22, .56, .20)) * (1 + .12 * (i % 3 - 1)); out += two(L_, 'flat', G, (0, .02, 0)) + two(R_, 'flat', G * 1.06, (0, .02, 0)) + [lit(col(tube([spine(u) + (0, .03, 0) for u in np.linspace(0, .95, 6)], [.10, .09, .08, .06, .04, .02], 'flat', 5), G * 1.25), 1)]
    return out + [col(ball(top + (.42 * cos(a), -.38, .42 * sin(a)), .38, 'flat', 9, 6), (.38, .24, .13)) for a in (0.4, 2.5, 4.6)]
def lerp_(a, b, t): return a + (b - a) * t


# ------------------------------------------------------------------ moving water works
def wheel():      # water wheel about Z, radius 7.4, centre at the origin
    out = []; R = 7.4
    for z in (-2.1, 2.1):
        out.append(col(lathe([(z - .38, 6.35), (z - .38, 7.0), (z - .25, 7.15), (z + .25, 7.15), (z + .38, 7.0), (z + .38, 6.35), (z + .25, 6.22), (z - .25, 6.22), (z - .38, 6.35)], 'plast', 44, 'z', angle=40), RED))
        for i in range(8): out.append(lit(col(rbox((3.7, 0, 0), (5.6, .62, .36), .12, 'plast'), RED * .95).moved(rot('z', i * PI / 4), (0, 0, z)), .9))
        out.append(col(lathe([(z - .5, 0), (z - .5, 1.7), (z - .35, 1.85), (z + .35, 1.85), (z + .5, 1.7), (z + .5, 0)], 'plast', 24, 'z', angle=40), RED))
    for i in range(8):      # scoops: curved plates
        prof = [(cos(q) * 1.45 - 1.45 + .0, sin(q) * 1.45) for q in np.linspace(-.92, .92, 7)]; ol = [(x + .16, y) for x, y in prof] + [(x - .16, y) for x, y in prof[::-1]]; p = loft([[(x, y, z) for x, y in ol] for z in (-2.4, 2.4)], 'plast', 40); out.append(col(p, YEL).moved(rot('z', -PI / 2 + i * PI / 4 - PI / 2) , (6.2 * cos(-PI / 2 + i * PI / 4), 6.2 * sin(-PI / 2 + i * PI / 4), 0)))
    return out + [lit(col(cyl(-2.82, 2.82, 1.15, 'plast', BLU, 20, 'z'), BLU), .95)] + [lit(p, 1) for z in (2.82,) for p in screw(0, 0, 0, .8, .4, 'steel') for p in [p.moved(rot('x', PI / 2), (0, 0, z))]]
def wheelframe():      # axle at y = 5 along Z from -1.4 to 8.2, stand at z = 7.2
    out = [lathe([(-1.6, .3), (-1.5, .48), (8.5, .48), (8.6, .3)], 'steel', 14, 'z', (0, 5, 0), 40), col(lathe([(6.5, .5), (6.55, 1.3), (6.75, 1.45), (7.75, 1.45), (7.95, 1.3), (8.0, .5)], 'plast', 22, 'z', (0, 5, 0), 40), YEL)]
    for s in (-1, 1): out.append(col(rbox((0, 0, 0), (1.05, 8.6, 1.05), .26, 'plast', 2).moved(rot('z', s * .33), (s * 1.75, 1.5, 7.2)), BLU)); out.append(col(rbox((s * 3.2, .55, 7.2), (2.2, .7, 2.4), .22, 'plast', 2), BLU * .85))
    return out + [col(rbox((0, 1.9, 7.2), (3.2, .7, .6), .2, 'plast', 2), BLU * .92)]
def sluice():      # posts at z = +-10 with grooves, beam at 11.2, crank and chains; the channel is 16 wide
    D = BLU * .72; out = []
    for s in (-1, 1):
        z = s * 10.; out += [col(rbox((0, 4.5, z), (1.7, 13, 1.9), .32, 'plast', 2), BLU), col(rbox((0, 1.6, z), (3.5, 1.2, 3.5), .35, 'plast', 2), D), col(rbox((0, 2.6, z), (2.6, .8, 2.7), .28, 'plast', 2), D)] + [lit(col(_bx((x, 5.2, z - s * 1.0), (.28, 11.0, .5), 'plast', skip=()), D), .9) for x in (-.68, .68)] + [col(rbox((0, 11.2, z), (2.7, 2.2, 2.7), .4, 'plast', 2), YEL * .97)]
        for y in (4.5, 6.5, 8.5): out += [lit(p, 1) for p in at(screw(0, 0, 0, .34, .2, 'steel'), M=rot('z', -PI / 2), x=.86, y=y, z=z)]
    out += [lit(col(rbox((0, 11.2, 0), (1.9, 1.5, 17.8), .30, 'plast', 2), YEL), .95)] + [lit(col(_bx((.97, 11.2, -8 + i * 1.6), (.06, .9, .7), 'plast', skip=()), (.10, .10, .11)), 1) for i in range(11)]
    out += [lit(col(tube([(x, 11.9, 0), (x, 13.0, 0)], .3, 'plast', 8), BLU), .95) for x in (0,)] + [lit(p.moved(G0, (1.2, 12.75, 0)), .95) for p in [col(tube([(0, 1.45 * cos(a), 1.45 * sin(a)) for a in np.linspace(0, TAU, 25)[:-1]], .24, 'plast', 7, closed=True), RED), cyl(-1.3, .3, .42, 'plast', RED, 12, 'x'), *[col(tube([(0, 0, 0), (0, 1.4 * cos(a), 1.4 * sin(a))], .15, 'plast', 6), RED) for a in (0, TAU / 3, 2 * TAU / 3)]]] + [lit(col(tube([(1.3, 14.2, 0), (2.4, 14.2, 0)], [.2, .28], 'plast', 8), WHT), 1)]
    return out
def leaf():      # sluice gate: .9 x 6 x 8.8, centre at the origin
    out = [lit(col(rbox((0, 0, 0), (.62, 6.0, 8.8), .16, 'plast', 2), RED), .88)]
    for s in (-1, 1): out += [lit(col(rbox((s * .30, y, 0), (.34, .5, 8.5), .12, 'plast'), RED * 1.08), .95) for y in (-2.6, 0, 2.6)] + [lit(col(rbox((s * .30, 0, z), (.32, 5.4, .5), .12, 'plast'), RED * 1.08), .95) for z in (-4.0, 0, 4.0)]
    return out + [lit(col(rbox((0, 3.15, 0), (.5, .7, 2.6), .14, 'plast'), YEL), .95), lit(col(_bx((0, -2.96, 0), (.64, .3, 8.7), 'plast', skip=()), (.09, .09, .10)), .8)]
def nozzle():      # spray gun of the hose along Z from the origin, 4.7 long
    out = [col(lathe([(-1.4, .88), (-1.3, 1.12), (.2, 1.18), (.35, 1.02), (.5, 1.02), (.6, 1.24), (2.6, 1.14), (2.75, .92), (2.9, .92), (3.0, 1.06), (3.9, .98), (4.6, .74), (4.75, .56), (4.6, .40), (4.1, .36), (4.1, 0)], 'plast', 20, 'z', angle=35), ORG)]
    out[0] = paint(out[0], ORG, [(lambda x, y, z: z - 2.9, YEL), (lambda x, y, z: .35 - z, BLU * .8), (lambda x, y, z: .10 - np.maximum(np.abs(np.hypot(x, y)), z * 0) * 1 + .28 if False else np.minimum(.36 - np.hypot(x, y), z - 4.0), (.05, .05, .06))]); return out + [lit(col(rbox((1.13 * cos(a), 1.13 * sin(a), 1.6), (.22, .22, 1.5), .08, 'plast').moved(G0), ORG * .92), .95) for a in np.linspace(0, TAU, 13)[:-1]]
def can():      # watering can, already tilted by .48 towards +X; foot of the axis at the origin
    f = GRN; b = [lathe([(0, 0), (0, 5.4), (.25, 5.85), (.6, 6.0), (1.1, 6.05), (1.3, 5.92), (7.6, 5.92), (7.8, 6.08), (8.3, 6.08), (8.5, 5.9), (9.4, 5.6), (10.3, 4.9), (10.7, 4.3), (10.9, 4.25), (10.8, 3.9), (10.0, 4.0), (9.0, 4.6)], 'plast', 40, 'y', angle=45), lathe([(8.9, 4.7), (8.95, 0)], 'plast', 24, 'y')]; b[0] = col(b[0], f); b[1] = lit(col(b[1], (.10, .34, .40)), .6)
    b.append(lit(col(tube([(4.9, 3.2, 0), (6.6, 4.6, 0), (9.8, 8.2, 0), (12.9, 10.7, 0)], [1.75, 1.35, 1.0, .82], 'plast', 14), f), .9)); ax = rot('z', -.95); b += [col(p.moved(ax, (13.3, 11.0, 0)), YEL) for p in [lathe([(-1.0, .85), (-.6, 1.05), (.3, 1.75), (.6, 2.0), (.95, 2.0), (1.1, 1.85), (1.25, 0)], 'plast', 24, 'y', angle=40)]]
    b += [lit(col(disc(.13, .02, 'any', 6, 'y', (r * cos(a), 1.17 + .13 * (1 - r / 1.85) + .0, r * sin(a))).moved(ax, (13.3, 11.0, 0)), (.08, .08, .08)), 1) for r, n in ((.55, 5), (1.15, 9)) for a in np.linspace(0, TAU, n + 1)[:-1]]
    b += [lit(col(tube([(3.2, 10.4, 0), (2.8, 13.4, 0), (-.6, 15.6, 0), (-4.6, 14.2, 0), (-7.2, 10.2, 0), (-7.4, 6.2, 0), (-5.6, 3.6, 0)], [.85, .8, .8, .8, .8, .8, .85], 'plast', 11, round_=True), f * .94), .92), lit(col(tube([(4.6, 8.2, 0), (9.4, 8.0, 0)], .34, 'plast', 8), f * .94), .9)]
    for s in (-1, 1):      # a moulded sun on each side
        b += [lit(col(ball((0, 4.6, s * 5.88), 1, 'plast', 14, 6, (1.25, 1.25, .22)), YEL), .95)] + [lit(col(rbox((1.95, 0, 0), (.8, .36, .3), .1, 'plast'), YEL).moved(rot('z', a), (0, 4.6, s * 5.80)), .95) for a in np.linspace(0, TAU, 11)[:-1]]
    return [lit(p.moved(rot('z', -.48)), p.lit) for p in b]


# ------------------------------------------------------------------ small things along the course
def raft():      # floats and struts under the ramp's board (10 x 10, rising to 2.7 at +X)
    out = []; T_ = lambda x: 2.7 * (x + 5) / 10 - .52
    for s in (-1, 1): z = s * 3.2; out += [col(lathe([(z - 2.8, 0), (z - 2.75, .5), (z - 2.4, 1.05), (z - 1.9, 1.25), (z + 1.9, 1.25), (z + 2.4, 1.05), (z + 2.75, .5), (z + 2.8, 0)], 'plast', 20, 'z', (3.4, .35, 0)), BLU)] + [col(lathe([(z + d - .3, 1.24), (z + d - .28, 1.36), (z + d + .28, 1.36), (z + d + .3, 1.24)], 'plast', 20, 'z', (3.4, .35, 0), 40), WHT) for d in (-1.2, 1.2)]
    for z in (-4.0, 0, 4.0): out.append(lit(col(rbox((0, 0, 0), (10.0, .42, .6), .1, 'plast'), BLU * .8).moved(rot('z', math.atan2(2.7, 10)), (0, .76, z)), .9))
    out += [lit(col(rbox((3.6, T_(3.6) - .35, 0), (.55, .5, 9.2), .1, 'plast'), BLU * .8), .9)] + [lit(tube([(4.6, .8, z), (4.6, T_(4.6), z)], .3, 'steel', 8), .9) for z in (-3.2, 3.2)] + [lit(tube([(4.6, 1.0, s * 2.8), (4.6, T_(4.6) - .1, -s * .6)], .12, 'steel', 6), .9) for s in (-1, 1)]; return out
def cone(): p = col(lathe([(-.45, 0), (-.4, .95), (-.1, 1.05), (.05, .98), (.12, .78), (1.35, .24), (1.5, .12), (1.52, 0)], 'plast', 18, 'y', angle=40), ORG); return [paint(p, ORG, [(lambda x, y, z: .20 - np.abs(y - .72), WHT)])]
def flagpole():      # chequered flag on a pole of 12, foot of 1.9 radius
    out = [col(lathe([(-.4, 1.95), (.1, 1.95), (.35, 1.8), (.9, 1.55), (1.2, .7), (1.5, .45)], 'plast', 24, 'y', angle=40), RED), lit(col(tube([(0, 1, 0), (0, 12.1, 0)], .28, 'plast', 10), WHT), .9), col(ball((0, 12.35, 0), .5, 'gloss', 12, 8), YEL)]; ca, sa = cos(.5), sin(.5); P = lambda u, v: (lambda x, z: (x * ca + z * sa, 8.6 + 3.4 * v - .15 * u, -x * sa + z * ca))(5 * u + .2, .42 * sin(u * 6.5) * u)
    for i in range(8):
        for j in range(5): out += two([[P((i + a) / 8, (j + b) / 5) for a in (0, 1)] for b in (0, 1)], 'cloth', (.07, .07, .08) if (i + j) % 2 else WHT)
    return out + [lit(col(tube([(.0, y, 0), P(0, (y - 8.6) / 3.4)], .07, 'any', 4), WHT), 1) for y in (8.8, 11.8)]
def warnflag(): return [lit(col(tube([(0, -.8, 0), (0, 4.75, 0)], .13, 'any', 7), (.90, .82, .66)), .9), lit(col(ball((0, 4.8, 0), .2, 'gloss', 8, 5), RED), 1)] + two([[(2.3 * u, 3.1 + 1.45 * v, .22 * sin(u * 5.5)) for u in np.linspace(0, 1, 7)] for v in (0, 1)], 'cloth', RED * 1.06)
def pick(k):      # cocktail stick with a paper pennant in the instance's colour, 5 high, leaning a little
    M = rot('z', (.10, -.09)[k]) @ rot('x', (-.06, .10)[k]); p = [lit(col(tube([(0, -.3, 0), (0, 4.95, 0)], [.10, .08], 'any', 5), (.90, .82, .66)), .95)]
    for s in (0, 1): g = [[(.02 + 2.5 * u, 4.0 + .82 * (1 - u) * v, .16 * sin(u * 4 + k)) for u in np.linspace(0, 1, 5)] for v in (-1, 1)]; p.append(lit(grid_part(np.array(g) + (0, 0, .04 * (1 - 2 * s)), 'flatc', 50, bool(s)), .95))
    p.append(lit(lathe([(3.2, .13), (4.8, .13)], 'flatc', 6, 'y'), 1)); return [lit(q.moved(M), q.lit) for q in p]
def shades():      # sunglasses standing on their lenses and arms, lenses towards +Z, 13 wide
    c = RED; out = []; lean = rot('x', -.22); ell = lambda a, b, n: [(a * abs(cos(t)) ** .82 * np.sign(cos(t)), b * abs(sin(t)) ** .82 * np.sign(sin(t))) for t in np.linspace(0, TAU, n + 1)[:-1]]
    for s in (-1, 1):
        o, i = np.array(ell(3.05, 2.45, 28)), np.array(ell(2.5, 1.95, 28)); rows = [[(x, y, z) for x, y in q] for q, z in ((i, -.25), (o * .97, -.28), (o, -.1), (o, .2), (o * .97, .32), (i, .28), (i, -.25))]; rows = [r + r[:1] for r in rows]; p = grid_part(rows, 'gloss', 45); t = p.V[p.F]; nn = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); up = t.mean(1)[:, 2] > .25; p = p if nn[up][:, 2].sum() > 0 else grid_part(rows, 'gloss', 45, True); out.append(col(p, c).moved(G0, (s * 3.35, 2.45, 0)))
        out.append(lit(col(slab([(x, y) for x, y in ell(2.6, 2.05, 24)], -.06, .10, 'gloss', .06, 40).moved(rot('x', PI / 2), (s * 3.35, 2.45, 0)), (.10, .13, .20)), 1))
    out += [col(tube([(-.75, 2.9, 0), (0, 3.35, .1), (.75, 2.9, 0)], .3, 'gloss', 8), c)]; out = [lit(p.moved(lean), p.lit) for p in out]; e = lean @ np.array((6.3, 3.4, -.05))
    for s in (-1, 1): q = [(s * e[0], e[1], e[2]), (s * (e[0] + .1), e[1] - .3, -3.5), (s * (e[0] - .1), 1.5, -8.0), (s * (e[0] - .5), .25, -10.6)]; out += [lit(col(tube(q, [.34, .30, .30, .36], 'gloss', 8), c), .95), lit(col(ball((s * e[0], e[1], e[2] + .28), .24, 'steel', 8, 5, (1, 1, .5)), (.82, .84, .86)), 1)]
    return out
def frisbee():      # 10.8 radius, foot at y = 0
    out = [col(lathe([(1.35, 0), (1.35, 8.2), (.75, 9.6), (.05, 9.9), (0, 10.4), (.2, 10.75), (.9, 10.85), (1.55, 10.3), (1.85, 9.2), (1.90, 8.9), (1.98, 8.7), (1.93, 8.5), (2.02, 7.6), (2.10, 7.4), (2.05, 7.2), (2.10, 0)], 'plast', 56, 'y', angle=40), ORG)]
    st = [((3.6 if i % 2 == 0 else 1.6) * cos(PI / 2 + i * PI / 5), (3.6 if i % 2 == 0 else 1.6) * sin(PI / 2 + i * PI / 5)) for i in range(10)]; return out + [lit(col(slab(st, 2.08, 2.16, 'plast', .04, 30), WHT), 1), lit(col(lathe([(2.09, 6.3), (2.15, 6.25), (2.15, 5.3), (2.09, 5.25)], 'plast', 44, 'y', angle=40), WHT), 1)]
def truck():      # toy tipper, front +X, 15 long, load of sand
    BK = np.array((.13, .13, .14)); Y = YEL; out = [col(rbox((0, 2.35, 0), (14.4, .9, 4.4), .25, 'plast', 2), BK), col(rbox((7.3, 2.1, 0), (.9, 1.3, 6.4), .3, 'plast', 2), BK)]
    f = Field((1.9, 7.4), (2.5, 8.2), (-3.4, 3.4), .16); d = f.box((4.55, 5.2, 0), (2.35, 2.5, 3.05), .5); d = smax(d, (f.X - 6.9) * .93 + (f.Y - 5.6) * .36, .25); out.append(col(solid(f, d, 'plast', 420, longest=2.4), Y)); G = (.11, .17, .24)
    out += [lit(col(rbox((0, 0, 0), (.16, 1.7, 5.0), .07, 'gloss', 2).moved(rot('z', .37), (6.62, 6.55, 0)), G), 1)] + [lit(col(rbox((4.6, 6.4, s * 3.03), (2.7, 1.5, .12), .05, 'gloss', 2), G), 1) for s in (-1, 1)] + [lit(col(_bx((4.6 + d, 4.4, s * 3.06), (.10, 3.0, .06), 'plast', skip=()), Y * .8), 1) for s in (-1, 1) for d in (-1.6, 1.6)]
    out += [lit(p.moved(G0, (7.0, 4.0, s * 2.1)), 1) for s in (-1, 1) for p in (col(lathe([(-.1, .62), (.12, .62), (.18, .5)], 'plast', 14, 'x', angle=40), WHT), col(ball((.1, 0, 0), .5, 'gloss', 10, 6, (.4, 1, 1)), (1, .95, .75)))] + [lit(col(_bx((6.98, 3.7 + i * .36, 0), (.14, .18, 2.4), 'plast', skip=()), BK), 1) for i in range(4)] + [col(rbox((4.2, 8.0, 0), (1.0, .5, .9), .2, 'gloss', 2), ORG)]
    M = rot('z', .32); o = (-1.5, 2.8, 0); tip = []; h0, h1 = 3.6, 1.0
    tip += [col(rbox((-1.6, .45, 0), (8.6, .6, 6.6), .2, 'plast', 2), RED), col(rbox((2.55, 2.5, 0), (.5, 4.2, 6.7), .18, 'plast', 2), RED)] + [col(rbox((-1.6, 2.1, s * 3.2), (8.6, 3.2, .42), .16, 'plast', 2), RED) for s in (-1, 1)] + [col(rbox((-1.6 + x, 2.0, s * 3.45), (.5, 3.0, .36), .12, 'plast'), RED * .9) for s in (-1, 1) for x in (-3.4, -1.1, 1.2, 3.4)] + [col(rbox((-5.85, 1.6, 0), (.36, 2.2, 6.2), .14, 'plast', 2), RED * .95), col(rbox((3.5, 4.55, 0), (2.4, .4, 6.4), .16, 'plast', 2), RED)]
    g = Field((-6.0, 2.6), (.5, 5.2), (-3.1, 3.1), .17); d = np.maximum(np.maximum(g.box((-1.65, 1.5, 0), (4.0, 1.6, 2.95), .2), -9), -9); d = smin(d, g.ball((-1.4, 2.6, 0), 1, (3.5, 1.9, 2.6)), .5) + .10 * wob(g.X, g.Y, g.Z, 1.4); tip.append(solid(g, np.maximum(d, 1.6 - g.Y), 'sand', 420, sym=False, longest=1.8)); out += [lit(p.moved(M, o), p.lit) for p in tip]
    out.append(lit(tube([(-.2, 2.6, 0), (1.0, 4.3, 0)], .42, 'steel', 9), .8))
    for x in (4.4, -4.2):
        out.append(lit(col(tube([(x, 1.9, -2.6), (x, 1.9, 2.6)], .4, 'plast', 7), BK), .7))
        for s in (-1, 1):
            z = s * 3.15; prof = [(z - .75, 1.0), (z - .75, 1.6), (z - .55, 1.88), (z + .55, 1.88), (z + .75, 1.6), (z + .75, 1.0)]; out += [col(lathe(prof, 'rubber', 24, 'z', (x, 1.9, 0), 40), BK * .8), col(lathe([(z - .62, 0), (z - .62, 1.05), (z + .62, 1.05), (z + .62, .8), (z + .5, .7), (z + .5, .4), (z + .72, .34), (z + .72, 0)], 'plast', 18, 'z', (x, 1.9, 0), 40) if s > 0 else lathe([(z - .72, 0), (z - .72, .34), (z - .5, .4), (z - .5, .7), (z - .62, .8), (z - .62, 1.05), (z + .62, 1.05), (z + .62, 0)], 'plast', 18, 'z', (x, 1.9, 0), 40), Y)] + [lit(col(_bx((0, 1.9, 0), (.34, .16, 1.3), 'rubber', skip=()), BK * .8).moved(rot('z', a), (x, 1.9, z)), .9) for a in np.linspace(0, TAU, 17)[:-1]]
        out += [col(rbox((x, 4.0, s * 3.1), (4.4, .3, 1.7), .12, 'plast', 2), Y if x > 0 else BK) for s in (-1, 1) if x < 0]
    return out
def pinpole(): return [lit(col(tube([(0, -.8, 0), (0, 16.6, 0)], [.34, .30], 'plast', 9), WHT), .9), col(ball((0, 16.7, 0), .42, 'plast', 9, 6), WHT)]
def windmill(cs):      # turning about Z: four folded blades of 4.7, face +Z
    out = []
    for i, c in enumerate(cs):
        c = np.array(c); M = rot('z', i * PI / 2); P = lambda u, v: np.array((4.7 * u, 2.9 * v * (1 - .55 * abs(u - .55)) * min(1, u * 1.6 + .15), .12 + 1.25 * sin(v * PI * .55) * (.35 + .65 * u) * (1 - .35 * v)))
        rows = [[P(u, v) for u in np.linspace(0, 1, 7)] for v in np.linspace(0, 1, 6)]; a = grid_part(rows, 'plast', 50); b = grid_part(np.array(rows) - (0, 0, .05), 'plast', 50, True); out += [lit(col(a, c).moved(M), .95), lit(col(b, c * .82).moved(M), .9)]
        out.append(lit(col(tube([P(u, 1) * (1 - .0) for u in np.linspace(.0, 1, 5)], .05, 'plast', 4), c * .9).moved(M), 1))
    return out + [lit(col(lathe([(-.5, 0), (-.45, .4), (.9, .4), (1.0, .72), (1.25, .78), (1.5, .5), (1.6, 0)], 'gloss', 16, 'z', angle=40), YEL), 1)]
def soapbottle():      # bubble mixture, axis Y, 10.6 high; the label (2.36 radius, 1.7 to 5.9) comes from the game; its cap lies beside it
    P = np.array((.98, .50, .78)); return [col(lathe([(.25, 0), (.25, 1.5), (0, 1.75), (.05, 2.05), (.4, 2.28), (1.3, 2.33), (1.6, 2.29), (6.0, 2.29), (6.3, 2.33), (7.1, 2.3), (7.8, 2.12), (8.6, 1.55), (9.0, 1.15), (9.1, 1.02)], 'gloss', 32, 'y', angle=50), P)] + [col(lathe([(9.05 + d, .98), (9.12 + d, 1.14), (9.3 + d, 1.14), (9.36 + d, .98)], 'gloss', 24, 'y', angle=50), P * .96) for d in (0, .5, 1.0)] + [col(lathe([(9.0, 1.0), (10.55, 1.0), (10.6, .9), (10.55, .76), (9.3, .74), (9.3, 0)], 'gloss', 24, 'y', angle=45), P * .97)]
def soapcap():      # screw cap lying on its top, .85 high, inside up
    V = np.array((.48, .18, .82)); out = [col(lathe([(0, 0), (0, 1.1), (.12, 1.24), (1.5, 1.24), (1.6, 1.16), (1.6, 1.04), (.3, 1.0), (.28, 0)], 'plast', 24, 'y', angle=40), V)]; return out + [lit(col(_bx((1.25, .8, 0), (.1, 1.3, .13), 'plast', skip=()), V * .92).moved(rot('y', a)), .95) for a in np.linspace(0, TAU, 25)[:-1]]
def wand():      # bubble wand lying along X: ring at 6.5, grip at -4.6
    V = np.array((.48, .18, .82)); R = [col(tube([(6.5 + 1.45 * cos(a), .25, 1.45 * sin(a)) for a in np.linspace(0, TAU, 25)[:-1]], .24, 'plast', 7, closed=True), V), lit(col(tube([(5.05, .25, 0), (-3.2, .25, 0)], .22, 'plast', 8), V), .9), lit(col(tube([(-3.2 - .75 + .85 * cos(a), .25, .85 * sin(a)) for a in np.linspace(0, TAU, 17)[:-1]], .24, 'plast', 7, closed=True), V), 1)]; R += [lit(col(rbox((6.5 + 1.28 * cos(a), .25, 1.28 * sin(a)), (.18, .3, .18), .05, 'plast'), V), 1) for a in np.linspace(0, TAU, 13)[:-1]]
    d = lathe([(.24, 1.30), (.27, 1.3), (.27, 0)], 'gloss', 20, 'y', (6.5, 0, 0)); return R + [lit(col(d, (.80, .90, 1.0)), 1)]


O, L, V = (1., .46, .14), (.22, .66, .96), (.66, .32, .85)
PROPS = dict(duck=duck, fish0=lambda: fish(O), fish1=lambda: fish(L), fish2=lambda: fish(V), yacht=yacht, beachball=beachball, bucket=bucket, bucketlie=lambda: bucket(False, rot('z', PI / 2 - .12), (0, 6 * sin(PI / 2 - .12) * .9 + .9, 0)), spade=spade, spadeup=spadeup, rake=rake, sieve=sieve, crab=crab, seastar=seastar, castle=castle, sandpie=sandpie,
             mouldstar=lambda: mould('star'), mouldfish=lambda: mould('fish'), mouldshell=lambda: mould('shell'), scallop=scallop, pebble=pebble, rock0=lambda: rock(0), rock1=lambda: rock(1), lighthouse=lighthouse, palm=palm, wheel=wheel, wheelframe=wheelframe, sluice=sluice, leaf=leaf, nozzle=nozzle, can=can, raft=raft, cone=cone, flagpole=flagpole, warnflag=warnflag, pick0=lambda: pick(0), pick1=lambda: pick(1),
             shades=shades, frisbee=frisbee, truck=truck, pinpole=pinpole, windmill0=lambda: windmill([RED, YEL, BLU, GRN]), windmill1=lambda: windmill([(1., .38, .55), WHT, (.70, .33, .90), WHT]), soapbottle=soapbottle, soapcap=soapcap, wand=wand)
