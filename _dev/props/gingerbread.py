"""Gingerbread Village: houses and church, sugar firs, figures, candy canes, sweets, wreath, Christmas tree, cake, nutcracker, stollen, toy train. In table units (about 1 cm)."""
from vh_lib import *
from garden import mix, lay, step, wob, grey, sheet, join, cut_base, align, sphere_pts
RNG = np.random.default_rng(24); U = RNG.uniform; pick = lambda L: L[int(RNG.integers(len(L)))]
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 20 glowing, 28 wood along X, 30 gingerbread (times the instance's colour), 31 icing and sugar, 32 sugar coat in the instance's colour)
MAT.update(ginger=((.63, .37, .18), .80, 0, .05, 30), icing=((.95, .95, .97), .50, 0, .20, 31), sugar=((.95, .95, .97), .62, 0, .10, 31), gum=((1, 1, 1), .50, 0, .35, 32), candy=((.95, .93, .90), .16, 0, 1, 0), waf=((.95, .93, .90), .42, 0, .35, 0), glow=((1, .70, .34), .42, 0, 0, 20), hot=((1, .74, .40), .62, 0, 0, 20),
           choc=((.23, .115, .06), .30, 0, .55, 0), gold=((.90, .68, .28), .24, 1, .3, 0), pearl=((.90, .90, .95), .20, .25, 1, 0), silver=((.88, .89, .92), .20, 1, .3, 0), coal=((.05, .045, .05), .45, 0, .4, 0), felt=((.72, .10, .12), .95, 0, 0, 0), fir=((.16, .38, .19), .72, 0, .05, 0), cone=((.42, .26, .14), .7, 0, .1, 0),
           paint=((.9, .9, .9), .24, 0, .9, 0), satin=((.78, .08, .11), .34, 0, .5, 0), porc=((.96, .95, .92), .14, 0, 1, 0), mug=((.76, .10, .13), .15, 0, 1, 0), wood=((.60, .42, .25), .7, 0, .1, 28), wax=((.80, .10, .12), .42, 0, .35, 0), any=((1, 1, 1), .5, 0, .25, 1))
R_, W_, G_, Y_, B_, O_, V_ = (.84, .07, .11), (.97, .95, .92), (.10, .52, .20), (.96, .72, .10), (.14, .42, .86), (.95, .40, .08), (.56, .18, .72)
SWEET = [R_, G_, Y_, O_, V_, B_]


def col(p, c, k=None): c = np.array(c, float); return p.tint(lambda x, y, z: np.tile(c, (len(x), 1)) * (1 if k is None else k(x, y, z)[:, None]))
def facet(p, fn): c = p.V[p.F].mean(1); C = np.array([fn(*q) for q in c], float); p.C = np.repeat(C[:, None], 3, 1); return p      # one colour per triangle: crisp stripes


def bx(c, size, mat, M=np.eye(3), skip=()):      # plain box, 12 triangles; skip: faces left out, e.g. '-y'
    P = []; a = np.array(size, float) / 2
    for ax in range(3):
        for sg in (-1, 1):
            if f"{'-' if sg < 0 else '+'}{'xyz'[ax]}" in skip: continue
            n = np.zeros(3); n[ax] = sg; u = np.roll([1., 0, 0], ax + 1); v = np.cross(n, u); q = np.array([n + i * u + j * v for i, j in ((-1, -1), (1, -1), (1, 1), (-1, 1))]) * a; P.append(Part(q, [[0, 1, 2], [0, 2, 3]], np.tile(n, (2, 3, 1)), mat))
    return join(P).moved(M, c)


def even(path, d):      # the same line with points about d apart
    P = np.array(path, float); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = max(2, int(round(L[-1] / d))); t = np.linspace(0, L[-1], n + 1); return np.stack([np.interp(t, L, P[:, k]) for k in range(3)], 1)


def piping(path, r, pitch=None, n=4, mat='icing', closed=False, low=.62):      # icing pressed out in beads
    pitch = (pitch or r * 2.3) * 1.25; P = even(path, pitch / 2); P = P[:(len(P) - 1) // 2 * 2 + (0 if closed else 1)]; R = [r * (low if k % 2 == 0 else 1) for k in range(len(P) + closed)]
    if not closed: R[0] = R[-1] = r * .55
    q = tube(P, R, mat, n, closed, caps=not closed); q.lit = .35; return q


def cane(path, r, n=8, turn=.95, pitch=None):      # candy cane: the edges of the mesh follow the stripes
    pitch = pitch or r * 7; P = even(path, pitch * turn / TAU); T = np.gradient(P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; a = np.cross(T[0], [0, 0, 1] if abs(T[0][2]) < .9 else [1, 0, 0]); V, N, F, C = [], [], [], []
    for i, (p, t) in enumerate(zip(P, T)):
        a = a - t * a.dot(t); a /= np.linalg.norm(a); b = np.cross(t, a)
        for j in range(n): g = j / n * TAU + i * turn; m = math.cos(g) * a + math.sin(g) * b; V.append(p + r * m); N.append(m)
    for i in range(len(P) - 1):
        for j in range(n):
            q = [i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j]; c = R_ if j in (0, 1, 2) else (.90, .30, .30) if j == 5 and n > 9 else W_
            for t in ((0, 1, 3), (1, 2, 3)): F.append([q[k] for k in t]); C.append([c] * 3)
    V, N, F = np.array(V), np.array(N), np.array(F); p = Part(V, F, N[F], 'candy')
    if np.einsum('ij,ij->i', np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]), N[F].mean(1)).sum() < 0: p.F, p.N = p.F[:, ::-1], p.N[:, ::-1]
    p.C = np.array(C); p.lit = .2; return p


def hook(h, r, R, a1=PI): return [(0, 0, 0), (0, h, 0)] + [(R - R * math.cos(t), h + R * math.sin(t), 0) for t in np.linspace(.15, a1, 12)]      # shaft and crook towards +X


def pepper(c, r, h, M=np.eye(3)):      # peppermint wheel
    p = lathe([(0, r * .96), (h * .7, r), (h, r * .8), (h * 1.08, 0)], 'candy', 16, 'y'); return facet(p, lambda x, y, z: R_ if int((math.atan2(z, x) % TAU) / (TAU / 8)) % 2 else W_).moved(M, c)


def drop(c, r, colour, n=9, M=np.eye(3), mat='sugar'): return col(lathe([(0, 1.0 * r), (.45 * r, .98 * r), (1.05 * r, .62 * r), (1.30 * r, 0)], mat, n, 'y', angle=70), colour, lambda x, y, z: .82 + .2 * step(0, 1.2 * r, y)).moved(M, c)


def gumdrop(): return [lathe([(-.1, .84), (.12, .86), (.50, .76), (.84, .52), (1.02, .24), (1.07, 0)], 'gum', 9, 'y', angle=75).tint(lambda x, y, z: grey(.80 + .24 * step(0, 1, y)))]
def dragee(): return [ball((0, 0, 0), 1, 'pearl', 7, 3, lo=-.35)]


# ------------------------------------------------------------------ gingerbread houses: front with the gable towards +Z, on y = 0
def house(W=10., D=8.5, H=6., pitch=.72, style='icing', church=False):
    rise = W / 2 * math.tan(pitch); ov, oz = .9, .8; cp, sp = math.cos(pitch), math.sin(pitch); L = (W / 2 + ov) / cp; out = []
    # walls: one baked piece, darker along the edges
    f = Field((-W / 2 - .2, W / 2 + .2), (0, H + rise + .2), (-D / 2 - .2, D / 2 + .2), .11); P = [(-W / 2, -.6), (W / 2, -.6), (W / 2, H), (0, H + rise), (-W / 2, H)]; d = smax(f.look(fillet(P, .12), f.X, f.Y), np.abs(f.Z) - D / 2, .35) + .035 * wob(f.X, f.Y, f.Z, .9)
    def baked(x, y, z):
        e = np.minimum(np.maximum(W / 2 - np.abs(x), D / 2 - np.abs(z)), np.maximum(y, .0) + .6); e = np.minimum(e, 2); c = mix((.40, .20, .09), (.66, .39, .19), step(-.1, 1.5, e + .5 * wob(x, y, z, .7))); return lay(c, (.72, .46, .25), .5 * step(.1, .8, wob(x, y + 5, z, .8)))
    out.append(cut_base(solid(f, d, 'ginger', 300, sym=False, longest=3.4).tint(baked), .06)); out[0].lit = .12
    ridge = np.array([0, H + rise, 0]); snow, rest = [], []
    for sd in (-1, 1):
        M = np.array([[sd * cp, sd * sp, 0], [-sp, cp, 0], [0, 0, 1]]); at = lambda a, b, z: ridge + M @ np.array([a, b, z])
        out.append(bx((L / 2, .28, 0), (L, .5, D + 2 * oz), 'ginger', skip=('-x',)).tint(lambda x, y, z: mix((.42, .22, .10), (.60, .35, .17), step(L / 2, L / 2 - 1.5, np.abs(x - L / 2)))).moved(M, ridge)); out[-1].lit = .2
        g = Field((-.3, L + .6), (.2, 1.5), (-D / 2 - oz - .4, D / 2 + oz + .4), .11); zz = g.Z + sd * 3; lobe = .30 * np.sin(zz * 3.1 + .8 * np.sin(zz * 1.3)) + .16 * np.sin(zz * 1.7 + 2); thick = (.36 if style == 'icing' else .24) + .05 * wob(g.X, g.X * 0, g.Z + sd * 9, .8) + .10 * np.exp(-((g.X - L + .1) / .5) ** 2)
        d = smax(smax(np.abs(g.Y - .66) - thick, g.X - (L + .02 + lobe * .8), .35), np.abs(g.Z) - (D / 2 + oz - .02 + .10 * np.sin(g.X * 2.3 + sd)), .35); q = solid(g, d, 'icing', 300 if style == 'icing' else 230, sym=False, longest=3.4); q.lit = .6; snow.append(q.moved(M, ridge))
        for k in range(int((D + 2 * oz) / 1.05)):      # what ran over the edge
            z = -D / 2 - oz + .55 + k * 1.05 + U(-.18, .18); l = U(.45, 1.45); r = U(.13, .21); rest.append(lathe([(-l, 0), (-l + r * .6, r * .62), (.1, r * 1.2)], 'icing', 4, 'y', angle=80).moved(t=at(L - .12, .55, z)))
        if style == 'icing':
            for a, z in ((.35, -.27), (.62, .25), (.30, .22), (.72, -.05))[:2 if church else 4]: rest.append(pepper(at(a * L, .98, z * D), .62, .16, M @ rot('y', U(0, 3))))
            for k in range(12): c = pick(SWEET); rest.append(col(bx((0, 0, 0), (.55, .16, .16), 'candy', rot('y', U(0, 3)), ('-y',)), c).moved(M, at(U(.1, .9) * L, 1.06, U(-.46, .46) * D)))
        else:
            cols = dict(pastel=[(.95, .66, .76), (.66, .84, .95), (.97, .92, .66), (.70, .90, .72)], choc=[(.36, .18, .09), (.24, .11, .05), (.46, .25, .13)], red=[R_, W_])[style]; n = int((D + 2 * oz) / 1.42)
            for row in range(5):
                for k in range(n + (row % 2 == 0)):
                    z = (k - (n - (row % 2 == 1)) / 2) * 1.42; z = z if abs(z) < D / 2 + oz - .4 else math.copysign(D / 2 + oz - .55, z); q = lathe([(.02, .80), (.26, .62), (.25, 0)], 'waf', 8, 'y', angle=50); rest.append(col(q, cols[(row + k) % len(cols)], lambda x, y, z: .90 + .12 * (np.hypot(x, z) < .5)).moved(M @ rot('z', .13), at(L * (.13 + .195 * row), .86, z)))
        for e in (-1, 1): rest.append(piping([at(-.05, .98, e * (D / 2 + oz)), at(L + .05, .98, e * (D / 2 + oz))], .27, .72))
    n = 6; out += snow + rest + [piping([(0, H + rise + .98, -D / 2 - oz), (0, H + rise + .98, D / 2 + oz)], .36, .9, 6)] + [drop((0, H + rise + 1.16, (k / (n - 1) - .5) * (D + .7)), .55, SWEET[(k + 2) % 6], 7) for k in range(n)]
    b = .10; out += [piping([(x0, .22, z0), (x1, .22, z1)], .34, 1.0, 4) for x0, z0, x1, z1 in ((-W / 2 - b, D / 2 + b, -1.5, D / 2 + b), (1.5, D / 2 + b, W / 2 + b, D / 2 + b), (-W / 2 - b, -D / 2 - b, W / 2 + b, -D / 2 - b), (-W / 2 - b, -D / 2, -W / 2 - b, D / 2), (W / 2 + b, -D / 2, W / 2 + b, D / 2))]
    out += [piping([(sx * W / 2, .4, sz * D / 2), (sx * W / 2, H - .1, sz * D / 2)], .26, .95, 5, low=.45) for sx in (-1, 1) for sz in (-1, 1)]
    def window(x, y, z, a, w=1.5, h=1.7):
        q = bx((0, 0, .02), (w, h, .14), 'glow', skip=('-z', '-x', '+x', '-y', '+y')).tint(lambda x, y, z: mix((1, .58, .22), (1, .76, .42), y / h + .5)); fr = [(-w / 2, -h / 2, .1), (w / 2, -h / 2, .1), (w / 2, h / 2, .1), (-w / 2, h / 2, .1)]; c = [(p[0] * k[0], p[1] * k[1], .1) for p in fr for k in ((1, .8), (.8, 1))]; c = [c[i] for i in (0, 1, 3, 2, 4, 5, 7, 6)]
        W2 = [q, tube(c[::2], .17, 'icing', 4, True), bx((0, 0, .12), (.13, h, .10), 'icing', skip=('-z', '-y', '+y')), bx((0, 0, .12), (w, .13, .10), 'icing', skip=('-z', '-x', '+x')), ball((0, -h / 2 - .32, .22), 1, 'icing', 6, 3, (w / 2 + .42, .24, .36))]; W2[1].lit = .4; W2[2].lit = W2[3].lit = .6; return [p.moved(rot('y', a), (x, y, z)) for p in W2]
    wy = H * .55; e = .03
    for x in (-.3, .3): out += window(x * W, wy, D / 2 + e, 0)
    for x in (-.25, .25): out += window(x * W, wy, -D / 2 - e, PI)
    for sd in (-1, 1): out += [p for k in (-.24, .24) for p in window(sd * (W / 2 + e), wy, k * D, sd * PI / 2)]
    z = D / 2; out += [rbox((0, 1.6, z + .05), (2.2, 3.4, .4), .16, 'choc')] + [bx((sx * .5, y, z + .27), (.72, h, .1), 'choc', skip=('-z',)) for sx in (-1, 1) for y, h in ((.95, 1.1), (2.35, 1.1))] + [piping([(-1.32, .1, z + .25), (-1.32, 2.5, z + .25)] + [(-1.32 * math.cos(t), 2.5 + 1.32 * math.sin(t), z + .25) for t in np.linspace(.2, PI, 10)] + [(1.32, .1, z + .25)], .22, .55), ball((.86, 1.65, z + .38), .17, 'gold', 7, 5), ball((0, .12, z + .9), 1, 'icing', 9, 3, (1.7, .22, .8), 0, PI / 2)]
    out += [cane([(p[0] * sd * -1 + sd * 2.35, p[1], z + .75) for p in hook(2.3, .17, .52)], .17, 5, 1.25) for sd in (-1, 1)]
    if not church:
        y = H + rise * .42; a = np.linspace(0, TAU, 13)[:-1]; q = lathe([(0, .62), (.05, 0)], 'glow', 12, 'z').moved(t=(0, y, z + .06)); q.C = None; out += [q, tube([(.70 * math.cos(t), y + .70 * math.sin(t), z + .12) for t in a], .20, 'icing', 5, True), pepper((0, H + rise * .74, z + .02), .42, .14, rot('x', PI / 2))]
        cx = W * .22; cy = H + rise - cx * math.tan(pitch); cz = -D * .18; out += [rbox((cx, cy + 1.2, cz), (1.5, 3.4, 1.5), .12, 'ginger'), rbox((cx, cy + 2.95, cz), (1.95, .55, 1.95), .24, 'icing'), bx((cx, cy + 3.16, cz), (.8, .16, .8), 'coal', skip=('-y',))] + [lathe([(-l, 0), (-l + .08, .11), (0, .2)], 'icing', 5, 'y').moved(t=(cx + x, cy + 2.8, cz + dz)) for x, dz, l in ((.9, .4, .8), (.9, -.45, .5), (-.4, .92, .7), (.35, .92, .45), (-.92, .1, .6))]
    return out


def church():
    W, D, H = 13., 11., 8.5; pitch = .82; rise = W / 2 * math.tan(pitch); out = house(W, D, H, pitch, 'icing', True); y = H + 3.1; z = D / 2 + .05; first = out[0]
    glass = [(1, .30, .28), (.35, .60, 1), (1, .82, .28), (.35, .95, .50)]; out += [col(lathe([(0, .44), (.05, 0)], 'glow', 8, 'z').moved(t=(.98 * math.cos(k * PI / 4), y + .98 * math.sin(k * PI / 4), z)), glass[k % 4]) for k in range(8)] + [piping([(1.62 * math.cos(t), y + 1.62 * math.sin(t), z + .08) for t in np.linspace(0, TAU, 25)[:-1]], .22, .56, closed=True), pepper((0, y, z), .46, .14, rot('x', PI / 2))]
    x0, z0 = 10., .5; T = lambda p: p.moved(t=(x0, 0, z0)); f = Field((-3.3, 3.3), (0, 17.2), (-3.3, 3.3), .11); d = smax(smax(np.abs(f.X) - 3.1, np.abs(f.Z) - 3.1, .4), np.maximum(f.Y - 17.1, -.6 - f.Y), .1) + .03 * wob(f.X, f.Y, f.Z, .9)
    tow = cut_base(solid(f, d, 'ginger', 240, sym=False, longest=4.5).tint(lambda x, y, z: mix((.40, .20, .09), (.66, .39, .19), step(-.1, 1.6, np.maximum(3.1 - np.abs(x), 3.1 - np.abs(z)) + .5 * wob(x, y, z, .7)))), .06); out = [join([first, T(tow)])] + out[1:]
    out += [T(rbox((0, 17.3, 0), (7.1, .8, 7.1), .34, 'icing'))] + [T(piping([(sx * 3.1, .4, sz * 3.1), (sx * 3.1, 16.8, sz * 3.1)], .30, 1.1, 5, low=.45)) for sx in (-1, 1) for sz in (-1, 1)] + [T(lathe([(-l, 0), (-l + .12, .13), (0, .28)], 'icing', 5, 'y').moved(rot('y', a), rot('y', a) @ np.array([3.4, 17.1, q]))) for a in (0, PI / 2, -PI / 2) for q, l in ((-2.4, 1.2), (-1.2, .6), (.1, 1.5), (1.3, .8), (2.5, 1.1))]
    # spire: four sides with rows of wafers under icing
    f = Field((-4.2, 4.2), (17, 31.5), (-4.2, 4.2), .12); r = (31 - f.Y) / 13.4 * 3.75 + .25 * np.sin(f.Y * PI / 1.45) ** 2 * (f.Y < 30); out.append(T(solid(f, smax(smax(np.abs(f.X) - r, np.abs(f.Z) - r, .7), 17.4 - f.Y, .2) * .9, 'icing', 460, sym=False, longest=5)))
    s = 9; star = [((.95 if k % 2 == 0 else .42) * math.sin(k * PI / 5), (.95 if k % 2 == 0 else .42) * math.cos(k * PI / 5)) for k in range(10)]; V = [(0, 0, .3), (0, 0, -.3)] + [(a, b, 0) for a, b in star]; F = [[0, 2 + (k + 1) % 10, 2 + k] for k in range(10)] + [[1, 2 + k, 2 + (k + 1) % 10] for k in range(10)]; out.append(T(col(smooth_part(V, F, 'hot', 10), (1, .84, .42)).moved(np.eye(3) * 1.25, (0, 31.6, 0))))
    for a in (0, PI / 2, -PI / 2):
        M = rot('y', a); q = [grid_part([[(sx * .8, y_, 0) for sx in (-1, 1)] for y_ in (12.9, 14.6)] + [[(-.8 * math.cos(t), 14.6 + .8 * math.sin(t), 0), (.8 * math.cos(t), 14.6 + .8 * math.sin(t), 0)] for t in (.5, 1.0, 1.5)], 'glow'), piping([(-.95, 12.7, .05), (-.95, 14.6, .05)] + [(-.95 * math.cos(t), 14.6 + .95 * math.sin(t), .05) for t in np.linspace(.3, PI, 8)] + [(.95, 12.7, .05)], .20, .5), ball((0, 12.6, .15), 1, 'icing', 7, 4, (1.3, .24, .36))]
        if q[0].N[..., 2].mean() < 0: g = q[0]; q[0] = Part(g.V, g.F[:, ::-1], -g.N[:, ::-1], 'glow')
        out += [T(p.moved(M, M @ np.array([0, 0, 3.16]))) for p in q]
    c = lambda p: (setattr(p, 'lit', .85), T(p.moved(t=(0, 10.2, 3.12))))[1]; out += [c(lathe([(0, 1.5), (.10, 1.45), (.12, 0)], 'waf', 24, 'z')), c(tube([(1.52 * math.cos(t), 1.52 * math.sin(t), .08) for t in np.linspace(0, TAU, 25)[:-1]], .16, 'gold', 6, True)), c(bx((0, .5, .17), (.16, 1.1, .06), 'coal')), c(bx((.34, 0, .17), (.8, .16, .06), 'coal'))] + [c(bx((1.18 * math.sin(k * PI / 6), 1.18 * math.cos(k * PI / 6), .14), (.09, .24, .06), 'coal', rot('z', -k * PI / 6), ('-z',))) for k in range(12)]
    return out


# ------------------------------------------------------------------ firs, figures
def fir():      # piped royal icing on a wafer cone, 7.6 high; only the green casts a shadow
    out, green = [], []; tiers = 5; n = 11; g = lambda k: np.array((.115, .33, .16)) * k
    for k in range(tiers):
        R = 2.55 - .47 * k; y0 = 1.0 + 1.22 * k; h = 1.75; P, T = [], []; tw = k * .31
        for q, dy, c, tip in ((.35, .28, .45, 0), (1.0, 0, .95, 1), (.90, .34, 1.35, .65), (.10, h, .9, 0)):
            row, tr = [], []
            for j in range(2 * n + 1): a = j / (2 * n) * TAU + tw; up = j % 2; r = R * q * (1 - .27 * up * (q > .4)); row.append((r * math.cos(a), y0 + dy + (.20 * up if .4 < q else 0) - (.22 * (1 - up) if q == 1 else 0), r * math.sin(a))); white = tip * (1 - up); tr.append(g(c * (.72 if up else 1.12)) * (1 - white) + np.array((.92, .95, 1.0)) * white)
            P.append(row); T.append(tr)
        t = np.array(T).reshape(-1, 3); p = grid_part(P, 'sugar', 62); f_ = np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]])
        if (f_ * (p.V[p.F].mean(1) * [1, 0, 1])).sum() < 0: p = grid_part(P, 'sugar', 62, True)
        p.C = np.clip(t[p.F], 0, 1); p.lit = .36; green.append(p)
        if k < 4: out += [col(ball((R * .84 * math.cos(a), y0 + .52, R * .84 * math.sin(a)), .20, 'candy', 5, 3), c) for a, c in ((k * 1.9 + .5, SWEET[k]), (k * 1.9 + 2.9, SWEET[(k + 3) % 6]))]
    y = 1.0 + 1.22 * 4 + 1.7; return [join(green)] + out + [lathe([(-.2, .42), (1.4, .36)], 'ginger', 7, 'y'), ball((0, y - .02, 0), .24, 'icing', 7, 4, (1, 1.3, 1))]


def snowman():      # faces +X, 6.2 high
    f = Field((-1.5, 1.5), (-.1, 5.4), (-1.5, 1.5), .06); d = smin(smin(f.ball((0, 1.15, 0), 1.36, (1, .92, 1)), f.ball((0, 3.05, 0), 1.02, (1, .95, 1)), .25), f.ball((0, 4.55, 0), .76), .12) + .03 * wob(f.X, f.Y, f.Z, 2); out = [cut_base(solid(f, d, 'sugar', 380, sym=False, longest=1.6), .04)]
    out += [lathe([(0, .17), (.35, .13), (1.05, .02), (1.06, 0)], 'waf', 7, 'x', (.68, 4.52, 0)).tint(lambda x, y, z: mix((.95, .42, .08), (.98, .55, .16), x - .6))] + [ball((.66, 4.84, s * .27), .115, 'coal', 6, 4) for s in (-1, 1)] + [ball((.70 - .05 * abs(k) + 0 * k, 4.22 + .05 * k * k, k * .15), .06, 'coal', 4, 3) for k in (-2, -1, 0, 1, 2)] + [col(ball((x, y, 0), .13, 'candy', 7, 4, (.6, 1, 1)), c) for x, y, c in ((1.0, 3.35, R_), (1.03, 2.92, G_), (1.26, 1.7, Y_))]
    st = lambda x, y, z: np.where((np.floor(np.arctan2(z, x) * 3.2) % 2 == 0)[:, None], np.array([R_]), np.array([W_])); out += [tube([(.80 * math.cos(t), 3.88 + .05 * math.sin(3 * t), .80 * math.sin(t)) for t in np.linspace(0, TAU, 17)[:-1]], .23, 'felt', 6, True).tint(st), rbox((.90, 3.15, .45), (.20, 1.4, .46), .08, 'felt', M=rot('x', -.15) @ rot('z', .1))]
    out += [lathe([(5.02, .98), (5.10, 1.02), (5.18, .98), (5.20, .66), (6.0, .60), (6.18, .56), (6.2, 0)], 'coal', 14, 'y').moved(rot('z', .08), (.4, 0, 0)), lathe([(5.19, .68), (5.42, .665)], 'satin', 14, 'y').moved(rot('z', .08), (.4, 0, 0))]
    return out + [tube([(.1, 3.1, s * .9), (.2, 3.5, s * 1.6), (.3, 4.0, s * 2.1)], [.09, .06, .04], 'choc', 5) for s in (-1, 1)] + [tube([(.24, 3.7, s * 1.8), (.5, 3.85, s * 2.05)], .035, 'choc', 4) for s in (-1, 1)]


def gingerman():      # cookie in the XY plane, icing towards +Z; middle between the shoulders and the hips at the origin
    head = [(.95 * math.cos(t), 3.0 + .95 * math.sin(t)) for t in np.linspace(-PI / 2 + .55, 1.5 * PI - .55, 18)]; right = [(.62, 1.95), (1.75, 2.12), (2.12, 1.75), (1.85, 1.22), (.78, .98), (.85, -.30), (1.52, -1.85), (1.25, -2.40), (.72, -2.25), (0, -1.0)]; P = head[::-1] + []; O = right[::1]; P = [(x, y) for x, y in head] + [(-x, y) for x, y in O[:-1]] + [(0, -1.0)] + [(x, y) for x, y in O[:-1]][::-1]
    f = Field((-2.4, 2.4), (-2.7, 4.2), (-.5, .5), .06); s = f.look(fillet(P, .28), f.X, f.Y); d = smax(s, np.abs(f.Z) - .36 + .10 * np.clip(1 + s / .5, 0, 1) ** 2, .28); S = lambda x, y: f.look(fillet(P, .28), np.asarray(x, np.float32), np.asarray(y, np.float32))
    out = [solid(f, d, 'ginger', 380, sym=False, longest=1.5).tint(lambda x, y, z: mix((.42, .22, .10), (.67, .41, .21), step(-.02, .45, -S(x, y))))]; z = .42; T = lambda path, r=.085, mat='icing': tube([(x, y, z) for x, y in path], r, mat, 5)
    out += [ball((s * .33, 3.25, z), .15, 'icing', 7, 4, (1, 1.15, .7)) for s in (-1, 1)] + [ball((s * .33, 3.24, z + .09), .07, 'coal', 5, 3, (1, 1, .6)) for s in (-1, 1)] + [T([(.45 * math.cos(t), 2.98 + .42 * math.sin(t)) for t in np.linspace(PI * 1.12, PI * 1.88, 7)])] + [col(ball((0, y, z), .20, 'candy', 8, 4, (1, 1, .7)), c) for y, c in ((1.45, R_), (.80, G_), (.15, Y_))]
    for s in (-1, 1): out += [T([(s * (1.50 + (.10 if k % 2 else -.10)), 1.28 + k * .20) for k in range(5)], .07), T([(s * (.80 + .20 * k), -1.62 - (.14 if k % 2 else -.06) + .02 * k) for k in range(5)], .07)]
    return out + [T([(-.55, 1.98), (-.2, 1.86), (.2, 1.86), (.55, 1.98)], .10, 'satin'), col(ball((0, 1.88, z), .15, 'candy', 6, 4), R_)]


def lamp():      # shaft on the origin, the lantern hangs under the crook at x = 2.05
    out = [cane(hook(8.6, .32, 1.02), .32, 8, 1.2)]; x, y = 2.05, 7.25; o = (x, y, 0); T = lambda p: p.moved(t=o); out += [ball((0, 0, 0), 1, 'icing', 11, 4, (1.05, .55, 1.0), 0, PI / 2), T(lathe([(-.72, .46), (-.4, .60), (.3, .60), (.62, .40)], 'hot', 8, 'y', angle=75).tint(lambda x, y, z: mix((1, .62, .26), (1, .88, .60), step(.9, 0, np.abs(y)))))]
    out += [T(lathe([(-.98, 0), (-.96, .30), (-.84, .62), (-.72, .62), (-.70, .3)], 'gold', 8, 'y')), T(lathe([(.58, .82), (.66, .84), (.95, .42), (1.12, .12), (1.30, .12), (1.36, 0)], 'gold', 8, 'y'))] + [T(tube([(.63 * math.cos(a), -.75, .63 * math.sin(a)), (.63 * math.cos(a), .62, .63 * math.sin(a))], .05, 'gold', 4, caps=False)) for a in np.arange(4) * PI / 2 + .39]
    out += [T(tube([(.12 * math.cos(t), 1.42 + .12 * math.sin(t), 0) for t in np.linspace(0, TAU, 9)[:-1]], .035, 'gold', 4, True))] + [col(ball((.02, 8.0, s * .36), 1, 'waf', 7, 4, (.10, .28, .46)).moved(rot('x', s * .5)), G_) for s in ()] + [q for s in (-1, 1) for q in [ball((.0, 6.6, s * .42), 1, 'satin', 7, 5, (.22, .26, .36))]] + [ball((.28, 6.6, 0), .17, 'satin', 6, 4), rbox((.28, 5.9, .22), (.08, 1.1, .3), .03, 'satin', M=rot('x', -.2)), rbox((.28, 5.9, -.22), (.08, 1.1, .3), .03, 'satin', M=rot('x', .2))]
    return out


def skater(c1, c2):      # on the ice at y = 0, moves towards +X; 5.4 high
    out = [col(lathe([(.62, .92), (.70, 1.02), (.95, 1.02), (1.6, .86), (2.5, .60), (3.0, .42), (3.1, 0)], 'waf', 14, 'y'), c1), tube([(1.0 * math.cos(t), .78, 1.0 * math.sin(t)) for t in np.linspace(0, TAU, 15)[:-1]], .17, 'sugar', 5, True), tube([(.50 * math.cos(t), 2.98, .50 * math.sin(t)) for t in np.linspace(0, TAU, 11)[:-1]], .19, 'felt', 5, True)]; out[-1] = col(out[-1], c2)
    out += [ball((.02, 3.62, 0), .60, 'waf', 12, 8).tint(lambda x, y, z: lay(np.tile((.95, .78, .64), (len(x), 1)), (.92, .45, .40), step(.24, .08, np.hypot(y - 3.52, np.abs(z) - .34)) * (x > .1))), ball((.62, 3.62, 0), .09, 'waf', 5, 3).tint(lambda x, y, z: np.tile((.92, .55, .45), (len(x), 1)))] + [ball((.53, 3.76, s * .20), .07, 'coal', 5, 3) for s in (-1, 1)]
    out += [col(lathe([(0, .63), (.28, .60), (.75, .36), (1.15, .12), (1.2, 0)], 'felt', 11, 'y'), c2).moved(rot('z', .18), (-.02, 3.86, 0)), tube([(.62 * math.cos(t), 3.92, .62 * math.sin(t)) for t in np.linspace(0, TAU, 12)[:-1]], .13, 'sugar', 5, True), ball((-.24, 5.06, 0), .22, 'sugar', 7, 5), col(tube([(-.4, 2.95, .2), (-1.1, 2.9, .35), (-1.7, 2.6, .3)], [.18, .16, .13], 'felt', 5), c2)]
    out += [col(tube([(0, 2.6, s * .45), (.25 * s, 2.2, s * 1.0), (.55 * s + .2, 2.1, s * 1.45)], [.24, .20, .17], 'waf', 6), c1) for s in (-1, 1)] + [col(ball((.55 * s + .28, 2.08, s * 1.55), .19, 'felt', 6, 4), c2) for s in (-1, 1)]
    return out + [q for s in (-1, 1) for q in (tube([(0, .8, s * .35), (.05, .3, s * .35)], .17, 'choc', 5), rbox((.12, .24, s * .35), (.75, .22, .28), .09, 'choc'), tube([(-.55, .06, s * .35), (.65, .06, s * .35), (.80, .22, s * .35)], .045, 'silver', 4))]


# ------------------------------------------------------------------ pond, mug, jump
def pondrim(): return [piping([(13.8 * math.cos(t), .30, 13.8 * math.sin(t)) for t in np.linspace(0, TAU, 73)[:-1]], .95, 1.95, 7, closed=True, low=.78)]


def bench():      # chocolate wafers; seat along X, the back at -Z
    w = lambda c, s, M=np.eye(3): rbox(c, s, .12, 'choc', M=M); return [w((0, 1.62, z), (6, .34, .85)) for z in (-.42, .52)] + [w((0, y, -1.0 - .16 * (y - 2)), (6, .62, .30), rot('x', -.16)) for y in (2.45, 3.2)] + [w((x, .75, .02), (.45, 1.5, 1.7)) for x in (-2.4, 2.4)] + [piping([(-2.9, 3.56, -1.24), (2.9, 3.56, -1.24)], .20, .8), ball((-1.2, 1.80, .2), 1, 'sugar', 9, 3, (1.4, .22, .7), 0, PI / 2)]


def mug():      # stands on y = 0, handle towards -X; 9.7 high
    prof = [(0, 0), (0, 3.3), (.12, 3.7), (.55, 4.25), (1.4, 4.6), (3.0, 4.70), (4.8, 4.72), (4.85, 4.80), (7.35, 4.80), (7.4, 4.72), (9.35, 4.72), (9.62, 4.66), (9.72, 4.50), (9.62, 4.32), (9.2, 4.24)]; band = lambda x, y, z: np.where(((y > 4.83) & (y < 7.37))[:, None], np.array([W_]), np.array([(.74, .09, .12)]))
    out = [lathe(prof, 'mug', 32, 'y', angle=32).tint(band), lathe([(1.2, 0), (1.25, 3.9), (1.9, 4.2), (9.25, 4.24)][::-1], 'mug', 28, 'y').tint(lambda x, y, z: mix((.22, .10, .05), W_, step(5.5, 7.2, y)))]
    for k in range(9):      # fir trees and stars on the band
        a = k / 9 * TAU + .2; M = rot('y', -a); s = [(4.84, 6.1 + q * math.sin(t), q * math.cos(t)) for t, q in ((j * PI / 3 + PI / 6, .62) for j in range(6))]
        out += [col(bx((4.83, 6.1, 0), (.06, 1.3, .14), 'mug', skip=('-x',)), G_ if k % 2 else R_).moved(M @ np.eye(3)) if j == 0 else col(bx((0, 0, 0), (.06, 1.3, .14), 'mug', rot('x', j * PI / 3), ('-x',)).moved(t=(4.83, 6.1, 0)), G_ if k % 2 else R_).moved(M) for j in range(3)]
    return out + [tube([(-4.5, 8.0, 0), (-5.9, 8.25, 0), (-7.2, 7.2, 0), (-7.5, 5.2, 0), (-6.8, 3.2, 0), (-5.4, 2.4, 0), (-4.4, 2.6, 0)], [.62, .58, .55, .55, .55, .58, .66], 'mug', 9, round_=1.4, caps=False)]


def marsh(): return [lathe([(-.45, 0), (-.45, .52), (-.30, .66), (.28, .68), (.45, .54), (.48, 0)], 'icing', 10, 'y').tint(lambda x, y, z: mix((.55, .34, .22), (.98, .95, .93), step(-.42, -.05, y + .12 * np.sin(np.arctan2(z, x) * 3))))]


def slab():      # ramp plate, top at y = 0, along X; 16.32 x 18
    L, B = math.hypot(15, 4.7) + .6, 18.; f = Field((-L / 2 - .2, L / 2 + .2), (-1.1, .15), (-B / 2 - .2, B / 2 + .2), .12); d = f.box((0, -.5, 0), (L / 2, .5, B / 2), .22) + .02 * wob(f.X, f.Y, f.Z, 1.2); e = lambda x, z: np.minimum(L / 2 - np.abs(x), B / 2 - np.abs(z)); out = [solid(f, d, 'ginger', 420, sym=False, longest=3.6).tint(lambda x, y, z: mix((.40, .20, .09), (.65, .39, .19), step(-.2, 1.6, e(x, z) + .5 * wob(x, y, z, .8))))]
    out[0].lit = .75; out += [piping([(-L / 2 + .1, .10, s * 8.55), (L / 2 - .1, .10, s * 8.55)], .36, .95, 6) for s in (-1, 1)]
    for k in (-.25, .15): out.append(tube([(k * L - 1.0, -.02, -1.9), (k * L + .95, -.02, 0), (k * L - 1.0, -.02, 1.9)], .17, 'icing', 5))
    out += [tube([(x + .30 * math.sin(j * PI / 2), -.03, s * (7.55 + .32 * math.cos(j * PI / 2))) for j, x in enumerate(np.linspace(-L / 2 + .7, L / 2 - .7, 27))], .085, 'icing', 4) for s in (-1, 1)]
    return out


def loop(w, H, L, lean, az, mat='satin'):      # one loop of a bow: a band that goes out along +X and comes back
    P, T = [], []
    for t in np.linspace(0, 1, 10): a = t * TAU; x = L * .5 * (1 - math.cos(a)); y = H * math.sin(a) * (.55 + .45 * (x / L)) + H * .55; k = .45 + .55 * math.sin(PI * t) ** .6; P.append([(x, y, w / 2 * k * j) for j in (-1, 0, 1)]); T.append([np.array(MAT[mat][0]) * (.78 + .30 * math.sin(PI * t)) * (1.0 if j else 1.08) for j in (-1, 0, 1)])
    p = grid_part(P, mat, 70); t = np.array(T).reshape(-1, 3); p.C = np.clip(t[p.F], 0, 1); p.lit = .3; return p.moved(rot('y', az) @ rot('z', lean))
def bow(w=2.2, H=1.0, L=3.6, mat='satin', c=None):      # two-sided material
    q = [loop(w, H, L, .22, 0), loop(w, H, L, .22, PI), loop(w * .9, H, L * .8, .62, 1.1), loop(w * .9, H, L * .8, .62, 1.1 + PI)]
    for az in (.9 + PI / 2, 2.0 + PI / 2 - .2): q.append(sheet([[(x * L * 1.25, .55 * H * math.sin(x * 5) * (1 - x) + .08, w * .34 * j * (.6 + .4 * x)) for j in (-1, 0, 1)] for x in np.linspace(0, 1, 5)], mat).moved(rot('y', az)))
    q.append(ball((0, H * .55, 0), 1, mat, 7, 4, (w * .34, H * .55, w * .34))); return [col(p, c) for p in q] if c is not None else q


# ------------------------------------------------------------------ greenery
def needles(P, Nn, size, cols, k=2, w=.10):      # tufts of flat needles at P, pointing along Nn; two-sided material
    V, F, N, C = [], [], [], []
    for p, n in zip(P, Nn):
        n = n / np.linalg.norm(n); c = np.array(pick(cols)) * U(.8, 1.2); M = align(n) @ rot('y', U(0, TAU))
        for j in range(k): a = j * PI / k; s = size * U(.8, 1.2); d = M @ np.array([math.cos(a) * .5, 1, math.sin(a) * .5]); sd = M @ np.array([-math.sin(a), 0, math.cos(a)]) * w * size; i = len(V); V += [p - sd, p + sd, p + d * s]; F.append([i, i + 1, i + 2]); m = n * .8 + np.array([0, .35, 0]); m /= np.linalg.norm(m); N.append([m] * 3); C.append([c * .62, c * .62, c * 1.35])
    q = Part(np.array(V), F, N, 'fir'); q.C, q.lit = np.clip(np.array(C), 0, 1), .25; return q
FIR = [(.20, .50, .24), (.26, .58, .28), (.16, .43, .20), (.31, .62, .33)]


def pinecone(c, r, h, M=np.eye(3)):
    out = [ball((0, h / 2, 0), 1, 'cone', 9, 6, (r * .8, h * .5, r * .8))]; V = []
    for k in range(38): t = (k + .5) / 38; a = k * 2.4; y = h * (.06 + .86 * t); rr = r * math.sin(PI * (.16 + .78 * t)) ** .7; Mx = rot('y', -a) @ rot('z', .55); V.append(sheet([[(rr * .5, 0, -.16 * r), (rr * .5, 0, .16 * r)], [(rr * 1.05, .06 * h, -.24 * r), (rr * 1.05, .06 * h, .24 * r)]], 'cone', [[(.24, .14, .07)] * 2, [(.62, .42, .25)] * 2]).moved(rot('y', -a), (0, y, 0)))
    return [p.moved(M, c) for p in out + [join(V)]]


def candle(x, z, h, k):      # wax candle in a gold cup, wick on top; flame comes from the game
    t = np.linspace(0, TAU, 21); top = 2.2 + h; out = [lathe([(2.0, 1.5), (2.2, 1.9), (2.7, 1.95), (2.85, 1.8), (2.7, 1.55)], 'gold', 18, 'y', (x, 0, z)), lathe([(2.3, 1.5), (top - .5, 1.44), (top, 1.36), (top + .06, 1.18), (top - .35, .85), (top - .42, 0)], 'wax', 18, 'y', (x, 0, z), angle=50).tint(lambda X, Y, Z: lay(np.tile((.74, .08, .10), (len(X), 1)), (1, .42, .18), .85 * step(4.2, 0, top - Y) * (k < 3)))]
    for q in range(5): a = q * 1.26 + k; l = U(1.0, 3.2); p = np.array([x + 1.42 * math.cos(a), top - .05, z + 1.42 * math.sin(a)]); out.append(tube([p + [-.12 * math.cos(a), .05, -.12 * math.sin(a)], p, p - [0, l * .6, 0], p - [0, l, 0]], [.14, .17, .15, .24], 'wax', 5))
    return out + [tube([(x, top - .5, z), (x + .04, top + .35, z)], .07, 'coal', 4)]


def wreath():
    R = 10.5; n = 520; a = np.arange(n) * 2.399963; b = RNG.uniform(-.75, PI + .6, n); d = np.stack([np.cos(a) * np.cos(b), np.sin(b), np.sin(a) * np.cos(b)], 1); P = np.stack([np.cos(a) * R, 0 * a + 1.5, np.sin(a) * R], 1) + d * [2.5, 1.6, 2.5]; t = np.stack([-np.sin(a), 0 * a, np.cos(a)], 1); out = [tube([(R * math.cos(q), 1.4, R * math.sin(q)) for q in np.linspace(0, TAU, 33)[:-1]], 1.95, 'fir', 8, True).tint(lambda x, y, z: np.tile((.06, .16, .08), (len(x), 1))).moved(np.diag([1, .72, 1]), (0, .3, 0)), needles(P, d + t * RNG.uniform(.2, 1.1, (n, 1)) + RNG.normal(size=(n, 3)) * .25, 1.9, FIR, 3, .13)]
    for k in range(7): q = k * TAU / 7 + .30; out += pinecone((math.cos(q) * (R + 1.9), 2.6, math.sin(q) * (R + 1.9)), .95, 2.3, rot('y', -q + .6) @ rot('z', -1.15))
    for k in range(9): q = k * TAU / 9 + .75; r = R + (-2.0, 2.2, .4)[k % 3]; out += [col(ball((r * math.cos(q) + dx, 3.3 + dy, r * math.sin(q) + dz), .44, 'candy', 6, 4), (.80, .06, .08)) for dx, dy, dz in ((0, .1, 0), (.7, -.1, .3), (.1, -.1, .75))]
    for k in range(4): q = k * PI / 2 + PI / 4; out += [p.moved(rot('y', -q + PI / 2) @ rot('x', .55), (math.cos(q) * (R + 1.6), 3.2, math.sin(q) * (R + 1.6))) for p in bow(1.3, .75, 2.2)]
    for k in range(12): q = U(0, TAU); r = R + U(-2.4, 2.4); out.append(ball((r * math.cos(q), 3.0, r * math.sin(q)), 1, 'sugar', 7, 3, (U(.7, 1.3), .5, U(.6, 1.1)), 0, PI / 2))
    for k in range(4): out += candle(math.cos(k * PI / 2) * R, math.sin(k * PI / 2) * R, 11 - k * 1.3, k)
    return out


def present(c, size, a, b, ry):
    w, h, d = size; T = lambda p: p.moved(rot('y', ry), c); e = .06; return [T(q) for q in [col(bx((0, h / 2, 0), (w, h, d), 'paint', skip=('-y',)), a), col(bx((0, h / 2 + e / 2, 0), (w + 2 * e, h + e, .8), 'paint', skip=('-y',)), b), col(bx((0, h / 2 + e / 2, 0), (.8, h + e, d + 2 * e), 'paint', skip=('-y',)), b)] + [p.moved(t=(0, h + e, 0)) for p in bow(.8, .5, 1.5, c=b)]]


def xmastree():
    out = [lathe([(0, 13.2), (.42, 13.0), (.55, 9), (.6, 0)], 'felt', 40, 'y'), piping([(13 * math.cos(t), .42, 13 * math.sin(t)) for t in np.linspace(0, TAU, 49)[:-1]], .62, 1.8, 5, mat='sugar', closed=True), lathe([(0, 1.7), (4.5, 1.4)], 'cone', 9, 'y')]; prof = lambda y: np.interp(y, [3, 31.5, 34], [11, 1.2, .2])
    for k in range(7):      # boughs in whorls, drooping, with snow
        y0 = 3 + k * 4.25; r0 = prof(y0) * 1.03; r1 = prof(y0 + 6.5) * .55; n = 30; P, T = [], []
        for q, c in ((0, .35), (.45, .55), (1, .80)):
            row, tr = [], []
            for j in range(n + 1): a = j / n * TAU + k; s = 1 + .10 * math.sin(a * 9 + k * 2); r = r1 + (r0 - r1) * q * (s if q else 1); row.append((r * math.cos(a), y0 + 6.5 * (1 - q) ** 1.15 - .8 * q * (s - 1) * 5, r * math.sin(a))); tr.append(np.array((.11, .30, .15)) * c)
            P.append(row); T.append(tr)
        s = sheet(P, 'fir', T); out.append(s); m = int(145 * (r0 / 11) ** .9) + 22; t = RNG.uniform(.12, 1, m) ** .6; a = np.arange(m) * 2.399963 + k; r = r1 + (r0 - r1) * t * (1 + .10 * np.sin(a * 9 + k * 2)); Q = np.stack([r * np.cos(a), y0 + 6.5 * (1 - t) ** 1.15, r * np.sin(a)], 1); out.append(needles(Q, np.stack([np.cos(a), -.10 + .45 * (1 - t), np.sin(a)], 1) + RNG.normal(size=(m, 3)) * .22, 1.75, FIR, 3, .13))
        for j in range(6): a = j * 1.05 + k * .7; r = r1 + (r0 - r1) * .80; out.append(ball((r * math.cos(a), y0 + 6.5 * .2 ** 1.15 + .25, r * math.sin(a)), 1, 'sugar', 6, 2, (1.05, .42, .9), 0, PI / 2))
    for k in range(38): y = 3.6 + 25 * (k + .5) / 38; a = k * 2.399963; r = prof(y) * 1.04 + .1; p = (r * math.cos(a), y, r * math.sin(a)); c = [(.80, .06, .10), (.93, .70, .26), (.12, .36, .80), (.86, .87, .90), (.50, .16, .66)][k % 5]; out += [col(ball(p, .80, 'silver', 7, 5), c), bx((p[0], y + .85, p[2]), (.32, .24, .32), 'gold', skip=('-y',))]
    g = np.linspace(0, 1, 76); out.append(tube([((prof(4 + 26 * (1 - t)) * 1.0 + .25) * math.cos(t * TAU * 3.5), 4 + 26 * (1 - t) - .5 * abs(math.sin(t * 40)), (prof(4 + 26 * (1 - t)) + .25) * math.sin(t * TAU * 3.5)) for t in g], .24, 'gold', 4))
    for k in range(48): y = 3.4 + 28 * (k + .5) / 48; a = k * 1.93 + .4; r = prof(y) * 1.05 + .15; out.append(col(ball((r * math.cos(a), y, r * math.sin(a)), .27, 'hot', 4, 3), [(1, .78, .42), (1, .34, .30), (.36, .95, .45), (.42, .60, 1), (1, .88, .45)][k % 5]))
    s = [((2.3 if k % 2 == 0 else 1.0) * math.sin(k * PI / 5), (2.3 if k % 2 == 0 else 1.0) * math.cos(k * PI / 5)) for k in range(10)]; V = [(0, 0, .6), (0, 0, -.6)] + [(a, b, 0) for a, b in s]; F = [[0, 2 + (k + 1) % 10, 2 + k] for k in range(10)] + [[1, 2 + k, 2 + (k + 1) % 10] for k in range(10)]; out.append(col(smooth_part(V, F, 'hot', 10), (1, .84, .40)).moved(rot('y', PI / 2 - .5) @ rot('x', -.5), (0, 35, 0)))
    for (x, z, w, h, d, ry), (a, b) in zip([(9, 6, 5, 4, 5, .3), (4, 12, 4, 6, 4, .9), (-9, 8, 6, 3.5, 5, -.4), (-4, -12.5, 5, 5, 5, .2), (11, -5, 4.5, 3, 6, 1.1)], [((.74, .08, .12), Y_), ((.12, .36, .78), W_), ((.94, .92, .86), R_), ((.50, .18, .66), Y_), ((.10, .46, .20), R_)]): out += present((x, .45, z), (w, h, d), a, b, ry)
    return out


# ------------------------------------------------------------------ cake, nutcracker, stollen, cookies
def cake():
    R = 9.; out = [lathe([(0, 10.2), (.62, 12.3), (.74, 12.3), (.70, 11.9), (.30, 10.6), (.30, 8.8)], 'porc', 40, 'y', angle=40), lathe([(.3, R), (1.5, R), (2.7, R), (4.3, R), (5.8, R), (7.4, R)], 'ginger', 40, 'y').tint(lambda x, y, z: mix((.36, .17, .08), (.52, .27, .12), .5 + .5 * wob(x, y, z, 1.2)))]
    out[1].lit = .25; f = Field((-9.9, 9.9), (3.6, 9), (-9.9, 9.9), .15); r = np.hypot(f.X, f.Z); a = np.arctan2(f.Z, f.X); low = 6.3 - .95 * np.sin(a * 11 + 1.2 * np.sin(a * 3)) - .55 * np.sin(a * 17 + 1); d = smax(smax(r - 9.42 - .05 * wob(f.X, f.Y, f.Z, 1), f.Y - 8.15 - .05 * wob(f.X, 0 * f.Y, f.Z, .7), .7), np.maximum(low - f.Y, -(smax(r - 8.95, f.Y - 7.5, .1))), .45); out.append(solid(f, d, 'icing', 850, sym=False, longest=5))
    out += [piping([((R - .7) * math.cos(t), 8.25, (R - .7) * math.sin(t)) for t in np.linspace(0, TAU, 49)[:-1]], .52, 1.4, 6, closed=True), piping([(9.35 * math.cos(t), .55, 9.35 * math.sin(t)) for t in np.linspace(0, TAU, 49)[:-1]], .46, 1.25, 5, closed=True), lathe([(2.6, 9.12), (2.7, 9.2), (4.3, 9.2), (4.4, 9.12)], 'satin', 40, 'y')]
    for k in range(5):      # holly
        P, T = [], []; n = 12
        for j in range(n + 1): t = j / n; w = .95 * math.sin(PI * min(1, .04 + .94 * t)) ** .7 * (1 + .30 * math.cos(t * TAU * 3)); P.append([(3.6 * t, .25 + .35 * abs(u) + .3 * math.sin(PI * t), u * w) for u in (-1, 0, 1)]); T.append([np.array((.08, .33, .14)) * (1.5 if u == 0 else 1) for u in (-1, 0, 1)])
        out.append(sheet(P, 'paint', T).moved(rot('y', k * TAU / 5), (0, 8.05, 0)))
    return out + [col(ball((.62 * math.cos(q), 8.75, .62 * math.sin(q)), .58, 'candy', 10, 7), (.80, .05, .08)) for q in (0, 2.1, 4.2)] + [col(ball((6.3 * math.cos(q), 8.25, 6.3 * math.sin(q)), .42, 'candy', 7, 4), SWEET[k % 6]) for k, q in enumerate(np.arange(12) / 12 * TAU)]


def slice_():      # plate with a piece of the cake
    a = np.linspace(-.42, .42, 6); r = 6.2; top = [(0, 0)] + [(r * math.cos(t), r * math.sin(t)) for t in a]; out = [lathe([(0, 2.6), (.12, 3.0), (.55, 4.6), (.68, 4.7), (.66, 4.45), (.30, 3.1), (.28, 0)], 'porc', 30, 'y')]; V, F = [], []
    for y in (.35, 4.0): V += [(x - 3.4, y, z) for x, z in top]
    m = len(top); F += [[i, (i + 1) % m, m + i] for i in range(m)] + [[(i + 1) % m, m + (i + 1) % m, m + i] for i in range(m)]; p = smooth_part(V, F, 'ginger', 30)
    if np.einsum('ij,ij->i', np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]]), p.V[p.F].mean(1) - np.array([.6, 2, 0])).sum() < 0: p = smooth_part(V, [k[::-1] for k in F], 'ginger', 30)
    f = Field((-3.8, 3.4), (3.7, 5.1), (-3, 3), .1); d = smax(f.look(fillet([(x - 3.45, z * 1.04) for x, z in top], .1), f.X, f.Z), np.abs(f.Y - 4.3) - .42, .3); out += [p, solid(f, d, 'icing', 180, sym=False, longest=2)]
    return out + [col(ball((x, y, s * (.44 * (x + 3.4) + .02)), .26, 'candy', 5, 3, (1, 1, .4)), c) for s in (-1, 1) for x, y, c in ((-1.2, 1.4, (.55, .10, .08)), (.4, 2.6, (.85, .55, .12)), (1.4, 1.2, (.30, .10, .06)), (0, 1.0, (.20, .45, .12)), (1.6, 3.0, (.55, .10, .08)))] + [col(ball((.8, 4.9, 0), .5, 'candy', 9, 6), (.80, .05, .08))]


def nutcracker():      # faces +X, 26.8 high
    c_ = lambda p, c: col(p, c); L = lambda prof, c, n=18, at=(0, 0, 0): c_(lathe(prof, 'paint', n, 'y', at, angle=35), c); K, RD, SK, GN = (.05, .045, .05), (.74, .06, .09), (.95, .76, .60), (.08, .30, .15)
    out = [L([(0, 4.0), (.9, 3.95), (1.1, 3.6), (1.4, 3.5), (1.5, 0)], GN, 24), tube([(3.75 * math.cos(t), 1.0, 3.75 * math.sin(t)) for t in np.linspace(0, TAU, 25)[:-1]], .14, 'gold', 5, True)]
    for s in (-1, 1): out += [L([(1.5, .95), (2.2, .98), (5.6, .82), (6.0, 1.02), (6.5, 1.04), (6.6, .8)], K, 14, (0, 0, s * 1.12)), c_(ball((.7, 1.95, s * 1.12), 1, 'paint', 10, 5, (1.15, .62, .82)), K), L([(6.5, .92), (9.6, 1.05)], W_, 14, (0, 0, s * 1.12)), tube([(1.0 * math.cos(t), 6.55, s * 1.12 + 1.0 * math.sin(t)) for t in np.linspace(0, TAU, 13)[:-1]], .11, 'gold', 4, True)]
    out += [L([(8.9, 2.55), (9.0, 2.85), (10.0, 2.45), (12.5, 2.35), (14.8, 2.62), (15.7, 2.45), (16.1, 1.5)], RD, 22), L([(9.55, 2.66), (9.6, 2.75), (10.4, 2.68), (10.45, 2.5)], K, 22), rbox((2.62, 10.0, 0), (.4, 1.0, 1.2), .12, 'gold')] + [q for y in (11.4, 12.7, 14.0, 15.1) for q in [tube([(2.30 + .10 * (y > 13.5), y, -1.15), (2.55 + .10 * (y > 13.5), y - .12, 0), (2.30 + .10 * (y > 13.5), y, 1.15)], .10, 'gold', 4)] + [ball((2.55 + .12 * (y > 13.5), y - .1, s * .0 + s * 1.0), .19, 'gold', 6, 4) for s in (-1, 0, 1)]]
    for s in (-1, 1): out += [c_(tube([(0, 15.2, s * 2.8), (.1, 12.6, s * 3.45), (.5, 10.0, s * 3.35)], [.82, .74, .68], 'paint', 10), RD), c_(ball((.62, 9.15, s * 3.35), .72, 'paint', 9, 6, (1, 1.15, .8)), SK), tube([(.5 + .74 * math.cos(t), 10.1, s * 3.35 + .74 * math.sin(t)) for t in np.linspace(0, TAU, 12)[:-1]], .15, 'gold', 4, True), ball((0, 15.5, s * 2.75), 1, 'gold', 12, 4, (1.15, .55, 1.15), 0, PI / 2)] + [tube([(1.12 * math.cos(t), 15.5, s * 2.75 + 1.12 * math.sin(t)), (1.22 * math.cos(t), 14.7, s * 2.75 + 1.22 * math.sin(t))], .09, 'gold', 3) for t in np.arange(8) / 8 * TAU]
    out += [L([(15.9, 1.6), (16.2, 2.0), (19.7, 2.08), (19.9, 1.9)], SK, 20), c_(ball((2.12, 18.05, 0), .46, 'paint', 8, 6, (1.1, .9, .9)), (.90, .50, .40)), c_(rbox((2.02, 16.85, 0), (.35, .55, 2.0), .1, 'paint'), W_)] + [bx((2.21, 16.85, z), (.03, .5, .05), 'coal', skip=('-x',)) for z in (-.66, -.33, 0, .33, .66)] + [c_(ball((1.86, 18.75, s * .72), .36, 'paint', 8, 5, (.6, 1, 1)), W_) for s in (-1, 1)] + [ball((2.06, 18.75, s * .70), .20, 'coal', 6, 4, (.5, 1, 1)) for s in (-1, 1)] + [tube([(1.98, 19.25, s * .30), (2.02, 19.45, s * .72), (1.78, 19.30, s * 1.15)], .12, 'coal', 4) for s in (-1, 1)] + [c_(ball((1.86, 17.85, s * 1.05), .30, 'paint', 6, 4, (.4, 1, 1)), (.93, .56, .48)) for s in (-1, 1)]
    out += [tube([(2.2, 17.6, s * .12), (2.45, 17.45, s * .7), (2.15, 17.65, s * 1.45)], [.22, .24, .08], 'sugar', 6) for s in (-1, 1)] + [ball((1.75, 15.65, 0), 1, 'sugar', 11, 8, (.75, 1.25, 1.35))] + [ball((-.35, 18.2, s * 1.75), 1, 'sugar', 9, 6, (1.4, 1.7, .55)) for s in (-1, 1)] + [ball((-1.7, 18.0, 0), 1, 'sugar', 9, 6, (.6, 1.8, 1.6))]
    out += [L([(19.7, 2.2), (19.8, 2.3), (20.6, 2.28), (24.0, 2.52), (24.3, 2.45), (24.45, 0)], K, 22), tube([(2.32 * math.cos(t), 19.95, 2.32 * math.sin(t)) for t in np.linspace(0, TAU, 25)[:-1]], .20, 'gold', 5, True), tube([(2.52 * math.cos(t), 24.0, 2.52 * math.sin(t)) for t in np.linspace(0, TAU, 25)[:-1]], .14, 'gold', 5, True), lathe([(0, 1.0), (.14, .85), (.26, .4), (.42, .3), (.5, 0)], 'gold', 10, 'x', (2.35, 22.2, 0)), c_(rbox((2.35, 20.15, 0), (1.5, .16, 3.0), .07, 'paint', M=rot('z', -.25)), K), ball((1.9, 25.4, 0), 1, 'felt', 9, 8, (.62, 1.7, .62))]
    return out + [L([(0, .16), (13.5, .13)], (.45, .27, .13), 7, (1.5, 1.4, 4.0)), lathe([(14.6, .34), (15.2, .20), (16.6, .02), (16.7, 0)], 'silver', 6, 'y', (1.5, 0, 4.0)), c_(ball((1.22, 9.3, 3.85), .4, 'paint', 7, 5), SK)]


def stollen():      # board 30 x 13 along X, loaf on it
    f = Field((-15.2, 15.2), (-.1, 1.4), (-6.7, 6.7), .13); d = smax(smax(f.plan([(-15, -6.4), (15, -6.4), (15, 6.4), (-15, 6.4)], 1.6), np.abs(f.Y - .62) - .60, .3), -(np.hypot(f.X - 13.2, f.Z) - .7), .15); out = [cut_base(solid(f, d, 'wood', 420, sym=False, longest=9).tint(lambda x, y, z: mix((.62, .43, .25), (.46, .29, .16), .5 + .5 * wob(x * .3, y, z * 1.5, .9))), .05)]
    g = Field((-13.6, 5.6), (1.0, 6.9), (-4.9, 4.9), .13); u = (g.X + 4) / 9.2; w = 4.55 * np.sqrt(np.clip(1 - np.abs(u) ** 2.6, .0, 1)) + .02; h = 1.2 + (4.6 * np.clip(1 - np.abs(u) ** 2.8, 0, 1) ** .55) * (np.clip(1 - (g.Z / (w + .01)) ** 2, 0, 1) ** .55) + .16 * wob(g.X, 0 * g.Y, g.Z, .9); fold = .55 * np.exp(-((g.Z - 1.0 - .5 * np.sin(g.X * .4)) / .35) ** 2); loaf = smax(smax(np.abs(g.Z) - w, g.Y - h + fold, .8), 1.15 - g.Y, .1) * .7
    crumb = lambda x, y, z: mix((.60, .36, .16), (.78, .54, .28), step(1.2, 3.2, y + .4 * wob(x, y, z, 1))); out.append(solid(g, loaf, 'ginger', 420, sym=False, longest=4).tint(crumb)); low = 2.7 + .75 * wob(g.X, 0 * g.Y, g.Z, .55) + .4 * wob(g.X + 7, 0 * g.Y, g.Z, 1.3); out.append(solid(g, smax(loaf - .10, low - g.Y, .15), 'sugar', 560, sym=False, longest=4))
    def cut(x, lean, y):
        M = rot('z', lean); T = lambda p: p.moved(M, (x, y, 0)); s = [(3.7 * math.cos(t) * (1 if math.cos(t) > 0 else 1), max(-1.6, 2.7 * math.sin(t))) for t in np.linspace(0, TAU, 25)[:-1]]; q = Field((-.8, .8), (-1.8, 2.9), (-3.9, 3.9), .1); dd = smax(q.look(fillet(s, .2), q.Z, q.Y), np.abs(q.X) - .55, .2); L_ = [T(solid(q, dd, 'ginger', 220, sym=False, longest=2.4).tint(lambda x, y, z: mix((.93, .80, .55), (.66, .42, .20), step(-.45, -.02, q.look(fillet(s, .2), z.astype(np.float32), y.astype(np.float32))))))]
        L_ += [T(col(disc(.95, 1.24, 'waf', 12, 'x', (0, .3, 0)), (.95, .88, .62)))] + [T(col(ball((sx * .56, yy, zz), .27, 'candy', 5, 3, (.4, 1, 1)), c)) for sx in (-1, 1) for yy, zz, c in ((1.6, .9, (.50, .10, .07)), (.9, -1.9, (.85, .50, .10)), (-.6, 2.2, (.22, .09, .05)), (-.8, -.9, (.16, .42, .12)), (1.4, -1.0, (.22, .09, .05)), (.2, 2.6, (.85, .50, .10)), (-.9, .8, (.50, .10, .07)))]; return L_
    return out + cut(7.6, .55, 2.6) + cut(9.9, 1.05, 2.1) + [col(ball((x, 1.25, z), 1, 'waf', 6, 3, (.35, .16, .28), 0, PI / 2), (.80, .58, .32)) for x, z in ((6.0, 4.4), (11.8, 3.0), (8.2, -4.2), (12.0, -3.4), (6.6, -3.6), (10.4, 4.9))] + [ball((8.8, 1.2, 0), 1, 'sugar', 12, 3, (4.2, .10, 4.4), 0, PI / 2)]


def starcookie():
    s = [((2.75 if k % 2 == 0 else 1.35) * math.sin(k * PI / 5), (2.75 if k % 2 == 0 else 1.35) * math.cos(k * PI / 5)) for k in range(10)]; f = Field((-2.9, 2.9), (-.1, 1.1), (-2.9, 2.9), .07); d = f.look(fillet(s, .25), f.X, f.Z); S = lambda x, z: f.look(fillet(s, .25), x.astype(np.float32), z.astype(np.float32))
    out = [cut_base(solid(f, smax(d, np.abs(f.Y - .4) - .42, .3), 'ginger', 220, sym=False, longest=2.4).tint(lambda x, y, z: mix((.42, .22, .10), (.67, .41, .21), step(0, .5, -S(x, z)))), .04), cut_base(solid(f, smax(d + .38 + .05 * np.sin(np.arctan2(f.Z, f.X) * 13), np.abs(f.Y - .78) - .16, .14), 'icing', 170, sym=False, longest=2.4), .7)]
    return out + [ball((1.75 * math.sin(k * TAU / 5), .97, 1.75 * math.cos(k * TAU / 5)), .15, 'silver', 6, 3, (1, .8, 1), 0, PI / 2) for k in range(5)] + [col(ball((0, .92, 0), .34, 'candy', 8, 4, (1, .7, 1), 0, PI / 2), R_)]


def bauble(c, kind):      # middle at the origin, radius 2.1
    out = [ball((0, 0, 0), 2.1, 'silver', 18, 11).tint(lambda x, y, z: np.tile(c, (len(x), 1)))]; out[0].mat, out[0].lit = 'glass_', .9; w = np.array(W_) * .97; t = np.linspace(0, TAU, 33)[:-1]
    if kind == 0: out += [tube([(math.sqrt(4.41 - y * y) * math.cos(a), y, math.sqrt(4.41 - y * y) * math.sin(a)) for a in t], .055, 'icing', 3, True) for y in (.55, -.55)] + [tube([(math.sqrt(4.45 - y * y) * math.cos(a), y, math.sqrt(4.45 - y * y) * math.sin(a)) for a, y in ((k / 24 * TAU, .34 * (1 if k % 2 else -1)) for k in range(24))], .05, 'icing', 3, True)]
    if kind == 1:
        for k in range(6):
            n = np.array([math.cos(k * TAU / 6), .12, math.sin(k * TAU / 6)]); M = align(n)
            for j in range(3): a = j * PI / 3; q = [(math.sin(s) * math.cos(a), math.cos(s), math.sin(s) * math.sin(a)) for s in np.linspace(-.36, .36, 5)]; out.append(tube([M @ (np.array(v) * 2.11) for v in q], .055, 'icing', 3))
    if kind == 2: out += [tube([(2.11 * math.cos(b) * math.cos(a + b * .9), 2.11 * math.sin(b), 2.11 * math.cos(b) * math.sin(a + b * .9)) for b in np.linspace(-1.35, 1.35, 13)], .05, 'gold', 3) for a in np.arange(6) / 6 * TAU]
    return out + [lathe([(1.98, .62), (2.1, .66), (2.55, .60), (2.62, .45), (2.64, 0)], 'gold', 12, 'y'), tube([(.30 * math.cos(a), 2.9 + .30 * math.sin(a), 0) for a in np.linspace(0, TAU, 11)[:-1]], .075, 'gold', 5, True)]
MAT['glass_'] = ((.9, .9, .9), .07, .82, 1, 0)


def pole():      # start pole: a straight cane with a gold ball, 13.5 high
    return [cane([(0, 0, 0), (0, 12, 0)], .55, 10), ball((0, 12.6, 0), .95, 'gold', 14, 9), lathe([(11.75, .62), (11.85, .78), (12.05, .74)], 'gold', 12, 'y'), ball((0, 0, 0), 1, 'icing', 12, 4, (1.5, .7, 1.5), 0, PI / 2)]


# ------------------------------------------------------------------ sleigh and toy train (along X, front +X)
def sleigh():
    f = Field((-5, 4.6), (.9, 6.1), (-2.2, 2.2), .08); P = [(-4.1, 1.3), (3.0, 1.3, .8), (4.3, 2.5, .8), (4.35, 3.7, .4), (3.7, 3.5, .5), (2.7, 3.15, .8), (-1.6, 3.05, .8), (-2.4, 5.3, .5), (-4.0, 5.9, .4), (-4.7, 5.4, .5)]; wd = 1.95 + .10 * (f.Y - 2); d = smax(f.look(fillet(P, .3), f.X, f.Y), np.abs(f.Z) - wd, .25); d = smax(d, -smax(f.look(fillet([(-3.5, 2.2), (3.4, 2.2), (4.2, 7), (-3.6, 7)], .3), f.X, f.Y), np.abs(f.Z) - wd + .28, .1), .08)
    out = [col(solid(f, d, 'paint', 620, longest=5), (.70, .06, .10))]; g = lambda s: [(-4.55, 5.55, s * 2.25), (-3.6, 5.85, s * 2.3), (-2.5, 5.2, s * 2.25), (-1.7, 3.2, s * 2.1), (2.6, 3.25, s * 2.12), (4.2, 3.75, s * 2.15)]; out += [tube(g(s), .11, 'gold', 5, round_=.8) for s in (-1, 1)]
    for s in (-1, 1): out += [tube([(-4.6, .22, s * 1.6), (3.8, .22, s * 1.6), (5.4, .7, s * 1.6), (6.0, 1.9, s * 1.6), (5.4, 2.7, s * 1.6), (4.7, 2.4, s * 1.6), (4.9, 1.8, s * 1.6)], .17, 'gold', 6, round_=1.0)] + [tube([(x, .25, s * 1.6), (x + .15, 1.45, s * 1.5)], .11, 'gold', 5) for x in (-2.9, 0, 2.7)] + [tube([(-.9 + .9 * t * math.cos(t * 7), 2.25 + .5 * t * math.sin(t * 7), s * 2.0) for t in np.linspace(.15, 1, 12)], .07, 'gold', 4)]
    gc = [((.12, .36, .80), Y_), (W_, R_), ((.10, .46, .20), W_), ((.50, .18, .68), Y_)]
    for i, (x, z, w, y) in enumerate([(.2, -.7, 2.1, 2.3), (2.3, .5, 1.8, 2.3), (.6, 1.05, 1.5, 2.3), (1.6, -.6, 1.4, 4.1)]): out += present((x, y, z), (w, w * .95, w), *gc[i], i * .9)
    return out + [ball((-2.7, 3.2, 0), 1, 'felt', 12, 7, (1.2, 1.7, 1.5)).tint(lambda x, y, z: mix((.42, .24, .12), (.56, .34, .18), y - 2.5)), piping([(-2.7 + .9 * math.cos(t), 4.75, .9 * math.sin(t)) for t in np.linspace(0, TAU, 13)[:-1]], .2, .7, 5, mat='gold', closed=True)] + [ball((-4.0, 6.0, 0), 1, 'sugar', 9, 3, (.7, .3, 1.5), 0, PI / 2)]


TR, TG, TK, TC = (.72, .06, .09), (.08, .36, .19), (.06, .055, .06), (.93, .88, .76); P_ = lambda p, c: col(p, c)
def wheel(x, z, r, c=TR, spokes=8):
    s = 1 if z > 0 else -1; q = [P_(lathe([(-.14, r * .80), (-.16, r), (.12, r), (.16, r * .92), (.10, r * .80)], 'paint', 14, 'z'), c), P_(lathe([(.0, r * .82), (.02, 0)], 'paint', 16, 'z'), tuple(np.array(c) * .45)), lathe([(0, r * .26), (.2, r * .22), (.24, 0)], 'gold', 8, 'z')] + [P_(bx((0, 0, .06), (r * 1.62, r * .13, .10), 'paint', rot('z', k * PI / (spokes / 2)), ('-z', '-x', '+x')), c) for k in range(spokes // 2)]
    return [p.moved(np.diag([1., 1, s]), (x, r, z)) for p in q]
def under(L, xs, r): return [P_(rbox((0, 1.12, 0), (L - .4, .5, 2.7), .1, 'paint'), TK)] + [q for x in xs for z in (-1.38, 1.38) for q in wheel(x, z, r)] + [P_(disc(.42, .22, 'paint', 10, 'x', (sx * (L / 2 - .12), 1.15, sz * .85)), TC) for sx in (-1, 1) for sz in (-1, 1)] + [tube([(sx * (L / 2 - .3), 1.0, 0), (sx * (L / 2 + .3), 1.0, 0)], .12, 'gold', 5) for sx in (-1, 1)]


def loco():
    L = 11.4; X = lambda prof, mat, n=20, y=2.8, c=None: (lambda p: P_(p, c) if c else p)(lathe(prof, mat, n, 'x', (0, y, 0), angle=35)); out = [X([(-1.4, 1.25), (5.0, 1.25)], 'paint', c=TR)] + under(L, (3.1, .7, -1.7), .98) + [q for z in (-1.38, 1.38) for q in wheel(-4.2, z, .62)]
    out += [X([(5.0, 1.25), (5.02, 1.36), (5.75, 1.36), (5.9, 1.22), (5.95, .5), (6.0, 0)], 'paint', c=TK), X([(5.94, .62), (6.05, .55), (6.1, 0)], 'gold')] + [X([(x - .13, 1.26), (x - .1, 1.33), (x + .1, 1.33), (x + .13, 1.26)], 'gold') for x in (-.4, 1.6, 3.6)]
    out += [P_(lathe([(3.9, .62), (4.1, .46), (5.2, .44), (5.7, .78), (6.05, .82), (6.1, .66), (5.7, .5)], 'paint', 14, 'y', (4.6, 0, 0)), TK), tube([(4.6 + .80 * math.cos(t), 5.95, .80 * math.sin(t)) for t in np.linspace(0, TAU, 15)[:-1]], .09, 'gold', 5, True), lathe([(3.95, .66), (4.4, .60), (4.8, .52), (5.05, .28), (5.1, 0)], 'gold', 14, 'y', (2.5, 0, 0)), lathe([(3.95, .5), (4.3, .42), (4.35, .55), (4.5, .5), (4.7, .16), (4.75, 0)], 'gold', 12, 'y', (.5, 0, 0))]
    cab = [(-4.55, 1.35), (-1.35, 1.35), (-1.35, 4.85), (-4.55, 4.85)]; f = Field((-4.7, -1.2), (1.2, 5), (-1.75, 1.75), .06); d = smax(f.look(fillet(cab, .12), f.X, f.Y), np.abs(f.Z) - 1.62, .15); hole = smax(f.box((-2.95, 3.95, 0), (.72, .58, 9), .18), -(np.abs(f.Z) - 1.50), .02); d = smax(d, -hole, .03); out += [P_(solid(f, d, 'paint', 380, longest=4), TR), P_(rbox((-2.95, 5.02, 0), (4.1, .34, 3.75), .16, 'paint'), TK), ball((-2.95, 5.16, 0), 1, 'icing', 12, 3, (1.9, .32, 1.7), 0, PI / 2)]
    for s in (-1, 1): out += [bx((-2.95, 3.95, s * 1.52), (1.4, 1.1, .02), 'glow', skip=('-x', '+x', '-y', '+y')), tube([(-2.95 + x, 3.95 + y, s * 1.63) for x, y in ((-.72, -.58), (.72, -.58), (.72, .58), (-.72, .58))], .07, 'gold', 4, True), tube([(-4.3, 2.35, s * 1.64), (-1.6, 2.35, s * 1.64)], .06, 'gold', 4), rbox((.8, .98, s * 1.62), (4.9, .20, .12), .05, 'silver'), P_(rbox((1.6, 2.0, s * 1.45), (6.4, .16, .55), .06, 'paint'), TK), tube([(-1.3, 3.3, s * 1.32), (4.8, 3.3, s * 1.32)], .055, 'gold', 4)]
    return out + [P_(rbox((5.75, 3.95, 0), (.62, .74, .74), .12, 'paint'), TK), lathe([(6.05, .36), (6.16, .34), (6.2, 0)], 'hot', 12, 'x', (0, 3.95, 0))] + [P_(tube([(5.6, 1.15, z * 1.25), (6.75, .28, z * .42)], .10, 'paint', 4), TR) for z in (-1, -.6, -.2, .2, .6, 1)] + [P_(rbox((5.7, 1.2, 0), (.3, .5, 3.0), .1, 'paint'), TR), tube([(6.72, .26, -.5), (6.80, .26, 0), (6.72, .26, .5)], .09, 'gold', 4)]


def tub(L, c, h, y=1.45): f = Field((-L / 2, L / 2), (y - .1, y + h + .1), (-1.7, 1.7), .07); d = smax(f.box((0, y + h / 2, 0), (L / 2 - .3, h / 2, 1.58), .15), -f.box((0, y + h, 0), (L / 2 - .52, h - .3, 1.36), .1), .05); return [P_(solid(f, d, 'paint', 260, longest=7), c)] + [tube([(sx * (L / 2 - .3), y + h, sz * 1.58) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .09, 'gold', 5, True)] + [tube([(-L / 2 + .5, y + h * .3, s * 1.60), (L / 2 - .5, y + h * .3, s * 1.60)], .05, 'gold', 4) for s in (-1, 1)]
def tender():
    f = Field((-2.7, 2.7), (2.8, 4.6), (-1.4, 1.4), .09); d = f.ball((0, 3.1, 0), 1, (2.7, 1.15, 1.35)) + .16 * wob(f.X, f.Y, f.Z, 2.4); return tub(6.6, TG, 2.1) + under(6.6, (1.75, -1.75), .78) + [P_(solid(f, d, 'paint', 260, sym=False, hard=22, longest=3), (.10, .085, .09))]
def giftcar():
    L = 8.6; out = tub(L, TR, 1.6) + under(L, (2.5, -2.5), .78); gc = [((.12, .36, .80), Y_), (Y_, R_), ((.10, .46, .20), W_), (W_, R_), ((.50, .18, .68), Y_)]
    for i, (x, z, w, h, d, y) in enumerate([(-2.5, 0, 1.9, 2.4, 2.1, 1.9), (.1, -.35, 1.7, 2.9, 1.6, 1.9), (2.4, .15, 2.0, 2.2, 2.0, 1.9), (-1.0, .85, 1.1, 2.6, 1.0, 1.9), (1.3, .7, 1.0, 2.3, 1.0, 1.9)]): out += present((x, y, z), (w, h, d), *gc[i], (i - 2) * .12)
    return out
def treecar():
    L = 8.6; out = [P_(rbox((0, 1.62, 0), (L - .5, .55, 3.1), .12, 'paint'), TG), tube([(sx * (L / 2 - .3), 1.75, sz * 1.55) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))], .07, 'gold', 4, True)] + under(L, (2.5, -2.5), .78)
    for sz in (-1, 1): out += [tube([(x, 1.8, sz * 1.38), (x, 3.0, sz * 1.38)], .09, 'gold', 5) for x in (-3.6, -1.2, 1.2, 3.6)] + [tube([(-3.6, 2.9, sz * 1.38), (3.6, 2.9, sz * 1.38)], .06, 'gold', 4)]
    return out + [P_(lathe([(1.9, .75), (2.9, .98), (3.0, .95), (2.9, .8)], 'paint', 12, 'y'), TR)] + [p.moved(np.eye(3) * .78, (0, 2.3, 0)) for p in fir()] + [q for x, c in ((-2.6, ((.12, .36, .80), Y_)), (2.6, (W_, R_))) for q in present((x, 1.9, 0), (1.3, 1.1, 1.5), *c, .1)]
def caboose():
    L = 7.6; f = Field((-3.1, 3.1), (1.4, 4.4), (-1.7, 1.7), .06); d = f.box((0, 2.85, 0), (2.95, 1.42, 1.50), .12); hole = -9 * np.ones(f.shape, np.float32) * -1
    for x in (-1.75, 0, 1.75): hole = np.minimum(hole, np.maximum(f.box((x, 3.25, 0), (.46, .52, 9), .12), 1.40 - np.abs(f.Z)))
    out = [P_(solid(f, smax(d, -hole, .02), 'paint', 560, longest=5), TR)] + under(L, (2.15, -2.15), .78) + [P_(rbox((0, 4.42, 0), (L - .7, .30, 3.5), .14, 'paint'), TK), P_(rbox((0, 5.05, 0), (2.0, 1.1, 2.1), .12, 'paint'), TR), P_(rbox((0, 5.70, 0), (2.5, .24, 2.6), .11, 'paint'), TK), ball((0, 5.80, 0), 1, 'icing', 11, 3, (1.15, .28, 1.2), 0, PI / 2), piping([(-3.3, 4.62, -1.6), (3.3, 4.62, -1.6)], .16, .8), piping([(-3.3, 4.62, 1.6), (3.3, 4.62, 1.6)], .16, .8)]
    for s in (-1, 1): out += [bx((x, 3.25, s * 1.42), (.9, 1.02, .02), 'glow', skip=('-x', '+x', '-y', '+y')) for x in (-1.75, 0, 1.75)] + [tube([(x + a, 3.25 + b, s * 1.51) for a, b in ((-.46, -.52), (.46, -.52), (.46, .52), (-.46, .52))], .06, 'gold', 4, True) for x in (-1.75, 0, 1.75)] + [tube([(-2.8, 2.2, s * 1.52), (2.8, 2.2, s * 1.52)], .06, 'gold', 4), bx((0, 5.1, s * 1.06), (1.3, .55, .02), 'glow', skip=('-x', '+x', '-y', '+y'))]
    for e in (-1, 1): out += [P_(rbox((e * 3.35, 1.45, 0), (.85, .16, 3.0), .06, 'paint'), TK), tube([(e * 3.68, 1.5, -1.4), (e * 3.68, 2.7, -1.4), (e * 3.68, 2.7, 1.4), (e * 3.68, 1.5, 1.4)], .07, 'gold', 5, round_=.3)]
    return out + [lathe([(0, .16), (.08, .24), (.2, .2), (.22, 0)], 'hot', 8, 'x', (-3.0, 4.0, 0)).moved(np.diag([-1., 1, 1]), (-6.2, 0, 0)).tint(lambda x, y, z: np.tile((1, .16, .10), (len(x), 1)))]


BC = [((.74, .05, .09), 0), ((.93, .68, .24), 1), ((.10, .32, .80), 1), ((.06, .46, .18), 0), ((.84, .86, .90), 2), ((.48, .13, .64), 2)]
PROPS = dict(gumdrop=gumdrop, dragee=dragee, house1=lambda: house(), house2=lambda: house(style='pastel'), house3=lambda: house(style='choc'), house4=lambda: house(style='red'), church=church, fir=fir, snowman=snowman, gingerman=gingerman, lamp=lamp, skater1=lambda: skater((.72, .07, .11), W_), skater2=lambda: skater((.12, .36, .80), Y_), skater3=lambda: skater((.08, .46, .19), R_),
             pondrim=pondrim, bench=bench, mug=mug, marsh=marsh, slab=slab, bow=bow, wreath=wreath, xmastree=xmastree, cake=cake, slice=slice_, nutcracker=nutcracker, stollen=stollen, starcookie=starcookie, pole=pole, sleigh=sleigh, loco=loco, tender=tender, giftcar=giftcar, treecar=treecar, caboose=caboose,
             **{f'bauble{k + 1}': (lambda c=c, q=q: bauble(c, q)) for k, (c, q) in enumerate(BC)})
