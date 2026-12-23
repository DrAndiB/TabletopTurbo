"""Opening Night: proscenium, curtains, set on the revolve, stage furniture, props, orchestra pit. Foot at y = 0 unless noted; painted cloths, cardboard actors, lamps and light come from the game."""
from vh_lib import *
from garden import area, mix, lay, step, wob, sheet, join, paint
from gingerbread import col, facet, bx as _bx
from toybox import cap, chain, extr
from fouer import lit
from pinball import fluted, screwhead
from watchmaker import loft, slab, at
from watertable import two, cyl
cos, sin = math.cos, math.sin
def bx(c, size, *a, **k): p = _bx(c, size, *a, **k); return lit(p, .85) if sorted(size)[1] > 2.4 else p
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 20 glowing, 33 plush, 35/36 smooth wood along X / upright, 26 stone)
MAT.update(any=((1, 1, 1), .6, 0, .1, 0), paint=((1, 1, 1), .5, 0, .25, 0), matt=((1, 1, 1), .9, 0, 0, 0), dye=((1, 1, 1), .85, 0, 0, 1), dyep=((1, 1, 1), .45, 0, .3, 1), velv=((.56, .035, .085), .78, 0, 0, 0), cloth=((1, 1, 1), .85, 0, 0, 0), gilt=((.90, .68, .30), .32, .62, .15, 0), giltd=((.70, .49, .17), .4, .6, 0, 0), brass=((.88, .68, .32), .24, .7, .2, 0),
           iron=((.17, .17, .19), .5, .45, 0, 0), steel=((.76, .78, .82), .28, .75, 0, 0), black=((.055, .055, .065), .8, 0, 0, 0), gloss=((.03, .03, .036), .12, 0, 1, 0), wood=((.50, .35, .21), .62, 0, .1, 35), woodz=((.50, .35, .21), .62, 0, .1, 0), woody=((.50, .35, .21), .62, 0, .1, 36), dark=((.24, .15, .10), .5, 0, .3, 35), darky=((.24, .15, .10), .5, 0, .3, 36),
           stone=((.74, .69, .60), .75, 0, 0, 26), wet=((.22, .46, .60), .06, 0, 1, 0), glow=((1, .80, .46), .42, 0, 0, 20), rope=((.80, .69, .50), .9, 0, 0, 0), sack=((.74, .62, .42), .95, 0, 0, 17), copper=((.83, .49, .27), .25, .7, .2, 0), petal=((1, 1, 1), .6, 0, 0, 1), leaf=((.22, .46, .20), .6, 0, .1, 0), glaze=((.91, .87, .80), .2, 0, .8, 0), foil=((1, 1, 1), .25, .5, .3, 0))
G0 = np.eye(3); GOLD, RED, CREAM, WHT, BEAM = (.86, .66, .30), (.54, .05, .10), (.94, .89, .78), (.95, .93, .89), (.29, .19, .125)
def rrow(hw, y, zf, zb): return [(-hw, y, zb), (hw, y, zb), (hw, y, zf), (-hw, y, zf)]
def stack(rows, mat, ang=30): return lit(loft([rrow(hw, y, zf, zb) for y, hw, zf, zb in rows], mat, ang), .95)      # block with mouldings: rows (y, half width, front, back)
def sm(a, b, x): t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def face(P, mat, ang=50, up=(0, 0, 1), k=.9):      # open surface with its outside towards `up`
    p = grid_part(P, mat, ang); t = p.V[p.F]; n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]).sum(0); return lit(p if n @ np.array(up, float) > 0 else grid_part(P, mat, ang, True), k)
def wall(O, I, y0, y1, mat, ang=30):      # upright rim between the outlines O and I (x, z), open below
    O, I = [list(a) + [a[0]] for a in (O, I)]; P = [[(x, y0, z) for x, z in O], [(x, y1, z) for x, z in O], [(x, y1, z) for x, z in I], [(x, y0, z) for x, z in I]]; p = grid_part(P, mat, ang); m = np.mean(O, 0); t = p.V[p.F]; n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); s = 0; k = len(p.F)
    c = t.mean(1); top_ = np.abs(n[:, 1]) > .5 * np.linalg.norm(n, axis=1); return p if n[top_, 1].sum() > 0 else grid_part(P, mat, ang, True)
def scroll(cx, cy, r, z, w=.35, turns=1.6, a0=0., s=1, mat='gilt', n=26):      # volute in the X-Y plane
    t = np.linspace(0, 1, n); return lit(tube([(cx + s * r * (1 - .85 * u) * cos(a0 + turns * TAU * u), cy + r * (1 - .85 * u) * sin(a0 + turns * TAU * u), z + .5 * w * u) for u in t], [w, w * .9, w * .6], mat, 7), .95)
def tassel(x, y, z, s=1., mat='gilt'): return [lathe([(-3.1 * s, 0), (-3.1 * s, .62 * s), (-1.0 * s, .42 * s), (-.85 * s, .5 * s), (-.55 * s, .62 * s), (-.2 * s, .5 * s), (0, .15 * s), (0, 0)], mat, 12, 'y', (x, y, z), 40)]


# ------------------------------------------------------------------ the proscenium; z = 0 is the front line of the arch
def pillar():      # 21 wide, 42 high, crimson panel between gilt reeds
    out = [stack([(0, 12.6, 1.6, -7.5), (4.6, 12.6, 1.6, -7.5), (4.9, 12.2, 1.2, -7.5), (5.4, 12.2, 1.2, -7.5), (5.7, 11.7, .9, -7.3), (6.1, 11.7, .9, -7.3), (6.6, 11.0, .4, -7), (7.0, 10.9, .3, -7)], 'giltd', 25), lit(rbox((0, 22.5, -3), (21, 32, 6), .12, 'velv'), .9)]
    for x in (-6.2, 6.2): out.append(stack([(1.0, 4.6, 1.9, 0), (3.9, 4.6, 1.9, 0)], 'gilt').moved(t=(x, 0, 0)))
    for x in (-9.2, -4.6, 0, 4.6, 9.2): out += [lit(lathe([(7, 1.15), (7.6, 1.15), (7.8, .8), (8.3, .95), (8.6, .72), (36.2, .72), (36.5, 1.0), (36.9, .75), (37.2, 1.05), (37.6, 1.05)], 'gilt', 10, 'y', (x, 0, .1), 35, -PI / 2 * 0 - .2, PI + .2).moved(rot('y', -PI / 2) if 0 else G0), .95)]
    out += [stack([(37.4, 10.9, .5, -7), (38.0, 11.4, 1.1, -7), (38.5, 11.4, 1.1, -7), (38.7, 11.0, .7, -7), (40.6, 11.8, 1.6, -7), (40.9, 12.4, 2.2, -7.2), (42, 12.4, 2.2, -7.2)], 'gilt', 25)]
    for i in range(9): x = -9.6 + 2.4 * i; out.append(lit(ball((x, 39.55, 1.0), 1.0, 'giltd', 8, 6, (.95, 1.05, .6)), .95))
    for s in (-1, 1): out += [scroll(s * 10.0, 35.2, 1.9, .5, .42, 1.6, PI / 2, -s)]
    # garland under the capital
    P = [(x, 35.6 - 4.2 * (1 - (x / 8.2) ** 2), 1.2) for x in np.linspace(-8.2, 8.2, 19)]; g = np.random.default_rng(3); out.append(lit(tube(P, [.3, .75, .3], 'giltd', 8), .95))
    return out + [lit(ball((x + g.uniform(-.3, .3), y + g.uniform(-.35, .35), z + .45), .55, 'gilt', 6, 4), .95) for x, y, z in P[1:-1]]
def mask(happy):      # cream theatre mask 7.4 x 9, back at z = 0
    s = 1 if happy else -1; f = Field((-4.4, 4.4), (-5.2, 5.2), (-.6, 3.2), .12); X, Y, Z = f.X, f.Y, f.Z; w = 3.7 * np.sqrt(np.clip(1 - (np.clip(Y + .3, -9, 9) / 4.9) ** 2, .02, 1)) * (1 + .03 * Y); d = np.sqrt((X / 3.7) ** 2 + ((Y + .1) / (4.6 + .12 * np.abs(X) * 0)) ** 2 + (Z / 2.4) ** 2) * 2.4 - 2.4; d = smax(d, -Z, .1)
    d = smin(d, f.ball((0, -.3, 2.1), .55, (.8, 1.8, 1)), .5)
    for q in (-1, 1): e = np.sqrt(((X - q * 1.5) / 1.05) ** 2 + ((Y - 1.35 - s * .28 * (1 - ((X - q * 1.5) / 1.05) ** 2)) / .42) ** 2) - 1; d = smax(d, -np.maximum(e * .42, 1.05 - Z), .15); d = smin(d, np.sqrt((Y - 2.55 - s * .30 * (1 - ((X - q * 1.5) / 1.2) ** 2) + q * (X - q * 1.5) * (0 if happy else .28)) ** 2 + (Z - 1.9 + .13 * X * X) ** 2 + np.maximum(np.abs(X - q * 1.5) - 1.1, 0) ** 2) - .24, .25)
    m = np.maximum(np.abs(Y + 2.2 - s * .24 * X * X + (.3 if happy else -.5)) - .52 * np.sqrt(np.clip(1 - (X / 2.0) ** 2, 0, 1)) - .02, np.abs(X) - 1.95); d = smax(d, -np.maximum(m, .55 - Z), .15); p = solid(f, d, 'paint', 1500, longest=1.2)
    p.tint(lambda x, y, z: lay(lay(np.tile((.95, .90, .79), (len(x), 1)), (.16, .08, .06), ((np.sqrt(((np.abs(x) - 1.5) / 1.02) ** 2 + ((y - 1.35 - s * .2) / .46) ** 2) < 1) * (z < 1.3)).astype(float)), (.86, .45, .36), .5 * step(1.3, .5, np.hypot(np.abs(x) - 2.3, y + .5)))); out = [lit(p, .95), lit(ball((0, -2.3 + (.0 if happy else .3), .2), 1.0, 'black', 12, 6, (2.0, 1.2, .5)), .95)]
    for q in (-1, 1): P = np.array([[(q * (3.3 + 3.4 * u), 2.0 - 6.5 * u + 1.2 * sin(u * 7), .5 + .5 * sin(u * 9 + 1) + v * .1) for u in np.linspace(0, 1, 12)] for v in (0, 1)]); P[1, :, 0] += q * 1.0; P[1, :, 1] += .7; out += two(P, 'cloth', RED, (0, 0, .05))
    return out
def archtop():      # beam over the opening: y from 0 (its underside) to 20, 208 long; 62 at the top
    L = 104.5; prof = [(-6.5, .2), (.6, .2), (1.6, .5), (1.6, 1.3), (1.1, 1.6), (.9, 2.4), (.2, 2.8), (.2, 16.2), (.8, 16.6), (.9, 17.4), (1.6, 17.8), (2.6, 18.6), (2.8, 19.6), (2.8, 20.1), (-6.5, 20.1)]; body = lit(loft([[(x, y, z) for z, y in prof] for x in (-L, L)], 'gilt', 25), .95)
    out = [body, lit(col(_bx((0, 9.5, .16), (207, 13.2, .3), 'velv', skip=('-z',)), RED), .92)]
    for i in range(70): x = -102 + i * 204 / 69; out.append(lit(ball((x, 3.35, .25), .78, 'giltd', 7, 4, (.95, 1.25, .7), lo=-PI / 2), .95))
    for i in range(104): x = -103 + i * 2; out.append(lit(_bx((x, 17.05, 1.2), (1.05, .9, .8), 'gilt', skip=('-z', '+y')), .95))
    for s in (-1, 1):      # two framed panels a side with an oval medallion
        for x0, x1 in ((17, 54), (58, 101)):
            a, b, w, h = s * (x0 + x1) / 2, 9.9, (x1 - x0) / 2, 5.0; out.append(lit(tube([(a - w, b - h, .45), (a + w, b - h, .45), (a + w, b + h, .45), (a - w, b + h, .45)], .42, 'gilt', 7, True), .95)); out += [scroll(a + q * 7.5, b, 2.6, .6, .42, 1.5, PI / 2, -q) for q in (-1, 1)] + [scroll(a + q * 12.0, b, 1.9, .6, .36, 1.4, -PI / 2, q) for q in (-1, 1)]
            out += [p.moved(np.diag([1.25, 1., 1.]), (a, b, 0)) for p in [lit(lathe([(.3, 3.7), (.9, 3.6), (1.0, 3.2), (.7, 2.9)], 'gilt', 28, 'z', angle=40), .95), lit(lathe([(.65, 3.0), (1.0, 1.8), (1.1, 0)], 'giltd', 24, 'z', angle=50), .95)]]
    # cartouche in the middle: oval shield with a lyre, scrollwork, crown
    c = [lathe([(.2, 7.0), (1.2, 7.0), (1.7, 6.5), (1.5, 5.9), (1.1, 5.6)], 'gilt', 44, 'z', angle=40), lathe([(1.05, 5.7), (1.5, 3.4), (1.7, 0)], 'velv', 36, 'z', angle=60)]; out += [lit(p.moved(np.diag([1.45, 1., 1.]), (0, 9.7, .3)), .95) for p in c]
    ly = [(1.0 + .9 * sin(u * PI) + 1.0 * u ** 3, 7.0 + 5.2 * u, 2.35) for u in np.linspace(0, 1, 10)]
    for s in (-1, 1): out += [lit(tube([(s * x, y, z) for x, y, z in ly], [.42, .3, .34], 'gilt', 7), .95), scroll(s * 11.6, 5.2, 2.6, 1.0, .55, 1.7, PI / 2, s), scroll(s * 12.2, 13.0, 2.1, 1.0, .5, 1.6, -PI / 2, s), lit(tube([(s * 9.4, 2.9, 1.2), (s * 12.0, 8.6, 1.5), (s * 10.6, 15.2, 1.2)], [.3, .75, .3], 'giltd', 8), .95)]
    out += [lit(tube([(-1.9, 11.3, 2.35), (1.9, 11.3, 2.35)], .24, 'gilt', 6), .95), lit(rbox((0, 6.7, 2.2), (2.6, .9, .7), .3, 'gilt', 2), .95)] + [lit(tube([(x, 6.9, 2.4), (x, 11.3, 2.4)], .07, 'brass', 4), 1) for x in (-.8, -.27, .27, .8)]
    cr = []
    for i in range(7): a = PI * (.12 + .76 * i / 6); cr.append(lit(tube([(3.6 * cos(a), 16.4, 1.2 + 1.2 * sin(a)), (4.1 * cos(a), 18.6 + .8 * sin(a), 1.4 + 1.4 * sin(a))], [.5, .16], 'gilt', 6), .95)); cr.append(lit(ball((4.1 * cos(a), 19.0 + .8 * sin(a), 1.4 + 1.4 * sin(a)), .42, 'brass', 7, 5), .95))
    return out + cr + [lit(lathe([(15.9, 3.5), (16.2, 3.9), (16.9, 3.9), (17.1, 3.5)], 'gilt', 28, 'y', (0, 0, 1.0), 40), .95)]
def drape(s):      # half of the house curtain from x = 44 to 80, 42 high, gathered by a rope at y = 15; s: side
    nu, nv = 104, 24; vs = np.unique(np.r_[np.linspace(0, 1, nv), .026, (13 / 42), (15 / 42), (17 / 42)]); P, H = [], []
    for v in vs:
        y = v * 42; gat = math.exp(-((y - 15) ** 2) / 50); inner = 44 + 22 * gat + (-(.35 - v) * 12 if v < .35 else 0); r = []
        for i in range(nu + 1): u = i / nu; ph = u * 13 * TAU / 2 * 1.0 + .5 * sin(u * 9 + 1) + .25 * sin(v * 5 + u * 20); f = math.copysign(abs(sin(ph)) ** .75, sin(ph)); r.append((inner + (80 - inner) * u, y, 1.6 + f * (1.15 + 1.2 * gat) + .5 * gat + .25 * sin(u * 5 + v * 4)))
        P.append(r)
    P = np.array(P); P[..., 0] *= s; out = [face(P, 'velv', 60)]; Q = P[:2].copy(); Q[1, :, 1] = 1.25; Q[..., 2] += .16; Q[0, :, 1] = .1; fr = face(Q, 'gilt', 60, k=.95); fr.tint(lambda x, y, z: np.tile(GOLD, (len(x), 1)) * (.72 + .5 * (np.mod(x * 1.4, 1) > .4))[:, None]); out.append(fr)
    rp = [(s * x, y, z) for x, y, z in ((80, 18.6, -.2), (79.6, 17.6, 2.4), (77.5, 16.2, 4.7), (73, 15.0, 5.6), (68.5, 14.4, 5.3), (65.6, 14.2, 3.9), (64.6, 14.2, 1.4))]; t = np.linspace(0, 1, 26); R = np.array(rp); w = np.linspace(0, 1, len(R)); L = [tuple(np.interp(q, w, R[:, i]) for i in range(3)) for q in t]
    out += [lit(tube([(x, y + d, z + .1 * i) for x, y, z in L], [.52 if j % 2 else .40 for j in range(26)], 'gilt', 8), .95) for i, d in enumerate((.42, -.42))] + [lit(ball((s * 65.6, 13.9, 4.5), 1.0, 'brass', 12, 8), .95)]
    return out + [lit(p, .95) for q in ((s * 65.9, 12.9, 4.8), (s * 64.7, 11.9, 4.2)) for p in tassel(*q, 1.15)] + [lit(ball((s * 80, 18.8, .2), 1.0, 'brass', 12, 8), .95)]
def valance():      # pelmet with eight swags and their tails across the opening; y = 0 at the underside of the beam, hangs down to -8
    out = [lit(rbox((0, -.9, 1.5), (160, 3.6, 3.0), .3, 'velv'), .95)]
    out.append(lit(tube([(-80, .7, 3.15), (80, .7, 3.15)], .42, 'gilt', 7), .95))
    for k in range(8):
        cx = -70 + k * 20; us = np.linspace(-1, 1, 19); vs = np.linspace(0, 1, 13); P = [[(cx + 10.1 * u * (1 - .04 * v), -.4 - (.6 + 5.9 * v) * (1 - abs(u) ** 2.1) - 1.0 * v * abs(u) ** 4, 3.1 + 1.5 * (1 - u * u) * sin(min(v * 1.25, 1) * PI / 2) + .42 * sin(v * 5.5 * TAU) * (1 - abs(u) ** 6 * .5)) for u in us] for v in vs]; out.append(face(P, 'velv', 60, k=.95))
        e = np.array(P[-1]); Q = np.array([e, e + (0, -1.15, .05)]); Q[..., 2] += .1; f = face(Q, 'gilt', 60, k=.95); f.tint(lambda x, y, z: np.tile(GOLD, (len(x), 1)) * (.7 + .5 * (np.mod(x * 1.4, 1) > .4))[:, None]); out.append(f)
    for k in range(9):      # tails between them
        x = -80 + k * 20; x = max(-78.4, min(78.4, x)); t = np.linspace(0, TAU, 25); out.append(lit(loft([[(x + w * (1 + .10 * cos(6 * a)) * cos(a), y, 3.6 + w * .62 * (1 + .22 * cos(6 * a)) * sin(a)) for a in t[:-1]] for y, w in ((-7.4, 1.9), (-4, 1.55), (-1, 1.1), (.3, .8))], 'velv', 50), .95)); out += [lit(lathe([(-8.3, 0), (-8.3, 2.0), (-7.3, 1.95), (-7.25, 1.2)], 'gilt', 18, 'y', angle=40).moved(np.diag([1, 1, .68]), (x, 0, 3.6)), .95), lit(ball((x, .4, 3.9), 1.0, 'brass', 10, 7), .95)]
    return out


# ------------------------------------------------------------------ the wings
def pin(): return [lathe([(-1.2, .10), (-.9, .16), (0, .17), (.1, .30), (.4, .24), (1.0, .26), (1.3, .16), (1.32, 0)], 'wood', 7, 'y', angle=50)]
def coil():      # rope hung over a pin; middle at the origin, lies in the Y-Z plane
    out = []
    for i in range(4): r = 1.15 + .06 * (i % 2); out.append(tube([(.32 * (i - 1.5), 1.4 * r * sin(a) - .35, .85 * r * cos(a)) for a in np.linspace(0, TAU, 17)[:-1]], .20, 'rope', 5, True))
    return out + [tube([(-.75, .5, .1), (0, .35, .35), (.75, .5, .1), (.4, .9, -.1), (-.4, .9, -.1)], .20, 'rope', 5, True)]
def sbag():      # small counterweight bag on a line, 3.6 high
    out = [fluted([(-1.6, 0, 0), (-1.55, .8, .02), (-1.2, 1.2, .03), (-.3, 1.32, .02), (.6, 1.1, .04), (1.2, .55, .12), (1.45, .30, .10), (1.75, .48, .12), (1.9, .40, .1), (1.9, 0, 0)], 'sack', 24, 8, ang=50)]
    return out + [lit(tube([(.40 * cos(a), 1.42, .40 * sin(a)) for a in np.linspace(0, TAU, 9)[:-1]], .11, 'rope', 5, True), .95)]
def bigbag():      # the swinging sandbag: middle at the origin, neck at y = 1.7
    f = Field((-2.0, 2.0), (-2.4, 2.3), (-2.0, 2.0), .085); X, Y, Z = f.X, f.Y, f.Z; a = np.arctan2(Z, X); r = np.hypot(X, Z); prof = np.interp(Y, [-2.3, -2.0, -1.5, -.7, .3, 1.0, 1.5, 1.72, 1.95, 2.2], [.2, 1.15, 1.52, 1.62, 1.48, 1.08, .56, .40, .72, .62]); prof = prof + .05 * np.cos(a * 9 + .8 * np.sin(Y * 2)) * sm(-.4, 1.5, Y) + .045 * np.sin(Y * 3.4 + a * 2) * sm(1.2, .2, Y); d = (r - prof) * .8; d = np.maximum(d, np.abs(Y + .05) - 2.12)
    p = solid(f, d, 'sack', 900, sym=False, longest=.7); W = lambda x, y, z: np.minimum(np.abs(np.arctan2(z, x) - PI / 2) * 1.55, 9)
    p = paint(p, (.76, .64, .44), [(lambda x, y, z: y + 1.42, (.56, .45, .29), .12)])
    for a, b, c in ((.85, .74, (.62, .10, .10)), (.66, .55, (.76, .64, .44)), (.40, .30, (.62, .10, .10))): p = area(p, [lambda x, y, z: z, lambda x, y, z: a - x, lambda x, y, z: a + x, lambda x, y, z: b - y - .35, lambda x, y, z: b + y + .35], c)
    out = [p]
    for i in range(3): out.append(lit(tube([((.52) * cos(a), 1.56 + .15 * i + .03 * sin(a), .52 * sin(a)) for a in np.linspace(0, TAU, 13)[:-1]], .10, 'rope', 6, True), .95))
    return out + [lit(tube([(-.40, 2.0, 0), (-.42, 2.6, 0), (0, 2.95, 0), (.42, 2.6, 0), (.40, 2.0, 0)], .13, 'steel', 7), .95), lit(tube([(.0, 2.9 + .22 * cos(a), .0 + .22 * sin(a)) for a in np.linspace(0, TAU, 9)[:-1]], .12, 'rope', 6, True), .95)]
def lflat(k): return at(lflat_(k), 0, 0, 0, M=rot('z', -.145))
def lflat_(k):      # scenery flat leaning at the wall: front towards -X, 7.6 along Z, 12 high; 0 painted side, 1 timber side
    out = []
    if k == 0:
        out += [lit(rbox((0, 6, 0), (.35, 12, 7.6), .08, 'dye'), .95), lit(col(_bx((-.20, 1.7, 0), (.10, 3.4, 7.56), 'any', skip=('+x',)), (.45, .33, .24)), .95), lit(col(rbox((-.27, 3.5, 0), (.25, .35, 7.56), .06, 'paint'), WHT), .95), lit(col(rbox((-.27, .3, 0), (.2, .6, 7.56), .06, 'paint'), WHT), .95), lit(col(rbox((-.30, 11.6, 0), (.35, .7, 7.56), .1, 'paint'), WHT), .95)]
        out += [lit(col(tube([(-.27, .95, z - .85), (-.27, .95, z + .85), (-.27, 2.95, z + .85), (-.27, 2.95, z - .85)], .09, 'paint', 4, True), WHT), .95) for z in (-2.5, 0, 2.5)]
        for z in (-2.9, -1.45, 0, 1.45, 2.9):
            for y in (5.0, 6.8, 8.6, 10.4): o = .9 if int(z * 2 + 99) % 2 else 0; out.append(lit(col(ball((-.18, min(y + o, 10.8), z), .30, 'any', 4, 2, (.15, 1.3, .8)), CREAM), 1))
        return out
    out = [lit(rbox((.12, 6, 0), (.10, 11.9, 7.5), .03, 'dye'), .9)]
    for z in (-3.5, 0, 3.5): out.append(lit(rbox((-.08, 6, z), (.36, 12, .55), .06, 'woody'), .95))
    for y in (.3, 4.1, 8.0, 11.7): out.append(lit(rbox((-.10, y, 0), (.32, .55, 6.5), .06, 'woodz'), .95))
    for y, s in ((2.2, 1), (9.9, -1)): out.append(lit(rbox((-.12, y, 1.75), (.28, .45, 4.6), .06, 'woodz', 1, rot('x', s * .82)), .95))
    for z in (-3.1, 3.1):
        for y in (.75, 11.25): s, u = np.sign(z), (1 if y < 6 else -1); q = [(z, y - u * .6), (z + s * .55, y - u * .6), (z + s * .55, y + u * .7), (z - s * 1.0, y - u * .6)]; out.append(lit(_bx((-.32, y, z), (.06, 1.2, 1.3), 'wood'), .95))
    return out + [lit(tube([(-.32, 10.5, 3.4), (-.75, 7.5, 3.0), (-.7, 4.5, 3.2), (-.34, 5.2, 3.45)], .07, 'rope', 4), 1)]
def boom():      # lighting pipe 20 high with three lanterns towards +X; the lens discs come from the game at x = 2.85
    out = [lathe([(0, 1.9), (.35, 1.9), (.6, 1.6), (.7, .55), (1.4, .5), (1.45, .24)], 'iron', 20, 'y', angle=30), lathe([(1.2, .24), (20, .24), (20.1, 0)], 'iron', 10, 'y')] + [lit(tube([(.8 * cos(a), .55, .8 * sin(a)), (.3 * cos(a), 2.6, .3 * sin(a))], .1, 'iron', 5), .95) for a in np.arange(4) * PI / 2]
    M = rot('z', -.25)
    for k in range(3):
        y = 8 + k * 5; L = [lathe([(-1.7, 0), (-1.65, .5), (-1.4, .75), (-.4, .82), (-.35, 1.0), (.3, 1.0), (.35, .85), (.9, .85), (.95, 1.02), (1.36, 1.05), (1.40, 1.0), (1.40, .84)], 'iron', 18, 'x', angle=35)]
        L += [lit(rbox((-.9 + .28 * i, .84, 0), (.12, .2, 1.0), .03, 'black'), 1) for i in range(4)] + [lit(lathe([(-1.72, .2), (-1.5, .2)], 'steel', 8, 'x'), 1)]
        for s in (-1, 1): L += [lit(_bx((1.95, 0, s * 1.32), (1.3, 1.7, .07), 'black', rot('y', -s * .42)), .95), lit(_bx((1.95, s * 1.32, 0), (1.3, .07, 1.7), 'black', rot('z', s * .42)), .95)]
        out += at(L, 1.4, y, 0, M=M)
        out += [lit(tube([(1.4, y - .05, -1.15), (.9, y + .55, -1.2), (.35, y + .7, -.75), (.35, y + .7, .75), (.9, y + .55, 1.2), (1.4, y - .05, 1.15)], .11, 'iron', 6), .95), lit(rbox((.05, y + .7, 0), (.8, .5, .6), .08, 'steel'), .95)] + [lit(lathe([(1.02, .22), (1.35, .22), (1.4, 0)], 'black', 8, 'z', (1.4, y, 0)), .95)]
        out.append(lit(tube([(-.2, y - .3, 0), (-.7, y - 1.4, .15), (-.35, y - 2.6, .1), (-.25, y - 3.4, 0)], .08, 'black', 5), .95))
    return out
def roadcase():      # flight case 6 x 4 x 4 on castors
    out = [lit(rbox((0, 2.2, 0), (5.8, 3.4, 3.8), .08, 'any'), .95)]; out[0].C = None; out[0] = lit(col(out[0], (.085, .085, .10)), .95); E = []
    for y in (.52, 2.72, 2.95, 3.88): E.append(('ring', y))
    out += [lit(rbox((0, y, 0), (6.0, .16, 4.0), .04, 'steel'), .95) for _, y in E] + [lit(rbox((sx * 2.9, 2.2, sz * 1.9), (.32, 3.4, .32), .06, 'steel'), .95) for sx in (-1, 1) for sz in (-1, 1)] + [lit(ball((sx * 2.92, y, sz * 1.92), .33, 'steel', 8, 6), .95) for sx in (-1, 1) for sz in (-1, 1) for y in (.55, 3.85)]
    for s in (-1, 1): out += [lit(rbox((x, 2.84, s * 1.98), (.62, .72, .14), .05, 'steel'), .95) for x in (-1.6, 1.6)] + [lit(rbox((0, 1.7, s * 1.95), (1.7, .85, .12), .06, 'steel'), .95), lit(tube([(-.5, 1.75, s * 2.02), (-.5, 1.5, s * 2.16), (.5, 1.5, s * 2.16), (.5, 1.75, s * 2.02)], .09, 'black', 5), 1)]
    out += [lit(p, .95) for x in (-2.3, 2.3) for z in (-1.4, 1.4) for p in [lathe([(-.16, 0), (-.16, .28), (.16, .28), (.16, 0)], 'black', 10, 'z', (x, .28, z), 30)]]
    return out + [lit(col(_bx((1.9, 3.97, .5), (1.4, .02, .9), 'any', skip=('-y',)), CREAM), 1), lit(col(_bx((1.9, 3.985, .5), (1.0, .02, .16), 'any', skip=('-y',)), (.75, .1, .1)), 1)]
def ladder():      # stepladder folded flat on the floor, 22 along Z
    out = []
    for s in (-1, 1): out += [lit(rbox((s * 1.4, .35, 0), (.32, .6, 22), .06, 'woodz'), .9), lit(rbox((s * 1.05, .30, .8), (.28, .5, 19), .06, 'woodz'), .8), lit(rbox((s * 1.4, .35, 10.9), (.42, .7, .5), .06, 'steel'), .95)]
    for k in range(9): out += [lit(rbox((0, .42, -9.6 + k * 2.4), (2.7, .16, .75), .04, 'wood'), .95)]
    for k in range(5): out.append(lit(tube([(-1, .30, -6 + k * 3.6), (1, .30, -6 + k * 3.6)], .14, 'steel', 6), .95))
    return out + [lit(rbox((0, .42, -10.7), (3.1, .5, 1.1), .08, 'wood'), .95)]
def cuelight():      # housing on a pole; lamps from the game at y = 7.1
    return [lathe([(0, .9), (.15, .9), (.3, .25), (.35, .13), (4.4, .13)], 'iron', 12, 'y', angle=35), rbox((0, 5.6, 0), (1.5, 2.5, 1.0), .15, 'iron', 2), lit(col(_bx((-.77, 5.6, 0), (.04, 1.3, .7), 'any', skip=('+x',)), CREAM), 1)] + [lit(col(_bx((-.80, 5.2 + .4 * i, 0), (.03, .12, .5), 'any', skip=('+x',)), (.1, .1, .12)), 1) for i in range(3)] + [lit(p, .95) for z in (-.38, .38) for p in screwhead(0, 6.82, z, .1, 'steel')]


# ------------------------------------------------------------------ the set on the revolve, in the coordinates of the disc
def tufts(P, r, cols, seed=1, n=5): g = np.random.default_rng(seed); return [lit(col(ball(tuple(np.array(p) + g.uniform(-.1, .1, 3)), r * g.uniform(.8, 1.2), 'any', n + 1, n - 1, (1, .8, 1)), cols[i % len(cols)]), .95) for i, p in enumerate(P)]
def fountain():      # basin 7 in radius, upper bowl, pineapple finial, falling water, flower pots
    out = [lathe([(0, 6.9), (.35, 7.0), (.5, 6.7), (1.5, 6.75), (1.75, 7.1), (2.05, 7.15), (2.15, 6.9), (2.1, 6.3)], 'stone', 48, 'y', angle=35), lathe([(2.12, 6.4), (1.5, 6.1), (1.3, 6.0)][::-1], 'stone', 48, 'y', angle=35).moved(G0)]
    p = out[1]; p.F, p.N = p.F[:, ::-1], -p.N[:, ::-1]; p.lit = .8
    out += [lit(rbox((6.78 * cos(a), 1.0, 6.78 * sin(a)), (.35, .95, .8), .1, 'stone', 1, rot('y', -a)), .95) for a in np.arange(24) / 24 * TAU]
    w = np.linspace(0, TAU, 49); out.append(lit(face([[(r * cos(a), 1.62 + .05 * sin(r * 5 + 3 * sin(a * 2)), r * sin(a)) for a in w] for r in (0, 1.2, 2.2, 3.2, 4.2, 5.2, 6.25)], 'wet', 60, (0, 1, 0)), 1))
    out += [fluted([(1.2, 2.0, 0), (1.7, 2.0, 0), (1.9, 1.3, 0), (2.1, 1.0, .05), (2.8, 1.25, .06), (3.6, .8, .05), (4.2, .7, .03), (4.5, 1.1, 0), (4.8, 1.2, 0)], 'stone', 32, 8, ang=40), fluted([(4.7, .8, 0), (5.0, 1.8, .06), (5.5, 2.75, .05), (5.85, 3.05, .05), (6.0, 2.95, .05), (5.9, 2.6, .03)], 'stone', 60, 12, ang=45), lit(face([[(r * cos(a), 5.82, r * sin(a)) for a in w[::2]] for r in (0, 1.4, 2.72)], 'wet', 60, (0, 1, 0)), 1)]
    out += [lathe([(5.7, 1.0), (6.1, 1.05), (6.3, .6), (6.6, .55), (6.8, 1.1), (7.0, 1.15), (7.1, .9)], 'stone', 20, 'y', angle=40)] + [lit(ball((.98 * cos(i * 2.4) * sin(t), 8.1 + 1.15 * cos(t), .98 * sin(i * 2.4) * sin(t)), .34, 'stone', 5, 4), .95) for i in range(34) for t in [math.acos(1 - 1.75 * (i + .5) / 34)]] + [lit(ball((0, 8.05, 0), .98, 'stone', 12, 8, (1, 1.15, 1)), .9)]
    out += [lit(col(extr([(-.22, 0), (.22, 0), (0, 1.1)], -.05, .05, 'any').moved(rot('y', i * 1.05) @ rot('x', .5), (0, 9.05, 0)), (.52, .58, .40)), .95) for i in range(6)]
    for i in range(12):      # strips of cellophane as water
        a = (i + .5) / 12 * TAU; P = [(cos(a) * (2.95 + 1.5 * t), 5.95 + .55 * sin(t * PI) * (1 - t) - 4.3 * t * t, sin(a) * (2.95 + 1.5 * t)) for t in np.linspace(0, 1, 7)]; out.append(lit(col(tube(P, [.10, .15, .22], 'wet', 5), (.66, .86, .95)), 1))
    for k in range(7):      # the place of the eighth is taken by the flower seller
        a = k / 8 * TAU; x, z = 7.65 * cos(a), 7.65 * sin(a); c = [(.91, .23, .35), (.95, .75, .19), (.97, .94, .95)][k % 3]; out += [col(lathe([(0, .38), (.65, .50), (.67, .58), (.85, .58), (.86, .45)], 'any', 10, 'y', (x, 0, z), 30), (.64, .36, .22))] + [lit(ball((x, .95, z), .52, 'leaf', 7, 5, (1, .75, 1)), .95)] + tufts([(x + .38 * cos(b), 1.22, z + .38 * sin(b)) for b in (0, 2.1, 4.2)] + [(x, 1.42, z)], .25, [c], k)
    return out
def cottage():      # half-timbered inn front from x = 15 to 31.5, door opening 20.9 to 26.6; outside towards +Z
    EXT, INT, WAIN = (.93, .87, .75), (.79, .55, .54), (.42, .23, .23); out = []; g = np.random.default_rng(5)
    def beam(x0, y0, x1, y1, z=.68, w=.46, d=.34): L = math.hypot(x1 - x0, y1 - y0); return lit(col(rbox(((x0 + x1) / 2, (y0 + y1) / 2, z), (L, w, d), .06, 'wood', 1, rot('z', math.atan2(y1 - y0, x1 - x0))), BEAM), .95)
    out += [lit(col(extr([(15, 12), (31.5, 12), (23.25, 17.6)], -.5, .5, 'paint'), EXT), .95)]
    for a, b in ((15, 20.5), (27, 31.5)):
        c, l = (a + b) / 2, b - a; out += [lit(col(rbox((c, 6, .1), (l, 12, .95), .05, 'paint'), EXT), .95), lit(col(_bx((c, 7.6, -.45), (l, 8.8, .2), 'matt'), INT), .95), lit(col(rbox((c, 1.7, -.5), (l, 3.4, .3), .05, 'paint'), WAIN), .95), lit(col(rbox((c, 3.5, -.60), (l, .3, .3), .08, 'paint'), WHT), .95)]
        out += [lit(col(_bx((a + (i + .5) * l / 9, 7.6, -.56), (.12, 7.8, .02), 'matt', skip=('+z',)), (.70, .44, .45)), .95) for i in range(9)] + [lit(col(tube([(x - .55, .7, -.66), (x + .55, .7, -.66), (x + .55, 2.9, -.66), (x - .55, 2.9, -.66)], .07, 'paint', 4, True), (.52, .31, .30)), .95) for x in np.linspace(a + 1, b - 1, 3)]
        for i in range(int(l / .95)):      # stone footing
            for r in range(2): out.append(lit(col(rbox((a + .5 + i * .95 + .25 * r - .1, .32 + .55 * r, .62), (.88, .5, .35), .13, 'stone'), np.array((.62, .58, .53)) * g.uniform(.8, 1.12)), .95))
        out += [beam(a, 11.75, b, 11.75), beam(a, 4.0, b, 4.0), beam(a + .25, 1.1, a + .25, 11.6), beam(b - .25, 1.1, b - .25, 11.6), beam(a + .4, 1.2, c - .7, 3.8, .66, .36), beam(b - .4, 1.2, c + .7, 3.8, .66, .36), beam(a, 9.6, b, 9.6, .66, .36), beam(c, 9.6, c, 11.6, .66, .36)]
        # window: lit panes with lead bars, frame, shutters, flower box
        out += [lit(_bx((c, 6.7, .60), (2.9, 3.6, .08), 'glow', skip=('-z',)), 1)] + [lit(col(_bx((c + x, 6.7, .69), (.14, 3.6, .14), 'paint', skip=('-z',)), WHT), 1) for x in (-.72, 0, .72)] + [lit(col(_bx((c, 6.7 + y, .69), (2.9, .14, .14), 'paint', skip=('-z',)), WHT), 1) for y in (-.9, 0, .9)]
        out += [lit(col(tube([(c - 1.5, 4.85, .72), (c + 1.5, 4.85, .72), (c + 1.5, 8.55, .72), (c - 1.5, 8.55, .72)], .17, 'paint', 4, True), WHT), .95)] + [lit(col(rbox((c + s * 2.08, 6.7, .74), (.85, 3.7, .16), .05, 'paint'), (.20, .42, .34)), .95) for s in (-1, 1) if l > 5 or s < 9] + [lit(col(_bx((c + s * 2.08, 5.3 + .4 * i, .84), (.62, .1, .06), 'paint', skip=('-z',)), (.13, .30, .24)), .95) for s in (-1, 1) for i in range(8)]
        out += [col(rbox((c, 4.35, 1.08), (3.5, .75, .75), .08, 'wood'), (.48, .30, .17))] + [lit(ball((c - 1.4 + .47 * i, 4.85, 1.1), .36, 'leaf', 6, 4), .95) for i in range(7)] + tufts([(c - 1.5 + .28 * i, 5.12 + .12 * (i % 2), 1.05 + .28 * (i % 3 - 1)) for i in range(11)], .21, [(.91, .19, .31), (.95, .75, .19), (.94, .44, .69)], int(c))
        # inside: a painting in a gilt frame
        out += [lit(col(_bx((c, 7, -.60), (2.5, 1.9, .06), 'paint', skip=('+z',)), (.34, .50, .62)), 1), lit(col(_bx((c, 6.4, -.64), (2.5, .7, .04), 'paint', skip=('+z',)), (.30, .44, .22)), 1), lit(tube([(c - 1.35, 5.95, -.68), (c + 1.35, 5.95, -.68), (c + 1.35, 8.05, -.68), (c - 1.35, 8.05, -.68)], .17, 'gilt', 6, True), .95)]
    # over the door
    out += [lit(col(rbox((23.75, 10.4, .1), (6.6, 3.2, .95), .05, 'paint'), EXT), .95), lit(col(_bx((23.75, 10.4, -.45), (6.6, 3.2, .2), 'matt'), INT), .95), beam(20.3, 8.7, 27.2, 8.7, .55, .7, .7), beam(20.5, 11.75, 27, 11.75)] + [lit(col(rbox((x, 4.3, 0), (.62, 8.6, 1.5), .08, 'woody'), BEAM), .95) for x in (20.6, 26.9)]
    out += [lit(col(rbox((23.75, 10.35, .74), (3.7, 1.7, .22), .08, 'paint'), (.16, .29, .48)), .95), lit(tube([(21.95, 9.55, .86), (25.55, 9.55, .86), (25.55, 11.15, .86), (21.95, 11.15, .86)], .09, 'gilt', 5, True), .95), lit(ball((23.0, 10.3, .85), .52, 'gilt', 10, 6, (.8, 1, .25)), .95), lit(tube([(23.35, 10.6, .9), (23.75, 10.5, .9), (23.7, 10.1, .9), (23.35, 10.0, .9)], .07, 'gilt', 5), .95), lit(ball((23.0, 10.8, .87), .42, 'glaze', 8, 5, (1, .45, .3)), .95)] + [lit(_bx((24.7, 10.65 - .3 * i, .87), (1.1 - .25 * i, .12, .05), 'gilt', skip=('-z',)), 1) for i in range(3)]
    # gable timbers, tiled roof, ridge, chimney
    out += [beam(23.25, 12.2, 23.25, 16.8, .62, .42), beam(19.2, 12.3, 21.6, 15.9, .62, .36), beam(27.3, 12.3, 24.9, 15.9, .62, .36), beam(15.2, 12.1, 31.3, 12.1, .62, .5), lit(lathe([(.5, .72), (.62, .72), (.66, .55)], 'wood', 16, 'z', (23.25, 14.2, 0), 30), .95) if 0 else lit(col(ball((23.25, 14.3, .58), .55, 'paint', 12, 6, (1, 1, .3)), (.20, .42, .34)), .95)]
    A = math.atan2(5.6, 8.25); L = math.hypot(8.25, 5.6) + 1.0
    for s in (-1, 1):
        M = np.diag([s, 1., 1.]) @ rot('z', -A); rows = 11; out.append(lit(col(_bx((0, 0, 0), (L, .3, 2.6), 'wood').moved(rot('z', -s * A), (23.25 + s * cos(A) * L / 2, 17.85 - sin(A) * L / 2, 0)), BEAM), .9))
        for i in range(rows):
            for j in range(4):
                u = (i + .55) * L / rows; z = -1.05 + .70 * j + (.35 if i % 2 else 0) - .17; t = rbox((0, 0, 0), (L / rows + .28, .16, .66), .06, 'any', 1, rot('z', .11)); c = np.array((.72, .30, .21)) * g.uniform(.80, 1.14); q = col(t, c).moved(rot('z', -A), (0, 0, 0)); x, y = cos(A) * u, -sin(A) * u; V = q.V + (x + sin(A) * .30, 17.85 + y + cos(A) * .30, z)
                if s < 0: V = V * (-1, 1, 1); q = Part(V + (23.25, 0, 0), q.F[:, ::-1], q.N[:, ::-1] * (-1, 1, 1), 'any'); q.C = np.tile(c, (len(q.F), 3, 1)).clip(0, 1)
                else: q = Part(V + (23.25, 0, 0), q.F, q.N, 'any'); q.C = np.tile(c, (len(q.F), 3, 1)).clip(0, 1)
                out.append(lit(q, .95))
    out += [lit(col(tube([(23.25, 18.15, z) for z in (-1.5, 1.5)], .42, 'any', 8), (.58, .22, .15)), .95), lit(col(rbox((28.6, 16.0, 0), (1.7, 4.0, 1.7), .05, 'any'), (.50, .31, .24)), .95)]
    for y in range(8):
        for i in range(3):
            for s in (-1, 1): out.append(lit(col(rbox((28.0 + .58 * i + (.14 if y % 2 else -.1), 14.3 + .45 * y, s * .83), (.52, .38, .16), .04, 'any'), np.array((.62, .33, .24)) * g.uniform(.78, 1.15)), .95))
    return out + [lit(col(rbox((28.6, 18.0, 0), (2.1, .4, 2.1), .08, 'stone'), (.6, .56, .5)), .95)] + [lit(col(lathe([(18.1, .36), (18.9, .30), (19.0, .38), (19.1, .36), (19.1, .24)], 'any', 10, 'y', (28.6 + s * .42, 0, 0), 35), (.70, .36, .24)), .95) for s in (-1, 1)]
def stairs():      # nine steps from x = -15 to -24, landing 7.2 high, door; red runner
    out = [lit(col(rbox((-25.2, 3.55, 0), (2.4, 7.1, 5.3), .06, 'paint'), WHT), .95)]
    for i in range(9):
        x, h = -(15.5 + i), (i + 1) * .8; out += [lit(col(_bx((x, h / 2 - .06, 0), (1.0, h - .12, 4.9), 'paint', skip=('-y',)), (.90, .87, .81)), .95), lit(col(rbox((x + .06, h - .07, 0), (1.16, .16, 5.3), .05, 'paint'), WHT), .95), lit(rbox((x + .08, h + .03, 0), (1.18, .08, 2.7), .03, 'velv'), .95), lit(_bx((x + .56, h - .42, 0), (.08, .78, 2.7), 'velv', skip=('-x',)), .95), lit(lathe([(-1.6, 0), (-1.6, .08), (1.6, .08), (1.6, 0)], 'brass', 6, 'z', (x - .42, h + .10, 0)), 1)]
        out += [lit(col(_bx((x + .55, h - .42, 0), (.04, .5, 4.4), 'paint', skip=('-x',)), (.82, .78, .70)), 1)]
    out += [lit(rbox((-25.2, 7.16, 0), (2.3, .1, 2.7), .03, 'velv'), .95), lit(col(rbox((-25.2, 7.05, 0), (2.7, .2, 5.6), .06, 'paint'), WHT), .95)]
    for s in (-1, 1):
        out += [lit(col(lathe([(0, .12), (.3, .12), (.36, .2), (.5, .11), (1.0, .20), (1.4, .10), (2.1, .09), (2.25, .16), (2.4, .1), (2.7, .1)], 'paint', 8, 'y', (-(15.5 + i), (i + 1) * .8, s * 2.35), 50), WHT), .95) for i in range(10)]
        out += [lit(tube([(-14.9, 3.5, s * 2.35), (-15.6, 3.75, s * 2.35), (-23.9, 10.4, s * 2.35), (-24.7, 10.85, s * 2.35), (-26.2, 10.85, s * 2.35)], .25, 'dark', 9, round_=.6), .95), lathe([(0, .62), (.5, .62), (.6, .42), (2.9, .36), (3.1, .55), (3.5, .55), (3.6, .3)], 'darky', 12, 'y', (-14.95, 0, s * 2.35), 35), lit(lathe([(3.55, .28), (3.75, .34), (4.2, .62), (4.65, .52), (4.95, .14), (5.2, 0)], 'gilt', 14, 'y', (-14.95, 0, s * 2.35), 60), .95)]
        for i in range(4): x, h = -(16.7 + 2.2 * i), (1.6 + 2.2 * i * .8) - .55; out.append(lit(tube([(x - .75, .45, s * 2.48), (x + .75, .45, s * 2.48), (x + .75, h - .35, s * 2.48), (x - .75, h + .75, s * 2.48)], .08, 'gilt', 5, True), .95))
    # frame and door leaf, a little open
    out += [lit(col(rbox((-25.65, 11.3, z), (.55, 8.1, .6), .08, 'paint'), WHT), .95) for z in (-1.65, 1.65)] + [lit(col(rbox((-25.65, 15.5, 0), (.62, .6, 4.1), .08, 'paint'), WHT), .95), lit(stack([(15.75, 2.0, .32, -.32), (16.0, 2.2, .45, -.45), (16.3, 2.35, .55, -.55), (16.4, 2.35, .55, -.55)], 'gilt').moved(rot('y', PI / 2), (-25.65, 0, 0)), .95)]
    D = [lit(col(rbox((0, 11.2, 1.3), (.2, 7.8, 2.6), .05, 'paint'), (.17, .42, .36)), .95)] + [lit(col(rbox((s * .12, y, 1.3 + z), (.1, h, .85), .04, 'paint'), (.24, .52, .45)), .95) for s in (-1, 1) for y, h in ((13.4, 2.6), (10.6, 2.0), (8.5, 1.4)) for z in (-.55, .55)] + [lit(ball((s * .28, 10.9, 2.3), .20, 'brass', 8, 6), .95) for s in (-1, 1)]; return out + at(D, -25.5, 0, -1.3, ry=.55)
def streetlamp():      # cast iron post with lantern, 13 high; the flame's halo at y = 10.4 comes from the game
    c = (.17, .34, .25); out = [col(fluted([(0, 1.15, 0), (.3, 1.15, 0), (.45, .9, 0), (1.3, .75, .05), (1.5, .85, 0), (1.7, .5, 0), (2.6, .34, .06), (8.0, .27, .06), (8.2, .48, 0), (8.4, .30, 0), (8.9, .3, 0)], 'paint', 32, 8, ang=35), c), col(lit(tube([(-1.5, 8.0, 0), (1.5, 8.0, 0)], .12, 'paint', 7), .95), c)] + [col(lit(ball((s * 1.55, 8.0, 0), .22, 'paint', 8, 6), .95), c) for s in (-1, 1)]
    q = lambda r, y: [(r * cos(a), y, r * sin(a)) for a in (PI / 4, 3 * PI / 4, 5 * PI / 4, 7 * PI / 4)]; out += [lit(loft([q(.75, 9.45), q(1.15, 11.35)], 'glow', 20), 1), lit(col(loft([q(.5, 8.8), q(.92, 9.2), q(.92, 9.4), q(.8, 9.5)], 'paint', 20), c), .95), lit(col(loft([q(1.4, 11.3), q(1.45, 11.5), q(.75, 12.25), q(.5, 12.35), q(.42, 12.7), q(.2, 12.8)], 'paint', 20), c), .95), lit(ball((0, 12.95, 0), .22, 'brass', 8, 6), .95)]
    for k in range(4): a = PI / 4 + k * PI / 2; out += [lit(col(tube([(.80 * cos(a), 9.4, .80 * sin(a)), (1.20 * cos(a), 11.4, 1.20 * sin(a))], .09, 'paint', 5), c), .95)]
    return out + [lit(col(tube([(s * .3, 7.0, 0), (s * .95, 7.1, 0), (s * 1.1, 7.6, 0), (s * .7, 7.8, 0)], .08, 'paint', 5), c), .95) for s in (-1, 1)]


# ------------------------------------------------------------------ in front of the arch
def stanchion(): return [lathe([(0, 1.05), (.12, 1.1), (.25, 1.0), (.4, .45), (.7, .28), (.9, .22), (3.0, .22), (3.05, .36), (3.3, .36), (3.35, .24), (3.5, .24)], 'brass', 18, 'y', angle=35), ball((0, 3.75, 0), .43, 'brass', 14, 9)] + [lit(tube([(s * .3, 3.2, 0), (s * .55, 3.35, 0), (s * .6, 3.15, 0)], .07, 'brass', 5), .95) for s in (-1, 1)]
def trapsign():      # stand and frame; the lettering hangs in it at z = .17
    out = [lathe([(0, 1.5), (.15, 1.55), (.35, 1.3), (.5, .4), (.8, .22), (5.9, .2), (6.0, .3)], 'brass', 18, 'y', angle=35), rbox((0, 7.6, 0), (6.4, 3.3, .26), .06, 'black')]; out.append(lit(tube([(-3.25, 5.95, .1), (3.25, 5.95, .1), (3.25, 9.25, .1), (-3.25, 9.25, .1)], .19, 'gilt', 8, True), .95))
    return out + [lit(ball((x, y, .1), .30, 'gilt', 8, 6), .95) for x in (-3.25, 3.25) for y in (5.95, 9.25)] + [scroll(s * .75, 9.75, .6, .1, .14, 1.4, PI if s > 0 else 0, 1, 'gilt', 18) for s in (-1, 1)]
def cannon():      # confetti cannon lying on its side cradle, mouth towards -X, streamers coming out
    M = rot('z', -.15); P = lathe([(-3.35, 0), (-3.35, 1.05), (-3.5, 1.1), (-3.6, 1.45), (-3.45, 1.65), (-3.1, 1.6), (-2.9, 1.15), (-1.0, 1.05), (-.9, 1.2), (-.5, 1.2), (-.4, 1.1), (1.9, 1.3), (2.0, 1.45), (2.5, 1.45), (2.6, 1.2), (3.1, .8), (3.2, .3), (3.5, .35), (3.7, 0)], 'gilt', 26, 'x', angle=35); g = np.random.default_rng(2)
    out = at([P, lit(col(lathe([(-2.4, 1.13), (-2.4, 1.22), (-1.5, 1.18), (-1.5, 1.0)], 'paint', 26, 'x'), (.69, .09, .16)), .95), lit(col(lathe([(.3, 1.15), (.3, 1.27), (1.3, 1.34), (1.3, 1.2)], 'paint', 26, 'x'), (.69, .09, .16)), .95), lit(disc(1.06, .1, 'black', 18, 'x', (-3.33, 0, 0)), .95)], 0, 1.45, 0, M=M)
    for s in (-1, 1): out += [lit(lathe([(-.16, 0), (-.16, 1.05), (-.05, 1.2), (.05, 1.2), (.16, 1.05), (.16, 0)], 'dark', 18, 'z', (.9, 1.2, s * 1.65), 35), .95), lit(ball((.9, 1.2, s * 1.85), .3, 'brass', 8, 6), .95)] + [lit(_bx((.9, 1.2, s * 1.83), (1.9, .14, .05), 'brass', rot('z', k * PI / 3)), .95) for k in range(3)]
    for i, c in enumerate(((1, .82, .25), (1, .29, .69), (.48, .88, 1), (.95, .95, .98), (.69, .44, 1), (.55, .9, .3))):
        a = (i - 2.5) * .34; w = np.linspace(0, 1, 30); L = [(-3.0 - 5.6 * u * cos(a) * (1 - .12 * i % 3 * .1), max(.13, 1.2 - 1.9 * u + .5 * sin(u * 24 + i) * (1 - .4 * u) * .8), 5.6 * u * sin(a) + .5 * cos(u * 24 + i)) for u in w]; Q = np.array([[(x, y, z - .16) for x, y, z in L], [(x, y + .05, z + .16) for x, y, z in L]]); out += two(Q, 'foil', c, (0, .03, 0), 60)
    return out
def dagger():      # stage dagger along X, point at +X, hilt at -1.9; flat on the floor
    B = [(-1.5, -.26), (1.2, -.24), (1.9, 0), (1.2, .24), (-1.5, .26)]; return [lit(slab(B, .06, .22, 'steel', .1, 20), .95), lit(rbox((-1.65, .18, 0), (.28, .3, 1.5), .1, 'gilt', 2), .95), lit(lathe([(-2.9, .17), (-2.6, .22), (-2.2, .16), (-1.8, .20), (-1.7, .16)], 'darky', 10, 'x', (0, .2, 0), 60), .95), lit(ball((-3.05, .22, 0), .24, 'gilt', 10, 7), .95)] + [lit(ball((-1.65, .22, s * .8), .17, 'gilt', 8, 6), .95) for s in (-1, 1)] + [lit(col(ball((-1.65, .33, 0), .14, 'glaze', 8, 4), (.85, .1, .2)), 1)]
def skull_(x, y, z, s=1., ry=0.):      # looks towards +Z, 2.2 high
    f = Field((-1.2, 1.2), (-.2, 2.4), (-1.5, 1.4), .075); d = smin(f.ball((0, 1.35, -.15), 1.0, (.92, .92, 1.12)), f.box((0, .55, .55), (.52, .55, .5), .28), .35)
    for q in (-1, 1): d = smax(d, -f.ball((q * .40, 1.22, .92), .30, (1, 1, 1.3)), .06); d = smax(d, -f.ball((q * .95, .75, .35), .32), .15)
    d = smax(d, -np.maximum(np.abs(f.X) - .16 * np.clip((1.05 - f.Y) / .4, 0, 1), np.maximum(np.abs(f.Y - .85) - .2, .75 - f.Z)), .04); p = solid(f, d, 'any', 620, longest=.6); p.tint(lambda X, Y, Z: lay(np.tile((.92, .87, .76), (len(X), 1)), (.10, .07, .06), ((np.hypot(np.abs(X) - .40, Y - 1.22) < .30) * (Z > .3) * (Z < .92)).astype(float)))
    return at([lit(p, .95)] + [lit(col(rbox((-.42 + .14 * i, .42, 1.03 - .5 * (i / 3 - 1) ** 2 * .4), (.12, .3, .1), .03, 'any'), (.95, .91, .82)), .95) for i in range(7)], x, y, z, ry, s)
def proptable():      # table 12 x 6, top at y = 4.25, taped squares; goblet, skull, crown, sword, candlestick, book
    T_ = 4.32; out = [rbox((0, 4.05, 0), (12, .42, 6), .08, 'dark')] + [lit(rbox((0, 3.5, s * 2.6), (11, .7, .25), .05, 'dark'), .95) for s in (-1, 1)] + [rbox((x, 1.95, z), (.6, 3.9, .6), .06, 'darky') for x in (-5.4, 5.4) for z in (-2.5, 2.5)] + [lit(rbox((x, 1.0, 0), (.4, .4, 4.8), .05, 'woodz'), .95) for x in (-5.4, 5.4)] + [lit(rbox((0, 1.0, 0), (10.6, .4, .4), .05, 'dark'), .95)]
    out += [lit(col(rbox((0, 4.29, 0), (11.4, .06, 5.4), .02, 'matt'), (.92, .90, .84)), .95)] + [lit(col(_bx((x, 4.335, 0), (.10, .02, 5.4), 'matt', skip=('-y',)), (.75, .15, .15)), 1) for x in (-3.2, -1.0, 1.6, 4.0)]
    out += [lit(lathe([(0, .95), (.12, .95), (.3, .3), (.9, .18), (1.1, .34), (1.3, .2), (1.45, .5), (1.9, .92), (2.5, .98), (2.55, .92)], 'gilt', 18, 'y', (-4.3, T_, .9), 40), .95), lit(col(lathe([(2.35, .92), (2.3, 0)], 'gloss', 18, 'y', (-4.3, T_, .9)), (.35, .02, .06)), 1)]
    out += skull_(-2.0, T_, .3, 1.0, .25); a = np.linspace(0, TAU, 41)
    cr = [[(3.0 + r * cos(t), T_ + y + (.62 * max(0, cos(5 * t)) ** 1.5 if tp else 0), -.6 + r * sin(t)) for t in a] for r, y, tp in ((1.35, 0, 0), (1.42, .1, 0), (1.42, .35, 0), (1.35, .45, 0), (1.48, .8, 1), (1.40, .8, 1), (1.26, .4, 0), (1.26, 0, 0))]; p = grid_part(cr, 'gilt', 35); m = p.V[p.F].mean(1); nn = np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]]); q = m[:, 1] < T_ + .3; o = (nn[:, 0] * (m[:, 0] - 3.0) + nn[:, 2] * (m[:, 2] + .6)); k = np.hypot(m[:, 0] - 3, m[:, 2] + .6) > 1.33; out.append(lit(p if o[k].sum() > 0 else grid_part(cr, 'gilt', 35, True), .95))
    out += [lit(ball((3.0 + 1.44 * cos(t), T_ + 1.5, -.6 + 1.44 * sin(t)), .17, 'glaze', 7, 5), 1) for t in np.arange(5) * TAU / 5] + [lit(col(ball((3.0 + 1.42 * cos(t), T_ + .24, -.6 + 1.42 * sin(t)), .15, 'glaze', 7, 5), ((.85, .1, .2), (.15, .35, .85))[i % 2]), 1) for i, t in enumerate(np.arange(10) * TAU / 10)] + [lit(col(ball((3.0, T_ + .5, -.6), 1.22, 'cloth', 12, 6, (1, .8, 1)), RED), .95)]
    out += [p for p in at(dagger(), .9, T_ - .02, 2.0, ry=.08, s=1.25)] + [lit(p, .95) for p in at([col(rbox((0, .3, 0), (1.8, .6, 2.4), .08, 'paint'), (.35, .12, .10)), lit(col(rbox((.08, .3, 0), (1.72, .42, 2.3), .03, 'matt'), CREAM), 1)], .4, T_, -1.5, ry=.3)]
    out += [lit(lathe([(0, .7), (.12, .72), (.3, .25), (1.2, .16), (1.35, .4), (1.45, .42), (1.5, .2)], 'brass', 14, 'y', (-5.0, T_, -1.6), 40), .95), lit(col(lathe([(1.4, .19), (3.0, .18), (3.05, .1), (3.05, 0)], 'glaze', 10, 'y', (-5.0, T_, -1.6)), CREAM), .95)]
    return out


# ------------------------------------------------------------------ set pieces and furniture
def throne():      # rostrum 16 x 10, 2.3 high with a step at -X; carved throne facing +Z
    out = [lit(rbox((0, 1.05, 0), (16, 2.1, 10), .08, 'dark'), .95), lit(rbox((0, 2.16, 0), (16.4, .2, 10.4), .06, 'gilt'), .95), lit(rbox((0, 2.27, 0), (15.6, .12, 9.6), .04, 'velv'), .95), lit(rbox((-8.8, .5, 0), (1.8, 1.0, 10), .06, 'dark'), .95), lit(rbox((-8.8, 1.02, 0), (1.7, .1, 4.4), .03, 'velv'), .95)]
    out += [lit(tube([(x - 1.6, .5, 5.06), (x + 1.6, .5, 5.06), (x + 1.6, 1.65, 5.06), (x - 1.6, 1.65, 5.06)], .1, 'gilt', 5, True), .95) for x in (-5.4, -1.8, 1.8, 5.4)]
    y0 = 2.33; T_ = [lit(rbox((0, 2.0, .1), (5.0, .8, 4.4), .15, 'gilt', 2), .95), lit(rbox((0, 2.65, .3), (4.3, .9, 3.9), .4, 'velv', 3), .95)]
    for sx in (-1, 1):
        T_ += [lit(lathe([(0, .35), (.25, .55), (.6, .5), (.8, .28), (1.3, .5), (1.7, .55), (1.75, .3)], 'gilt', 12, 'y', (sx * 2.2, 0, z), 45), .95) for z in (2.0, -1.8)]
        T_ += [lit(lathe([(2.2, .3), (2.5, .42), (3.2, .26), (3.8, .4), (4.1, .3)], 'gilt', 10, 'y', (sx * 2.4, 0, 1.9), 45), .95), lit(tube([(sx * 2.4, 4.3, 2.4), (sx * 2.45, 4.5, 1.5), (sx * 2.4, 4.2, -.4), (sx * 2.3, 4.4, -2.0)], [.42, .34, .30, .30], 'gilt', 9), .95), lit(ball((sx * 2.4, 4.2, 2.55), .55, 'gilt', 12, 8), .95), lit(tube([(sx * 2.4, 4.62, 1.5), (sx * 2.38, 4.45, -.6)], [.30, .30], 'velv', 8), .95)]
        T_ += [lit(lathe([(1.6, .4), (6.6, .34), (6.8, .5), (7.4, .5), (7.6, .32), (8.0, .30)], 'gilt', 12, 'y', (sx * 2.35, 0, -2.1), 40), .95), lit(lathe([(8.0, .3), (8.2, .42), (8.7, .72), (9.3, .5), (9.7, .15), (9.9, 0)], 'brass', 14, 'y', (sx * 2.35, 0, -2.1), 60), .95), scroll(sx * 1.35, 9.1, .85, -2.0, .24, 1.4, 0 if sx > 0 else PI, sx, 'gilt', 20)]
    arch = lambda w, y1, h, n=13: [(-w, 2.4), (w, 2.4)] + [(w * cos(a), y1 + h * sin(a)) for a in np.linspace(0, PI, n)]; T_ += [lit(extr(arch(2.35, 7.4, 1.7), -2.5, -1.8, 'gilt', None, 30), .95), lit(extr(arch(1.95, 7.1, 1.45), -1.85, -1.55, 'velv', None, 30), .95)] + [lit(ball((x, y, -1.52), .14, 'brass', 6, 4), 1) for y in (4.6, 5.9, 7.2) for x in ((-1, 0, 1) if y != 5.9 else (-1.4, -.5, .5, 1.4))]
    a = np.linspace(0, TAU, 31); cr = lit(loft([[(1.15 * k * cos(t), 9.0 + y, -2.1 + .55 * k * sin(t)) for t in a[:-1]] for y, k in ((0, 1), (.25, 1.05), (.5, .95))], 'gilt', 40), .95); T_ += [cr] + [lit(tube([(1.05 * cos(t), 9.45, -2.1 + .5 * sin(t)), (1.3 * cos(t), 10.4, -2.1 + .6 * sin(t))], [.26, .08], 'gilt', 6), .95) for t in np.arange(6) * TAU / 6 + .3] + [lit(ball((1.3 * cos(t), 10.5, -2.1 + .6 * sin(t)), .17, 'glaze', 7, 5), 1) for t in np.arange(6) * TAU / 6 + .3]
    return out + at(T_, 0, y0, 0)
def gpiano():      # concert grand, keyboard at -X, lid open towards +Z; 9 high with the lid
    O = [(-6.2, -2.7), (7.6, -2.7), (8.4, -2.3), (8.6, -1.4), (8.2, -.5), (7.2, .0), (5.6, .25), (4.0, .8), (2.6, 1.7), (1.4, 2.4), (.2, 2.65), (-1.2, 2.7), (-6.2, 2.7)]; I = [(1.2 + (x - 1.2) * .955, z * .90 - .0) for x, z in O]; out = [lit(slab(O, 3.5, 5.3, 'gloss', .06, 25), .95), lit(wall(O, I, 5.2, 5.95, 'gloss'), .95)]
    out += [lit(slab([(-1.8 + (x + 1.8) * .93 if x > -1.8 else max(x, -4.0), z * .86) for x, z in O], 5.28, 5.42, 'gilt', .04), 1)] + [lit(_bx((-3.6 + L / 2, 5.48, z), (L, .02, .035), 'steel', skip=('-y',)), 1) for z in np.linspace(-2.2, 2.0, 26) for L in [min(11.2, 10.9 - 7.6 * sm(-1.4, 2.4, z))]] + [lit(col(rbox((-3.75, 5.55, 0), (.4, .25, 4.6), .06, 'matt'), (.6, .1, .1)), 1)]
    # keyboard
    out += [lit(rbox((-7.0, 4.05, 0), (1.9, .55, 5.4), .1, 'gloss'), .95), lit(col(_bx((-7.05, 4.36, 0), (1.35, .1, 4.8), 'glaze', skip=('-y',)), (.96, .95, .91)), 1)] + [lit(col(_bx((-7.05, 4.415, -2.4 + 4.8 * i / 29), (1.35, .015, .022), 'any', skip=('-y',)), (.35, .34, .33)), 1) for i in range(1, 29)] + [lit(_bx((-6.80, 4.47, -2.4 + 4.8 * (i + 1) / 29), (.85, .16, .09), 'gloss', skip=('-y',)), 1) for i in range(28) if i % 7 not in (2, 6)] + [lit(rbox((-7.0, 4.5, s * 2.62), (1.9, .5, .25), .08, 'gloss'), .95) for s in (-1, 1)] + [lit(rbox((-6.0, 4.9, 0), (.3, 1.0, 5.3), .08, 'gloss'), .95)]
    out += [lit(rbox((-5.2, 6.75, 0), (.14, 1.7, 3.2), .05, 'gloss', 1, rot('z', .35)), .95), lit(col(rbox((-5.33, 6.8, -.72), (.05, 1.3, 1.35), .02, 'matt', 1, rot('z', .35)), WHT), 1), lit(col(rbox((-5.33, 6.8, .72), (.05, 1.3, 1.35), .02, 'matt', 1, rot('z', .35)), WHT), 1)]
    A = .72; M = rot('x', -A); L_ = [lit(slab([(max(x, -3.2) + .08, z + 2.7) for x, z in O], 0, .2, 'gloss', .05, 25), .95)]; out += at(L_, 0, 5.98, -2.7, M=M); out += [lit(rbox((-4.7, 6.05, 0), (2.8, .16, 5.4), .05, 'gloss'), .3) if 0 else lit(tube([(1.0, 5.6, 2.2), (.8, 5.98 + 4.5 * sin(A), -2.7 + 4.5 * cos(A))], .10, 'gloss', 6), .95)] + [lit(lathe([(-.35, .14), (.35, .14)], 'brass', 7, 'x', (x, 6.0, -2.75)), 1) for x in (-2.0, 2.4, 6.4)]
    for x, z in ((-5.3, -2.0), (-5.3, 2.0), (6.8, -1.3)): out += [fluted([(.55, .26, 0), (.7, .32, 0), (2.4, .50, .04), (2.8, .62, 0), (3.1, .45, 0), (3.6, .7, 0)], 'gloss', 24, 8, 'y', (x, 0, z), 40), lit(lathe([(-.12, 0), (-.12, .3), (.12, .3), (.12, 0)], 'brass', 10, 'z', (x, .3, z), 30), .95), lit(rbox((x, .55, z), (.4, .2, .5), .06, 'brass'), .95)]
    out += [lit(tube([(-4.2, 3.6, s * .5), (-4.4, 2.2, s * .7), (-4.2, .8, s * .5)], .12, 'gloss', 6), .95) for s in (-1, 1)] + [lit(rbox((-4.3, .7, 0), (.5, .35, 1.5), .08, 'gloss'), .95)] + [lit(rbox((-4.75, .5, z), (.8, .09, .2), .04, 'brass'), .95) for z in (-.4, 0, .4)]
    # stool
    return out + [lit(rbox((-9.4, 2.55, 0), (1.9, .6, 3.6), .25, 'velv', 3), .95), rbox((-9.4, 2.15, 0), (1.8, .4, 3.5), .06, 'gloss')] + [lit(ball((-9.4 + x, 2.84, z), .1, 'gloss', 5, 3), 1) for x in (-.45, .45) for z in (-1.1, 0, 1.1)] + [lathe([(0, .14), (2.0, .24)], 'gloss', 8, 'y', (-9.4 + x, 0, z)) for x in (-.7, .7) for z in (-1.5, 1.5)]
def ghostl():      # bare bulb on a stand; the bulb comes from the game at y = 10.2
    out = [lathe([(0, 1.35), (.25, 1.4), (.5, 1.1), (.65, .35), (1.0, .28), (1.05, .18), (9.0, .18), (9.05, .45), (9.35, .5), (9.45, .3)], 'iron', 20, 'y', angle=35)] + [lit(lathe([(9.05, .52), (9.15, .56), (9.25, .52)], 'brass', 16, 'y'), .95)]
    for k in range(6): a = k * PI / 3; out.append(lit(tube([(.5 * cos(a), 9.15, .5 * sin(a)), (1.1 * cos(a), 9.7, 1.1 * sin(a)), (1.2 * cos(a), 10.3, 1.2 * sin(a)), (.85 * cos(a), 11.0, .85 * sin(a)), (0, 11.4, 0)], .055, 'steel', 5), .95))
    return out + [lit(tube([(r * cos(a), y, r * sin(a)) for a in np.linspace(0, TAU, 19)[:-1]], .05, 'steel', 4, True), .95) for y, r in ((9.75, 1.12), (10.45, 1.18))] + [lit(tube([(0, 11.4, 0), (-.15, 11.7, 0), (0, 11.9, 0), (.15, 11.7, 0)], .05, 'steel', 5, True), .95), lit(tube([(.9, .35, .2), (2.0, .12, .5), (3.4, .12, -.3), (5.2, .12, .4), (7.0, .12, -.2)], .11, 'black', 5), .95)]
def chaise():      # chaise longue 12 long, head at -X, back rest along -Z
    f = Field((-7.4, 6.6), (.9, 6.6), (-2.9, 2.8), .15); X, Y, Z = f.X, f.Y, f.Z; d = f.box((.2, 2.35, .1), (5.9, .95, 2.2), .55); head = chain(f, [(-5.2, 2.4, 0, .75), (-6.1, 4.2, 0, .7), (-6.6, 5.3, 0, .72)], .5); head = np.minimum.reduce([np.sqrt(np.maximum(np.abs(Z) - 2.0, 0) ** 2 + np.maximum(np.hypot(X - x, Y - y) - (r - .3), 0) ** 2) - .3 for x, y, r in ((-5.4, 2.8, .95), (-5.75, 3.6, .8), (-6.1, 4.4, .72), (-6.4, 5.2, .85))]); d = smin(d, head, .5)
    top = 4.9 - 2.2 * sm(-5, 4.2, X) + .35 * np.sin(np.clip((X + 5) / 9, 0, 1) * TAU); b = np.maximum(np.maximum(np.abs(Z + 2.0) - .42, np.maximum(Y - top, 1.8 - Y)), np.maximum(-6.2 - X, X - 4.4)); d = smin(d, b - .12, .3); but = [(x, y) for x, y in ((-4.4, 4.1), (-3.0, 3.7), (-1.6, 3.7), (-.2, 3.5), (1.2, 3.3))]
    for x, y in but: d = d + .14 * np.exp(-((X - x) ** 2 + (Y - y) ** 2) / .12) * (Z > -2.2) * (Z < -1.0)
    d = d + .03 * np.cos(X * 4.2) * (np.abs(Z - .1) < 1.9) * (X > -4.4) * (Y > 3.0) * (Y < 3.7); out = [solid(f, d, 'velv', 2400, sym=False, longest=1.6)]; out += [lit(ball((x, y, -1.42), .13, 'brass', 6, 4), 1) for x, y in but]
    out += [lit(rbox((.2, 1.5, .1), (11.8, .45, 4.5), .12, 'gilt', 2), .95)] + [lit(tube([(x, 1.5, z), (x + .35 * np.sign(x), .9, z * 1.05), (x + .1 * np.sign(x), .4, z), (x + .45 * np.sign(x), .12, z * 1.06)], [.36, .30, .17, .24], 'gilt', 8), .95) for x in (-5.0, 5.4) for z in (-1.8, 2.0)] + [scroll(-6.4, 5.2, .75, 2.25, .15, 1.4, 0, 1, 'gilt', 18)]
    P = np.array([[(-6.2 + .5 * u, 5.95 - .35 * u + .0, z) for z in np.linspace(-1.4, 1.4, 5)] for u in (0, 1)]); q = rbox((0, 0, 0), (2.6, 1.0, 2.6), .48, 'cloth', 3); return out + at([lit(col(q, (.82, .66, .32)), .95)] + [lit(p, .95) for s in (-1, 1) for u in (-1, 1) for p in [ball((s * 1.25, 0, u * 1.25), .22, 'gilt', 6, 5)]], -3.9, 3.95, .5, M=rot('y', .5) @ rot('z', -.7))
def costume(k):      # garment on a hanger, seen from the side: width along Z, 7 long below y = 0
    C = [RED, (.18, .31, .56), (.86, .68, .32), (.18, .43, .24), (.93, .90, .94), (.36, .17, .43), (.10, .10, .12)][k]; T2 = [GOLD, WHT, RED, GOLD, (.95, .55, .70), GOLD, WHT][k]
    prof = [[(-.35, .35, .22), (-.6, 1.25, .32), (-1.0, 1.42, .36), (-2.6, .88, .34), (-3.0, .92, .36), (-4.4, 1.35, .55), (-6.8, 1.85, .72)], [(-.35, .35, .22), (-.6, 1.3, .32), (-1.2, 1.5, .36), (-3.4, 1.55, .42), (-7.0, 1.8, .55)], [(-.35, .4, .22), (-.6, 1.3, .32), (-1.0, 1.45, .40), (-2.6, 1.15, .40), (-4.0, 1.3, .42), (-4.2, 1.3, .42), (-6.0, 1.2, .38)]][k % 3]; t = np.linspace(0, TAU, 33)[:-1]; n = 10; y = np.linspace(prof[0][0], prof[-1][0], n); a = [np.interp(-y, [-p[0] for p in prof], [p[i] for p in prof]) for i in (1, 2)]
    rows = [[(w * (1 + .16 * u * cos(8 * q + k)) * sin(q), h - .12 * u * cos(8 * q + k), v * (1 + .10 * u * cos(8 * q + k)) * cos(q)) for q in t] for h, v, w, u in zip(y, a[0], a[1], np.linspace(0, 1, n))]; p = lit(loft(rows, 'cloth', 50), .95); lo = prof[-1][0]; C, T2 = np.array(C, float), np.array(T2, float)
    p.tint(lambda X, Y, Z: lay(lay(np.tile(C, (len(X), 1)), T2, ((Y < lo + .75)).astype(float)), T2, ((np.abs(Z) < .22) * (Y > lo + 1.5)).astype(float) if k % 3 else ((np.abs(Y + 2.8) < .22)).astype(float))); out = [p]
    if k % 3: out += [lit(col(tube([(0, -.75, s * 1.15), (.12, -1.9, s * 1.62), (.05, -3.4, s * 1.72), (.08, -4.3, s * 1.6)], [.30, .32, .27, .34], 'cloth', 8), C), .95) for s in (-1, 1)] + [lit(col(lathe([(-.22, .36), (.22, .37)], 'cloth', 8, 'y', (.08, -4.3, s * 1.6)), T2), .95) for s in (-1, 1)]
    else: out += [lit(col(ball((0, -.85, s * 1.2), .5, 'cloth', 9, 6, (.85, .8, 1)), C), .95) for s in (-1, 1)]
    return out + [lit(tube([(0, -.45, -1.2), (0, -.1, 0), (0, -.45, 1.2)], .08, 'wood', 5), .95), lit(tube([(0, -.1, 0), (0, .25, 0), (0, .45, .18), (0, .62, 0), (0, .45, -.2)], .05, 'steel', 5), .95)]
def crail():      # costume rail 14 long along X on castors, bar at y = 9, seven costumes
    out = [lit(tube([(-7, .55, 0), (-7, 9.0, 0), (7, 9.0, 0), (7, .55, 0)], .2, 'steel', 9, round_=.6), .95), lit(tube([(-7, 1.0, 0), (7, 1.0, 0)], .15, 'steel', 7), .95)]
    for s in (-1, 1): out += [lit(tube([(s * 7, .6, -1.8), (s * 7, .6, 1.8)], .2, 'steel', 8), .95)] + [lit(lathe([(-.13, 0), (-.13, .3), (.13, .3), (.13, 0)], 'black', 10, 'x', (s * 7, .3, z), 30), .95) for z in (-1.7, 1.7)]
    for k in range(7): out += at(costume(k), -5.4 + k * 1.8, 8.62, 0, ry=.10 * (k % 3 - 1), s=1.0)
    return out + [lit(col(lathe([(0, 1.5), (.12, 1.5), (.25, .85), (1.5, .75), (1.7, .5), (1.72, 0)], 'cloth', 18, 'y', (-3.0, 9.15, 0), 40), (.12, .11, .13)), .95), lit(col(lathe([(.25, .87), (.55, .85)], 'cloth', 18, 'y', (-3.0, 9.15, 0)), RED), 1)]
def easel():      # stands at the origin; the poster (5.6 x 8.4) hangs at y = 7.6, z = .8, leaning back by .12
    M = rot('x', -.12); out = [lit(rbox((s * 2.3, 5.2, .45), (.42, 10.6, .3), .05, 'woody', 1, rot('z', s * .09) @ M), .95) for s in (-1, 1)] + [lit(rbox((0, 4.9, -1.5), (.42, 10.3, .3), .05, 'woody', 1, rot('x', .22)), .95), lit(rbox((0, 9.9, -.35), (3.2, .5, .3), .05, 'wood'), .95), lit(rbox((0, 3.15, 1.05), (6.6, .3, .9), .06, 'wood'), .95), lit(rbox((0, 3.4, 1.45), (6.6, .4, .16), .05, 'wood'), .95)]
    F = [lit(tube([(-2.9, -4.3, 0), (2.9, -4.3, 0), (2.9, 4.3, 0), (-2.9, 4.3, 0)], .22, 'gilt', 7, True), .95), lit(rbox((0, 0, -.16), (5.8, 8.6, .14), .04, 'black'), .95)] + [lit(ball((x, y, .05), .34, 'gilt', 8, 6), .95) for x in (-2.9, 2.9) for y in (-4.3, 4.3)]; return out + at(F, 0, 7.6, .8, M=M)
def pencil():      # drawing pencil along X, 17 long, axis at y = 0, point at +8.95; paint in the instance's colour
    q = [(.42 * cos(a), .42 * sin(a)) for a in np.arange(6) * PI / 3]; out = [lit(loft([[(x, y, z) for y, z in q] for x in (-6.5, 6.4)], 'dyep', 20), .95)]; t = np.arange(18) * TAU / 18
    out += [lit(col(loft([[(6.4 + (.32 * abs(sin(3 * a)) if i == 0 else 0) if i == 0 else 8.3, r * cos(a), r * sin(a)) for a in t] for i, r in ((0, .40), (1, .13))], 'any', 50), (.90, .76, .58)), .95), lit(col(lathe([(8.25, .135), (8.95, .02), (8.95, 0)], 'any', 8, 'x'), (.13, .13, .14)), 1)]
    return out + [lit(lathe([(-7.6, .43), (-7.5, .47), (-7.4, .43), (-7.2, .47), (-7.0, .43), (-6.8, .47), (-6.6, .43), (-6.45, .45), (-6.45, .3)], 'brass', 14, 'x'), .95), lit(col(lathe([(-8.5, 0), (-8.5, .30), (-8.35, .41), (-7.55, .42)], 'matt', 14, 'x', angle=50), (.90, .52, .52)), .95)]
def scalpel():      # along X, blade towards -X; y = 0 on the floor, 10 long; middle of the handle at the origin
    H = [(-3.4, -.22), (-2.6, -.40), (3.0, -.40), (3.6, -.25), (3.6, .25), (3.0, .40), (-2.6, .40), (-3.4, .22)]; return [lit(slab(H, .08, .42, 'steel', .1, 25), .95)] + [lit(_bx((-1.6 + .3 * i, .425, 0), (.10, .03, .6), 'iron', skip=('-y',)), 1) for i in range(12)] + [lit(slab([(-6.4, .02), (-5.6, -.38), (-4.0, -.36), (-2.9, -.16), (-2.9, .16), (-4.0, .38), (-5.2, .40)], .14, .26, 'steel', .05, 20), .95), lit(col(rbox((2.4, .43, 0), (1.0, .03, .5), .01, 'any'), (.2, .45, .75)), 1)]


# ------------------------------------------------------------------ footlights and pit
def footshell():      # tin shell reflector behind a footlight bulb: open towards -Z, bulb at (0, .32, -.35)
    a = np.linspace(0, PI, 15); R = lambda k, z, d: [((1.02 * k * (1 + .07 * cos(8 * t))) * cos(t), .98 * k * (1 + .07 * cos(8 * t)) * sin(t), z) for t in a]; P = [R(.05, .10, 0), R(.6, -.02, 0), R(1, -.42, 0)]; return [face(P, 'brass', 50, (0, 0, -1), .95), face([[(x, y, z + .06) for x, y, z in r] for r in P], 'iron', 50, (0, 0, 1), .95)]
def pchair():      # bentwood chair, seat 2.1 at y = 2.1, back at +Z, 4.7 high
    c = (.23, .13, .09); out = [col(lathe([(1.95, .9), (2.0, 1.05), (2.15, 1.05), (2.2, .9), (2.2, 0)], 'paint', 14, 'y', angle=40), c)]; out += [col(tube([(x * .75, 2.0, z * .7), (x * .95, 0, z * .95)], [.12, .09], 'paint', 5), c) for x in (-1, 1) for z in (-1,)]
    out += [col(tube([(-1.0, 0, 1.05), (-.85, 2.0, .85), (-.85, 3.8, 1.15), (-.5, 4.6, 1.3), (.5, 4.6, 1.3), (.85, 3.8, 1.15), (.85, 2.0, .85), (1.0, 0, 1.05)], .12, 'paint', 5), c), col(tube([(-.42, 2.1, .85), (-.4, 3.6, 1.1), (0, 4.0, 1.18), (.4, 3.6, 1.1), (.42, 2.1, .85)], .09, 'paint', 4), c)]; return [lit(p, .9) for p in out]
def mstand():      # orchestra stand, desk at y = 4.6 tilted towards the player at +Z, sheets on it
    M = rot('x', -.35); out = [lathe([(.5, .10), (4.0, .08)], 'iron', 6, 'y')] + [lit(tube([(0, .8, 0), (.75 * cos(a), .08, .75 * sin(a))], .07, 'iron', 4), .95) for a in (.5, 2.6, 4.7)]; q = [lit(rbox((0, 0, 0), (2.3, 1.6, .08), .03, 'iron'), .95), lit(_bx((0, -.78, .16), (2.3, .06, .3), 'iron'), .95)] + [lit(col(_bx((s * .52, .06, .06), (.98, 1.35, .03), 'matt', skip=('-z',)), (.95, .93, .86)), 1) for s in (-1, 1)] + [lit(col(_bx((s * .52, .5 - .28 * i, .08), (.8, .07, .01), 'matt', skip=('-z',)), (.35, .34, .33)), 1) for s in (-1, 1) for i in range(4)]
    return out + at(q, 0, 4.65, 0, M=M @ rot('y', 0))
def timp():      # kettle drum 5.4 across, skin at y = 4.5
    out = [lathe([(.9, 0), (1.0, .6), (1.6, 1.5), (2.4, 2.2), (3.6, 2.55), (4.1, 2.58)], 'copper', 26, 'y', angle=70), lathe([(3.95, 2.62), (4.05, 2.78), (4.35, 2.78), (4.5, 2.70), (4.52, 2.55)], 'steel', 26, 'y', angle=40), lit(col(lathe([(4.5, 2.58), (4.54, 1.5), (4.54, 0)], 'any', 26, 'y'), (.94, .91, .84)), .95)]
    for i in range(6): a = i * TAU / 6; x, z = 2.85 * cos(a), 2.85 * sin(a); out += [lit(tube([(x, 2.9, z), (x, 4.5, z)], .09, 'steel', 5), .95), lit(tube([(x - .28 * sin(a), 4.72, z + .28 * cos(a)), (x + .28 * sin(a), 4.72, z - .28 * cos(a))], .08, 'steel', 5), .95), lit(tube([(x, 4.4, z), (x, 4.75, z)], .07, 'steel', 5), .95)]
    out += [lit(tube([(2.1 * cos(a), 2.3, 2.1 * sin(a)), (2.4 * cos(a), .9, 2.4 * sin(a)), (2.0 * cos(a), .1, 2.0 * sin(a))], .15, 'steel', 6), .95) for a in (.5, 2.6, 4.7)]; return out + [lit(tube([(-1.4, 4.62, .6), (1.6, 4.66, -.3)], .07, 'wood', 5), 1), lit(col(ball((1.75, 4.74, -.35), .26, 'cloth', 8, 6), CREAM), 1)]
def harp():      # concert harp 12.6 high, column at -X, sound box at +X
    out = [rbox((-.1, .45, 0), (4.0, .9, 2.6), .25, 'gilt', 2), fluted([(.9, .75, 0), (1.3, .75, 0), (1.5, .45, .05), (10.4, .40, .05), (10.6, .62, 0), (11.0, .5, 0), (11.3, .85, .08), (12.0, .9, .08), (12.3, .6, 0), (12.6, 0, 0)], 'gilt', 40, 10, 'y', (-1.7, 0, 0), 40)]
    N = [(-1.7, 11.6, 0), (-.6, 12.0, 0), (.4, 11.3, 0), (1.1, 10.2, 0), (2.0, 9.7, 0), (3.0, 10.0, 0), (3.6, 9.9, 0)]; t = np.linspace(0, 1, 22); R = np.array(N); w = np.linspace(0, 1, 7); C = np.stack([np.interp(t, w, R[:, i]) for i in range(3)], 1)
    for _ in range(3): C[1:-1] = (C[:-2] + 2 * C[1:-1] + C[2:]) / 4
    out += [lit(tube([tuple(c) for c in C], [.55, .5, .42, .42, .5], 'gilt', 9), .95)]; b0, b1 = np.array((1.2, .8, 0)), np.array((3.5, 10.0, 0)); d = b1 - b0; u = np.array((d[1], -d[0], 0)) / np.linalg.norm(d); out += [lit(loft([[tuple(b0 + d * s + u * r * .75 * max(cos(a), -.25) + np.array((0, 0, 1)) * r * sin(a)) for a in np.arange(12) * TAU / 12] for s, r in ((0, 1.35), (.5, .95), (1, .5))], 'dark', 40), .95)]
    out += [lit(col(tube([tuple(b0 + d * (.06 + .88 * s) - u * .3), tuple(np.array([np.interp(1 - s, [0, 1], [C[-2][i], C[2][i]]) for i in range(3)]) * 0 + C[int(2 + s * 18)] - (0, .3, 0))], .035, 'steel', 3, caps=False), ((.9, .2, .2) if i % 7 == 0 else (.15, .2, .5) if i % 7 == 3 else (.95, .93, .86))), 1) for i, s in enumerate(np.linspace(0, 1, 22))]; return out
def podium():      # conductor's platform 5 x 4, 1.6 high, brass rail behind (+Z), his desk in front
    return [rbox((0, .75, 0), (5, 1.5, 4), .08, 'dark'), lit(rbox((0, 1.55, 0), (4.9, .12, 3.9), .04, 'velv'), .95), lit(rbox((0, .35, 2.4), (2.6, .7, 1.0), .06, 'dark'), .95), lit(tube([(-2.3, 1.5, 1.8), (-2.3, 4.6, 1.8), (2.3, 4.6, 1.8), (2.3, 1.5, 1.8)], .13, 'brass', 8, round_=.5), .95), lit(tube([(-2.3, 3.1, 1.8), (2.3, 3.1, 1.8)], .09, 'brass', 6), .95)] + [lit(tube([(x, .1, 2.02), (x, 1.4, 2.02)], .06, 'gilt', 4), .95) for x in (-2, 2)]
def seat():      # stalls seat 3.9 wide: back towards +Z, seat down; middle at the origin, foot at y = 0
    B = [(-1.85, 1.3), (1.85, 1.3), (1.85, 3.7), (1.45, 4.25), (.6, 4.5), (-.6, 4.5), (-1.45, 4.25), (-1.85, 3.7)]; out = [lit(rbox((0, 1.45, 0), (3.6, .8, 2.5), .32, 'velv', 1), .95), lit(extr(B, 1.0, 1.5, 'velv', None, 30), .95), lit(col(extr([(x * 1.05, y * 1.03 - .02) for x, y in B], 1.45, 1.56, 'paint', None, 20), (.30, .18, .10)), .95), lit(extr([(x * .93, y * .96 + .06) for x, y in B], 1.5, 1.68, 'velv', None, 30), .95)]
    return out + [lit(col(_bx((-2.05, 1.3, .3), (.3, 2.6, 2.6), 'paint', skip=('-y',)), (.30, .18, .10)), .95), lit(rbox((-2.05, 2.7, .15), (.5, .28, 2.7), .1, 'velv'), .95)]


# ------------------------------------------------------------------ apron and wings, larger things
def prompt():      # prompter's box: shell hood 3.6 across and high, open towards -Z
    n = 45; a = np.linspace(0, PI, n); e = np.linspace(0, PI / 2, 9); rr = lambda t: 1 + .06 * abs(math.sin(4.5 * t)) - .03; S = lambda k: [[(3.45 * k * rr(t) * cos(t) * (1 if 1 else 0), 3.5 * k * rr(t) * sin(t) * cos(h) + 0, 3.3 * k * sin(h) * (1 if 1 else 0)) for t in a] for h in e]; o = face(S(1), 'gilt', 45, (0, .5, 1), .95); o.tint(lambda x, y, z: np.tile(GOLD, (len(x), 1)) * (.78 + .3 * (np.abs(np.sin(4.5 * np.arctan2(y, x))) > .35))[:, None])
    i = face(S(.93), 'cloth', 60, (0, -.5, -1), .8); i = lit(col(i, (.30, .03, .06)), .8); rim = [(3.40 * rr(t) * cos(t), 3.45 * rr(t) * sin(t), -.02) for t in a]; out = [o, i, lit(tube(rim, .24, 'gilt', 7), .95), lit(lathe([(0, 3.75), (.25, 3.75), (.4, 3.5)], 'giltd', 30, 'y', angle=40, a0=-PI / 2, a1=PI / 2), .95), lit(ball((0, .45, 3.4), .55, 'gilt', 10, 7), .95)]
    return out + [lit(rbox((0, .9, .4), (3.0, .12, 1.2), .04, 'dark', 1, rot('x', .3)), .95), lit(col(rbox((0, 1.02, .4), (2.2, .1, .95), .03, 'matt', 1, rot('x', .3)), (.96, .94, .87)), 1), scroll(-2.9, .75, .7, -.15, .17, 1.4, 0, 1, 'gilt', 18), scroll(2.9, .75, .7, -.15, .17, 1.4, PI, -1, 'gilt', 18)]
def ctrunk():      # costume trunk 10 x 5.6 with its lid thrown back to -Z, clothes spilling over the front
    c = (.36, .20, .13); O = [(-5, -2.8), (5, -2.8), (5, 2.8), (-5, 2.8)]; I = [(-4.7, -2.5), (4.7, -2.5), (4.7, 2.5), (-4.7, 2.5)]; out = [lit(col(wall(O, I, .25, 4.2, 'any', 20), c), .9), lit(col(_bx((0, 2.6, 0), (9.6, .1, 5.2), 'cloth'), (.2, .1, .1)), .9)]
    out += [lit(col(rbox((x, 2.2, s * 2.86), (.7, 4.0, .16), .05, 'wood'), (.56, .38, .20)), .95) for x in (-3.4, 0, 3.4) for s in (-1, 1)] + [lit(rbox((sx * 4.95, y, sz * 2.75), (.6, .7, .6), .12, 'brass'), .95) for sx in (-1, 1) for sz in (-1, 1) for y in (.55, 3.9)] + [lit(rbox((0, 4.15, s * 2.82), (10.1, .3, .25), .05, 'brass'), .95) for s in (-1, 1)] + [lit(rbox((0, 3.5, 3.0), (1.1, 1.2, .2), .08, 'brass', 2), .95)]
    out += [lit(col(tube([(s * 5.05, 3.0, -.9), (s * 5.4, 2.6, -.5), (s * 5.4, 2.6, .5), (s * 5.05, 3.0, .9)], .16, 'any', 6), (.3, .16, .1)), .95) for s in (-1, 1)]
    P = [(z, y) for z, y in [(-2.8, 0), (2.8, 0), (2.8, .9)] + [(2.8 * cos(a), .9 + 1.0 * sin(a)) for a in np.linspace(.3, PI - .3, 7)] + [(-2.8, .9)]]; L_ = [lit(col(loft([[(x, y, z) for z, y in P] for x in (-5, 5)], 'any', 30), c), .95), lit(col(_bx((0, -.03, 0), (9.4, .06, 5.0), 'cloth'), (.72, .60, .45)), .95)] + [lit(col(loft([[(x + q, y * 1.06 + .03, z * 1.03) for z, y in P] for q in (-.35, .35)], 'wood', 30), (.56, .38, .20)), .95) for x in (-3.4, 0, 3.4)]
    out += at(L_, 0, 4.35 + 2.75, -3.2, M=rot('x', -PI / 2 - .25))
    for x0, w, c2, drop, k in ((-2.4, 2.9, RED, 3.0, 0), (1.1, 2.4, (.17, .29, .54), 3.6, 1), (3.3, 1.7, (.86, .68, .32), 2.4, 2)):
        q = [(4.0, -1.8), (4.9, -.6), (5.1, .8), (4.9, 2.2), (4.55, 3.05), (4.0, 3.45), (4.2 - drop * .6, 3.6), (4.2 - drop, 3.75)]; P = [[(x0 + w * (u - .5) * (1 + .12 * i) + .12 * sin(i + k), y + .22 * sin(u * 17 + i * .7 + k) * (.4 + .1 * i), z + .20 * sin(u * 17 + i * .5 + k)) for u in np.linspace(0, 1, 15)] for i, (y, z) in enumerate(q)]; out += two(P, 'cloth', c2, (0, .05, .05), 60); e = np.array(P[-1]); out += two([e, e + (0, -.35, .03)], 'foil', GOLD if k != 2 else WHT, (0, 0, .07), 60)
    g = np.random.default_rng(6); return out + [lit(col(ball((x, 4.1, z), r, 'cloth', 10, 6, (1.2, .6, 1)), cc), .95) for x, z, r, cc in ((-3.6, -1.2, 1.1, (.93, .90, .94)), (-.6, -1.3, 1.2, (.36, .17, .43)), (2.8, -1.2, 1.2, (.18, .43, .24)))] + [lit(col(ball((4.9 - .7 * i, 4.55 + .25 * sin(i), 1.2 + .5 * cos(i * .8)), .38, 'cloth', 7, 5), (.96, .60, .78)), .95) for i in range(7)]
def hatbox(): return [lathe([(0, 2.85), (.08, 2.95), (1.75, 2.95), (1.8, 2.8)], 'dyep', 32, 'y', angle=30), lit(col(lathe([(1.68, 3.0), (1.68, 3.12), (2.12, 3.12), (2.22, 2.98), (2.24, 0)], 'paint', 32, 'y', angle=30), (.96, .94, .88)), .95)] + [lit(col(_bx((2.97 * cos(a), .85, 2.97 * sin(a)), (.05, 1.6, .22), 'paint', rot('y', -a)), (.96, .94, .88)), .95) for a in np.arange(20) / 20 * TAU]      # 3.0 in radius, 2.2 high, stripes on the instance's colour
def ribbon():      # bow on top of a hat box, about 3 wide
    out = [lit(_bx((0, .05, 0), (5.6, .07, .55), 'velv', rot('y', a), skip=('-y',)), .95) for a in (.4, .4 + PI / 2)]
    for s in (-1, 1): t = np.linspace(0, 1, 13); L = [(s * 1.5 * math.sin(u * PI) * (1 + .1 * u) , .12 + 1.0 * u * (1 - u) * 3 * (.4 + .6 * u), .35 * sin(u * TAU)) for u in t]; out += two([[(x, y, z - .32) for x, y, z in L], [(x, y, z + .32) for x, y, z in L]], 'cloth', RED, (0, .05, 0), 60); T_ = [(s * (.1 + 1.5 * u), .35 - .2 * u, .3 + 1.0 * u) for u in np.linspace(0, 1, 5)]; out += two([[(x, y, z - .25) for x, y, z in T_], [(x + .1, y, z + .25) for x, y, z in T_]], 'cloth', RED, (0, .05, 0), 60)
    return out + [lit(ball((0, .42, 0), .36, 'velv', 10, 7), .95)]
def smdesk():      # stage manager's desk 8 x 4.6, top at y = 4.7; prompt book, cue panel, headset; two lamps come from the game
    out = [rbox((0, 4.45, 0), (8.2, .4, 4.8), .08, 'dark'), lit(rbox((0, 2.6, -2.1), (7.4, 3.2, .2), .05, 'dark'), .95)] + [lit(tube([(x, 4.3, -1.9), (x, .12, -2.0), (x, .12, 2.0), (x, 4.3, 1.9)], .2, 'iron', 7, round_=.4), .95) for x in (-3.7, 3.7)]
    for s in (-1, 1): p = [(0, 4.86), (.5, 5.02), (1.3, 5.0), (2.15, 4.84)]; out.append(face([[(-.8 + s * x, y, z) for x, y in p] for z in (-1.3, 1.6)], 'matt', 50, (0, 1, 0), 1)); out[-1].tint(lambda x, y, z: np.tile((.96, .94, .87), (len(x), 1))); out += [lit(col(_bx((-.8 + s * 1.15, 5.06 - .02 * (i % 2), -.95 + .3 * i), (1.3 - .2 * (i % 3), .02, .06), 'matt', skip=('-y',)), (.30, .30, .34) if i % 4 else (.75, .15, .15)), 1) for i in range(8)]
    out += [lit(col(rbox((-.8, 4.74, .15), (4.5, .16, 3.1), .05, 'paint'), (.14, .20, .34)), .95), lit(rbox((-3.2, 5.15, -1.5), (1.8, 1.0, 1.2), .1, 'iron', 2), .95)] + [lit(col(ball((-3.75 + .37 * i, 5.0, -.88), .11, 'glaze', 6, 4), ((.2, .9, .3), (.95, .2, .15))[i % 2]), 1) for i in range(4)] + [lit(tube([(-3.75 + .37 * i, 4.78, -.9), (-3.75 + .37 * i, 4.8, -.65)], .05, 'steel', 5), 1) for i in range(4)]
    out += [lit(tube([(3.2, 4.65, -1.4), (3.2, 6.0, -1.5), (3.05, 7.1, -1.4), (2.75, 7.45, -1.25)], .11, 'steel', 7), .95), lathe([(4.62, .6), (4.75, .6), (4.85, .3)], 'iron', 14, 'y', (3.2, 0, -1.4), 30), face([[(2.6 + r * cos(a) * 1.05 + .15 * (y - 7), y, -1.2 + r * sin(a) * .85) for a in np.linspace(0, TAU, 17)] for y, r in ((7.55, .2), (7.4, .55), (6.95, .85))], 'iron', 60, (0, 1, 0), .95)]
    out += [lit(tube([(.85 * cos(a) + 2.2, 4.85 + .0, 1.0 + .85 * sin(a)) for a in np.linspace(-.4, PI + .4, 13)], .12, 'iron', 6), .95)] + [lit(q, .95) for s in (-1, 1) for q in [col(ball((2.2 + s * .85, 5.0, .75), .42, 'cloth', 10, 6, (.7, .8, 1)), (.13, .13, .15))]] + [lit(tube([(3.0, 4.95, .9), (3.0, 4.95, 1.6), (2.5, 4.9, 1.9)], .06, 'iron', 5), .95)]
    return out + [lit(col(lathe([(4.65, .36), (4.7, .42), (5.55, .5), (5.6, .46), (5.4, .42), (4.95, .3)], 'glaze', 14, 'y', (1.9, 0, -1.4), 40), (.24, .42, .62)), .95), lit(tube([(-.2, 5.05, -.2), (.9, 5.12, .35)], .07, 'copper', 6), 1)]
def bouquet():      # wrapped roses lying along X, flowers at +X; about 4.4 long
    g = np.random.default_rng(9); out = []; a = np.linspace(0, TAU, 21); L = [[(x, max(.05, .62 + r * (1 + .10 * cos(5 * t + x)) * sin(t) * .75), r * (1 + .10 * cos(5 * t + x)) * cos(t)) for t in a] for x, r in ((-1.9, .55), (-1.1, .28), (-.6, .32), (.6, .95), (1.1, 1.15))]; p = grid_part(L, 'cloth', 50); q = grid_part(L, 'cloth', 50, True); out += [lit(col(p, (.96, .92, .85)), .95), lit(col(q, (.88, .82, .74)), .95), lit(tube([(-1.05, .62 + .27 * sin(t), .36 * cos(t)) for t in a[:-1]], .10, 'velv', 6, True), .95)]
    for i in range(9): z, y = .85 * cos(i * 2.4) * math.sqrt((i + .5) / 9), .82 + .55 * sin(i * 2.4) * math.sqrt((i + .5) / 9); c = np.array([(.82, .06, .16), (.94, .23, .35), (.97, .94, .94)][i % 3]); out += [lit(col(lathe([(-.1, .10), (.05, .30), (.22, .38), (.36, .33), (.30, .22), (.40, .16), (.34, .06), (.42, 0)], 'any', 10, 'x', (1.1 + .35 * (1 - (i / 9)), y, z), 40), c), .95)]
    for i in range(10): out.append(lit(ball((1.05 + .1 * (i % 3), .75 + .62 * sin(i * .7 + .2), .95 * cos(i * .7 + .2)), .30, 'leaf', 6, 4, (1.2, .5, .8)), .95))
    return out + [tube([(-1.2, .62, 0), (-2.4 - .2 * (i % 3), .30 + .12 * i % .5, (i - 3) * .16)], .06, 'leaf', 4) for i in range(7)]
def petal():      # rose petal in the instance's colour, 1 in radius, curled
    P = [[(r * cos(a) * (1 + .10 * cos(a)), .10 + .55 * r * r * (cos(a) ** 2 * .5 + .15 * sin(a)), r * .85 * sin(a)) for a in np.linspace(0, TAU, 9)] for r in (0, .6, 1.)]; p = grid_part(P, 'petal', 60); t = p.V[p.F]; f = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])[:, 1].sum() < 0; return [lit(grid_part(P, 'petal', 60, f), 1)]


# ------------------------------------------------------------------ on the desk beside the model
def mug():      # tea mug 9.8 high, handle at +X; tea at y = 8.5
    return [lathe([(0, 3.6), (.15, 4.1), (.8, 4.6), (9.4, 4.75), (9.8, 4.6), (9.8, 4.45)], 'glaze', 36, 'y', angle=50), lit(lathe([(8.4, 4.35), (9.4, 4.38), (9.82, 4.5)][::-1], 'glaze', 36, 'y'), .85), lit(col(lathe([(8.45, 4.4), (8.5, 3.0), (8.5, 0)], 'gloss', 32, 'y'), (.40, .20, .08)), .95), lit(tube([(4.5, 8.2, 0), (6.6, 8.4, 0), (7.8, 6.6, 0), (7.4, 4.0, 0), (4.6, 2.6, 0)], [.62, .55, .52, .55, .62], 'glaze', 10, round_=1.2), .95)] + [lit(col(lathe([(y, 4.79), (y + .5, 4.80)], 'glaze', 36, 'y'), (.70, .16, .16)), 1) for y in (7.6, 8.4)] + [lit(tube([(-2.2, 8.6, 3.0), (-3.4, 9.95, 3.6), (-3.5, 8.5, 3.95), (-3.6, 5.6, 3.6)], .06, 'rope', 4), 1), lit(col(_bx((-3.65, 5.0, 3.45), (1.0, 1.1, .06), 'matt', rot('y', -.8)), (.95, .85, .4)), 1)]
def cknife():      # craft knife along Z, 21 long, blade at +Z ... handle at the origin, resting height .7
    return [lathe([(-7, 0), (-7, .55), (-6.6, .72), (4.2, .74), (4.4, .62), (5.6, .62), (5.8, .5), (6.8, .4), (7.0, 0)], 'dyep', 16, 'z', angle=35), lit(lathe([(4.4, .66), (5.6, .66)], 'steel', 16, 'z'), .95)] + [lit(lathe([(4.5 + .2 * i, .66), (4.6 + .2 * i, .72), (4.7 + .2 * i, .66)], 'steel', 16, 'z'), 1) for i in range(5)] + [lit(slab([(-.42, 6.6), (.42, 6.6), (.42, 8.4), (-.42, 10.2)], -.06, .06, 'steel', .02, 20), .95)]


PROPS = dict(pillar=pillar, mask0=lambda: mask(False), mask1=lambda: mask(True), archtop=archtop, drape0=lambda: drape(-1), drape1=lambda: drape(1), valance=valance, pin=pin, coil=coil, sbag=sbag, bigbag=bigbag, lflat0=lambda: lflat(0), lflat1=lambda: lflat(1), boom=boom, roadcase=roadcase, ladder=ladder, cuelight=cuelight, fountain=fountain, cottage=cottage, stairs=stairs, streetlamp=streetlamp,
             stanchion=stanchion, trapsign=trapsign, cannon=cannon, dagger=dagger, proptable=proptable, throne=throne, gpiano=gpiano, ghostl=ghostl, chaise=chaise, crail=crail, easel=easel, pencil=pencil, scalpel=scalpel, footshell=footshell, pchair=pchair, mstand=mstand, timp=timp, harp=harp, podium=podium, seat=seat, prompt=prompt, ctrunk=ctrunk, hatbox=hatbox, ribbon=ribbon, smdesk=smdesk, bouquet=bouquet, petal=petal, mug=mug, cknife=cknife)
