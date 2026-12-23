"""Grund Prix: plastered town houses, cottages, shops, barracks, abbey wings, churches, slate cones, trees, bushes, people, café furniture, lanterns, benches, tourist road-train, railcar, glue brush. In table units."""
import importlib
from vh_lib import *
from garden import mix, lay, step, wob, grey, sheet, join, split, paint, cut_base, align, leaves
from gingerbread import col, facet, bx
from toybox import cap, chain, extr, fuzz
import moselle
from moselle import slates, vleaves
from fouer import roofing, valance, lit
cos, sin = math.cos, math.sin
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 20 glowing, 26 stone, 37 needles times the instance's colour)
MAT.update(wall=((1, 1, 1), .9, 0, 0, 1), tint=((1, 1, 1), .85, 0, 0, 1), foliage=((1, 1, 1), .95, 0, 0, 1), any=((1, 1, 1), .8, 0, 0, 0), glass=((.09, .13, .18), .10, 0, 0, 0), stone=((.80, .74, .62), .9, 0, 0, 26), slate=((.33, .36, .41), .55, 0, 0, 0), zinc=((.58, .61, .63), .45, .6, 0, 0),
           enamel=((1, 1, 1), .3, 0, .7, 0), chrome=((.80, .81, .83), .28, .9, 0, 0), brass=((.86, .68, .32), .28, 1, 0, 0), tyre=((.07, .07, .075), .9, 0, 0, 0), pane=((.10, .15, .20), .08, 0, .5, 0), glow=((1, .84, .56), .45, 0, 0, 20), iron=((.10, .15, .13), .45, .2, 0, 0), bristle=((.93, .89, .80), .8, 0, 0, 0), glue=((.95, .94, .90), .12, 0, .8, 0),
           canvas=((1, 1, 1), .88, 0, 0, 0), under=((.30, .26, .22), .95, 0, 0, 0), toned=((1, 1, 1), .85, 0, 0, 1), skin=((.93, .74, .58), .7, 0, 0, 0), bark=((.29, .21, .15), .95, 0, 0, 0), petal=((1, 1, 1), .7, 0, 0, 1))
STONE, FRAME, SLATE = (.83, .76, .62), (.95, .94, .90), np.array((.33, .36, .41))
B = lambda c, s, m, k, skip=(), l=.6: lit(col(bx(c, s, m, skip=skip), k), l)


# ------------------------------------------------------------------ houses
def win(w, h, shut=None, box=False, seed=0, arch=False, frame=FRAME, stone=STONE):      # facing +Z, centred on its middle, on the wall at z = 0; few triangles, there are hundreds
    n = ('-z', '-x', '+x', '-y', '+y'); k = .12; o = [B((0, 0, .02), (w, h, .02), 'glass', (.09, .13, .18), n), B((-w * .24, h * .27, .04), (w * .38, h * .30, .02), 'glass', (.26, .35, .45), n), B((w * .24, -h * .22, .04), (w * .38, h * .22, .02), 'glass', (.17, .23, .31), n)]
    o += [B((e * (w / 2 + k / 2), 0, .07), (k, h, .14), 'any', stone, ('-z', '-y', '+y')) for e in (-1, 1)] + [B((0, h / 2 + k / 2, .07), (w + 2 * k, k, .14), 'any', stone, ('-z', '-x', '+x')), B((0, -h / 2 - k * .6, .11), (w + .42, k * 1.2, .22), 'any', stone, ('-z', '-y', '-x', '+x'))]
    o += [B((0, 0, .055), (.07, h, .03), 'any', frame, n), B((0, h * .16, .055), (w, .07, .03), 'any', frame, n)]
    if arch:
        P = [(-w / 2 - k, 0), (w / 2 + k, 0)] + [((w / 2 + k) * cos(a), .42 * w * sin(a)) for a in np.linspace(0, PI, 7)[1:-1]]; Q = [(x * .86, y * .84) for x, y in P]
        o += [lit(col(extr(P, 0, .10, 'any'), stone), .6).moved(t=(0, h / 2, 0)), lit(col(extr(Q, 0, .13, 'glass'), (.12, .17, .23)), .6).moved(t=(0, h / 2, 0))]
    if shut is not None:
        for e in (-1, 1):
            x = e * (w / 2 + k + w * .27); o += [B((x, 0, .06), (w * .50, h + .08, .08), 'any', shut, ('-z', '-y')), B((x, h * .22, .105), (w * .34, h * .34, .01), 'any', np.array(shut) * .72, n), B((x, -h * .22, .105), (w * .34, h * .34, .01), 'any', np.array(shut) * .72, n)]
    if box:
        rg = np.random.default_rng(seed); o.append(B((0, -h / 2 + .04, .30), (w + .1, .20, .24), 'any', (.36, .22, .13), ('-z', '-y'))); c = [(.86, .10, .17), (.93, .35, .50), (.90, .16, .12)][seed % 3]
        o += [lit(col(ball((x, -h / 2 + .20 + rg.uniform(-.03, .05), .30 + rg.uniform(-.04, .08)), .16 * rg.uniform(.85, 1.2), 'any', 5, 2, (1.1, .9, 1), -.6), c if i % 3 else (.22, .42, .14)), .6) for i, x in enumerate(np.linspace(-w / 2, w / 2, 5))]
    return o


def body(w, d, h, rh, base=-1.2):      # shadow caster inside, plastered prism outside; ridge along X
    R = rot('y', PI / 2); prof = [(-d / 2, base), (d / 2, base), (d / 2, h), (0, h + rh), (-d / 2, h)]; sh = extr([(x * .97, y - .12 * (y > h)) for x, y in prof], -w / 2 + .08, w / 2 - .08, 'wall').moved(R)
    b = extr(prof, -w / 2, w / 2, 'wall').moved(R); b = split(split(b, lambda x, y, z: y, .75), lambda x, y, z: y, h * .55); b.lit = .6
    return [sh, b.tint(lambda x, y, z: lay(np.tile((1., 1, 1), (len(x), 1)) * (.95 + .05 * wob(x, y, z, .7))[:, None], (.70, .66, .57), .5 * step(1.0, -.1, y))), B((0, (base + .55) / 2, 0), (w + .10, .55 - base, d + .10), 'stone', STONE, ('-y',))]


def rooftop(w, d, h, rh, seed, over=.42, end=.10, rows=7, per=10):      # slates on both slopes, gutter, ridge tiles; end: how far it stands out over the gables
    out = []; th = math.atan2(rh, d / 2); L = (d / 2 + over) / cos(th); hw = w / 2 + end
    for e in (-1, 1): M = rot('y', -PI / 2 * e) @ rot('z', -th); T = (0, h + rh + .10, 0); out += [col(bx((L / 2, -.10, 0), (L, .18, 2 * hw), 'any', skip=('-x',)), (.13, .14, .16)).moved(M, T), slates(L, -hw, hw, rows, per, seed + 5 + e, M, T)]
    y = h + rh + .10 - math.sin(th) * L; out += [lit(tube([(-hw, y - .04, e * (d / 2 + over + .06)), (hw, y - .04, e * (d / 2 + over + .06))], .11, 'zinc', 5)) for e in (-1, 1)] + [lit(tube([(hw - .5, y - .1, d / 2 + over), (hw - .5, y - .5, d / 2 + .10), (hw - .5, .1, d / 2 + .10)], .06, 'zinc', 4, caps=False))]
    n = max(5, round(w)); return out + [join([col(lathe([(-hw / n * 1.05, .17), (hw / n * 1.05, .20)], 'slate', 5, 'x', ((i + .5) / n * 2 * hw - hw, h + rh + .10, 0)), np.array((.24, .26, .30)) * (.8 + .4 * ((i * 7) % 5) / 5)) for i in range(n)])]


def chim(x, z, y0, y1, brick=True):
    c = (.60, .33, .24) if brick else (.80, .74, .64)
    return [lit(bx((x, (y0 + y1) / 2, z), (.85, y1 - y0, .75), 'any', skip=('-y',)).tint(lambda X, Y, Z: np.array(c) * (.80 + .28 * step(y0, y1, Y))[:, None])), B((x, y1 + .07, z), (1.05, .16, .95), 'any', STONE)] + [lit(col(lathe([(0, .16), (.45, .13), (.45, 0)], 'any', 6, 'y', (x + e, y1 + .14, z)), (.66, .36, .24))) for e in (-.2, .2)]


def dorm(x, y, z, L=2.0):      # gable dormer: front face at z, sill at y
    out = [lit(col(extr([(-.66, 0), (.66, 0), (.66, 1.05), (0, 1.55), (-.66, 1.05)], -L, 0, 'any'), (.94, .92, .87)), .6)] + [p.moved(t=(0, .62, .0)) for p in win(.66, .78)]
    for e in (-1, 1): out.append(B((e * .52, .03, -L / 2 + .12), (1.14, .12, L + .3), 'slate', SLATE * (.95 + .1 * e)).moved(rot('z', -.63 * e), (0, 1.60, 0)))
    return [p.moved(t=(x, y, z)) for p in out]


def dormers(xs, d, h, rh, k=.36): z = d / 2 * (1 - k); y = h + rh * k + .02; return [p for x in xs for p in dorm(x, y - .10, z + .25, 1.6 / (rh / (d / 2)) + .35)]


def door(x, z, c, w=1.15, h=2.2):
    n = ('-z', '-y'); o = [B((x, h / 2, z + .03), (w, h, .06), 'any', c, n)] + [B((x + k * w * .23, y, z + .07), (w * .34, hh, .03), 'any', np.array(c) * 1.45 + .03, ('-z',)) for k in (-1, 1) for y, hh in ((.60, .75), (1.45, .65))]
    return o + [B((x + e * (w / 2 + .09), h / 2, z + .07), (.18, h, .14), 'any', STONE, n) for e in (-1, 1)] + [B((x, h + .12, z + .09), (w + .55, .24, .22), 'any', STONE, ('-z',)), B((x, .08, z + .35), (w + .5, .16, .7), 'any', STONE, n), B((x + w * .32, 1.1, z + .11), (.09, .09, .09), 'brass', (.86, .68, .32), ('-z',))]


def back(w, d, xs, ys, ww=.85, hh=1.3): return [p.moved(rot('y', PI), (x, y, -d / 2)) for x in xs for y in ys for p in win(ww, hh)[:7]]
def sides(w, zs, ys, ww=.8, hh=1.3, gy=None): return [p.moved(rot('y', e * PI / 2), (e * w / 2, y, z)) for e in (-1, 1) for z in zs for y in ys for p in win(ww, hh)[:7]] + ([p.moved(rot('y', e * PI / 2), (e * w / 2, gy, 0)) for e in (-1, 1) for p in win(.6, .8)[:7]] if gy else [])
def band(w, d, y): return [B((0, y, 0), (w + .12, .16, d + .12), 'any', STONE, ('-y',))]


DOORS = [(.34, .20, .12), (.15, .28, .40), (.42, .12, .09), (.16, .32, .22)]
def town(k):      # 8.4 x 8, eaves at 8.6, ridge along X at 12.2; front towards +Z; plaster in the instance's colour
    w, d, h, rh = 8.4, 8., 8.6, 3.6; out = body(w, d, h, rh) + band(w, d, 3.45) + rooftop(w, d, h, rh, 7 * k); xs = (-2.75, 0, 2.75); dx = xs[(0, 2, 1)[k]]; sc = (None, (.40, .47, .52), None)[k]
    for i, x in enumerate(xs):
        if x != dx: out += [p.moved(t=(x, 2.0, d / 2)) for p in win(1.0, 1.65, sc)]
        out += [p.moved(t=(x, 4.95, d / 2)) for p in win(1.0, 1.7, sc, k != 1 and i % 2 == k // 2, i + k)] + [p.moved(t=(x, 7.45, d / 2)) for p in win(.95, 1.15, sc)]
    out += door(dx, d / 2, DOORS[k]) + back(w, d, (-2.5, 0, 2.5), (2.0, 4.95, 7.4)) + sides(w, (-1.9, 1.9), (2.0, 4.95), gy=9.4)
    return out + dormers(((-1.7, 1.7), (0,), (-2.6, 0, 2.6))[k], d, h, rh) + chim((-2.6, 2.4, 1.3)[k], -1.1, h + 1.6, h + rh + 1.2, k != 1)


def upper(k):      # like town(), for the row on the cliffs, which is only seen from its front and from afar
    w, d, h, rh = 8.4, 8., 8.6, 3.6; out = body(w, d, h, rh) + band(w, d, 3.45) + rooftop(w, d, h, rh, 91 + 7 * k, rows=5, per=7); sc = (None, (.40, .47, .52), (.30, .42, .30))[k]
    for i, x in enumerate((-2.75, 0, 2.75)): out += ([p.moved(t=(x, 2.0, d / 2)) for p in win(1.0, 1.65, sc)] if i != k else []) + [p.moved(t=(x, 4.95, d / 2)) for p in win(1.0, 1.7, sc)] + [p.moved(t=(x, 7.45, d / 2)) for p in win(.95, 1.15)]
    return out + door((-2.75, 0, 2.75)[k], d / 2, DOORS[k]) + dormers(((-1.7, 1.7), (0,), (-1.4, 1.4))[k], d, h, rh) + chim((-2.6, 2.4, 1.3)[k], -1.1, h + 1.6, h + rh + 1.2, k != 1)


def shop(k):      # like town(), with shop windows behind arches and a painted fascia
    w, d, h, rh = 8.4, 8., 8.4, 3.8; c = ((.17, .33, .24), (.38, .13, .12))[k]; out = body(w, d, h, rh) + rooftop(w, d, h, rh, 31 + 7 * k) + [B((0, 3.55, d / 2 + .10), (w - .3, .55, .20), 'any', c, ('-z',)), B((0, 3.88, d / 2 + .20), (w - .1, .13, .42), 'any', STONE, ('-z',))]
    for x in (-2.55, 2.55): out += [p.moved(t=(x, 1.55, d / 2)) for p in win(2.35, 1.9, None, True, k + 1, True, np.array(c) * 1.2, np.array(c))]
    for i, x in enumerate((-2.75, 0, 2.75)): out += [p.moved(t=(x, 5.15, d / 2)) for p in win(1.0, 1.6, ((.62, .60, .54), None)[k], i % 2 == k, i)] + [p.moved(t=(x, 7.45, d / 2)) for p in win(.9, 1.1)]
    out += door(0, d / 2, np.array(c) * .9, 1.2, 2.5) + back(w, d, (-2.5, 0, 2.5), (2.0, 5.0, 7.3)) + sides(w, (-1.9, 1.9), (2.0, 5.0), gy=9.3)
    return out + dormers(((-2.0, 2.0), (-1.4, 1.4))[k], d, h, rh) + chim((2.9, -2.9)[k], -1.0, h + 1.6, h + rh + 1.3, k == 0)


def cottage(k):      # 8.4 x 7, eaves at 5.8, ridge at 9.3
    w, d, h, rh = 8.4, 7., 5.8, 3.5; sc = ((.22, .42, .27), (.26, .40, .54))[k]; out = body(w, d, h, rh) + rooftop(w, d, h, rh, 51 + 7 * k); xs = (-2.7, 0, 2.7); dx = xs[1 if k else 0]
    for i, x in enumerate(xs):
        if x != dx: out += [p.moved(t=(x, 1.75, d / 2)) for p in win(1.0, 1.4, sc, True, i)]
        out += [p.moved(t=(x, 4.35, d / 2)) for p in win(.95, 1.3, sc, k and i % 2, i)]
    out += door(dx, d / 2, DOORS[k + 1]) + back(w, d, (-2.4, 2.4), (1.75, 4.3)) + sides(w, (-1.6, 1.6), (1.75, 4.3), gy=6.8)
    return out + dormers(((-1.8, 1.8), (0,))[k], d, h, rh, .32) + chim((2.7, -2.4)[k], -1.0, h + 1.4, h + rh + 1.1)


def barracks():      # 32 x 7, eaves at 6.4, ridge at 9.6; middle with a gable and the gate
    w, d, h, rh = 32., 7., 6.4, 3.2; out = body(w, d, h, rh) + band(w, d, 3.35) + rooftop(w, d, h, rh, 71, rows=6, per=36); xs = [x for x in np.arange(10) * 3.1 - 13.95 if abs(x) > 2]
    for x in xs: out += [p.moved(t=(x, y, d / 2)) for y in (1.85, 4.85) for p in win(1.0, 1.55)] + back(w, d, (x,), (1.85, 4.85), 1.0, 1.5)
    out += [lit(extr([(-2.7, -1.2), (2.7, -1.2), (2.7, 6.9), (0, 9.0), (-2.7, 6.9)], -2, .45, 'wall').moved(t=(0, 0, d / 2)), .6)] + [B((e * 1.42, -.03, -.85), (3.5, .16, 3.0), 'slate', SLATE * (1 + .06 * e)).moved(rot('z', -.661 * e), (0, 9.13, d / 2)) for e in (-1, 1)]
    out += door(0, d / 2 + .45, (.34, .20, .12), 1.9, 2.7) + [p.moved(t=(x, 4.95, d / 2 + .45)) for x in (-1.3, 1.3) for p in win(.95, 1.5)] + [lit(col(lathe([(0, .55), (.12, .55), (.14, 0)], 'any', 14, 'z'), STONE), .6).moved(t=(0, 7.2, d / 2 + .45))]
    return out + sides(w, (-1.6, 1.6), (1.85, 4.85), gy=7.4) + dormers([x for x in np.arange(8) * 3.9 - 13.65 if abs(x) > 3.5], d, h, rh) + [q for x in (-9.75, -5.85, 5.85, 9.75) for q in chim(x + .1, -.9, h + 1.4, h + rh + 1.1)]


def abbey(long):      # wing round the cloister, eaves at 8.6, ridge at 11.8; the arcades on its back come from the game
    w, d, h, rh = 22. if long else 11.2, 5.4, 8.6, 3.2; n = 7 if long else 4; out = body(w, d, h, rh) + band(w, d, 3.3) + rooftop(w, d, h, rh, 81 + long, rows=6, per=round(w * 1.15)); xs = (np.arange(n) - (n - 1) / 2) * (2.95 if long else 2.7)
    for x in xs: out += [p.moved(t=(x, 1.9, d / 2)) for p in win(.95, 1.5, arch=True)] + [p.moved(t=(x, y, d / 2)) for y in (4.95, 7.35) for p in win(.95, 1.45 if y < 6 else 1.1)]
    out += back(w, d, [x for x in xs if abs(x) < 5 - (0 if long else 1)], (4.6, 7.2), .85, 1.2)
    return out + (sides(w, (-1.2, 1.2), (1.9, 4.95), gy=9.6) + dormers((-7.5, -2.5, 2.5, 7.5), d, h, rh) if long else []) + chim(w * .22, -.7, h + 1.4, h + rh + .9)


def cone(n=20, rows=7, r=4.0, h=5.0, seed=5):      # slate cone with a gilded ball, eaves at y = 0, on a ring of corbels
    rg = np.random.default_rng(seed); V, F, C = [], [], []
    for i in range(rows):
        a, b = i / rows, (i + 1) / rows; ra, rb = r * (1 - a) ** .95, r * (1 - b) ** .95; ya, yb = h * a, h * b; m = max(8, n - 2 * i)
        for j in range(m):
            t0, t1 = (j + .5 * (i % 2) + .02) / m * TAU, (j + .5 * (i % 2) + .98) / m * TAU; u, v = np.array([sin(t0), 0, cos(t0)]), np.array([sin(t1), 0, cos(t1)]); o = len(V); V += [u * (ra + .10) + [0, ya - .05, 0], v * (ra + .10) + [0, ya - .05, 0], v * rb + [0, yb, 0], u * rb + [0, yb, 0]]
            F += [[o, o + 1, o + 2], [o, o + 2, o + 3]]; q = np.array((.34, .37, .42)) * rg.uniform(.74, 1.22); C += [q * .9, q * .9, q * 1.05, q * 1.05]
    p = smooth_part(V, F, 'slate', 12); p.C = np.clip(np.array(C)[p.F], 0, 1); p.lit = .6
    hatch = [p_.moved(rot('y', a) @ np.diag([.62, .62, .62]), (r * .66 * sin(a), h * .20, r * .66 * cos(a))) for a in (.6, 3.4) for p_ in dorm(0, 0, .8, 1.6)]
    return [col(lathe([(-.05, 0), (-.05, r - .05), (h - .2, 0)], 'any', n, 'y'), (.15, .16, .18)), p, lit(col(lathe([(-.55, r - .75), (-.10, r - .35), (-.05, r - .30)], 'stone', n, 'y'), STONE), .5), ball((0, h + .15, 0), .26, 'brass', 8, 6), lit(tube([(0, h, 0), (0, h + 1.3, 0)], .05, 'brass', 4), .6)] + hatch


# ------------------------------------------------------------------ trees
def crown(P, N, size, cols, rg):      # folded kites of two triangles, lighter towards the tip; the tree's colour comes from the instance
    V, F, Q, C = [], [], [], []
    for p, n in zip(P, N):
        d = np.asarray(n) * .8 + rg.normal(size=3) * .42 + [0, .25, 0]; d /= np.linalg.norm(d); M = align(d) @ rot('y', rg.uniform(0, TAU)); s = size * rg.uniform(.75, 1.25); o = len(V); g = np.array(cols[rg.integers(len(cols))]) * rg.uniform(.86, 1.12); m = np.array(n, float) * .7 + d * .5; m /= np.linalg.norm(m)
        V += list(np.array([(-.8, 0, 0), (.05, .22, .62), (1.0, -.10, 0), (.05, .22, -.62)]) * s @ M.T + p); F += [[o, o + 1, o + 2], [o, o + 2, o + 3]]; Q += [[m] * 3] * 2; C += [[g * .74, g, g * 1.06], [g * .74, g * 1.06, g]]
    q = Part(np.array(V), F, np.array(Q), 'foliage'); fn = np.cross(q.V[q.F[:, 1]] - q.V[q.F[:, 0]], q.V[q.F[:, 2]] - q.V[q.F[:, 0]]); bad = (fn * q.N[:, 0]).sum(1) < 0; q.F[bad] = q.F[bad][:, ::-1]; q.C = np.clip(np.array(C), 0, 1); q.C[bad] = q.C[bad][:, ::-1]; q.lit = .45; return q


TONES = [(.94, 1, .84), (.82, .92, .72), (1, 1, .84), (.74, .86, .66)]
def tree(seed, n, size, r0=1.9, lobes=5, fine=6):      # broadleaf tree, 10 high, crown radius 3.6
    rg = np.random.default_rng(seed); L = [((0, 7.6, 0), r0 * 1.12)] + [((1.75 * cos(a), 5.6 + rg.uniform(-.7, .9), 1.75 * sin(a)), r0 * rg.uniform(.82, 1.05)) for a in np.arange(lobes) / lobes * TAU + seed]
    c = join([col(ball(q, r * .88, 'foliage', fine, fine - 2), (.40, .46, .36)) for q, r in L]); P, N = [], []; gap = size * .55
    while len(P) < n:
        q, r = L[rg.integers(len(L))]; m = rg.normal(size=3); m /= np.linalg.norm(m); p = np.array(q) + m * r; gap *= .9995
        if m[1] < -.5 or any(np.linalg.norm(p - np.array(u)) < s * .9 for u, s in L if u is not q) or any(np.linalg.norm(p - u) < gap for u in P): continue
        P.append(p); N.append(m * .7 + (p - [0, 5.6, 0]) * .12)
    N = [m / np.linalg.norm(m) for m in N]; return [c, crown(P, N, size, TONES, rg), lit(tube([(0, -.4, 0), (.08, 2.2, .05), (0, 5, 0)], [.46, .30, .22], 'bark', 5, caps=False))]


def bush(seed):      # 1 high, radius 1
    rg = np.random.default_rng(seed); L = [((.38 * cos(a), .38 + rg.uniform(-.06, .1), .38 * sin(a)), .52 * rg.uniform(.85, 1.1)) for a in np.arange(3) / 3 * TAU + seed]; P, N = [], []
    while len(P) < 32:
        q, r = L[rg.integers(3)]; m = rg.normal(size=3); m /= np.linalg.norm(m); p = np.array(q) + m * r
        if m[1] < -.2 or any(np.linalg.norm(p - np.array(u)) < s * .9 for u, s in L if u is not q): continue
        P.append(p); N.append(m)
    return [join([col(ball(q, r * .9, 'foliage', 5, 3), (.42, .48, .36)) for q, r in L]), crown(P, N, .30, TONES, rg)]


def fir(seed):      # 10 high, radius 2.3
    q = [p.moved(np.diag([.5, .5, .5])) for p in importlib.import_module('pass').spruce(seed, 6, 4.6)]; q[2] = col(q[2], (.29, .21, .15)); return q


def hedge(seed):      # clipped hedge, 2.5 long along X, .95 deep, from .5 to 1.85
    rg = np.random.default_rng(seed); P, N = [], []
    for _ in range(96):
        x = rg.uniform(-1.25, 1.25); s = rg.uniform()
        if s < .4: P.append((x, 1.80, rg.uniform(-.42, .42))); N.append((0, 1, 0))
        else: e = 1 if s < .7 else -1; P.append((x, rg.uniform(.65, 1.75), e * .44)); N.append((0, .3, e))
    return [col(bx((0, 1.12, 0), (2.5, 1.25, .82), 'foliage', skip=('-y', '-x', '+x')), (.50, .56, .42)), crown(P, N, .22, TONES, rg)]


# ------------------------------------------------------------------ people, café, street furniture
HAIR = [(.24, .15, .09), (.80, .60, .30), (.10, .08, .07), (.52, .24, .11), (.60, .58, .56)]; SKIN = [(.94, .75, .60), (.95, .80, .66), (.62, .42, .28), (.93, .72, .55), (.86, .64, .48)]
def folk(k, sit=False):      # 2.05 high, faces +Z; shirt or dress in the instance's colour; sitting: seat at .5
    skirt = k % 2 == 1; dy = -.42 if sit else 0; leg = [(.15, .17, .25), (.28, .22, .16), (.10, .11, .13)][k % 3]; sk = SKIN[k % 5]
    out = [lathe([(.82, .30 if skirt and not sit else .21), (1.12, .22), (1.45, .25), (1.62, .10)], 'tint', 8, 'y', angle=60).moved(np.diag([1.05, 1, .72]), (0, dy, 0))]
    for e in (-1, 1):
        out.append(col(lit(tube([(e * .11, .48, 0), (e * .13, .48, .42), (e * .13, .06, .44)] if sit else [(e * .10, .86, 0), (e * .13, .06, .03 * e)], [.12, .10, .07] if sit else [.11, .07], 'any', 5)), leg)); out.append(col(bx((e * .13, .05, .50 if sit else .05 + .03 * e), (.12, .10, .28), 'any', skip=('-y',)), (.09, .08, .08)))
    for a in [((-.24, 1.48, 0), (-.32, 1.18, .05), (-.24, 1.0, .20)), ((.24, 1.48, 0), (.34, 1.2, .08), (.20, 1.18, .32)) if k % 3 else ((.24, 1.48, 0), (.38, 1.5, .06), (.42, 1.72, .12))]: a = [(x, y + dy, z) for x, y, z in a]; out += [tube(a, [.085, .07, .06], 'tint', 4), col(ball(a[-1], .065, 'skin', 5, 3), sk)]
    out += [col(ball((0, 1.83 + dy, .01), .175, 'skin', 8, 6, (.92, 1.1, 1)), sk), col(lit(tube([(0, 1.55 + dy, 0), (0, 1.75 + dy, 0)], .07, 'skin', 5, caps=False), .5), sk)]
    out.append(col(ball((0, 1.88 + dy, -.035), .19, 'any', 8, 5, (.98, 1.02, 1), -.6 if skirt else -.25), HAIR[k % 5]))
    if k == 2 and not sit: out += [col(lathe([(1.98, .30), (2.0, .30), (2.02, .18), (2.12, .15), (2.13, 0)], 'any', 10, 'y'), (.86, .76, .52))]
    if k == 3 and not sit: out += [B((-.30, .86, .22), (.10, .26, .30), 'any', (.45, .24, .12))]
    return out


def ctable():      # bistro table with cups, top at .95
    o = [col(lathe([(.90, 0), (.90, .54), (.96, .56), (.97, .52), (.97, 0)], 'any', 14, 'y', angle=30), (.95, .93, .88)), lit(col(tube([(0, 0, 0), (0, .92, 0)], .055, 'any', 5), (.12, .12, .13))), col(lathe([(0, .30), (.05, .28), (.08, .06), (.08, 0)], 'any', 8, 'y'), (.12, .12, .13))]
    return o + [col(lathe([(.97, .11), (.98, .11), (1.0, .05), (1.10, .075), (1.10, 0)], 'any', 8, 'y', (x, 0, z)), c) for x, z, c in ((.25, .1, (.93, .30, .18)), (-.22, -.18, (.98, .97, .94)))] + [lit(col(lathe([(.97, .07), (1.22, .06), (1.35, .025), (1.35, 0)], 'any', 6, 'y', (.02, 0, .25)), (.14, .34, .18)))]


def chair():      # bistro chair, seat at .5, back towards -Z, in the instance's colour
    o = [bx((0, .50, 0), (.46, .06, .46), 'tint'), bx((0, .98, -.22), (.46, .14, .05), 'tint'), bx((0, .76, -.22), (.40, .07, .04), 'tint')]
    return o + [lit(tube([(x, 0, z * 1.1), (x, .5, z)], .028, 'tint', 3, caps=False)) for x in (-.2, .2) for z in (-.2, .2)] + [lit(tube([(x, .5, -.21), (x, 1.02, -.23)], .028, 'tint', 3, caps=False)) for x in (-.2, .2)]


def sunshade():      # 3.5 across, 3.1 high, eight panels, every other one white
    n = 8; out = []; R = 1.75
    for i in range(n):
        a, b, m = i / n * TAU, (i + 1) / n * TAU, (i + .5) / n * TAU; P = lambda q, r, y: (r * cos(q), y, r * sin(q)); k = cos(PI / n)
        V = [P(a, .04, 3.05), P(b, .04, 3.05), P(a, R * .55, 2.78), P(m, R * .55 * k, 2.70), P(b, R * .55, 2.78), P(a, R, 2.42), P(m, R * k, 2.36), P(b, R, 2.42), P(a, R * 1.01, 2.20), P(m, R * k * 1.01, 2.08), P(b, R * 1.01, 2.20)]
        F = [(0, 1, 3), (0, 3, 2), (1, 4, 3), (2, 3, 6), (2, 6, 5), (3, 4, 7), (3, 7, 6), (5, 6, 9), (5, 9, 8), (6, 7, 10), (6, 10, 9)]; mt = 'toned' if i % 2 else 'canvas'; p = smooth_part(V, F, mt, 30); c = p.V[p.F].mean(1) - [0, 1.2, 0]; f = np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]])
        if (f * c).sum() < 0: p = smooth_part(V, [t[::-1] for t in F], mt, 30)
        p.lit = .5; out.append(p if i % 2 else col(p, (.96, .94, .88)))
    u = lathe([(2.30, R * .97), (2.95, .05)], 'under', n, 'y'); u = Part(u.V, u.F[:, ::-1], -u.N[:, ::-1], 'under')
    return [join(out[0::2]), join(out[1::2]), u, lit(col(tube([(0, 0, 0), (0, 3.1, 0)], .05, 'any', 5), (.80, .72, .56))), ball((0, 3.15, 0), .09, 'brass', 6, 4), col(lathe([(0, .30), (.10, .28), (.12, 0)], 'any', 8, 'y'), (.55, .54, .52))]


def awning():      # 7.4 along X, from the wall (z = 0, y = 4.1) out to z = 2; front +Z; stripes white and in the instance's colour
    n = 13; w = 7.4; c = [(1, 1, 1) if i % 2 == 0 else (.2, 1, .2) for i in range(n)]; a, u = roofing(w, [(0, 4.15, 0), (.9, 3.75, 1), (1.9, 3.25, .2)], c, .08); v = valance(w, 3.27, 1.93, c, .55); out = []
    for p in (a, v):
        g = p.C.mean(1); s = g[:, 0] > g[:, 1] * .6; out += [col(Part(p.V, p.F[s], p.N[s], 'canvas'), (.96, .94, .88)), Part(p.V, p.F[~s], p.N[~s], 'toned')]
    for p in out: p.lit = .5
    return [join(out[0::2]), join(out[1::2]), u] + [lit(tube([(x, 3.0, .05), (x, 3.2, 1.9)], .04, 'zinc', 4)) for x in (-3.5, 3.5)]


def planter():      # half barrel of flowers, blossoms in the instance's colour
    b = facet(lathe([(0, .42), (.35, .52), (.66, .54), (.68, .46), (.60, .44), (.60, 0)], 'any', 12, 'y', angle=30), lambda x, y, z: np.array((.45, .30, .18)) * (.8 + .3 * abs(sin(int((math.atan2(z, x) % TAU) / TAU * 12) * 2.7))))
    out = [b, col(lathe([(.42, .545), (.52, .555)], 'any', 12, 'y'), (.25, .25, .26)), lit(col(ball((0, .68, 0), .48, 'any', 7, 4, (1, .62, 1), -.2), (.22, .38, .13)))]
    return out + [lit(ball((.46 * q * cos(a), .92 - .28 * q * q, .46 * q * sin(a)), .13, 'petal', 5, 2, (1, .8, 1), -.4)) for a, q in zip(np.arange(11) * 2.4, np.sqrt(np.linspace(.02, 1.1, 11)))]


def lamp():      # old town lantern, 6.6 high
    Q = rot('y', PI / 4); p = lathe([(0, .42), (.18, .42), (.24, .32), (.62, .26), (.72, .15), (1.1, .12), (4.6, .085), (4.7, .15), (4.8, .08), (5.0, .07), (5.02, .24), (5.08, .27)], 'iron', 8, 'y'); g = lathe([(5.08, .27), (5.75, .43)], 'glow', 4, 'y', angle=20).moved(Q); r = lathe([(5.74, .56), (5.80, .56), (6.15, .22), (6.22, .22), (6.40, .10), (6.42, 0)], 'iron', 4, 'y', angle=20).moved(Q)
    return [p, lit(g, .8), r, ball((0, 6.48, 0), .09, 'brass', 6, 4)] + [lit(tube([(x * .19, 5.06, z * .19), (x * .30, 5.76, z * .30)], .03, 'iron', 3, caps=False), .6) for x in (-1, 1) for z in (-1, 1)] + [lit(tube([(-.5, 4.45, 0), (.5, 4.45, 0)], .035, 'iron', 4))]


def bench():      # 2.4 along X, faces +Z
    W = np.array((.60, .38, .20)); o = [B((0, .60, z), (2.4, .07, .19), 'any', W * k) for z, k in ((-.22, 1), (0, 1.12), (.22, .94))] + [B((0, 0, 0), (2.4, .17, .06), 'any', W * k).moved(rot('x', -.16), (0, y, -.34 - (y - .8) * .16)) for y, k in ((.88, 1.06), (1.12, .95))]
    return o + [lit(tube([(x, 0, .30), (x, .54, .28), (x, .55, -.30), (x, 1.24, -.42)], .045, 'iron', 4)) for x in (-.95, .95)] + [lit(tube([(x, 0, -.38), (x, .55, -.28)], .045, 'iron', 4)) for x in (-.95, .95)]


# ------------------------------------------------------------------ trains
GREEN, CREAM, RED = (.10, .34, .18), (.95, .90, .78), (.74, .11, .09)
def wheelz(x, z, r, w=.34, c=RED):      # about the axis along Z, the face away from the middle
    M = np.eye(3) if z > 0 else rot('y', PI); return [p.moved(M, (x, r, z)) for p in [lathe([(-w / 2, 0), (-w / 2, r * .96), (-w * .3, r), (w * .4, r), (w / 2, r * .9), (w / 2, r * .62)], 'tyre', 14, 'z'), col(lathe([(w * .30, r * .64), (w * .42, r * .22), (w * .62, r * .20), (w * .64, 0)], 'enamel', 12, 'z'), c)]]


def loco():      # little steam-look tractor, faces +X, 5.4 long, on the road at y = 0
    E = 'enamel'; out = [col(rbox((-.5, .98, 0), (4.2, .62, 2.3), .12, E), GREEN), col(lathe([(-.75, 0), (-.75, .84), (1.72, .84), (1.80, .78), (1.80, 0)], E, 20, 'x', (0, 1.95, 0)), GREEN), lathe([(1.78, .80), (1.86, .80), (1.92, .70), (1.94, 0)], 'brass', 20, 'x', (0, 1.95, 0))]
    out += [lathe([(x - .05, .86), (x + .05, .86)], 'brass', 20, 'x', (0, 1.95, 0)) for x in (-.2, .5, 1.2)] + [col(lathe([(2.6, .30), (3.2, .24), (3.45, .27), (3.62, .42), (3.72, .42), (3.72, .26), (3.4, .2)], E, 12, 'y', (1.1, 0, 0)), (.09, .09, .10)), lathe([(3.60, .43), (3.70, .44)], 'brass', 12, 'y', (1.1, 0, 0)), lathe([(2.65, .36), (2.95, .33), (3.10, .22), (3.18, 0)], 'brass', 12, 'y', (.12, 0, 0))]
    out += [col(rbox((-1.55, 1.75, 0), (1.75, 1.05, 2.4), .10, E), GREEN), B((-1.55, 2.55, 0), (1.5, .75, 2.1), 'pane', (.10, .15, .20))] + [col(bx((x, 2.6, z), (.14, .9, .14), E), GREEN) for x in (-2.32, -.80) for z in (-1.1, 1.1)] + [col(rbox((-1.5, 3.12, 0), (2.35, .18, 2.8), .08, E), RED), col(rbox((-1.5, 3.25, 0), (1.9, .14, 2.1), .06, E), RED), col(lathe([(3.3, .30), (3.62, .28), (3.64, 0)], 'any', 10, 'y', (-1.45, 0, 0)), (.16, .16, .17))]
    out += [lathe([(1.93, .20), (2.12, .26), (2.16, .24)], 'brass', 12, 'x', (0, 2.05, 0)), lit(lathe([(2.10, .235), (2.13, 0)], 'glow', 12, 'x', (0, 2.05, 0)), .8), col(rbox((2.32, .62, 0), (.30, .42, 2.5), .08, E), RED), B((1.9, .95, 0), (.7, .35, 2.0), E, GREEN)] + [col(lathe([(2.46, .20), (2.66, .20), (2.68, 0)], 'chrome', 10, 'x', (0, .62, z)), (.8, .8, .82)) for z in (-.75, .75)]
    out += [col(bx((-.5, 1.32, z), (4.0, .07, .10), E), (.93, .74, .30)) for z in (-1.17, 1.17)]
    return out + [q for x, r in ((1.25, .52), (-.25, .52), (-1.75, .74)) for z in (-1.18, 1.18) for q in wheelz(x, z, r)] + [lit(tube([(-1.75, .74, z), (1.25, .52, z)], .055, 'chrome', 4), .6) for z in (-1.42, 1.42)]


def wagon():      # open carriage with a canopy and six passengers, 5.6 long
    E = 'enamel'; L = 5.2; seat = (-1.95, -.35, 1.25); out = [col(rbox((0, .98, 0), (L, .78, 2.4), .12, E), CREAM), col(bx((0, .92, 0), (L + .03, .22, 2.44), E), GREEN), B((0, 1.38, 0), (L - .3, .04, 2.1), 'any', (.42, .28, .17))]
    out += [B((x, 1.72, 0), (.12, .72, 2.1), 'any', (.62, .40, .21)) for x in seat] + [B((x + .28, 1.62, 0), (.52, .10, 2.1), 'any', (.66, .43, .23)) for x in seat] + [lit(tube([(x, 1.35, z), (x, 3.05, z)], .06, 'brass', 5)) for x in (-2.4, -.8, .8, 2.4) for z in (-1.1, 1.1)]
    v = [(1, 1, 1) if i % 2 else RED for i in range(11)]; arc = [(1.36 * cos(a), .34 * sin(a)) for a in np.linspace(0, PI, 9)]
    out += [col(rbox((0, 3.10, 0), (5.5, .14, 2.75), .06, E), RED), col(extr(arc, -2.65, 2.65, E, ).moved(rot('y', PI / 2), (0, 3.15, 0)), RED)] + [p for a in (0, PI) for p in [valance(5.4, 3.08, 1.40, v, .42).moved(rot('y', a))]]
    for k, (x, z) in enumerate([(x, z) for x in seat for z in (-.52, .52)]):
        c = [(.78, .22, .16), (.16, .35, .66), (.91, .78, .29), (.23, .54, .29), (.93, .92, .90), (.55, .22, .55)][k]; q = folk(k % 5, True)
        for p in [p.moved(rot('y', PI / 2), (x + .30, 1.18, z)) for p in q[:1] + q[5:]]:
            if p.mat == 'tint': p.mat = 'any'; p = col(p, c)
            out.append(p)
    return out + [q for x in (-1.8, 1.8) for z in (-1.12, 1.12) for q in wheelz(x, z, .44, c=CREAM)] + [lit(col(tube([(2.5, .55, 0), (3.2, .55, 0)], .07, 'any', 5), (.12, .12, .13)))]


def railcar():      # diesel railcar in red and cream, 11.5 long, cab towards +X, rails at y = 0
    E = 'enamel'; f = Field((-6.2, 6.2), (.3, 4.1), (-1.6, 1.6), .10); sh = f.box((-.05, 2.15, 0), (5.70, 1.42, 1.27), .32); sh = smax(sh, (f.X * .97 + (f.Y - 1.9) * .26) - 5.55, .2); b = solid(f, sh, E, 600, hard=40, longest=12)
    for y in (2.02, 2.14, 3.22): b = split(b, lambda x, q, z: q, y)
    b = facet(b, lambda x, y, z: RED if y < 2.02 else (.98, .84, .42) if y < 2.14 else CREAM if y < 3.22 else (.47, .48, .50)); out = [b, lit(col(bx((-.1, .62, 0), (9.6, .42, 2.0), 'any'), (.14, .14, .15)))]
    for e in (-1, 1):
        s = ('-z' if e > 0 else '+z',); t = s + ('-x', '+x', '-y', '+y')
        for i in range(7):
            x = -4.65 + i * 1.42
            if i == 2: out += [B((x, 2.05, e * 1.28), (1.05, 2.1, .04), E, (.62, .09, .07), s), B((x, 2.68, e * 1.305), (.62, .66, .02), 'pane', (.11, .16, .21), s)]
            else: out += [B((x, 2.68, e * 1.275), (1.12, .72, .03), 'pane', (.11, .16, .21), s), B((x - .18, 2.80, e * 1.295), (.34, .36, .01), 'pane', (.28, .37, .47), t)]
    W = lambda p: p.moved(rot('z', math.atan(.26 / .97)), (5.56, 2.72, 0)); out += [W(B((.03, 0, z), (.04, .80, 1.02), 'pane', (.11, .16, .21))) for z in (-.56, .56)] + [W(B((.055, .12, z - .15), (.01, .38, .36), 'pane', (.28, .37, .47))) for z in (-.56, .56)]
    out += [lathe([(5.55, .20), (5.72, .19), (5.74, .15)], 'chrome', 10, 'x', (0, 1.32, z)) for z in (-.85, .85)] + [lit(lathe([(5.72, .16), (5.75, 0)], 'glow', 10, 'x', (0, 1.32, z)), .8) for z in (-.85, .85)] + [lathe([(5.45, .16), (5.80, .16), (5.81, .20), (5.87, .20), (5.88, 0)], 'chrome', 10, 'x', (0, .82, z)) for z in (-.8, .8)]
    out += [col(rbox((x, 3.62, 0), (1.9, .24, 1.3), .08, E), (.55, .56, .58)) for x in (-3.4, 0, 3.0)] + [col(bx((x + k * .3, 3.76, 0), (.12, .06, 1.0), 'any'), (.25, .25, .27)) for x in (-3.4, 3.0) for k in (-2, -1, 0, 1, 2)]
    return out + [q for x in (-4.4, -2.8, 2.8, 4.4) for z in (-.85, .85) for q in wheelz(x, z, .48, .24, (.3, .3, .32))]


def gluebrush():      # flat brush along X: handle from -13.4, bristles with glue to 8.2; radius about .75
    h = [(-13.4, 0), (-13.3, .30), (-12.4, .52), (-10.5, .50), (-6, .34), (-2, .50), (.4, .62), (1.5, .60), (1.6, 0)]; out = [col(lathe(h, 'enamel', 16, 'x'), (.72, .16, .11)), col(lathe([(-12.0, .531), (-11.6, .53)], 'enamel', 16, 'x'), (.95, .92, .84)), lathe([(1.4, .63), (1.6, .68), (2.0, .68), (2.1, .64), (2.5, .64), (2.6, .69), (3.0, .69), (3.1, .65), (4.6, .72), (4.6, 0)], 'chrome', 16, 'x')]
    f = Field((4.2, 8.6), (-.9, .9), (-1.3, 1.3), .055); X = np.clip((f.X - 4.4) / 3.6, 0, 1); d = f.box((6.25, 0, 0), (1.85, .70, 1.15), .25); a = np.arctan2(f.Y, f.Z); d = np.maximum(d, (np.hypot(f.Y / (.66 - .30 * X ** 2), f.Z / (.72 + .30 * X - .25 * X ** 4)) - 1) * .6 + .03 * np.sin(a * 22 + 3 * f.X)); b = solid(f, d, 'bristle', 900, sym=False, hard=50, longest=.8)
    k = lambda x, y, z: x + .3 * np.sin(z * 5); b = split(b, k, 7.0); g = b.V[b.F].mean(1); s = k(*g.T) > 7.0; return out + [col(Part(b.V, b.F[~s], b.N[~s], 'bristle'), (.86, .78, .62)), Part(b.V, b.F[s], b.N[s], 'glue')]


def well():      # stone well under a wrought iron arch, 1.1 in radius
    return [col(lathe([(0, 1.05), (.7, 1.0), (.75, 1.12), (.95, 1.12), (.95, .82), (.5, .80), (.5, 0)], 'stone', 16, 'y', angle=35), STONE), lit(tube([(-1.0, .9, 0), (-.95, 1.9, 0), (-.5, 2.5, 0), (0, 2.7, 0), (.5, 2.5, 0), (.95, 1.9, 0), (1.0, .9, 0)], .06, 'iron', 5)), col(lathe([(1.0, .20), (1.4, .26), (1.42, .22), (1.3, 0)], 'any', 10, 'y', (.0, .25, 0)), (.42, .28, .17)), lit(tube([(0, 2.7, 0), (0, 1.6, 0)], .025, 'iron', 3))]


PROPS = {**{f'town{k + 1}': (lambda k=k: town(k)) for k in range(3)}, **{f'upper{k + 1}': (lambda k=k: upper(k)) for k in range(3)}, 'shop1': lambda: shop(0), 'shop2': lambda: shop(1), 'cottage1': lambda: cottage(0), 'cottage2': lambda: cottage(1), 'barracks': barracks, 'abbey1': lambda: abbey(True), 'abbey2': lambda: abbey(False), 'church': lambda: moselle.church(False), 'cone': cone,
         'tree1': lambda: tree(1, 130, 1.05), 'tree2': lambda: tree(2, 130, 1.05), 'far1': lambda: tree(3, 82, 1.25, 1.95, 4, 5), 'far2': lambda: tree(4, 82, 1.25, 1.95, 4, 5), 'fir1': lambda: fir(1), 'fir2': lambda: fir(2), 'bush1': lambda: bush(1), 'bush2': lambda: bush(2), 'hedge1': lambda: hedge(1), 'hedge2': lambda: hedge(2),
         **{f'folk{k}': (lambda k=k: folk(k)) for k in range(5)}, 'sit0': lambda: folk(1, True), 'sit1': lambda: folk(2, True), 'ctable': ctable, 'chair': chair, 'sunshade': sunshade, 'awning': awning, 'planter': planter, 'lamp': lamp, 'bench': bench, 'loco': loco, 'wagon': wagon, 'railcar': railcar, 'gluebrush': gluebrush, 'well': well}
