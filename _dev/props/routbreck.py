"""Rout Bréck Rush: the Pafendall valley, the red bridge over it, the houses, the glass lift, the tram with its track and stops, the crossing lights, the steel sculpture, Philharmonie, museum with the three acorns, the golden towers, the sports hall, street lamp, parapet, cone and snowball. In table units (about 1 cm)."""
from findel import *
MAT.update(bred=((.80, .065, .095), .40, 0, .35, 0), bredd=((.60, .045, .075), .46, 0, .25, 0), sand=((.80, .69, .50), .9, 0, 0, 26), rock=((.74, .58, .38), .95, 0, 0, 26), earthm=((.42, .31, .22), .95, 0, 0, 26), wallany=((1, 1, 1), .88, 0, 0, 1), slate=((.25, .27, .33), .62, .1, 0, 0), trimw=((.93, .91, .86), .7, 0, 0, 0), shut=((.20, .36, .34), .6, 0, .1, 0),
           corten=((.52, .26, .135), .82, .15, 0, 0), goldm=((.98, .73, .28), .34, .45, .3, 0), goldd=((.58, .41, .15), .45, .35, 0, 0), paneg=((.13, .10, .055), .16, .3, .8, 0), zinc=((.58, .67, .67), .40, .5, .1, 0), beam=((.70, .49, .29), .7, 0, 0, 28), glowi=((1, .78, .48), .17, 0, 0, 20), glowc=((.60, .85, 1), .17, 0, 0, 20), limest=((.88, .78, .58), .88, 0, 0, 26),
           ice=((.30, .48, .66), .07, 0, 1, 0), lane=((.46, .49, .54), .9, 0, 0, 0), tramw=((.94, .95, .96), .26, 0, .7, 0), tramk=((.045, .05, .06), .14, 0, 1, 0), bellow=((.12, .12, .13), .9, 0, 0, 0), tblue=((.10, .56, .84), .35, 0, .5, 0), coat=((1, 1, 1), .9, 0, 0, 0), granite=((.62, .63, .66), .8, 0, 0, 22), amber=((1, .58, .10), .60, 0, 0, 20), mull=((.20, .24, .30), .45, .5, .1, 0))
VX0, VX1, VZ0, HD, DEEP, BZ = -112., -52., 30., 128., 26., 84.
RB = np.random.default_rng(3112)
def sm(t): t = np.clip(t, 0, 1); return t * t * (3 - 2 * t)
def dep(x, z):      # how far the valley lies below the table top; the same rule as in js/worlds/routbreck.js
    x, z = np.asarray(x, float), np.asarray(z, float); u, v = (x - VX0) / 60, (z - VZ0) / 98; e = np.minimum(u, 1 - u); w = .035 * np.sin(z * .13 + np.where(u < .5, 0, 2)) + .02 * np.sin(z * .31 + x * .2)
    return DEEP * (.24 * sm(e / .06) + .76 * sm((e - .03 + w * sm(e / .1)) / .33)) * (.24 * sm(v / .05) + .76 * sm((v - .02) / .26))
def river(z): q = (np.asarray(z, float) - VZ0) / 98 * 627; return VX0 + 60 * (.5 + .05 * np.sin(q * .021) + .02 * np.sin(q * .05))
def pillow(w, d, th, nx=7, nz=5, k=0., wav=.12):      # snow lying on a flat roof or board, w x d about the origin
    g = lambda n: np.r_[-1, -.95, np.linspace(-.82, .82, n), .95, 1]; e = lambda t: 1 - np.abs(t) ** 14 if abs(t) < .9 else (.62 if abs(t) < .99 else 0.); X, Z = g(nx), g(nz); P = []
    for v in Z: P.append([(u * w / 2 + (wav * sin(v * 5 + k) if abs(u) > .9 else 0), th * e(u) * e(v) * (1 + .22 * float(wob(u * w * .7 + k, 0., v * d * .7, 1.))) , v * d / 2 + (wav * sin(u * 7 + k * 2) if abs(v) > .9 else 0)) for u in X])
    p = sheet(P, 'snow', up=(0, 1, 0), angle=65); p = p.tint(lambda x, y, z: mix((.80, .87, .97), (.99, 1, 1), step(0, .8, y / th))); p.lit = .6; return p
def snowline(a, b, w, h, n=12, k=0.):      # snow along a wall or a flange, from a to b
    a, b = np.array(a, float), np.array(b, float); d = (b - a) / np.linalg.norm(b - a); s = np.cross((0, 1, 0), d); P = []
    for i in range(n + 1): t = i / n; e = min(1, 6 * t + .15, 6 * (1 - t) + .15); q = h * e * (1 + .35 * float(wob(t * 30 + k, 0., k, 1.))); P.append([tuple(a + (b - a) * t + s * (v * w / 2 * (1 + .1 * sin(t * 40 + k))) + np.array((0, q * (1 - abs(v) ** 3), 0))) for v in (-1, -.6, 0, .6, 1)])
    p = sheet(P, 'snow', up=(0, 1, 0), angle=75); p.lit = .7; return p
def lump(x, z, a, h, b, y=0., n=12): return lit(ball((x, y, z), 1, 'snow', n, 3, (a, h, b), 0), .6)
def cbx(c, size, mat, cl, k=.6, **kw): return lit(col(bx(c, size, mat, **kw), cl), k)
def person(x, z, c, y=0., ry=0., hat=(.75, .1, .12)):      # someone waiting in a winter coat, 2.3 tall
    out = [col(lathe([(.0, .16), (.35, .17), (.36, .34), (1.1, .33), (1.62, .26), (1.75, .10), (1.78, 0)], 'coat', 9, 'y'), c), ball((0, 1.98, 0), .22, 'skinp_', 9, 6), col(ball((0, 2.04, 0), .245, 'coat', 9, 5, (1, 1, 1), .1), hat), col(lathe([(1.62, .27), (1.72, .29), (1.82, .22)], 'coat', 9, 'y'), hat)] + [col(tube([(0, 1.6, s * .28), (.10, 1.2, s * .40), (.22, .95, s * .30)], .09, 'coat', 5), c) for s in (-1, 1)]
    return [lit(p, .5).moved(rot('y', ry), (x, y, z)) for p in out]


# ------------------------------------------------------------------ the valley, in the coordinates of the table: rock at the rim, wooded slopes, the Alzette with ice along its banks, the ground cut open at the front
def valley():
    X = np.r_[np.linspace(VX0, VX0 + 6, 13)[:-1], np.linspace(VX0 + 6, VX1 - 6, 36)[:-1], np.linspace(VX1 - 6, VX1, 13)]; Z = np.r_[np.linspace(VZ0, VZ0 + 7, 13)[:-1], np.linspace(VZ0 + 7, HD, 64)]
    G, H = np.meshgrid(X, Z); D = dep(G, H); e = np.minimum(np.minimum(G - VX0, VX1 - G), H - VZ0); f = sm(e / 1.6) * sm((HD - H) / 1.5 + .0); g = np.hypot(dep(G + .3, H) - dep(G - .3, H), dep(G, H + .3) - dep(G, H - .3)) / .6; steep = sm((g - .55) / .6)
    n1, n2 = wob(G * .5, 0 * G, H * .5, 1.), wob(G * 1.3, D * .8, H * 1.3, 1.); Y = -D + f * steep * (.42 * np.sin(D * 2.6 + 1.5 * n1) + .5 * n2) + f * (1 - steep) * .22 * n1 * (D < DEEP * .93)
    V = np.stack([G, Y, H], -1).reshape(-1, 3); m, n = len(Z), len(X); i = (np.arange(m - 1)[:, None] * n + np.arange(n - 1)[None]).ravel(); F = np.concatenate([np.stack([i, i + n, i + 1], 1), np.stack([i + 1, i + n, i + n + 1], 1)])
    def bare(x, z):      # over .45: bare rock
        d = dep(x, z); s = sm((np.hypot(dep(x + .3, z) - dep(x - .3, z), dep(x, z + .3) - dep(x, z - .3)) / .6 - .55) / .6); a, b = wob(x * .5, 0 * x, z * .5, 1.), wob(x * 1.3, d * .8, z * 1.3, 1.); return s * (sm((9.2 + 2.0 * a - d) / 2.2) + .9 * sm((a + .5 * b - .52) / .2)) + .10 * b
    out = []; whole = split(smooth_part(V, F, 'snow', 60), lambda x, y, z: bare(x, z) - .45); mid = whole.V[whole.F].mean(1); isrock = bare(mid[:, 0], mid[:, 2]) > .45
    rockc = lambda x, y, z: (lambda s: mix((.52, .38, .24), (.86, .70, .46), s))(np.clip(.5 + .5 * np.sin(y * 3.1 + 1.3 * wob(x * .3, 0 * x, z * .3, 1.)) + .25 * wob(x, y, z, 1.3), 0, 1))
    def snowc(x, y, z):      # shaded floor of the wood under the firs, white on the ground of the valley
        wood = sm((np.hypot(dep(x + .4, z) - dep(x - .4, z), dep(x, z + .4) - dep(x, z - .4)) / .8 - .35) / .5) * np.clip(.62 + .8 * wob(x * .9, 0 * x, z * .9, 1.), 0, 1); return mix((.93, .96, 1.), (.36, .42, .42), .80 * wood)
    for sel, mat, c in ((isrock, 'rock', rockc), (~isrock, 'snow', snowc)): out.append(lit(Part(whole.V, whole.F[sel], whole.N[sel], mat).tint(c), .45))
    z = np.linspace(55, HD, 60); rx = river(z); Q = []      # the river: open water in the middle, ice along the banks
    for a, r in zip(z, rx): k = min(1, .2 + (a - 55) / 8); Q.append([(r + s * k * (1.75 + .25 * sin(a * .9)), -float(dep(r + s * k * 1.75, a)) + .16, a) for s in (-1, -.72, -.4, 0, .4, .72, 1)])
    out.append(lit(sheet(Q, 'ice').tint(lambda x, y, z: (lambda d: mix((.07, .15, .25), (.80, .90, .98), np.clip(step(.45, .95, d) + .5 * step(.35, .8, wob(x * 1.2, 0 * x, z * .6, 1.)), 0, 1)))(np.abs(x - river(z)) / 1.55)), .7))
    out.append(lit(col(sheet([[(r + 5.1 + s, -float(dep(r + 5.1, a)) + .20, a) for s in (-.55, .55)] for a, r in zip(z[8:], rx[8:])], 'lane'), MAT['lane'][0]), .7))
    for a in np.arange(63, 127, 9.): r = float(river(a)) + 4.1; y = -float(dep(r, a)); out += [bar((r, y, a), (r, y + 1.9, a), .06, 'yeld', 4), lit(ball((r, y + 2.0, a), .20, 'lampw', 7, 4), 1)]
    a = 101.; r = float(river(a)); y = -DEEP      # a small stone bridge for the lane
    for s in (-1, 1): out += [lit(rbox((r, y + 1.35, a + s * .95), (5.4, .55, .3), .08, 'sand'), .6), snowline((r - 2.7, y + 1.62, a + s * .95), (r + 2.7, y + 1.62, a + s * .95), .42, .16, 6)] + [lit(sheet([[(r + 2.4 * cos(t), y + .1 + 1.0 * sin(t), a + s * 1.1) for t in np.linspace(0, PI, 9)], [(r + 2.9 * cos(t), y + (.0 if t in (0, PI) else 1.1), a + s * 1.1) for t in np.linspace(0, PI, 9)]], 'sand', up=(0, 0, s)), .5)]
    out.append(lit(rbox((r, y + 1.1, a), (5.8, .22, 1.7), .05, 'snow'), .7))
    N = 44; x = np.linspace(VX0, VX1, N + 1); top_ = -dep(x, np.full(N + 1, HD - 1e-3)); K_ = [0, .05, .12, .25, .4, .55, .7, .85, 1]; P = [[(a, t + (-32 - t) * k, HD + .02) for a, t in zip(x, top_)] for k in K_]; T_ = np.array([[k * (32 + t) for t in top_] for k in K_]).ravel()
    lay_ = np.array([(.62, .46, .28), (.72, .56, .36), (.50, .36, .23), (.66, .51, .33), (.42, .33, .25)])
    p = lit(sheet(P, 'earthm', up=(0, 0, 1)), .7); VV = p.V[p.F].reshape(-1, 3); yy = VV[:, 1] + .7 * np.sin(VV[:, 0] * .22) + .3 * np.sin(VV[:, 0] * .7); tt = np.interp(VV[:, 0], x, top_) - VV[:, 1]; c = lay_[(np.floor(yy / 2.6).astype(int)) % 5]; c = np.where((tt < 1.5)[:, None], np.array((.24, .18, .13)), c); p.C = c.reshape(p.F.shape + (3,)); out.append(p)
    return out + [snowline((VX0, .02, HD - .5), (VX0 + 1.6, -1.2, HD - .5), 1.2, .1, 3)][:0]
def parapet():      # 6.2 of sandstone wall along X, 1.2 thick, 2 high with the snow on it
    out = [lit(bx((0, .9, 0), (6.2, 1.7, .9), 'sand'), .4)]; h = .58
    for r in range(3):
        xs = [-3.1, -1.2, .9, 3.1] if r % 2 == 0 else [-3.1, -2.2, -.1, 1.9, 3.1]
        for a, b in zip(xs, xs[1:]): k = float(RB.uniform(.82, 1.08)); t = float(RB.uniform(1.12, 1.24)); out.append(lit(col(bx(((a + b) / 2, .02 + h * (r + .5), 0), (b - a - .07, h - .06, t), 'sand', skip=('-y',)), np.array(MAT['sand'][0]) * k), .6))
    return out + [lit(rbox((0, 1.86, 0), (6.2, .24, 1.5), .06, 'sand'), .7), snowline((-3.12, 1.96, 0), (3.12, 1.96, 0), 1.46, .42, 9)]


# ------------------------------------------------------------------ houses. A gabled house W x D, walls H high, the ridge along X, walls in the instance's colour
def window(x, y, w, h, z, s, on, shutter=None, bars=True):      # in a wall facing s * Z
    c = (1, .74, .38) if on else None; out = [lit(bx((x, y, z + s * .03), (w + .34, h + .34, .10), 'trimw', skip=('-y',)), .7), (cbx((x, y, z + s * .08), (w, h, .08), 'lampw', c, 1) if on else lit(bx((x, y, z + s * .08), (w, h, .08), 'glassd'), .8))]
    if bars: out += [lit(bx((x, y, z + s * .12), (.09, h, .06), 'trimw'), .8), lit(bx((x, y + h * .12, z + s * .12), (w, .09, .06), 'trimw'), .8)]
    if shutter: out += [cbx((x + q * (w * .5 + .17 + w * .26), y, z + s * .07), (w * .50, h + .1, .12), 'shut', shutter, .7) for q in (-1, 1)]
    return out + [lit(col(bx((x, y - h / 2 - .12, z + s * .17), (w + .4, .12, .28), 'snow', skip=('-y', '-z' if s > 0 else '+z')), (.95, .97, 1)), .8)] if bars else out
def gable(W, D, H, rise, over=.7, th=.55, slabt=.3, n=(7, 4)):      # roof with its snow, the gable ends, gutters
    tilt = math.atan2(rise, D / 2); rl = (D / 2 + over) / cos(tilt); ridge = H + rise + slabt; out = []
    for s in (-1, 1):
        M = rot('x', s * tilt); at = lambda y, z: (0, ridge - sin(tilt) * z + cos(tilt) * y, s * (cos(tilt) * z + sin(tilt) * y)); out += [lit(rbox(at(-slabt / 2, rl / 2), (W + 2 * over, slabt, rl), .05, 'slate', M=M), .5), pillow(W + 2 * over - .25, rl - .25, th, *n, k=s * 1.7 + W).moved(M, at(-.02, rl / 2 - .02))]
        e = at(-slabt * .6, rl); out.append(lit(bar((-W / 2 - over, e[1], e[2] + s * .08), (W / 2 + over, e[1], e[2] + s * .08), .13, 'alu', 5), .6))
        x = s * W / 2; out.append(lit(col(sheet([[(x, H - .02, z) for z in (-D / 2, 0, D / 2)], [(x, H + rise, z) for z in (-.02, 0, .02)]], 'wallany', up=(s, 0, 0)), (1, 1, 1)), .6))
    return out + [snowline((-W / 2 - over + .1, ridge - .05, 0), (W / 2 + over - .1, ridge - .05, 0), 1.0, th * .8, 8)]
def hull(*parts): p = join([plain(q) for q in parts]); p.lit = .5; return p      # plain shape inside a model: this first part alone casts the shadow
def cube(c, size, M=np.eye(3)): return bx(c, size, 'mull', M=M)
def roofed(W, D, H, rise): return join([cube((0, H / 2, 0), (W, H, D))] + [sheet([[(x, H, s * D / 2), (x, H + rise, 0)] for x in (-W / 2, W / 2)], 'mull', up=(0, 1, s)) for s in (-1, 1)] + [sheet([[(s * W / 2, H, z) for z in (-D / 2, 0, D / 2)], [(s * W / 2, H + rise, z) for z in (-.02, 0, .02)]], 'mull', up=(s, 0, 0)) for s in (-1, 1)])
def chimney(x, z, y, h, s=1.): return [lit(rbox((x, y + h / 2, z), (.9 * s, h, .9 * s), .05, 'clayb'), .6), lit(rbox((x, y + h, z), (1.15 * s, .2 * s, 1.15 * s), .04, 'sand'), .7), lit(ball((x, y + h + .08 * s, z), 1, 'snow', 8, 3, (.55 * s, .28 * s, .55 * s), 0), .8)]
MAT['railm'] = ((.84, .87, .92), .30, .25, .3, 0); MAT['clayb'] = ((.55, .26, .19), .9, 0, 0, 27)
def house(kind):      # 11 x 8, walls 8 high
    W, D, H = 11., 8., 8.; rise = (3.6, 4.6, 3.0)[kind]; sh = ((.17, .34, .32), (.45, .12, .13), (.20, .28, .44))[kind]; out = [hull(roofed(W - .4, D - .4, H, rise)), lit(col(bx((0, H / 2, 0), (W, H, D), 'wallany', skip=('-y', '+y')), (1, 1, 1)), .55), lit(rbox((0, .45, 0), (W + .3, .9, D + .3), .06, 'sand'), .6)]
    out += [lit(rbox((sx * (W / 2 - .12), .9 + 1.02 * i + .5, sz * (D / 2 - .12)), ((.9, .62)[i % 2], .92, (.62, .9)[i % 2]), .04, 'sand'), .6) for sx in (-1, 1) for sz in (-1, 1) for i in range(7)][:0] + [lit(bx((sx * (W / 2 - .2), H / 2, sz * (D / 2 - .2)), (.52, H, .52), 'sand'), .6) for sx in (-1, 1) for sz in (-1, 1)] + [lit(bx((0, 4.35, 0), (W + .14, .22, D + .14), 'trimw'), .7), lit(rbox((0, H - .12, 0), (W + .5, .3, D + .5), .06, 'trimw'), .7)]
    for s in (-1, 1):
        z = s * D / 2
        for f, y in enumerate((2.55, 6.1)):
            for i, x in enumerate((-3.7, -1.25, 1.25, 3.7)):
                if s > 0 and f == 0 and i == 1 + kind % 2: continue
                out += window(x, y, 1.05, 1.75, z, s, (i * 3 + f * 5 + kind * 2 + (s > 0)) % 4 != 0, sh)
        R = rot('y', s * PI / 2); out += [p.moved(R, (s * (W / 2 - D / 2), 0, 0)) for x in (-1.9, 1.9) for y in (2.55, 6.1) for p in window(x, y, 1.05, 1.75, D / 2, 1, (x > 0) ^ (y > 4), sh)] + [p.moved(R, (s * (W / 2 - D / 2), 0, 0)) for p in window(0, H + 1.1, .9, 1.2, D / 2, 1, s > 0)]
    x = (-1.25, 1.25)[kind % 2]; z = D / 2      # the front door with its step, lamp and little roof
    out += [lit(rbox((x, 1.75, z + .04), (1.75, 3.1, .16), .04, 'sand'), .7), cbx((x, 1.65, z + .11), (1.25, 2.7, .12), 'shut', (sh[0] * .8, sh[1] * .8, sh[2] * .8), .7), cbx((x, 2.55, z + .19), (.8, .6, .05), 'lampw', (1, .74, .38), 1), lit(ball((x + .45, 1.55, z + .22), .08, 'gilt', 6, 4), .8), lit(rbox((x, .2, z + .7), (2.3, .4, 1.4), .05, 'granite'), .7), lit(rbox((x, 3.55, z + .55), (2.2, .16, 1.3), .04, 'slate'), .6), pillow(2.1, 1.2, .3, 3, 2, 1.).moved(t=(x, 3.62, z + .55)), lit(ball((x + 1.15, 2.9, z + .28), .18, 'lampw', 7, 5), 1)]
    out += gable(W, D, H, rise) + chimney(-3.2, -1.2, H + rise * .4, rise * .6 + 1.7, 1.1) + (chimney(3.6, .9, H + rise * .4, rise * .6 + 1.4) if kind != 1 else [])
    if kind != 2:      # dormers in the front of the roof
        for x in (-2.6, 2.6) if kind else (0.,):
            y0 = H + rise * .30; zf = D / 2 - .45; out += [lit(col(bx((x, y0 + .8, zf - 1.2), (1.9, 1.8, 2.4), 'wallany'), (1, 1, 1)), .6)] + window(x, y0 + .85, .95, 1.15, zf, 1, True)
            for q in (-1, 1): M = rot('z', -q * .62); out += [lit(rbox((x + q * .60, y0 + 2.12, zf - 1.1), (1.55, .14, 2.9), .03, 'slate', M=M), .6), pillow(1.5, 2.8, .30, 3, 3, q + x).moved(M, (x + q * .60, y0 + 2.20, zf - 1.1))]
    out += [lit(lathe([(-float(RB.uniform(.5, 1.3)), .012), (0, .09)], 'glassi', 5, 'y'), .8).moved(t=(float(x), H - .28 * rise / (D / 2) - .15 - (.7 * rise / (D / 2) - .2) * .6, D / 2 + .78)) for x in np.linspace(-5.4, 5.4, 10) + RB.uniform(-.3, .3, 10)]
    return out + [lump(x, z, a, .7, b) for x, z, a, b in ((-5.9, 1, 1.0, 2.8), (5.9, -1.4, 1.1, 2.2), (3.6, 4.6, 2.0, .9), (-3.4, -4.6, 2.4, .9))]
def cottage(kind):      # down in Pafendall: 4 x 2.8, walls 3 high
    W, D, H = 4., 2.8, 3.; rise = (1.5, 1.9)[kind]; out = [hull(roofed(W - .2, D - .2, H, rise)), lit(col(bx((0, H / 2, 0), (W, H, D), 'wallany', skip=('-y', '+y')), (1, 1, 1)), .6), lit(bx((0, .18, 0), (W + .14, .36, D + .14), 'sand'), .6)]
    for s in (-1, 1):
        for i, x in enumerate((-1.15, 0, 1.15)):
            if i == 1 and s > 0: out += [cbx((x, .95, D / 2 + .03), (.72, 1.5, .08), 'shut', ((.40, .13, .12), (.16, .30, .36))[kind], .8)]; continue
            out += [p for y in (1.0, 2.25) for p in window(x, y, .50, .62, s * D / 2, s, (i + kind + int(y)) % 3 > 0 or y > 2, bars=False)]
        out += [p.moved(rot('y', s * PI / 2), (s * (W / 2 - D / 2), 0, 0)) for p in window(0, 2.3, .5, .62, D / 2, 1, True, bars=False)]
    return out + gable(W, D, H, rise, .3, .30, .14, (4, 2)) + chimney(-1.1, -.4, H + rise * .4, rise * .6 + .75, .5)


# ------------------------------------------------------------------ the red bridge: 72 long about the origin, the road 18 wide along X; legs down to the slopes of the valley
def lamppost(x, z, y0, h, r=.42): return [lathe([(y0, .28), (y0 + .22, .26), (y0 + .3, .13), (y0 + h - .35, .10), (y0 + h - .3, .24), (y0 + h - .18, .25)], 'yeld', 7, 'y', (x, 0, z)), lit(ball((x, y0 + h + r * .5, z), r, 'lampw', 10, 7), 1), lit(ball((x, y0 + h + r * .95, z), 1, 'snow', 9, 3, (r * .85, r * .62, r * .85), 0), .8)]
def bridge():
    L, W, CX = 72., 18., -82.; gz = W / 2 - 2.5; ze = W / 2 + 1.5; out = [hull(*[cube((0, 1.1, s * ze), (L - .2, 2.6, 1.2)) for s in (-1, 1)], cube((0, -.3, 0), (L - .2, .2, 20))), lit(sheet([[(x, .04, z) for z in (-11.3, 11.3)] for x in (-L / 2, L / 2)], 'bredd'), .5), lit(sheet([[(x, -.46, z) for z in (-11.3, 11.3)] for x in (-L / 2, L / 2)], 'bredd', up=(0, -1, 0)), .35)]
    for i in range(19): out.append(lit(bx((-34.2 + i * 3.8, -.85, 0), (.35, .8, 21.6), 'bredd', skip=('+y',)), .35))      # ribs under the deck
    for s in (-1, 1):
        z = s * ze; out += [lit(rbox((0, 1.02, z), (L, 2.8, 1.5), .10, 'bred'), .6), lit(rbox((0, 2.52, z), (L, .26, 2.1), .06, 'bred'), .7), lit(rbox((0, -.42, z), (L, .26, 2.1), .06, 'bred'), .5)]
        for i in range(21): x = -35 + i * 3.5; out += [lit(bx((x, 1.02, z + q * .80), (.24, 2.6, .22), 'bred'), .6) for q in (-1, 1)]
        out += [snowline((-L / 2 + k * 12 + .1, 2.64, z), (-L / 2 + k * 12 + 11.9, 2.64, z), 1.9, .30, 12, k + s) for k in range(6)] + [snowline((-L / 2 + k * 18, .03, s * 9.38), (-L / 2 + k * 18 + 17.8, .03, s * 9.38), .85, .30, 14, k * 2 + s) for k in range(4)]
        for i in range(10): out += lamppost(-34 + i * 7, z, 2.62, 1.55)
        out += [bar((-L / 2 + .4, y, z), (L / 2 - .4, y, z), .055, 'alu', 4) for y in (3.15, 3.6)]
        X = np.linspace(-L / 2, L / 2, 49); bot = -3.3 - 1.5 * np.exp(-((np.abs(X) - 7) / 4.5) ** 2)      # main girder, deeper over the legs
        for q in (-1, 1): out.append(lit(sheet([[(x, -.45, s * gz + q * 1.3) for x in X], [(x, b, s * gz + q * 1.3) for x, b in zip(X, bot)]], 'bred', up=(0, 0, q)), .5)); out.append(lit(sheet([[(x, b - .05 + k, s * gz + q * w) for x, b in zip(X, bot)] for w, k in ((1.3, .22), (1.6, .22), (1.6, 0.))], 'bred', up=(0, 1, q)), .5))
        out.append(lit(sheet([[(x, b - .05, s * gz + q) for x, b in zip(X, bot)] for q in (-1.6, 1.6)], 'bred', up=(0, -1, 0)), .35)); out += [lit(bx((x, (-.5 + float(np.interp(x, X, bot))) / 2, s * gz + q * 1.38), (.20, -.45 - float(np.interp(x, X, bot)), .20), 'bred'), .5) for x in np.linspace(-33.6, 33.6, 17) for q in (-1, 1)]
    for b in (-1, 1):      # the legs, their feet, the bracing between them
        xf, xt = b * (30 - 60 * .19), b * (30 - 60 * .39); yf, yt = -float(dep(xf + CX, BZ)) - .6, -4.3; P0, P1 = np.array((xf, yf, 0)), np.array((xt, yt, 0)); d = (P1 - P0) / np.linalg.norm(P1 - P0); nn = np.array((-d[1], d[0], 0))
        for s in (-1, 1):
            c = np.array((0, 0, s * gz)); R = lambda p, a, w: [tuple(p + c + nn * i * a + np.array((0, 0, j * w))) for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; out += [lit(loft([R(P0, .75, .8), R(P0 + (P1 - P0) * .5, 1.05, 1.0), R(P1, 1.5, 1.3)], 'bred', 20), .5)]
            out += [lit(loft([R(P0 + nn * q * .75, .10, 1.0), R(P0 + (P1 - P0) * .5 + nn * q * 1.05, .10, 1.22), R(P1 + nn * q * 1.5, .10, 1.55)], 'bred', 20), .5) for q in (-1, 1)] + [lit(rbox((xf, yf + .1, s * gz), (4.4, 2.4, 4.4), .15, 'granite'), .5), lit(ball((xf + b * .8, yf + 1.2, s * gz), 1, 'snow', 10, 3, (1.5, .4, 2.1), 0), .7), lit(rbox((xf, yf + 1.4, s * gz), (2.4, .5, 2.6), .1, 'bredd'), .5)]
        q = [P0 + (P1 - P0) * f for f in (.22, .50, .80)]; out += [lit(rbox(tuple(p), (.8, .8, gz * 2 - 1.6), .08, 'bred'), .5) for p in q]
        for a, e in ((q[0], q[1]), (q[1], q[2])): out += [lit(bar(tuple(a + (0, 0, k * (gz - 1.1))), tuple(e - (0, 0, k * (gz - 1.1))), .22, 'bred', 6), .5) for k in (-1, 1)]
    return out


# ------------------------------------------------------------------ the lift: glass and cabin come from the game / 'liftcab'; origin on the table top above the foot of its tower
LX, LZ = -82., 45.; LFOOT = -float(dep(LX, LZ)); LTOP = 6.5
def lift():
    f, t = LFOOT, LTOP; h = t - f; out = [hull(cube((0, t + .5, 0), (7.2, .9, 7.2)), cube((0, .28, -3 - (LZ - 1.6 - VZ0) / 2), (3.4, .3, LZ - 1.6 - VZ0)))] + [lit(rbox((x, f + h / 2, z), (.5, h, .5), .06, 'mull'), .55) for x in (-3, 3) for z in (-3, 3)]; Y = np.arange(f + 4, t - 1, 5.)
    for y in Y: out += [lit(rbox((0, y, z), (6.4, .3, .3), .05, 'mull'), .6) for z in (-3, 3)] + [lit(rbox((x, y, 0), (.3, .3, 6.4), .05, 'mull'), .6) for x in (-3, 3)] + [lit(bx((0, y, z * 1.02), (5.6, .08, .06), 'lampw'), 1) for z in (-3, 3)]
    for y, y1 in zip(Y, Y[1:]): out += [bar((-2.9 * s, y, z), (2.9 * s, y1, z), .06, 'alu', 4) for z in (-3, 3) for s in (-1, 1)] + [bar((x, y, -2.9 * s), (x, y1, 2.9 * s), .06, 'alu', 4) for x in (-3, 3) for s in (-1, 1)]
    out += [bar((x, f, 0), (x, t, 0), .10, 'alu', 5) for x in (-2.5, 2.5)] + [lit(rbox((0, t + .5, 0), (7.6, 1.1, 7.6), .15, 'mull'), .6), lit(rbox((0, t + .5, 3.84), (6.6, .5, .08), .03, 'lampw'), 1), pillow(7.3, 7.3, .55, 5, 5, 2.).moved(t=(0, t + 1.02, 0)), lit(rbox((1.6, t + 1.7, -1.4), (2.4, 1.3, 2.4), .1, 'panel'), .6), pillow(2.3, 2.3, .3, 3, 3, 1.).moved(t=(1.6, t + 2.33, -1.4)), bar((-2.4, t + 1, 2.2), (-2.4, t + 3.4, 2.2), .06, 'alu', 4), lit(ball((-2.4, t + 3.5, 2.2), .2, 'lampr', 7, 5), 1)]
    out += [lit(rbox((0, f + .5, 0), (7.6, 1.8, 7.6), .15, 'granite'), .6), lit(rbox((0, f + 2.3, 3.1), (2.6, 2.6, .3), .05, 'mull'), .7), lit(bx((0, f + 2.2, 3.27), (2.0, 2.1, .06), 'lampw'), 1)] + [lump(x, z, a, .5, b, f + 1.35) for x, z, a, b in ((-3.4, 0, .5, 3), (3.4, .6, .5, 2.6))]
    bl = LZ - 3 - VZ0 + 1.4; bz = -3 - bl / 2; out += [lit(rbox((0, .28, bz), (3.7, .45, bl), .08, 'granite'), .6), lit(col(bx((0, .53, bz), (2.6, .05, bl), 'snow'), (.93, .96, 1)), .8), lit(rbox((0, -.1, bz), (1.2, .5, bl), .08, 'mull'), .5), lit(bar((0, -.2, bz + bl / 2 - .5), (0, -5.2, bz + bl / 2 + .2), .24, 'mull', 6), .5), lit(bar((0, -.2, bz - 1.0), (0, -4.6, bz + bl / 2 - .1), .22, 'mull', 6), .5)]
    for s in (-1, 1): out += [bar((s * 1.8, 2.35, bz - bl / 2), (s * 1.8, 2.35, bz + bl / 2), .10, 'alu', 6)] + [bar((s * 1.8, .4, z), (s * 1.8, 2.35, z), .07, 'mull', 4) for z in np.linspace(bz - bl / 2 + .3, bz + bl / 2 - .3, 6)] + [lit(bx((s * 1.62, .60, bz), (.06, .06, bl - .4), 'lampw'), 1)]
    return out
def liftcab():      # 4.4 wide, 4.8 high about the origin, with people going up
    out = [lit(rbox((0, -2.25, 0), (4.4, .3, 4.4), .08, 'alu'), .7), lit(rbox((0, 2.25, 0), (4.4, .3, 4.4), .08, 'alu'), .7), lit(col(bx((0, 2.05, 0), (3.8, .1, 3.8), 'lampw', skip=('+y',)), (1, .86, .62)), 1), lit(col(bx((0, 0, -2.05), (4.0, 4.2, .08), 'glowi'), (1, .84, .60)), 1)] + [lit(rbox((x, 0, z), (.22, 4.4, .22), .04, 'alu'), .7) for x in (-2.05, 2.05) for z in (-2.05, 2.05)] + [bar((-2.0, -.9, z), (2.0, -.9, z), .06, 'alu', 5) for z in (2.0,)]
    return out + person(-1.0, .6, (.16, .30, .55), -2.1, .6) + person(.6, .2, (.70, .55, .30), -2.1, -1.8, (.2, .3, .5)) + person(1.2, 1.1, (.55, .14, .20), -2.1, -1.2, (.9, .9, .88))


# ------------------------------------------------------------------ the tram, 29.4 long along X, both ends alike; its track, a stop, the crossing lights
def tram():
    def ring(x, w, y0, y1, r):
        P = []
        for cz, cy, a0 in ((w - r, y1 - r, 0), (-w + r, y1 - r, PI / 2), (-w + r, y0 + r, PI), (w - r, y0 + r, 1.5 * PI)): P += [(x, cy + r * sin(a0 + k * PI / 8), cz + r * cos(a0 + k * PI / 8)) for k in range(5)]
        return P
    out = [hull(*[cube((c * 9.0, 2.55, 0), (8.6 if c == 0 else 7.0, 3.9, 3.6)) for c in (-1, 0, 1)])]; band = lambda p, x0, x1: area(area(area(area(p, [lambda x, y, z: y - 2.25, lambda x, y, z: 4.15 - y, lambda x, y, z: x - x0, lambda x, y, z: x1 - x, lambda x, y, z: np.abs(z) - 1.2], MAT['tramk'][0]), [lambda x, y, z: y - 1.35, lambda x, y, z: 1.72 - y], (.82, .07, .12)), [lambda x, y, z: y - 1.02, lambda x, y, z: 1.35 - y], (.10, .56, .84)), [lambda x, y, z: .80 - y], (.30, .32, .36))
    out.append(lit(band(plain(loft([ring(x, 2.0, .45, 5.0, .45) for x in (-4.6, -2, 0, 2, 4.6)], 'tramw', 40)), -4.4, 4.4), .6))
    for s in (-1, 1):
        R = [ring(5.4, 2.0, .45, 5.0, .45), ring(8, 2.0, .45, 5.0, .45), ring(10.4, 2.0, .45, 5.0, .45), ring(12.2, 1.98, .45, 4.96, .5), ring(13.2, 1.90, .47, 4.6, .55), ring(14.0, 1.76, .5, 3.7, .55), ring(14.5, 1.58, .55, 2.75, .5), ring(14.72, 1.30, .7, 2.2, .45)]
        p = plain(loft([[(s * a, b, c) for a, b, c in r] for r in R], 'tramw', 45)); p = band(p, 5.7 if s > 0 else -12.6, 12.6 if s > 0 else -5.7); p = area(p, [lambda x, y, z: s * x - 12.35 - .0 * y, lambda x, y, z: y - 2.35, lambda x, y, z: 4.75 - y], MAT['tramk'][0]); out.append(lit(p, .6))
        out += [lit(ball((s * 14.45, 1.75, z), 1, 'lampw', 9, 5, (.30, .20, .34)), 1) for z in (-1.1, 1.1)] + [lit(ball((s * 14.40, 1.15, z), 1, 'lampr', 8, 4, (.28, .11, .30)), 1) for z in (-1.1, 1.1)] + [lit(text('KIRCHBERG', .52, 'amber', None, 2.9), 1).moved(rot('z', 0) @ rot('y', s * PI / 2) @ rot('x', -.725), (s * 13.53, 4.37, 0)), lit(rbox((s * 14.55, .62, 0), (.5, .35, 2.2), .1, 'yeld'), .6), lit(tube([(s * 13.72, 3.2, .1), (s * 14.02, 3.0, .7), (s * 13.60, 3.75, 1.0)], .035, 'yeld', 4), .7)]
        P = [ring(s * (4.55 + i * .125), 1.86 - .16 * (i % 2), .7, 4.82 - .16 * (i % 2), .35) for i in range(8)]; out.append(lit(loft(P, 'bellow', 25), .4))
    for c in (-1, 0, 1):      # windows and doors, lit from inside
        for s in (-1, 1):
            for x, kind in ([(-3.4, 'w'), (-1.1, 'd'), (1.3, 'w'), (3.4, 'w')] if c == 0 else [(6.75 * c, 'w'), (9.0 * c, 'd'), (11.35 * c, 'w')]):
                w = 1.75 if c == 0 else 1.95
                if kind == 'w': out.append(cbx((x, 3.2, s * 2.0), (w, 1.55, .06), 'lampl', (1, .84, .58), 1)); n = int(RB.integers(1, 3)); out += [q for k in range(n) for px in [x + (k - .5 * (n - 1)) * .85 + float(RB.uniform(-.1, .1))] for q in (cbx((px, 2.72, s * 2.035), (.58, .55, .03), 'yeld', ((.10, .11, .16), (.22, .10, .10), (.10, .16, .14))[int(RB.integers(3))], .8), lit(col(ball((px, 3.22, s * 2.03), 1, 'yeld', 8, 5, (.20, .25, .03)), (.20, .13, .10)), .8))]
                else: out += [cbx((x, 2.55, s * 2.0), (1.95, 3.5, .05), 'tblue', (.10, .56, .84), .7)] + [cbx((x + q * .46, 2.62, s * 2.03), (.80, 3.1, .05), 'lampl', (1, .84, .58), 1) for q in (-1, 1)] + [lit(bx((x + q * .46, 2.0, s * 2.05), (.80, .07, .05), 'alu'), .8) for q in (-1, 1)] + [lit(ball((x + 1.15, 2.6, s * 2.02), .09, 'lampg', 6, 4), 1)]
        out += [lit(rbox((c * 9.3 + q * 2.6, .42, 0), (1.9, .5, 2.9), .08, 'yeld'), .5) for q in (-1, 1)] + [lathe([(-.12, 0), (-.12, .40), (.12, .40), (.12, 0)], 'hub', 10, 'z', (c * 9.3 + q * 2.6 + d, .38, z)) for q in (-1, 1) for d in (-.55, .55) for z in (-1.25, 1.25)]
        for q, w in ((-1.6, 2.4), (1.9, 2.0)): out += [lit(rbox((c * 9 + q, 5.22, 0), (w, .5, 2.4), .1, 'panell'), .6)] + [lit(bx((c * 9 + q + (k - 1.5) * .42, 5.22, z), (.20, .30, .06), 'yeld'), .7) for k in range(4) for z in (-1.21, 1.21)] + [pillow(w - .1, 2.2, .24, 3, 3, c + q).moved(t=(c * 9 + q, 5.46, 0))]
        out += [snowline((c * 9 - 3.4 + (0 if c >= 0 else -.4), 4.90, z), (c * 9 + 3.4 + (.4 if c > 0 else 0), 4.90, z), .75, .16, 8, z + c) for z in (-1.52, 1.52)]
    out += [lit(p, .6) for p in [bar((-.6, 5.05, z), (1.4, 5.95, z * .7), .07, 'redp', 5) for z in (-.8, .8)] + [bar((1.4, 5.95, z * .7), (-.5, 6.55, z * .8), .06, 'redp', 5) for z in (-.8, .8)] + [bar((-.5 + d, 6.6, -1.35), (-.5 + d, 6.6, 1.35), .06, 'yeld', 5) for d in (-.18, .18)] + [bar((1.4, 5.95, -.6), (1.4, 5.95, .6), .08, 'alu', 5)]]
    return out
def rails():      # 18 of track along Z, 4.4 wide: two rails in a slab, trodden snow between them; flat enough to drive over
    n = 16; X = [-2.2, -1.75, -1.42, -1.0, -.4, .4, 1.0, 1.42, 1.75, 2.2]; P = [[(x, .02 + (.0 if abs(x) > 2 else .02), z) for x in X] for z in np.linspace(-9, 9, n + 1)]
    out = [lit(sheet(P, 'lane').tint(lambda x, y, z: mix((.50, .53, .59), (.90, .94, 1.), np.clip(step(.0, .55, wob(x * 1.4, 0 * x, z * .55, 1.) + .35 * (np.abs(x) < 1) + .5 * (np.abs(x) > 1.9)), 0, .9))), .8)]
    for s in (-1, 1): out += [lit(sheet([[(s * x, y, z) for x, y in ((1.10, .05), (1.13, .085), (1.32, .085), (1.35, .05))] for z in (-9, 9)], 'railm'), .9), lit(plain(sheet([[(s * x, .055, z) for x in (.94, 1.10)] for z in (-9, 9)], 'yeld')), .8)]
    return out + [lit(plain(sheet([[(x, .045, z + d) for x in (-1.9, 1.9)] for d in (-.05, .05)], 'lane'), (.34, .36, .41)), .7) for z in np.arange(-9, 9, 4.5)]
def tramstop():      # platform 7 x 22 along Z, .6 high; the track runs past on the side of -X
    out = [hull(cube((0, .3, 0), (6.8, .5, 21.8)), cube((1.0, 6.36, 0), (4.4, .1, 20.2), rot('z', -.05)), cube((2.5, 3.2, 0), (.05, 3.8, 15))), lit(rbox((0, .28, 0), (7, .62, 22), .08, 'granite'), .7), cbx((-3.1, .605, 0), (.55, .04, 21.6), 'whitep', (.95, .95, .93), .8), cbx((-3.42, .61, 0), (.10, .04, 21.8), 'yel', MAT['yel'][0], .8), pillow(2.0, 21.4, .28, 3, 14, 4.).moved(t=(2.4, .58, 0)), pillow(1.8, 5.2, .12, 3, 4, 2.).moved(t=(-1.3, .585, 8.0))]
    for z in (-8, 0, 8): out += [lit(rbox((2.4, 3.4, z), (.36, 5.8, .36), .08, 'mull'), .6), lit(rbox((1.0, 6.18, z), (4.4, .26, .3), .06, 'mull', M=rot('z', -.05)), .6), bar((2.4, 4.6, z), (.6, 6.1, z), .09, 'mull', 5)]
    out += [lit(col(rbox((1.0, 6.38, 0), (4.6, .16, 20.4), .05, 'glassi', M=rot('z', -.05)), (.55, .72, .84)), .6), pillow(4.4, 20.1, .42, 4, 14, 1.).moved(rot('z', -.05), (1.0, 6.45, 0)), lit(bx((.9, 6.22, 0), (.16, .08, 19.4), 'lampw'), 1)]
    out += [lit(col(bx((2.52, 3.0, z), (.08, 3.6, 7.0), 'glassi'), (.62, .78, .88)), .6) for z in (-4, 4)] + [lit(rbox((2.52, y, z), (.16, .14, 7.2), .03, 'mull'), .6) for z in (-4, 4) for y in (1.15, 4.8)]
    out += [lit(rbox((1.75, 1.45, 3.6), (.9, .14, 4.2), .04, 'beam'), .7), lit(rbox((2.15, 2.1, 3.6), (.12, .7, 4.2), .04, 'beam'), .7)] + [lit(bx((1.75, 1.0, z), (.7, .8, .14), 'mull'), .6) for z in (1.9, 5.3)]
    out += [lit(rbox((2.36, 2.95, -4), (.12, 2.6, 3.4), .05, 'mull'), .7), cbx((2.28, 2.95, -4), (.06, 2.3, 3.1), 'lampl', (.96, .95, .88), 1), lit(col(tube([(2.23, 2.2 + .25 * sin(k * 1.4), -5.3 + k * .43) for k in range(7)], .05, 'redp', 4), (.80, .06, .12)), 1)] + [lit(col(ball((2.22, 2.2 + .25 * sin(k * 1.4), -5.3 + k * .43), .10, 'whitep', 6, 4), (.1, .12, .2)), 1) for k in range(7)] + [lit(col(bx((2.24, 3.7, -4), (.03, .30, 2.4), 'yeld'), (.10, .30, .62)), 1)]
    out += [lit(rbox((1.9, 1.85, -9.3), (1.1, 2.6, 1.2), .1, 'redp'), .6), cbx((1.33, 2.3, -9.3), (.05, .7, .8), 'screen', (.35, .75, 1), 1), lit(ball((1.9, 3.15, -9.3), 1, 'snow', 8, 3, (.55, .22, .6), 0), .8)]      # ticket machine
    M = rot('y', PI / 2); out += [lit(rbox((.6, 5.35, z), (5.0, 1.0, .22), .05, 'tblue'), .7) for z in ()] + [bar((-2.2, .6, z), (-2.2, 5.6, z), .12, 'mull', 6) for z in (-10.2, 10.2)] + [q for z in (-10.2, 10.2) for q in (lit(rbox((-2.2, 5.0, z), (4.0, 1.0, .20), .05, 'yeld'), .7), lit(text('KIRCHBERG', .62, 'amber', None, 3.5).moved(t=(-2.2, 5.0, z + .12)), 1))]
    return out + person(-1.2, -2.2, (.18, .26, .46), .6, .3) + person(-.6, -1.2, (.62, .16, .18), .6, 2.6, (.93, .93, .90)) + person(-1.6, 5.2, (.30, .42, .32), .6, 3.0, (.85, .62, .15)) + person(.9, 3.0, (.45, .33, .25), .75, PI, (.25, .28, .4))
def crosslight():      # light at the tram crossing with a St Andrew's cross, looking to +Z; its two lamps (at y 5.2, x +-.62, z .42) come from the game
    out = [lathe([(0, .55), (.3, .52), (.35, .20), (7.6, .16), (7.7, 0)], 'whitep', 9, 'y')] + [lit(col(lathe([(y, .20), (y + .8, .195)], 'redp', 9, 'y'), MAT['redp'][0]), .7) for y in (1.2, 2.8)] + [lit(rbox((0, 5.2, .10), (2.7, 1.35, .30), .16, 'yeld', 2), .7), lit(rbox((0, 5.2, .06), (2.9, 1.55, .20), .18, 'whitep', 2), .7)]
    for s in (-1, 1): out += [lathe([(.24, .46), (.27, .50), (.30, .46)], 'mull', 12, 'z', (s * .62, 5.2, 0)), lit(sheet([[(s * .62 + .50 * sin(a), 5.2 + .50 * cos(a), z) for a in np.linspace(-1.6, 1.6, 9)] for z in (.26, .85)], 'yeld', up=(0, 1, 0), angle=60), .5)]
    for s in (-1, 1):
        M = rot('z', s * .62); out += [lit(rbox((0, 6.95, .22 + .10 * s), (3.3, .52, .10), .03, 'whitep', M=M), .8)] + [lit(col(rbox((q * 1.32 * cos(.62), 6.95 + q * s * 1.32 * sin(.62), .235 + .10 * s), (.66, .53, .10), .03, 'redp', M=M), MAT['redp'][0]), .8) for q in (-1, 1)]
    return out + [snowline((-1.3, 5.92, .1), (1.3, 5.92, .1), .40, .22, 5), lump(-.2, .1, .9, .30, .8)]


# ------------------------------------------------------------------ Kirchberg
def sculpture():      # tall plates of weathered steel leaning against each other on their round, 28 high
    out = [hull(*[bx((3.2 * cos(a), 13, 3.2 * sin(a)), (.5, 26, 5), 'corten', M=rot('y', -a - .55)) for a in np.arange(7) * TAU / 7 + .3])]; RR = np.random.default_rng(7)
    for i in range(7):
        a = i * TAU / 7 + .3; w0, w1, h, t = 3.1 + .3 * (i % 3), 2.3 + .25 * (i % 2), 26 + 2.2 * ((i * 3) % 4) / 3, .42; c0 = np.array((4.0 * cos(a), 0, 4.0 * sin(a))); c1 = np.array((2.5 * cos(a + .35), h, 2.5 * sin(a + .35))); d = np.array((-sin(a + .55), 0, cos(a + .55))); n = np.array((cos(a + .55), 0, sin(a + .55)))
        for s in (-1, 1):
            P = [[tuple(c0 + (c1 - c0) * v + d * u * (w0 + (w1 - w0) * v) + n * s * t + np.array((0, -.3 * u * v, 0))) for u in np.linspace(-1, 1, 6)] for v in np.linspace(0, 1, 15)]
            out.append(lit(sheet(P, 'corten', up=tuple(n * s), angle=50).tint(lambda x, y, z: np.clip(mix((.36, .17, .09), (.66, .34, .16), np.clip(.5 + .45 * wob(x * 1.6 + i, y * .22, z * 1.6, 1.) + .35 * wob(x * 5, y * .5 + i, z * 5, 1.) - .25 * step(3, 0, y), 0, 1)), 0, 1)), .5))
        for u in (-1, 1): out.append(lit(col(sheet([[tuple(c0 + (c1 - c0) * v + d * u * (w0 + (w1 - w0) * v) + n * q * t + np.array((0, -.3 * u * v, 0))) for q in (-1, 1)] for v in np.linspace(0, 1, 5)], 'corten', up=tuple(d * u)), (.44, .22, .12)), .5))
        out.append(snowline(tuple(c1 - d * w1 + np.array((0, .25, 0))), tuple(c1 + d * w1 + np.array((0, -.35, 0))), t * 2.1, .35, 5, i)); out.append(lump(*(c0 * 1.12)[[0, 2]], 1.5, .55, 1.3, n=10))
    for k in range(6):      # floodlights around it
        a = k * TAU / 6; x, z = 8.6 * cos(a), 8.6 * sin(a); M = rot('y', -a); out += [p.moved(M, (x, 0, z)) for p in (rbox((0, .15, 0), (.9, .3, 1.3), .06, 'granite'), rbox((0, .65, 0), (.55, .7, 1.1), .1, 'yeld', M=rot('z', .5)), lit(bx((-.33, .80, 0), (.06, .50, .90), 'lampw', M=rot('z', .5)), 1))]
    return out
def island():      # the round's kerb of granite stones, radius 18.4 to 19.6, the snow inside it with a bed of evergreen
    out = []; n = 60
    for i in range(n): a = i * TAU / n; k = float(RB.uniform(.85, 1.1)); out.append(lit(col(bx((19.0, .10, 0), (1.15, .20, 19 * TAU / n - .10), 'granite', skip=('-y',)), np.array(MAT['granite'][0]) * k).moved(rot('y', -a)), .8))
    q = np.linspace(0, TAU, 41); out.append(lit(sheet([[(r * cos(a), .05 + h * (1 + .02 * r * sin(5 * a)), r * sin(a)) for a in q] for r, h in ((.05, .42), (6, .40), (10, .26), (14, .12), (18.4, .02))], 'snow', angle=80).tint(lambda x, y, z: mix((.86, .91, .99), (.97, .99, 1), step(-.4, .5, wob(x * .5, 0 * x, z * .5, 1.)))), .85)); return out
def lens(a, b, n):      # outline of the hall: pointed at both ends, n points at equal distances
    t = np.linspace(0, TAU, 721); x = a * np.cos(t); z = b * np.sign(np.sin(t)) * (1 - np.abs(np.cos(t)) ** 2.4) ** .92; s = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(z)))]; q = np.linspace(0, s[-1], n + 1)[:-1]; return np.stack([np.interp(q, s, x), np.interp(q, s, z)], 1)
def philharmonie():      # 45 x 28, 16 high: rows of slim white columns round a lit foyer, the front towards +Z
    A, B = 21.4, 13.0; O = lens(A, B, 72); ring = lambda k, y, d=0.: [(x * k + d * np.sign(x) * (abs(x) > A * .98), y, z * k) for x, z in O]; slab = lambda k, y0, y1, m, k0=None: lit(loft([ring(k0 or k, y0), ring(k, y1)], m, 30), .6); out = [hull(loft([ring(1.06, 13.0), ring(1.06, 13.6)], 'mull', 30), loft([ring(.79, .5), ring(.79, 13)], 'mull', 30)), slab(1.10, 0, .3, 'granite'), slab(1.05, .3, .6, 'concr')]
    p = lit(plain(loft([ring(.80, y) for y in (.6, 4.4, 8.4, 12.6)], 'glowi', 30)), 1); C = [(1, .78, .46), (1, .70, .36), (1, .84, .58), (1, .62, .34), (.98, .80, .62)]; p = facet(p, lambda x, y, z: C[int(abs(math.atan2(z / B, x / A)) * 9 + (3 if y > 4.4 else 0) + (z > 0)) % 5]); out.append(p)      # foyer
    out += [slab(.835, y, y + .35, 'trimw') for y in (4.2, 8.2)] + [bar((x * .815, .6, z * .815), (x * .815, 12.8, z * .815), .10, 'trimw', 4) for x, z in lens(A, B, 34)]
    for y in (.6, 4.55, 8.55):      # visitors on the levels
        for k in range(9): a = k * .33 + y; x = A * .62 * cos(a * 1.3 + .4); z = .845 * B * (1 - abs(x / .845 / A) ** 2.4) ** .92 if abs(x / .845 / A) < .97 else 0; out += [cbx((x, y + .75, z + .05), (.55, 1.2, .3), 'coat', [(.16, .18, .28), (.42, .12, .14), (.20, .26, .20), (.5, .42, .3)][k % 4], .5), lit(ball((x, y + 1.6, z + .05), .24, 'skinp_', 6, 4), .5)] if z > 2 else []
    for k, n, r in ((1.0, 96, .185), (.955, 88, .165), (.90, 74, .165)):      # the columns
        for x, z in lens(A, B, n) * k:
            if abs(x) < 2.0 and z > 0: continue
            out.append(lit(lathe([(.6, r), (12.9, r * .92)], 'whitep', 5, 'y', (x, 0, z)), .7))
    out += [slab(1.075, 12.85, 13.15, 'whitep', 1.0), slab(1.09, 13.15, 13.75, 'whitep'), slab(.46, 13.7, 15.2, 'whitep'), slab(.47, 15.2, 15.35, 'trimw')]
    for k0, y0, h in ((1.07, 13.75, .55), (.455, 15.35, .5)): out.append(lit(sheet([[(x * k0 * r, y0 + h * e * (1 + .3 * float(wob(x * .3 * r, 0., z * .3 * r, 1.))), z * k0 * r) for x, z in np.vstack([O, O[:1]])] for r, e in ((.02, 1), (.4, 1), (.75, .97), (.93, .85), (.98, .55), (1, 0))], 'snow', angle=70).tint(lambda x, y, z: mix((.82, .89, .98), (.99, 1, 1), step(y0, y0 + h * .8, y))), .7))
    out += [lit(p, .7) for p in (rbox((0, 2.3, B * .83), (4.2, 3.4, 1.5), .08, 'mull'), rbox((0, 4.15, B * .87), (5.4, .3, 3.0), .06, 'whitep'), rbox((0, .35, B * 1.02), (6, .5, 3.2), .06, 'granite'))] + [cbx((q * .95, 2.2, B * .83 + .78), (1.6, 2.9, .06), 'lampl', (1, .84, .58), 1) for q in (-1, 1)] + [pillow(5.2, 2.8, .3, 4, 3, 1.).moved(t=(0, 4.28, B * .87))]
    out += [lit(text('PHILHARMONIE', 2.0, 'lampw', (1, .82, .55), 17).moved(t=(0, 15.0, B * 1.02)), 1)] + [bar((x, 13.7, B * 1.0), (x, 14.2, B * 1.0), .07, 'mull', 4) for x in np.linspace(-7.6, 7.6, 7)] + [lump(x, z, a, .7, b) for x, z, a, b in ((-24, 1, 1.6, 3), (23.8, -2, 1.5, 3.4), (-9, 13.4, 4, 1.2), (10, 13.2, 4.4, 1.2))]
    return out
def ashlar(c, size, M=np.eye(3), mat='limest', q=1.15, snow=.4, k=0.):      # block of masonry with its courses, a cornice, snow on the roof
    w, h, d = size; out = [lit(rbox((0, h / 2, 0), (w, h, d), .06, mat), .6)] + [cbx((0, y, 0), (w + .03, .07, d + .03), mat, (.62, .53, .38), .6, skip=('-y', '+y')) for y in np.arange(q, h - .3, q)] + [lit(rbox((0, h + .12, 0), (w + .7, .36, d + .7), .08, 'sand'), .7), lit(bx((0, .3, 0), (w + .3, .6, d + .3), 'sand'), .6)]
    out.append(pillow(w + .3, d + .3, snow, max(3, int(w / 2.5)), max(3, int(d / 2.5)), k).moved(t=(0, h + .28, 0))); return [p.moved(M, c) for p in out]
def slit(x, y, w, h, z, s=1): return [lit(bx((x, y, z + s * .04), (w + .4, h + .4, .12), 'sand'), .7), cbx((x, y, z + s * .10), (w, h, .08), 'lampw', (1, .80, .50), 1), lit(bx((x, y, z + s * .15), (.08, h, .05), 'mull'), .8), lit(bx((x, y + h * .1, z + s * .15), (w, .08, .05), 'mull'), .8)]
def lantern(c, w, h, r, M=np.eye(3), n=3):      # glass storey with a pointed glass roof, lit from inside
    out = [lit(col(bx((0, h / 2, 0), (w, h, w), 'glowc', skip=('-y', '+y')), (.62, .86, 1)), 1)]; e = w / 2; T_ = (0, h + r, 0); C = [(-e, h, -e), (e, h, -e), (e, h, e), (-e, h, e)]
    for i in range(4): a, b = np.array(C[i]), np.array(C[(i + 1) % 4]); m = (a + b) / 2; out.append(lit(plain(sheet([[tuple(a), tuple(m), tuple(b)], [tuple(np.array(T_) + (a - T_) * .004), T_, tuple(np.array(T_) + (b - T_) * .004)]], 'glowc', up=(m[0], .5, m[2])), (.70, .90, 1)), 1))
    out += [lit(rbox((x * e, h / 2, z * e), (.28, h, .28), .04, 'mull'), .7) for x in (-1, 1) for z in (-1, 1)] + [lit(bx((0, h * k / n, s * e), (w, .16, .16), 'mull'), .7) for k in range(n + 1) for s in (-1, 1)] + [lit(bx((s * e, h * k / n, 0), (.16, .16, w), 'mull'), .7) for k in range(n + 1) for s in (-1, 1)] + [lit(bx((s * e, h / 2, q * w / 6), (.10, h, .10), 'mull'), .7) for s in (-1, 1) for q in (-1, 1)] + [lit(bx((q * w / 6, h / 2, s * e), (.10, h, .10), 'mull'), .7) for s in (-1, 1) for q in (-1, 1)]
    out += [bar(a, T_, .13, 'mull', 5) for a in C] + [bar(tuple((np.array(C[i]) + C[(i + 1) % 4]) / 2), T_, .07, 'mull', 4) for i in range(4)] + [tube([tuple(np.array(a) + (np.array(T_) - a) * k) for a in C], .07, 'mull', 4, True) for k in (.33, .66)] + [lit(ball(T_, .22, 'gilt', 8, 5), .8)] + [snowline(tuple(np.array(a) + (0, .12, 0)), tuple(np.array(b) + (0, .12, 0)), .5, .3, 5, i) for i, (a, b) in enumerate(zip(C, C[1:] + C[:1]))]
    return [p.moved(M, c) for p in out]
def mudam():      # the museum of honey-coloured stone with its glass lanterns, before it the fort's three towers with golden acorns
    out = [hull(cube((0, 4.4, -2), (17.6, 8.8, 12.6)), cube((0, 13.8, -2), (6.6, 9, 6.6)), cube((0, 20, -2), (3.6, 5, 3.6)), *[cube((s * 13, 3.4, 5), (18.6, 6.8, 7.6), rot('y', -s * .45)) for s in (-1, 1)], *[lathe([(0, 3.0), (7, 2.9), (10, .5), (12, 0)], 'mull', 12, 'y', (x, 0, 20 + (0 if x else 2.2))) for x in (-9., 0., 9.)])] + ashlar((0, 0, -2), (18, 9, 13), k=1.) + ashlar((0, 0, -10.5), (9, 5.5, 5), k=2.) + lantern((0, 9.3, -2), 7, 9, 8.5) + [p for x in (-6.4, -4.2, 4.2, 6.4) for p in slit(x, 5.2, 1.1, 4.2, 4.5)]
    out += [lit(rbox((0, 2.6, 4.62), (5.6, 5.0, .5), .08, 'sand'), .7), cbx((0, 2.35, 4.90), (4.4, 4.2, .08), 'lampl', (1, .84, .58), 1)] + [lit(bx((x, 2.35, 4.96), (.14, 4.2, .08), 'mull'), .8) for x in (-2.2, -.75, .75, 2.2)] + [lit(bx((0, 3.4, 4.96), (4.4, .14, .08), 'mull'), .8), lit(rbox((0, .25, 6.0), (7, .5, 2.6), .06, 'granite'), .7), lit(text('MUSÉE', 1.35, 'goldm', MAT['goldm'][0], 6).moved(t=(0, 7.0, 4.56)), .9)]
    for s in (-1, 1):
        M = rot('y', -s * .45); c = np.array((s * 13., 0, 5.)); out += ashlar(c, (19, 7, 8), M, k=s * 3.) + [p.moved(M, c) for x in (-5.7, -1.9, 1.9, 5.7) for p in slit(x, 3.9, 1.2, 3.2, 4.0)] + [p.moved(M, c) for p in lantern((s * 6.2, 7.3, 0), 5, 1.8, 4.4, n=1)]
    dz = 20.; out += ashlar((0, 0, dz), (22, 3.3, 1.8), q=1.1, snow=.35, k=5.)
    for x in (-9., 0., 9.):
        z = dz + (0 if x else 2.2); at = lambda p: p.moved(t=(x, 0, z)); out += [at(p) for p in [lit(lathe([(0, 3.75), (.7, 3.65), (.75, 3.42), (5.9, 3.12), (6.0, 3.4), (6.4, 3.45), (6.5, 3.1), (7.0, 3.05)], 'limest', 26, 'y', angle=30), .6)] + [lit(col(lathe([(y, 3.44 - .055 * y), (y + .07, 3.44 - .055 * y)], 'limest', 26, 'y'), (.62, .53, .38)), .7) for y in (1.7, 2.8, 3.9, 5.0)] + [lit(lathe([(6.95, 3.75), (7.1, 3.7), (10.2, .55), (10.3, 0)], 'slate', 26, 'y', angle=30), .6)]]
        n = 27; P = []      # snow slid down to the eaves of the cone
        for r, l in ((3.80, 0), (3.70, .15), (3.3, .17), (2.8, .14), (2.4, .0)): P.append([((r - (.35 * sin(3 * a + x) + .2 * sin(7 * a) if r < 2.5 else 0)) * cos(a), 7.1 + (3.7 - r) * .985 + l, (r - (.35 * sin(3 * a + x) + .2 * sin(7 * a) if r < 2.5 else 0)) * sin(a)) for a in np.linspace(0, TAU, n)])
        out += [at(lit(sheet(P, 'snow', angle=70), .7)), at(lathe([(10.0, .55), (10.2, .95), (10.55, 1.05), (10.7, .92)], 'goldd', 14, 'y')), at(lathe([(10.6, .86), (11.2, .95), (12.0, .72), (12.5, .30), (12.85, .08), (12.95, 0)], 'gilt', 16, 'y'))]
        out += [at(p.moved(rot('y', a))) for a in (-.75, 0, .75) for p in slit(0, 4.0, .55, 1.7, 3.17)]
    return out + [lump(x, z, a, .7, b) for x, z, a, b in ((-20, 11.6, 3, 1.6), (19, 11.8, 3.4, 1.5), (-13, 20.6, 1.4, 1.8), (13.2, 20, 1.5, 1.6), (4.4, 21.6, 1.3, 1.1))]
def court():      # the three golden towers; the origin is (166, -109) on the table
    out = [hull(*[cube((0, h / 2 + 1, 0), (9.4, h, 7.4)).moved(rot('y', -.2), (x - 166, 0, z + 109)) for x, z, h in ((168, -112, 46.), (154, -118, 38.), (176, -98, 32.))])]
    for (x, z, h), sd in zip(((168, -112, 46.), (154, -118, 38.), (176, -98, 32.)), (3, 5, 9)):
        q = [lit(rbox((0, .6, 0), (11.4, 1.2, 9.4), .12, 'granite'), .6), lit(plain(bx((0, 1.2 + h / 2, 0), (9.7, h, 7.7), 'goldd', skip=('-y',))), .6)]; R2 = np.random.default_rng(sd); nr = int(round((h - 1.2) / 1.53)); dy = (h - 1.0) / nr; on, off = [], []
        for ax, w, d, n in ((0, 10., 8., 7), (1, 8., 10., 6)):
            cw = (w - .5) / n
            for s in (-1, 1):
                M = (np.eye(3) if s > 0 else rot('y', PI)) @ np.eye(3) if ax == 0 else rot('y', s * PI / 2); row = lambda i: 1.5 + dy * i
                for i in range(nr):
                    floor = R2.random() < .16
                    for j in range(n): l = R2.random() < (.75 if floor else .10); (on if l else off).append(bx((-w / 2 + .25 + cw * (j + .5), row(i) + dy * .52, d / 2 - .08), (cw - .30, dy - .42, .02), 'lampw' if l else 'paneg', skip=('-x', '+x', '-y', '+y', '-z')).moved(M))
                q += [lit(plain(bx((-w / 2 + .25 + cw * j, 1.2 + h / 2, d / 2 - .02), (.26, h, .34), 'goldm', skip=('-y', '-z'))), .7).moved(M) for j in range(n + 1)] + [lit(plain(bx((0, row(i), d / 2 - .06), (w - .4, .26, .16), 'goldm', skip=('-z', '-x', '+x'))), .7).moved(M) for i in range(nr + 1)]
        q += [lit(plain(join(off)), .9), lit(col(join(on), (1, .78, .42)), 1), lit(rbox((0, h + 1.5, 0), (10.6, .7, 8.6), .1, 'goldm'), .7), lit(rbox((0, h + 2.7, 0), (6, 1.8, 4.4), .1, 'goldd'), .7), pillow(10.2, 8.2, .5, 5, 4, h).moved(t=(0, h + 1.82, 0)), pillow(5.8, 4.2, .4, 4, 3, h + 1).moved(t=(0, h + 3.58, 0)), bar((2, h + 3.5, 1), (2, h + 6.2, 1), .08, 'alu', 4), lit(ball((2, h + 6.3, 1), .28, 'lampr', 8, 5), 1), lit(rbox((0, 2.3, 4.05), (3.4, 2.2, .3), .06, 'mull'), .7), lit(bx((0, 2.2, 4.22), (2.8, 1.8, .05), 'lampw'), 1)]
        q += [lump(a, b, c, .8, e) for a, b, c, e in ((-5.9, .5, 1.1, 3), (3, 5.0, 2.6, 1.0), (5.9, -1.5, 1.0, 2.2))]; out += [p.moved(rot('y', -.2), (x - 166, 0, z + 109)) for p in q]
    return out
def coque():      # the sports hall: three shells of zinc on wooden arches, glazed and lit at the front; the origin is (86, 32) on the table
    out = [hull(*[lathe([(.6, .97), (.6 + .3 * .52 * R, .93), (.6 + .7 * .52 * R, .68), (.6 + .94 * .52 * R, .3), (.6 + .97 * .52 * R, 0)], 'mull', 24, 'y').moved(np.diag([R * .84, .80, R * .40])).moved(rot('y', a), (sx - 86 - R * .5 * sin(a), 0, sz - 32 - R * .5 * cos(a))) for sx, sz, R, a in ((104, 28, 11., -.35), (69, 29, 10., .4), (86, 37, 17., 0.))])]
    for sx, sz, R, a in ((104, 28, 11., -.35), (69, 29, 10., .4), (86, 37, 17., 0.)):
        q = []; n, m, e = 9, 4, 10; p0, p1 = PI - .22, TAU + .22; ph = np.linspace(p0, p1, n * m + 1); th = np.linspace(0, PI / 2, e + 1)
        def at(f, t, k=1.): return (-R * k * cos(f) * sin(t), .6 + .52 * R * k * cos(t), R * k * sin(f) * sin(t))
        bulge = lambda i: 1 - .055 * sin(PI * (i % m) / m) ** 1.0
        P = [[at(f, t, 1 - (1 - bulge(i)) * sin(t) ** .7) for i, f in enumerate(ph)] for t in th]; tint = lambda x, y, z: mix((.58, .67, .67), (.96, .98, 1.), np.clip(step(.30, .62, (y - .6) / (.52 * R) + .28 * wob(x * .45, 0 * x, z * .45, 1.)), 0, 1))
        q += [lit(sheet(P, 'zinc', up=(0, 1, 0), angle=40).tint(tint), .6), lit(plain(sheet([[(x * .985, y - .12, z * .985) for x, y, z in r] for r in P], 'beam', up=(0, -1, 0), angle=40)), .35)]
        q += [lit(tube([at(ph[i * m], t, 1.004) for t in np.linspace(.12, PI / 2, 9)], .16, 'zinc', 5).tint(tint), .7) for i in range(1, n)] + [lit(plain(tube([at(f, t, .995) for t in np.linspace(0, PI / 2, 9)], .34, 'beam', 6)), .7) for f in (p0, p1)]
        for f in (p0, p1): q.append(lit(rbox(at(f, PI / 2, 1.0), (1.3, 1.6, 1.3), .1, 'granite'), .7))
        Rg = R * .965; hy = lambda x: .52 * .97 * math.sqrt(max(Rg * Rg - x * x, 0)); X = np.linspace(-Rg, Rg, 25); g = lit(plain(sheet([[(x, .6 + hy(x) * k, .0) for x in X] for k in (0, .5, 1)], 'glowi', up=(0, 0, 1))), 1); g.C = np.repeat(np.array([[(1, .80, .50), (1, .74, .42), (1, .86, .60)][int(abs(v[0]) * 1.1 + v[1]) % 3] for v in g.V[g.F].mean(1)])[:, None], 3, 1); q.append(g)      # glass front
        q += [lit(rbox((x, .6 + hy(x) / 2, .08), (.26, hy(x), .30), .03, 'beam'), .8) for x in np.arange(-3, 3.1) * R / 4] + [lit(bx((x, .6 + hy(x) / 2, .06), (.10, hy(x), .12), 'mull'), .8) for x in (np.arange(-4, 4) + .5) * R / 4] + [lit(tube([(x, .6 + min(hy(x) * k, .52 * R * k * .93), .08) for x in np.linspace(-Rg * w, Rg * w, 13)], .09, 'mull', 4), .8) for k, w in ((.36, .93), (.68, .72))]
        q += [lit(lathe([(0, R + 1.6), (.3, R + 1.5), (.35, R + 1.0), (.6, R + .9), (.62, 0)], 'granite', 40, 'y', angle=30).moved(np.diag([1., 1, .66]), (0, 0, -R * .36)), .7)] + [lump(x * R, z * R, w, .7, d) for x, z, w, d in ((-1.06, -.25, 1.2, 2.4), (1.05, -.4, 1.2, 2.8), (.3, -1.03, 3.0, 1.1))]
        if R > 15: q += [lit(rbox((0, 2.1, .7), (5.6, 3.1, 1.4), .08, 'mull'), .7), pillow(5.6, 1.5, .3, 4, 2, 1.).moved(t=(0, 3.66, .75)), lit(rbox((0, .35, 2.2), (7, .5, 2.4), .06, 'granite'), .7), lit(text('SPORTSHAL', 1.15, 'lampw', (1, .84, .56), 7.6).moved(t=(0, 4.75, .5)), 1)] + [cbx((x, 2.05, 1.43), (1.15, 2.6, .05), 'lampl', (1, .86, .62), 1) for x in (-2, -.67, .67, 2)]
        out += [p.moved(rot('y', a), (sx - 86, 0, sz - 32)) for p in q]
    return out


# ------------------------------------------------------------------ small things
def streetlamp(): return [lathe([(0, .30), (.35, .26), (.45, .12), (3.95, .09), (4.1, .24)], 'yeld', 6, 'y'), lit(ball((0, 4.5, 0), .46, 'lampw', 8, 5), 1), lit(ball((0, 4.76, 0), 1, 'snow', 7, 2, (.42, .30, .42), 0), .8), lump(.05, 0, .55, .22, .5, n=6)]
def snowball():      # radius 1 about the origin
    p = ball((0, 0, 0), 1, 'snow', 16, 10); d = p.V / np.linalg.norm(p.V, axis=1)[:, None]; r = 1 + .06 * wob(d[:, 0] * 4, d[:, 1] * 4, d[:, 2] * 4, 1.) + .03 * wob(d[:, 0] * 9, d[:, 1] * 9, d[:, 2] * 9, 1.); q = smooth_part(d * r[:, None], p.F, 'snow', 60); return [lit(q.tint(lambda x, y, z: mix((.80, .87, .97), (1, 1, 1), step(-.6, .5, wob(x * 5, y * 5, z * 5, 1.)))), .8)]


PROPS = dict(valley=valley, parapet=parapet, house1=lambda: house(0), house2=lambda: house(1), house3=lambda: house(2), cottage1=lambda: cottage(0), cottage2=lambda: cottage(1), bridge=bridge, lift=lift, liftcab=liftcab, tram=tram, rails=rails, tramstop=tramstop, crosslight=crosslight, sculpture=sculpture, island=island, philharmonie=philharmonie, mudam=mudam, court=court, coque=coque, streetlamp=streetlamp, snowball=snowball, cone=cone)
