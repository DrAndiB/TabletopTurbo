"""Corner Pocket: rack, chalk, pocket leathers and what lies on the pool table. In table units (1 cm). Foot at y = 0 unless noted; print on pad, phone and labels comes from the game."""
from vh_lib import *
from garden import mix, lay, step, wob, sheet, join, paint
from gingerbread import col, facet, bx as _bx
from toybox import cap, chain, extr, fuzz
from fouer import lit
from pinball import fluted
from watchmaker import loft, slab, at, screw
cos, sin = math.cos, math.sin
def bx(c, size, *a, **k): p = _bx(c, size, *a, **k); return lit(p, .85) if sorted(size)[1] > 2.4 else p
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 28 weathered wood, 35/36 smooth wood along X / upright, 40 leather)
from desk import wood_pencil, leadtip
MAT.update(any=((1, 1, 1), .6, 0, 0, 0), gloss=((1, 1, 1), .22, 0, .8, 0), satin=((1, 1, 1), .45, 0, .3, 0), maple=((.74, .47, .23), .32, 0, .7, 35), dark=((.23, .12, .065), .32, 0, .7, 35), brass=((.82, .64, .34), .28, .7, .2, 0), chrome=((.82, .84, .87), .18, .75, .3, 0), steel=((.74, .76, .79), .28, .7, .1, 0), hide=((.26, .145, .08), .5, 0, .3, 40), vinyl=((.36, .10, .08), .36, 0, .5, 40),
           cord=((.52, .42, .29), .85, 0, 0, 0), dust=((1, 1, 1), .96, 0, 0, 0), dustm=((1, 1, 1), .96, 0, 0, 1), paper=((.93, .90, .83), .9, 0, 0, 0), coinm=((1, 1, 1), .32, .65, 0, 1), shellm=((1, 1, 1), .82, 0, 0, 1), rubber=((.05, .05, .055), .7, 0, 0, 0), fruit=((1, 1, 1), .35, 0, .5, 0), glaze=((.17, .25, .34), .2, 0, .8, 0), froth=((.98, .955, .89), .8, 0, 0, 0))
G0 = np.eye(3); CHB = np.array((.20, .42, .76))


def rack():      # triangle round the balls: apex at the origin pointing to +X; the game's bars run between (0,0) and (-29.16, +-16.8) or so; BACK, HALF as there
    R = 2.85; off = R + .75; dx = R * 2 * math.sqrt(3) / 2 + .02; bk = -(off * 2 + 4 * dx + off); hw = 4 * R + off * math.sqrt(3); P = [np.array((0, 0.)), np.array((bk, -hw)), np.array((bk, hw))]; out = []; r = 2.2; n = 7
    def ring(w, y):      # rounded triangle, w outwards from the middle line
        pts = []
        for i in range(3):
            p, a, b = P[i], P[i - 1], P[(i + 1) % 3]; u = (a - p) / np.linalg.norm(a - p); v = (b - p) / np.linalg.norm(b - p); h = (u + v) / np.linalg.norm(u + v); half = math.acos(np.clip(u @ v, -1, 1)) / 2; c = p + h * r / math.sin(half); a0 = math.atan2(-(np.array((-u[1], u[0])) @ h) * -u[0] * 0 - h[1], -h[0]); sp = PI / 2 - half
            for k in np.linspace(-1, 1, n): t = a0 + k * sp; pts.append((c[0] + (r + w) * cos(t), y, c[1] + (r + w) * sin(t)))
        a = np.array(pts); a = a[np.argsort(np.arctan2(a[:, 2], a[:, 0] - bk * .62))]; s = np.sum(a[:, 0] * np.roll(a[:, 2], -1) - np.roll(a[:, 0], -1) * a[:, 2]); return a if s > 0 else a[::-1]
    prof = [(-.74, .25), (-.60, 0), (.60, 0), (.76, .25), (.76, 2.55), (.55, 2.95), (.25, 3.05), (-.25, 3.05), (-.55, 2.95), (-.74, 2.55), (-.74, .25)]; rows = [np.r_[q, q[:1]] for q in (ring(w, y) for w, y in prof)]; p = grid_part(rows, 'maple', 45); t = p.V[p.F]; nn = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); up = t.mean(1)[:, 1] > 3.0; p = p if nn[up][:, 1].sum() > 0 else grid_part(rows, 'maple', 45, True); out.append(p)
    a, b = ring(.775, 1.95), ring(.775, 1.60); q = grid_part([np.r_[a, a[:1]], np.r_[b, b[:1]]], 'brass', 45); m = np.array([bk * .66, 1.7, 0]); t = q.V[q.F]; nn = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); q = q if np.einsum('ij,ij->i', nn, t.mean(1) - m).sum() > 0 else grid_part([np.r_[a, a[:1]], np.r_[b, b[:1]]], 'brass', 45, True); return out + [lit(q, 1)]
def chalk():      # cube of cue chalk, 2.3 wide, centre at the origin: paper on the sides, hollowed by the tips on top
    f = Field((-1.3, 1.3), (-1.3, 1.3), (-1.3, 1.3), .05); d = f.box((0, 0, 0), (1.15, 1.15, 1.15), .10); d = smax(d, -(np.sqrt((f.X - .05) ** 2 + (f.Y - 2.05) ** 2 + (f.Z + .07) ** 2) - 1.28), .06); d = d + .010 * wob(f.X, f.Y, f.Z, 9.); d = np.maximum(d, -.0 + (np.abs(f.X) + np.abs(f.Y) + np.abs(f.Z) - 3.18) * .577)
    p = solid(f, d, 'dust', 460, sym=False, longest=.75, hard=50); BL2 = np.array((.10, .25, .55)); W = np.array((.93, .91, .85))
    p.tint(lambda x, y, z: lay(np.tile(CHB, (len(x), 1)) * (1 + .10 * wob(x, y, z, 6.))[:, None], CHB * 1.35 + .05, .7 * step(.9, 1.15, y) * step(.75, 1.0, np.hypot(x, z)))); out = [p]
    h, c = 1.175, .12; O = []      # paper wrapped round the four sides: outline with rounded corners
    for q in range(4):
        for t in np.linspace(-.5, .5, 6)[:-1]: O.append((q * PI / 2, h, t * 2 * (h - c)))
        for a in (0, PI / 6, PI / 3): O.append((q * PI / 2 + a, None, a))
    pt = lambda o: (h * cos(o[0]) - o[2] * sin(o[0]), h * sin(o[0]) + o[2] * cos(o[0])) if o[1] else ((h - c) * (cos(o[0] - o[2]) - sin(o[0] - o[2])) + c * cos(o[0]), (h - c) * (sin(o[0] - o[2]) + cos(o[0] - o[2])) + c * sin(o[0])); X = [pt(o) for o in O]; X.append(X[0]); n = len(X)
    tear = [.62 + .05 * sin(k * 2.3) + .05 * sin(k * 5.1) for k in range(n)]; tear[-1] = tear[0]
    for rows, cc in (([[-1.13] * n, [-.55] * n], BL2), ([[-.55] * n, [.30] * n], W), ([[.30] * n, tear], BL2)):
        P = [[(x, y, z) for (x, z), y in zip(X, r)] for r in rows]; p = grid_part(P, 'paper', 40); t = p.V[p.F]; nn = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); p = p if np.einsum('ij,ij->i', nn, t.mean(1) * (1, 0, 1)).sum() > 0 else grid_part(P, 'paper', 40, True); out.append(lit(col(p, cc), 1))
    L = dict(C=[(1, 1, 0, 1), (0, 1, 0, 0), (0, 0, 1, 0)], H=[(0, 0, 0, 1), (1, 0, 1, 1), (0, .5, 1, .5)], A=[(0, 0, .5, 1), (.5, 1, 1, 0), (.2, .38, .8, .38)], L=[(0, 1, 0, 0), (0, 0, 1, 0)], K=[(0, 0, 0, 1), (0, .42, 1, 1), (.3, .55, 1, 0)])
    for i in range(4):
        for k, ch in enumerate('CHALK'):
            for x0, y0, x1, y1 in L[ch]: x0, x1 = -.80 + k * .345 + .23 * x0, -.80 + k * .345 + .23 * x1; y0, y1 = -.29 + .34 * y0, -.29 + .34 * y1; out.append(lit(col(_bx(((x0 + x1) / 2, (y0 + y1) / 2, h + .004), (math.hypot(x1 - x0, y1 - y0) + .05, .06, .006), 'any', rot('z', math.atan2(y1 - y0, x1 - x0)), skip=('-x', '+x', '-y', '+y', '-z')).moved(rot('y', i * PI / 2)), BL2 * .7), 1))
    return out
def chalkbit(): return [facet(ball((0, .35, 0), 1, 'dustm', 6, 4, (.95, .62, .8)), lambda x, y, z: (1 + .15 * sin(x * 7 + z * 5),) * 3)]
def leather(side):      # rolled leather round a pocket, over the wooden rail: open towards +X (the table); the game's radius: 6.5 at the corners, 6.6 at the sides; y = 0 is the top of the rail
    R = 6.6 if side else 6.5; h = 1.36 if side else 2.05; a = np.linspace(PI - h, PI + h, 23); n = 11; rows = []
    for i, t in enumerate(a):
        k = 1 + .10 * math.exp(-min(i, 22 - i) ** 2 / 2.) * 2; c = np.array((cos(t), 0, sin(t))); rows.append([c * (R + .18 + .86 * k * cos(q)) + np.array((0, .02 + .72 * k * sin(q), 0)) for q in np.linspace(0, TAU, n)])
    p = grid_part(rows, 'hide', 60); t = p.V[p.F]; nn = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0]); up = t.mean(1)[:, 1] > .4; p = p if nn[up][:, 1].sum() > 0 else grid_part(rows, 'hide', 60, True); out = [p]
    for t in (a[0], a[-1]): c = np.array((cos(t), 0, sin(t))); out.append(ball(c * (R + .18) + (0, .03, 0), 1.0, 'hide', 10, 7, (.95, .80, .95)))
    for i in range(1, 44):      # stitches along the inner edge
        t = PI - h + 2 * h * i / 44; c = np.array((cos(t), 0, sin(t))); e = np.array((-sin(t), 0, cos(t))); q = c * (R - .30) + np.array((0, .60, 0)); out.append(lit(tube([q - e * .11, q + np.array((0, .05, 0)), q + e * .11], .055, 'cord', 4), 1))
    for t in np.linspace(PI - h * .8, PI + h * .8, 4 if side else 5): c = np.array((cos(t), 0, sin(t))); q = c * (R + .72); out.append(lit(lathe([(0, .30), (.10, .28), (.19, .16), (.22, 0)], 'brass', 9, 'y', (q[0], .52, q[2]), 60), 1))
    return out
def net():      # crocheted bag of a pocket, radius 6.2 at y = -3 below the leather collar, hanging to -13.5
    out = []; prof = lambda v: (np.interp(v, [0, .3, .6, .85, 1], [6.15, 6.0, 5.5, 4.3, 2.4]), -2.6 - 10.6 * v)
    n = 14
    for s in (-1, 1):
        for i in range(n):
            pts = []
            for v in np.linspace(0, 1, 7): r, y = prof(v); t = (i + s * v * 2.6) / n * TAU; pts.append((r * cos(t), y, r * sin(t)))
            out.append(lit(tube(pts, .13, 'cord', 4, caps=False), .55))
    out.append(lit(lathe([(-2.4, 6.02), (-2.75, 6.02)], 'cord', 24, 'y'), .6)); return out


# ------------------------------------------------------------------ lemon, pencil, coins, nuts
def lemon():      # slice of lemon, 2.6 radius, .55 thick
    Y, PI_, W = np.array((.96, .80, .10)), np.array((.97, .90, .42)), np.array((.98, .95, .78)); out = [col(lathe([(.02, 2.45), (.10, 2.6), (.45, 2.6), (.53, 2.45)], 'fruit', 30, 'y', angle=40), Y), lit(col(lathe([(.52, 2.46), (.545, 2.3), (.545, 0)], 'fruit', 30, 'y', angle=40), W), .95)]
    for i in range(9):
        a0, a1 = i / 9 * TAU + .07, (i + 1) / 9 * TAU - .07; am = (a0 + a1) / 2; o = lambda k, y: [((.38 + (1.98 - .38) * k) * cos(am) if False else cos(t) * r, y, sin(t) * r) for t, r in [(am, .32 + .12 * (1 - k))] + [(a0 + (a1 - a0) * u, 2.02 - .16 * (1 - k) * 1.5) for u in np.linspace(.06 * (1 - k) * 3, 1 - .06 * (1 - k) * 3, 6)]]
        out.append(lit(col(loft([o(1, .54), o(.7, .60)], 'fruit', 40), PI_ * (1 - .05 * (i % 2))), .98))
    return out
def stub():      # short golf pencil, 9.4 long, along X, point at +X, lying on a flat
    q = [p.moved(np.diag([1., 1, 1]), (-3.0, .385, 0)) for p in wood_pencil(-1.4, 'gloss') + leadtip('rubber')]; q[0] = col(q[0], (.13, .37, .20)); q[1].mat = 'any'; q[1] = col(q[1], (.88, .70, .47)); return q + [col(lathe([(-4.44, 0), (-4.42, .36), (-4.40, .41)], 'any', 12, 'x', (0, .385, 0), 30), (.85, .66, .42)), col(lathe([(-3.0, .437), (-3.0, .445), (-2.7, .445), (-2.7, .437)], 'any', 6, 'x', (0, .385, 0), a0=PI / 6, a1=PI / 6 + TAU), (.90, .80, .45))]
def coin():      # 1.2 radius, .2 thick, centre at the origin, in the instance's colour; both faces alike
    out = [lathe([(-.10, 1.05), (-.10, 1.14), (-.07, 1.2), (.07, 1.2), (.10, 1.14), (.10, 1.05), (.065, 1.0), (.065, 0)], 'coinm', 28, 'y', angle=35)]; st = [((.62 if i % 2 == 0 else .27) * cos(PI / 2 + i * PI / 5), (.62 if i % 2 == 0 else .27) * sin(PI / 2 + i * PI / 5)) for i in range(10)]
    return out + [lit(slab(st, .055, .10, 'coinm', .025, 20), 1)] + [lit(ball((.83 * cos(a), .065, .83 * sin(a)), .05, 'coinm', 5, 3, (1, .6, 1)), 1) for a in np.linspace(0, TAU, 13)[:-1]]
def nut():      # peanut kernel, about 1 long, centre at the origin, in the instance's colour (light, times it)
    return [ball((0, 0, 0), 1, 'shellm', 9, 6, (.62, .40, .40)).tint(lambda x, y, z: np.tile((1.0, 1.0, 1.0), (len(x), 1)) * (1 - .22 * step(.10, .02, np.abs(z)))[:, None])]
def shell(whole):      # peanut shell along X, about 2.4 long, foot at y = 0: whole or an empty half
    f = Field((-1.6, 1.6), (-.1, 1.3), (-.75, .75), .055); X, Y, Z = f.X, f.Y, f.Z; r = .50 + .09 * np.cos(X * 3.0 + PI) ; t = np.arctan2(Z, Y - .5); d = np.sqrt((np.maximum(np.abs(X) - .75, 0)) ** 2 + (Y - .5) ** 2 + Z ** 2) - r + .035 * np.sin(t * 9) * (1 + .4 * np.sin(X * 11)) + .02 * np.sin(X * 13 + t * 3)
    if not whole: d = np.maximum(d, Y - .52); d = smax(d, -(np.sqrt((np.maximum(np.abs(X) - .72, 0)) ** 2 + (Y - .52) ** 2 + Z ** 2) - r + .09), .03)
    p = solid(f, d, 'shellm', 300 if whole else 340, sym=False, longest=.6, hard=45); return [p.tint(lambda x, y, z: np.tile((1.0, .98, .95), (len(x), 1)) * (1 + .10 * np.sin(np.arctan2(z, y - .5) * 9) - .30 * (0 if whole else 1) * step(.42, .30, np.hypot(y - .52, z)))[:, None])]
def bowl(): return [lathe([(0, 0), (0, 2.3), (.12, 2.6), (.35, 2.75), (.6, 2.65), (1.2, 3.35), (2.3, 4.15), (3.2, 4.48), (3.42, 4.5), (3.5, 4.38), (3.4, 4.22), (2.4, 3.9), (1.4, 3.1), (.9, 2.0), (.8, 0)], 'glaze', 40, 'y', angle=45)] + [lit(col(lathe([(2.75, 4.40), (2.8, 4.44), (3.0, 4.50), (3.05, 4.47)], 'gloss', 40, 'y'), (.86, .82, .70)), 1)]
def crown(up=True):      # crown cap of 1.4 radius with 21 teeth; up: printed side on top (the star), else the inside with its liner
    n = 85; t = np.linspace(0, TAU, n); w = lambda r, k, y, j=0.: np.stack([r * (1 + k * np.cos(21 * t)) * np.cos(t), np.full(n, y) + j * np.cos(21 * t), r * (1 + k * np.cos(21 * t)) * np.sin(t)], 1); R = [w(.02, 0, .60), w(1.05, 0, .60), w(1.22, .0, .54), w(1.33, .02, .36), w(1.46, .055, .04, .04), w(1.40, .055, .02, .04), w(1.26, .02, .34), w(1.12, 0, .47), w(.02, 0, .50)]
    p = grid_part(R, 'gloss', 45); s = p.V[p.F]; nn = np.cross(s[:, 1] - s[:, 0], s[:, 2] - s[:, 0]); k = s.mean(1)[:, 1] > .58; p = p if nn[k][:, 1].sum() > 0 else grid_part(R, 'gloss', 45, True); A = np.array((.70, .15, .12)) if up else np.array((.85, .70, .32)); p.tint(lambda x, y, z: np.where(((y < .49) & (np.hypot(x, z) < 1.2))[:, None], np.array((.85, .82, .72)), A)); out = [lit(p, .8)]
    if up: C = np.array((.96, .92, .84)); st = [((.55 if i % 2 == 0 else .23) * cos(PI / 2 + i * PI / 5), (.55 if i % 2 == 0 else .23) * sin(PI / 2 + i * PI / 5)) for i in range(10)]; out += [lit(col(slab(st, .595, .62, 'gloss', .01, 20), C), 1), lit(col(lathe([(.60, .92), (.615, .90), (.615, .80), (.60, .78)], 'gloss', 30, 'y'), C), 1)]; return out
    out.append(lit(col(lathe([(.40, 1.08), (.42, .98), (.46, .9), (.46, 0)], 'any', 24, 'y').moved(np.diag([1., -1., -1.]), (0, .86, 0)), (.88, .85, .76)), .8)); return [q.moved(np.diag([1., -1., -1.]), (0, .62, 0)) for q in out]
def keys():      # two keys and a leather fob on a ring; about the origin as in the game
    out = [tube([(1.5 * cos(a), .16, 1.5 * sin(a)) for a in np.linspace(0, TAU, 29)[:-1]], .12, 'steel', 7, closed=True), tube([(1.44 * cos(a), .34, 1.44 * sin(a)) for a in np.linspace(.4, 4.2, 18)], .10, 'steel', 7)]
    def key(mat, ry, x, z, y, kind):
        t = np.linspace(.42, TAU - .42, 17); P = [(1.22 * cos(a), 1.22 * sin(a) * (1 if kind else .92)) for a in t] + [(4.5, -.36), (4.9, -.1), (4.9, .1), (4.55, .24), (4.2, .10), (3.9, .36), (3.5, .12), (3.2, .34), (2.8, .16), (2.4, .42), (1.5, .42)]; q = [slab([(a, b) for a, b in P], 0, .17, mat, .04, 25), lit(col(disc(.36, .01, 'any', 12, 'y', (-.45, .173, 0)), (.05, .11, .07)), 1), lit(tube([(1.3, .175, -.08), (4.6, .175, -.08)], .05, mat, 4), 1), lit(lathe([(.17, .66), (.20, .62), (.20, .5), (.17, .47)], mat, 16, 'y', (.30, 0, 0)), 1)]
        return [p.moved(rot('y', ry), (x, y, z)) for p in q]
    out += key('brass', .25, 1.6, .3, .02, 0) + key('steel', -.6, 1.1, -1.0, .24, 1)
    fob = [(-1.5, -.55), (-1.1, -.9), (1.2, -.75), (1.75, -.28), (1.75, .28), (1.2, .75), (-1.1, .9), (-1.5, .55)]; out += [p.moved(rot('y', .7), (-2.7, .02, .95)) for p in [slab(fob, 0, .36, 'hide', .10, 30), lit(lathe([(.36, .3), (.42, .24), (.42, 0)], 'brass', 10, 'y', (1.35, 0, 0)), 1), lit(tube([(-1.2, .38, -.62), (1.1, .38, -.5), (1.1, .38, .5), (-1.2, .38, .62), (-1.2, .38, -.62)], .04, 'cord', 4), 1)]]; return out
def bridge():      # mechanical bridge along Z: head at z = -47, bumper at +48.3; middle of the shaft at x = 0
    M = np.array([[0, 0, 1.], [0, 1, 0], [1, 0, 0]]) @ np.diag([1., 1, -1]) if False else rot('y', PI / 2); L = [lathe([(-46.4, .55), (-45.4, .72), (-43.2, .72), (-43.0, .64)], 'brass', 16, 'x', (0, .8, 0), 35), lathe([(-43.1, .60), (0, .69), (46.2, .78)], 'dark', 16, 'x', (0, .8, 0)), lathe([(46.1, .80), (46.4, .84), (47.6, .84), (48.2, .7), (48.3, 0)], 'rubber', 14, 'x', (0, .84, 0), 40)] + [lit(lathe([(x, .70 + .0017 * x), (x + .02, .74 + .0017 * x), (x + .4, .74 + .0017 * x), (x + .42, .70 + .0017 * x)], 'brass', 16, 'x', (0, .8, 0), 35), 1) for x in (20., 21.2, 40.)]
    out = [p.moved(rot('y', -PI / 2)) for p in L]; sgn = np.sign(out[0].V[:, 2].mean()); out = out if sgn < 0 else [p.moved(rot('y', PI)) for p in out]; P = [(-4.6, 0), (-4.75, -1.4), (-4.2, -3.1)]
    for nx in (-3.0, 0, 3.0): P += [(nx - .95 + (.0 if nx > -3 else 0), -3.35)] + [(nx + .85 * cos(a), -3.3 + .85 * sin(a) * 1.05) for a in np.linspace(PI, 0, 7)[1:-1]] + [(nx + .95, -3.35)]
    P += [(4.2, -3.1), (4.75, -1.4), (4.6, 0), (1.6, .75), (-1.6, .75)]; out.append(slab([(x, z - 46.6) for x, z in P], .06, .62, 'brass', .12, 30)); return out + [lit(p.moved(G0, (0, 0, 0)), 1) for p in screw(0, .62, -47.0, .4, .5, 'steel')]
def froth():      # head of the pint, 3.95 radius, from 0 to 2.6
    f = Field((-4.3, 4.3), (-.1, 3.2), (-4.3, 4.3), .16); d = smax(np.hypot(f.X, f.Z) - 3.8 - .05 * f.Y, np.abs(f.Y - 1.1) - 1.05, .5); d = smin(d, f.ball((.4, 1.5, -.3), 1, (3.1, 1.1, 3.0)), .4) + .05 * wob(f.X, f.Y, f.Z, 3.); g = np.random.default_rng(1); return [solid(f, d, 'froth', 420, sym=False, longest=2.)] + [lit(ball((q * cos(a), 2.2 + .25 * (1 - q / 3.6), q * sin(a)), g.uniform(.10, .26), 'froth', 6, 4), 1) for q, a in zip(3.4 * np.sqrt(g.uniform(0, 1, 26)), g.uniform(0, TAU, 26))]
def crownfoil():      # crown cap and gold foil of the bottle, neck radius 1.3; y as on the bottle (foil 17.6 to 21.6, cap to 23.7)
    q = crown(True); G = np.array((.82, .64, .30)); f = np.linspace(0, TAU, 41); r = lambda y, R, k: np.stack([R * (1 + k * np.cos(13 * f)) * np.cos(f), y + (.18 * np.cos(5 * f) if y < 18 else 0) + 0 * f, R * (1 + k * np.cos(13 * f)) * np.sin(f)], 1)
    rows = [r(17.6, 1.75, .02), r(19.0, 1.44, .02), r(21.6, 1.36, .012), r(21.9, 1.52, .0), r(22.7, 1.52, 0)]; p = grid_part(rows, 'brass', 50); s = p.V[p.F]; nn = np.cross(s[:, 1] - s[:, 0], s[:, 2] - s[:, 0]); m = s.mean(1); p = p if (nn[:, 0] * m[:, 0] + nn[:, 2] * m[:, 2]).sum() > 0 else grid_part(rows, 'brass', 50, True); return [lit(p, .95)] + [x.moved(np.diag([1.10, 1.25, 1.10]), (0, 22.75, 0)) for x in q]
def stool():      # bar stool, seat top at y = 72.3 above the floor, 18.7 radius: buttoned vinyl, chrome legs with a foot ring
    n = 49; a = np.linspace(0, TAU, n); rows = []
    for r, y in ((14.5, 62.7), (17.3, 63.4), (18.5, 65.6), (18.7, 68.2), (18.0, 70.6), (16.2, 71.8), (13.4, 72.1), (10.4, 72.2), (7.4, 72.2), (4.4, 72.1), (1.6, 71.9), (.02, 71.4)):
        dip = lambda q: 1.5 * np.exp(-((r - 10.4) / 2.6) ** 2 - ((np.mod(a / TAU * 6 + .5, 1) - .5) * TAU / 6 * r / 2.6) ** 2) + 1.2 * math.exp(-(r / 2.4) ** 2); rows.append(np.stack([r * np.cos(a), y - dip(0) + (.35 * np.cos(a * 12) if 11.5 < r < 17 else 0), r * np.sin(a)], 1))
    p = grid_part(rows, 'vinyl', 60); s = p.V[p.F]; nn = np.cross(s[:, 1] - s[:, 0], s[:, 2] - s[:, 0]); k = s.mean(1)[:, 1] > 71.5; p = p if nn[k][:, 1].sum() > 0 else grid_part(rows, 'vinyl', 60, True); out = [p] + [lit(tube([(R * cos(t), y, R * sin(t)) for t in np.linspace(0, TAU, 45)[:-1]], .42, 'vinyl', 6, closed=True), .95) for R, y in ((18.75, 66.2),)]
    out += [lit(ball((10.4 * cos(t), 70.85, 10.4 * sin(t)), .85, 'vinyl', 9, 5, (1, .5, 1)), 1) for t in np.linspace(0, TAU, 7)[:-1]] + [lathe([(60.0, 12.6), (60.2, 13.2), (62.4, 14.2), (62.8, 14.2)], 'chrome', 36, 'y', angle=35), lit(col(disc(12.6, .1, 'any', 24, 'y').moved(np.diag([1., -1, -1]), (0, 60.0, 0)), (.1, .1, .11)), .5)]
    for i in range(4): t = i * PI / 2; out += [tube([(9.5 * cos(t), 60.6, 9.5 * sin(t)), (19 * cos(t), 1.2, 19 * sin(t))], [.95, .85], 'chrome', 10), lathe([(0, 1.3), (.2, 1.5), (1.4, 1.3), (1.8, .9)], 'rubber', 12, 'y', (19.1 * cos(t), 0, 19.1 * sin(t)), 40)]
    return out + [tube([(15.2 * cos(t), 26, 15.2 * sin(t)) for t in np.linspace(0, TAU, 41)[:-1]], .85, 'chrome', 9, closed=True)]
def pad():      # score pad 9.5 x 12.6: backing card and 14 slightly shifted sheets, glued edge at -Z; the written sheet comes from the game at y = .56
    out = [col(rbox((0, .06, 0), (9.6, .11, 12.7), .04, 'any'), (.42, .33, .22))]
    for i in range(6): out.append(lit(col(_bx((.05 * sin(i * 2.1), .115 + (i + .5) * .072, .06 * sin(i * 1.3) + .02 * i), (9.5, .066, 12.55), 'any', skip=('-y',)), np.array((.94, .92, .85)) * (1 - .07 * (i % 2))), .95))
    return out + [lit(col(rbox((0, .33, -6.28), (9.56, .50, .16), .05, 'any'), (.62, .16, .14)), .95)]


PROPS = dict(rack=rack, chalk=chalk, chalkbit=chalkbit, leatherc=lambda: leather(False), leathers=lambda: leather(True), net=net, lemon=lemon, stub=stub, coin=coin, nut=nut, shell0=lambda: shell(True), shell1=lambda: shell(False), bowl=bowl, crown=crown, crownin=lambda: crown(False), keys=keys, bridge=bridge, froth=froth, crownfoil=crownfoil, stool=stool, pad=pad)
