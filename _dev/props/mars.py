"""Mars Rover Run: spacecraft, habitat, rocks and the model maker's things. Foot at y = 0 unless noted; flag, canopy, glass and printed faces come from the game."""
from vh_lib import *
from garden import mix, lay, step, wob, sheet, join, split, paint, align
from gingerbread import col, facet, bx
from toybox import cap, chain, extr
from fouer import lit
cos, sin = math.cos, math.sin
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 20 glowing, 25 pebble x instance, 28 weathered wood, 36 toy wood)
MAT.update(any=((1, 1, 1), .75, 0, 0, 0), white=((.93, .92, .88), .42, 0, .25, 0), off=((.82, .79, .72), .55, 0, 0, 0), foil=((1, .74, .30), .30, .70, 0, 0), alu=((.74, .76, .79), .36, .60, 0, 0), dark=((.20, .20, .215), .48, .45, 0, 0), black=((.05, .05, .056), .55, 0, 0, 0), brass=((.86, .66, .32), .28, .75, 0, 0),
           cell=((1, 1, 1), .16, .15, 1, 0), dcell=((1, 1, 1), .42, .10, 0, 0), lens=((.02, .025, .05), .05, .2, 1, 0), visor=((.95, .62, .18), .10, .70, 1, 0), suit=((.93, .91, .87), .85, 0, 0, 0), orange=((.98, .36, .06), .42, 0, .3, 0), lampw=((1, .80, .48), .5, 0, 0, 20), winl=((1, .70, .34), .4, 0, 0, 20),
           rock=((1, 1, 1), .92, 0, 0, 25), stone=((1, 1, 1), .85, 0, 0, 1), iron=((1, 1, 1), .38, .60, 0, 0), leaf=((1, 1, 1), .6, 0, 0, 0), soil=((.20, .12, .07), 1, 0, 0, 0), wood=((.88, .72, .48), .7, 0, 0, 36), walnut=((.33, .19, .10), .42, 0, .4, 0), handle=((.07, .14, .36), .22, 0, 1, 0), hair=((1, 1, 1), .7, 0, 0, 0),
           glassy=((.80, .84, .85), .08, 0, 1, 0), paint=((.50, .15, .05), .12, 0, 1, 0), tubem=((.90, .87, .81), .34, .30, 0, 0), gloss=((.05, .05, .055), .2, 0, 1, 0), red=((.80, .11, .07), .3, 0, .6, 0))
E = lambda f, c, s: (np.sqrt(((f.X - c[0]) / s[0]) ** 2 + ((f.Y - c[1]) / s[1]) ** 2 + ((f.Z - c[2]) / s[2]) ** 2) - 1) * min(s)
def at(ps, x=0., y=0., z=0., ry=0., s=1., M=None): return [p.moved((np.eye(3) if M is None else M) @ rot('y', ry) * s, (x, y, z)) for p in ps]
def rod(a, b, r, mat, n=6): return lit(tube([a, b], r, mat, n), .75)
def dusty(p, base, dust, lo=.35, hi=.85, vary=.10, k=2.6):      # dust lies on what looks up
    P = p.V[p.F]; t = np.clip((p.N[..., 1] - lo) / (hi - lo), 0, 1)[..., None]; t = t * t * (3 - 2 * t)
    p.C = np.clip((np.array(base) * (1 - t) + np.array(dust) * t) * (1 + vary * wob(P[..., 0] * k, P[..., 1] * k * 1.7, P[..., 2] * k))[..., None], 0, 1); return p
def dirt(p, h=1.2, c=(.72, .40, .24), k=.75):      # red dust climbing up from the ground
    P = p.V[p.F]; t = (np.clip(1 - P[..., 1] / h, 0, 1) ** 1.3 * k)[..., None]; own = p.C if getattr(p, 'C', None) is not None else np.ones(P.shape) * MAT[p.mat][0]; p.C = np.clip(own * (1 - t) + np.array(c) * t, 0, 1); return p


# ------------------------------------------------------------------ stones
BAS, DUST = (.27, .205, .18), (.58, .315, .19)
def rock(k, tris=300, h=.055):      # basalt block split along planes, about 1 in radius, sunk a little into the ground
    g = np.random.default_rng(40 + k); f = Field((-1.35, 1.35), (-.62, 1.1), (-1.35, 1.35), h); P = np.stack(np.broadcast_arrays(f.X, f.Y, f.Z), -1); d = np.full(P.shape[:-1], -9.); up = (.72, .92, .56, .80, .60, .74)[k % 6]
    for i in range(15): v = g.normal(size=3); v[1] = abs(v[1]) * .8 - .15; v /= np.linalg.norm(v); d = np.maximum(d, (P * v).sum(-1) - g.uniform(.66, .98) * (up if v[1] > .6 else 1))
    a = g.uniform(-.35, .35, 2); l = (f.Y + a[0] * f.X + a[1] * f.Z) * 2.6 + k * .37; d = d + .045 * (np.abs(l % 1 - .5) < .09) + .05 * wob(f.X * 2.3 + k, f.Y * 2.7, f.Z * 2.3) + .02 * wob(f.X * 6, f.Y * 6 + k, f.Z * 6)
    for i in range(4 if tris > 150 else 0): v = g.normal(size=3); v[1] = abs(v[1]) * .5; v /= np.linalg.norm(v); d = np.maximum(d, -(np.sqrt(((P - v * 1.12) ** 2).sum(-1)) - g.uniform(.24, .40)))      # chips
    p = solid(f, np.maximum(d, -f.Y - .5), 'rock', tris, sym=False, hard=34, longest=1.4)
    return [dusty(p, np.array(BAS) * (1, .88, 1.18, .95, 1.1, .85)[k % 6], DUST)]
def roller(tris=420, seed=3):      # rounded boulder, radius 1, middle at the origin
    f = Field((-1.2, 1.2), (-1.2, 1.2), (-1.2, 1.2), .06); g = np.random.default_rng(seed); d = f.ball((0, 0, 0), .99) + .055 * wob(f.X * 2.2 + seed, f.Y * 2.4, f.Z * 2.1) + .025 * wob(f.X * 5, f.Y * 5 + seed, f.Z * 5)
    for i in range(9): v = g.normal(size=3); v /= np.linalg.norm(v); d = smax(d, v[0] * f.X + v[1] * f.Y + v[2] * f.Z - g.uniform(.82, .92), .05)
    for i in range(9): v = g.normal(size=3); v /= np.linalg.norm(v); d = smax(d, -f.ball(tuple(v * 1.06), g.uniform(.16, .30)), .05)
    p = solid(f, d, 'rock', tris, sym=False, hard=42, longest=1.2); q = np.array(p.V[p.F]); w = wob(q[..., 0] * 2.1 + 1, q[..., 1] * 2.3, q[..., 2] * 2.2)
    p.C = np.clip((np.array(BAS) * 1.15 + (np.array(DUST) - np.array(BAS)) * np.clip(w * .7 + .35, 0, 1)[..., None]), 0, 1); return [p]
def estone(k):      # pale stone at the edge of the road, about 1 in radius
    f = Field((-1.3, 1.3), (-.55, .95), (-1.2, 1.2), .11); g = np.random.default_rng(70 + k); d = E(f, (0, .05, 0), (1.02, (.78, .66, .84)[k], .92))
    for i in range(6): v = g.normal(size=3); v[1] = abs(v[1]); v /= np.linalg.norm(v); d = smax(d, v[0] * f.X + v[1] * f.Y + v[2] * f.Z - g.uniform(.62, .84), .05)
    p = solid(f, np.maximum(d, -f.Y - .42), 'stone', 44, sym=False, hard=40, longest=2); P = p.V[p.F]; t = np.clip(.42 - P[..., 1] * 1.3, 0, .75)[..., None]; p.C = np.array((1., 1, 1)) * (1 - t) + np.array((.86, .56, .40)) * t; return [p]
def cairn():      # stack of flat stones, 3 high
    out = []; y = 0.
    for i, (s, t) in enumerate(((1.12, .62), (.92, .58), (.74, .50), (.54, .44), (.34, .40))): out += at(rock((2, 4, 2, 4, 0)[i], 130, .08), (.06, -.07, .05, -.04, .03)[i], y + .30 * t, (.03, .05, -.05, .04, 0)[i], i * 1.9, 1, np.diag([s, t, s]) @ rot('z', (.04, -.06, .05, -.05, .1)[i])); y += (.62, .60, .48, .42, .3)[i] * 1.02
    return out
def meteorite():      # iron with thumbprints from the fall, 2.4 in radius
    f = Field((-2.7, 2.7), (-1.1, 2.4), (-2.4, 2.4), .11); g = np.random.default_rng(5); d = E(f, (0, .5, 0), (2.35, 1.65, 1.9)) + .10 * wob(f.X * 1.1, f.Y * 1.2, f.Z * 1.1)
    for i in range(34): a = g.uniform(0, TAU); e = g.uniform(-.1, 1.4); n = np.array((cos(a) * cos(e), sin(e), sin(a) * cos(e))); d = smax(d, -f.ball(tuple(n * (2.55, 1.85, 2.1) + (0, .5, 0)), g.uniform(.34, .62)), .10)
    p = solid(f, np.maximum(d, -f.Y - .8), 'iron', 900, sym=False, hard=44, longest=1.1); return [dusty(p, (.30, .275, .26), (.46, .27, .18), .72, 1.0, .10, 1.4)]


# ------------------------------------------------------------------ parts of spacecraft
def crinkle(f, a=.035, k=2.6): return a * (np.abs(wob(f.X * k, f.Y * k * 1.1, f.Z * k + 2)) + .6 * np.abs(wob(f.X * k * 2.1 + 3, f.Y * k * 2.2, f.Z * k * 2.2)))
def gild(p): c = np.random.default_rng(len(p.F)).uniform(.78, 1.12, len(p.F)); p.C = np.clip(np.ones((len(p.F), 3, 3)) * MAT['foil'][0] * c[:, None, None], 0, 1); return p
def dishp(r, dep, mat='white'):      # dish open towards +Y with its feed
    pr = [(dep * t * t, r * t) for t in (0, .35, .7, 1)]; return [lathe([(y - .03 * r, x) for y, x in pr] + [(y + .02 * r, x) for y, x in pr[::-1]], mat, 18, 'y'), *[rod((r * .8 * cos(a), dep * .64, r * .8 * sin(a)), (0, dep * 2.4, 0), .025 * r, 'alu', 4) for a in (0, 2.1, 4.2)], lathe([(dep * 2.3, .02), (dep * 2.3, .11 * r), (dep * 2.7, .08 * r), (dep * 2.7, 0)], 'dark', 8, 'y')]
def panel(w, d, nx, nz, mat='cell', c=(.055, .10, .27), t=.10, back=True, dust=0.):      # solar panel in the plane y = 0..t with its middle at the origin
    out = [rbox((0, t / 2 - .02, 0), (w, t, d), t * .3, 'alu')]; g = np.random.default_rng(nx * 7 + nz); V, F, C = [], [], []; a, b = (w - .10) / nx, (d - .10) / nz; m = .05 * min(a, b)
    for i in range(nx):
        for j in range(nz):
            x0, z0 = -w / 2 + .05 + i * a + m, -d / 2 + .05 + j * b + m; x1, z1 = x0 + a - 2 * m, z0 + b - 2 * m; n = len(V); V += [(x0, t + .004, z0), (x0, t + .004, z1), (x1, t + .004, z1), (x1, t + .004, z0)]; F += [(n, n + 1, n + 2), (n, n + 2, n + 3)]; q = np.array(c) * g.uniform(.75, 1.3); q = q * (1 - dust) + np.array((.60, .34, .20)) * dust * g.uniform(.7, 1.1); C += [[q, q * 1.15, q * 1.3], [q, q * 1.3, q * .95]]
    N = np.zeros((len(F), 3, 3)); N[..., 1] = 1; p = Part(np.array(V), np.array(F), N, mat); p.C = np.clip(np.array(C), 0, 1); return out + [lit(p, 1)]
def wheel(r=.75, w=.62):      # rover wheel, axle along Z: aluminium drum with cleats, bent spokes
    out = [lathe([(-w / 2, r * .84), (-w / 2, r * .93), (0, r * .97), (w / 2, r * .93), (w / 2, r * .84)], 'alu', 18, 'z'), lathe([(w / 2, r * .84), (.08, r * .80), (-.08, r * .80), (-w / 2, r * .84)], 'dark', 18, 'z'), lathe([(-w * .36, 0), (-w * .36, r * .26), (w * .42, r * .26), (w * .46, r * .2), (w * .46, 0)], 'dark', 10, 'z')]
    for i in range(12): a = i / 12 * TAU; out.append(bx((r * .965 * cos(a), r * .965 * sin(a), 0), (.10 * r, .07 * r, w), 'alu', rot('z', a)))
    for i in range(6): a = i / 6 * TAU + .2; out.append(lit(tube([(r * .2 * cos(a), r * .2 * sin(a), w * .3), (r * .55 * cos(a + .25), r * .55 * sin(a + .25), w * .34), (r * .85 * cos(a + .1), r * .85 * sin(a + .1), w * .12)], .055 * r, 'alu', 4), .7))
    return out
def eyes(x, y, z, w=1.4, h=.5):      # camera head looking towards +X
    out = [rbox((x, y, z), (h * 1.5, h, w), h * .18, 'white'), rbox((x - h * .1, y + h * .55, z), (h * 1.0, h * .12, w * .8), .02, 'alu')]
    for dz, r in ((-w * .32, .15), (w * .32, .15), (0, .09)): out += [lathe([(h * .70, 0), (h * .70, r * h * 2.6), (h * .92, r * h * 2.6), (h * .92, r * h * 2.0), (h * .80, r * h * 1.8)], 'black', 10, 'x', (x, y, z + dz)), lathe([(h * .82, r * h * 1.9), (h * .86, 0)], 'lens', 10, 'x', (x, y, z + dz))]
    return out


# ------------------------------------------------------------------ lander
def lander():      # 12 across with its legs, two round solar wings along X
    y0 = 3.5; f = Field((-3.8, 3.8), (2.1, 5.7), (-3.8, 3.8), .10); A = [i / 8 * TAU + PI / 8 for i in range(8)]; o = np.max(np.broadcast_arrays(*[f.X * cos(a) + f.Z * sin(a) for a in A]), 0); r = 3.32 - .55 * np.clip((3.6 - f.Y) / 1.3, 0, 1)
    d = smax(o - r, np.abs(f.Y - 3.85) - 1.55, .12) + crinkle(f, .07, 1.7); out = [gild(solid(f, d, 'foil', 900, sym=False, hard=14, longest=1.6))]
    oct_ = lambda r0: [(r0 * cos(a + PI / 8), r0 * sin(a + PI / 8)) for a in A]
    out += [lathe([(5.34, 0), (5.34, 3.72), (5.42, 3.82), (5.58, 3.82), (5.66, 3.72), (5.66, 0)], 'white', 8, 'y', angle=20).moved(rot('y', PI / 8)), lathe([(2.22, 0), (2.12, .9), (2.12, 2.4), (2.3, 2.6)], 'dark', 8, 'y', angle=20).moved(rot('y', PI / 8))]
    for i, a in enumerate(A): out += [lit(bx((3.42 * cos(a), 3.95, 3.42 * sin(a)), (.05, 1.0, 1.35), ('white', 'off')[i % 2], rot('y', -a)), .8)]      # panels on the foil
    for i in range(8): a = i / 8 * TAU; out.append(lit(tube([(3.52 * cos(a), 5.4, 3.52 * sin(a)), (3.55 * cos(a), 3.5, 3.55 * sin(a)), (2.95 * cos(a), 2.3, 2.95 * sin(a))], .06, 'alu', 4), .7))
    for i in range(3):      # engines
        a = i / 3 * TAU + .5; out += [q.moved(t=(1.3 * cos(a), 2.25, 1.3 * sin(a))) for q in [lathe([(-1.0, .62), (-.9, .56), (-.3, .28), (-.12, .20), (.05, .26), (.05, 0)], 'dark', 14, 'y'), lathe([(-.3, .24), (-.96, .57)], 'black', 14, 'y'), lathe([(-.86, .555), (-.80, .57), (-.74, .52)], 'alu', 14, 'y')]]
    for a in (PI / 4, PI * 3 / 4, PI * 5 / 4, PI * 7 / 4):      # legs with foil round the shock absorbers; tanks between them
        c, s = cos(a), sin(a); foot = np.array((c * 6.0, .42, s * 6.0)); top = np.array((c * 3.3, 4.2, s * 3.3)); m = top * .45 + foot * .55
        out += [rod(top, m, .20, 'white', 8), rod(m, foot, .125, 'alu', 7), gild(lit(tube([top * .60 + foot * .40, top * .54 + foot * .46, top * .42 + foot * .58, top * .36 + foot * .64], [.24, .31, .31, .24], 'foil', 8), .85))]
        for k in (-.38, .38): out += [rod((cos(a + k) * 2.75, 2.6, sin(a + k) * 2.75), top * .22 + foot * .78, .085, 'alu', 6)]
        out += [dirt(lathe([(.0, 0), (.0, .84), (.05, .95), (.13, .98), (.17, .92), (.12, .55), (.2, .34), (.42, .20), (.46, 0)], 'alu', 16, 'y', (foot[0], .03, foot[2])), .3)]
    for i, m in enumerate(('foil', 'white', 'foil', 'white')): a = i * PI / 2; p = ball((3.0 * cos(a), 2.85, 3.0 * sin(a)), .62, m, 12, 8); out.append(gild(p) if m == 'foil' else p)
    for s in (-1, 1):      # wings: ten segments of cells on ribs
        W = []; V, F, C = [], [], []; g = np.random.default_rng(9 + s)
        for i in range(10):
            a0, a1 = i / 10 * TAU + .035, (i + 1) / 10 * TAU - .035
            for j in range(5):
                r0, r1 = .55 + j * .69, .55 + j * .69 + .62; n = len(V); V += [(r * cos(a), .115 + .0475 * r, r * sin(a)) for r, a in ((r0, a0), (r0, a1), (r1, a1), (r1, a0))]; F += [(n, n + 1, n + 2), (n, n + 2, n + 3)]; q = np.array((.055, .10, .28)) * g.uniform(.75, 1.35); C += [[q, q * 1.1, q * 1.3], [q, q * 1.3, q * .9]]
        N = np.zeros((len(F), 3, 3)); N[..., 1] = 1; p = Part(np.array(V), np.array(F), N, 'cell'); p.C = np.array(C); W.append(lit(p, 1))
        W += [lathe([(-.10, 0), (-.08, .6), (.05, 4.0), (.10, 4.12), (.22, 4.12), (.255, 4.02), (.08, .5), (.16, .42), (.26, .30), (.26, 0)], 'white', 20, 'y', angle=30)]
        for i in range(10): a = i / 10 * TAU; W.append(lit(tube([(.4 * cos(a), .14, .4 * sin(a)), (2.4 * cos(a), .19, 2.4 * sin(a)), (4.05 * cos(a), .29, 4.05 * sin(a))], .045, 'alu', 4), .85))
        out += [q.moved(rot('z', -s * .06), (s * 8.0, 5.56, 0)) for q in W] + [rod((s * 3.5, 5.5, 0), (s * 4.6, 5.62, 0), .22, 'alu', 8), rod((s * 3.3, 4.2, .5), (s * 5.4, 5.52, .3), .07, 'alu', 5), rod((s * 3.3, 4.2, -.5), (s * 5.4, 5.52, -.3), .07, 'alu', 5)]
    Y = 5.66; out += [lathe([(Y, 0), (Y, 1.32), (Y + .22, 1.36), (Y + .26, 1.2)], 'alu', 18, 'y', (-1.4, 0, 1.0)), gild(ball((-1.4, Y + .1, 1.0), 1.18, 'foil', 16, 9, lo=0)), rod((-1.4, Y + 1.2, 1.0), (-1.4, Y + 1.7, 1.0), .05, 'alu', 5)]      # dome of the seismometer
    out += [rbox((1.4, Y + .45, -1.3), (1.7, .9, 1.2), .10, 'white'), rbox((1.4, Y + .93, -1.3), (1.3, .08, .85), .03, 'dark'), rbox((2.4, Y + .2, .1), (.6, .4, .8), .06, 'off'), rbox((-.2, Y + .16, -2.2), (1.2, .32, .7), .06, 'orange')] + [lit(bx((.95 + i * .3, Y + .45, -.68), (.07, .7, .05), 'dark'), .8) for i in range(4)]
    out += [rod((.6, Y, 1.8), (.6, Y + 3.2, 1.8), .11, 'white', 8), lathe([(Y, 0), (Y, .30), (Y + .2, .30), (Y + .26, .16)], 'alu', 10, 'y', (.6, 0, 1.8))] + eyes(.65, Y + 3.45, 1.8, 1.45, .56)
    out += [q.moved(rot('z', .55) @ rot('x', .5), (-1.8, Y + 1.3, -1.3)) for q in dishp(1.15, .30)] + [rod((-1.7, Y, -1.1), (-1.82, Y + 1.32, -1.32), .09, 'alu')]
    J = [np.array(q) for q in ((2.6, Y + .15, .9), (4.7, Y + 1.0, 1.5), (3.2, Y + 1.25, 2.6), (2.9, Y + .75, 2.75))]; out += [rod(J[0], J[1], .15, 'white', 7), rod(J[1], J[2], .12, 'white', 7), rod(J[2], J[3], .09, 'alu', 6)] + [ball(q, r, 'dark', 9, 6) for q, r in zip(J[:3], (.26, .23, .18))]
    out += [lit(q, .8).moved(t=J[3]) for q in (bx((0, -.25, 0), (.55, .08, .5), 'alu'), bx((-.26, -.05, 0), (.06, .4, .5), 'alu'), bx((0, -.05, .24), (.55, .4, .05), 'alu'), bx((0, -.05, -.24), (.55, .4, .05), 'alu'))]
    out += [rod((-2.6, Y, -.4), (-2.9, Y + 2.5, -.6), .055, 'alu', 5), rod((-3.3, Y + 2.45, -.6), (-2.2, Y + 2.45, -.6), .04, 'alu', 4)] + [ball((x, Y + 2.62, -.6), .13, 'white', 7, 5) for x in (-3.3, -2.2)] + [rod((-3.3, Y + 2.45, -.6), (-3.3, Y + 2.6, -.6), .03, 'alu', 4), rod((-2.2, Y + 2.45, -.6), (-2.2, Y + 2.6, -.6), .03, 'alu', 4)]
    a = 1.35; M = rot('y', -a + PI / 2)      # ladder on the side towards the road
    L = [rod((s * .42, 5.2, 3.55), (s * .42, .55, 4.35), .055, 'alu', 5) for s in (-1, 1)] + [rod((-.42, 5.0 - i * .52, 3.585 + i * .0895), (.42, 5.0 - i * .52, 3.585 + i * .0895), .04, 'alu', 4) for i in range(9)] + [lit(bx((0, 5.3, 3.75), (1.3, .08, .8), 'alu'), .8)]
    return out + [q.moved(M) for q in L]
def flagpole(): return [dirt(rod((0, -.2, 0), (0, 7.15, 0), .085, 'alu', 8), .6), gild(ball((0, 7.25, 0), .19, 'foil', 10, 7)), dirt(lathe([(0, 0), (0, .55), (.10, .5), (.22, .24), (.6, .16), (.6, 0)], 'off', 10, 'y'), .4)] + [rod((.7 * cos(a), .0, .7 * sin(a)), (0, 1.5, 0), .035, 'alu', 4) for a in (.5, 2.6, 4.7)] + [lathe([(y, .12), (y + .12, .12)], 'dark', 8, 'y') for y in (5.0, 6.9)]
def backshell():      # lying on its side, half dug in; its middle at the origin
    b = lathe([(0, 2.7), (.02, 3.0), (.12, 3.08), (.30, 3.06), (1.4, 2.24), (2.5, 1.34), (2.72, 1.12), (2.80, .8), (2.80, 0)], 'white', 32, 'y', angle=26); b.tint(lambda x, y, z: mix(np.tile((.96, .93, .87), (len(x), 1)), np.array((.20, .15, .12)), np.clip(1.15 - y * 1.1 + .35 * wob(np.arctan2(z, x) * 4, y * 1.5, x * 0), 0, 1) ** 1.3))
    out = [b, lit(lathe([(2.70, 0), (2.60, 1.05), (1.4, 2.12), (.2, 2.92), (0, 2.7)], 'off', 32, 'y', angle=30).tint(lambda x, y, z: np.tile((.42, .36, .32), (len(x), 1)) * (.8 + .25 * np.sin(y * 9))[:, None]), .6)]
    for i in range(8): a = i / 8 * TAU; out.append(lit(tube([(3.09 * cos(a), .3, 3.09 * sin(a)), (2.27 * cos(a), 1.42, 2.27 * sin(a)), (1.37 * cos(a), 2.52, 1.37 * sin(a))], .06, 'off', 4), .85))
    for i in range(4): a = i / 4 * TAU + .4; out += [lathe([(-.05, 0), (-.05, .24), (.05, .24), (.05, 0)], 'dark', 10, 'y').moved(rot('y', -a) @ rot('z', -.94), (2.66 * cos(a), .9, 2.66 * sin(a)))]
    out += [lathe([(2.78, .95), (2.95, .95), (2.95, .75), (2.80, .7)], 'orange', 20, 'y'), lathe([(2.8, .5), (3.15, .42), (3.2, .3), (3.2, 0)], 'alu', 12, 'y')]
    return [q.moved(rot('z', PI / 2 - .25)) for q in out]


# ------------------------------------------------------------------ rovers and the helicopter
def oldrover():      # six wheels, dusty solar wings, 6.4 long, looks towards +X
    out = []
    for x in (2.3, .1, -2.1):
        for s in (-1, 1): out += [dirt(q.moved(np.diag([1, 1, s]) if s > 0 else rot('y', PI), (x, .75, s * 1.9)), 1.3, k=.6) for q in wheel()]
    for s in (-1, 1):
        z = s * 1.50; H = [np.array(p) for p in ((2.3, .75, z), (2.25, 1.35, z), (.9, 1.95, z), (-.8, 1.35, z), (.1, .75, z), (-2.1, .75, z))]
        out += [lit(tube([H[0], H[1], H[2], H[3]], .11, 'white', 6, round_=.3), .8), lit(tube([H[4], H[3] + (.45, -.12, 0), H[3], H[3] + (-.6, -.1, 0), H[5]], .095, 'white', 6, round_=.25), .8), lathe([(-.16, 0), (-.16, .2), (.16, .2), (.16, 0)], 'dark', 10, 'z', tuple(H[2])), lathe([(-.15, 0), (-.15, .17), (.15, .17), (.15, 0)], 'dark', 10, 'z', tuple(H[3])), rod(H[2] - (0, 0, s * .1), (.9, 1.95, s * 1.0), .10, 'alu')]
    f = Field((-2.0, 2.0), (1.2, 2.6), (-1.4, 1.4), .07); out += [gild(solid(f, f.box((0, 1.9, 0), (1.78, .52, 1.16), .12) + crinkle(f, .05, 2.2), 'foil', 420, sym=False, hard=16, longest=1.4)), rbox((0, 2.5, 0), (4.0, .13, 2.7), .04, 'white')]
    dc = (.10, .10, .17); pn = lambda w, d, nx, nz, x, z, rz, rx: [q.moved(rot('x', rx) @ rot('z', rz), (x, 2.60, z)) for q in panel(w, d, nx, nz, 'dcell', dc, dust=.45)]
    out += pn(4.2, 2.7, 8, 5, -.1, 0, 0, 0) + pn(3.6, 1.75, 7, 3, -.3, 2.28, 0, .10) + pn(3.6, 1.75, 7, 3, -.3, -2.28, 0, -.10) + pn(1.35, 3.0, 2, 6, -2.95, 0, .08, 0)
    out += [rod((1.5, 2.6, .8), (1.5, 4.68, .8), .10, 'white', 8), lathe([(2.6, 0), (2.6, .28), (2.8, .28), (2.86, .14)], 'alu', 10, 'y', (1.5, 0, .8))] + eyes(1.55, 4.9, .8, 1.15, .45) + [q.moved(rot('z', -.5) @ rot('x', -.45), (-.6, 3.25, -.9)) for q in dishp(.88, .25)] + [rod((-.6, 2.65, -.9), (-.6, 3.27, -.9), .07, 'alu'), rod((-1.3, 2.65, 1.0), (-1.3, 4.1, 1.0), .035, 'black', 4), lathe([(2.68, .16), (2.95, .16), (3.0, .1), (3.0, 0)], 'white', 10, 'y', (-1.6, 0, -.7))]
    J = [np.array(q) for q in ((1.7, 1.8, -.7), (3.0, 2.05, -.7), (3.3, 1.35, -.5))]; out += [rod(J[0], J[1], .09, 'white'), rod(J[1], J[2], .07, 'white')] + [ball(q, .13, 'dark', 8, 5) for q in J[:2]] + [lathe([(-.16, 0), (-.16, .2), (.16, .2), (.16, 0)], 'alu', 10, 'x', tuple(J[2]))]
    return out
def blade(L=2.9, w=.40):      # rotor blade from the hub along +X, twisted
    R = []
    for u in np.linspace(.06, 1, 7): c = w * (.45 + 1.3 * u * (1 - u) ** .6 * 1.6 + .0) * (1 if u < .99 else .5); t = .30 * (1 - .7 * u); x = L * u; R.append([(x, y * cos(t) - z * sin(t), z * cos(t) + y * sin(t)) for y, z in ((0, -c * .5), (.045, -c * .15), (.03, c * .2), (0, c * .5), (-.02, c * .1), (0, -c * .5))])
    p = grid_part(np.array(R), 'gloss', 50); p = p if (p.N * (p.V[p.F] * (0, 1, 1))).sum() > 0 else grid_part(np.array(R), 'gloss', 50, True); return lit(p, .9)
def drone():      # coaxial helicopter, 4.3 high, rotors 5.8 across
    f = Field((-.85, .85), (.9, 2.2), (-.85, .85), .045); out = [gild(solid(f, f.box((0, 1.55, 0), (.58, .46, .58), .10) + crinkle(f, .035, 3.4), 'foil', 260, sym=False, hard=16, longest=.9)), rbox((0, 2.08, 0), (1.36, .12, 1.36), .04, 'white'), lathe([(.55, .15), (.62, .17), (.64, .10)], 'lens', 10, 'x', (0, 1.5, .1)), lathe([(.5, .22), (.60, .22), (.60, .15)], 'black', 10, 'x', (0, 1.5, .1))]
    for sx in (-1, 1):
        for sz in (-1, 1): out += [lit(tube([(sx * .5, 1.95, sz * .5), (sx * .95, 1.35, sz * .95), (sx * 1.5, .06, sz * 1.5)], [.075, .065, .045], 'white', 6), .8), dirt(lathe([(0, 0), (0, .17), (.05, .20), (.12, .12), (.16, 0)], 'white', 10, 'y', (sx * 1.5, .02, sz * 1.5)), .2)]
    out += [rod((0, 2.1, 0), (0, 4.0, 0), .075, 'alu', 8)]
    for y, a in ((2.75, .3), (3.25, 1.1)):
        out += [lathe([(y - .16, 0), (y - .16, .2), (y - .05, .24), (y + .06, .24), (y + .13, .14), (y + .13, .0)], 'dark', 12, 'y')] + [blade().moved(rot('y', -(a + o)), (0, y, 0)) for o in (0, PI)] + [rod((0, y - .02, 0), (.42 * cos(a + o), y - .02, .42 * sin(a + o)), .07, 'alu', 5) for o in (0, PI)]
    return out + at(panel(1.5, 1.0, 6, 4, t=.07), 0, 4.0, 0) + [rod((.5, 4.05, -.3), (.5, 4.7, -.3), .02, 'black', 4)]


# ------------------------------------------------------------------ habitat
def _geo(R=7.5, sy=.82):      # same triangles as the game's glass: icosahedron divided by three, upper half
    t = (1 + 5 ** .5) / 2; V = [(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0), (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t), (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)]
    F = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11), (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8), (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9), (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]; ed = {}
    for f in F:
        a, b, c = (np.array(V[i], float) for i in f); P = lambda i, j: (lambda q: q / np.linalg.norm(q) * R)(a + (b - a) * i / 3 + (c - a) * j / 3)
        for i in range(3):
            for j in range(3 - i):
                for q in ([P(i, j), P(i + 1, j), P(i, j + 1)],) + (([P(i + 1, j), P(i + 1, j + 1), P(i, j + 1)],) if i + j < 2 else ()):
                    if (q[0][1] + q[1][1] + q[2][1]) / 3 <= .2: continue
                    q = [np.array((p[0], max(0, p[1]) * sy, p[2])) for p in q]
                    for u, v in ((0, 1), (1, 2), (2, 0)): k = tuple(sorted((tuple(np.round(q[u], 2)), tuple(np.round(q[v], 2))))); ed[k] = 1
    return [e for e in ed if e[0] != e[1]]
def dome():      # frame of the greenhouse, foot of the glass at y = 0
    ed = _geo(); N = {p for e in ed for p in e}; out = [lit(tube([np.array(a), np.array(b)], .085, 'white', 4, caps=False), .95) for a, b in ed]
    return out + [lit(ball(p, .17, 'alu', 6, 4), .95) for p in N if p[1] > .1]
def _head(x, z, s, g):      # lettuce
    c = np.array(((.36, .62, .20), (.52, .74, .28), (.28, .50, .22), (.50, .24, .30))[g.integers(4)]); out = []
    for r_, n, h in ((1.0, 6, .30), (.55, 5, .62)):
        for i in range(n): a = i / n * TAU + r_ * 2 + x; w = .42 * r_ + .12; out.append(lit(col(Part(np.array([(0, .05, 0), (cos(a - w) * r_ * .7, h * .8, sin(a - w) * r_ * .7), (cos(a) * r_, h, sin(a) * r_), (cos(a + w) * r_ * .7, h * .8, sin(a + w) * r_ * .7)]), np.array([(0, 2, 1), (0, 3, 2)]), np.tile((0, 1., 0), (2, 3, 1)), 'leaf'), tuple(c * (1.0 if r_ > .8 else 1.25))), .9))
    return [q.moved(np.eye(3) * s, (x, .56, z)) for q in out]
def beds():      # what grows in the dome: five raised beds, a tree in the middle, a gardener; ground of the dome at y = 0
    g = np.random.default_rng(4); out = [lit(lathe([(.02, 0), (.02, 7.3)], 'off', 32, 'y').tint(lambda x, y, z: np.tile((.74, .62, .50), (len(x), 1))), .8)]
    for k in (-2, -1, 1, 2):
        L = 11.6 - abs(k) * 2.4; z = k * 2.15; out += [lit(bx((0, .25, z), (L, .5, 1.35), 'wood'), .9), lit(bx((0, .505, z), (L - .16, .03, 1.19), 'soil'), .9)]
        if abs(k) == 1:
            for x in np.arange(-L / 2 + .5, L / 2 - .3, .92):
                for dz in (-.3, .3): out += _head(x + dz * .6, z + dz, g.uniform(.34, .44), g)
        else:      # tomatoes on canes
            for x in np.arange(-L / 2 + .5, L / 2 - .2, .85):
                h = g.uniform(1.3, 1.8); out.append(lit(tube([(x, .5, z), (x, .5 + h, z)], .025, 'wood', 3), .8))
                for i in range(4): a = g.uniform(0, TAU); y = .75 + h * i / 4.3; out.append(lit(facet(ball((x + .12 * cos(a), y, z + .12 * sin(a)), .30 - .03 * i, 'leaf', 6, 4, (1, .8, 1)), lambda x_, y_, z_: np.array((.24, .46, .15)) * (.8 + .5 * abs(math.sin(x_ * 9 + z_ * 7)))), .85))
                for i in range(3): a = g.uniform(.4, 2.7); out.append(lit(col(ball((x + .33 * cos(a), .75 + h * g.uniform(.1, .7), z + .33 * sin(a)), .085, 'gloss', 6, 4), (1, .3, .1)), 1))
    out += [lathe([(0, 0), (0, 1.0), (.55, 1.12), (.6, 1.05), (.50, .98)], 'orange', 14, 'y', (-1.2, 0, 0)), lit(lathe([(.5, 1.02), (.56, 0)], 'soil', 14, 'y', (-1.2, 0, 0)), .9), lit(col(tube([(-1.2, .5, 0), (-1.1, 1.6, .05), (-1.25, 2.5, 0)], [.14, .11, .07], 'leaf', 6), (.40, .27, .17)), .8)]
    f = Field((-2.9, .5), (1.9, 4.6), (-1.7, 1.7), .13); d = np.min([f.ball(c, r) for c, r in (((-1.2, 3.3, 0), 1.0), ((-1.8, 2.9, .5), .75), ((-.6, 2.95, -.4), .78), ((-1.0, 2.8, .7), .66), ((-1.6, 3.0, -.7), .66))], 0) + .12 * wob(f.X * 5, f.Y * 5, f.Z * 5); out.append(facet(solid(f, d, 'leaf', 420, sym=False, hard=20, longest=1), lambda x, y, z: np.array((.20, .42, .14)) * (.75 + .16 * y - .1 + .35 * abs(math.sin(x * 11 + z * 9)))))
    for i in range(12): a = g.uniform(0, TAU); e = g.uniform(-.3, .9); out.append(lit(col(ball((-1.2 + 1.12 * cos(a) * cos(e), 3.1 + 1.05 * sin(e), 1.12 * sin(a) * cos(e)), .13, 'gloss', 7, 5), (1, .52, .10)), 1))
    out += [lathe([(4.55, .5), (4.75, .34), (5.1, .10), (5.14, 0)], 'white', 12, 'y'), rod((0, 5.1, 0), (0, 6.1, 0), .03, 'dark', 4)]
    return out + at(astro(3), 1.6, .02, .05, .5, .95) + [rbox((3.6, .42, 0), (1.5, .10, .8), .03, 'white')] + [rod((3.6 + sx * .6, 0, sz * .3), (3.6 + sx * .6, .4, sz * .3), .04, 'alu', 4) for sx in (-1, 1) for sz in (-1, 1)] + [lathe([(.47, 0), (.47, .16), (.80, .2), (.80, 0)], 'orange', 9, 'y', (3.4, 0, .1))]
def footing():      # ring the dome stands on: 8.1 in radius, .8 high, with bolts and a sand drift
    out = [dirt(lathe([(-.4, 8.15), (.12, 8.1), (.62, 7.82), (.78, 7.72), (.82, 7.6), (.82, 7.35), (.80, 0)], 'off', 48, 'y', angle=30), 1.3)]
    for i in range(24): a = i / 24 * TAU + .1; out += [lit(bx((7.92 * cos(a), .40, 7.92 * sin(a)), (.34, .55, .42), 'white', rot('y', -a) @ rot('z', .52)), .9), lathe([(.42, 0), (.42, .13), (.56, .13), (.56, 0)], 'dark', 6, 'y').moved(rot('y', -a) @ rot('z', -.52) , (7.72 * cos(a), .16, 7.72 * sin(a)))]
    return out
def module():      # living quarters along X, 13.4 long, tunnel towards the dome at -X, door towards +Z
    y = 2.6; R = 2.4; out = [lathe([(-6.6, 0), (-6.6, 1.05), (-6.35, 1.15), (-5.9, 1.75), (-5.2, 2.2), (-4.5, R), (4.5, R), (5.2, 2.22), (5.9, 1.75), (6.4, 1.1), (6.6, .95), (6.6, 0)], 'white', 28, 'x', (0, y, 0), angle=40)]
    for k in range(-3, 4): out.append(lathe([(k * 1.3 - .11, R - .02), (k * 1.3 - .08, R + .09), (k * 1.3 + .08, R + .09), (k * 1.3 + .11, R - .02)], 'off', 28, 'x', (0, y, 0)))
    for s in (-1, 1):      # saddles
        f = Field((-.5, .5), (-.3, 2.2), (-2.6, 2.6), .11); d = smax(np.maximum(np.abs(f.X) - .28, np.abs(f.Z) - 2.05 - .22 * (1 - f.Y / 2)), np.abs(f.Y - .9) - 1.15, .05); d = np.maximum(d, -(np.sqrt((f.Y - y) ** 2 + f.Z ** 2) - R - .04)); out.append(dirt(solid(f, d, 'dark', 90, sym=False, hard=30, longest=3).moved(t=(s * 3.2, 0, 0)), .8))
    for x in (-3.25, -1.95, 1.95, 3.25):      # windows, warm inside
        n = np.array((0, .25, .968)); M = np.stack([(1, 0, 0), n, np.cross((1, 0, 0), n)], 1); P = np.array((x, y, 0)) + n * R; out += [lathe([(-.05, .56), (.10, .56), (.13, .50), (.12, .42), (.04, .40)], 'alu', 16, 'y').moved(M, P), lit(lathe([(.045, .42), (.045, 0)], 'winl', 14, 'y').moved(M, P), 1), lit(bx((0, .06, 0), (.84, .03, .05), 'alu'), .9).moved(M, P)]
    out += [rbox((0, 2.15, 2.25), (1.95, 3.0, .62), .22, 'off', 2), rbox((0, 2.10, 2.58), (1.45, 2.45, .12), .16, 'orange', 1), lathe([(2.60, .34), (2.70, .34), (2.72, .26), (2.66, .24)], 'alu', 14, 'z', (0, 2.6, 0)), lit(lathe([(2.665, .25), (2.665, 0)], 'winl', 12, 'z', (0, 2.6, 0)), 1), lit(tube([(-.42, 1.55, 2.64), (-.42, 1.55, 2.78), (.42, 1.55, 2.78), (.42, 1.55, 2.64)], .04, 'alu', 5), .8), lit(rbox((0, 3.9, 2.35), (.9, .16, .34), .05, 'lampw'), 1)]      # door, lamp above it
    out += [lit(bx((0, .55 - i * .27, 2.62 + .28 * i), (1.7, .09, .34), 'alu'), .8) for i in range(2)]
    ty = 1.5      # tunnel
    out += [lathe([(-6.7, 1.0), (-4.6, 1.0)] , 'off', 18, 'x', (0, ty, -.5))] + [lathe([(x - .10, 1.0), (x - .06, 1.12), (x + .06, 1.12), (x + .10, 1.0)], 'white', 18, 'x', (0, ty, -.5)) for x in np.arange(-6.5, -4.6, .42)]
    out += [q.moved(t=(-1.6, y + R - .05, 0)) for q in at(panel(3.6, 1.7, 7, 3), 0, .55, .0, 0, 1, rot('x', .22))] + [rod((-1.6 + sx * 1.4, y + R - .15, sz * .5), (-1.6 + sx * 1.4, y + R + .5 - sz * .1, sz * .5), .05, 'alu', 5) for sx in (-1, 1) for sz in (-1, 1)]
    out += [q.moved(rot('z', -.5) @ rot('x', .5), (2.6, y + R + 1.25, -.2)) for q in dishp(1.05, .28)] + [rod((2.6, y + R - .1, -.2), (2.6, y + R + 1.3, -.2), .09, 'alu'), rod((4.2, y + 2.3, 0), (4.2, y + 5.0, 0), .035, 'alu', 4), lit(ball((4.2, y + 5.05, 0), .10, 'red', 7, 5), 1)]
    for i, (x, m) in enumerate(((5.4, 'orange'), (6.35, 'white'))): out += [lathe([(.25, 0), (.3, .3), (.5, .42), (1.7, .42), (1.9, .3), (1.98, .12), (2.12, .12), (2.12, 0)], m, 14, 'y', (x + .3, 0, 1.75)), lathe([(0, .36), (.3, .36)], 'dark', 10, 'y', (x + .3, 0, 1.75))]
    out += [lit(tube([(5.7, 2.1, 1.75), (5.7, 2.45, 1.75), (5.5, 2.6, 1.3), (5.3, 2.6, 1.0)], .05, 'dark', 5, round_=.15), .7), lit(tube([(-4, y - 1.2, 2.15), (-3, y - 1.3, 2.12), (3, y - 1.3, 2.12), (4.3, y - 1.2, 2.10)], .07, 'orange', 5), .8)]
    return out
def solar():      # panel of 4 x 2.4 tilted towards -X on its posts; ground at y = 0, middle of the panel 1.5 up
    out = [q.moved(rot('z', .42), (0, 1.45, 0)) for q in panel(4.0, 2.4, 6, 4)] + [dirt(rod((sx * 1.35, -.2, sz * .8), (sx * 1.35, 1.42 + sx * .6, sz * .8), .065, 'alu', 6), .5) for sx in (-1, 1) for sz in (-1, 1)]
    return out + [rod((-1.35, .75, s * .8), (1.35, .35, s * .8), .045, 'alu', 5) for s in (-1, 1)] + [rod((-1.5, .81, 0), (1.5, 2.02, 0), .06, 'alu', 4), rbox((.2, .95, 0), (.6, .5, .5), .06, 'off'), dirt(lit(bx((1.35, .06, 0), (.7, .16, 2.3), 'off'), .8), .4), dirt(lit(bx((-1.35, .06, 0), (.7, .16, 2.3), 'off'), .8), .4)]


# ------------------------------------------------------------------ people
def astro(k):      # 2.35 high, faces +Z. 0 waves, 1 carries a case, 2 kneels with a tool, 3 gardener without helmet
    A = 'any'; W = (.94, .92, .88); G = (.52, .53, .56); O = (.93, .36, .10); dy = -.42 if k == 2 else 0; U = lambda *p: tuple(np.array(p) + (0, dy, 0)); out = []; suit = (.86, .42, .16) if k == 3 else W
    if k == 2: L = [[(-.16, 1.05, 0), (-.18, .62, .42), (-.18, .10, .36)], [(.16, 1.05, 0), (.18, .22, .16), (.18, .16, -.38)]]
    else: L = [[(s * .16, 1.05, 0), (s * .19, .58, .05 + .06 * s), (s * .20, .14, .10 * s * (k == 1) + .0)] for s in (-1, 1)]
    L = [[(x, y + (dy if i == 0 else 0), z) for i, (x, y, z) in enumerate(l)] for l in L]
    for l in L: out += [lit(col(tube(l, [.19, .165, .14], A, 10, round_=.12), suit), .75), col(rbox((l[-1][0], .10, l[-1][2] + .07), (.27, .22, .44), .07, A), G if k != 3 else (.25, .17, .11)), lit(col(lathe([(-.05, .172), (.05, .172)], A, 8, 'y', (l[1][0], l[1][1] - .16, l[1][2])), O), .8)][:3 - (k == 2)]
    out += [col(lathe([(.95, .24), (1.08, .31), (1.35, .33), (1.62, .31), (1.74, .20), (1.80, .16)], A, 12, 'y', angle=60).moved(np.diag([1.08, 1, .82]), (0, dy, 0)), suit), col(lathe([(1.06, .325), (1.14, .33)], A, 12, 'y').moved(np.diag([1.08, 1, .84]), (0, dy, 0)), G)]
    if k != 3: out += [col(rbox(U(0, 1.42, -.40), (.62, .86, .32), .10, A, 1), (.90, .89, .86)), lit(col(bx(U(0, 1.42, .275), (.34, .24, .10), A), G), .9), lit(col(bx(U(-.08, 1.45, .33), (.08, .08, .03), A), (.9, .15, .1)), 1), lit(col(bx(U(.06, 1.45, .33), (.10, .08, .03), A), (.2, .5, .9)), 1), col(ball(U(0, 2.02, 0), .32, A, 14, 10), W), lit(lathe([(.332 * cos(t), .332 * sin(t)) for t in (.92, .62, .32, 0)], 'visor', 14, 'z', U(0, 2.03, 0), angle=60).moved(np.diag([1, 1, 1])), 1), lit(col(lathe([(.332 * cos(1.02), .332 * sin(1.02) - .01), (.345 * cos(.98), .345 * sin(.98)), (.340 * cos(.90), .340 * sin(.90))], A, 14, 'z', U(0, 2.03, 0)), G), 1), lathe([(1.76, .20), (1.80, .25), (1.86, .25), (1.88, .2)], 'alu', 12, 'y', U(0, 0, 0)), lit(col(bx(U(0, 1.72, -.40), (.40, .06, .20), A), O), .9)]
    else: out += [col(ball((0, 2.02, .02), .23, A, 12, 9, (.95, 1.12, 1)), (.70, .47, .34)), col(ball((0, 2.09, -.03), .245, A, 12, 8, (1, 1.05, 1.02), lo=-.1), (.20, .12, .07)), lit(col(tube([(0, 1.72, 0), (0, 1.9, 0)], .10, A, 7, caps=False), (.66, .43, .31)), .7)]
    H = {0: [[(-.34, 1.62, 0), (-.66, 1.78, .06), (-.72, 2.28, .10)], [(.34, 1.62, 0), (.50, 1.28, .06), (.46, .96, .18)]], 1: [[(-.34, 1.62, 0), (-.48, 1.28, .10), (-.42, .98, .28)], [(.34, 1.62, 0), (.46, 1.28, 0), (.46, .92, .02)]], 2: [[(-.34, 1.62, 0), (-.46, 1.30, .28), (-.16, 1.12, .56)], [(.34, 1.62, 0), (.44, 1.34, .30), (.12, 1.18, .60)]], 3: [[(-.32, 1.62, 0), (-.42, 1.32, .16), (-.22, 1.30, .42)], [(.32, 1.62, 0), (.46, 1.34, .14), (.30, 1.42, .44)]]}[k]
    for h in H: h = [U(*p) for p in h]; out += [lit(col(tube(h, [.155, .125, .105], A, 10, round_=.10), suit), .75), col(ball(h[2], .115, A, 7, 5), G if k != 3 else (.70, .47, .34))]
    if k == 1: out += [col(rbox((.47, .58, .02), (.24, .44, .66), .05, A), O), lit(tube([(.47, .80, -.16), (.47, .90, -.16), (.47, .90, .20), (.47, .80, .20)], .03, 'dark', 4), .8)]
    if k == 2: out += [lit(tube([(-.05, .05, .66), (0, .82, .62)], .045, 'alu', 6), .8), rbox((.0, .86, .62), (.46, .14, .16), .05, 'dark'), dusty(lathe([(0, .42), (.10, .30), (.17, .12), (.18, 0)], 'any', 9, 'y', (-.06, 0, .68)), (.42, .22, .14), (.60, .32, .2), .1, .5)]
    if k == 3: out += [col(lathe([(1.16, .16), (1.40, .20), (1.40, .17), (1.24, .13)], A, 10, 'y', (.04, .02, .50)), (.75, .60, .38))] + [lit(col(ball((.04 + dx, 1.46, .50 + dz), .075, 'gloss', 6, 4), (1, .52, .10)), 1) for dx, dz in ((-.07, 0), (.07, .03), (0, -.07), (.01, .08))]
    return out


# ------------------------------------------------------------------ along the road
def stake():      # survey stake, 2.6 high, flag towards +X
    f = [lit(q, .95) for q in (lambda P: (sheet(P, 'orange', up=(0, 0, 1), angle=80), sheet([[(x, y, z - .012) for x, y, z in r] for r in P], 'orange', up=(0, 0, -1), angle=80)))([[(.08 + u * .86, 1.98 + v * .54 * (1 - .10 * u), .09 * math.sin(u * 5.2) * u) for u in (0, .25, .5, .75, 1)] for v in (0, 1)])]
    p = tube([(0, -.3, 0), (0, 2.62, 0)], [.13, .115], 'wood', 6); q = tube([(0, 2.02, 0), (0, 2.66, 0)], [.128, .122], 'orange', 6); return [dirt(p, .7, k=.6), q] + f + [lit(bx((0, 1.35, .125), (.34, .24, .03), 'white'), .95)]
def beacon():      # landing light 1.75 high; the glowing lamp (r .3, y 1.85) comes from the game
    out = [dirt(lathe([(0, 0), (0, .62), (.10, .62), (.20, .46), (.26, .30), (.30, .21)], 'off', 14, 'y'), .5), lathe([(.28, .20), (1.50, .19), (1.52, .34), (1.62, .38), (1.68, .36), (1.68, 0)], 'white', 14, 'y'), lathe([(.92, .20), (.94, .245), (1.26, .245), (1.28, .20)], 'orange', 14, 'y')]
    for i in range(4): a = i / 4 * TAU + .4; out += [lit(tube([(.36 * cos(a), 1.62, .36 * sin(a)), (.40 * cos(a), 1.95, .40 * sin(a)), (.24 * cos(a), 2.20, .24 * sin(a)), (0, 2.27, 0)], .032, 'alu', 4), .9)]
    return out + [dirt(lit(tube([(.18, .5, 0), (.5, .3, .1), (.9, .06, .3)], .035, 'black', 4), .7), .3)]


# ------------------------------------------------------------------ the model maker's things on the frame
def placard():      # walnut desk with a brass frame; the printed card (11.3 x 4.95) lies in it at (0, 2.3, 0), leaning back by .55
    M = rot('x', -.55); c = np.array((0, 2.3, 0)); fr = [rbox((0, 0, -.16), (12.6, 6.2, .36), .10, 'walnut', 1)] + [rbox(p, s, .07, 'brass') for p, s in (((0, 2.62, .08), (11.7, .22, .20)), ((0, -2.62, .08), (11.7, .22, .20)), ((5.78, 0, .08), (.22, 5.45, .20)), ((-5.78, 0, .08), (.22, 5.45, .20)))]
    g = extr([(1.45, 0), (1.35, .25), (-1.75, 4.0), (-1.95, 3.9), (-1.95, 0)][::-1], -.35, .35, 'walnut'); legs = [g.moved(rot('y', 0), (s * 4.4, 0, 0)) for s in ()]
    out = [q.moved(M, c) for q in fr] + [rbox((0, .28, -.1), (12.9, .56, 4.2), .12, 'walnut', 1)] + [rbox((s * 4.6, 1.75, -1.35), (.5, 2.9, 1.0), .08, 'walnut') for s in (-1, 1)]
    return out + [ball((s * 6.1, .30, 1.85), .13, 'brass', 8, 5) for s in (-1, 1)]
def brush():      # round brush, handle towards +X from the origin; lies at y = -.42
    h = lathe([(-.05, .30), (1.0, .36), (3.2, .44), (6, .34), (10, .19), (12.4, .13), (12.7, .08), (12.8, 0)], 'handle', 16, 'x'); f = lathe([(-2.3, .35), (-2.26, .40), (-1.7, .38), (-1.62, .33), (-1.54, .38), (-.6, .36), (-.52, .31), (-.44, .36), (.05, .34)], 'alu', 16, 'x')
    g = Field((-5.2, -2.1), (-.55, .55), (-.55, .55), .045); u = np.clip((-2.2 - g.X) / 2.75, 0, 1); r = .33 + .14 * np.sin(u * 2.6) - .42 * u ** 2.6; a = np.arctan2(g.Z, g.Y); d = np.maximum((np.sqrt(g.Y ** 2 + g.Z ** 2) - r - .022 * np.sin(a * 13 + u * 2)) * .8, np.maximum(-4.95 - g.X, g.X + 2.2)); b = solid(g, d, 'hair', 420, sym=False, hard=60, longest=.9)
    b.tint(lambda x, y, z: mix(np.tile((.62, .40, .22), (len(x), 1)) * (.9 + .16 * np.sin(np.arctan2(z, y) * 13))[:, None], np.array((.56, .17, .06)), np.clip((-3.0 - x + .3 * np.sin(np.arctan2(z, y) * 5)) * 1.7, 0, 1))); return [h, f, b, lathe([(4.0, .455), (4.15, .44)], 'brass', 16, 'x')]
def gluetube():      # tube of cement along +X, crimped end at the origin, radius .95; lies at y = -.95
    n = 26; R = []
    for x, a, b in ((0, .10, 1.28), (.35, .11, 1.27), (.5, .16, 1.25), (1.6, .50, 1.12), (3.0, .80, 1.0), (4.4, .93, .95), (5.45, .95, .95), (5.75, .90, .90), (6.25, .48, .48), (6.4, .33, .33), (7.0, .31, .31)): R.append([(x, a * cos(t) - (.95 - a) * (1 if x < 5.4 else 0) * .85, b * sin(t)) for t in np.linspace(0, TAU, n + 1)])
    p = grid_part(np.array(R), 'tubem', 50); p = p if (p.N * (p.V[p.F] * (0, 1, 1) + (0, .3, 0))).sum() > 0 else grid_part(np.array(R), 'tubem', 50, True); p.tint(lambda x, y, z: np.where(((x > 5.05) & (x < 5.46))[:, None], np.array((.92, .22, .14)), np.array((1., 1, 1))))
    return [p, rbox((.05, -.80, 0), (.34, .30, 2.62), .06, 'alu'), lathe([(6.7, .40), (6.75, .47), (7.9, .40), (8.0, .33), (8.0, 0)], 'red', 14, 'x')] + [lit(bx((7.35, .43 * cos(a), .43 * sin(a)), (1.0, .05, .05), 'red', rot('x', a)), .9) for a in np.arange(12) / 12 * TAU]
def paintpot():      # glass jar with rust-red paint, a run down its side; its lid lies beside it at (3.4, -.3)
    out = [lathe([(0, 0), (0, 1.5), (.08, 1.66), (.25, 1.72), (1.72, 1.72), (1.84, 1.60), (1.92, 1.52), (2.34, 1.52), (2.40, 1.48), (2.40, 1.40), (1.9, 1.38)], 'glassy', 28, 'y').tint(lambda x, y, z: np.where(((y > .2) & (y < 1.80))[:, None], np.array((.72, .24, .10)), np.array((1., 1, 1)))), lathe([(1.86, 1.41), (1.90, 1.2), (1.90, 0)], 'paint', 24, 'y')] + [lathe([(y, 1.53), (y + .05, 1.60), (y + .10, 1.53)], 'glassy', 28, 'y') for y in (2.0, 2.2)]
    f = Field((-.6, .6), (.4, 2.7), (1.1, 2.1), .06); d = smin(cap(f, (0, 2.42, 1.42), (0, 2.38, 1.56), .22, .20), cap(f, (0, 2.38, 1.58), (.05, .95, 1.76), .15, .19), .1); out.append(solid(f, d, 'paint', 200, sym=False, longest=.8).moved(rot('y', .5)))
    lid = [lathe([(0, 1.62), (.03, 1.74), (.42, 1.74), (.50, 1.66), (.50, 1.50), (.16, 1.46), (.14, 0)], 'gloss', 28, 'y'), lathe([(.17, 1.45), (.19, .9), (.17, .5), (.18, 0)], 'paint', 20, 'y')] + [lit(bx((1.755 * cos(a), .24, 1.755 * sin(a)), (.05, .34, .10), 'gloss', rot('y', -a)), .9) for a in np.arange(20) / 20 * TAU]
    return out + at(lid, 3.4, 0, -.3)


PROPS = dict(rock1=lambda: rock(0, 420), rock2=lambda: rock(1, 420), rock3=lambda: rock(2, 420), rocks1=lambda: rock(3, 96, .09), rocks2=lambda: rock(4, 96, .09), rocks3=lambda: rock(5, 96, .09), roller=roller, boulder=lambda: roller(700, 8), estone1=lambda: estone(0), estone2=lambda: estone(1), estone3=lambda: estone(2), cairn=cairn, meteorite=meteorite,
             lander=lander, flagpole=flagpole, backshell=backshell, oldrover=oldrover, drone=drone, dome=dome, beds=beds, footing=footing, module=module, solar=solar, astro1=lambda: astro(0), astro2=lambda: astro(1), astro3=lambda: astro(2), stake=stake, beacon=beacon, placard=placard, brush=brush, gluetube=gluetube, paintpot=paintpot)
