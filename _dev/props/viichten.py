"""Viichten Advent: Vianden castle on its rock, town houses under snow, chairlift, calendar doors with chocolate behind them, snow ramp, slalom flags, snowball. In table units (about 1 cm)."""
from xmas import *
import xmas, grund
from grund import town, cottage, shop, slates
from slippers import tri
from toybox import extr, cap, chain
MAT.update(plv=((.94, .89, .78), .9, 0, 0, 22), quov=((.76, .69, .58), .88, 0, 0, 26), rockv=((.47, .44, .41), .92, 0, 0, 26), slatev=((.27, .31, .38), .6, 0, .1, 0), cardv=((.96, .94, .88), .82, 0, 0, 0), inkv=((1, 1, 1), .5, 0, .25, 0), trayv=((.95, .74, .33), .26, .85, .3, 0), chocv=((.36, .19, .10), .30, 0, .6, 0),
           mastv=((.60, .64, .70), .42, .6, 0, 0), ropev=((.12, .12, .13), .5, .4, 0, 0), coatv=((1, 1, 1), .6, 0, .15, 1), coatf=((.95, .72, .16), .6, 0, .15, 0), pantv=((.12, .13, .18), .7, 0, 0, 0), helm=((.94, .94, .95), .25, 0, .8, 0), seatv=((.80, .10, .13), .35, 0, .6, 0), packed=((.95, .97, 1.0), .75, 0, 0, 31), dye=((.16, .42, .86), .8, 0, 0, 0), polev=((.86, .12, .14), .35, 0, .6, 0), clothv=((1, 1, 1), .75, 0, 0, 0), warnv=((1, .52, .14), .80, 0, 0, 20), holev=((.07, .045, .035), .95, 0, 0, 0))
SNOW, CREAM, STN, SL = (.95, .97, 1.), np.array(MAT['plv'][0]), np.array(MAT['quov'][0]), np.array(MAT['slatev'][0]); I3 = np.eye(3); _n = [0]
_win = grund.win


def winl(w, h, *a, **k):      # windows at night: three in five are lit
    _n[0] += 1; out = _win(w, h, *a, **k); on = (_n[0] * 7) % 5 < 3
    return [lit(col(p.moved(mat='lampl'), (1, .74, .36) if i == 0 else (1, .86, .55)), 1) if on and p.mat == 'glass' else p for i, p in enumerate(out)]
grund.win = winl


def lwin(w, h, arch=True, c=(1, .72, .34)):      # large lit window with stone frame and cross bars, faces +Z on z = 0
    k = .30; n = ('-z', '-x', '+x', '-y', '+y'); q = lambda c_, s, m, cl, sk=n, l=.7: lit(col(bx(c_, s, m, skip=sk), cl), l); out = [q((0, 0, .04), (w, h, .02), 'lampl', c, l=1)]
    out += [q((e * (w / 2 + k / 2), 0, .12), (k, h, .24), 'quov', STN, ('-z', '-y', '+y')) for e in (-1, 1)] + [q((0, -h / 2 - .14, .18), (w + .9, .28, .36), 'quov', STN, ('-z', '-y')), q((0, 0, .09), (.13, h, .06), 'cardv', (.90, .86, .76)), q((0, h * .1, .09), (w, .13, .06), 'cardv', (.90, .86, .76)), lit(ball((0, -h / 2, .24), 1, 'snow', 7, 2, (w / 2 + .3, .18, .16), 0), .8)]
    if arch:
        P = [(-w / 2 - k, 0), (w / 2 + k, 0)] + [((w / 2 + k) * cos(a), .62 * w * sin(a) + k * sin(a)) for a in np.linspace(0, PI, 9)[1:-1]]; Q = [(x * (w / 2) / (w / 2 + k), y * .78) for x, y in P]
        out += [lit(col(extr(P, 0, .22, 'quov'), STN), .7).moved(t=(0, h / 2, 0)), lit(col(extr(Q, 0, .25, 'lampl'), c), 1).moved(t=(0, h / 2, 0)), q((0, h / 2 + .25 * w, .27), (.13, .5 * w, .05), 'cardv', (.90, .86, .76))]
    else: out.append(q((0, h / 2 + .14, .14), (w + .6, .28, .28), 'quov', STN, ('-z',)))
    return out


def at(parts, x, y, z, a=0.): return [p.moved(rot('y', a), (x, y, z)) for p in parts]


def capped(p, lim=.70, c=SNOW):      # what faces up lies under snow
    n = p.N.mean(1); n /= np.linalg.norm(n, axis=1)[:, None] + 1e-9
    if p.C is None: p.C = np.tile(np.array(MAT[p.mat][0]), (len(p.F), 3, 1))
    p.C[n[:, 1] > lim] = c; return p


# ------------------------------------------------------------------ castle: middle at the origin, front +Z, 100 x 24, top at 37
def wallb(x, z, w, d, y0, y1, k=1., q=True, corners=((-1, 1), (1, 1))):
    out = [lit(bx((x, (y0 + y1) / 2, z), (w, y1 - y0, d), 'plv', skip=('-y',)).tint(lambda X, Y, Z: CREAM[None] * (k * (.78 + .24 * step(y0, y0 + 8, Y)))[:, None]), .6)]
    if q: out += [lit(col(bx((x + sx * (w / 2 - (.55 if i % 2 else .35) + .08), y0 + .6 + i * 1.2, z + sz * (d / 2 - (.35 if i % 2 else .55) + .08)), (1.1 if i % 2 else .7, 1.12, .7 if i % 2 else 1.1), 'quov', skip=('-y', '+y')), STN * (.92 + .16 * ((i * 3) % 4) / 3)), .7) for sx, sz in corners for i in range(int((y1 - y0) / 1.2))]
    return out


def slatecone(r0, y0, r1, y1, rows=7, n=20, sq=False, seed=3, sag=.95, snow=.45):      # slated roof, round or four-sided, snow on the upper part
    rg = np.random.default_rng(abs(seed)); u = lambda t: np.array([sin(t), 0, cos(t)]) / (max(abs(sin(t)), abs(cos(t))) if sq else 1); V, F, C = [], [], []; R = lambda a: r1 + (r0 - r1) * (1 - a) ** sag; ph = PI / 4 if sq else 0
    for i in range(rows):
        a, b = i / rows, (i + 1) / rows; ya, yb = y0 + (y1 - y0) * a, y0 + (y1 - y0) * b; m = n if sq else max(8, n - (0 if r1 else 2 * i))
        for j in range(m):
            t0, t1 = [ph + (j + (0 if sq else .5 * (i % 2)) + e) / m * TAU for e in (.02, .98)]; o = len(V); V += [u(t0) * (R(a) + .14) + [0, ya - .06, 0], u(t1) * (R(a) + .14) + [0, ya - .06, 0], u(t1) * R(b) + [0, yb, 0], u(t0) * R(b) + [0, yb, 0]]; F += [[o, o + 1, o + 2], [o, o + 2, o + 3]]; q = SL * rg.uniform(.72, 1.28); C += [q * .85, q * .85, q * 1.1, q * 1.1]
    p = smooth_part(V, F, 'slatev', 12); p.C = np.clip(np.array(C)[p.F], 0, 1); p.lit = .6; m = 24 if sq else 32; T = np.linspace(0, TAU, m + 1) + ph
    rows_ = [[tuple(u(t) * max(r - .12, 0) + [0, y, 0]) for t in T] for r, y in ((r0, y0 - .06), (R(.5), (y0 + y1) / 2), (r1, y1 - .1))]; out = [lit(col(outward(rows_, 'slatev', y0), SL * .4), .3), p]
    if snow:
        e = [1 - snow - .10 * sin(3 * t + seed) - .07 * sin(7 * t + 2 * seed) for t in T]; e[-1] = e[0]
        rows_ = [[tuple(u(t) * (R(a + (1 - a) * k) + h) + [0, y0 + (y1 - y0) * (a + (1 - a) * k) + h, 0]) for t, a in zip(T, e)] for k, h in ((0, .04), (.03, .30), (.35, .36), (.7, .30), (.96, .22), (1, .30))]
        out.append(lit(outward(rows_, 'snow', y0, 60).tint(lambda x, y, z: mix((.86, .91, .99), (.99, 1, 1), step(y0, y1, y))), .7))
    return out


def outward(rows_, mat, y0=0., ang=38):
    s = grid_part(rows_, mat, ang); f = s.V[s.F]; return s if (np.cross(f[:, 1] - f[:, 0], f[:, 2] - f[:, 0]) * (f.mean(1) - [0, y0, 0])).sum() > 0 else grid_part(rows_, mat, ang, True)


def rounded(r, y0, y1, n=20, k=1.): return lit(lathe([(y0, r * 1.10), (y0 + 2.5, r * 1.02), (y1 - 1.0, r), (y1 - .9, r + .28), (y1, r + .34), (y1, 0)], 'plv', n, 'y').tint(lambda X, Y, Z: CREAM[None] * (k * (.78 + .24 * step(y0, y0 + 8, Y)))[:, None]), .6)
def finial(y, h=2.2): return [ball((0, y + .25, 0), .36, 'gilt', 8, 6), lit(tube([(0, y, 0), (0, y + h, 0)], .08, 'gilt', 4), .7), lit(ball((0, y + h, 0), .15, 'gilt', 6, 4), .8)]


def merlons(x0, x1, y, z, along='x', w=1.35, g=1.25):
    n = max(1, int(round((abs(x1 - x0) + g) / (w + g)))); out = []
    for i in range(n):
        c = x0 + (i + .5) / n * (x1 - x0); s = (w, 1.7, 1.0) if along == 'x' else (1.0, 1.7, w); p = (c, y + .85, z) if along == 'x' else (z, y + .85, c); out += [lit(col(bx(p, s, 'plv', skip=('-y', '+y')), CREAM * .95), .65), lit(col(bx((p[0], y + 1.80, p[2]), (s[0] + .18, .26, s[2] + .18), 'snow'), SNOW), .8)]
    return out


def roofsnow(w, d, h, rh, over=.5, cover=.72, tris=420, seed=1., y=.16):      # snow on a gable roof, ridge along X; leaves the lower slates bare
    out = []; th = math.atan2(rh, d / 2); L = (d / 2 + over) / cos(th)
    for s in (-1, 1):
        g = max(.13, w / 90); f = Field((-w / 2 - .3, w / 2 + .3), (-.3, 1.3), (-.6, L + .3), g); e = L * cover + .5 * np.sin(f.X * 1.1 + seed + s) + .35 * np.sin(f.X * 2.7 + 2 * seed); t = .36 + .16 * wob(f.X * .9 + 7 * seed, 0 * f.Y, f.Z + s, 1.); dd = smax(np.abs(f.Y - t / 2 + .15) - t / 2 - .15, np.maximum(np.abs(f.X) - w / 2, np.maximum(-.3 - f.Z, (f.Z - e) * .8)), .4)
        p = lit(solid(f, dd, 'snow', tris, sym=False, longest=max(2.6, w / 9), hard=60).tint(lambda x, y_, z: mix((.86, .91, .99), (.99, 1, 1), step(.0, .5, y_))), .6).moved(np.diag([1, 1, s * 1.])); out.append(p.moved(rot('x', s * th), (0, h + rh + y, 0)))
    return out


def slateroof(w, d, h, rh, rows=8, per=30, seed=5, over=.5):      # slates, ridge along X
    th = math.atan2(rh, d / 2); L = (d / 2 + over) / cos(th); out = []
    for e in (-1, 1): M = rot('y', -PI / 2 * e) @ rot('z', -th); T = (0, h + rh + .10, 0); out += [lit(col(bx((L / 2, -.14, 0), (L, .24, w), 'slatev', skip=('-x',)), SL * .45), .5).moved(M, T), lit(slates(L, -w / 2, w / 2, rows, per, seed + e, M, T), .6)]
    return out


def stepgable(x, d, h, rh, n=6, t=1.3):      # crow-stepped gable end, thickness t along X
    out = []
    for k in range(n):
        y0 = h - .6 + (rh + 1.2) * k / n; hh = (rh + 1.2) / n; dd = (d + 1.0) * (1 - k / (n + .25)); out += [lit(col(bx((x, y0 + hh / 2, 0), (t, hh + .02, dd), 'plv', skip=('-y',)), CREAM * (.93 + .02 * k)), .6)]
        e = (d + 1.0) / (n + .25) / 2 if k < n - 1 else dd / 2
        out += [lit(rbox((x, y0 + hh + .16, s * (dd / 2 - e / 2)), (t + .35, .42, e + .25), .16, 'snow'), .75) for s in (-1, 1)]
    return out


def rockbed():
    f = Field((-54, 54), (-.6, 8), (-14.5, 15.5), .55); e = (np.abs(f.X / 53) ** 5 + np.abs((f.Z - .5) / 14.2) ** 5) ** .2 + .07 * wob(f.X * .30, 0 * f.Y, f.Z * .30, 1.) + .035 * wob(f.X * .9, f.Y * .8, f.Z * .9, 1.); r_ = step(1.03, .86, e); H = 4.1 * r_ + .45 * r_ * wob(f.X * .5, 0 * f.Y, f.Z * .5, 1.1) - 1.6 * step(1.0, 1.06, e); d = (f.Y - H) * .55 + .20 * step(0, .5, r_) * wob(f.X * 1.3, f.Y * 1.7, f.Z * 1.3, 1.); d = np.maximum(d, -.4 - f.Y)
    p = cut_base(solid(f, d, 'rockv', 3400, sym=False, longest=7, hard=40), -.25).tint(lambda x, y, z: np.array(MAT['rockv'][0])[None] * (.72 + .30 * step(0, 4, y) + .16 * wob(x, y * 2, z, .6))[:, None]); return [lit(capped(p, .80), .35)]


def castle():
    out = rockbed()
    # the palace: two floors of lit windows, slate roof with dormers, stepped gables
    x, w, d, h, rh = -8., 40., 13., 18., 9.; out += wallb(x, 0, w, d, 2.5, h) + at(slateroof(w - 1.6, d, h, rh, 9, 46, 11) + roofsnow(w - 1.6, d, h, rh, .5, .60, 700, 1.3), x, 0, 0) + [q for s in (-1, 1) for q in stepgable(x + s * (w / 2 + .2), d, h, rh)]
    out += [q for i in range(6) for q in at(lwin(1.9, 3.1), x - 16 + i * 6.4, 13.4, d / 2)] + [q for i in range(7) for q in at(lwin(1.15, 1.7, False, (1, .64, .28)), x - 16.5 + i * 5.5, 7.8, d / 2)] + [lit(col(bx((x, 10.4, d / 2 + .1), (w, .35, .3), 'quov', skip=('-z',)), STN), .7), lit(col(bx((x, h - .25, d / 2 + .2), (w, .5, .5), 'quov', skip=('-z',)), STN), .7)]
    out += [q for s in (-1, 1) for y, z in ((13, -2.8), (13, 2.8), (20.6, 0)) for q in at(lwin(1.2, 2.0), x + s * (w / 2 + (.85 if y > 18 else .0)), y, z, s * PI / 2)] + [q for i in range(6) for q in at(lwin(1.4, 2.2, False), x + 16 - i * 6.4, 13, -d / 2, PI)]
    for i in range(5): out += [p.moved(I3 * 1.65, (x - 14 + i * 7, h + 1.4, d / 2 - .55)) for p in grund.dorm(0, 0, 0, 2.6)] + [lit(ball((x - 14 + i * 7, h + 4.15, d / 2 - 1.9), 1, 'snow', 8, 3, (1.4, .5, 2.0), 0), .7)]
    for xx in (-19., 1.): out += [lit(col(bx((xx, h + rh + .4, -1.6), (2.0, 4.6, 1.7), 'plv'), CREAM * .86), .6), lit(rbox((xx, h + rh + 2.85, -1.6), (2.5, .5, 2.2), .2, 'snow'), .8)]
    # the chapel: ten sides, tall windows, buttresses, two-stage roof
    cx = 22.; ap = 7. * cos(PI / 10); out += [lit(lathe([(2.5, 7.3), (17.2, 7.0), (17.3, 7.5), (17.8, 7.6), (17.8, 0)], 'plv', 10, 'y', (cx, 0, 0), angle=20, a0=PI / 10, a1=TAU + PI / 10).tint(lambda X, Y, Z: CREAM[None] * (.78 + .24 * step(3, 11, Y))[:, None]), .6)]
    for i in range(10):
        a = i * TAU / 10; b = a + PI / 10
        if sin(a) > -.35: out += at(lwin(1.35, 7.0, True, (1, .66, .30)), cx + (ap + .05) * cos(a), 9.8, (ap + .05) * sin(a), PI / 2 - a)
        out += [lit(col(bx((0, 0, 0), (1.0, 12.4, 1.5), 'quov', skip=('-y',)), STN), .6).moved(rot('y', PI / 2 - b), (cx + 7.3 * cos(b), 8.6, 7.3 * sin(b))), lit(ball((cx + 7.4 * cos(b), 14.8, 7.4 * sin(b)), .75, 'snow', 6, 3, (1, .6, 1), 0), .8)]
    out += at(slatecone(8.0, 17.8, 4.5, 21.0, 3, 26, seed=4, sag=1., snow=.5) + [lit(col(lathe([(20.6, 4.5), (24.0, 4.4), (24.1, 4.8), (24.4, 4.9)], 'plv', 10, 'y', angle=20), CREAM), .65)] + slatecone(5.4, 24.3, 0, 33.5, 7, 20, seed=6) + finial(33.4) + [q for i in range(5) for q in at(lwin(.9, 1.7), 4.25 * cos(i * PI / 5 + .31), 22.6, 4.25 * sin(i * PI / 5 + .31), PI / 2 - i * PI / 5 - .31)], cx, 0, 0)
    # the white tower with four bartizans
    tx, tz = 36., -1.; out += wallb(tx, tz, 9, 9, 2.5, 26.5, 1.04) + at([lit(col(bx((0, 26.8, 0), (10.2, 1.0, 10.2), 'quov'), STN), .7)] + slatecone(5.3, 27.2, 0, 37.2, 8, 16, True, 9), tx, 0, tz)
    out += [q for sx in (-1, 1) for sz in (-1, 1) for q in at([lit(lathe([(20.6, .2), (22.0, 1.35), (26.8, 1.35), (26.9, 1.6), (27.1, 1.6)], 'plv', 12, 'y'), .65)] + slatecone(1.75, 27.0, 0, 31.4, 5, 12, seed=8) + finial(31.2, 1.1), tx + sx * 4.6, 0, tz + sz * 4.6)] + [q for y in (9, 15, 21.5) for q in at(lwin(1.3, 2.1), tx, y, tz + 4.5) + at(lwin(1.1, 1.9), tx + 4.5, y, tz, PI / 2)]
    # round towers in the west, a wing between them and the palace, another one between the chapel and the tower
    for rx, rz, r, y0, y1, yt, ys in ((-36., 1., 4.5, 2., 22., 31.5, (9., 16.)), (-45.5, 6.5, 3.4, 1.2, 14.5, 21.5, (9.,))): out += at([rounded(r, y0, y1)] + slatecone(r + .75, y1 + .05, 0, yt, 7, 20, seed=int(-rx)) + finial(yt - .1) + [q for y in ys for a in (PI / 2, PI / 2 + 1.1, PI / 2 - 1.1) for q in at(lwin(.95, 1.8), r * cos(a), y, r * sin(a), PI / 2 - a)], rx, 0, rz)
    for x0, w_, h_ in ((-30.6, 6.2, 12.5), (30.0, 6.0, 11.5)): out += wallb(x0, .5, w_, 8, 2.5, h_, .97, False) + at(slateroof(w_, 8, h_, 4.6, 5, 8, 21) + roofsnow(w_, 8, h_, 4.6, .5, .7, 200, x0), x0, 0, .5) + [q for y in (7.4, 10.4) for q in at(lwin(1.1, 1.5, False), x0, y - (1 if x0 > 0 else 0), 4.5)]
    # curtain wall with walk and battlements, three bastions, the gate with its two turrets
    z1 = 11.; wal = lambda a, b: [lit(col(bx(((a + b) / 2, 4.6, z1), (b - a, 6.6, 1.5), 'plv', skip=('-y',)), CREAM * .88), .5), lit(col(bx(((a + b) / 2, 7.95, z1), (b - a, .24, 1.9), 'snow'), SNOW), .8)] + merlons(a, b, 8.0, z1 + .35) + [lit(col(bx((q, 5.2, z1 + .77), (.35, 1.7, .06), 'holev', skip=('-z',)), (.05, .05, .07)), 1) for q in np.arange(a + 2.4, b - 1.5, 5.2)]
    out += wal(-42.5, 25.4) + wal(34.6, 48.6) + [lit(col(bx((48.6, 4.6, 2), (1.5, 6.6, 18), 'plv', skip=('-y',)), CREAM * .88), .5)] + merlons(-6, 11, 8.0, 48.9, 'z')
    for x_, rr in ((-22., 2.9), (4., 2.9), (48.4, 3.0)): out += at([rounded(rr, .8, 9.6, 18, .95)] + slatecone(rr + .6, 9.65, 0, 14.6, 5, 16, seed=int(x_) + 30) + finial(14.5, 1.3) + at(lwin(.6, 1.3, False), 0, 6.4, rr + .02), x_, 0, z1)
    gx = 30.; out += [q for s in (-1, 1) for q in at([rounded(2.0, .6, 11.8, 14, 1.0)] + slatecone(2.5, 11.85, 0, 17.0, 5, 14, seed=5 + s) + finial(16.9, 1.2) + at(lwin(.6, 1.3, False), 0, 8.2, 2.0), gx + s * 3.6, 0, z1)] + [lit(col(bx((gx, 8.6, z1), (5.4, 3.2, 2.2), 'plv'), CREAM * .92), .6)] + merlons(gx - 2, gx + 2, 10.2, z1 + .6)
    A = [(-1.7, 0), (1.7, 0), (1.7, 3.6)] + [(1.7 * cos(a), 3.6 + 1.7 * sin(a)) for a in np.linspace(.3, PI - .3, 7)] + [(-1.7, 3.6)]
    out += [lit(col(bx((gx, 5.0, z1 + .2), (5.2, 7.4, 1.4), 'plv', skip=('-y',)), CREAM * .92), .6), lit(col(extr([(a * 1.25, b * 1.10) for a, b in A], 0, .2, 'quov'), STN), .7).moved(t=(gx, 2.0, z1 + .9)), lit(col(extr(A, 0, .30, 'timberd'), (.30, .19, .12)), .8).moved(t=(gx, 2.0, z1 + .9))] + [lit(col(bx((gx + q * .8, 4.2, z1 + 1.22), (.12, 4.0, .06), 'iron2'), (.12, .12, .13)), .9) for q in (-1.4, -.7, 0, .7, 1.4)] + [lit(ball((gx + s * 2.0, 5.6, z1 + 1.6), .34, 'lampl', 8, 5), 1) for s in (-1, 1)]
    # courtyard under snow, small firs on the rock
    out += [lit(col(bx((0, 3.9, 8), (90, .3, 7), 'snow'), (.90, .94, 1.)), .7)] + [lit(ball((x_, 4.0, z_), 1, 'snow', 10, 3, (a, .8, b), 0), .7) for x_, z_, a, b in ((-28, 8.6, 5, 1.4), (-9, 9, 6, 1.2), (14, 9.2, 3, 1.1), (41, 6, 3, 2.2))]
    for x_, z_, s in ((-49, 1, .34), (-50.5, 4.5, .27), (-41, -5, .40), (-33, -8.5, .36), (12, -9.5, .30), (29, -9.6, .36), (45, -7, .38), (43.5, 5.5, .30), (-16, 9.2, .22), (11, 9.0, .20)): out += [p.moved(I3 * s, (x_, 2.6 if abs(z_) < 9 and abs(x_) < 47 else 1.6, z_)) for p in firlow()]
    return out


# ------------------------------------------------------------------ town: two houses side by side, 14 x 10, front +Z
def pair(k):
    _n[0] = k * 3; A = [lambda: town(k), lambda: town(1), lambda: shop(0)][k](); ha, rha = (8.6, 3.6) if k < 2 else (8.4, 3.8); B = [lambda: cottage(0), lambda: shop(1), lambda: cottage(1)][k](); hb, rhb, db = ((5.8, 3.5, 7.), (8.4, 3.8, 8.), (5.8, 3.5, 7.))[k]; ca, cb = (((.96, .84, .62), (.92, .66, .56)), ((.74, .83, .80), (.97, .93, .84)), ((.97, .93, .86), (.96, .80, .52)))[k]; out = []
    if k != 1:      # timber framing on the upper floors
        dk = (.33, .20, .13); z = (8. if k == 2 else 7.) / 2 + .05; h_ = ha if k == 2 else hb; T = []; y0 = 3.95 if k == 2 else 3.2
        for y in (y0, h_ - .18, (y0 + h_) / 2 + (.6 if k == 2 else .85)): T.append(bx((0, y, z), (8.42, .26, .14), 'timberd', skip=('-z',)))
        for x_ in (-4.08, -1.38, 1.38, 4.08): T.append(bx((x_, (y0 + h_) / 2, z), (.26, h_ - y0, .13), 'timberd', skip=('-z',)))
        for x_, s in ((-3.7, 1), (3.7, -1)): T.append(bx((x_, y0 + .75, z), (.2, 1.7, .12), 'timberd', rot('z', s * .5), ('-z',)))
        T = [lit(col(p, dk), .7) for p in T]
        if k == 2: A += T
        else: B += T
    sa, sb = np.diag([7.5 / 8.4, 1.06, 1.22]), np.diag([6.4 / 8.4, 1.04, 9.4 / db]); A += roofsnow(8.6, 8., ha, rha, .42, .70, 260, k + 1); B += roofsnow(8.6, db, hb, rhb, .42, .70, 260, k + 5)
    for q, M, x_, c in ((A, sa, -3.25, ca), (B, sb, 3.75, cb)):
        for p in q:
            if p.mat == 'wall': p = p.moved(I3, mat='plv'); p.C = np.clip((np.ones((len(p.F), 3, 3)) if p.C is None else p.C) * c, 0, 1); p.lit = .6
            out.append(p.moved(M, (x_, 0, 0)))
    s = 1 if k % 2 else -1; out += [lit(ball((x_, 0, z_), 1, 'snow', 10, 3, (a, .55, b), 0), .7) for x_, z_, a, b in ((-5.6, 5.1, 1.7, .8), (1.0, 5.2, 1.5, .8), (6.4, 5.0, .9, .9), (-7.0, -1, .8, 3.2), (7.0, .6, .8, 3.0), (0, -5.0, 6, .9))]
    # a small lit fir at the wall
    return out + [q_.moved(I3 * .20, (s * 6.0, 0, 6.0)) for q_ in firlow()] + [lit(ball((s * 6.0 + .75 * cos(i * 2.4) * (1 - i / 14), .75 + i * .24, 6.0 + .95 * sin(i * 2.4) * (1 - i / 14)), .13, 'lampl', 5, 3), 1) for i in range(11)]


# ------------------------------------------------------------------ chairlift: rope at y = 24, the two ropes 3.3 left and right of the mast; the line runs along X
def mastv(y=24., arm=True):
    out = [lathe([(0, 1.7), (.7, 1.6), (.9, 1.1)], 'stonex', 14, 'y'), lathe([(.8, .85), (12, .62), (y - .3, .48), (y - .2, 0)], 'mastv', 12, 'y'), lit(ball((0, .55, 0), 1, 'snow', 12, 3, (2.4, .8, 2.2), 0), .7)]
    out += [lit(tube([(-.95, 1.5, s * .3), (-.72, y - 1.5, s * .3)], .06, 'ropev', 4), .6) for s in (-1, 1)] + [lit(bx((-.95 + .23 * (q - 1.5) / (y - 3), q, 0), (.08, .08, .6), 'ropev'), .6) for q in np.arange(2.2, y - 1.6, 1.0)]
    if arm:
        out += [rbox((0, y - .75, 0), (.7, .6, 8.4), .15, 'mastv'), lit(rbox((0, y - .32, 0), (.9, .3, 6.3), .14, 'snow'), .8), tube([(0, y - 3.6, .1), (0, y - .9, 2.8)], .17, 'mastv', 5), tube([(0, y - 3.6, -.1), (0, y - .9, -2.8)], .17, 'mastv', 5)]
        for s in (-1, 1): out += [rbox((0, y - .45, s * 3.65), (3.6, .22, .10), .04, 'seatv')] + [disc(.34, .20, 'ropev', 10, 'z', (q, y - .38, s * 3.3)) for q in (-1.5, -.5, .5, 1.5)]
    return out


def station():      # valley or mountain station: timber hut round the foot, the large rope wheel on top
    y = 24.; out = mastv(y, False)[:2]; brd = lambda c, s, k=1., m='timber': lit(col(rbox(c, s, .05, m), np.array(MAT[m][0]) * k), .55)
    for i in range(5): k = .88 + .24 * ((i * 7) % 5) / 5; out += [brd((s * 2.7, .55 + i * .95, 0), (.3, .92, 5.4), k) for s in (-1, 1)] + [brd((0, .55 + i * .95, -2.6), (5.4, .92, .3), k * .97)] + ([brd((s * 2.05, .55 + i * .95, 2.6), (1.3, .92, .3), k) for s in (-1, 1)] if i < 4 else [brd((0, .55 + i * .95, 2.6), (5.4, .92, .3), k)])
    out += [lit(col(bx((0, 2.1, 2.45), (2.8, 3.6, .1), 'lampl', skip=('-z',)), (1, .62, .28)), 1), rbox((0, 1.9, 2.72), (3.0, .22, .8), .06, 'timberd'), lit(col(rbox((0, 6.0, 2.95), (4.6, 1.15, .2), .08, 'inkv'), (.80, .10, .13)), .6), lit(text('VEIANEN', .95, 'cardv', (.98, .96, .90), 3.9).moved(t=(0, 6.0, 3.08)), 1)] + [rbox((s * 2.6, 2.5, q * 2.5), (.45, 5, .45), .06, 'timberd') for s in (-1, 1) for q in (-1, 1)]
    out += [rbox((0, 5.75, s * 1.75), (6.8, .3, 4.0), .06, 'timberd', M=rot('x', s * .42)) for s in (-1, 1)] + roofsnow(6.7, 5.6, 4.85, 1.55, .75, .97, 260, 2., .28) + [lit(ball((x_, 0, z_), 1, 'snow', 9, 3, (a, .6, b), 0), .7) for x_, z_, a, b in ((-3, 2.6, 1.1, .8), (3, -1.2, .8, 2.0), (-2.9, -1.6, .8, 1.6), (0, -3, 2.4, .7))]
    out += [lathe([(-.5, .55), (-.45, 1.0), (.1, 1.0), (.15, .55)], 'seatv', 14, 'y', (0, y - .8, 0)), tube([(3.3 * cos(t), y, 3.3 * sin(t)) for t in np.linspace(0, TAU, 37)[:-1]], .19, 'mastv', 6, True), lit(lathe([(-.42, .5), (-.30, 1.0), (.2, .8), (.5, 0)], 'snow', 12, 'y', (0, y + .3, 0)), .8)] + [tube([(.4 * cos(t), y - .1, .4 * sin(t)), (3.25 * cos(t), y, 3.25 * sin(t))], .11, 'mastv', 5) for t in np.arange(8) * TAU / 8]
    return out + [rbox((0, 2.3, 0), (.10, 4.6, .34), .04, 'inkv').tint(lambda x, y_, z: np.tile((.12, .42, .78), (len(x), 1))).moved(rot('z', s * .10) @ rot('x', -.08), (3.05, 0, .6 + s * .5)) for s in (-1, 1)]


def chairv():      # hangs from the origin, moves along +X, two skiers; the coat at -Z in the instance's colour
    ink = lambda p, c: col(p, c); out = [rbox((0, -.05, 0), (.9, .30, .30), .1, 'ropev'), tube([(0, 0, 0), (0, -1.4, .0), (-.55, -2.5, 0), (-.75, -3.2, 0)], .11, 'mastv', 6, round_=.6), tube([(-.75, -3.2, -2.1), (-.75, -3.2, 2.1)], .10, 'mastv', 6)]
    for s in (-1, 1): out += [tube([(-.75, -3.2, s * 2.1), (-.75, -4.9, s * 2.1), (.6, -5.0, s * 2.1)], .10, 'mastv', 5, round_=.4), tube([(-.70, -3.9, s * 2.05), (.75, -3.85, s * 2.05)], .07, 'mastv', 5)]
    out += [rbox((-.05, -5.0, 0), (1.35, .20, 4.3), .09, 'seatv'), rbox((-.78, -4.05, 0), (.18, 1.35, 4.3), .08, 'seatv', M=rot('z', .12)), tube([(.75, -3.85, -2.05), (.75, -3.85, 2.05)], .08, 'mastv', 5)]
    for s, c in ((-1, 'coatv'), (1, 'coatf')):
        z = s * 1.0; out += [ball((-.18, -3.95, z), 1, c, 10, 7, (.50, .92, .62)), ball((-.02, -2.72, z), .44, 'helm', 10, 7), ball((.16, -2.80, z), .34, 'skinx', 8, 6), ink(rbox((.42, -2.70, z), (.14, .22, .52), .06, 'inkv'), (.12, .12, .16)), ink(tube([(-.05 + .40 * cos(t), -3.16, z + .42 * sin(t)) for t in np.linspace(0, TAU, 9)[:-1]], .13, 'inkv', 5, True), (.86, .12, .16) if s > 0 else (.95, .94, .90))]
        for q in (-1, 1): out += [tube([(-.1, -4.72, z + q * .28), (.72, -4.70, z + q * .30), (.86, -5.75, z + q * .30)], [.27, .25, .20], 'pantv', 7, round_=.25), ink(rbox((.98, -5.95, z + q * .30), (.62, .36, .30), .1, 'inkv'), (.16, .16, .18)), tube([(-.1, -3.45, z + q * .52), (.18, -4.05, z + q * .72), (.72, -3.92, z + q * .45)], [.21, .19, .15], c, 6, round_=.2), ball((.78, -3.90, z + q * .44), .17, 'pantv', 6, 4)]
        for q in (-1, 1): out.append(lit(ink(rbox((0, 0, 0), (3.7, .08, .24), .03, 'inkv', taper=lambda V: V + np.c_[0 * V[:, 0], .42 * np.clip(V[:, 0] - 1.3, 0, 9) ** 1.5, 0 * V[:, 0]]), (.10, .36, .80) if s < 0 else (.86, .16, .14)).moved(rot('z', -.06), (1.0, -6.17, z + q * .30)), .5))
    return out


# ------------------------------------------------------------------ the calendar's doors
def starflat(x, z, r, y, c, n=5, k=.45): return lit(col(tri([(x + r * (1 if i % 2 == 0 else k) * sin(i * PI / n), z - r * (1 if i % 2 == 0 else k) * cos(i * PI / n)) for i in range(2 * n)], y).moved(mat='cardv'), c), 1)


def door(num, c):      # flap in the road, 13 x 8.7, top at y = .1; the number reads from the south (+Z)
    L, D = 13., 8.7; c = np.array(c); R = rot('x', -PI / 2); out = [lit(col(rbox((0, 0, 0), (L, .14, D), .05, 'cardv'), (.96, .93, .86)), .9), lit(col(bx((0, .075, 0), (L - .10, .02, D - .10), 'inkv', skip=('-y',)), c), 1), lit(col(bx((0, -.075, 0), (L - .3, .02, D - .3), 'cardv', skip=('+y',)), (.90, .84, .70)), 1)]
    for s in (-1, 1): out += [lit(bx((x, .09, s * (D / 2 - .55)), (.62, .02, .22), 'cardv', skip=('-y',)), 1) for x in np.linspace(-L / 2 + .7, L / 2 - .7, 13)] + [lit(bx((s * (L / 2 - .55), .09, z), (.22, .02, .62), 'cardv', skip=('-y',)), 1) for z in np.linspace(-D / 2 + 1.2, D / 2 - 1.2, 7)]
    out += [lit(text(num, 7.2, 'cardv', c * .42, 7.4).moved(R, (.16, .092, .18)), 1), lit(text(num, 7.2, 'cardv', (.99, .97, .92), 7.4).moved(R, (0, .10, 0)), 1)]
    for s in (-1, 1): out += [starflat(s * 5.0, z, r, .095, (.97, .80, .36)) for z, r in ((-2.4, .62), (.2, .85), (2.5, .50))] + [starflat(s * 3.9, z, .32, .095, (.97, .93, .80)) for z in (-3.0, 3.1)]
    # torn perforation: little tabs of white card along the edges
    return out + [lit(bx((x, -.01, s * (D / 2 + .08)), (.34, .10, .22), 'cardv'), .9) for s in (-1, 1) for x in np.linspace(-L / 2 + .5, L / 2 - .5, 14)] + [lit(bx((s * (L / 2 + .08), -.01, z), (.22, .10, .34), 'cardv'), .9) for s in (-1, 1) for z in np.linspace(-D / 2 + .5, D / 2 - .5, 9)]


def frameglow(): L, D = 13., 8.7; return [lit(bx((0, .03, s * (D / 2 + .30)), (L + 1.2, .06, .62), 'warnv', skip=('-y',)), 1) for s in (-1, 1)] + [lit(bx((s * (L / 2 + .30), .03, 0), (.62, .06, D), 'warnv', skip=('-y',)), 1) for s in (-1, 1)]


def relief(P, h, mat, c=None, inset=.16):      # flat piece with a sloping edge: outline (x, z) star-shaped round its middle
    P = np.array(P, float); m = P.mean(0); G = [[(m[0] + (a - m[0]) * k, y, m[1] + (b - m[1]) * k) for a, b in np.r_[P, P[:1]]] for k, y in zip((1, 1 - inset * .35, 1 - inset, .0), (0, h * .7, h, h))]; p = grid_part(G, mat, 30); f = p.V[p.F]; p = p if np.cross(f[:, 1] - f[:, 0], f[:, 2] - f[:, 0])[:, 1].sum() > 0 else grid_part(G, mat, 30, True); return lit(p if c is None else col(p, c), .8)


def shape(kind, s):
    if kind == 'star': return [(s * (1 if i % 2 == 0 else .52) * sin(i * PI / 5), -s * (1 if i % 2 == 0 else .52) * cos(i * PI / 5)) for i in range(10)]
    if kind == 'heart': return [(s / 17 * 16 * sin(a) ** 3, -s / 17 * (13 * cos(a) - 5 * cos(2 * a) - 2 * cos(3 * a) - cos(4 * a))) for a in np.linspace(0, TAU, 25)[:-1]]
    H = [(0, -1), (.30, -.92), (.46, -.55), (.52, -.05), (.66, .38), (.92, .62), (.86, .78), (0, .80)] if kind == 'bell' else [(0, -1), (.42, -.42), (.24, -.40), (.62, .14), (.34, .16), (.80, .72), (.16, .72), (.16, .95)]
    return [(s * a, s * b) for a, b in H] + [(-s * a, s * b) for a, b in H[::-1][:-1] if a > 0]


def chocolate(kind, s, h=.75):
    out = [relief(shape(kind, s), h, 'chocv'), relief(shape(kind, s * .72), h * .24, 'chocv', (.44, .24, .13), .25).moved(t=(0, h - .02, s * (.03 if kind != 'star' else 0)))]
    return out + ([lit(ball((0, h * .5, s * .92), s * .16, 'chocv', 8, 5), .8)] if kind == 'bell' else [])


def pit(kind):      # what lies behind a door of the road: 13 x 8.7, the wall in the north lit, a gold tray with a chocolate
    L, D = 13., 8.7; q = lambda c, s, m, cl, l=1: lit(col(bx(c, s, m, skip=('-y',)), cl), l); out = [q((0, -.01, 0), (L, .02, D), 'holev', (.045, .03, .025)), q((0, .0, -D / 2 + .65), (L, .02, 1.3), 'cardv', (.50, .40, .30)), q((-L / 2 + .35, .0, .3), (.7, .02, D - .6), 'cardv', (.26, .20, .15)), q((L / 2 - .35, .0, .3), (.7, .02, D - .6), 'cardv', (.26, .20, .15))]
    return out + [q((0, .01, .75), (L - 2.4, .02, D - 2.7), 'trayv', (.62, .44, .16)), q((0, .02, .95), (L - 3.4, .02, D - 3.6), 'trayv', (.34, .22, .08))] + [p.moved(np.diag([1, .55, 1]), (0, .03, .85)) for p in chocolate(kind, 2.7)]


def window(kind):      # an opened door of the picture: 19 x 14.4, tray with a chocolate, the door folded back to the north
    L, D = 19., 14.4; q = lambda c, s, m, cl, l=1: lit(col(bx(c, s, m, skip=('-y',)), cl), l); out = [q((0, .0, 0), (L, .06, D), 'cardv', (.93, .90, .82)), q((0, .02, 0), (L - .5, .06, D - .5), 'holev', (.10, .07, .05)), q((0, .04, -D / 2 + 1.0), (L - .5, .05, 1.5), 'cardv', (.56, .45, .33)), q((0, .05, .45), (L - 2.2, .06, D - 2.7), 'trayv', (.80, .60, .24))]
    out += [lit(tube([(a * (L / 2 - 1.5), .14, .45 + b * (D / 2 - 1.75)) for a, b in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .20, 'trayv', 6, True), .9), q((0, .07, .45), (L - 4.0, .06, D - 4.4), 'trayv', (.62, .44, .16))] + [p.moved(t=(0, .12, .45)) for p in chocolate(kind, 4.7, .85)]
    F = [q((0, 0, -D / 2), (L - .1, .12, D - .1), 'cardv', (.95, .92, .84), .9)] + [starflat(x, -D / 2 + z, r, .075, c) for x, z, r, c in ((-6.8, -4.4, 1.0, (.86, .66, .26)), (6.8, -4.6, 1.1, (.86, .66, .26)), (-7.2, 4.2, .8, (.80, .16, .20)), (7.0, 4.3, .9, (.80, .16, .20)), (0, 4.9, .7, (.86, .66, .26)))] + [q((0, .015, -D / 2 + z), (w, .12, .42), 'cardv', (.32, .40, .62)) for z, w in ((-3.2, 8.6), (-1.7, 9.6), (-.2, 7.8), (1.3, 9.0), (2.8, 5.4))]
    return out + [p.moved(rot('x', .055), (0, .08, -D / 2 - .05)) for p in F]


# ------------------------------------------------------------------ snow ramp, flag, snowball
def kicker():      # rises from 0 at x = -4.5 to 2.4 at x = 4.5, 16 wide, falls off over .6; packed snow with groomed lines
    f = Field((-5.0, 5.7), (-.3, 2.9), (-8.5, 8.5), .13); y1 = 2.4 * (f.X + 4.5) / 9; d = np.maximum((f.Y - y1 + .035 * np.abs(np.sin(f.Z * 3.4))) * .96, np.maximum(f.X - 4.62 - .5 * (1 - f.Y / 2.4) - .07 * wob(f.Z * 2, f.Y * 2, 0 * f.X, 1.), np.abs(f.Z) - 8.05 - .10 * (1 - f.Y / 2.4) - .06 * wob(f.X * 2, f.Y * 2, 0 * f.Z, 1.))); d = np.maximum(d, -.05 - f.Y)
    p = lit(solid(f, d, 'packed', 1500, sym=False, longest=4, hard=40).tint(lambda x, y, z: mix((.80, .87, .97), (.97, .99, 1.), step(-.1, 1.2, y))), .55); out = [area(p, [lambda x, y, z: x - 3.75, lambda x, y, z: 4.25 - x, lambda x, y, z: y - (x + 4.5) * 2.4 / 9 + .16], MAT['dye'][0])]
    a = math.atan2(2.4, 9); out += [lit(col(bx((0, 0, 0), (1.5, .03, .34), 'inkv', rot('z', a), ('-y',)), (.84, .14, .18)), 1).moved(t=(x, 2.4 * (x + 4.5) / 9 + .03, s * 7.4)) for x in np.arange(-3.6, 3.5, 2.3) for s in (-1, 1)]
    return out + [lit(ball((x, y, z), 1, 'packed', 8, 4, (a_, b_, c_), -.5), .6) for x, y, z, a_, b_, c_ in ((5.3, 0, -6.0, .8, .6, 1.2), (5.5, 0, -1.8, .6, .5, .9), (5.4, 0, 3.4, .9, .6, 1.3), (5.3, 0, 7.3, .7, .5, .8), (3.0, .2, 8.3, 1.2, .9, .6), (1.0, 0, -8.4, 1.4, .8, .6), (4.0, 1.0, -8.2, .9, .9, .5))]


def slalom():      # flag beside the ramp: 6 high, cloth towards +X
    out = [lathe([(0, .26), (6.1, .19)], 'polev', 8, 'y'), ball((0, 6.2, 0), .27, 'cardv', 8, 5), lit(ball((0, 0, 0), 1, 'snow', 9, 3, (.95, .55, .9), 0), .8)]; w = lambda x: .20 * sin(x * 2.6) * x / 2.6
    for s in (1, -1):
        out.append(lit(col(sheet([[(.15 + 2.6 * i / 8, 5.95 - 1.7 * j / 4, w(2.6 * i / 8) + s * .012) for j in range(5)] for i in range(9)], 'clothv', up=(0, 0, s)), (.97, .77, .16)), .6))
        out.append(lit(col(sheet([[(.62 + 1.15 * i / 4, 5.1 + (1 - i / 4) * .58 * j, w(.47 + 1.15 * i / 4) + s * .035) for j in (-1, 0, 1)] for i in range(5)], 'clothv', up=(0, 0, s)), (.12, .22, .55)), .8))
    return out


def snowball():      # radius 1 round the origin, pressed by hand
    f = Field((-1.15, 1.15), (-1.15, 1.15), (-1.15, 1.15), .06); d = f.ball((0, 0, 0), 1.) + .045 * wob(f.X * 3, f.Y * 3, f.Z * 3, 1.); k = np.arange(9) + .5; y = 1 - 2 * k / 9; r = np.sqrt(1 - y * y); t = k * 2.39996
    for a in np.stack([r * np.cos(t), y, r * np.sin(t)], 1): d = smax(d, -(np.sqrt((f.X - a[0] * 1.32) ** 2 + (f.Y - a[1] * 1.32) ** 2 + (f.Z - a[2] * 1.32) ** 2) - .42), .14)
    return [lit(solid(f, d, 'packed', 420, sym=False, longest=None, hard=70).tint(lambda x, y, z: mix((.84, .90, .99), (.99, 1, 1), step(.90, 1.04, np.sqrt(x * x + y * y + z * z)))), .75)]


C4 = ((.76, .12, .19), (.12, .52, .34), (.18, .42, .84), (.88, .66, .16))
def big_first(f):      # parts in the order of area per triangle: the game lets only the first share of them throw a shadow (shadowShare)
    area = lambda p: np.linalg.norm(np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]]), axis=1).sum(); return lambda: sorted(f(), key=lambda p: -area(p) / len(p.F))


PROPS = dict(castle=big_first(castle), houses1=big_first(lambda: pair(0)), houses2=big_first(lambda: pair(1)), houses3=big_first(lambda: pair(2)), mast=mastv, station=station, chair=big_first(chairv), door1=lambda: door('6', C4[0]), door2=lambda: door('13', C4[1]), door3=lambda: door('20', C4[2]), door4=lambda: door('24', C4[3]), doorglow=frameglow, pit1=lambda: pit('star'), pit2=lambda: pit('bell'), pit3=lambda: pit('fir'), pit4=lambda: pit('heart'),
             window1=lambda: window('fir'), window2=lambda: window('bell'), window3=lambda: window('heart'), window4=lambda: window('star'), kicker=kicker, slalom=slalom, snowball=snowball)
