"""Dino Dash: moulded plastic dinosaurs, jungle plants, bones, volcano and nest of a prehistoric play set. Foot at y = 0 unless noted; heads along +X unless noted."""
from vh_lib import *
from garden import mix, lay, step, wob, sheet, join, paint
from gingerbread import col, facet, bx as _bx
from toybox import cap, chain, extr, top
from fouer import lit
from pinball import fluted
from watchmaker import loft, slab, at
from watertable import two, cyl
from stage import face
cos, sin = math.cos, math.sin
def bx(c, size, *a, **k): p = _bx(c, size, *a, **k); return lit(p, .85) if sorted(size)[1] > 2.4 else p
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 20 glowing, 28 weathered wood X, 34 dinosaur skin)
MAT.update(any=((1, 1, 1), .6, 0, .1, 0), skin=((1, 1, 1), .40, 0, .45, 34), gloss=((1, 1, 1), .24, 0, .7, 0), flat=((1, 1, 1), .85, 0, 0, 0), dye=((1, 1, 1), .85, 0, 0, 1), dyed=((1, 1, 1), .34, 0, .4, 1), bone=((.93, .885, .77), .62, 0, .1, 0), mache=((1, 1, 1), .93, 0, 0, 0), glow=((1, .36, .07), .42, 0, 0, 20), bark=((.44, .30, .175), .95, 0, 0, 0),
           wool=((.95, .935, .90), .98, 0, 0, 0), straw=((.62, .46, .24), .95, 0, 0, 0), black=((.05, .05, .056), .5, 0, .2, 0), steel=((.74, .76, .79), .3, .7, 0, 0), clear=((.80, .90, .94), .10, 0, .9, 0), egg=((.95, .925, .83), .38, 0, .35, 0))
G0 = np.eye(3); IV, WHT, YE = (.97, .94, .82), (.97, .965, .94), (1., .84, .22)
def h3(v): return np.array([(v >> 16 & 255) / 255, (v >> 8 & 255) / 255, (v & 255) / 255])
class M_:      # both sides at once: Z is the distance from the middle plane
    def __init__(s, f, ax='z'): s.X, s.Y, s.Z = (f.X, f.Y, np.abs(f.Z)) if ax == 'z' else (np.abs(f.X), f.Y, f.Z)
def ell(f, c, r): return (np.sqrt(((f.X - c[0]) / r[0]) ** 2 + ((f.Y - c[1]) / r[1]) ** 2 + ((f.Z - c[2]) / r[2]) ** 2) - 1) * min(r)
def spike(c, r, L, M, mat='gloss', c_=IV, n=7): return lit(col(lathe([(-.3 * L * .3, r * 1.02), (L * .45, r * .66), (L * .93, r * .14), (L, 0)], mat, n, 'y', angle=70).moved(M, c), c_), .97)
def eye(x, y, z, r=.42, c=YE, s=1, ax='z'):      # eyeball with pupil, looking outwards and a little forward
    o = (0, 0, s) if ax == 'z' else (s, 0, 0); f = (1, 0, 0) if ax == 'z' else (0, 0, 1); sq = (1, 1, .6) if ax == 'z' else (.6, 1, 1); P = lambda k, a, b: tuple(np.array((x, y, z)) + np.array(o) * k * r + np.array(f) * a * r + np.array((0, b * r, 0)))
    return [lit(col(ball((x, y, z), r, 'gloss', 12, 8, sq), c), 1), lit(col(ball(P(.40, .26, .02), r * .52, 'gloss', 10, 6, (1, 1, .55) if ax == 'z' else (.55, 1, 1)), (.02, .02, .025)), 1), lit(col(ball(P(.68, .42, .24), r * .15, 'gloss', 5, 3), (1, 1, 1)), 1)]
def hide(c1, c2, belly, line, f=1.3, sc=.55, k=.85):      # back colour with blotched bands above `line(x)`, pale belly below
    c1, c2 = np.array(c1), np.array(c2)
    def tc(x, y, z, u=None): u = x if u is None else u; q = y - line(u); c = mix(c1 * .92, c1 * 1.10, .5 + .5 * wob(x, y, z, sc)); c = lay(c, c2, k * step(.10, .52, np.sin(u * f + .9 * np.sin(y * .7)) + .25 * wob(x, y, z, 1.1)) * step(.0, 1.7, q)); return lay(c, belly, .95 * step(-.5, -1.6, q))
    return tc
def leg(m, P, toes=3, r=.62, L=1.9, w=.42, k=.6):      # bent leg down to the foot, with toes; P: (x, y, z, radius) from the hip
    d = chain(m, P, k); x, y, z, q = P[-1]
    for i in range(toes): a = (i - (toes - 1) / 2) * w; d = smin(d, cap(m, (x, y * .8, z), (x + L * cos(a), r * .62, z + L * sin(a)), r * 1.1, r * .74), .3)
    return d
def claws(P, toes=3, r=.62, L=1.9, w=.42, s_=(-1, 1)):
    x, y, z, q = P[-1]; out = []
    for s in s_:
        for i in range(toes): a = (i - (toes - 1) / 2) * w; out.append(spike((x + (L + r * .45) * cos(a), r * .55, s * (z + (L + r * .45) * sin(a))), r * .42, r * 1.1, rot('y', -s * a) @ rot('z', -PI / 2 - .25), n=6))
    return out


# ------------------------------------------------------------------ the T. rex: body on its feet, head and jaw hinged by the game at (6.4, 14.4) and (.4, -1)
RG1, RG2, RBE = h3(0x6f9a3a), h3(0x3d6320), h3(0xddd394)
def rexbody():
    f = Field((-18, 8.8), (-.2, 16.6), (-4.8, 4.8), .19); m = M_(f); d = smin(cap(f, (-2.4, 8.5, 0), (2.9, 10.7, 0), 3.7, 3.0), cap(f, (3.6, 11.4, 0), (6.3, 14.1, 0), 2.6, 1.95), 1.4); d = smin(d, chain(f, [(-4.0, 8.3, 0, 3.1), (-9, 6.5, 0, 2.0), (-13.4, 5.9, .3, 1.1), (-17.2, 6.8, 1.1, .3)], 1.), 1.6)
    L = [(-1.2, 4.6, 2.7, 1.6), (-2.0, 2.9, 2.85, 1.0), (-.3, 1.05, 2.85, .92)]; d = smin(d, smin(ell(m, (-.7, 6.6, 2.35), (2.9, 3.2, 1.7)), leg(m, L, 3, .72, 2.4, .46), .7), .7); arm = smin(cap(m, (4.1, 9.7, 2.0), (5.7, 8.5, 2.6), .78, .52), cap(m, (5.7, 8.5, 2.6), (6.9, 9.2, 2.4), .52, .36), .3); body = smin(d, arm, .4); d = smax(body, .02 - f.Y, .15)
    d = d + .06 * np.sin(f.X * 2.2 + .5 * np.sin(f.Y * 1.3)) * step(9, 11, f.Y) * step(4.2, 3, f.X); line = lambda x: np.interp(x, [-17, -9, -2, 3, 6.5], [6.4, 6.0, 8.0, 10.2, 12.6])
    out = [solid(f, d, 'skin', 2600, sym=False, longest=2.4, hard=65).tint(hide(RG1, RG2, RBE, line))] + claws(L, 3, .72, 2.4, .46)
    for s in (-1, 1): out += [spike((7.1, 9.35 + e, s * (2.4 + e)), .16, .7, rot('z', -1.2), n=5) for e in (-.18, .2)]
    for x in np.linspace(-14.5, 5.0, 12): y = top(f, body, x, .5 * max(0, (-x - 11) / 6)); s = .55 + .55 * math.exp(-((x + 1) / 6) ** 2); out.append(lit(col(lathe([(-.4, .72 * s), (.6 * s, .42 * s), (1.45 * s, .05), (1.47 * s, 0)], 'skin', 6, 'y').moved(rot('z', .35) @ np.diag([1, 1, .5]), (x, y - .05, .5 * max(0, (-x - 11) / 6))), (.58, .36, .14)), .95))
    return out
def rexhead():
    f = Field((-2.7, 6.6), (-2.3, 3.6), (-2.3, 2.3), .105); m = M_(f); w = 1.62 - .115 * np.clip(f.X - 1, 0, 6); d = smax(f.box((2.6, .75, 0), (3.2, 1.05, 3), .55), np.abs(f.Z) - w, .5); d = smin(d, ell(f, (.1, .85, 0), (2.0, 1.75, 1.72)), .6); d = smin(d, ell(f, (4.9, 1.15, 0), (1.05, .85, 1.12)), .4)
    d = smin(d, cap(f, (-1.3, -.5, 0), (-.4, .1, 0), 1.65, 1.6), .5); d = smin(d, cap(m, (.7, 2.05, 1.25), (2.3, 1.95, 1.15), .52, .34), .3); d = smax(d, -f.box((4.4, -1.5, 0), (3.9, 1.18, 3), .1), .12); d = smax(d, -m_ball(m, (5.55, 1.55, .55), .24), .08); d = smax(d, -ell(m, (3.4, 1.15, 1.42), (.8, .42, .30)), .12)
    out = [solid(f, d, 'skin', 1400, sym=False, longest=1.2, hard=60).tint(lambda x, y, z: lay(lay(mix(RG1 * .92, RG1 * 1.1, .5 + .5 * wob(x, y, z, .8)), RG2, .85 * step(.2, .6, np.sin(x * 2.1 + .6 * np.sin(z * 2))) * step(1.1, 2.0, y)), (.70, .16, .17), (y < -.24) * (x > .55) * (np.abs(z) < 1.35).astype(float)))]
    for s in (-1, 1): out += eye(1.35, 1.72, s * 1.52, .46, YE, s) + [spike((1.15 + i * .74, -.28 - .05 * (i % 2), s * (1.62 - .115 * (.15 + i * .74) - .28)), .25, .82 + .22 * (i % 2), rot('x', PI), n=6) for i in range(7)]
    return out + [spike((6.0 - .1 * abs(z), -.2, z), .20, .6, rot('x', PI), n=6) for z in (-.45, 0, .45)]
def m_ball(m, c, r): return np.sqrt((m.X - c[0]) ** 2 + (m.Y - c[1]) ** 2 + (m.Z - c[2]) ** 2) - r
def rexjaw():
    f = Field((-1.4, 5.8), (-1.6, .8), (-1.9, 1.9), .095); w = 1.40 - .10 * np.clip(f.X, 0, 6); m = M_(f); d = smax(f.box((2.4, -.45, 0), (2.9, .55, 3), .4), np.abs(f.Z) - w, .35); d = smin(d, cap(m, (-.3, .0, 1.0), (1.2, -.35, 1.05), .55, .45), .3); trough = smax(f.box((2.6, .45, 0), (2.7, .62, 3), .2), np.abs(f.Z) - w + .42, .2); d = smax(d, -trough, .1)
    out = [solid(f, d, 'skin', 760, sym=False, longest=1.2, hard=60).tint(lambda x, y, z: lay(lay(np.tile(RBE, (len(x), 1)) * (1 + .06 * wob(x, y, z, 1.2))[:, None], RG1, step(-.55, -.25, y) * step(.8, 1.15, np.abs(z) + .10 * x)), (.66, .15, .16), (np.abs(z) < 1.40 - .10 * np.clip(x, 0, 6) - .30) * (y > -.45).astype(float)))]
    out.append(lit(col(tube([(.4, -.05, 0), (2.2, .16, 0), (3.6, .22, 0), (4.4, .36, 0)], [.55, .62, .5, .18], 'gloss', 9), (.88, .36, .38)), .95))
    for s in (-1, 1): out += [spike((1.3 + i * .78, .0, s * (1.40 - .10 * (1.3 + i * .78) - .22)), .21, .72 + .18 * (i % 2), G0, n=6) for i in range(5)]
    return out


# ------------------------------------------------------------------ the stegosaurus: head to -X; its tail (along +X) swings about (9.5, 3.2)
SO1, SO2, SBE, SPL = h3(0xd98a2b), h3(0x9a4d16), h3(0xf2dca8), h3(0x8a3a2a)
def splate(h, w, c): return [lit(p, .97) for p in [extr([(-w * .32, -.5), (w * .32, -.5), (w * .5, h * .40), (w * .18, h * .86), (0, h), (-w * .18, h * .86), (-w * .5, h * .40)], -.17, .17, 'skin', c)]]
def stego():
    f = Field((-16.4, 10.2), (-.2, 11.4), (-5.2, 5.2), .19); m = M_(f); d = ell(f, (.4, 5.7, 0), (8.0, 4.1, 3.6)); d = smin(d, ell(f, (3.8, 6.0, 0), (4.9, 3.9, 3.5)), 1.2); d = smin(d, chain(f, [(-5.6, 5.1, 0, 2.6), (-9.6, 3.9, 0, 1.55), (-12.2, 2.9, 0, 1.15)], .9), 1.2); d = smin(d, smax(ell(f, (-13.2, 2.55, 0), (2.5, 1.15, 1.12)), -f.box((-15.2, 1.72, 0), (1.5, .07, 2), .02), .1), .5)
    d = smin(d, cap(f, (6.0, 5.0, 0), (9.7, 3.3, 0), 3.0, 2.15), 1.1); LH = [(4.8, 5.2, 2.9, 1.9), (5.4, 2.9, 3.1, 1.35), (4.7, .9, 3.1, 1.2)]; LF = [(-4.6, 4.0, 2.7, 1.45), (-5.2, 2.2, 2.9, 1.05), (-4.8, .8, 2.9, .98)]; q = lambda L: [(-x, y, z, r) for x, y, z, r in L]; n = M_(f); n.X = -f.X; d = smin(d, smin(leg(n, q(LH), 3, .62, 1.25, .55), leg(n, q(LF), 3, .52, 1.1, .55), .2), .7); body = d; d = smax(d, .02 - f.Y, .15)
    out = [solid(f, d, 'skin', 2500, sym=False, longest=2.4, hard=65).tint(hide(SO1, SO2, SBE, lambda x: np.interp(x, [-15, -11, -6, 0, 6, 10], [2.0, 2.6, 4.0, 4.4, 4.6, 2.6]), 1.1))]; fl = np.diag([-1., 1, 1])
    for L, r, l in ((q(LH), .62, 1.25), (q(LF), .52, 1.1)): out += [Part(p.V * (-1, 1, 1), p.F[:, ::-1], p.N[:, ::-1] * (-1, 1, 1), p.mat) for p in claws(L, 3, r, l, .55)]
    for p in out[1:]: p.C = np.ones(p.V[p.F].shape) * IV
    for s in (-1, 1): out += [q_ for q_ in eye(-13.0, 3.15, s * .92, .27, (.98, .95, .85), s)]
    for i, x in enumerate(np.linspace(-9.6, 8.6, 11)): h = 1.3 + 3.5 * math.exp(-((x - .6) / 5.6) ** 2); s = .75 if i % 2 else -.75; w = h * .95; y = top(f, body, x, s * min(1, h / 3)); out += [p.moved(rot('x', s * .20), (x, y + .1, s * min(1, h / 3))) for p in splate(h, w, SPL * (1.12 if i % 2 else .95))]
    return out
def stegtail():
    f = Field((-1.6, 11.4), (-2.6, 2.8), (-2.5, 2.5), .13); d = chain(f, [(-.2, .15, 0, 2.15), (3.6, -.55, 0, 1.55), (7.4, -.35, 0, .92), (10.7, .55, 0, .30)], .8); out = [solid(f, d, 'skin', 620, sym=False, longest=1.8, hard=65).tint(hide(SO1, SO2, SBE, lambda x: np.interp(x, [0, 4, 8, 11], [-.9, -1.1, -.7, .3]), 1.1))]
    for i in (0, 1): out += [spike((8.9 - i * 2, .1, s * .5), .42 + .06 * i, 3.3, rot('y', -s * .25) @ rot('x', s * 1.1), n=9) for s in (-1, 1)]
    for i, x in enumerate((1.6, 3.9, 6.0)): out += [p.moved(rot('x', (.3 if i % 2 else -.3)), (x, 1.55 - .33 * i, .35 if i % 2 else -.35)) for p in splate(1.7 - .35 * i, 1.7 - .3 * i, SPL)]
    return out


# ------------------------------------------------------------------ the brachiosaurus: along Z; neck hinged at (0, 12.5, 6), tail at (0, 9, -7)
BB1, BB2, BBE = h3(0x4f8fb0), h3(0x2c5a76), h3(0xc6dfe2)
def bhide(line): t = hide(BB1, BB2, BBE, line, 1.05); return lambda x, y, z: t(x, y, z, z)
def brachio():
    f = Field((-5.6, 5.6), (-.2, 16.4), (-9.8, 9.8), .20); m = M_(f, 'x'); d = ell(f, (0, 10.4, -.6), (4.5, 4.2, 7.0)); d = smin(d, ell(f, (0, 11.6, 4.0), (3.6, 3.7, 3.6)), 1.2); d = smin(d, m_ball(f, (0, 12.4, 6.2), 2.35), .8); d = smin(d, cap(f, (0, 9.8, -5), (0, 9.1, -7.6), 2.9, 2.1), 1.)
    for z, r in ((-4.8, 1.85), (4.7, 1.7)): d = smin(d, smax(chain(m, [(2.5, 8.2, z, r * 1.2), (2.9, 4.4, z + .3, r * .86), (2.9, .9, z, r * .95)], .7), .02 - f.Y, .15), .8)
    out = [solid(f, d, 'skin', 2000, sym=False, longest=2.6, hard=65).tint(bhide(lambda z: np.interp(z, [-9, -4, 2, 7], [7.6, 8.2, 8.6, 10.6])))]
    for z in (-4.8, 4.7): out += [lit(col(ball((s * (2.9 + .95 * sin(a)), .42, z + 1.55 * cos(a)), .42, 'gloss', 8, 5, (1, .8, 1)), IV), .95) for s in (-1, 1) for a in (-.7, 0, .7)]
    return out
def bneck():
    N = 13; P = [(0, sin(k * PI * .82) * 9.5 - k * 2.5, k * 21, 2.3 - .95 * k ** .8) for k in np.linspace(0, 1, N)]; f = Field((-2.7, 2.7), (-2.6, 10.6), (-2.6, 27.4), .19); m = M_(f, 'x'); d = chain(f, P, .5)
    h = smin(ell(f, (0, 2.75, 22.9), (1.55, 1.45, 2.0)), f.box((0, 1.95, 25.0), (1.25, .75, 1.7), .7), .7); h = smin(h, ell(f, (0, 3.75, 23.5), (.62, .75, 1.1)), .4); h = smax(h, -f.box((0, 1.62, 26.0), (2, .07, 1.5), .02), .1); h = smax(h, -m_ball(m, (.55, 2.75, 26.35), .2), .06); d = smin(d, h, .7); d = d - .05 * np.sin(np.arctan2(f.Y + 4, f.Z - 9) * 34) * step(25, 20, f.Z)
    out = [solid(f, d, 'skin', 1900, sym=False, longest=2., hard=65).tint(bhide(lambda z: np.interp(z, [0, 5, 10, 16, 21, 27], [-1.0, 4.6, 6.4, 5.2, 1.7, 1.4])))]
    for s in (-1, 1): out += eye(s * 1.42, 3.25, 23.9, .42, WHT, s, 'x')
    return out
def btail():
    f = Field((-2.8, 2.8), (-3.4, 2.8), (-12.6, 2.4), .15); d = chain(f, [(0, .1, .4, 2.05), (0, -.9, -3.6, 1.45), (0, -1.9, -7.6, .82), (0, -1.7, -12, .20)], .8); return [solid(f, d, 'skin', 560, sym=False, longest=2., hard=65).tint(bhide(lambda z: np.interp(z, [-12, -6, 0], [-2., -1.9, -.9])))]


# ------------------------------------------------------------------ the smaller ones
def tricera():
    c1, c2, be = h3(0xb86a4a), h3(0x74381f), h3(0xe6c39a); f = Field((-10.4, 9.6), (-.2, 8.6), (-4.1, 4.1), .15); m = M_(f); d = ell(f, (-.2, 3.95, 0), (5.0, 2.75, 2.6)); d = smin(d, chain(f, [(-3.6, 3.7, 0, 2.0), (-6.8, 2.7, 0, 1.1), (-9.8, 1.9, .4, .25)], .8), 1.); d = smin(d, cap(f, (3.6, 3.9, 0), (6.2, 3.3, 0), 1.9, 1.5), .9)
    hd = smin(ell(f, (6.4, 3.2, 0), (2.0, 1.45, 1.35)), cap(f, (7.6, 2.8, 0), (8.6, 2.2, 0), .85, .42), .5); hd = smax(hd, -f.box((8.3, 2.05, 0), (1.4, .06, 2), .02), .08); d = smin(d, hd, .4); c, s = cos(.42), sin(.42); u, v = (f.X - 4.5) * c + (f.Y - 4.9) * s, -(f.X - 4.5) * s + (f.Y - 4.9) * c; r = np.sqrt((v / 1.05) ** 2 + f.Z ** 2); fr = smax(np.abs(u + .10 * r - .1) - .30, r - 3.25 - .16 * np.cos(np.arctan2(f.Z, v) * 11), .2); fr = np.maximum(fr, -v - 1.2); d = smin(d, fr, .35)
    LF, LH = [(3.0, 3.2, 1.7, 1.15), (3.4, 1.7, 1.9, .85), (3.1, .7, 1.9, .88)], [(-2.8, 3.4, 1.7, 1.4), (-3.4, 1.8, 1.9, .95), (-2.9, .7, 1.9, .9)]; d = smin(d, smin(leg(m, LF, 3, .44, .95, .55), leg(m, LH, 3, .44, .95, .55), .2), .6); d = smax(d, .02 - f.Y, .12)
    out = [solid(f, d, 'skin', 2100, sym=False, longest=1.8, hard=60).tint(hide(c1, c2, be, lambda x: np.interp(x, [-9, -4, 3, 6, 9], [1.6, 2.6, 3.0, 2.4, 1.7]), 1.5))] + claws(LF, 3, .44, .95, .55) + claws(LH, 3, .44, .95, .55)
    for s_ in (-1, 1): out += [lit(col(tube([(6.0, 4.3, s_ * .85), (7.0, 5.3, s_ * 1.0), (8.3, 5.9, s_ * 1.05), (9.3, 6.0, s_ * 1.0)], [.46, .36, .20, .03], 'gloss', 9), IV), .97)] + eye(6.55, 3.75, s_ * 1.18, .28, (.98, .92, .70), s_)
    out.append(spike((8.0, 3.35, 0), .36, 1.15, rot('z', -.5), n=8)); Rm = rot('z', .42)
    for i in range(9): a = (i - 4) * .36; p = np.array((4.5, 4.9, 0)) + Rm @ np.array((-.28, 3.38 * cos(a) * 1.05, 3.25 * sin(a))); out.append(spike(tuple(p), .26, .62, Rm @ rot('x', a), n=6))
    return out
def ankylo():
    c1, c2, be = h3(0x8a8f4a), h3(0x565b27), h3(0xd8d3a0); f = Field((-13.4, 8.6), (-.2, 5.9), (-4.6, 4.6), .16); m = M_(f); d = smax(ell(f, (0, 2.6, 0), (5.6, 2.35, 3.9)), .7 - f.Y, .6); d = smin(d, chain(f, [(-4.4, 2.5, 0, 1.5), (-8, 2.1, 0, .85), (-10.8, 2.1, 0, .62)], .6), .9); d = smin(d, ell(f, (-11.5, 2.15, 0), (1.75, 1.05, 1.75)), .3); d = smin(d, smax(f.box((6.1, 2.35, 0), (1.6, 1.0, 1.3), .7), -f.box((7.4, 1.75, 0), (1.2, .06, 2), .02), .08), .7)
    LF, LH = [(3.0, 2.0, 2.4, .95), (3.4, .7, 2.8, .82)], [(-3.0, 2.0, 2.4, 1.05), (-2.8, .7, 2.8, .86)]; d = smin(d, smin(leg(m, LF, 3, .42, .95, .5), leg(m, LH, 3, .42, .95, .5), .2), .5); body = d; d = smax(d, .02 - f.Y, .12)
    out = [solid(f, d, 'skin', 1700, sym=False, longest=1.8, hard=60).tint(hide(c1, c2, be, lambda x: np.interp(x, [-13, -8, 0, 8], [1.0, 1.4, 1.7, 1.6]), 1.7))]
    for x in np.linspace(-4.2, 4.2, 7):
        for z in (-2.9, -1.5, 0, 1.5, 2.9):
            if (x / 5.4) ** 2 + (z / 3.8) ** 2 > .86: continue
            y = top(f, body, x + (.35 if abs(z) == 1.5 else 0), z); out.append(lit(col(lathe([(-.35, .56), (.12, .50), (.62, .14), (.66, 0)], 'skin', 7, 'y', angle=40).moved(rot('x', z * .16) @ rot('z', -x * .05), (x + (.35 if abs(z) == 1.5 else 0), y - .02, z)), c2 * 1.35), .95))
    for s in (-1, 1): out += [spike((x, 1.95, s * (3.75 * math.sqrt(max(.05, 1 - (x / 5.7) ** 2)) - .1)), .42, 1.25, rot('x', s * 1.45), n=7) for x in (-3.6, -1.8, 0, 1.8, 3.6)] + eye(6.7, 2.95, s * 1.12, .24, (.98, .92, .70), s) + [spike((5.1, 3.0, s * 1.0), .30, .8, rot('x', s * .9) @ rot('z', .6), n=6)]
    return out + claws(LF, 3, .42, .95, .5) + claws(LH, 3, .42, .95, .5)
def para(k):
    c1, c2 = ((h3(0x3fa7a0), h3(0x1f6a66)), (h3(0x55b8b0), h3(0x2b827b)))[k]; cr = (h3(0xf59a23), h3(0xf5b84a))[k]; f = Field((-11.2, 9.0), (-.2, 9.6), (-2.7, 2.7), .15); m = M_(f); d = ell(f, (-.4, 5.3, 0), (3.9, 2.35, 1.85)); d = smin(d, chain(f, [(-3.2, 5.3, 0, 1.55), (-6.6, 4.9, 0, .85), (-10.6, 5.2, .5, .20)], .7), .9); d = smin(d, chain(f, [(2.2, 5.7, 0, 1.35), (4.4, 5.6, 0, .85), (5.4, 4.5, 0, .80)], .6), .6)
    hd = smin(ell(f, (5.8, 4.1, 0), (1.25, .95, .78)), chain(f, [(6.4, 3.7, 0, .62), (7.6, 2.9, 0, .52), (8.2, 2.55, 0, .50)], .3), .4); hd = smax(hd, -f.box((8.0, 2.45, 0), (.8, .05, 2), .02, -.6), .06); d = smin(d, hd, .4); d = smin(d, chain(f, [(5.7, 4.75, 0, .58), (5.35, 6.7, 0, .44), (4.3, 8.3, 0, .30)], .3), .3)
    LH = [(-.9, 4.4, 1.15, 1.35), (-1.7, 2.4, 1.3, .72), (-.7, .75, 1.3, .60)]; d = smin(d, smin(leg(m, LH, 3, .40, 1.15, .45), chain(m, [(2.2, 4.4, 1.05, .62), (2.9, 2.9, 1.2, .40), (3.6, 1.6, 1.15, .34)], .3), .2), .5); d = smax(d, .02 - f.Y, .12); t = hide(c1, c2, (.93, .88, .66), lambda x: np.interp(x, [-10, -3, 2, 5, 8], [4.6, 4.2, 4.4, 3.8, 2.6]), 1.6)
    def tc(x, y, z): u = np.clip((y - 5.7) / 2.9, 0, 1); q = np.abs(x - (5.6 - .25 * u - 1.15 * u ** 2)); return lay(t(x, y, z), cr, .95 * (q < .85) * (y > 6.0) * (x > 3.6))
    out = [solid(f, d, 'skin', 1700, sym=False, longest=1.8, hard=60).tint(tc)] + claws(LH, 3, .40, 1.15, .45)
    for s in (-1, 1): out += eye(5.95, 4.35, s * .70, .23, (.98, .90, .55), s)
    return out
def raptor():
    c1, c2 = h3(0xc9573a), h3(0x742414); f = Field((-6.0, 4.7), (-.1, 5.9), (-1.5, 1.5), .10); m = M_(f); d = ell(f, (0, 2.85, 0), (1.9, 1.05, .9)); d = smin(d, chain(f, [(-1.4, 2.9, 0, .72), (-3.4, 3.1, 0, .38), (-5.7, 3.6, .1, .09)], .4), .5); d = smin(d, chain(f, [(1.3, 3.2, 0, .68), (2.0, 4.1, 0, .46), (2.4, 4.8, 0, .46)], .3), .4); hd = smin(ell(f, (2.75, 4.95, 0), (.75, .52, .44)), f.box((3.5, 4.78, 0), (.85, .26, .26), .2), .3); hd = smax(hd, -f.box((3.8, 4.68, 0), (.75, .035, 1), .01), .04); d = smin(d, hd, .25)
    L = [(-.1, 2.3, .62, .62), (-.55, 1.35, .72, .33), (.05, .42, .72, .26)]; d = smin(d, smin(leg(m, L, 3, .20, .72, .42), chain(m, [(1.4, 2.7, .62, .26), (2.0, 2.2, .75, .19), (2.55, 2.45, .7, .13)], .2), .1), .3); d = smax(d, .01 - f.Y, .06); t = hide(c1, c2, h3(0xf0c068), lambda x: np.interp(x, [-5, -1, 1, 2.5, 4], [2.9, 2.4, 2.6, 4.2, 4.55]), 3.0)
    out = [solid(f, d, 'skin', 760, sym=False, longest=1.2, hard=65).tint(t)]
    for s in (-1, 1): out += [lit(col(ball((2.95, 5.12, s * .36), .16, 'gloss', 8, 5, (1, 1, .6)), YE), 1), lit(col(ball((3.02, 5.12, s * .45), .08, 'gloss', 6, 4), (.02, .02, .02)), 1), spike((.28, .5, s * .52), .10, .42, rot('z', -.7), n=5)]
    return out
def ptero():      # wings along Z, 18.4 across, middle at the origin
    c1, c2, W = h3(0x8f5fb8), h3(0x55307a), h3(0xb48ad6); f = Field((-3.6, 7.0), (-1.4, 2.6), (-1.4, 1.4), .10); d = ell(f, (-.2, 0, 0), (2.6, .95, .95)); d = smin(d, chain(f, [(1.7, .2, 0, .62), (2.6, .75, 0, .46), (3.1, .95, 0, .56)], .3), .4); d = smin(d, chain(f, [(3.2, .95, 0, .50), (4.8, .60, 0, .24), (6.6, .25, 0, .05)], .2), .2); d = smin(d, chain(f, [(3.0, 1.2, 0, .36), (1.7, 2.0, 0, .20), (.9, 2.3, 0, .08)], .2), .2)
    def tc(x, y, z): c = lay(np.tile(c1, (len(x), 1)) * (1 + .1 * wob(x, y, z, 1.))[:, None], (.90, .82, .92), step(-.1, -.6, y) * (x < 2)); c = lay(c, (.93, .52, .18), step(3.6, 4.0, x).clip(0, 1)); return lay(c, (.90, .45, .14), step(1.35, 1.6, y) * (x < 3))
    out = [solid(f, d, 'skin', 620, sym=False, longest=1.4, hard=60).tint(tc)]
    for s in (-1, 1):
        out += [lit(col(ball((3.35, 1.12, s * .42), .19, 'gloss', 8, 5, (1, 1, .6)), YE), 1), lit(col(ball((3.42, 1.13, s * .53), .09, 'gloss', 6, 4), (.02, .02, .02)), 1)]
        lead = [(1.3, .35, .6), (2.5, .75, 3.0), (2.0, .85, 5.0), (.2, .55, 7.4), (-2.0, .15, 9.2)]; t = np.linspace(0, 1, 13); L = np.array([[np.interp(u, np.linspace(0, 1, 5), [p[i] for p in lead]) for i in range(3)] for u in t]); back = np.stack([-1.9 - .1 * t - .55 * np.abs(np.sin(t * PI * 3)) * -1 + .1, .05 + .25 * np.sin(t * 3), .5 + 8.7 * t], 1); back[-1] = L[-1]
        P = np.array([[L[i] * (1 - v) + back[i] * v + np.array((0, -.38 * sin(v * PI) * sin(min(1, t[i] * 1.6) * PI), 0)) for i in range(13)] for v in np.linspace(0, 1, 5)]) * (1, 1, s); out += [lit(p.tint(lambda x, y, z: lay(np.tile(W, (len(x), 1)), c2, .5 * step(.5, .9, np.sin(np.abs(z) * 2.2 + x * .7)))), .95) for p in two(P, 'gloss', W, (0, .045, 0), 60)]
        out.append(lit(col(tube([tuple(q * (1, 1, s)) for q in L[::2]], [.42, .36, .32, .26, .20, .14, .05], 'skin', 8), c1 * .92), .95)); out += [spike(tuple(np.array((2.55, .8, 3.0)) * (1, 1, s) + np.array((.1 * i, 0, .16 * i * s))), .09, .5, rot('z', -1.5 + .3 * i), n=5) for i in (-1, 0, 1)]
        out.append(lit(col(tube([(-2.0, -.2, s * .45), (-3.2, -.5, s * .7), (-3.9, -.6, s * .75)], [.26, .17, .06], 'skin', 6), c1), .95))
    return out
def pstand(): return [col(lathe([(0, 0), (0, 3.2), (.12, 3.45), (.5, 3.4), (.72, 3.0), (.80, 0)], 'gloss', 32, 'y', angle=35), (.12, .12, .13)), lathe([(.78, .75), (1.1, .62), (1.25, .25), (1.3, .17), (12.4, .15), (12.9, .13)], 'steel', 10, 'y', angle=50), lit(col(_bx((0, .56, 3.18), (2.6, .34, .05), 'gloss', M=rot('x', -.35)), (.80, .66, .30)), 1)]


# ------------------------------------------------------------------ plants
def frond(a, L, r0, y0, up, dr, w, n, c, mat='flat', V=.35, edge=.6, k0=.0):      # feathered leaf from the middle outwards: three rows, edges cut
    d, s = np.array((cos(a), 0, sin(a))), np.array((-sin(a), 0, cos(a))); u = np.linspace(k0, 1, n); S = [d * (r0 + L * q * (1 - .10 * q)) + (0, y0 + up * q - dr * q * q, 0) for q in u]; W_ = [w * (sin(PI * min(1, .10 + .90 * q)) ** .75) * (edge if i % 2 else 1.) for i, q in enumerate(u)]
    rows = [[S[i] + s * W_[i] * k - np.array((0, V * W_[i] * abs(k), 0)) + d * .22 * w * abs(k) for i in range(n)] for k in (-1, 0, 1)]; p = grid_part(np.array(rows), mat, 35); t = p.V[p.F]; nn = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); p = p if nn[:, 1].sum() > 0 else grid_part(np.array(rows), mat, 35, True); c = np.array(c); mid = np.array(S)
    return lit(p.tint(lambda x, y, z: np.tile(c, (len(x), 1)) * (.62 + .48 * np.clip(np.hypot(x, z) / (r0 + L), 0, 1))[:, None]), .92)
def fern(k):
    g = np.random.default_rng(k); n = 9; return [frond(i / n * TAU + g.uniform(-.15, .15), g.uniform(2.3, 2.9), .1, .1, 2.7, 2.4, .50, 9, np.array((.20, .56, .20)) * g.uniform(.85, 1.2) + (.05 * (i % 2), .06 * (i % 2), 0)) for i in range(n)]
def cycad(k):
    g = np.random.default_rng(10 + k); out = [lit(col(lathe([(-.1, 1.35), (.5, 1.22), (.55, 1.32), (1.2, 1.12), (1.25, 1.22), (2.0, 1.02), (2.05, 1.14), (2.9, .96), (2.95, 1.08), (3.8, .92), (3.85, 1.04), (4.8, .92), (4.85, 1.02), (5.7, .95), (6.2, .55), (6.3, 0)], 'bark', 9, 'y', angle=25), (.46, .32, .19)).tint(lambda x, y, z: np.tile((.50, .345, .205), (len(x), 1)) * (.86 + .22 * np.sin(np.arctan2(z, x) * 4.5 + np.floor(y / .85) * 1.5))[:, None]), .9)]
    for r, m, L, up, dr in ((0, 9, 5.3, 1.6, 3.6), (1, 6, 4.0, 3.2, 2.7)): out += [frond((i + .5 * r) / m * TAU + g.uniform(-.12, .12), L * g.uniform(.92, 1.06), .35, 5.9, up, dr, .82, 10, np.array((.17, .52, .20)) * (1.0 + .28 * r) * g.uniform(.9, 1.1), V=.5) for i in range(m)]
    return out + [lit(col(ball((0, 6.45, 0), .62, 'flat', 9, 6, (1, 1.35, 1)), (.72, .50, .20)), .95)]
def crownlump(c, r, col_, seed, tris=420):
    g = np.random.default_rng(seed); R = max(r) * 1.35; f = Field((c[0] - R, c[0] + R), (c[1] - R, c[1] + R), (c[2] - R, c[2] + R), R / 13); d = ell(f, c, r)
    for i in range(11): a, b = g.uniform(0, TAU), g.uniform(-.5, 1.2); q = (c[0] + r[0] * .72 * cos(a) * cos(b), c[1] + r[1] * .72 * sin(b), c[2] + r[2] * .72 * sin(a) * cos(b)); d = smin(d, m_ball(f, q, min(r) * g.uniform(.34, .5)), .25)
    d = d + .10 * wob(f.X * 1.3, f.Y * 1.3, f.Z * 1.3); K_ = np.array(col_); return lit(solid(f, d, 'flat', tris, sym=False, longest=2.4, hard=50).tint(lambda x, y, z: np.tile(K_, (len(x), 1)) * (.80 + .34 * np.clip((y - c[1]) / r[1] * .5 + .5, 0, 1) + .10 * wob(x, y, z, 1.4))[:, None]), .9)
def leaftree():      # the tree the brachiosaurus eats from, 14 high
    out = [lit(col(tube([(0, -.2, 0), (.1, 2.5, 0), (-.2, 5.5, .1), (.1, 8.8, 0)], [1.35, .95, .82, .62], 'bark', 10), (.48, .33, .20)), .9)] + [lit(col(tube([(0, 6.0, 0), (1.8 * cos(a), 8.0, 1.8 * sin(a)), (2.8 * cos(a), 9.6, 2.8 * sin(a))], [.42, .34, .2], 'bark', 7), (.44, .30, .18)), .9) for a in (.4, 2.4, 4.4)]
    return out + [crownlump((0, 10.4, 0), (3.5, 2.2, 3.5), (.20, .55, .22), 1), crownlump((1.7, 11.9, .8), (2.3, 1.6, 2.3), (.31, .66, .27), 2, 300), crownlump((-1.6, 11.6, -.7), (2.0, 1.4, 2.0), (.25, .60, .24), 3, 260)]
def tuft(k):
    g = np.random.default_rng(30 + k); out = []
    for i in range(6): a = i / 6 * TAU + g.uniform(-.4, .4); h = g.uniform(1.2, 2.0); l = g.uniform(.35, .75); d = np.array((cos(a), 0, sin(a))); s = np.array((-sin(a), 0, cos(a))) * .15; rows = [[d * l * u * u + (0, h * u, 0) + s * q * (1 - u * .96) for u in (0, .45, 1)] for q in (-1, 1)]; out.append(lit(col(grid_part(np.array(rows), 'flat', 40), np.array((.30, .60, .24)) * g.uniform(.85, 1.25)), .95))
    return out
def reed(): return [lit(col(tube([(0, -1.6, 0), (.05, .2, 0), (.22, 1.7, .05)], [.13, .11, .05], 'dye', 5), (1, 1, 1)), .95), lit(col(lathe([(.9, .05), (1.0, .2), (1.75, .21), (1.9, .05)], 'flat', 7, 'y', (.10, 0, .02)), (.42, .25, .12)), .95), lit(col(tube([(0, -1.6, 0), (-.35, -.2, .15), (-.95, .7, .3)], [.13, .09, .02], 'dye', 4), (1, 1, 1)), .95)]      # middle at y = 0
def shroom(): return [lit(col(lathe([(0, .30), (.12, .33), (.4, .22), (.85, .20)], 'flat', 8, 'y', angle=60), (.95, .92, .84)), .9), lit(col(lathe([(.72, .15), (.70, .66), (.80, .76), (1.0, .72), (1.22, .52), (1.36, .24), (1.40, 0)], 'gloss', 14, 'y', angle=55), (.86, .20, .15)), .97)] + [lit(col(ball((r * cos(a), y, r * sin(a)), .11, 'gloss', 6, 3, (1, .5, 1)), WHT), 1) for r, y, a in ((.0, 1.40, 0), (.42, 1.26, .5), (.40, 1.27, 2.3), (.44, 1.25, 4.2), (.64, 1.08, 1.4), (.64, 1.08, 3.3), (.64, 1.08, 5.2))]
def flower():      # five petals in the instance's colour, about .5 in radius, centre of the head at y = 0 like the old dots
    out = [lit(col(ball((0, .10, 0), .15, 'flat', 7, 4, (1, .7, 1)), (.98, .74, .16)), 1)]
    for i in range(5): a = i / 5 * TAU; d, s = np.array((cos(a), 0, sin(a))), np.array((-sin(a), 0, cos(a))); rows = [[d * r + s * w * q + (0, y, 0) for r, w, y in ((.06, .07, .03), (.34, .21, .10), (.58, .11, .02))] for q in (-1, 1)]; p = grid_part(np.array(rows), 'dye', 50); t = p.V[p.F]; out.append(lit(p if np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])[:, 1].sum() > 0 else grid_part(np.array(rows), 'dye', 50, True), .98))
    return out
def log(k):      # fallen trunk 9 long along X, 1.2 in radius, axis at y = 1.15
    f = Field((-5.0, 5.0), (-.2, 3.2), (-1.7, 1.9), .13); r = np.hypot(f.Y - 1.15, f.Z); a = np.arctan2(f.Z, f.Y - 1.15); d = np.maximum(r - 1.16 - .07 * np.sin(a * 9 + .5 * np.sin(f.X * 1.1 + k)) - .06 * wob(f.X * .7, f.Y, f.Z), np.abs(f.X) - 4.55); d = smin(d, cap(f, (1.5, 1.6, .5), (1.9, 2.75, 1.2), .46, .32), .3); d = np.maximum(d, .02 - f.Y)
    def tc(x, y, z): q = np.hypot(y - 1.15, z); c = np.tile((.46, .32, .195), (len(x), 1)) * (1 + .16 * np.sin(np.arctan2(z, y - 1.15) * 9))[:, None]; c = lay(c, (.33, .52, .20), .75 * step(.2, .6, wob(x * .6 + k, y, z * .6, 1.)) * step(1.6, 2.1, y)); e = np.abs(x) > 4.5; return np.where(e[:, None], np.array((.83, .69, .48)) * (1 - .12 * (np.sin(q * 16) > .2))[:, None], c)
    return [solid(f, d, 'flat', 520, sym=False, longest=2.2, hard=42).tint(tc)]
def stump():      # half-buried post at the hump, 2.6 high, 1.4 in radius
    f = Field((-1.9, 1.9), (-.1, 2.9), (-1.9, 1.9), .12); r = np.hypot(f.X, f.Z); a = np.arctan2(f.Z, f.X); d = np.maximum(r - 1.42 + .10 * f.Y - .08 * np.sin(a * 9 + .4 * np.sin(f.Y * 2)), f.Y - 2.58 - .08 * np.sin(f.X * 2)); d = np.maximum(d, .0 - f.Y)
    return [solid(f, d, 'flat', 260, sym=False, longest=1.8, hard=42).tint(lambda x, y, z: np.where((y > 2.46)[:, None], np.array((.84, .70, .48)) * (1 - .14 * (np.sin(np.hypot(x, z) * 15) > .2))[:, None], np.array((.45, .31, .19)) * (1 + .16 * np.sin(np.arctan2(z, x) * 9))[:, None]))]


# ------------------------------------------------------------------ stones, bones, volcano, nest
def stone(k, tris=30):      # 1 in radius, in the instance's colour, centre at the origin
    g = np.random.default_rng(50 + k); f = Field((-1.35, 1.35), (-1.1, 1.1), (-1.35, 1.35), .13 if tris < 60 else .07); d = ell(f, (0, 0, 0), (1.08, .92, .98))
    for i in range(8): v = g.normal(size=3); v /= np.linalg.norm(v); d = smax(d, v[0] * f.X + v[1] * f.Y + v[2] * f.Z - g.uniform(.72, .92), .10)
    if tris > 60: d = d + .035 * wob(f.X * 2, f.Y * 2, f.Z * 2)
    return [lit(solid(f, d, 'dye', tris, sym=False, longest=1.5, hard=40).tint(lambda x, y, z: np.ones((len(x), 3)) * (.86 + .20 * np.clip(y, -.7, 1) + (.10 * wob(x, y, z, 2.) if tris > 60 else 0))[:, None]), .85)]
def bone_(): f = Field((-1.8, 1.8), (-.6, .6), (-.8, .8), .085); m = M_(f); m.X = np.abs(f.X); return smin(smin(cap(f, (-1.2, 0, 0), (1.2, 0, 0), .24, .24), m_ball(m, (1.22, 0, .24), .37), .3), f.ball((0, 0, 0), .2), .2), f
def bone(): d, f = bone_(); return [lit(solid(f, d, 'bone', 110, longest=1.2, hard=70).tint(lambda x, y, z: np.tile((.93, .885, .77), (len(x), 1)) * (.94 + .10 * np.clip(y * 2, -1, 1))[:, None]), .92)]      # 3 long along X
def rib(k):      # one pair of ribs over the road, across X (span) from -R to R, foot at y = 0; k: 0 in the middle
    R = 10.6 - .5 * k; t = np.linspace(0, PI, 31); w = lambda a: .50 + .16 * sin(a) + .22 * math.exp(-((a - PI / 2) / .22) ** 2) + .14 * math.exp(-(min(a, PI - a) / .16) ** 2); P = [(R * cos(a), R * .92 * sin(a) * (1 + .03 * sin(3 * a)) - (.4 if a in (0, PI) else 0), 0) for a in t]
    out = [lit(tube(P, [w(a) for a in t], 'bone', 10), .92)]; out[0].tint(lambda x, y, z: np.tile((.945, .905, .80), (len(x), 1)) * (.90 + .10 * np.clip(y / 6, 0, 1) + .05 * wob(x, y, z, .9))[:, None])
    # vertebra on top with its spine and wings
    f = Field((-2.2, 2.2), (R * .92 - 1.6, R * .92 + 2.9), (-1.9, 1.9), .14); y0 = R * .92; d = smin(f.box((0, y0, 0), (.95, .85, 1.5), .5), f.box((0, y0 + 1.5, -.2), (.22, 1.1, .75), .2), .4); d = smin(d, cap(f, (-1.8, y0 + .3, -.2), (1.8, y0 + .3, -.2), .40, .40), .4); return out + [lit(solid(f, d, 'bone', 260, longest=1.5, hard=60), .95)]
def vert():      # tail vertebra, 1 in radius, centre at the origin
    f = Field((-1.3, 1.3), (-1.1, 1.6), (-1.2, 1.2), .11); d = smin(f.box((0, 0, 0), (.72, .70, .75), .4), f.box((0, .9, 0), (.35, .55, .14), .1), .3); return [lit(solid(smin and f, smin(d, cap(f, (0, .1, -1.0), (0, .1, 1.0), .24, .24), .3), 'bone', 130, longest=1.2, hard=60), .92)]
def dskull():      # skull looking along +X, 5.8 long, 3.6 high, on the ground
    f = Field((-3.4, 3.6), (-.2, 4.1), (-2.2, 2.2), .115); m = M_(f); w = 1.55 - .13 * np.clip(f.X + .5, 0, 5); d = smax(f.box((.2, 2.0, 0), (2.9, .95, 3), .6), np.abs(f.Z) - w, .5); d = smin(d, ell(f, (-1.6, 2.1, 0), (1.6, 1.5, 1.6)), .5); d = smax(d, -f.box((2.0, .75, 0), (2.4, .42, 3), .15), .1); d = smin(d, smax(f.box((.6, .32, 0), (2.7, .32, 3), .25), np.abs(f.Z) - w + .12, .2), .1); d = smin(d, cap(m, (-2.0, .5, 1.1), (-1.6, 1.7, 1.2), .42, .42), .3)
    d = smax(d, -ell(m, (-.9, 2.45, 1.55), (.72, .62, .75)), .1); d = smax(d, -ell(m, (1.0, 2.15, 1.35), (.62, .42, .5)), .1); d = smax(d, -ell(m, (2.75, 2.35, .7), (.35, .3, .4)), .08); d = smin(d, cap(m, (-1.7, 3.25, 1.0), (-.3, 3.25, 1.05), .28, .22), .2); d = np.maximum(d, .02 - f.Y)
    out = [solid(f, d, 'bone', 1100, sym=False, longest=1.4, hard=50).tint(lambda x, y, z: lay(np.tile((.94, .90, .79), (len(x), 1)) * (1 + .06 * wob(x, y, z, 1.3))[:, None], (.20, .15, .10), .92 * np.maximum((np.sqrt(((x + .9) / .74) ** 2 + ((y - 2.45) / .64) ** 2) < 1) * (np.abs(z) < 1.36), (np.sqrt(((x - 1.0) / .62) ** 2 + ((y - 2.15) / .42) ** 2) < 1) * (np.abs(z) < 1.12)).astype(float)))]
    for s in (-1, 1): out += [spike((.3 + i * .48, 1.14, s * (1.55 - .13 * (.8 + i * .48) - .2)), .17, .56 + .14 * (i % 2), rot('x', PI), n=5) for i in range(6)] + [spike((.5 + i * .48, .60, s * (1.55 - .13 * (1. + i * .48) - .32)), .14, .42, G0, n=5) for i in range(5)]
    return out
def mammoth():      # skull with two tusks, sinking; looks along +X
    f = Field((-2.2, 2.2), (-.6, 2.8), (-1.9, 1.9), .12); m = M_(f); d = smin(ell(f, (-.2, 1.1, 0), (1.5, 1.45, 1.35)), f.box((1.0, .5, 0), (.75, .75, .75), .4), .5); d = smax(d, -ell(m, (.55, 1.25, 1.1), (.5, .5, .5)), .1); d = smax(d, -ell(f, (1.05, 1.5, 0), (.6, .34, .42)), .1); d = np.maximum(d, -.4 - f.Y); out = [lit(solid(f, d, 'bone', 420, sym=False, longest=1.4, hard=55), .92)]
    return out + [lit(col(tube([(1.0, .35, s * .7), (2.4, .3, s * 1.7), (3.9, .75, s * 1.9), (4.8, 1.7, s * 1.2), (4.9, 2.4, s * .5)], [.38, .36, .30, .18, .04], 'gloss', 10), (.96, .93, .84)), .95) for s in (-1, 1)]
def volc():      # papier-mache volcano: 25 in radius, rim at 25.4; lava runs down in five streams; the glowing pool comes from the game at y = 24.2
    prof = [(0, 25.4), (.6, 24.2), (2.2, 22.4), (4, 20.6), (6.5, 18.4), (9, 16.2), (11, 14.7), (13.5, 12.8), (16, 11.0), (18, 9.8), (20.5, 8.4), (23, 7.0), (24.6, 6.0), (25.5, 5.2), (25.4, 4.7), (24.6, 4.3), (22, 3.6)]; n = 72; r_ = np.array([p[1] for p in prof]); g = np.random.default_rng(2); ph = [.3, 1.55, 2.9, 4.1, 5.3]; A = np.linspace(0, TAU, n + 1)
    def lava(a, y): c = np.array([p + .16 * np.sin(y * .33 + i * 2) for i, p in enumerate(ph)]); e = (4 + 5 * (np.arange(5) % 2) + 2. * (np.arange(5) == 2)); w = .13 + .05 * np.sin(y * .5 + np.arange(5)) + .05 * np.clip((18 - y) / 14, 0, 1); q = np.abs((a - c + PI) % TAU - PI); return max((1 - q[i] / w[i]) if y > e[i] else -1 for i in range(5))
    P = []
    for j, (y, r) in enumerate(prof): P.append([((r + k) * cos(a), y + (.25 * sin(a * 7 + 1) + .2 * sin(a * 13)) * (y > 20) * (j < 15), (r + k) * sin(a)) for a in A for k in [(0 if j in (0,) else .55 * sin(a * 9 + 1.3 * sin(y * .3)) * (.4 + .6 * min(1, (25 - y) / 12)) + .35 * sin(a * 17 + y) + (.45 if lava(a % TAU, y) > 0 else 0)) * (1 if j < 13 else .3)]])
    p = face(P, 'mache', 32, (0, 1, 0), .9); lv = np.array([1. if lava(math.atan2(q[2], q[0]) % TAU, q[1]) > 0 else 0. for q in p.V[p.F].mean(1)]); C = p.V[p.F]; y = C[..., 1]; br = np.array((.50, .365, .27)); dk = np.array((.25, .195, .175)); s = np.floor(C.mean(1)[:, 1] * .55 + 3 * np.sin(np.arctan2(C.mean(1)[:, 2], C.mean(1)[:, 0]) * 4)).astype(int) % 4; base = (br + (dk - br) * np.clip((y - 15) / 8, 0, 1)[..., None]) * np.array([1., .88, 1.1, .95])[s][:, None, None]
    keep = lv < .5; a_ = Part(p.V, p.F[keep], p.N[keep], 'mache'); a_.C = base[keep]; b_ = Part(p.V, p.F[~keep], p.N[~keep], 'gloss'); h = np.clip(y[~keep] / 25, 0, 1)[..., None]; b_.C = np.array((1., .60, .13)) * (1 - h) + np.array((.96, .24, .06)) * h; return [lit(a_, .9), lit(b_, 1)]
def puff(k): g = np.random.default_rng(k); f = Field((-1.3, 1.3), (-1.2, 1.2), (-1.3, 1.3), .09); d = ell(f, (0, 0, 0), (.85, .75, .85)); return [lit(solid(f, __import__('functools').reduce(lambda u, v: smin(u, v, .10), [d] + [m_ball(f, tuple(q / np.linalg.norm(q) * .62), g.uniform(.32, .46)) for q in g.normal(size=(9, 3))]), 'wool', 260, sym=False, longest=1.2, hard=70), .97)]      # cotton wool, 1 in radius
def nest():      # 4.5 in radius: twigs and straw round a hollow
    g = np.random.default_rng(3); f = Field((-5.2, 5.2), (-.1, 2.1), (-5.2, 5.2), .19); r = np.hypot(f.X, f.Z); d = np.hypot(r - 3.4, (f.Y - .45) * .95) - 1.05 - .12 * np.sin(np.arctan2(f.Z, f.X) * 23 + f.Y * 5); d = smin(d, np.maximum(r - 3.2, f.Y - .22), .3); d = np.maximum(d, -f.Y); out = [solid(f, d, 'straw', 700, sym=False, longest=1.8, hard=50).tint(lambda x, y, z: np.tile((.56, .41, .21), (len(x), 1)) * (.80 + .30 * np.clip(y, 0, 1.2) + .14 * np.sin(np.arctan2(z, x) * 23 + y * 5))[:, None])]
    for i in range(34): a = g.uniform(0, TAU); R = g.uniform(2.9, 4.1); y = 1.45 - abs(R - 3.4) * .8 + g.uniform(-.1, .12); t = a + PI / 2 + g.uniform(-.5, .5); L = g.uniform(1.0, 1.9); c = np.array((R * cos(a), y, R * sin(a))); v = np.array((cos(t), g.uniform(-.12, .18), sin(t))); out.append(lit(col(tube([c - v * L, c, c + v * L], [.06, .10, .05], 'straw', 4), np.array((.72, .54, .28)) * g.uniform(.7, 1.2)), .95))
    return out
def egg(): return [lathe([(1.56 * -cos(t), 1.25 * sin(t) * (1 + .13 * cos(t))) for t in np.linspace(0, PI, 12)], 'egg', 18, 'y', angle=80).tint(lambda x, y, z: lay(np.tile((.95, .925, .83), (len(x), 1)), (.66, .57, .40), .8 * step(.42, .62, wob(x * 2 + 3, y * 2, z * 2, 1.))))]      # standing along Y, centre at the origin
def hatch():      # broken shell with a hatchling looking out towards +Z
    t = np.linspace(0, TAU, 21); rows = [[(r * cos(a), y + (.20 * (i % 2) if e else 0), r * sin(a)) for i, a in enumerate(t)] for r, y, e in ((.05, -.02, 0), (.75, .08, 0), (1.12, .42, 0), (1.18, .85, 1), (1.08, .84, 1), (.95, .45, 0), (.3, .2, 0))]; p = face(rows, 'egg', 60, (0, 0, 0), .95); q = p.V[p.F].mean(1); k = p.V[p.F]; nn = np.cross(k[:, 1] - k[:, 0], k[:, 2] - k[:, 0]); o = (np.hypot(q[:, 0], q[:, 2]) > 1.0) & (q[:, 1] < .7); p = p if (nn[o] * (q[o] - (0, .4, 0))).sum() > 0 else lit(grid_part(np.array(rows), 'egg', 60, True), .95); G_ = np.array((.50, .76, .36))
    f = Field((-.9, .9), (.1, 2.2), (-.9, 1.3), .075); d = smin(ell(f, (0, .75, -.1), (.55, .65, .55)), ell(f, (0, 1.5, .10), (.50, .46, .50)), .2); d = smin(d, ell(f, (0, 1.38, .58), (.32, .24, .38)), .15); d = smax(d, -f.box((0, 1.27, .9), (.5, .025, .45), .01), .03); out = [p, lit(solid(f, d, 'skin', 420, longest=.9, hard=70).tint(lambda x, y, z: lay(np.tile(G_, (len(x), 1)), (.90, .90, .62), step(1.25, 1.05, y) * step(.1, .4, z))), .95)]
    for s in (-1, 1): out += [lit(col(ball((s * .33, 1.68, .38), .15, 'gloss', 8, 5), WHT), 1), lit(col(ball((s * .36, 1.69, .49), .085, 'gloss', 6, 4), (.02, .02, .02)), 1), lit(col(ball((s * .62, .92, .72), .16, 'skin', 7, 4), G_ * .92), .95)]
    return out


# ------------------------------------------------------------------ things on the table
def crayon():      # wax crayon 10 long along X in the instance's colour, .6 in radius, axis at y = 0, point at -X
    return [lathe([(5, 0), (5, .50), (4.9, .56), (4.3, .56), (4.28, .60), (-3.4, .60), (-3.42, .54), (-3.7, .53), (-4.75, .22), (-5, .16), (-5, 0)][::-1], 'dyed', 14, 'x', angle=35)] + [lit(col(lathe([(x, .605), (x + .02, .615), (x + w, .615), (x + w + .02, .605)], 'flat', 14, 'x', angle=30), (.10, .10, .11)), 1) for x, w in ((3.55, .22), (-2.85, .22))] + [lit(col(lathe([(-.95, .604), (-.93, .612), (1.6, .612), (1.62, .604)], 'flat', 14, 'x', angle=30), (.95, .93, .86)), 1)]
def dinotub():      # tub 13.6 in radius, 15.6 high, full of spare dinosaurs
    out = [col(lathe([(0, 0), (0, 10.7), (.3, 11.1), (1.0, 11.1), (1.2, 10.9), (5.0, 11.7), (5.2, 12.0), (5.8, 12.05), (6.0, 11.85), (13.6, 12.9), (13.8, 13.5), (15.2, 13.7), (15.6, 13.4), (15.5, 12.7), (13.5, 12.2)], 'gloss', 48, 'y', angle=40), (.96, .77, .19)), lit(col(lathe([(13.6, 12.5), (13.0, 0)], 'flat', 24, 'y'), (.17, .16, .15)), .6)]
    out += [col(rbox((0, 13.2, s * 14.0), (5.4, .8, 1.6), .35, 'gloss', 2), (.96, .60, .14)) for s in (-1, 1)]; q = [([p for p in stego()], -4.5, 14.0, -3.2, .5, .55, .35), ([p for p in tricera()], 4.6, 13.6, 4.0, 2.4, .62, -.3), ([p for p in para(1)], 3.0, 12.8, -5.6, -.7, .66, .5), ([p for p in raptor()], -6.2, 14.4, 5.6, 1.2, 1.0, .2)]
    for ps, x, y, z, a, s, t in q: out += [lit(p.moved(rot('y', a) @ rot('z', t) * s, (x, y, z)), .95) for p in ps[:1]]
    return out
def juice():      # tumbler 7.6 in radius, 17 high, orange juice to 14.4, bendy straw
    out = [lit(col(lathe([(0, 0), (0, 5.9), (.3, 6.2), (1.0, 6.25), (17.0, 7.6), (17.25, 7.45), (17.0, 7.3), (14.45, 7.12)], 'clear', 36, 'y', angle=45).tint(lambda x, y, z: np.where((y < 14.6)[:, None], np.array((.97, .62, .17)), np.array((.84, .92, .95)))), (.97, .62, .17)), .95)]; out[0].tint(lambda x, y, z: lay(np.tile((.97, .60, .15), (len(x), 1)), (.86, .93, .96), step(14.3, 14.7, y)))
    out += [lit(col(lathe([(14.45, 7.15), (14.6, 6.8), (14.5, 0)], 'gloss', 32, 'y'), (.98, .66, .20)), .95)] + [lit(col(tube([(-2.6, 13.6, 0), (1.2, 20.6, 0), (1.7, 21.5, 0), (3.2, 22.3, 0), (7.4, 23.0, 0)], .52, 'gloss', 10, round_=.5), (.90, .24, .20)), .95)] + [lit(col(lathe([(-.05, .54), (0, .64), (.05, .54)], 'gloss', 10, 'x').moved(rot('z', 1.05 - i * .13), (1.25 + .1 * i + .03 * i * i, 20.7 + .22 * i - .01 * i * i, 0)), (.96, .94, .90)), 1) for i in range(5)]
    # slice of orange on the rim
    M = rot('y', .4); out += [lit(p.moved(M, (-6.9, 17.6, 2.2)), .97) for p in [col(lathe([(-.35, 0), (-.35, 2.9), (0, 3.1), (.35, 2.9), (.35, 0)], 'gloss', 28, 'z', angle=30), (.98, .55, .08))] + [col(lathe([(s * .36, 2.75), (s * .38, 2.6), (s * .38, 0)][::s], 'flat', 24, 'z'), (1., .80, .42)) for s in (-1, 1)]]
    return out
def lens():      # magnifying glass: ring of 8 radius at y = 1, handle from (6.8, 6) to (20, 13.6); the glass comes from the game
    M = rot('y', -math.atan2(9.5, 13.5)); return [lathe([(.35, 7.55), (.3, 8.2), (.5, 8.8), (1.5, 8.8), (1.7, 8.2), (1.65, 7.55), (1.25, 7.35), (.75, 7.35), (.35, 7.55)], 'steel', 56, 'y', angle=40)] + [p.moved(M, (0, 1.1, 0)) for p in [lathe([(8.6, .5), (8.8, .85), (9.6, .85), (9.8, .62), (10.6, .62), (10.7, 1.0), (11.6, 1.02), (11.7, .9)], 'steel', 16, 'x', angle=30), col(lathe([(11.6, .85), (11.7, 1.05), (13, 1.2), (17, 1.0), (21, 1.15), (23.2, 1.25), (24, 1.0), (24.2, 0)], 'gloss', 18, 'x', angle=50), (.82, .22, .18))]]


PROPS = dict(rexbody=rexbody, rexhead=rexhead, rexjaw=rexjaw, stego=stego, stegtail=stegtail, brachio=brachio, bneck=bneck, btail=btail, tricera=tricera, ankylo=ankylo, para0=lambda: para(0), para1=lambda: para(1), raptor=raptor, ptero=ptero, pstand=pstand, fern0=lambda: fern(0), fern1=lambda: fern(1), cycad0=lambda: cycad(0), cycad1=lambda: cycad(1), leaftree=leaftree,
             tuft0=lambda: tuft(0), tuft1=lambda: tuft(1), reed=reed, shroom=shroom, flower=flower, log0=lambda: log(0), log1=lambda: log(1), stump=stump, stone0=lambda: stone(0), stone1=lambda: stone(1), stone2=lambda: stone(2), big0=lambda: stone(3, 260), big1=lambda: stone(4, 260), bone=bone, rib0=lambda: rib(0), rib1=lambda: rib(1), rib2=lambda: rib(2), vert=vert, dskull=dskull, mammoth=mammoth,
             volc=volc, puff0=lambda: puff(0), puff1=lambda: puff(1), nest=nest, egg=egg, hatch=hatch, crayon=crayon, dinotub=dinotub, juice=juice, lens=lens)
