"""Bath Time Overflow: toys, bottles and bath things. In table units (1 cm). Foot at y = 0 unless noted; labels and the printed tube come from the game."""
from vh_lib import *
from garden import mix, lay, step, wob, sheet, join, paint, cut_base
from gingerbread import col, facet, bx as _bx
from toybox import cap, chain, extr, fuzz
from fouer import lit
from pinball import fluted
from watchmaker import loft, slab, at, screw
cos, sin = math.cos, math.sin
def bx(c, size, *a, **k): p = _bx(c, size, *a, **k); return lit(p, .85) if sorted(size)[1] > 2.4 else p
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 33 fur and terry cloth, 28 wood)
MAT.update(any=((1, 1, 1), .6, 0, 0, 0), gloss=((1, 1, 1), .20, 0, .8, 0), satin=((1, 1, 1), .42, 0, .3, 0), dyed=((1, 1, 1), .30, 0, .6, 1), dyedm=((1, 1, 1), .62, 0, 0, 1), rubber=((1, 1, 1), .38, 0, .35, 0), chrome=((.86, .88, .90), .12, .8, .4, 0), brass=((.82, .64, .34), .28, .7, .2, 0), foam=((.97, .985, 1.0), .5, 0, .25, 0),
           terry=((1, 1, 1), .97, 0, 0, 33), plush=((1, 1, 1), .95, 0, 0, 33), sponge=((1, 1, 1), .95, 0, 0, 0), soap=((1, 1, 1), .30, 0, .5, 0), china=((.94, .92, .87), .16, 0, .9, 0), paper=((.975, .975, .96), .95, 0, 0, 0), card=((.70, .54, .35), .9, 0, 0, 0), hole=((.02, .025, .03), .9, 0, 0, 0), wicker=((1, 1, 1), .78, 0, 0, 0), net=((1, 1, 1), .6, 0, 0, 0))
G0 = np.eye(3)
def sm(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


# ------------------------------------------------------------------ floating toys; the water is at about y = .1
def duck():      # rubber duck, bow +X, 4.9 long, 3.9 high; cut flat at y = -.35
    f = Field((-3.0, 3.3), (-.6, 4.2), (-2.1, 2.1), .085); X, Y, Z = f.X, f.Y, f.Z
    b = f.ball((-.05, .62, 0), 1.0, (2.15, 1.25, 1.62)); br = f.ball((.95, .85, 0), 1.0, (1.15, 1.15, 1.3)); t = np.minimum(np.minimum(b, br), 9)
    a = smin(b, br, .5); tail = np.sqrt((X + 2.05 + .32 * (Y - 1.2)) ** 2 * .9 + (Y - 1.5) ** 2 * .55 + (Z * .62) ** 2) - .62; a = smin(a, tail, .55); neck = f.ball((1.0, 1.75, 0), .82, (1, 1.1, 1)); head = f.ball((1.12, 2.62, 0), 1.17, (1.02, .98, .98)); a = smin(smin(a, neck, .45), head, .22)
    for s in (-1, 1): a = smin(a, f.ball((-.55, 1.12, s * 1.38), 1.0, (1.22, .62, .36)), .16); a = smin(a, f.ball((-1.65, 1.42, s * 1.25), 1.0, (.55, .34, .26)), .16)
    a = np.maximum(a, -.35 - Y); out = [col(solid(f, a, 'rubber', 1150, longest=1.2), (1, .80, .10)).tint(lambda x, y, z: lay(np.tile((1, .80, .10), (len(x), 1)), (.98, .62, .05), .55 * step(.75, .1, y)))]
    g = Field((1.6, 3.4), (1.7, 3.1), (-1.0, 1.0), .055); u = g.X - 2.0; w = .72 - .10 * u; up = np.sqrt((u / 1.12) ** 2 + ((g.Y - 2.45 - .16 * u * u) / .30) ** 2 + (g.Z / .72) ** 2) - 1; lo = np.sqrt((u / .95) ** 2 + ((g.Y - 2.13) / .20) ** 2 + (g.Z / .60) ** 2) - 1
    out.append(col(solid(g, np.minimum(up, lo) * .3, 'rubber', 240, longest=.7), (1, .44, .06)))
    for s in (-1, 1): out += [lit(p.moved(rot('y', -s * .62), (1.95, 2.92, s * .72)), 1) for p in [col(ball((0, 0, 0), .24, 'gloss', 10, 6, (.45, 1.15, 1)), (.98, .98, .96)), col(ball((.06, -.02, 0), .165, 'gloss', 10, 6, (.45, 1.15, 1)), (.03, .03, .04)), col(ball((.13, .07, .04), .05, 'gloss', 6, 4, (.5, 1, 1)), (1, 1, 1))]]
    return out
def tug():      # toy tug, bow +X, 10 long
    def hull(k, y, dx=0): t = np.linspace(-1, 1, 11); half = [((-4.4 + 9.3 * u) * k + dx, y, 2.35 * k * min(1, 1.9 * (1 - u) ** .62) * (1 - .12 * (1 - min(1, u * 5)))) for u in np.linspace(0, 1, 14)]; return half + [(x, y_, -z) for x, y_, z in half[-2::-1]]
    rows = [hull(.80, -.5, -.1), hull(.92, -.1), hull(1.0, .9), hull(1.04, 1.9, .1)]; R = (.86, .17, .13); out = [lit(col(loft(rows, 'rubber', 40), R), .92)]
    rail = [(x, y + .05 + .30 * max(0, x / 5) ** 2, z) for x, y, z in hull(1.03, 1.9, .1)]; out += [col(tube(rail, .24, 'rubber', 7, closed=True), (.97, .95, .90)), lit(col(loft([hull(.97, 1.6), hull(.97, 1.94)], 'satin', 30), (.80, .58, .36)), .95), col(tube([(x, y, z) for x, y, z in hull(1.02, .85)], .13, 'rubber', 6, closed=True), (.97, .95, .90))]
    out += [col(rbox((-.5, 2.95, 0), (3.2, 2.1, 2.8), .4, 'rubber', 2), (.98, .98, .96)), col(rbox((-.45, 4.1, 0), (3.9, .36, 3.4), .16, 'rubber', 2), (.18, .42, .86)), col(rbox((-.45, 4.34, 0), (2.9, .3, 2.4), .14, 'rubber', 2), (.24, .50, .92))]
    out += [lit(p, 1) for p in [col(rbox((1.12, 3.2, 0), (.08, .85, 1.7), .04, 'gloss', 2), (.10, .16, .26))] + [q.moved(G0, (-.5 + d, 3.2, s * 1.42)) for s in (-1, 1) for d in (-.75, .75) for q in [col(lathe([(-.07, .52), (.07, .52), (.10, .44), (.10, .36)], 'brass', 14, 'z', angle=40), (.95, .72, .20)), col(disc(.38, .15, 'gloss', 12, 'z', (0, 0, 0)), (.10, .16, .26))]]]
    out += [col(lathe([(4.2, .80), (4.4, .74), (5.6, .74)], 'rubber', 20, 'y', (-1.5, 0, 0), 35), (1, .76, .10)), col(lathe([(5.55, .74), (5.62, .84), (5.95, .84), (6.02, .74)], 'rubber', 20, 'y', (-1.5, 0, 0), 35), (.97, .95, .90)), col(lathe([(6.0, .74), (6.6, .72), (6.7, .62), (6.6, .5), (6.2, .48), (6.1, 0)], 'rubber', 20, 'y', (-1.5, 0, 0), 35), (.08, .08, .09))]
    out += [col(p, (.13, .13, .14)) for p in [tube([(x + .55 * cos(a), 1.05 + .55 * sin(a), s * (z + .18)) for a in np.linspace(0, TAU, 13)[:-1]], .21, 'any', 6, closed=True) for s in (-1, 1) for x, z in ((-2.3, 2.32), (.4, 2.30))]]
    out += [col(tube([(3.3, 1.9, 0), (3.3, 3.0, 0)], .16, 'rubber', 7), (1, .76, .10)), col(ball((3.3, 3.1, 0), .28, 'rubber', 8, 6), (.86, .17, .13))]; return out
def foam(k):      # heap of bath foam of radius 1 (scaled): big soft lobes, with single bubbles standing on them
    g = np.random.default_rng(40 + k); f = Field((-1.35, 1.35), (-.12, .95), (-1.35, 1.35), .036); d = f.ball((0, 0, 0), 1, (.72, .42, .72)); pts = [((0, .12, 0), .5)]
    for i in range(12): a, r = i * 2.4 + g.uniform(-.3, .3), .30 + .055 * i * .9; s = g.uniform(.26, .40) * (1.15 - .5 * r); c = (r * cos(a), s * g.uniform(.2, .6) + .10 * (1 - r), r * sin(a)); d = smin(d, f.ball(c, s, (1, .82, 1)), .05); pts.append((c, s))
    d = d + .012 * np.sin(f.X * 21 + 3 * np.sin(f.Z * 7)) * np.sin(f.Z * 23 + f.Y * 9); d = np.maximum(d, -.06 - f.Y); p = solid(f, d, 'foam', 620, sym=False, longest=.6, hard=40); W = np.array((.97, .985, 1.0)); p.tint(lambda x, y, z: lay(np.tile(W, (len(x), 1)), (.78, .88, .97), .75 * step(.16, -.04, y)) * (1 + .05 * wob(x, y, z, 9.))[:, None]); out = [p]
    V = p.V[p.F].mean(1); N = p.N.mean(1); up = np.flatnonzero((N[:, 1] > .1) & (V[:, 1] > .06))
    for i in g.choice(up, 26): r = g.uniform(.022, .062); out.append(lit(col(ball(V[i] + N[i] * r * .35, r, 'foam', 6, 4), (1, 1, 1)), 1))
    return out
def foamfar(k):      # the same for the full bath, seen from far away
    g = np.random.default_rng(60 + k); f = Field((-1.3, 1.3), (-.1, 1.1), (-1.3, 1.3), .06); d = f.ball((0, .1, 0), .8, (1, .6, 1))
    for i in range(7): a = i * 2.4; r = .35 + .05 * i; s = g.uniform(.28, .42); d = smin(d, f.ball((r * cos(a), .25 + .1 * (i % 3), r * sin(a)), s), .06)
    return [solid(f, np.maximum(d, -.05 - f.Y), 'foam', 190, sym=False, longest=None, hard=40)]
def bomb():      # bath bomb, radius 3 about the origin: pressed in two halves, partly dissolved
    f = Field((-3.4, 3.4), (-3.4, 3.4), (-3.4, 3.4), .12); X, Y, Z = f.X, f.Y, f.Z; r = np.sqrt(X * X + Y * Y + Z * Z); d = r - 2.95; band = np.maximum(np.abs(Y) - .17, np.sqrt(X * X + Z * Z) - 3.16); d = smin(d, band, .12)
    for i in range(16): u = np.random.default_rng(i).normal(size=3); u /= np.linalg.norm(u); s = .35 + .5 * ((i * 7) % 5) / 5; d = smax(d, -(np.sqrt((X - 3.05 * u[0]) ** 2 + (Y - 3.05 * u[1]) ** 2 + (Z - 3.05 * u[2]) ** 2) - s), .12)
    d = d + .035 * wob(X, Y, Z, 5.); p = solid(f, d, 'any', 1500, sym=False, longest=1.4, hard=50); A, B = np.array((.78, .52, .86)), np.array((.97, .62, .72))
    p.tint(lambda x, y, z: lay(np.where((y > 0)[:, None], A, B) * (1 + .06 * wob(x, y, z, 4.))[:, None], (.99, .93, .90), .75 * step(2.98, 2.6, np.sqrt(x * x + y * y + z * z)))); out = [p]; g = np.random.default_rng(5)
    for i in range(46): u = g.normal(size=3); u /= np.linalg.norm(u); out.append(lit(col(ball(u * 2.93, g.uniform(.07, .14), 'any', 5, 3), ((1, .84, .25), (.35, .75, .95), (1, 1, 1))[i % 3]), 1))
    return out


# ------------------------------------------------------------------ clockwork frog, facing +X
GR, LGR = (.24, .66, .20), (.74, .88, .46)
def frog():
    f = Field((-3.5, 4.4), (-.2, 4.4), (-2.7, 2.7), .10); X, Y, Z = f.X, f.Y, f.Z; d = f.ball((-.2, 1.55, 0), 1, (3.0, 1.45, 2.2)); d = smin(d, f.ball((2.3, 2.1, 0), 1, (1.65, 1.1, 1.85)), .5)
    for s in (-1, 1): d = smin(d, f.ball((2.35, 3.05, s * .98), .74), .28)
    d = smin(d, np.maximum(f.cyl_y(-1.0, 0, .55), np.abs(Y - 2.6) - .55), .12); mouth = np.abs(Y - 1.95 - .10 * (4.0 - X)) - .05; d = smax(d, -np.maximum(mouth, np.maximum(2.75 - X, np.sqrt(((X - 2.3) / 1.65) ** 2 + (Z / 1.85) ** 2) * -1 + .86)), .06)
    def tc(x, y, z): c = np.tile(GR, (len(x), 1)); c = lay(c, LGR, step(1.45, 1.05, y - .12 * np.maximum(0, x - 1))); c = lay(c, (.14, .48, .13), .9 * step(.0, .10, .34 - np.min([np.hypot(x - a, (np.abs(z) - b)) - r for a, b, r in ((-1.9, .9, .28), (-.3, 1.2, .34), (-2.4, 0, .22), (.8, .55, .26), (-.9, 1.75, .2))], 0) - .30) * (y > 1.7)); return c
    out = [solid(f, d, 'gloss', 1700, longest=.9).tint(tc)]
    for s in (-1, 1): out += [col(ball((2.72, 3.18, s * 1.04), .56, 'gloss', 14, 9), (.98, .98, .94)), lit(col(ball((3.05, 3.25, s * 1.10), .30, 'gloss', 10, 7), (.03, .03, .04)), 1), lit(col(ball((3.27, 3.38, s * 1.12), .08, 'gloss', 6, 4), (1, 1, 1)), 1), lit(col(ball((3.78, 2.32, s * .30), .06, 'any', 5, 3), (.08, .25, .07)), 1)]
    return out + [lathe([(3.1, .32), (3.2, .30), (3.3, .18), (4.35, .17), (4.4, 0)], 'brass', 10, 'y', (-1.0, 0, 0), 35)]
def frogkey(): return [lit(tube([(0, -.05, 0)] + [(0, .25 + .55 * sin(a) + .1, s * (.62 + .55 * -cos(a))) for a in np.linspace(-.4, TAU - 1.0, 11)] + [(0, .1, 0)], .15, 'brass', 7), .95) for s in (-1, 1)] + [ball((0, .0, 0), .26, 'brass', 9, 6)]      # wings of the key, turning about Y
def frogback():      # left hind leg, joint at the origin; kicks backwards (-X), outwards +Z
    f = Field((-4.1, .9), (-.75, .8), (-1.0, 2.6), .085); d = cap(f, (0, 0, 0), (-1.7, .10, .55), .72, .56); d = smin(d, cap(f, (-1.6, .1, .6), (-2.3, -.15, 1.0), .5, .26), .25); toes = np.full(f.shape, 9.)
    for a in (-.55, 0, .55): c, s = cos(a), sin(a); toes = np.minimum(toes, cap(f, (-2.25, -.28, 1.0), (-2.25 - 1.45 * c, -.32, 1.0 + 1.45 * s), .24, .20))
    web = np.maximum(np.maximum(np.abs(f.Y + .32) - .09, np.hypot(f.X + 2.25, f.Z - 1.0) - 1.35), np.abs(np.arctan2(f.Z - 1.0, -(f.X + 2.25))) - .58); d = smin(d, np.minimum(toes, web), .12)
    return [solid(f, d, 'gloss', 520, sym=False, longest=.9).tint(lambda x, y, z: lay(np.tile(GR, (len(x), 1)), LGR, step(-2.1, -2.3, x)))]
def frogfront():      # left front leg, joint at the origin
    f = Field((-.6, 1.6), (-.6, .6), (-.5, 1.7), .07); d = cap(f, (0, .05, 0), (.35, -.1, .75), .36, .24)
    for a in (-.6, 0, .6): d = smin(d, cap(f, (.35, -.14, .75), (.35 + .75 * sin(a + .5), -.2, .75 + .75 * cos(a + .5)), .17, .15), .08)
    return [solid(f, d, 'gloss', 260, sym=False, longest=.6).tint(lambda x, y, z: lay(np.tile(GR, (len(x), 1)), LGR, step(.55, .75, z)))]


# ------------------------------------------------------------------ bottles, soap
def bubbly():      # bubble-bath bottle lying along X: foot at 0, mouth at 20.6, axis at y = 0, radius 4.1; its label (x 2.75 to 11.25) comes from the game
    P = (.80, .38, .78); out = [col(lathe([(.35, 0), (.35, 2.4), (0, 3.2), (.12, 3.75), (.6, 4.08), (2.2, 4.1), (2.4, 4.0), (2.6, 4.1), (11.4, 4.1), (11.6, 4.0), (11.8, 4.1), (13.4, 4.06), (15.0, 3.75), (16.4, 3.05), (17.5, 2.2), (18.2, 1.75), (18.8, 1.6)], 'gloss', 40, 'x', angle=45), P)]
    out += [col(lathe([(18.7, 1.6), (18.85, 1.85), (19.05, 1.85), (19.15, 1.5)], 'gloss', 24, 'x', angle=30), P), lit(col(lathe([(19.1, 1.5), (19.3, 1.5), (19.4, 1.64), (19.52, 1.64), (19.62, 1.5), (19.85, 1.5), (19.95, 1.64), (20.07, 1.64), (20.17, 1.5), (20.6, 1.48), (20.6, 1.2), (19.6, 1.15)], 'gloss', 24, 'x', angle=45), P), .95), lit(col(disc(1.18, .03, 'gloss', 16, 'x', (19.9, 0, 0)), (.96, .62, .86)), .8)]
    return out
def bubblycap(): return [col(fluted([(-1.25, 1.55, 0), (-1.1, 1.78, .02), (1.0, 1.80, .02), (1.2, 1.6, 0), (1.25, 0, 0)], 'gloss', 60, 20, 'x', ang=50), (.42, .15, .72)), lit(col(lathe([(.7, 0), (.7, 1.28), (-1.24, 1.32), (-1.24, 1.56)], 'any', 20, 'x', angle=40), (.22, .07, .38)), .55)]      # lying along X, open towards -X
def shampoo():      # 19.6 high, radius 3.4, flip cap; label from 3.5 to 11.5 comes from the game
    P = (.50, .84, .74); return [col(lathe([(0, 0), (0, 2.6), (.15, 3.1), (.6, 3.38), (1.6, 3.4), (1.75, 3.3), (1.9, 3.4), (13.2, 3.4), (13.35, 3.3), (13.5, 3.4), (15.0, 3.36), (16.4, 3.0), (17.5, 2.3), (18.1, 1.7), (18.4, 1.5)], 'gloss', 36, 'y', angle=45), P)] + [col(fluted([(18.3, 1.9, 0), (18.4, 2.05, .02), (20.4, 2.0, .02), (20.5, 1.95, 0)], 'satin', 60, 20, 'y', ang=50), (.96, .96, .94)), col(lathe([(20.45, 1.9), (20.6, 2.03), (21.5, 1.98), (21.8, 1.75), (21.9, 0)], 'satin', 30, 'y', angle=40), (.96, .96, .94)), col(rbox((0, 21.2, 1.98), (1.4, .4, .3), .12, 'satin'), (.96, .96, .94))]
def soapbar(c, L=8., W=5.2):      # bar about the origin, 2.6 high: an oval pressed into both faces
    f = Field((-4.3, 4.3), (-1.5, 1.5), (-2.9, 2.9), .10); X, Y, Z = f.X, f.Y, f.Z; q = (np.abs(X / 4.0) ** 2.7 + np.abs(Z / 2.6) ** 2.7) ** (1 / 2.7); d = smax((q - 1) * 2.4, np.abs(Y) - 1.28 + .16 * np.clip(q, 0, 1) ** 2, .7); e = np.sqrt((X / 3.0) ** 2 + (Z / 1.75) ** 2)
    d = smax(d, -np.maximum((e - 1) * 1.7, 1.06 - np.abs(Y)), .10); d = smin(d, np.maximum(np.maximum(np.abs(e - .62) - .07, np.abs(Y) - 1.16), .5 - np.abs(Y)), .06); c = np.array(c)
    return solid(f, d, 'soap', 1300, longest=1.1).tint(lambda x, y, z: lay(np.tile(c, (len(x), 1)), c * .62 + .38, .6 * step(1.05, 1.2, np.abs(y))))
def soap(): return [soapbar((.62, .88, .77))]
def soapdish():      # scallop dish 15 x 11 with a pink bar in it
    n = 113; t = np.linspace(0, TAU, n); rows = []; w = lambda k, a: 1 + k * (np.abs(np.cos(7 * t)) ** .7 * 2 - 1.2)
    for r, y, k in ((.02, .75, 0), (3.6, .75, .0), (5.0, .85, .02), (6.2, 1.35, .035), (7.2, 2.0, .045), (7.55, 2.25, .05), (7.65, 2.15, .05), (7.2, 1.6, .045), (6.2, .75, .035), (5.2, .20, .01), (4.8, 0, 0), (.02, .02, 0)): rows.append(np.stack([r * w(k, t) * np.cos(t), np.full(n, y) + (.10 * (np.abs(np.cos(7 * t)) * 2 - 1) if r > 6 else 0), .72 * r * w(k, t) * np.sin(t)], 1))
    p = grid_part(rows, 'china', 50); up = np.cross(p.V[p.F[:n, 1]] - p.V[p.F[:n, 0]], p.V[p.F[:n, 2]] - p.V[p.F[:n, 0]]).sum(0)[1]; p = p if up > 0 else grid_part(rows, 'china', 50, True)
    out = [p] + [lit(tube([(-3.4, .85, z), (3.4, .85, z)], .24, 'china', 6), .9) for z in (-1.8, -.6, .6, 1.8)]; b = soapbar((.98, .74, .80)); return out + [b.moved(np.diag([.86] * 3), (0, 2.12, 0))]


# ------------------------------------------------------------------ paper, brush, paste, sponge
def roll():      # toilet roll, 5.6 radius, 10 high: layers of paper round a cardboard core
    a = np.linspace(0, TAU, 57); q = lambda r, y, w: np.stack([(r + w * np.sin(3 * a + 1) * .10 + w * .05 * np.sin(8 * a)) * np.cos(a), np.full(57, y), -(r + w * np.sin(3 * a + 1) * .10 + w * .05 * np.sin(8 * a)) * np.sin(a)], 1); W = np.array((.975, .975, .955))
    body = grid_part([q(5.35, 0, 1), q(5.58, .2, 1), q(5.6, 3.3, 1), q(5.52, 3.36, 1), q(5.6, 3.42, 1), q(5.6, 6.6, 1), q(5.52, 6.66, 1), q(5.6, 6.72, 1), q(5.6, 9.75, 1), q(5.45, 9.95, 1)], 'paper', 50); rings = [q(5.45, 9.95, 1)]
    for i, r in enumerate(np.linspace(5.1, 2.45, 9)): rings += [q(r + .06, 9.98 + .05 * (i % 2), .6), q(r, 9.86 + .04 * (i % 3), .6)]
    top = grid_part(rings, 'paper', 25); top.tint(lambda x, y, z: W * (1 - .10 * step(9.96, 9.88, y))[:, None]); up = np.cross(top.V[top.F[:, 1]] - top.V[top.F[:, 0]], top.V[top.F[:, 2]] - top.V[top.F[:, 0]]).sum(0)[1]
    if up < 0: top = grid_part(rings, 'paper', 25, True).tint(lambda x, y, z: W * (1 - .10 * step(9.96, 9.88, y))[:, None])
    b = np.cross(body.V[body.F[:, 1]] - body.V[body.F[:, 0]], body.V[body.F[:, 2]] - body.V[body.F[:, 0]]); m = body.V[body.F].mean(1); body = body if (b[:, 0] * m[:, 0] + b[:, 2] * m[:, 2]).sum() > 0 else grid_part([q(5.35, 0, 1), q(5.58, .2, 1), q(5.6, 3.3, 1), q(5.52, 3.36, 1), q(5.6, 3.42, 1), q(5.6, 6.6, 1), q(5.52, 6.66, 1), q(5.6, 6.72, 1), q(5.6, 9.75, 1), q(5.45, 9.95, 1)], 'paper', 50, True)
    return [body, lit(top, .95), lit(lathe([(9.85, 2.42), (10.0, 2.36), (9.95, 2.2), (.2, 2.15), (.1, 0)], 'card', 28, 'y', angle=50), .55)]
def brush():      # toothbrush along X from -.9 to 17.2, bristles up
    f = Field((-1.2, 17.5), (-.2, 1.5), (-1.0, 1.0), .085); X, Y, Z = f.X, f.Y, f.Z; hw = np.interp(X, [-.6, 1, 4, 7, 9.5, 11.5, 13.4, 14.2, 16.6, 17.1], [.45, .72, .80, .68, .74, .42, .34, .66, .68, .45]); yc = np.interp(X, [-1, 3, 7, 10, 13, 17.2], [.55, .62, .72, .66, .50, .50]); hh = np.interp(X, [-1, 3, 7, 11, 13.2, 14.4, 17], [.40, .52, .50, .46, .32, .30, .28])
    d = (np.sqrt((Z / hw) ** 2 + ((Y - yc) / hh) ** 2 + (np.maximum(np.abs(X - 8.1) - 8.4, 0) / .7) ** 2) - 1) * .4; hb = np.maximum(np.maximum(np.abs(X - 15.5) - 1.6, np.abs(Z) - .66), np.abs(Y - .50) - .26); d = smin(d, hb, .12)
    T, G2 = np.array((.10, .62, .72)), np.array((.93, .97, .98)); grip = lambda x, z: np.minimum(np.minimum(x - 1.2, 8.6 - x), .46 + .12 * np.sin(x * 1.1) - np.abs(z)); p = solid(f, d, 'gloss', 1050, longest=1.2); p = paint(p, T, [(lambda x, y, z: np.where(y > np.interp(x, [-1, 3, 7, 10, 13], [.55, .62, .72, .66, .50]) + .1, grip(x, z), -1.), G2)]); out = [p]
    out += [lit(col(rbox((1.9 + i * .72, np.interp(1.9 + i * .72, [-1, 3, 7, 10, 13], [.55, .62, .72, .66, .50]) + .50, 0), (.24, .16, .62), .07, 'satin'), T * .8), 1) for i in range(9)]
    g = np.random.default_rng(2)
    for i in range(8):
        for j in range(4):
            x, z = 14.15 + i * .37, (j - 1.5) * .33; h = 1.95 + .16 * cos((i - 3.5) * .9) + .05 * (j % 2); c = (.10, .62, .80) if i in (0, 7) or (i + j) % 3 == 0 else (.98, .98, .98); a = np.linspace(0, TAU, 6); out.append(lit(col(lathe([(.70, .13), (h - .08, .165), (h, .12), (h + .02, 0)], 'any', 6, 'y', (x, 0, z), 60), c), .8))
    return out
def tubeends():      # shoulder, cap and folded end of the toothpaste tube; axis at y = 0 along X, tube from -6.5 (folded) to 6.5
    W = (.93, .93, .91); return [col(lathe([(6.42, 1.93), (6.55, 1.93), (6.9, 1.45), (7.1, .95), (7.3, .9)], 'gloss', 28, 'x', angle=35), W), col(fluted([(7.15, 1.05, 0), (7.2, 1.18, .03), (8.6, 1.06, .03), (8.75, .95, 0), (8.8, 0, 0)], 'gloss', 48, 16, 'x', ang=50), (.90, .20, .16)), col(rbox((-6.9, 0, 0), (.95, .46, 5.7), .12, 'gloss'), W)] + [lit(_bx((-6.9 + s * .2, y * .235, 0), (.10, .03, 5.5), 'any'), 1).tint(lambda x, y, z: np.tile((.72, .72, .72), (len(x), 1))) for s in (-1, 0, 1) for y in (-1, 1)]
def blob():      # squeezed-out toothpaste: striped rope laid in a coil with a pulled tip
    n = 46; q = np.linspace(0, 1, n); a = q * 2.35 * TAU; R = 1.25 * (1 - q ** 1.7) + .02; C = np.stack([R * np.cos(a) * 1.15, .55 + 1.75 * q ** 1.15 + .55 * np.maximum(0, q - .9) * 10 * .6, R * np.sin(a)], 1); r = .56 * (1 - .15 * q) * np.minimum(1, (1 - q) * 5 + .06) * np.minimum(1, q * 9 + .25)
    T = np.gradient(C, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; m = 13; th = np.linspace(0, TAU, m); rows = []
    for c, t, ri, qi in zip(C, T, r, q): u = np.cross(t, (0, 1, 0)); u /= max(1e-6, np.linalg.norm(u)); v = np.cross(u, t); rows.append([c + ri * (cos(x + qi * 9) * u + sin(x + qi * 9) * v) for x in th])
    p = grid_part(rows, 'gloss', 60, True); f = np.arange((n - 1) * (m - 1)) % (m - 1); s = np.r_[f, f] % 4; K = np.where((s == 0)[:, None], np.array((.90, .20, .18)), np.where((s == 2)[:, None], np.array((.18, .62, .88)), np.array((.99, .99, .99)))); k = len(p.F); ar = np.linalg.norm(np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]]), axis=1)
    if k == len(K): p.C = np.repeat(K[:, None], 3, 1)
    else: p.C = np.tile(np.array((.6, .84, .95)), (k, 3, 1))
    return [p]
def sponge():      # bath sponge 13 x 5 x 8.5 with real pores, a little waisted
    f = Field((-7, 7), (-.1, 5.4), (-4.8, 4.8), .15); X, Y, Z = f.X, f.Y, f.Z; w = 1 - .07 * np.cos(X * .45); d = f.box((0, 2.5, 0), (6.4, 2.4, 4.2), 1.5) + .35 * np.cos(X * .5) * .5 + .10 * wob(X, Y, Z, 1.3); g = np.random.default_rng(7); H = np.full(f.shape, 9.); P = []
    for i in range(120):
        k = g.integers(0, 5); u, v = g.uniform(-1, 1, 2); s = g.uniform(.22, .62); c = ((u * 5.6, 4.85, v * 3.6), (u * 5.6, 4.85, v * 3.6), (u * 5.6, 2.5 + v * 1.7, 4.05), (6.2, 2.5 + v * 1.6, u * 3.3), (-6.2, 2.5 + v * 1.6, u * 3.3))[k]; H = np.minimum(H, np.sqrt((X - c[0]) ** 2 + (Y - c[1]) ** 2 + (Z - c[2]) ** 2) - s); P.append((*c, s))
    d = smax(d, -H, .10); P = np.array(P); A = np.array((.97, .62, .54))
    def tc(x, y, z): q = np.stack([x, y, z], 1); e = np.min(np.linalg.norm(q[:, None] - P[None, :, :3], axis=2) - P[None, :, 3], 1); return lay(np.tile(A, (len(x), 1)) * (1 + .08 * wob(x, y, z, 5.))[:, None], (.62, .27, .22), step(.10, -.02, e))
    return [solid(f, d, 'sponge', 3300, sym=False, longest=1.1, hard=35).tint(tc)]
def pouf():      # loofah pouf, 5.2 radius, centre at y = 4.4: ruffled net, with its cord
    g = np.random.default_rng(9); out = []; A = np.array((.36, .80, .60))
    f = Field((-5, 5), (-.2, 9), (-5, 5), .3); out.append(solid(f, f.ball((0, 4.3, 0), 3.7, (1, .92, 1)), 'net', 260, sym=False, longest=None).tint(lambda x, y, z: np.tile(A * .72, (len(x), 1))))
    for i in range(46):      # ruffles: wavy bands standing on the ball along random circles
        u = g.normal(size=3); u /= np.linalg.norm(u); v = np.cross(u, g.normal(size=3)); v /= np.linalg.norm(v); w = np.cross(u, v); h = g.uniform(.2, .85); m = 15; ph = g.uniform(0, 6); a0 = g.uniform(0, 6); t = np.linspace(0, 2.6, m); rows = []
        for r, k in ((3.3, .0), (4.4, .22), (5.15, .50)): rows.append([np.array((0, 4.35, 0)) + np.array((1, .90, 1)) * (r * (sqrt1(h) * (cos(a0 + x) * v + sin(a0 + x) * w) + h * u) + k * sin(x * 9 + ph) * u * 1.0) for x in t])
        p = sheet(rows, 'net', up=(0, 1, 0)); q = sheet([[c - .02 * u for c in r] for r in rows], 'net', up=(0, -1, 0))
        for s in (p, q): s.tint(lambda x, y, z: np.clip((A * .86)[None] + (A * .34 + .10)[None] * sm(3.5, 5.1, np.sqrt(x * x + ((y - 4.35) / .9) ** 2 + z * z))[:, None], 0, 1)); out.append(lit(s, .84))
    t = np.linspace(0, TAU, 21); out.append(col(tube([(3.4, 2.2, 1.0), (4.6, .5, 1.4)] + [(7.2 + 2.6 * cos(PI + x * .97), .26, 1.6 + 1.8 * sin(PI + x * .97)) for x in t[:-1]] + [(4.7, .42, 1.9), (3.4, 1.9, 1.6)], .24, 'any', 7), (.95, .96, .92))); return out
def sqrt1(h): return math.sqrt(max(0, 1 - h * h))


# ------------------------------------------------------------------ cups, slippers, basket, small things
def stackcup(lying=False):      # stacking cup of radius 5.2 at the rim, 6.5 high, in the instance's colour; lying: open towards -X
    R = 5.2; H = 1.25 * R; out = [lathe([(.35, 0), (.35, R * .60), (0, R * .70), (.1, R * .80), (.5, R * .83), (1.5, R * .852), (1.62, R * .88), (2.0, R * .885), (2.12, R * .862), (H - .9, R * .955), (H - .8, R * 1.0), (H - .15, R * 1.012), (H, R * .985), (H - .05, R * .93)], 'dyed', 40, 'y', angle=35), lit(lathe([(H - .05, R * .93), (H - .8, R * .915), (.75, R * .77), (.6, R * .7), (.6, 0)], 'dyed', 36, 'y', angle=45), .75)]
    st = [((1.9 if i % 2 == 0 else .85) * cos(PI / 2 + i * PI / 5), (1.9 if i % 2 == 0 else .85) * sin(PI / 2 + i * PI / 5)) for i in range(10)]; out.append(lit(slab(st, .55, .85, 'dyed', .08, 30), .9)); out.append(lit(slab(st, -.02, .30, 'dyed', .08, 30).moved(np.diag([1., -1., -1.]), (0, .30, 0)), .9))
    if not lying: return out
    a = math.atan((1.012 - .82) * R / H); M = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]], float); T = rot('z', a); q = [p.moved(M) for p in out]; q = [p.moved(T) for p in q]; low = min(p.V[:, 1].min() for p in q); return [p.moved(G0, (0, -low, 0)) for p in q]
def slipper(m):      # fluffy slipper along X from -.8 to 13.6, toes at +X; m = -1 mirrored
    f = Field((-1.6, 14.4), (-.1, 4.6), (-3.7, 3.7), .16); X, Y, Z = f.X, f.Y, f.Z * m; zc = .35 * np.sin((X - 3) * .28); hw = np.interp(X, [-1, 0, 2, 5, 8, 10.5, 12.6, 13.7], [.6, 1.9, 2.5, 2.45, 2.95, 3.15, 2.4, .5]); side = np.abs(Z - zc) - hw; L = np.maximum(X - 13.4, -1.0 - X); plan = smax(side * .85, L, .6)
    sole = smax(plan, np.abs(Y - .55) - .5, .18); inso = smax(plan + .42, np.abs(Y - 1.05) - .25, .12); D = np.array((.42, .35, .78)); IN = np.array((.86, .81, .97)); U = np.array((.70, .65, .96)); out = [solid(f, sole, 'satin', 420, sym=False, longest=1.8).tint(lambda x, y, z: np.tile(D * .8, (len(x), 1))), solid(f, inso, 'plush', 300, sym=False, longest=1.8).tint(lambda x, y, z: np.tile(IN, (len(x), 1)))]
    r = np.sqrt(((X - 9.2) / 4.7) ** 2 + ((Y - .9) / 3.1) ** 2 + ((Z - zc) / (hw + .35)) ** 2) - 1; up = r * 2.2; up = np.maximum(up, 5.7 + .16 * (Z - zc) ** 2 * .4 - X); up = np.maximum(up, .9 - Y); inner = np.sqrt(((X - 8.0) / 4.4) ** 2 + ((Y - 1.0) / 2.35) ** 2 + ((Z - zc) / (hw - .35)) ** 2) - 1; up = smax(up, -inner * 2.0, .2); up = up + .05 * wob(X, Y, Z, 4.)
    q = solid(f, up, 'plush', 900, sym=False, longest=1.3).tint(lambda x, y, z: np.tile(U, (len(x), 1))); out += [q, fuzz(q, 420, .55)]
    t = np.linspace(-1.35, 1.35, 13); rim = [(5.9 + .3 * (1 - cos(a)), 1.15 + 2.55 * cos(a * .95), .35 * sin(2.9 * .28) * m + 2.75 * sin(a)) for a in t]; e = col(tube(rim, .52, 'plush', 8), (.98, .97, .98)); g = Field((9.6, 13.0), (2.4, 5.4), (-1.7, 1.7), .12); b = solid(g, g.ball((11.2, 3.75, 0), 1.25) + .09 * wob(g.X, g.Y, g.Z, 7.), 'plush', 220, sym=False, longest=None).tint(lambda x, y, z: np.tile((.99, .98, .99), (len(x), 1))); return out + [e, fuzz(e, 160, .5), b, fuzz(b, 200, .5)]
def basket():      # wicker laundry basket, 48 high, 23.6 radius: strands woven round 40 stakes
    n = 81; a = np.linspace(0, TAU, n); rows = []; Hh = np.linspace(1.5, 45, 30)
    for j, y in enumerate(Hh): r = 20.6 + 2.6 * y / 46; rows.append(np.stack([(r + .42 * (-1) ** j * np.cos(a * 20)) * np.cos(a), np.full(n, y), (r + .42 * (-1) ** j * np.cos(a * 20)) * np.sin(a)], 1))
    p = grid_part(rows, 'wicker', 25); m = p.V[p.F].mean(1); b = np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]])
    if (b[:, 0] * m[:, 0] + b[:, 2] * m[:, 2]).sum() < 0: p = grid_part(rows, 'wicker', 25, True)
    f = np.arange(len(p.F)); A = np.array((.74, .57, .37)); p.tint(lambda x, y, z: A * (1 + .16 * np.sin(y * 4.19 + 1.2) + .10 * wob(x, y, z, .7))[:, None]); out = [p]
    rb = np.linspace(0, TAU, 65)[:-1]; out += [lit(col(tube([((23.3 + .5 * cos(x * 16 + k)) * cos(x), 46.2 + .6 * sin(x * 16 + k), (23.3 + .5 * cos(x * 16 + k)) * sin(x)) for x in rb], .75, 'wicker', 6, closed=True), A * (1.1 - .12 * k / 3)), .95) for k in (0, PI)]
    out += [lit(col(lathe([(46, 22.4), (3, 20.2)], 'wicker', 40, 'y'), A * .6), .5)]; out[-1] = lit(col(grid_part([np.stack([22.2 * np.cos(a[::2]), np.full(41, y), 22.2 * np.sin(a[::2])], 1) for y in (46, 30)], 'wicker', 40), A * .45), .5); return out
def laundry():      # folded towels on top of the basket, about the origin
    out = []
    for i, (w, d, c, r, x, z) in enumerate(((30, 20, (.47, .66, .84), .06, 0, 0), (27, 19, (.96, .95, .92), -.10, 1, .5), (24, 17, (.94, .58, .48), .16, -1, 0))):
        y = i * 3.0; M = rot('y', r)
        for k in range(2): out.append(col(rbox((0, 0, 0), (w - k * .5, 1.46, d - k * .4), .7, 'terry', 3), np.array(c) * (1 - .04 * k)).moved(M, (x, y + k * 1.45, z)))
        out.append(lit(col(lathe([(-w / 2 + .3, 0), (-w / 2 + .3, 1.42), (w / 2 - .3, 1.42), (w / 2 - .3, 0)], 'terry', 14, 'x', angle=60), np.array(c) * .97).moved(M @ np.diag([1, 1, .8]), np.array((x, y + .72, z)) + M @ np.array((0, 0, d / 2 - .8))), .9))
    return out
def heap():      # the rest of the big towel, dropped in folds; 11 x 10 in radius
    f = Field((-12, 12), (-.2, 7.6), (-10.5, 10.5), .3); X, Y, Z = f.X, f.Y, f.Z; r = np.sqrt((X / 9.6) ** 2 + (Z / 8.4) ** 2); top = 5.2 * np.clip(1 - r ** 2.2, 0, 1) ** .8; q = X * .55 + Z * .8 + 1.8 * np.sin(X * .22 - Z * .12) + .9 * np.sin(Z * .5); q2 = X * .75 - Z * .45 + 1.5 * np.sin(Z * .33)
    fold = 1.1 * np.abs(np.sin(q * .55)) ** .7 + .55 * np.abs(np.sin(q2 * .62 + .8)) ** .8; d = (Y - (top * .80 + fold * np.clip(1.25 - r, 0, 1) * 1.3)) * .62; d = np.maximum(d, (r - 1.02 - .06 * np.sin(np.arctan2(Z, X) * 7)) * 5); d = np.maximum(d, -Y); A, B, C2 = np.array((.93, .50, .38)), np.array((.98, .96, .93)), np.array((.74, .32, .26))
    def fn(x, y, z): return x * .8 - z * .6 + 1.4 * np.sin(z * .3) - 4.6
    p = solid(f, d, 'terry', 3000, sym=False, longest=1.6, hard=70); p = paint(p, A, [(lambda x, y, z: .95 - np.abs(fn(x, y, z)), B), (lambda x, y, z: .45 - np.abs(fn(x, y, z) - 2.2), B), (lambda x, y, z: fn(x, y, z) - 4.6, C2)]); return [p, fuzz(p, 700, .5, k=(.93, 1.06))]
def crayon():      # bath crayon along X from 0 to 6.5, axis at y = 0, radius 1, in the instance's colour, with a white sleeve
    return [lathe([(0, 0), (.0, .84), (.12, .96), (4.9, .97), (5.0, .92), (5.75, .62), (6.2, .40), (6.42, .22), (6.5, 0)], 'dyedm', 18, 'x', angle=30), lit(col(lathe([(.9, .975), (.92, 1.0), (4.1, 1.0), (4.12, .975)], 'any', 18, 'x', angle=30), (.97, .96, .93)), 1)] + [lit(lathe([(x, 1.004), (x, 1.012), (x + w, 1.012), (x + w, 1.004)], 'dyedm', 18, 'x'), 1) for x, w in ((1.15, .3), (3.55, .3))] + [lit(at([lathe([(1.0, .55), (1.013, .5), (1.013, 0)], 'dyedm', 12, 'y', angle=60)], 2.5, 0, 0)[0], 1)]
def elastic():      # hair elastic lying flat, 1.25 radius: twisted strands and a metal clasp
    out = []
    for k in range(3): out.append(tube([((1.25 + .15 * cos(a * 7 + k * TAU / 3)) * cos(a), .30 + .15 * sin(a * 7 + k * TAU / 3), (1.25 + .15 * cos(a * 7 + k * TAU / 3)) * sin(a)) for a in np.linspace(0, TAU, 43)[:-1]], .165, 'dyedm', 5, closed=True))
    return out + [lathe([(-.35, .30), (-.33, .34), (.33, .34), (.35, .30)], 'chrome', 10, 'x', (0, .32, 1.25), 40)]
def bud():      # cotton bud along X, 8.8 long, axis at y = .55
    out = [col(lathe([(-3.6, .2), (3.6, .2)], 'satin', 9, 'x', (0, .55, 0)), (.55, .78, .92))]; rows = [(2.75, .19), (2.95, .36), (3.4, .52), (3.9, .55), (4.3, .44), (4.52, .22), (4.56, 0)]
    for s in (-1, 1): p = lathe(rows, 'any', 14, 'x', angle=60); p = p.moved(G0 if s > 0 else rot('y', PI), (0, .55, 0)); q = fuzz(p, 60, .3); out += [col(p, (.99, .99, .98)), col(q, (.99, .99, .98))]
    return out
def grip():      # hair grip along X, 5.5 long, in the instance's colour, tips dipped
    w = [(x, .14, .34 + .10 * sin((x - 1.2) * 4.4) * (1.1 < x < 3.6)) for x in np.linspace(.2, 5.1, 24)]; return [tube([(5.5, .13, -.28), (2.5, .13, -.26), (.2, .13, -.22), (-.12, .13, 0), (.2, .14, .26)] + w[1:] + [(5.4, .18, .52)], .115, 'dyed', 6)] + [ball((5.5, .14, z), .17, 'dyed', 7, 5) for z in (-.28, .54)]
def grate():      # chrome floor drain, 4.4 radius; slots open to the dark
    out = [lathe([(.02, 4.45), (.16, 4.4), (.26, 4.15), (.26, 3.75), (.20, 3.62), (.06, 3.6)], 'chrome', 44, 'y', angle=30), lit(disc(3.62, .03, 'hole', 36, 'y', (0, .035, 0)), .8), lathe([(.05, .72), (.20, .72), (.24, .62), (.24, 0)], 'chrome', 20, 'y', angle=30), lathe([(.05, 2.28), (.20, 2.28), (.23, 2.2), (.23, 2.0), (.20, 1.92), (.05, 1.92)], 'chrome', 36, 'y', angle=30)]
    for i in range(14): a = i / 14 * TAU; out.append(lit(loft([[(r * cos(a) - w * sin(a) * s, y, r * sin(a) + w * cos(a) * s) for r, w, s in ((.6, .06, -1), (3.7, .24, -1), (3.7, .24, 1), (.6, .06, 1))] for y in (.05, .20)], 'chrome', 25), .95))
    return out
def mixer():      # bath mixer on the wall, spout along +Z; two cross handles at x = +-9
    out = [lathe([(-.4, 3.7), (.3, 3.6), (.8, 3.0), (1.0, 2.0)], 'chrome', 28, 'z', angle=35), tube([(-9, 0, 2.6), (9, 0, 2.6)], 1.15, 'chrome', 14), tube([(0, 0, 1), (0, .2, 7.0), (0, -.2, 9.7), (0, -2.0, 10.0)], [1.5, 1.45, 1.35, 1.25], 'chrome', 14, round_=1.6), lathe([(-3.2, 1.2), (-3.1, 1.45), (-2.1, 1.45), (-2.0, 1.25)], 'chrome', 18, 'y', (0, 0, 10.0), 35)]
    for s in (-1, 1): out += [lathe([(-.4, 2.8), (.2, 2.7), (.7, 2.0), (1.4, 1.7), (3.6, 1.7), (4.0, 1.3), (4.6, 1.1)], 'chrome', 22, 'z', (s * 9, 0, 0), 35), lathe([(4.5, 1.0), (5.6, 1.0), (5.8, .8), (5.8, 0)], 'china', 16, 'z', (s * 9, 0, 0), 35), lit(col(disc(.62, .06, 'gloss', 14, 'z', (s * 9, 0, 5.82)), (.84, .20, .15) if s < 0 else (.18, .43, .87)), 1)] + [tube([(s * 9, 0, 5.0), (s * 9 + 2.7 * cos(a), 2.7 * sin(a), 5.0)], [.55, .42], 'chrome', 9) for a in (PI / 4, 3 * PI / 4, 5 * PI / 4, 7 * PI / 4)] + [ball((s * 9 + 2.8 * cos(a), 2.8 * sin(a), 5.0), .6, 'chrome', 9, 6) for a in (PI / 4, 3 * PI / 4, 5 * PI / 4, 7 * PI / 4)]
    return out
def bead(): return [ball((0, 0, 0), 1, 'dyed', 12, 8), lathe([(.9, .34), (1.12, .34), (1.2, .42), (1.32, .30), (1.34, 0)], 'dyed', 8, 'x', angle=40)]


PROPS = dict(duck=duck, tug=tug, foam0=lambda: foam(0), foam1=lambda: foam(1), foam2=lambda: foam(2), foamfar0=lambda: foamfar(0), foamfar1=lambda: foamfar(1), bomb=bomb, frog=frog, frogkey=frogkey, frogback=frogback, frogfront=frogfront, bubbly=bubbly, bubblycap=bubblycap, shampoo=shampoo, soap=soap, soapdish=soapdish, roll=roll,
             brush=brush, tubeends=tubeends, blob=blob, sponge=sponge, pouf=pouf, stackcup=stackcup, stackcuplie=lambda: stackcup(True), slipper0=lambda: slipper(1), slipper1=lambda: slipper(-1), basket=basket, laundry=laundry, heap=heap, crayon=crayon, elastic=elastic, bud=bud, grip=grip, grate=grate, mixer=mixer, bead=bead)
