"""Castle Siege: a knights' castle of painted wooden blocks with its village, tilt yard and siege camp. Foot at y = 0 unless noted; figures look along +X, buildings have their front towards +Z."""
from vh_lib import *
from garden import area, mix, lay, step, wob, sheet, join, paint
from gingerbread import col, facet, bx as _bx
from toybox import cap, chain, extr, top, shingles
from fouer import lit
from watchmaker import loft, slab, at
from watertable import two, cyl
from dino import M_, ell, h3
cos, sin = math.cos, math.sin
def bx(c, size, *a, **k): p = _bx(c, size, *a, **k); return lit(p, .85) if sorted(size)[1] > 2.4 else p
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 20 glowing, 26 stone, 35/36 smooth wood along X / upright)
MAT.update(any=((1, 1, 1), .6, 0, .1, 0), blk=((.90, .81, .64), .62, 0, .15, 35), blky=((.90, .81, .64), .62, 0, .15, 36), wood=((.54, .35, .19), .66, 0, .1, 35), woody=((.54, .35, .19), .66, 0, .1, 36), lac=((1, 1, 1), .36, 0, .45, 0), lacd=((1, 1, 1), .36, 0, .45, 1), dye=((1, 1, 1), .8, 0, 0, 1), cloth=((1, 1, 1), .85, 0, 0, 0), matt=((1, 1, 1), .92, 0, 0, 0),
           iron=((.17, .17, .185), .5, .45, 0, 0), steel=((.72, .76, .80), .28, .7, .1, 0), gold=((.93, .70, .24), .3, .6, .2, 0), dark=((.10, .085, .08), .9, 0, 0, 0), straw=((.88, .73, .33), .95, 0, 0, 0), wool=((.96, .94, .89), .98, 0, 0, 0), rock=((.56, .53, .48), .9, 0, 0, 26), wat=((.16, .46, .70), .07, 0, 1, 0), glass=((.40, .62, .78), .12, 0, .9, 0), rope=((.80, .69, .50), .9, 0, 0, 0), leafg=((1, 1, 1), .6, 0, .15, 0))
G0 = np.eye(3); STONE = [h3(v) for v in (0xe6d2a6, 0xdcc698, 0xefdcb4)]; RED, BLUE, YEL, WHT, BRN, SKIN = h3(0xd23a30), h3(0x2f62b8), h3(0xf2c230), h3(0xfaf5ea), h3(0x8a5a30), h3(0xf2c9a0); RG = np.random.default_rng(57)
def cb(c, size, mat, cl=None, r=.12, M=G0): p = rbox(c, size, r, mat, 1, M) if M is not G0 else rbox(c, size, r, mat, 1); return p if cl is None else col(p, cl)      # block with a bevelled edge
def eyes(x, y, z, r, c=(.03, .03, .035)): return [lit(col(ball((x, y, s * z), r, 'lac', 8, 5, (1, 1, .6)), c), 1) for s in (-1, 1)]


# ------------------------------------------------------------------ masonry out of blocks: fn(u, v, d) gives the point, d outwards
def block(fn, u0, u1, v0, v1, mat, c, e=.16, dep=.13, mid=0):
    us = [u0, u0 + e] + [u0 + e + (u1 - u0 - 2 * e) * (i + 1) / (mid + 1) for i in range(mid)] + [u1 - e, u1]; vs = [v0, v0 + e, v1 - e, v1]
    P = [[fn(u, v, -dep if i in (0, len(us) - 1) or j in (0, 3) else 0.) for i, u in enumerate(us)] for j, v in enumerate(vs)]; o = np.array(fn((u0 + u1) / 2, (v0 + v1) / 2, 1.)) - np.array(fn((u0 + u1) / 2, (v0 + v1) / 2, 0.))
    p = grid_part(P, mat, 25); t = p.V[p.F]; n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]).sum(0)
    if n @ o < 0: p = grid_part(P, mat, 25, True)
    return lit(col(p, np.array(c) * RG.uniform(.94, 1.04)), .55)
def courses(fn, u0, u1, h0, h1, nu, nv, mat, mid=0, closed=False, cs=STONE, e=.16, eu=None):
    out = []; du, dv = (u1 - u0) / nu, (h1 - h0) / nv
    for j in range(nv):
        off = .5 * (j % 2); ed = [u0 + (i + off) * du for i in range(nu + (0 if off and not closed else 1))]
        if off and not closed: ed = [u0] + ed + [u1]
        for a, b in zip(ed, ed[1:]):
            if eu is None: out.append(block(fn, a, b, h0 + j * dv, h0 + (j + 1) * dv, mat, cs[RG.integers(len(cs))], e, .13, mid))
            else: g = lambda u, v, d: fn(u, v, d); out.append(blocku(g, a, b, h0 + j * dv, h0 + (j + 1) * dv, mat, cs[RG.integers(len(cs))], eu, e, mid))
    return [join(out)]
def blocku(fn, u0, u1, v0, v1, mat, c, eu, e, mid):      # as block, with another edge width along u (angles)
    us = [u0, u0 + eu] + [u0 + eu + (u1 - u0 - 2 * eu) * (i + 1) / (mid + 1) for i in range(mid)] + [u1 - eu, u1]; vs = [v0, v0 + e, v1 - e, v1]
    P = [[fn(u, v, -.13 if i in (0, len(us) - 1) or j in (0, 3) else 0.) for i, u in enumerate(us)] for j, v in enumerate(vs)]; m = ((u0 + u1) / 2, (v0 + v1) / 2); o = np.array(fn(*m, 1.)) - np.array(fn(*m, 0.)); p = grid_part(P, mat, 25); t = p.V[p.F]
    if np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]).sum(0) @ o < 0: p = grid_part(P, mat, 25, True)
    return lit(col(p, np.array(c) * RG.uniform(.94, 1.04)), .55)
def slit(x, y, z, M=G0, t=(0, 0, 0), cross=True): return [lit(bx((x, y, z), (.5, 2.3, .16), 'dark', skip=('-z',)).moved(M, t), .9)] + ([lit(bx((x, y + .3, z), (1.4, .42, .15), 'dark', skip=('-z',)).moved(M, t), .9)] if cross else [])
def wall(L, slits=(), H=8., T=4.):      # along X, outside +Z; walk at y = 8, battlements on the outer edge
    nu = max(2, round(L / 5.6)); out = []
    for s in (1, -1): out += courses(lambda u, v, d: (u, v, s * (T / 2 + d)), -L / 2, L / 2, 0, H, nu, 3, 'blk')
    out += [lit(col(bx((0, H - .06, 0), (L, .12, T - .2), 'blk', skip=('-y', '-x', '+x')), STONE[0] * .93), .9)] + [lit(col(bx((s * (L / 2 - .02), H / 2 - .05, 0), (.04, H - .1, T - .3), 'blk', skip=('-y',)), STONE[1] * .9), .7) for s in (-1, 1)]
    n = max(1, round(L / 4.2)); w = L / n
    for i in range(n): out.append(lit(cb((-L / 2 + (i + .5) * w, H + .8, 1.42), (w * .52, 1.64, 1.1), 'blk', STONE[RG.integers(3)] * RG.uniform(.95, 1.04), .14), .7))
    out.append(lit(cb((0, H + .16, -1.75), (L - .4, .34, .42), 'blk', STONE[1] * .95, .1), .8))
    for x in slits: out += slit(x, 4.6, T / 2 + .05)
    return out
def drum(r, h, nv, nu=8):      # round tower body
    R = lambda v: r * (1.06 - .06 * v / h); return courses(lambda a, v, d: ((R(v) + d) * cos(a), v, (R(v) + d) * sin(a)), 0, TAU, 0, h, nu, nv, 'blky', mid=2, closed=True, eu=.16 / r)
def cone(y0, r, h, n=28, k=6):      # painted roof in the instance's colour with turned rings and a gilt ball
    P = [(y0 - .1, 0), (y0 - .1, r * .80), (y0, r * .98), (y0 + .22, r), (y0 + .42, r * .965)]
    for i in range(1, k): u = i / k; q = r * .965 * (1 - u) ** 1.08; y = y0 + .42 + (h - .42) * u; P += [(y - .10, q + .06), (y + .02, q - .05)]
    P += [(y0 + h - .1, .32), (y0 + h, .2), (y0 + h, 0)]; return [lit(lathe(P, 'lacd', n, 'y', angle=30), .7), ball((0, y0 + h + .22, 0), .42, 'gold', 12, 8)]
def tower(r, h, nv):      # round corner tower: drum, corbel ring, slits towards the front, cone roof
    out = drum(r, h - 1.4, nv); n = 14
    out.append(lit(col(lathe([(h - 1.5, r * .9), (h - 1.5, r * 1.02), (h - 1.1, r * 1.12), (h - .1, r * 1.12), (h, r * 1.07), (h, 0)], 'blky', 28, 'y', angle=30), STONE[2]), .7)); out += [lit(cb((r * 1.16 * cos(a), h - .75, r * 1.16 * sin(a)), (.5, .62, .95), 'blky', STONE[1], .08, rot('y', -a)), .8) for a in np.arange(n) / n * TAU]
    for a, y in ((0, 9.), (-.62, 6.5), (.62, 6.5), (PI, 9.), (PI / 2, 9.), (-PI / 2, 9.)): out += slit(0, 0, 0, rot('y', a), (r * 1.035 * sin(a), y - .2, r * 1.035 * cos(a)), False)
    return out + cone(h, r * 1.3, r * 1.7)
def sq(w, h, nu, nv, mats=('blk', 'blky')):      # square block tower, half width w
    out = []
    for i in range(4): M = rot('y', i * PI / 2); out.append(lit(courses(lambda u, v, d: (u, v, w + d), -w, w, 0, h, nu, nv, 'blky')[0].moved(M), .55))
    return out
def pyramid(y0, a, h, mat='lacd', c=None, k=5):      # four-sided roof, half width a, with laths
    out = []
    for i in range(4):
        rows = [[(u * a * (1 - v), y0 + h * v, a * (1 - v)) for u in np.linspace(-1, 1, 2)] for v in np.linspace(0, .985, 2)]; p = grid_part(rows, mat, 20); t = p.V[p.F[0]]; p = p if np.cross(t[1] - t[0], t[2] - t[0])[2] > 0 else grid_part(rows, mat, 20, True); out.append(lit(p.moved(rot('y', i * PI / 2)), .7))
        for j in range(k): v = j / k; b = a * (1 - v); out.append(lit(bx((0, 0, 0), (2 * b + .22, .24, .34), mat, rot('x', math.atan2(h, a) - PI / 2 + .1), ('-z',)).moved(rot('y', i * PI / 2), rot('y', i * PI / 2) @ np.array((0, y0 + h * v + .12, b))), .7))
    if c is not None: out = [col(p, c) for p in out]
    return out + [lit(col(bx((0, y0 - .1, 0), (2 * a + .1, .2, 2 * a + .1), mat), (1, 1, 1) if c is None else c), .6), ball((0, y0 + h + .1, 0), .40, 'gold', 12, 8)]
def gtower(h):      # gate tower, 6 x 6, pyramid roof in the instance's colour
    out = sq(3, h - 1.1, 2, 4 if h < 11.5 else 5); out.append(lit(cb((0, h - .55, 0), (6.7, 1.1, 6.7), 'blky', STONE[2], .16), .7))
    for i in range(4): out += slit(0, 0, 0, rot('y', i * PI / 2), rot('y', i * PI / 2) @ np.array((0, h * .52 if i else 3.0, 3.05)), False)
    return out + pyramid(h, 3.5, 4.2)
def keep():      # 13 x 13, 20 high, plate, corner turrets, red roof, door and banner on the front
    out = sq(6.5, 19.9, 3, 7); out += [lit(cb((0, 20.6, 0), (14.6, 1.5, 14.6), 'blk', STONE[0], .2), .7)] + [lit(cb((x, 19.45, z), (.6, .8, .7), 'blky', STONE[1], .1), .8) for x, z in [(x, s * 6.85) for x in np.linspace(-6, 6, 7) for s in (-1, 1)] + [(s * 6.85, x) for x in np.linspace(-6, 6, 7) for s in (-1, 1)]]
    for x in (-6.2, 6.2):
        for z in (-6.2, 6.2): out.append(lit(cb((x, 22.35, z), (2.2, 2.1, 2.2), 'blky', STONE[1], .16), .7))
    for i in (-2.2, 0, 2.2):
        for s in (-1, 1): out += [lit(cb((i * 1.35, 21.95, s * 6.75), (1.5, 1.3, .9), 'blk', STONE[2], .12), .7), lit(cb((s * 6.75, 21.95, i * 1.35), (.9, 1.3, 1.5), 'blk', STONE[2], .12), .7)]
    out += pyramid(21.3, 5.4, 7.2, 'lac', RED * .95, 6)
    arch = [(-1.3, .02), (1.3, .02), (1.3, 3.0)] + [(1.3 * cos(a), 3.0 + 1.3 * sin(a)) for a in np.linspace(.3, PI - .3, 7)] + [(-1.3, 3.0)]; big = [(x * 1.32, y * 1.10 if y > .1 else y) for x, y in arch]
    out += [lit(extr(big, 6.4, 6.72, 'blk', STONE[1] * .92), .8), lit(extr(arch, 6.5, 6.86, 'woody', (.44, .28, .16)), .8)] + [lit(bx((0, y, 6.9), (2.3, .22, .1), 'iron'), .9) for y in (1.1, 2.9)] + [ball((.8, 2.0, 6.95), .17, 'gold', 8, 5)]
    # banner with a gilt sun
    P = [[(x, 16.2 - 6.2 * v - (.75 * (1 - abs(x) / 1.5) if v == 1 else 0), 6.95 + .10 * sin(v * 7 + x)) for x in np.linspace(-1.5, 1.5, 7)] for v in np.linspace(0, 1, 8)]; out += two(P, 'cloth', BLUE) + [lit(tube([(-1.9, 16.3, 7.0), (1.9, 16.3, 7.0)], .12, 'gold', 8), .9), lit(col(disc(.85, .10, 'gold', 18, 'z', (0, 13.9, 7.10)), (.95, .74, .26)), 1)] + [lit(bx((0, 13.9, 7.10), (.26, 2.5, .08), 'gold', rot('z', i * PI / 4)).moved(G0), 1) for i in ()]
    out += [lit(extr([(.34 * cos(a) - .0, .34 * sin(a)) if False else ((1.35 if i % 2 == 0 else .8) * cos(a), (1.35 if i % 2 == 0 else .8) * sin(a)) for i, a in enumerate(np.arange(16) / 16 * TAU)], 0, .09, 'gold').moved(t=(0, 13.9, 7.02)), 1)]
    for i in range(4):
        M = rot('y', i * PI / 2)
        for x, y in ((-3.6, 15.5), (3.6, 15.5), (-3.6, 9.5), (3.6, 9.5)) + (((0, 15.5), (0, 9.5)) if i else ()): out += [lit(cb((x, y, 6.55), (1.7, 2.9, .3), 'blk', STONE[2], .1).moved(M), .8), lit(bx((x, y, 6.72), (1.1, 2.3, .1), 'dark', skip=('-z',)).moved(M), .9)]
    return out
def beam(L, y, port=False):      # lintel with battlements between two gate towers, along X, front +Z
    out = [lit(cb((x, y, 0), (L / 4 - .02, 2.0, 2.4), 'blk', STONE[i % 3], .15), .6) for i, x in enumerate((np.arange(4) + .5) / 4 * L - L / 2)]; n = round(L / 2.6)
    out += [lit(cb((-L / 2 + (i + .5) * L / n, y + 1.6, .6), (L / n * .55, 1.25, .9), 'blk', STONE[(i + 1) % 3], .12), .7) for i in range(n)]
    if port:      # portcullis drawn up, spikes at y = 6
        for x in np.linspace(-L / 2 + .9, L / 2 - .9, 9): out += [lit(bx((x, 8.35, 1.0), (.34, 2.9, .26), 'iron'), .7), lit(lathe([(0, 0), (.15, .30), (1.0, 0)], 'iron', 4, 'y', angle=20).moved(rot('x', PI), (x, 6.98, 1.0)), .8)]
        out += [lit(bx((0, q, 1.12), (L - .6, .30, .24), 'iron'), .7) for q in (7.3, 8.3, 9.3)]
        # painted banners on the towers' fronts
        for s, c in ((-1, RED), (1, BLUE)):
            P = [[(s * 12 + x, 10.1 - 5.0 * v - (1.1 * (1 - abs(x) / 1.15) if v == 1 else 0), 3.42 + .08 * sin(v * 6 + x)) for x in np.linspace(-1.15, 1.15, 5)] for v in np.linspace(0, 1, 7)]; out += two(P, 'cloth', c) + [lit(tube([(s * 12 - 1.5, 10.15, 3.45), (s * 12 + 1.5, 10.15, 3.45)], .11, 'gold', 7), .9), lit(disc(.72, .1, 'gold', 16, 'z', (s * 12, 8.3, 3.55)), 1), lit(cb((s * 12, 8.3, 3.62), (.26, .9, .08), 'lac', c, .03), 1), lit(cb((s * 12, 8.35, 3.63), (.8, .24, .08), 'lac', c, .03), 1)]
    return out
def pennon():      # pole 4 high with a swallow-tailed pennant in the instance's colour, foot at the origin
    P = [[(.16 + 2.7 * u, 3.7 - 1.5 * v + (.42 * (1 - abs(2 * v - 1)) * 0), .22 * sin(u * 5) * u) for u in (np.linspace(0, 1, 6) if v != .5 else np.linspace(0, .72, 6))] for v in (0, .5, 1)]
    return [tube([(0, -.6, 0), (0, 3.9, 0)], .12, 'iron', 6), ball((0, 4.0, 0), .2, 'gold', 8, 6)] + two(P, 'dye', (1, 1, 1))
def torch():      # stick with an iron basket on a bracket that runs to -X; the flame comes from the game at the origin
    return [lit(col(tube([(0, -2.0, 0), (0, -.45, 0)], [.13, .17], 'woody', 7), (.36, .24, .15)), .8), lit(lathe([(-.55, .14), (-.35, .34), (-.05, .46), (-.02, .38), (-.3, .2)], 'iron', 10, 'y'), .8), lit(tube([(0, -1.2, 0), (-.7, -1.2, 0)], .08, 'iron', 6), .8), lit(ring_((0, -1.2, 0), .2, .06), .8)]
def ring_(c, R, r, mat='iron', n=10, k=5, M=G0, sc=(1, 1)): return tube([tuple(np.array(c) + M @ np.array((R * cos(a) * sc[0], 0, R * sin(a) * sc[1]))) for a in np.arange(n) / n * TAU], r, mat, k, closed=True)


# ------------------------------------------------------------------ the drawbridge, in the board's axes; origin (0, 53): ramp from z = 4.5 (ground) up to z = -4.5 (y = 2.7)
def bridge():
    out = []; sl = math.atan2(2.7, 9.); n = 9; M = rot('x', sl); L = math.hypot(9, 2.7)
    for i in range(n): u = (i + .5) / n; out.append(lit(cb((0, 0, 0), (17, .34, L / n - .07), 'wood', np.array((.66, .45, .26)) * RG.uniform(.88, 1.1), .07, M).moved(t=(0, 2.7 * u - .15, 4.5 - 9 * u)), .7))
    for x in (-7.6, 0, 7.6): out.append(lit(col(bx((0, 0, 0), (.7, .7, L - .5), 'wood', M).moved(t=(x, .82, -.2)), (.40, .26, .15)), .5))
    for x in (-8.1, 8.1): out += [lit(cb((x, .98, -3.9), (.7, 1.95, .7), 'woody', (.42, .27, .16), .08), .6), lit(cb((x, .6, -1.4), (.6, 1.2, .6), 'woody', (.42, .27, .16), .08), .6)] + [lit(ball((x, 2.7 * u + .04, 4.5 - 9 * u), .13, 'iron', 6, 4, (1, .5, 1)), 1) for u in (np.arange(n) + .5) / n]
    out.append(lit(col(bx((0, 1.0, -4.0), (15.4, .5, .5), 'wood'), (.42, .27, .16)), .6))
    for x in (-9.2, 9.2):      # posts
        for z, h in ((5.5, 5.), (-4.5, 6.5)): out += [col(lathe([(0, .82), (.5, .82), (.62, .66), (h - .5, .62), (h - .35, .80), (h, .80), (h + .12, .6), (h + .2, 0)], 'woody', 14, 'y', (x, 0, z), 30), (.56, .37, .21)), lit(lathe([(h - 1.3, .60), (h - 1.3, .70), (h - .95, .70), (h - .95, .60)], 'iron', 14, 'y', (x, 0, z)), .8), ball((x, h + .3, z), .42, 'gold', 10, 7)]
    for s in (-1, 1):      # chains up to the gatehouse
        a, b = np.array((s * 8.6, 4.75, -4.3)), np.array((s * 8.9, 12.6, -17.0)); m = 22; d = b - a; d /= np.linalg.norm(d); side = np.array((1., 0, 0)); up = np.cross(d, side); pt = lambda u: a + (b - a) * u - np.array((0, 1.5 * u * (1 - u) * 2, 0))
        for i in range(m): c = pt((i + .5) / m); e = side if i % 2 else up; out.append(lit(tube([tuple(c + d * .50 * cos(q) + e * .24 * sin(q)) for q in np.arange(8) / 8 * TAU], .085, 'iron', 4, closed=True), .9))
    for i in range(3): out.append(lit(cb((0, .10, -17.2 + (i - 1) * 1.33), (17, .32, 1.27), 'wood', np.array((.66, .45, .26)) * (.94 + .06 * i), .07), .8))      # far half, flat on the castle bank
    return out


# ------------------------------------------------------------------ courtyard
def stall():      # market stall, 7 wide, awning striped in the instance's colour, counter with fruit crates
    out = [lit(cb((0, 1.15, 0), (6.9, 2.2, 3.3), 'wood', (.78, .58, .36), .1), .6), lit(cb((0, 2.35, .1), (7.2, .22, 3.8), 'wood', (.60, .41, .24), .08), .8)] + [lit(cb((x, 1.15, 1.72), (.2, 2.0, .12), 'woody', (.56, .38, .22), .04), .8) for x in np.linspace(-3.1, 3.1, 6)]
    for sx in (-3.3, 3.3):
        for sz, h in ((-1.6, 5.72), (1.75, 4.98)): out.append(lit(col(lathe([(0, .26), (h, .2)], 'woody', 8, 'y', (sx, 0, sz)), (.48, .32, .19)), .8))
    n = 7; Y = lambda v: 6.25 - 1.25 * v - .25 * sin(v * PI); Z = lambda v: -2.5 + 5.1 * v
    for i in range(n):
        x0, x1 = -4 + 8 * i / n, -4 + 8 * (i + 1) / n; w = np.linspace(0, 1, 4); P = [[(x0 + (x1 - x0) * u, Y(v) + .10 * sin(u * PI), Z(v)) for u in w] for v in np.linspace(0, 1, 5)] + [[(x0 + (x1 - x0) * u, Y(1) - .75 - .38 * sin(u * PI), Z(1) + .06) for u in w]]; out += two(P, 'dye' if i % 2 == 0 else 'cloth', (1, 1, 1) if i % 2 == 0 else WHT, (0, .04, 0), 30)
    for k, (x, c) in enumerate(((-2.4, RED), (0, h3(0xf59a23)), (2.4, h3(0x6fc04b)))):
        out += [lit(cb((x, 2.62, .55), (2.0, .4, 1.7), 'wood', (.70, .52, .32), .05, rot('x', .12)), .9)] + [lit(col(ball((x + (i - 1.5) * .46, 2.95 + .06 * ((i + j) % 2) - .06 * j, .1 + j * .48), .27, 'lac', 7, 5), c * RG.uniform(.9, 1.08)), 1) for i in range(4) for j in range(3)]
    return out
def well():
    out = courses(lambda a, v, d: ((2.7 + d) * cos(a), v, (2.7 + d) * sin(a)), 0, TAU, 0, 2.1, 7, 2, 'rock', mid=2, closed=True, cs=[h3(0xbdb3a0), h3(0xaaa08c), h3(0xcdc4b2)], eu=.06)
    out += [lit(col(lathe([(1.1, 2.0), (2.5, 2.0), (2.6, 2.15), (2.6, 2.75), (2.5, 2.9), (2.1, 2.9), (2.0, 2.6)][::1], 'rock', 24, 'y', angle=30), h3(0xd0c8b6)), .8), lit(disc(2.05, .1, 'wat', 20, 'y', (0, 1.75, 0)), .9)]
    for s in (-1, 1): out.append(lit(cb((s * 2.3, 4.2, 0), (.5, 3.6, .5), 'woody', (.48, .32, .19), .07), .8))
    out += [lit(col(lathe([(-2.6, .28), (2.6, .28)], 'wood', 9, 'x', (0, 4.6, 0)), (.55, .37, .22)), .9), lit(lathe([(-1.0, .42), (-.9, .5), (-.6, .42), (-.3, .5), (0, .42), (.3, .5), (.6, .42), (.9, .5), (1.0, .42)], 'rope', 10, 'x', (0, 4.6, 0)), .9), lit(tube([(0, 4.2, .45), (0, 3.15, .45)], .07, 'rope', 5), 1), lit(tube([(2.55, 4.6, 0), (3.15, 4.6, 0), (3.15, 3.9, 0), (3.7, 3.9, 0)], .09, 'iron', 6), .9)]
    out += [lit(col(lathe([(0, 0), (0, .45), (.95, .60), (.95, .5), (.3, .42), (.3, 0)], 'woody', 10, 'y', (0, 2.2, .45)), (.66, .46, .27)), .9)]
    for i in (0, 1): out += [lit(p.moved(rot('y', i * PI) @ rot('x', 0), (0, 0, 0)), .7) for p in [q.moved(rot('y', -PI / 2), (0, 7.8, 0)).moved(G0) for q in [r.moved(rot('z', -.72)) for r in shingles(3.5, 6.6, 5, 'lac', RED * .95)]]]
    return out + [lit(col(tube([(-3.4, 7.95, 0), (3.4, 7.95, 0)], .2, 'lac', 8), RED * .75), .9)] + [lit(cb((s * 2.3, 6.3, 0), (.3, .35, 3.6), 'wood', (.48, .32, .19), .05), .8) for s in (-1, 1)] + [lit(cb((s * 2.3, 6.95, 0), (.32, 1.6, .4), 'woody', (.48, .32, .19), .05), .8) for s in (-1, 1)]
def barrel():      # centre at the origin, 2.8 high
    n = 14; P = lambda y: 1.06 + .24 * math.sqrt(max(0, 1 - (y / 1.55) ** 2)); ys = [-1.4, -.95, -.35, .35, .95, 1.4]; out = [paint_staves(lathe([(-1.22, 0), (-1.22, .94), (-1.4, .98)] + [(y, P(y)) for y in ys] + [(1.4, .98), (1.22, .94), (1.22, 0)], 'woody', n, 'y', angle=30), n)]
    for y in (-1.05, -.55, .55, 1.05): out.append(lathe([(y - .13, P(y) - .03), (y - .13, P(y) + .06), (y + .13, P(y) + .06), (y + .13, P(y) - .03)], 'iron', n, 'y', angle=30))
    return out + [lit(col(ball((P(0) + .02, 0, 0), .17, 'wood', 7, 5, (.6, 1, 1)), (.36, .23, .13)), 1)]
def paint_staves(p, n):      # every stave with its own brown
    k = RG.uniform(.84, 1.12, n); c = p.V[p.F].mean(1); i = np.floor((np.arctan2(c[:, 2], c[:, 0]) / TAU % 1) * n).astype(int) % n; q = np.hypot(c[:, 0], c[:, 2]); C = np.array((.69, .47, .27)) * np.where(q < .9, .82, k[i])[:, None]; p.C = np.repeat(np.clip(C, 0, 1)[:, None], 3, 1); return p
def hay():      # bale 4 x 2.2 x 2.6, centre at y = 0, with straws and two cords
    f = Field((-2.3, 2.3), (-1.3, 1.3), (-1.6, 1.6), .13); d = f.box((0, 0, 0), (1.95, 1.05, 1.25), .3) + .09 * wob(f.X * .7, f.Y * 2.6, f.Z * 2.6, 1.3); d = smax(d, -(np.sqrt((np.abs(f.X) - .85) ** 2 + np.maximum(np.maximum(np.abs(f.Y) - .9, np.abs(f.Z) - 1.1), 0) ** 2 * 0 + np.maximum(0, -f.box((0, 0, 0), (1.95, 1.05, 1.25), .3) - .02) ** 2) - .10), .08)
    out = [solid(f, d, 'straw', 420, longest=1.5, hard=60).tint(lambda x, y, z: mix((.80, .63, .25), (.98, .84, .44), .5 + .5 * wob(x * .5, y * 4, z * 4, 1.5)))]
    for s in (-1, 1): out.append(lit(col(tube([(s * .85, 1.08 * y, 1.28 * z) for y, z in ((1, -.75), (1, .75), (.75, 1), (-.75, 1), (-1, .75), (-1, -.75), (-.75, -1), (.75, -1))], .06, 'rope', 5, closed=True), (.62, .30, .16)), 1))
    for i in range(26): p = np.array((RG.uniform(-1.9, 1.9), 1.02, RG.uniform(-1.2, 1.2))) if i % 2 else np.array((RG.uniform(-1.9, 1.9), RG.uniform(-.9, .9), 1.22 * (1 if i % 4 else -1))); d_ = RG.normal(size=3) * .32; out.append(lit(col(tube([tuple(p), tuple(p + d_ + np.array((0, .12, 0)))], .03, 'straw', 3), (.95, .82, .42)), 1))
    return out


# ------------------------------------------------------------------ horses, knights, people
def steed(c, mane, tris=1500, board=False):      # wooden horse, looks along +X, hooves at y = 0, back at 3.9, 7 long
    c = np.array(c); f = Field((-3.3, 4.9), (-.1, 6.7), (-1.5, 1.5), .115); m = M_(f); d = smin(ell(f, (-1.2, 3.1, 0), (1.55, 1.12, 1.0)), ell(f, (1.3, 3.15, 0), (1.45, 1.15, .95)), 1.0); d = smin(d, chain(f, [(1.7, 3.5, 0, .92), (2.75, 4.8, 0, .60), (3.05, 5.55, 0, .52)], .5), .6); d = smin(d, chain(f, [(3.0, 5.65, 0, .58), (4.05, 5.05, 0, .38), (4.35, 4.85, 0, .36)], .3), .3)
    for x, k in ((-1.7, -.12), (1.65, .06)): d = smin(d, chain(m, [(x, 2.6, .55, .55), (x + k, 1.4, .62, .30), (x, .45, .62, .27)], .3), .35); d = smin(d, smax(np.sqrt((m.X - x - .05) ** 2 + (m.Z - .62) ** 2) - .42 + .16 * f.Y, np.abs(f.Y - .25) - .25, .05), .06)
    d = smin(d, cap(m, (2.85, 6.0, .28), (2.8, 6.5, .34), .17, .05), .1); d = smax(d, -f.Y, .03); hoof = np.array(mane) * .8
    p = solid(f, d, 'lac', tris, sym=False, longest=1.4, hard=60).tint(lambda x, y, z: lay(lay(np.tile(c, (len(x), 1)), hoof, 1. * (y < .5)), c * .8 + np.array((.06, .02, .02)), step(4.0, 4.4, x) * (y < 5.4))); out = [p]
    for i in range(7): u = i / 6; out.append(lit(col(ball((2.72 - 1.35 * u - .1, 6.0 - 2.1 * u, 0), .40, 'lac', 8, 5, (.85, 1.0, .5)), np.array(mane) * (1 + .12 * (i % 2))), .9))
    out += [lit(col(tube([(-2.55, 3.65, 0), (-3.05, 3.5, 0), (-3.2, 2.7, .05), (-3.05, 1.7, 0), (-3.15, 1.2, 0)], [.16, .30, .34, .24, .05], 'lac', 9), mane), .9), lit(col(ball((3.35, 6.0, 0), .27, 'lac', 8, 5, (1.2, .7, .8)), mane), 1)]
    return out + eyes(3.42, 5.62, .44, .13) + [lit(col(ball((4.62, 4.92, s * .17), .06, 'lac', 5, 4), (.25, .12, .10)), 1) for s in (-1, 1)]
def bridle(c=(.28, .15, .09)): return [lit(col(tube([(3.98 + dx, 5.12 + .46 * cos(a), .43 * sin(a)) for a, dx in ((q, .22 * cos(q)) for q in np.arange(10) / 10 * TAU)], .06, 'any', 5, closed=True), c), 1)] + [lit(col(tube([(4.05, 5.0, s * .46), (3.1, 4.9, s * .72), (1.7, 4.75, s * .8), (.9, 5.1, s * .55)], .05, 'any', 5), c), 1) for s in (-1, 1)]
def knight(k):      # jousting knight on a wheeled board, 8 high; looks along +X, lance out in front
    c1, c2 = ((RED, YEL), (BLUE, WHT))[k]; out = [lit(cb((0, .8, 0), (6.6, .5, 2.7), 'wood', (.60, .41, .24), .12), .8)] + [p.moved(np.eye(3) * .93, (-.1, 1.05, 0)) for p in steed((.95, .92, .86), (.30, .20, .14) if k else (.55, .53, .50), 1400) + bridle()]
    for x in (-2.2, 2.2):
        for s in (-1, 1): out += [col(lathe([(-.2, 0), (-.2, .62), (-.12, .75), (.12, .75), (.2, .62), (.2, .5), (.12, .42), (.12, 0)], 'lac', 18, 'z', (x, .75, s * 1.6), 30), c1), lit(ball((x, .75, s * 1.75), .18, 'gold', 8, 5), 1)]
        out.append(lit(tube([(x, .75, -1.6), (x, .75, 1.6)], .14, 'iron', 6), .8))
    # caparison: cloth over the horse's rump and chest, chequered hem
    for a, b in ((-3.0, -.95), (.75, 2.35)):
        xs = np.linspace(a, b, 6)
        for s in (-1, 1):
            P = [[(x, 5.02 - 3.0 * v ** 1.15 - (.0 if v < 1 else .18 * abs(sin(i * PI / 2 + .1))), s * (1.12 * math.sqrt(min(1, v * 2.4 + .0)) + .06 + .12 * v + .07 * sin(i * 1.9) * v)) for i, x in enumerate(xs)] for v in np.linspace(0, 1, 8)]; q = two(P, 'cloth', c1, (0, .0, .035 * s), 60); out += [p.tint(lambda x, y, z: lay(np.tile(np.clip(c1, 0, 1), (len(x), 1)), c2, 1. * (y < 2.75) * (y > 2.4))) for p in q]
    # rider: turned body, arms, great helm with a plume, shield on the left, lance under the right arm
    out += [lit(cb((-.05, 5.0, 0), (1.7, .42, 1.3), 'any', (.36, .20, .12), .14), .9), lit(lathe([(4.9, .55), (5.1, .78), (5.9, .74), (6.6, .86), (6.95, .70), (7.1, .3), (7.1, 0)], 'steel', 16, 'y', (0, 0, 0), 40), .8), lit(paint(lathe([(5.05, .84), (5.2, .86), (5.9, .80), (6.5, .92), (6.72, .84)], 'cloth', 16, 'y', (0, 0, 0), 60), c1, [(lambda x, y, z: z, c2, .16), (lambda x, y, z: y - 5.95, c2, .16)]), .9)]
    for s in (-1, 1): out += [lit(tube([(.05, 5.1, s * .55), (.65, 4.6, s * 1.05), (.45, 3.4, s * 1.28)], [.36, .32, .24], 'steel', 8), .8), lit(col(ball((.7, 3.2, s * 1.28), .30, 'steel', 8, 5, (1.4, .8, .8)), (.6, .63, .67)), .9), lit(ball((0, 6.65, s * .92), .36, 'steel', 9, 6), .9)]
    out += [lit(tube([(0, 6.6, -.95), (.35, 5.9, -1.35), (1.0, 5.75, -1.25)], [.26, .24, .2], 'steel', 7), .9), lit(tube([(0, 6.6, .95), (.45, 5.9, 1.2), (.75, 5.7, 1.0)], [.26, .24, .2], 'steel', 7), .9)]
    out += [lit(lathe([(6.95, .50), (7.1, .66), (7.9, .70), (8.35, .58), (8.6, .32), (8.68, 0)], 'steel', 14, 'y', (.05, 0, 0), 35), .9), lit(bx((.72, 7.75, 0), (.14, .16, .95), 'dark'), 1), lit(cb((.74, 7.6, 0), (.10, 1.1, .16), 'gold', None, .03), 1)] + [lit(col(ball((.0 - .35 * i ** 1.1, 8.85 + .30 * sin(i * .9 + .5) - .05 * i * i * .35, 0), .36 - .04 * i, 'cloth', 7, 5), c1 if i % 2 == 0 else c2), 1) for i in range(5)]
    hs = [(0, 1.15), (.85, 1.05), (.92, .1), (.6, -.75), (0, -1.3), (-.6, -.75), (-.92, .1), (-.85, 1.05)][::-1]; sh = extr(hs, -.10, .10, 'lac'); sh = paint(sh, c1, [(lambda x, y, z: x, c2, .17), (lambda x, y, z: y - .2, c2, .17)]); out.append(lit(sh.moved(t=(.45, 5.75, 1.52)), .95))
    L = lathe([(-2.6, 0), (-2.6, .22), (-1.0, .24), (-.1, .22), (0, .62), (.35, .30), (.5, .24), (7.4, .13), (7.5, .26), (7.8, .26), (7.8, 0)], 'lac', 12, 'x', angle=30); a = lambda x, y, z: np.floor((x + np.arctan2(z, y) / TAU * 1.7) / .85) % 2; p = facet(L, lambda x, y, z: (c2 if a(x, y, z) else c1)); out.append(lit(p.moved(rot('z', .02), (1.3, 5.62, -1.45)), .9)); return out
def peg(k):      # peg doll, 3.3 high; body in the instance's colour. 0 bare head, 1 scarf, 2 felt hat, 3 sentry with spear and shield
    out = [lathe([(0, 0), (0, .74), (.1, .80), (.7, .70), (1.6, .55), (2.05, .50), (2.2, .30), (2.35, .26)], 'lacd', 9, 'y', angle=50), lit(col(ball((0, 2.7, 0), .60, 'lac', 10, 6), SKIN), .8), lit(col(lathe([(.95, .672), (1.0, .71), (1.14, .64)], 'any', 9, 'y'), (.36, .22, .13)), .9)] + [lit(col(ball((.54, 2.78, s * .2), .075, 'lac', 5, 3), (.03, .03, .035)), 1) for s in (-1, 1)] + [lit(col(ball((.58, 2.6, 0), .08, 'lac', 5, 4), SKIN * .92), 1)]
    for s in (-1, 1): out += [lit(tube([(0, 1.95, s * .46), (.12, 1.5, s * .74), (.42, 1.2, s * .60)], [.17, .16, .13], 'lacd', 5), .8), lit(col(ball((.5, 1.17, s * .56), .15, 'lac', 6, 4), SKIN), 1)]
    if k == 0: out.append(lit(col(ball((-.07, 2.80, 0), .63, 'any', 12, 6, (1, 1, 1.02), -.15, PI / 2), (.32, .19, .10)), .8))
    if k == 1: out += [lit(col(ball((-.09, 2.74, 0), .67, 'cloth', 12, 7, (.98, 1.02, 1.02), -.75, PI / 2), WHT), .8), lit(col(ball((-.55, 2.25, 0), .28, 'cloth', 7, 5, (.7, 1.3, 1)), WHT * .95), .9)]
    if k == 2: out += [lit(col(lathe([(3.02, 0), (3.02, .95), (3.09, .98), (3.13, .60), (3.55, .48), (3.72, .25), (3.74, 0)], 'cloth', 12, 'y', angle=40), (.42, .28, .15)), .9), lit(col(tube([(-.3, 3.22, .5), (-.75, 3.82, .75)], [.09, .02], 'cloth', 4), (.95, .92, .85)), 1)]
    if k == 3:
        out += [lit(lathe([(2.72, .66), (2.78, .84), (2.86, .84), (2.92, .65), (3.2, .50), (3.42, .16), (3.62, .06), (3.62, 0)], 'steel', 12, 'y', angle=40), .9), lit(col(tube([(.62, 0, .74), (.62, 3.7, .74)], .07, 'woody', 5), (.50, .34, .2)), .9), lit(lathe([(0, .07), (.15, .22), (.8, 0)], 'steel', 4, 'y', (.62, 3.65, .74), 20), 1), lit(disc(.58, .12, 'lacd', 14, 'z', (.28, 1.25, -.80)), .9), lit(ball((.28, 1.25, -.88), .15, 'gold', 7, 4), 1)]
    return out


# ------------------------------------------------------------------ tilt yard and siege camp
def rail():      # tilt barrier, 4 long along X, post in the middle, striped red and white
    p = facet(cb((0, 1.6, 0), (3.98, .42, .32), 'lac', None, .07), lambda x, y, z: RED); P = [lit(cb((x, 1.6, 0), (.98, .42, .32), 'lac', (RED, WHT)[i % 2], .05), .8) for i, x in enumerate((-1.5, -.5, .5, 1.5))]
    return P + [lit(col(lathe([(0, .30), (.1, .24), (1.9, .22), (2.0, .30), (2.2, .22), (2.25, 0)], 'woody', 9, 'y'), (.48, .32, .19)), .8), lit(cb((0, .75, 0), (3.98, .28, .2), 'wood', (.60, .42, .25), .05), .8)]
def tent(R=5., H=6.5, n=16):      # round tent, striped in the instance's colour, open towards +Z, scalloped edge, pole with a pennant
    out = []; yw = 2.6 * H / 6.5
    for i in range(n):
        a0, a1 = (i - .5) / n * TAU + PI / 2, (i + .5) / n * TAU + PI / 2; c = i % 2 == 0; m = 'dye' if c else 'cloth'; cc = (1, 1, 1) if c else WHT; pt = lambda r, a, y: (r * cos(a), y, r * sin(a)); A = np.linspace(a0, a1, 3)
        roof = [[pt(R * 1.06 * (1 - v) + .12, a, yw + (H - yw) * (v ** 1.0) - .5 * sin(v * PI) * .9) for a in A] for v in np.linspace(0, 1, 6)]; hem = [[pt(R * 1.06 + .12, a, yw) for a in A], [pt(R * 1.07 + .14, a, yw - .55 - .28 * (j == 1)) for j, a in enumerate(A)]]
        for P in (roof, hem): q = grid_part(P, m, 30); t = q.V[q.F]; o = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]).sum(0) @ np.array((cos((a0 + a1) / 2), .4, sin((a0 + a1) / 2))); out.append(lit(col(q if o > 0 else grid_part(P, m, 30, True), cc), .6))
        if i == 0:      # doorway: dark inside and turned-back flaps
            for s, a in ((-1, a0), (1, a1)): out += two([[pt(R, a, yw), pt(R * 1.06, a + s * .13, yw)], [pt(R * 1.01, a, yw * .45), pt(R * 1.12, a + s * .10, yw * .4)], [pt(R * 1.02, a, .02), pt(R * 1.10, a + s * .13, .02)]], m, cc, (0, 0, .03))
            P = [[pt(R * .93, a, y) for a in A] for y in (0, yw)]; q = grid_part(P, 'dark', 30); t = q.V[q.F]; out.append(lit(q if np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]).sum(0)[2] > 0 else grid_part(P, 'dark', 30, True), .9)); continue
        P = [[pt(R * (1.02 - .02 * v), a, yw * v) for a in A] for v in (0, 1)]; q = grid_part(P, m, 30); t = q.V[q.F]; o = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]).sum(0) @ np.array((cos(a0), 0, sin(a0))); out.append(lit(col(q if o > 0 else grid_part(P, m, 30, True), np.array(cc) * .94), .6))
    f = [[(.12 + 1.7 * u, H + 1.75 - 1.0 * v * (1 - .0) + (-.0), .14 * sin(u * 5) * u) for u in (np.linspace(0, 1, 5) if v != .5 else np.linspace(0, .7, 5))] for v in (0, .5, 1)]
    return out + [tube([(0, H - .3, 0), (0, H + 1.9, 0)], .11, 'woody', 6), ball((0, H + 1.95, 0), .2, 'gold', 8, 6)] + two(f, 'dye', (1, 1, 1)) + [lit(tube([(R * 1.05 * cos(a), yw * .95, R * 1.05 * sin(a)), (R * 1.32 * cos(a), .05, R * 1.32 * sin(a))], .035, 'rope', 4), 1) for a in np.arange(8) / 8 * TAU + .2 + PI / 8]
def target():      # straw butt with painted rings on a tripod, tilted back, two arrows in it
    M = rot('x', -.22); D = [(2.25, .32, 'straw', (.88, .73, .33)), (1.75, .36, 'any', WHT), (1.35, .39, 'any', h3(0x2f62b8)), (.95, .42, 'any', RED), (.5, .45, 'any', YEL)]; out = [lit(col(disc(r, 2 * h, m, 22, 'z', (0, 0, 0)), c).moved(M, (0, 3, 0)), .85) for r, h, m, c in D]
    out += [lit(tube([tuple(M @ np.array((2.2 * cos(a), 2.2 * sin(a), z)) + np.array((0, 3, 0))) for a in np.arange(22) / 22 * TAU], .16, 'rope', 6, closed=True), .9) for z in (-.2, .2)]
    out += [lit(col(tube([(x * .25, 4.9, -1.35), (x, 0, -.55 if x else -3.0)], .17, 'woody', 7), (.48, .32, .19)), .8) for x in (-1.5, 1.5, 0)] + [lit(cb((0, .95, -.35), (3.2, .26, .8), 'wood', (.55, .37, .22), .06), .8)]
    for x, y in ((.35, .5), (-.75, -.35)):
        a, b = np.array((x, y, .4)), np.array((x + .12, y + .25, 2.4)); g = lambda p: tuple(M @ p + np.array((0, 3, 0))); out.append(lit(col(tube([g(a), g(b)], .05, 'any', 5), (.80, .64, .42)), 1)); out += [lit(col(bx(tuple(b - np.array((0, 0, .3))), (.42 if i else .03, .03 if i else .42, .55), 'any'), RED).moved(M, (0, 3, 0)), 1) for i in (0, 1)]
    return out
def spoked(c, r, w, cl=(.36, .23, .14), n=6):      # cart wheel, axle along Z
    x, y, z = c; out = [lit(col(lathe([(-w / 2, r * .80), (-w / 2, r * .97), (-w / 2 + .06, r), (w / 2 - .06, r), (w / 2, r * .97), (w / 2, r * .80), (-w / 2, r * .80)], 'woody', 18, 'z', c, 30), cl), .8), lit(col(lathe([(-w * .8, 0), (-w * .8, r * .20), (-w * .5, r * .27), (w * .5, r * .27), (w * .8, r * .20), (w * .8, 0)], 'woody', 10, 'z', c, 40), np.array(cl) * 1.3), .9)]
    return out + [lit(col(bx((0, r * .53, 0), (.22, r * .66, w * .5), 'woody', skip=('+y', '-y')).moved(rot('z', i / n * TAU), c), np.array(cl) * 1.15), .9) for i in range(n)]
def frame():      # catapult frame; arm pivot at (.6, 6.6)
    W1, W2 = (.60, .40, .22), (.50, .33, .18); out = [lit(cb((0, 1.3, s * 2.4), (9.2, .9, .9), 'wood', W1, .1), .7) for s in (-1, 1)] + [lit(cb((x, 1.36, 0), (.9, .8, 3.9), 'wood', W2, .1), .7) for x in (-3.6, 3.6)]
    for x in (-2.9, 2.9):
        for s in (-1, 1): out += spoked((x, 1.3, s * 3.15), 1.3, .5)
    for s in (-1, 1):
        out += [lit(cb((.6, 4.5, s * 2.2), (.85, 5.6, .7), 'woody', W1, .1), .7), lit(cb((0, 0, 0), (.5, 5.2, .5), 'woody', W2, .08).moved(rot('z', -.62), (-1.35, 3.7, s * 2.25)), .8), lit(cb((0, 0, 0), (.5, 5.0, .5), 'woody', W2, .08).moved(rot('z', .55), (2.45, 3.7, s * 2.25)), .8), lit(cb((.6, 7.15, s * 2.2), (1.25, .5, .95), 'wood', W2, .1), .8), lit(lathe([(-.55, 0), (-.55, .42), (-.1, .5), (-.1, .3)] if s < 0 else [(.1, .3), (.1, .5), (.55, .42), (.55, 0)], 'iron', 12, 'z', (.6, 6.6, s * 2.2), 30), .9)]
    out += [lit(tube([(.6, 6.6, -2.2), (.6, 6.6, 2.2)], .3, 'iron', 9), .8), lit(col(lathe([(-1.9, .35), (1.9, .35)], 'wood', 9, 'z', (-3.0, 2.35, 0)), W2), .8), lit(lathe([(z, .42 + .07 * (i % 2)) for i, z in enumerate(np.linspace(-.9, .9, 11))], 'rope', 10, 'z', (-3.0, 2.35, 0)), .9)] + [lit(cb((-3.0, 2.2, s * 2.1), (.6, 1.2, .4), 'woody', W1, .06), .8) for s in (-1, 1)]
    return out + [lit(col(tube([(-3.0, 2.35, 2.35), (-3.0, 3.2, 2.5), (-3.0, 3.2, 2.95)], .11, 'any', 6), (.4, .26, .15)), 1)]
def arm():      # catapult arm along X, pivot at the origin; cup at (-7.4, .5), counterweight at (2.6, -.9)
    out = [lit(loft([[(x, y * h, z * .42) for y, z in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for x, h in ((-8.4, .22), (-7.0, .28), (-1, .42), (1.2, .46), (3.0, .40))], 'wood', 25), .8)]; out[0] = col(out[0], (.70, .48, .27))
    out += [lit(lathe([(-.1, 0), (-.05, .8), (.3, 1.25), (1.05, 1.5), (1.12, 1.4), (.95, 1.25), (.45, .95), (.25, .4), (.2, 0)], 'woody', 16, 'y', (-7.4, .22, 0), 40), .8)]; out[-1] = col(out[-1], (.45, .29, .17))
    out += [lit(lathe([(x - .25, .47), (x - .2, .62), (x + .2, .62), (x + .25, .47)], 'rope', 8, 'x', angle=30), 1) for x in (-5.6, -3.0, .9)] + [lit(lathe([(-.55, .5), (-.55, .62), (.55, .62), (.55, .5)], 'iron', 10, 'z'), .9)]
    return out + [lit(col(cb((2.6, -1.35, 0), (2.0, 1.9, 1.9), 'rock', None, .22), (.46, .45, .44)), .7), lit(bx((2.6, -1.35, 0), (2.06, .24, 1.96), 'iron'), .9), lit(bx((2.6, -1.35, 0), (.26, 1.96, 1.98), 'iron'), .9)]
def cball(): return [col(lathe([(-1.5, 0)] + [(1.5 * sin(a), 1.5 * cos(a)) for a in np.linspace(-1.35, -.12, 5)] + [(-.10, 1.43), (.10, 1.43)] + [(1.5 * sin(a), 1.5 * cos(a)) for a in np.linspace(.12, 1.35, 5)] + [(1.5, 0)], 'blky', 16, 'y', angle=50), (.80, .60, .37))]      # turned wooden ball
def firering():      # ring of stones and logs; the flame comes from the game
    out = [lit(facet(ball((1.75 * cos(a), .35, 1.75 * sin(a)), .62, 'rock', 7, 5, (1, .8, .85 + .2 * (i % 2))), lambda x, y, z: np.array((.55, .52, .47)) * (.85 + .3 * ((i * 7 % 5) / 5))), .8) for i, a in enumerate(np.arange(8) / 8 * TAU)]
    for i in range(4): a = i * PI / 2 + .3; out.append(lit(col(tube([(1.15 * cos(a), .15, 1.15 * sin(a)), (.1 * cos(a), 1.35, .1 * sin(a))], .22, 'woody', 7), (.30, .19, .12)), .8))
    return out + [lit(col(disc(1.3, .1, 'matt', 14, 'y', (0, .08, 0)), (.10, .085, .08)), .9)]
def shields():      # rack 6 long with three round shields
    out = [lit(col(tube([(-3.1, 2.6, 0), (3.1, 2.6, 0)], .16, 'wood', 8), (.48, .32, .19)), .9)] + [lit(col(tube([(x, 0, z), (x, 3.0, -z * .12)], .17, 'woody', 7), (.48, .32, .19)), .8) for x in (-2.8, 2.8) for z in (-.8, .8)]; M = rot('x', -.22)
    for x, c, c2 in ((-1.85, RED, YEL), (0, BLUE, WHT), (1.85, YEL, RED)):
        p = paint(lathe([(0, .98), (.12, .86), (.26, .5), (.32, 0)], 'lac', 18, 'z', angle=60), c, [(lambda x, y, z: x * y, c2)]); q = [p, lathe([(-.05, 1.05), (.10, 1.05), (.16, .98), (.10, .90)], 'steel', 18, 'z', angle=40), ball((0, 0, .30), .24, 'gold', 9, 6), disc(.96, .05, 'any', 18, 'z', (0, 0, -.02))]; out += [lit(k.moved(M, (x, 1.35, .42)), .95) for k in q]
    return out + [lit(tube([(.95 + 0, 0, .55), (1.0, 3.9, -.12)], .06, 'any', 5), 1) for _ in ()]


# ------------------------------------------------------------------ village and countryside
def house():      # 8 x 6, eaves at 5, ridge along X at 8.9; front +Z; roof in the instance's colour
    W, D, H, R = 8., 6., 5., 8.7; pl, tb = h3(0xf4ead0), (.46, .30, .18); g = [(-D / 2, .5), (D / 2, .5), (D / 2, H), (0, R), (-D / 2, H)]; out = [lit(col(extr([(z, y) for z, y in g], -W / 2, W / 2, 'any').moved(rot('y', PI / 2)), pl), .55), lit(cb((0, .3, 0), (W + .3, .6, D + .3), 'rock', (.62, .58, .52), .1), .7)]
    T = lambda c, s, a=0., ax='z': lit(col(bx((0, 0, 0), s, 'any', rot(ax, a)).moved(t=c), tb), .75)
    for s in (-1, 1):
        z = s * (D / 2 + .03); out += [T((0, H - .1, z), (W + .1, .36, .16)), T((0, .78, z), (W + .1, .32, .16)), T((0, 2.95, z), (W, .22, .14))] + [T((x, 2.75, z), (.36, 4.2, .16)) for x in (-W / 2 + .12, -.35, W / 2 - .12)] + [T((s * 3.0 - 0, 1.9, z), (.22, 2.4, .13), s * .5)]
        x = s * (W / 2 + .03); out += [T((x, H - .1, 0), (.16, .36, D + .1)), T((x, .78, 0), (.16, .32, D + .1)), T((x, 4.6, 0), (.16, 7.6, .32)), T((x, 2.8, -1.45), (.14, 3.9, .22), .32, 'x'), T((x, 2.8, 1.45), (.14, 3.9, .22), -.32, 'x')]
        th = math.atan2(R - H, D / 2); L = math.hypot(R - H, D / 2) + .75; out += [lit(p.moved(rot('y', -s * PI / 2) @ rot('z', -th), (0, R + .14, 0)), .6) for p in shingles(L, W + 1.2, 5, 'lacd', (1, 1, 1))]
    out.append(lit(tube([(-W / 2 - .65, R + .32, 0), (W / 2 + .65, R + .32, 0)], .24, 'lacd', 8), .8)); z = D / 2
    out += [lit(cb((-1.6, 1.95, z + .10), (1.8, 2.9, .22), 'woody', (.38, .24, .14), .06), .9), lit(cb((-1.6, 1.88, z + .20), (1.4, 2.6, .16), 'woody', (.56, .37, .21), .05), .95), lit(ball((-1.1, 1.8, z + .32), .11, 'gold', 6, 4), 1), lit(cb((-1.6, .45, z + .55), (2.2, .35, .9), 'rock', (.68, .64, .58), .08), .8)]
    for c, M, t in (((1.8, 3.3), G0, (0, 0, 0)), ((-1.6, 3.4), rot('y', PI), (0, 0, 0)), ((1.8, 3.4), rot('y', PI), (0, 0, 0))):
        x, y = c; w = [cb((x, y, z + .10), (1.75, 1.6, .2), 'any', (.96, .94, .88), .05), cb((x, y, z + .17), (1.4, 1.25, .12), 'glass', None, .03), cb((x, y, z + .22), (.13, 1.3, .1), 'any', (.96, .94, .88), .02), cb((x, y, z + .22), (1.45, .13, .1), 'any', (.96, .94, .88), .02), cb((x, y - .95, z + .36), (1.7, .36, .5), 'any', tb, .05)] + [col(ball((x + d, y - .68, z + .4), .24, 'leafg', 6, 4), (.32, .58, .22)) for d in (-.55, 0, .55)] + [col(ball((x + d, y - .5, z + .48), .13, 'lac', 5, 4), RED * 1.05 if i % 2 else YEL) for i, d in enumerate((-.7, -.3, .15, .55))]
        w += [cb((x + s * 1.22, y, z + .11), (.62, 1.6, .14), 'lacd', None, .04) for s in (-1, 1)]; out += [lit(p.moved(M, t), .95) for p in w]
    return out + [lit(cb((2.4, 8.4, -1), (1.3, 3.2, 1.3), 'any', (.72, .42, .30), .06), .7), lit(cb((2.4, 10.0, -1), (1.6, .35, 1.6), 'any', (.62, .35, .25), .06), .8), lit(col(lathe([(0, .36), (.6, .28), (.6, .18), (.3, 0)], 'any', 9, 'y', (2.4, 10.15, -1)), (.80, .48, .32)), .9)]
def pine(k):      # turned toy tree on a disc; 8.3 high
    g = ((h3(0x3f9a4a), h3(0x55b05a), h3(0x6fc26a)), (h3(0x2f8a4c), h3(0x3fa05a), h3(0x58b468)))[k]; out = [col(lathe([(0, 1.15), (.1, 1.22), (.32, 1.22), (.42, 1.1), (.42, .5), (2.5, .38)], 'blky', 12, 'y', angle=40), (.66, .46, .27))]
    for (y, r, h), c in zip(((2.2, 2.55, 3.0), (4.1, 2.05, 2.6), (5.9, 1.45, 2.4)) if k == 0 else ((2.0, 2.3, 3.4), (4.5, 1.75, 3.8)), g): out.append(lit(col(lathe([(y + .15, 0), (y, r * .55), (y + .02, r * .93), (y + .28, r), (y + .55, r * .86), (y + h * .6, r * .42), (y + h, .06)], 'lac', 14, 'y', angle=50), c, lambda x, yy, z: .86 + .18 * np.clip((yy - y) / h, 0, 1)), .7))
    return out
def bushy():      # round toy tree: lathe-turned trunk, lumpy crown
    f = Field((-3.0, 3.0), (1.4, 7.6), (-3.0, 3.0), .2); d = f.ball((0, 4.6, 0), 2.2)
    for i in range(7): a = i / 7 * TAU; d = smin(d, f.ball((1.35 * cos(a), 4.3 + 1.1 * sin(i * 2.3), 1.35 * sin(a)), 1.15), .25)
    return [col(lathe([(0, 1.15), (.1, 1.22), (.32, 1.22), (.42, 1.1), (.42, .5), (2.9, .38)], 'blky', 12, 'y', angle=40), (.66, .46, .27)), lit(solid(f, d, 'leafg', 300, sym=False, longest=2.5, hard=70).tint(lambda x, y, z: mix((.25, .50, .18), (.55, .76, .32), (y - 2.4) / 4.4)), .7)]
def apple():      # apple tree, 6 high
    f = Field((-2.8, 2.8), (1.4, 6.2), (-2.8, 2.8), .17); d = ell(f, (0, 3.85, 0), (2.0, 1.65, 2.0))
    for i in range(8): a = i / 8 * TAU + .2; d = smin(d, f.ball((1.35 * cos(a), 3.7 + .75 * sin(i * 2.1), 1.35 * sin(a)), .95), .22)
    p = solid(f, d, 'leafg', 340, sym=False, longest=2.2, hard=70).tint(lambda x, y, z: mix((.22, .46, .16), (.50, .74, .30), (y - 2.0) / 3.6)); out = [col(tube([(0, 0, 0), (.08, .9, .04), (0, 1.7, 0), (0, 2.8, 0)], [.52, .36, .32, .28], 'woody', 8), (.45, .30, .18)), lit(p, .7)]
    V = p.V; n = V - np.array((0, 3.7, 0)); u = n / np.linalg.norm(n, axis=1)[:, None]
    for i in range(10): a, e = i * 2.4, -.35 + 1.25 * ((i * 3) % 10) / 10; q = np.array((cos(a) * cos(e), sin(e), sin(a) * cos(e))); v = V[np.argmax(u @ q)]; out.append(lit(col(ball(tuple(v + .10 * q), .30, 'lac', 6, 4), (.86, .17, .13)), 1))
    return out
def mill():      # windmill body, sail axle at (0, 12, 4 to 5.2)
    out = []; R = lambda v: 4.4 - 1.2 * v / 13; out += courses(lambda a, v, d: ((R(v) + d) * cos(a), v, (R(v) + d) * sin(a)), 0, TAU, 0, 2.2, 9, 2, 'rock', mid=1, closed=True, cs=[h3(0xb0a694), h3(0x9c9280), h3(0xc2b9a6)], eu=.045)
    out += [lit(col(lathe([(2.2, R(2.2) + .02), (12.6, R(12.6)), (12.6, 0)], 'any', 24, 'y', angle=30), h3(0xf6ecd2)), .6)] + [lit(col(lathe([(y - .16, R(y) - .05), (y - .16, R(y) + .13), (y + .16, R(y) + .13), (y + .16, R(y) - .05)], 'any', 24, 'y', angle=30), (.46, .30, .18)), .8) for y in (2.4, 5.7, 9.2, 12.4)]
    out += [lit(p, .7) for p in [lathe([(12.55, 0), (12.55, 3.4), (12.65, 4.05), (12.85, 4.05)] + [q for i in range(1, 6) for q in ((12.85 + 3.6 * i / 6 - .1, 4.0 * (1 - i / 6) ** .85 + .06), (12.85 + 3.6 * i / 6 + .02, 4.0 * (1 - i / 6) ** .85 - .06))] + [(16.6, .3), (16.7, 0)], 'lac', 24, 'y', angle=30)]]; out[-1] = col(out[-1], RED * .95); out.append(ball((0, 16.8, 0), .42, 'gold', 10, 7))
    out += [lit(col(lathe([(2.6, .42), (5.35, .42), (5.5, .3), (5.5, 0)], 'wood', 10, 'z', (0, 12, 0), 30), (.36, .23, .14)), .9), lit(cb((0, 1.65, 4.32), (2.3, 3.3, .5), 'woody', (.38, .24, .14), .08), .8), lit(cb((0, 1.55, 4.52), (1.7, 2.9, .3), 'woody', (.58, .39, .22), .06), .9), lit(ball((.55, 1.5, 4.72), .13, 'gold', 7, 5), 1)]
    for a, y in ((0, 7.4), (1.9, 6.9), (-1.9, 7.8), (PI, 7.0), (.95, 10.8), (-.95, 10.8)): w = [cb((0, 0, .02), (1.35, 1.6, .24), 'any', (.46, .30, .18), .05), cb((0, 0, .12), (1.0, 1.25, .14), 'glass', None, .03), cb((0, 0, .17), (.12, 1.3, .1), 'any', (.96, .94, .88), .02), cb((0, 0, .17), (1.05, .12, .1), 'any', (.96, .94, .88), .02)]; out += [lit(p.moved(rot('x', -.09), (0, 0, 0)).moved(rot('y', a), (R(y) * sin(a), y, R(y) * cos(a))), .95) for p in w]
    return out
def sails():      # four sails in the X-Y plane, hub at the origin, radius 9.2
    out = [lit(lathe([(-.45, 0), (-.45, .75), (.2, .85), (.55, .6), (.75, .25), (.8, 0)], 'gold', 14, 'z', angle=40), .9)]
    for i in range(4):
        M = rot('z', -i * PI / 2); q = [lit(cb((0, 4.8, 0), (.42, 8.9, .26), 'woody', (.46, .30, .18), .06), .8), lit(cb((2.35, 5.4, .02), (.2, 7.2, .16), 'woody', (.55, .37, .22), .04), .9)] + [lit(bx((1.2, y, .02), (2.4, .18, .14), 'any', skip=('-x', '+x')), .9) for y in np.linspace(1.85, 8.95, 7)]; q[2:] = [col(p, (.55, .37, .22)) for p in q[2:]]
        P = [[(.22 + 2.05 * u, 1.9 + 6.95 * v, .16 + .30 * sin(u * PI) * sin(v * PI)) for u in np.linspace(0, 1, 5)] for v in np.linspace(0, 1, 6)]; q += [p.tint(lambda x, y, z: lay(np.tile(WHT, (len(x), 1)), RED, 1. * (y > 7.4))) for p in two(P, 'cloth', WHT, (0, 0, .03), 60)]; out += [lit(p.moved(M), p.lit) for p in q]
    return out
def wheat():      # bunch of stalks in a row, 2 long along X, 1.7 high, two-sided leaves
    out = []
    for i in range(5):
        x, z = -.8 + .4 * i + RG.uniform(-.1, .1), RG.uniform(-.25, .25); h = RG.uniform(1.25, 1.7); a = RG.uniform(0, PI); u = np.array((cos(a), 0, sin(a))); t = np.array((RG.uniform(-.18, .18), 0, RG.uniform(-.18, .18))); b = np.array((x, 0, z)); P = lambda k, y, s: tuple(b + u * s * k + t * y / h + np.array((0, y, 0)))
        out.append(sheet([[P(.03, .2, -1), P(.03, .2, 1)], [P(.035, h * .62, -1), P(.035, h * .62, 1)], [P(.15, h * .74, -1), P(.15, h * .74, 1)], [P(.03, h, -1), P(.03, h, 1)]], 'straw', [(.70, .62, .25)] * 2 + [(.86, .70, .28)] * 2 + [(.96, .80, .36)] * 2 + [(1., .88, .50)] * 2, (0, 0, 1)))
    return out
def bloom():      # flower with five petals in the instance's colour, .8 across
    out = [lit(col(ball((0, .42, 0), .15, 'lac', 5, 3, (1, .7, 1)), YEL), 1)]
    for i in range(5): a = i / 5 * TAU; out.append(lit(ball((.27 * cos(a), .36, .27 * sin(a)), .21, 'lacd', 5, 3, (1, .45, 1)), .9))
    return out + [lit(col(tube([(0, -.2, 0), (0, .35, 0)], .05, 'leafg', 4), (.30, .55, .2)), .8)]
def pebble(): f = Field((-.6, .6), (-.2, .6), (-.6, .6), .1); return [solid(f, np.maximum(ell(f, (0, .08, 0), (.48, .34, .40)) + .04 * wob(f.X * 5, f.Y * 5, f.Z * 5), -.05 - f.Y), 'dye', 44, sym=False, longest=1)]
def kerb(): q = lambda x, k: [(x, y * k, z * k) for y, z in ((-.45, -.45), (-.45, .45), (.32, .45), (.45, .32), (.45, -.32), (.32, -.45))]; return [lit(loft([q(-.85, .82), q(-.74, 1), q(.74, 1), q(.85, .82)], 'dyw', 20), .5)]
MAT.update(dyw=((1, 1, 1), .6, 0, .15, 1))
def lily(k):
    p = [(1.05 * cos(a), 1.05 * sin(a)) for a in np.linspace(.22, TAU - .22, 14)] + [(.12, 0)]; out = [lit(col(slab(p, -.02, .07, 'leafg', .05), (.25, .56, .28)), .9)]
    if k:
        for r, n, e, c in ((.42, 7, .5, (.96, .58, .72)), (.26, 5, 1.0, (1., .78, .86))): out += [lit(col(ball((0, 0, 0), .24, 'lac', 6, 4, (1, .35, .6)).moved(rot('y', i / n * TAU) @ rot('z', e), (r * cos(i / n * TAU) - .3, .22 + .1 * e, -r * sin(i / n * TAU) + .1)), c), 1) for i in range(n)]
        out.append(lit(col(ball((-.3, .34, .1), .15, 'lac', 6, 4), YEL), 1))
    return out
def swan():      # looks along +X, water at y = 0, 4 long
    f = Field((-2.6, 2.7), (-.4, 3.5), (-1.3, 1.3), .1); m = M_(f); d = ell(f, (-.1, .55, 0), (1.75, .78, 1.0)); d = smin(d, cap(f, (-1.3, .8, 0), (-2.2, 1.25, 0), .45, .12), .4); d = smin(d, ell(m, (-.35, .95, .62), (1.25, .55, .36)), .1); d = smin(d, chain(f, [(1.15, .8, 0, .48), (1.65, 1.5, 0, .27), (1.45, 2.3, 0, .23), (1.62, 2.85, 0, .27), (1.95, 2.85, 0, .24)], .25), .25); d = np.maximum(d, -.3 - f.Y)
    out = [solid(f, d, 'lac', 900, sym=False, longest=1.2, hard=60).tint(lambda x, y, z: np.tile((.97, .965, .95), (len(x), 1)))]; return out + [lit(col(lathe([(0, .17), (.25, .14), (.5, .02)], 'lac', 7, 'x', (2.12, 2.80, 0)), (.97, .55, .12)), 1), lit(col(ball((2.12, 2.92, 0), .13, 'lac', 6, 4), (.05, .05, .05)), 1)] + eyes(1.95, 2.96, .2, .055)
def pig():      # looks along +X, 4.4 long
    f = Field((-2.1, 2.9), (-.1, 2.9), (-1.3, 1.3), .09); m = M_(f); d = ell(f, (0, 1.45, 0), (1.75, 1.08, 1.05)); d = smin(d, ell(f, (1.75, 1.75, 0), (.80, .72, .70)), .3); d = smin(d, smax(f.cyl_x(1.62, 0, .34), np.abs(f.X - 2.55) - .16, .06), .1)
    for x in (-.95, .95): d = smin(d, cap(m, (x, .9, .55), (x, .22, .58), .32, .26), .15)
    d = smin(d, cap(m, (1.6, 2.3, .42), (1.95, 2.55, .62), .20, .06), .08); d = np.maximum(d, -f.Y); pk = np.array((.95, .66, .62))
    out = [solid(f, d, 'lac', 900, sym=False, longest=1.2, hard=60).tint(lambda x, y, z: lay(lay(np.tile(pk, (len(x), 1)), (.45, .31, .20), .85 * step(.1, .4, wob(x, y * 1.5, z, 1.7) - (y - .7) * .9)), pk * .84, 1. * (x > 2.62)))]
    return out + [lit(col(ball((2.72, 1.66, s * .13), .07, 'lac', 5, 4), (.45, .2, .2)), 1) for s in (-1, 1)] + eyes(2.32, 2.02, .40, .09) + [lit(col(tube([(-1.7, 1.75, 0)] + [(-1.85 - .09 * i, 1.85 + .16 * sin(i * 1.5), .16 * cos(i * 1.5)) for i in range(6)], .07, 'lac', 5), pk * .9), .95)]
def sheep():      # looks along +X, 3 long
    f = Field((-1.8, 1.6), (.3, 2.6), (-1.3, 1.3), .1); d = ell(f, (-.1, 1.4, 0), (1.35, .85, .95))
    for i in range(18): a, e = i * 2.4, -1 + 2 * (i + .5) / 18; q = math.sqrt(1 - e * e); d = smin(d, f.ball((-.1 + 1.3 * q * cos(a), 1.4 + .8 * e, .9 * q * sin(a)), .30), .08)
    out = [solid(f, d, 'wool', 480, sym=False, longest=1.2, hard=70)]; bk = (.10, .09, .09)
    out += [lit(col(ball((1.42, 1.75, 0), .44, 'lac', 10, 7, (1.25, .95, .8)), bk), .9)] + [lit(col(ball((1.2, 1.95, s * .45), .17, 'lac', 6, 4, (.7, .5, 1.5)), bk), 1) for s in (-1, 1)] + [lit(col(ball((1.68, 1.9, s * .27), .09, 'lac', 6, 4), WHT), 1) for s in (-1, 1)] + [lit(col(ball((1.745, 1.9, s * .29), .045, 'lac', 5, 3), bk), 1) for s in (-1, 1)] + [lit(ball((1.12, 2.12, 0), .33, 'wool', 8, 5), .9)]
    return out + [lit(col(tube([(x, 0, s * .42), (x, .95, s * .42)], .15, 'lac', 6), bk), .8) for x in (-.75, .6) for s in (-1, 1)]
def fold():      # round fence, radius 10, 16 posts
    out = [col(lathe([(0, .30), (1.95, .26), (2.15, .12), (2.2, 0)], 'woody', 8, 'y', (10 * cos(i * .3927), 0, 10 * sin(i * .3927)), 40), np.array((.54, .36, .20)) * (1 + .1 * (i % 3 - 1))) for i in range(16)]
    for i in range(16):
        a, b = i * .3927, (i + 1) * .3927
        for y in (.75, 1.5): m = (a + b) / 2; out.append(lit(col(bx((0, 0, 0), (.16, .34, 3.9), 'any', rot('x', .03 * (-1) ** i)).moved(rot('y', -m), (10.02 * cos(m), y, 10.02 * sin(m))), np.array((.64, .45, .26)) * (1 + .08 * ((i * 3) % 4 - 1.5) / 1.5)), .8))
    return out
def scarecrow():
    st = (.90, .75, .36); out = [lit(col(tube([(0, 0, 0), (0, 5, 0)], .18, 'woody', 7), (.48, .32, .19)), .8), lit(col(tube([(-2.2, 3.65, 0), (2.2, 3.65, 0)], .15, 'wood', 7), (.48, .32, .19)), .8), lit(col(lathe([(1.9, .95), (2.1, .98), (3.1, .72), (3.9, .62), (4.1, .3)], 'cloth', 12, 'y', angle=60).moved(np.diag((1., 1., .7))), (.76, .26, .20)), .8)]
    for s in (-1, 1): out += [lit(col(tube([(s * .4, 3.72, 0), (s * 1.2, 3.68, 0), (s * 1.85, 3.6, 0)], [.42, .36, .40], 'cloth', 9), (.76, .26, .20)), .9)] + [lit(col(tube([(s * 1.8, 3.62, 0), (s * (2.35 + .05 * i), 3.62 + .22 * sin(i * 1.7), .22 * cos(i * 1.7))], [.08, .02], 'straw', 4), st), 1) for i in range(6)]
    out += [lit(cb((.35, 2.7, .60), (.6, .55, .08), 'cloth', (.30, .42, .66), .03), 1), lit(col(ball((0, 4.75, 0), .72, 'cloth', 12, 8), (.90, .78, .52)), .85), lit(col(lathe([(5.2, 0), (5.2, 1.25), (5.28, 1.28), (5.36, .72), (5.95, .55), (6.35, .15), (6.4, 0)], 'cloth', 14, 'y', angle=40).moved(rot('z', .12), (.6, 0, 0)), (.38, .25, .14)), .9)] + [lit(col(ball((s * .25, 4.88, .62), .09, 'lac', 6, 4), (.05, .05, .05)), 1) for s in (-1, 1)] + [lit(col(tube([(-.28, 4.55, .66), (0, 4.45, .70), (.28, 4.55, .66)], .045, 'lac', 4), (.30, .12, .08)), 1)]
    return out + [lit(col(tube([(.65 * cos(a), 2.05, .45 * sin(a)), (.85 * cos(a), 1.35, .6 * sin(a))], [.12, .03], 'straw', 4), st), 1) for a in np.arange(9) / 9 * TAU]


# ------------------------------------------------------------------ dragon on its rock; wings hinged by the game at (0, 9, 0), +Z left and -Z right
G1, G2, GB = h3(0x4aa24c), h3(0x27713a), h3(0xe9dc8c)
def dragon():
    f = Field((-9.6, 9.4), (-.2, 6.4), (-7.6, 7.6), .3); d = ell(f, (0, 1.4, 0), (8.6, 3.3, 6.4)) + .45 * wob(f.X, f.Y, f.Z, .75) + .18 * wob(f.X, f.Y, f.Z, 2.0); d = smax(d, f.Y - 4.55, .5); d = np.maximum(d, -f.Y); out = [solid(f, d, 'rock', 620, sym=False, longest=3.5, hard=28).tint(lambda x, y, z: lay(np.tile((.58, .55, .49), (len(x), 1)), (.36, .52, .24), .8 * step(3.4, 4.3, y + .5 * wob(x, y, z, 1.6))))]
    f = Field((-9.6, 9.0), (3.9, 12.9), (-3.6, 3.6), .15); m = M_(f); d = smin(ell(f, (-.4, 7.0, 0), (3.6, 2.1, 2.0)), ell(f, (1.9, 7.3, 0), (2.0, 1.9, 1.7)), .8); d = smin(d, chain(f, [(-3.0, 6.7, 0, 1.45), (-5.6, 5.6, .5, .85), (-7.6, 5.2, 1.6, .50), (-8.6, 5.7, 2.5, .18)], .7), .8); d = smin(d, chain(f, [(2.6, 8.2, 0, 1.25), (4.1, 9.9, 0, .82), (4.9, 11.0, 0, .75)], .7), .7)
    hd = smin(ell(f, (5.5, 11.2, 0), (1.25, .98, .95)), f.box((7.0, 10.75, 0), (1.35, .48, .62), .35), .5); hd = smin(hd, m_ball_(m, (8.0, 11.2, .36), .26), .15); hd = smax(hd, -f.box((7.6, 10.55, 0), (1.3, .06, 2), .02, -.06), .06); d = smin(d, hd, .4)
    LH, LF = [(-1.9, 6.4, 1.5, 1.25), (-1.0, 5.4, 2.0, .72), (-1.5, 4.75, 2.1, .55)], [(2.2, 6.6, 1.3, .85), (2.6, 5.5, 1.75, .50), (2.6, 4.8, 1.85, .42)]
    for P in (LH, LF): d = smin(d, chain(m, P, .35), .35); x, y, z, q = P[-1]; d = smin(d, smin(cap(m, (x, 4.68, z), (x + 1.25, 4.6, z - .25), q * .9, .27), cap(m, (x, 4.68, z), (x + 1.2, 4.6, z + .35), q * .9, .27), .1), .2)
    d = np.maximum(d, 4.25 - f.Y); bel = lambda x: np.interp(x, [-8, -3, 0, 2.5, 4, 5, 7], [4.9, 5.7, 5.9, 7.0, 9.0, 10.1, 10.45])
    out.append(solid(f, d, 'lac', 2600, sym=False, longest=1.7, hard=60).tint(lambda x, y, z: lay(lay(mix(G1 * .93, G1 * 1.1, .5 + .5 * wob(x, y, z, .8)), G2, .75 * step(.25, .5, wob(x, y, z, 1.7)) * step(0, 1, y - bel(x) - .8)), GB, .95 * step(.1, -.35, y - bel(x) + .9 * (np.abs(z) > 1.25)))))
    sp = [(-7.0, 5.65, 1.2, .55), (-5.6, 6.35, .5, .75), (-4.1, 7.35, .1, .95), (-2.5, 8.6, 0, 1.15), (-.8, 9.0, 0, 1.25), (.9, 9.1, 0, 1.2), (2.3, 9.35, 0, 1.05), (3.2, 10.25, 0, .9), (4.0, 11.3, 0, .8)]
    for x, y, z, h in sp: out.append(lit(col(extr([(-.62 * h, -.35), (.55 * h, -.35), (.18 * h, .55 * h), (-.55 * h, 1.05 * h)], -.13, .13, 'lac').moved(rot('z', .75 if x > 3 else .35 if x > 2 else 0), (x, y, z)), h3(0xe2622a)), .95))
    for s in (-1, 1): out += [lit(col(tube([(4.9, 11.9, s * .55), (4.3, 12.7, s * .8), (3.5, 13.0, s * .95)], [.30, .20, .03], 'lac', 7), (.95, .80, .42)), 1), lit(col(ball((6.05, 11.72, s * .74), .33, 'lac', 9, 6, (1, 1, .65)), (1, .86, .25)), 1), lit(col(ball((6.22, 11.76, s * .93), .15, 'lac', 6, 4, (.7, 1.3, .5)), (.04, .04, .04)), 1), lit(col(ball((8.22, 11.28, s * .4), .09, 'lac', 5, 3), (.10, .12, .06)), 1)] + [lit(col(lathe([(0, .11), (.36, 0)], 'lac', 5, 'y', (6.5 + i * .55, 10.52, s * .48)).moved(G0), (.98, .96, .88)), 1) for i in range(4)]
    return out + [lit(col(lathe([(0, 0), (.05, .55), (.9, 0)], 'lac', 4, 'y', angle=20).moved(rot('y', .7) @ rot('z', .9), (-8.5, 5.65, 2.45)), h3(0xe2622a)), 1)]
def m_ball_(m, c, r): return np.sqrt((m.X - c[0]) ** 2 + (m.Y - c[1]) ** 2 + (m.Z - c[2]) ** 2) - r
def dwing(s):      # raised wing, root near the hinge, tip 9.5 out along s * Z
    def pt(u, w): e = .95 - .25 * u; r = 1.2 + 8.6 * u; return np.array((1.6 - .4 * u + w, r * sin(e) * .82 + .25 - .10 * w * w * 0, s * r * cos(e)))      # u outwards, w along X
    tips = [(-5.4, .28), (-5.6, .55), (-4.6, .82)]; lead = [pt(u, .9 * sin(u * PI) * 1.1) for u in np.linspace(0, 1, 9)]; edge = []
    fin = [pt(.02, -2.6), pt(.35, -4.9), pt(.68, -4.6), pt(1.0, -.2)]
    for a, b in zip(fin, fin[1:]): edge += [a + (b - a) * t + (np.mean([a, b], 0) - np.mean([a, b], 0)) + (np.array(pt(.5, 0)) - (a + b) / 2) * .34 * sin(t * PI) * (1 - 0) for t in np.linspace(0, 1, 5)[:-1]]
    edge.append(fin[-1]); L = [np.array(lead[0]) + 0 * i for i in range(0)]; n = len(edge); lead2 = [np.array(pt(u, .9 * sin(u * PI) * 1.1)) for u in np.linspace(0, 1, n)]; rows = [[tuple(a + (b - a) * v + np.array((0, .45 * sin(v * PI), 0))) for a, b in zip(lead2, edge)] for v in np.linspace(0, 1, 5)]
    out = [p.tint(lambda x, y, z: mix((.72, .16, .12), (.95, .42, .20), np.clip(.5 + .5 * wob(x, y, z, .9), 0, 1))) for p in two(rows, 'any', RED, (0, .05, 0), 60)]
    out.append(lit(col(tube([tuple(p) for p in lead], list(np.interp(np.linspace(0, 1, 9), [0, .4, 1], [.62, .36, .10])), 'lac', 9), G1), .9))
    for a, b in ((.18, fin[1]), (.45, fin[2])): q = np.array(pt(a, .9 * sin(a * PI) * 1.1)); out.append(lit(col(tube([tuple(q), tuple((q + b) / 2 + np.array((0, .52, 0))), tuple(b)], [.24, .17, .05], 'lac', 7), G1 * .95), .95))
    return out + [lit(col(lathe([(0, .14), (.8, 0)], 'lac', 6, 'y', tuple(pt(1, 0))), (.95, .80, .42)), 1)]


# ------------------------------------------------------------------ yard work
def stable():      # open front +Z, 11 wide, two horses side by side looking out over the trough
    W = (.52, .35, .20); out = [lit(col(lathe([(0, .36), (.2, .30), (6.0 if z > 0 else 4.9, .28)], 'woody', 9, 'y', (x, 0, z)), W), .8) for x in (-5, 5) for z in (-2.8, 2.8)]; M = rot('x', -.19)
    out += [lit(cb((x, 0, 0), (1.52, .3, 6.9), 'wood', np.array((.66, .46, .28)) * RG.uniform(.88, 1.1), .06).moved(M, (0, 5.65, 0)), .8) for x in np.linspace(-4.95, 4.95, 7) * 1.05] + [lit(cb((0, 1.0 + i * .75, -3.0), (10.4, .68, .26), 'wood', np.array((.62, .43, .25)) * (1 + .06 * (-1) ** i), .06), .7) for i in range(3)] + [lit(cb((0, 2.0, -.6), (.3, 2.0, 3.6), 'wood', W, .06), .7)]
    out += [lit(cb((0, 5.45, 2.8), (10.6, .4, .4), 'wood', W, .06), .8), lit(cb((0, .62, 2.35), (6.6, .85, .22), 'wood', (.56, .38, .22), .06), .8), lit(cb((0, .62, 1.35), (6.6, .85, .22), 'wood', (.56, .38, .22), .06), .8), lit(col(ball((0, .75, 1.85), 1, 'straw', 14, 6, (3.1, .35, .45)), (.90, .76, .38)), .9)] + [lit(cb((s * 3.3, .6, 1.85), (.24, .95, 1.2), 'wood', (.56, .38, .22), .06), .8) for s in (-1, 1)]
    for x, c, mn in ((-2.6, (.55, .34, .19), (.16, .10, .07)), (2.6, (.95, .92, .86), (.70, .66, .58))): out += [lit(p.moved(rot('y', -PI / 2) * .72, (x, 0, -.35)), p.lit) for p in steed(c, mn, 900)]
    return out
def smithy():      # stone forge 5 x 4 x 4 with chimney; the glowing mouth comes from the game at (0, 1.5, 2.1), 2.6 x 1.6; anvil and tub beside it
    cs = [h3(0x8f887b), h3(0x7f786c), h3(0x9e978a)]; out = []
    for i, (w, dd) in enumerate(((2.5, 2.), (2., 2.5), (2.5, 2.), (2., 2.5))): out += [lit(p.moved(rot('y', i * PI / 2)), .55) for p in courses(lambda u, v, d: (u, v, dd + d), -w, w, 0, 4, 2, 3, 'rock', cs=cs)]
    out += [lit(cb((0, 4.15, 0), (5.5, .45, 4.5), 'rock', cs[2], .1), .7), lit(col(loft([[(x * a - 1.0 * k, y, z * b - .5 * k) for x, z in ((-1, -1), (-1, 1), (1, 1), (1, -1))] for y, a, b, k in ((4.35, 2.2, 1.7, 0), (5.6, 1.0, 1.0, 1), (8.4, .85, .85, 1))], 'rock', 20), cs[0]), .6), lit(cb((-1.0, 8.6, -.5), (2.2, .5, 2.2), 'rock', cs[2], .1), .8)]
    out += [lit(cb((s * 1.6, 1.45, 2.18), (.6, 2.5, .5), 'rock', cs[2], .1), .8) for s in (-1, 1)] + [lit(cb((0, 2.62, 2.2), (3.9, .62, .6), 'rock', cs[2] * 1.05, .1), .8), lit(cb((0, .42, 2.3), (3.6, .55, .7), 'rock', cs[1], .1), .8)]
    f = Field((-2.4, 2.4), (0, 1.5), (-1.0, 1.0), .09); d = f.box((.15, 1.15, 0), (1.15, .28, .55), .06); d = smin(d, smax(f.box((-1.4, 1.2, 0), (.95, .22, .40), .05), np.abs(f.Z) - .15 - .32 * np.clip((f.X + 2.3) / 1.2, 0, 1), .05), .06); d = smin(d, f.box((.1, .6, 0), (.5, .5, .33), .05), .2); d = smin(d, f.box((.1, .15, 0), (.85, .15, .55), .05), .12)
    out += [lit(solid(f, d, 'iron', 420, sym=False, longest=1.4, hard=35).moved(np.eye(3) * 1.15, (5.2, 1.25, .4)), .7), col(lathe([(0, 0), (0, 1.0), (.1, 1.08), (1.15, 1.0), (1.25, .9), (1.25, 0)], 'woody', 14, 'y', (5.3, 0, .4), 40), (.46, .30, .18)), lit(col(tube([(4.3, 2.93, .55), (5.75, 2.98, .3)], .09, 'wood', 6), (.62, .43, .26)), 1), lit(cb((5.9, 3.02, .27), (.42, .42, .95), 'iron', None, .06, rot('y', .17)), 1)]
    n = 12; out += [paint_staves(lathe([(0, 0), (0, .92), (1.6, 1.06), (1.6, .92), (1.1, .88), (1.1, 0)], 'woody', n, 'y', angle=30), n).moved(t=(3.7, 0, -2.4)), lit(disc(.95, .06, 'wat', 14, 'y', (3.7, 1.3, -2.4)), .9)] + [lit(lathe([(y - .1, .93 + .08 * y), (y - .1, 1.0 + .08 * y), (y + .1, 1.0 + .08 * y), (y + .1, .93 + .08 * y)], 'iron', n, 'y', (3.7, 0, -2.4), 30), .9) for y in (.45, 1.2)]
    return out
def haycart():
    W = (.60, .41, .24); out = [lit(cb((x, 1.8, 0), (.96, .35, 3.1), 'wood', np.array(W) * RG.uniform(.88, 1.1), .06), .7) for x in np.linspace(-2.5, 2.5, 6)]
    for s in (-1, 1): out += [lit(cb((0, 2.45 + .62 * i, s * (1.62 + .1 * i)), (6.2, .42, .2), 'wood', np.array(W) * (1.1 - .08 * i), .06), .8) for i in range(2)] + [lit(cb((x, 2.7, s * 1.80), (.26, 1.7, .22), 'woody', (.44, .29, .17), .05), .8) for x in (-2.6, 0, 2.6)] + [lit(col(tube([(2.6, 1.7, s * .9), (4.6, 1.5, s * .9), (7.0, .95, s * .8)], .17, 'wood', 7), (.48, .32, .19)), .8)] + spoked((-1.7, 1.3, s * 2.15), 1.3, .4) + spoked((1.7, 1.3, s * 2.15), 1.3, .4)
    out += [lit(tube([(x, 1.3, -2.1), (x, 1.3, 2.1)], .17, 'iron', 7), .7) for x in (-1.7, 1.7)]
    f = Field((-3.2, 3.2), (1.8, 5.5), (-1.9, 1.9), .16); d = smax(ell(f, (0, 2.6, 0), (2.95, 2.3, 1.55)) + .14 * wob(f.X * 1.4, f.Y * 2, f.Z * 1.4, 1.6), 2.0 - f.Y, .1); p = solid(f, d, 'straw', 420, sym=False, longest=1.6, hard=70).tint(lambda x, y, z: mix((.78, .61, .24), (.99, .85, .45), .5 + .5 * wob(x * 2, y * 3, z * 2, 1.6))); out.append(lit(p, .7)); V = p.V[p.V[:, 1] > 3.4]
    for i in range(34): q = V[RG.integers(len(V))]; e = (q - np.array((0, 2.4, 0))); e = e / np.linalg.norm(e) * .35 + RG.normal(size=3) * .28; out.append(lit(col(tube([tuple(q - e * .2), tuple(q + e)], .035, 'straw', 3), (.95, .82, .42)), 1))
    return out + [lit(col(tube([(-1.2, 3.6, .5), (-2.6, 6.2, 1.5)], .09, 'wood', 6), (.66, .47, .29)), 1)]
def pole():      # flag pole, 11 high
    return [col(lathe([(0, .60), (.35, .55), (.45, .30), (1.2, .29), (5.5, .25), (10.3, .21), (10.9, .1), (10.9, 0)], 'woody', 9, 'y', angle=40), (.50, .34, .20)), ball((0, 11.1, 0), .38, 'gold', 10, 7), lit(lathe([(.45, .30), (.45, .42), (.7, .42), (.7, .28)], 'iron', 9, 'y'), .8)]
def flagc(k):      # flag, 4.4 x 2.6, hoist at x = .1, middle at y = 0
    c, e = ((RED, YEL), (BLUE, YEL), (YEL, RED))[k]; P = [[(.12 + 4.3 * u, 1.3 - 2.6 * v, .28 * sin(u * 5.2 + .5 * v) * (.25 + u)) for u in np.linspace(0, 1, 13)] for v in np.linspace(0, 1, 7)]; out = []
    S = lambda x, y: .28 * np.sin((x - .12) / 4.3 * 5.2 + .5 * (1.3 - y) / 2.6) * (.25 + (x - .12) / 4.3); an = np.linspace(0, 2 * PI, 25)
    for p in two(P, 'cloth', c, (0, 0, .03), 60): out.append(lit(area(col(p, e), [lambda x, y, z: 1.02 - y, lambda x, y, z: 1.02 + y, lambda x, y, z: x - .4, lambda x, y, z: 4.14 - x], c), .95))
    for q in (.055, -.055): out += [lit(p, .95) for p in two([[(2.27 + r * cos(a), r * sin(a), S(2.27 + r * cos(a), r * sin(a)) + q) for a in an] for r in (.40, .58, .76)], 'cloth', e, (0, 0, .004), 60)]
    return out + [lit(lathe([(-1.32, .14), (1.32, .14)], 'rope', 6, 'y'), .9)]


PROPS = dict(wall68=lambda: wall(68, (-20, -10, 0, 10, 20)), wall80=lambda: wall(80, (-28, -14, 0, 14, 28)), wall23=lambda: wall(23, (-6, 0, 6)), wall19=lambda: wall(19, (0,)), wall39=lambda: wall(39, (-10, 0, 10)), tower0=lambda: tower(5.5, 16, 6), tower1=lambda: tower(5, 13, 5), gtower0=lambda: gtower(12), gtower1=lambda: gtower(11), keep=keep, gate=lambda: beam(18, 10.5, True), gate1=lambda: beam(18, 9.5), pennon=pennon, torch=torch, bridge=bridge,
             stall=stall, well=well, barrel=barrel, hay=hay, knight0=lambda: knight(0), knight1=lambda: knight(1), peg0=lambda: peg(0), peg1=lambda: peg(1), peg2=lambda: peg(2), sentry=lambda: peg(3), rail=rail, tent=tent, camptent=lambda: tent(3.6, 4.6, 12), target=target, frame=frame, arm=arm, cball=cball, firering=firering, shields=shields,
             house=house, pine0=lambda: pine(0), pine1=lambda: pine(1), bushy=bushy, apple=apple, mill=mill, sails=sails, wheat=wheat, bloom=bloom, pebble=pebble, kerb=kerb, lily0=lambda: lily(0), lily1=lambda: lily(1), swan=swan, pig=pig, sheep=sheep, fold=fold, scarecrow=scarecrow, dragon=dragon, dwing0=lambda: dwing(1), dwing1=lambda: dwing(-1), stable=stable, smithy=smithy, haycart=haycart, pole=pole, flag0=lambda: flagc(0), flag1=lambda: flagc(1), flag2=lambda: flagc(2))
