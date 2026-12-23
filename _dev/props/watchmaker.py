"""Watchmaker's Bench: the tools lying round the open movement, the pocket watch's case and hands, and small parts of the movement
(screws, jewels, balance cock, pallet fork, crown). In table units. Foot at y = 0 unless noted; writing, glass and the wheels come from the game."""
from vh_lib import *
from garden import mix, lay, step, wob, sheet, align
from gingerbread import col, facet, bx as _bx
from toybox import extr, fuzz
from fouer import lit
from pinball import fluted
cos, sin = math.cos, math.sin
def bx(c, size, *a, **k): p = _bx(c, size, *a, **k); return lit(p, .85) if sorted(size)[1] > 2.4 else p
# colour, roughness, metal, lacquer, surface (js/props.js: 1 times the instance's colour, 20 glowing: strength / 4 in the place of the roughness)
MAT.update(gilt=((.88, .71, .37), .24, .86, 0, 0), giltd=((.56, .42, .19), .40, .8, 0, 0), brassy=((.93, .80, .48), .16, .88, 0, 0), stl=((.80, .82, .85), .17, .92, 0, 0), stld=((.52, .54, .58), .32, .9, 0, 0), knurl=((.78, .80, .83), .38, .62, 0, 0),
           blu=((.24, .42, .95), .22, .88, .3, 0), bluh=((.40, .60, 1), .16, .85, .3, 0), any=((1, 1, 1), .6, 0, 0, 0), gloss=((1, 1, 1), .28, 0, .7, 0), blk=((.055, .055, .065), .34, 0, .6, 0), blkm=((.05, .05, .055), .7, 0, 0, 0), hole=((.016, .013, .012), .9, 0, 0, 0),
           ruby=((.78, .03, .13), .07, 0, 1, 0), rubyl=((.95, .16, .26), .06, 0, 1, 0), sink=((.36, .01, .05), .12, 0, 1, 0), lens=((.40, .52, .58), .04, .1, 1, 0), oil=((.80, .52, .13), .05, 0, 1, 0), rub=((.72, .15, .12), .42, 0, .3, 0), putty=((.36, .76, .70), .5, 0, .25, 0),
           lac=((.17, .24, .38), .30, 0, .7, 0), lacf=((.84, .83, .78), .7, 0, 0, 0), wood=((.56, .35, .19), .42, 0, .4, 35), bri=((.90, .85, .72), .95, 0, 0, 33), lampw=((.88, .87, .83), .32, .05, .6, 0), tubl=((1, .96, .88), .62, 0, 0, 20), dyem=((1, 1, 1), .24, .86, 0, 1))
CAPS = [(.84, .23, .17), (.18, .44, .88), (.94, .73, .11), (.15, .64, .32), (.48, .31, .78), (.90, .90, .88)]
G0 = np.eye(3)


def at(ps, x=0., y=0., z=0., ry=0., s=1., M=None): M = (rot('y', ry) if M is None else M) * s; return [lit(p.moved(M, (x, y, z)), p.lit) for p in ps]
def out_(p):      # turn the triangles over if the closed part is inside out
    a, b, c = (p.V[p.F[:, i]] for i in range(3)); return p if np.einsum('ij,ij->i', a, np.cross(b, c)).sum() > 0 else smooth_part(p.V, p.F[:, ::-1], p.mat, 35)
def loft(rows, mat, angle=35):      # closed outlines one after the other, with lids
    R = [np.asarray(r, float) for r in rows]; R = [np.tile(R[0].mean(0), (len(R[0]), 1))] + R + [np.tile(R[-1].mean(0), (len(R[0]), 1))]; P = np.array([np.r_[r, r[:1]] for r in R])
    p = grid_part(P, mat, angle); a, b, c = (p.V[p.F[:, i]] - P.reshape(-1, 3).mean(0) for i in range(3)); return p if np.einsum('ij,ij->i', a, np.cross(b, c)).sum() > 0 else grid_part(P, mat, angle, True)
def ears(P):      # triangles of a simple outline, anticlockwise
    I = list(range(len(P))); T = []; cr = lambda a, b, c: (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])
    while len(I) > 3:
        for k in range(len(I)):
            i, j, l = I[k - 1], I[k], I[(k + 1) % len(I)]
            if cr(P[i], P[j], P[l]) <= 1e-9: continue
            if any(cr(P[i], P[j], P[q]) >= 0 and cr(P[j], P[l], P[q]) >= 0 and cr(P[l], P[i], P[q]) >= 0 for q in I if q not in (i, j, l)): continue
            T.append((i, j, l)); I.pop(k); break
        else: I.pop(0)
    return T + [tuple(I)]
def slab(P, y0, y1, mat, b=.15, angle=30):      # flat part with the outline P (x, z) and a bevelled upper edge
    q = np.array([(x, -z) for x, z in P], float); A = (q[:, 0] * np.roll(q[:, 1], -1) - q[:, 1] * np.roll(q[:, 0], -1)).sum()
    if A < 0: q = q[::-1]
    n = len(q); e = np.roll(q, -1, 0) - q; e /= np.linalg.norm(e, axis=1)[:, None]; nn = np.stack([-e[:, 1], e[:, 0]], 1); m = nn + np.roll(nn, 1, 0); m /= np.linalg.norm(m, axis=1)[:, None]; m /= np.maximum((m * nn).sum(1), .6)[:, None]
    P = [(x, -y) for x, y in q]; I = [(x, -y) for x, y in q + m * b]
    V = [(x, y0, z) for x, z in P] + [(x, y1 - b, z) for x, z in P] + [(x, y1, z) for x, z in I]; F = []
    for r in (0, n):
        for i in range(n): j = (i + 1) % n; F += [(r + i, r + j, r + n + j), (r + i, r + n + j, r + n + i)]
    F += [(2 * n + a, 2 * n + c, 2 * n + d) for a, c, d in ears([(x, -z) for x, z in I])]; return smooth_part(V, F, mat, angle)
def slot(r, h0, h1, h2, w, ry=0., c=(0, 0, 0), k=.82):      # dark cut across a screw head: heights in the middle, at k r and down the bevel
    P = [[(x, h, z) for x, h in ((-r * 1.0, h2 - .03 * r), (-r * k, h1), (0, h0), (r * k, h1), (r * 1.0, h2 - .03 * r))] for z in (-w / 2, w / 2)]; p = lit(grid_part(P, 'hole', 60), .9); p = p if p.N[..., 1].mean() > 0 else lit(grid_part(P, 'hole', 60, True), .9); return p.moved(rot('y', ry), c)
def screw(x, y, z, r=.6, a=.4, mat='blu'): return [lathe([(-.05, r), (r * .28, r), (r * .42, r * .82), (r * .46, 0)], mat, 14, 'y', (x, y, z), 30), slot(r, r * .475, r * .435, r * .30, r * .26, a, (x, y, z))]
def stone(x, y, z, s=1., n=20): return [lathe([(0, 1.55 * s), (.24 * s, 1.6 * s), (.46 * s, 1.36 * s), (.46 * s, 1.16 * s), (.30 * s, 1.0 * s)], 'brassy', n, 'y', (x, y, z), 30), lathe([(.28 * s, 1.02 * s), (.50 * s, .94 * s), (.58 * s, .74 * s), (.56 * s, .52 * s)], 'ruby', n, 'y', (x, y, z), 60), lathe([(.56 * s, .52 * s), (.42 * s, .34 * s), (.34 * s, .14 * s)], 'sink', n, 'y', (x, y, z), 60), lit(ball((x, y + .34 * s, z), .17 * s, 'stl', 7, 4), 1)]


# ------------------------------------------------------------------ the movement
def jewel():      # ruby with its oil sink and the end of the pivot, radius 1, about .4 high
    return [lathe([(0, 1), (.22, .97), (.34, .84), (.36, .56)], 'ruby', 16, 'y', angle=60), lit(lathe([(.36, .56), (.24, .36), (.14, .13)], 'sink', 16, 'y', angle=60), .9), lit(ball((0, .14, 0), .17, 'stl', 6, 3, lo=0), 1)]
def chaton(): return [lathe([(0, 1.5), (0, 1.56), (.24, 1.6), (.46, 1.38), (.46, 1.18), (.16, 1.0), (.16, 0)], 'brassy', 20, 'y', angle=30)]
def screwtop(): return [lathe([(0, 1.2), (.34, 1.22), (.55, 1.0), (.60, 0)], 'blu', 14, 'y', angle=30), slot(1.22, .615, .565, .37, .32)]
def screwany(): return [lathe([(0, 1.2), (.34, 1.22), (.55, 1.0), (.60, 0)], 'dyem', 9, 'y', angle=30), slot(1.2, .62, .57, .37, .34)]
def loose():      # loose screw lying along X, head at -X; the axis at y = 0
    out = [lathe([(-1.95, 0), (-1.95, 1.08), (-1.80, 1.28), (-1.2, 1.3), (-1.15, 1.25), (-1.15, .6)], 'blu', 18, 'x', angle=30), lit(bx((-1.95, 0, 0), (.06, 2.2, .34), 'hole'), .8)]; prof = [(-1.2, .62), (-.55, .62)]
    for i in range(7): prof += [(-.5 + i * .4, .46), (-.3 + i * .4, .66)]
    return out + [lathe(prof + [(2.35, .5), (2.5, .28), (2.5, 0)], 'stl', 12, 'x', angle=20)]
def cock():      # balance cock reaching from its foot at x = 27 over the staff at the origin; plate at y = 0
    a = np.linspace(-PI * .72, PI * .72, 15); L = [(-4.0 * cos(t), 4.0 * sin(t)) for t in a]; S = [(6, 2.2), (10, 1.75), (15, 2.3), (19, 3.7), (22.4, 4.9), (31, 4.9), (31.8, 4.1)]; P = L[::-1][::-1]
    P = [(x, -z) for x, z in S[::-1]] + [p for p in L if p[0] < 3.2][::1] + S; P = [(x, z) for x, z in P]
    out = [slab(P, 5.05, 6.35, 'gilt', .3), rbox((27.1, 2.55, 0), (9.0, 5.1, 9.2), .7, 'gilt', 2)]
    for s in (-1, 1): out += [lit(tube([(6.5 + q * 13.5, 6.36, s * (.35 + q * 1.5 + .5 * sin(q * 9))) for q in np.linspace(0, 1, 14)], .09, 'giltd', 4), .8), lit(tube([(21.0 + 1.0 * cos(t) * (1 - t / 9), 6.36, s * (2.4 + 1.0 * sin(t) * (1 - t / 9))) for t in np.linspace(0, 6.5, 12)], .09, 'giltd', 4), .8)]
    out += screw(26.6, 6.33, 0, 1.75, .5) + [lathe([(6.3, .75), (6.62, .72), (6.75, .5), (6.75, 0)], 'stl', 12, 'y', (x, 0, z), 30) for x, z in ((29.6, 2.9), (29.6, -2.9))]
    # index: blued pointer on a steel ring, scale on the arm
    out += [lathe([(6.33, 2.9), (6.62, 2.9), (6.7, 2.8), (6.7, 1.95), (6.4, 1.9)], 'stl', 26, 'y', angle=30), lit(slab([(2.7, -.42), (8.6, -.16), (10.4, 0), (8.6, .16), (2.7, .42)], 6.4, 6.72, 'bluh', .08), .95)]
    out += [lit(_bx((10.9 * cos(t), 6.37, 10.9 * sin(t)), (.12 if k else .16, .04, .6 if k % 2 == 0 else .4), 'hole', rot('y', -t + PI / 2)), .9) for k, t in enumerate(np.linspace(-.13, .13, 7))]
    return out + stone(0, 6.35, 0, 1.0, 24) + [p for s in (-1, 1) for p in screw(0, 6.68, s * 2.42, .34, s)]
def fork():      # pallet fork: pivot at the origin, the two stones at (+-8.1, 7.0), tail with its horns towards -Z; 1 thick
    H = [(1.0, 0), (1.15, 8.6), (2.8, 9.9), (7.0, 6.1), (8.5, 7.6), (3.4, 12.4), (0, 13.0)]; P = [(-x, z) for x, z in H[::-1][1:]]; T = [(-1.15, -1.2), (-1.0, -3.0), (-1.9, -4.0), (-1.7, -5.3), (-.75, -4.9), (-.5, -4.0), (.5, -4.0), (.75, -4.9), (1.7, -5.3), (1.9, -4.0), (1.0, -3.0), (1.15, -1.2)]
    out = [slab(H + P + T, 0, .75, 'stl', .16)] + [lathe([(.6, 1.5), (.95, 1.5), (1.05, 1.35), (1.05, 0)], 'stl', 16, 'y', angle=30)]
    for s in (-1, 1): M = rot('y', s * -.7); out += [q.moved(M, (s * 8.1, .5, 7.0)) for q in [rbox((0, 0, 0), (1.25, 1.0, 2.6), .14, 'rubyl', 2)]] + [q.moved(M, (s * 7.3, .48, 7.9)) for q in [rbox((0, 0, 0), (2.0, .75, 1.5), .15, 'stl')]]
    return out + [q.moved(G0, (0, .55, 11.4)) for q in [ball((0, 0, 0), .5, 'stld', 8, 4)]]
def crown():      # winding crown along Z, 7.2 wide, radius 7.2, centre at the origin; tube towards +Z
    r = [(-3.6, 0, 0), (-3.6, 4.6, 0), (-3.4, 5.6, 0)] + [(z, 6.1 + .85 * math.sqrt(max(0, 1 - (z / 3.6) ** 2)), .035) for z in (-3.0, -2.0, 0, 2.0, 3.0)] + [(3.4, 5.6, 0), (3.6, 4.8, 0), (3.6, 3.4, 0)]
    out = [fluted(r, 'gilt', 90, 30, 'z', ang=50)]; M = rot('x', .135); return [p.moved(M) for p in out + [lathe([(3.4, 3.7), (4.3, 3.7), (4.5, 3.4), (7.6, 3.4), (7.8, 3.7), (8.8, 3.7), (9.0, 3.4), (9.0, 1.1)], 'giltd', 24, 'z', angle=30), lathe([(9, 1.1), (23, 1.1), (23.2, .9), (23.2, 0)], 'stl', 14, 'z', angle=30)]]      # leans on the edge of the plate
def crownwheel():      # crown wheel on the plate, 4.9 radius with its teeth, blued left-hand screw
    n = 24; t = np.linspace(0, TAU, n * 4 + 1); R = np.tile([4.35, 4.9, 4.9, 4.35], n + 1)[:n * 4 + 1]; ringp = grid_part([[(r_ * cos(a), y, -r_ * sin(a)) for a, r_ in zip(t, R * k)] for y, k in ((0, 1), (.8, 1), (.95, .97))], 'stl', 25)
    return [ringp, lathe([(.95, 4.4), (.96, 3.3), (.80, 3.1), (.80, 2.4), (1.0, 2.2), (1.0, 0)], 'stl', 40, 'y', angle=20)] + screw(0, .98, 0, 1.25, .7)


# ------------------------------------------------------------------ tools
def tweezers():      # lying on their side, 40 long from the riveted end at the origin to the tips at +X
    out = []
    for s in (-1, 1):
        rows = []
        for q in (0, .03, .10, .18, .28, .40, .52, .64, .76, .86, .94, 1.0):
            x = q * 40; z = s * (.22 + 1.75 * sin(min(1, q / .46) * PI / 2) ** 1.6 * (1 if q < .46 else cos((q - .46) / .54 * PI / 2) ** .9)) + s * .10 * (q > .9); t = .26 - .13 * q; h = 1.35 * (1 if q < .5 else 1 - .80 * ((q - .5) / .5) ** 1.1); y = 1.35; rows.append([(x, y - h, z - t), (x, y + h, z - t), (x, y + h, z + t), (x, y - h, z + t)])
        out.append(loft(rows, 'stl', 24)); out += [lit(_bx((11.5 + i * .85, 1.35, s * (.22 + 1.75 * sin((11.5 + i * .85) / 18.4 * PI / 2) ** 1.6 + .25)), (.34, 2.3, .16), 'stld'), .9) for i in range(9)]
    return out + [rbox((1.6, 1.35, 0), (3.4, 2.72, .75), .12, 'stld')] + [lit(disc(.42, 1.0, 'brassy', 8, 'z', (x, 1.35, 0)), 1) for x in (.8, 2.4)]
def sdriver(L, c, sh=5.2, n=16):      # screwdriver standing on its blade: tip at 0, swivel cap at L
    a = sh + 1.6; k = [(a + .2, 1.5, 0), (a + .5, 1.42, .05), (L - 4.0, 1.42, .05), (L - 3.7, 1.5, 0)]
    return [loft([[(-.62, 0, -.09), (.62, 0, -.09), (.62, 0, .09), (-.62, 0, .09)], [(-.62, .9, -.2), (.62, .9, -.2), (.62, .9, .2), (-.62, .9, .2)], [(-.36, 1.7, -.36), (.36, 1.7, -.36), (.36, 1.7, .36), (-.36, 1.7, .36)]], 'stl'), lathe([(1.4, .42), (sh, .42), (sh, .7), (sh + .4, .85), (a, 1.45), (a + .2, 1.5)], 'stl', 12, 'y', angle=30),
            fluted(k, 'knurl', 32, 8, ang=50), lit(col(lathe([(L - 3.7, 1.52), (L - 3.1, 1.52), (L - 3.0, 1.2)], 'gloss', n, 'y', angle=30), c), 1), lathe([(L - 3.0, 1.0), (L - 2.6, 1.0), (L - 2.5, 1.45), (L - 2.1, 1.55)], 'stl', n, 'y', angle=30), lit(col(lathe([(L - 2.1, 1.55), (L - .5, 1.6), (L - .1, 1.4), (L - .1, 1.1), (L - .45, .7), (L - .5, 0)], 'gloss', n, 'y', angle=35), c), .95)]
def driverstand():      # turntable with six drivers, 12.4 radius
    out = [lathe([(0, 11.6), (.2, 12.2), (.7, 12.4), (1.4, 12.2), (1.9, 11.6), (2.4, 11.4), (2.9, 10.8), (3.0, 0)], 'blk', 44, 'y', angle=30), lathe([(1.35, 12.2), (1.5, 12.46), (1.8, 12.4), (1.95, 11.7)], 'gilt', 44, 'y', angle=40), lathe([(2.9, 2.4), (3.4, 2.2), (4.0, 1.3), (12.0, 1.1), (12.6, 1.6), (13.4, 1.6), (13.6, 1.0), (15.0, 1.0), (15.5, 1.9), (16.6, 2.2), (17.7, 1.8), (18.2, 0)], 'gilt', 18, 'y', angle=40)]
    out += [lathe([(11.8, 1.0), (11.8, 9.0), (12.0, 9.3), (12.7, 9.3), (12.9, 9.0), (12.9, 1.0)], 'blk', 40, 'y', angle=30)]
    for i in range(6):
        a = i * TAU / 6 + .3; h = 26 + (i % 3) * 3; p = (cos(a) * 7.2, 0, sin(a) * 7.2); out += [p_.moved(rot('y', i), (p[0], 2.9, p[2])) for p_ in sdriver(h - 1.3, CAPS[i], 7.4)] + [lathe([(12.85, 2.0), (13.15, 1.9), (13.2, 1.5)], 'gilt', 14, 'y', (p[0], 0, p[2])), lit(disc(.9, .1, 'gilt', 10, 'y', (p[0], 3.0, p[2])), .9)]
    return out
def driver():      # lying along X, tip at +21.2, the axis at y = 0
    M = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]], float); return [p.moved(M, (21.2, 0, 0)) for p in sdriver(33.8, CAPS[0], 8.0)]
def oilpot():      # brass stand with three agate cups, 7.8 radius
    out = [lathe([(0, 7.2), (.25, 7.8), (.8, 7.8), (1.1, 7.3), (1.9, 7.1), (2.3, 6.6), (2.5, 6.0), (2.5, 0)], 'gilt', 36, 'y', angle=30), lathe([(2.4, 1.1), (2.7, .9), (3.1, .55), (4.8, .45), (5.1, .85), (5.9, 1.05), (6.6, .8), (6.9, 0)], 'gilt', 14, 'y', angle=45)]
    for i, c in enumerate(((.86, .56, .14), (.78, .30, .10), (.62, .70, .22))):
        a = i * TAU / 3; x, z = 3.9 * cos(a), 3.9 * sin(a); out += [lathe([(2.4, 2.1), (2.6, 2.25), (3.7, 2.35), (3.9, 2.2), (3.9, 1.95), (3.4, 1.8)], 'stl', 20, 'y', (x, 0, z), 30), lit(col(lathe([(3.42, 1.82), (3.38, 1.0), (3.36, 0)], 'oil', 16, 'y', (x, 0, z), 60), c), 1)]
    return out
def dome():      # rim and knob of the glass dome (radius 7), open downwards, middle of its foot at the origin
    return [lathe([(-.35, 6.75), (-.35, 7.25), (.35, 7.25), (.35, 6.85), (-.35, 6.75)], 'brassy', 40, 'y', angle=40), lathe([(6.85, .9), (7.1, .8), (7.3, .45), (7.7, .45), (7.9, .85), (8.5, 1.0), (9.0, .75), (9.2, 0)], 'brassy', 14, 'y', angle=45)]
def oiler():      # lying along X from -7 to 14, axis at y = .9
    k = [(-7.0, 0), (-7.0, .55), (-6.7, .8), (-5.6, .85), (-5.4, .6), (-5.0, .6), (-4.8, .85), (-2, 1.0), (2.0, .78), (4.8, .85), (5.0, .55), (5.4, .55), (5.6, .8), (6.6, .62), (7.0, .4)]
    return [col(lathe(k, 'gloss', 14, 'x', (0, .9, 0), 40), (.60, .17, .11)), lathe([(6.8, .42), (7.6, .36), (7.8, .22), (12.6, .12), (13.0, .26), (13.5, .26), (14.0, .05)], 'stl', 8, 'x', (0, .9, 0), 40), lit(lathe([(-5.4, .64), (-5.0, .64)], 'brassy', 12, 'x', (0, .9, 0)), 1)]
def loupe():      # eyeglass, 6.6 radius, 11.2 high, wide end down
    return [lathe([(0, 6.0), (0, 6.5), (.4, 6.7), (1.3, 6.6), (1.7, 6.2), (6.4, 5.3)], 'blk', 40, 'y', angle=30), fluted([(6.4, 5.3, 0), (6.6, 5.5, .012), (8.6, 5.25, .012), (8.8, 5.0, 0)], 'blk', 80, 20, ang=50), lathe([(8.8, 4.95), (9.2, 4.9), (10.1, 4.8)], 'blk', 40, 'y', angle=30), lathe([(10.0, 4.85), (10.2, 5.0), (11.0, 4.95), (11.2, 4.75), (11.2, 4.25), (10.9, 4.1)], 'brassy', 40, 'y', angle=30), lit(lathe([(10.85, 4.15), (11.15, 2.8), (11.3, 1.4), (11.35, 0)], 'lens', 28, 'y', angle=80), 1)]
def anvil():      # round staking block, 10 radius, 2.7 high, with graded holes and a punch in the middle one
    out = [fluted([(0, 9.6, 0), (.2, 9.85, 0), (.35, 9.95, .006), (1.9, 9.95, .006), (2.05, 9.95, 0), (2.35, 10, 0), (2.7, 9.6, 0), (2.7, 0, 0)], 'stl', 96, 32, ang=30)]
    for i in range(12): a = i * TAU / 12; r = .45 + i * .07; c = (6.9 * cos(a), 0, 6.9 * sin(a)); out += [lathe([(2.71, r * 1.45), (2.74, r * 1.3), (2.72, r)], 'brassy', 14, 'y', c, 60), lit(disc(r * 1.02, .02, 'hole', 12, 'y', (c[0], 2.72, c[2])), 1)]
    out += [lit(lathe([(2.705, 8.75), (2.73, 8.7), (2.73, 8.6), (2.705, 8.55)], 'stld', 48, 'y', angle=50), 1), lit(lathe([(2.705, 4.6), (2.73, 4.55), (2.73, 4.45), (2.705, 4.4)], 'stld', 40, 'y', angle=50), 1)]
    return out + [lathe([(2.7, 2.1), (3.0, 2.1), (3.2, 1.9), (3.2, 1.0)], 'gilt', 20, 'y', angle=30), lathe([(3.0, .6), (4.6, .7), (5.4, 1.0), (10.0, 1.0), (10.3, .85), (10.3, 0)], 'stl', 14, 'y', angle=30), lathe([(6.6, 1.02), (6.7, 1.1), (7.5, 1.1), (7.6, 1.02)], 'stld', 14, 'y', angle=30)]
def cog(x, z, y, R, n, mat, sp=4, a0=0., M=None):      # small wheel lying flat
    t = [(i + q) * TAU / n + a0 for i in range(n) for q in (0, .2, .5, .7)]; rr = [R * .88, R, R, R * .88] * n; t.append(t[0] + TAU); rr.append(rr[0])
    P = [[(q * k * cos(a), h, -q * k * sin(a)) for a, q in zip(t, rr)] for h, k in ((0, 1), (.22, 1))]; P.append([(R * .72 * cos(a), .22, -R * .72 * sin(a)) for a in t]); P.append([(R * .72 * cos(a), 0, -R * .72 * sin(a)) for a in t])
    ps = [grid_part(P, mat, 25)] + [lit(_bx((R * .37 * cos(a), .11, -R * .37 * sin(a)), (R * .78, .18, R * .15), mat, rot('y', a)), .9) for a in (a0 + k * TAU / sp for k in range(sp))] + [lathe([(0, R * .2), (.3, R * .2), (.36, R * .14), (.8, R * .10), (.8, 0)], 'stl', 8, 'y', angle=30)]
    return [lit(p.moved(G0 if M is None else M, (x, y, z)), .95) for p in ps]
def tray():      # 30 x 17 x 2.5, six compartments: screws, wheels, jewels, a mainspring, hands, blued screws
    w, d = 30, 17; out = [rbox((0, .5, 0), (w, 1.0, d), .3, 'lac')] + [lit(bx((x * 9.9, 1.03, z * 4.05), (9.0, .06, 7.4), 'lacf', skip=('-y',)), .95) for x in (-1, 0, 1) for z in (-1, 1)]
    out += [rbox((0, 1.45, s * (d / 2 - .4)), (w, 2.1, .8), .2, 'lac') for s in (-1, 1)] + [rbox((s * (w / 2 - .4), 1.45, 0), (.8, 2.1, d), .2, 'lac') for s in (-1, 1)] + [rbox((x, 1.4, 0), (.55, 1.9, d - 1), .15, 'lac') for x in (-5, 5)] + [rbox((0, 1.4, 0), (w - 1, 1.9, .55), .15, 'lac')]; g = np.random.default_rng(4)
    def spots(cx, cz, n, r):
        P = []
        while len(P) < n:
            p = np.array((cx + g.uniform(-3.7, 3.7), cz + g.uniform(-2.9, 2.9)))
            if all(np.hypot(*(p - q)) > r for q in P): P.append(p)
        return P
    for (cx, cz, m, n) in ((-9.9, -4.05, 'stl', 9), (9.9, 4.05, 'blu', 10)):
        for x, z in spots(cx, cz, n, 1.75): out += [q for q in at(screw(0, 0, 0, .72, g.uniform(0, 3), m), x, 1.1, z)]
    out += cog(-1.9, -4.9, 1.1, 2.4, 20, 'gilt') + cog(2.6, -3.0, 1.1, 1.9, 16, 'gilt', 5) + cog(1.7, -6.3, 1.1, 1.1, 12, 'stl', 3)
    for x, z in spots(9.9, -4.05, 7, 2.0): out += [lit(p, .98) for p in stone(x, 1.08, z, .52, 12)]
    q = np.linspace(0, 1, 90); out += [lit(tube([((.5 + 2.5 * t) * cos(t * 38) - 10.2, 1.35, (.5 + 2.5 * t) * sin(t * 38) + 4.05) for t in q], .13, 'bluh', 4), .9)]
    for i, (L, z) in enumerate(((6.4, 2.6), (5.0, 4.4), (6.8, 5.9))): out += [lit(p.moved(rot('y', (.12, -.3, .05)[i]) @ np.diag([L / 30, .8, L / 30]), (-3.0, 1.1, z)), .98) for p in hand(30, 2.4, 1.6)]
    return out
def watchcase():      # open gold case, 12.4 radius and 4.2 high; pendant, crown and bow point to angle 2.2
    R = 12.4; out = [lathe([(0, 10.8), (.25, 11.8), (.9, 12.3), (1.8, R), (2.6, 12.3), (3.3, 12.0), (3.5, 12.15), (4.0, 12.0), (4.2, 11.6), (4.2, 11.2), (3.7, 11.0), (3.7, 10.75), (1.6, 10.7), (1.4, 10.4)], 'gilt', 64, 'y', angle=30)]
    out += [lathe([(1.4, 10.45), (1.55, 9.9), (1.45, 9.5), (1.7, 9.0), (1.55, 8.4), (1.8, 7.8), (1.8, 0)], 'gilt', 56, 'y', angle=22)] + [lit(lathe([(1.8, r + .22), (1.88, r + .1), (1.88, r - .1), (1.8, r - .22)], 'brassy', 40, 'y', angle=30), 1) for r in (6.8, 5.4)]
    out += [lit(tube([((2.0 + 1.9 * abs(cos(3 * t))) * cos(t), 1.85, (2.0 + 1.9 * abs(cos(3 * t))) * sin(t)) for t in np.linspace(0, TAU, 73)], .07, 'giltd', 4), 1)] + [q for a in (.6, 2.9, 4.7) for q in screw(10.0 * cos(a), 1.6, 10.0 * sin(a), .62, a)]
    M = rot('y', -2.2); arm = [lathe([(11.8, 1.9), (12.6, 1.6), (13.2, 1.5), (14.2, 1.5), (14.5, 1.75), (14.8, 1.5)], 'gilt', 18, 'x', (0, 2.1, 0), 30), fluted([(14.8, 1.5, 0), (15.0, 1.95, .05), (16.6, 1.95, .05), (16.8, 1.7, 0), (17.1, 1.1, 0), (17.15, 0, 0)], 'gilt', 48, 16, 'x', (0, 2.1, 0), 50)]
    t = np.linspace(-2.45, 2.45, 27); arm += [tube([(17.0 + 4.3 * cos(a), 2.1 - .9 * (cos(a) + .77) / 1.77, 4.1 * sin(a) * (1 - .16 * (a > 2 or a < -2))) for a in t], .52, 'gilt', 9), lathe([(-2.9, 0), (-2.9, .55), (-2.6, .75), (2.6, .75), (2.9, .55), (2.9, 0)], 'gilt', 10, 'z', (13.8, 2.1, 0), 40)]
    out += [p.moved(M) for p in arm]; h = rot('y', -(2.2 + PI)); return out + [p.moved(h) for p in [lathe([(s - .75, 0), (s - .75, .55), (s + .75, .55), (s + .75, 0)], ('gilt', 'brassy')[k % 2], 10, 'z', (12.5, 3.2, 0), 30) for k, s in enumerate((-1.7, 0, 1.7))]]
def caselid():      # its back, 12.4 radius, lying with the inside up; the engraved disc comes from the game at y = .95
    return [lathe([(0, 9.5), (.15, 10.9), (.5, 11.9), (1.0, 12.4), (1.35, 12.35), (1.5, 12.1), (1.5, 11.95), (.93, 11.75), (.93, 0)], 'gilt', 64, 'y', angle=30), lathe([(-1.6, 0), (-1.6, .5), (1.6, .5), (1.6, 0)], 'gilt', 10, 'z', (-12.6, 1.0, 0), 30)]
def hand(L, w, k=0):      # blued steel hand: ring at the origin, spade towards +X, tail to -3
    a = np.linspace(.42, PI - .42, 9) if False else None; U = [(1.55, .62), (L * .52, .42), (L * .56, .75), (L * .585, .42), (L * .63, .55), (L * .70, w * .62), (L * .76, w * .92), (L * .81, w * .86), (L * .86, w * .42), (L * .90, .30), (L, .07)]
    P = [(-3.2, -.35)] + [(-2.6, -.75), (-1.5, -.6)] + [(x, -z) for x, z in U] + U[::-1] + [(-1.5, .6), (-2.6, .75), (-3.2, .35)]
    return [slab(P, 0, .42, 'blu', .14, 20), lathe([(0, 1.9), (.55, 1.85), (.72, 1.6), (.72, 1.0), (.45, .85)], 'bluh', 20, 'y', angle=30), lit(disc(.88, .1, 'hole', 14, 'y', (0, .42, 0)), 1)]
def holder():      # movement holder: ring with three jaws and their knurled screws, 12.4 radius
    out = [lathe([(0, 9.2), (0, 11.9), (.3, 12.2), (2.2, 12.2), (2.6, 11.8), (2.6, 9.3), (2.3, 9.0), (0, 9.0)], 'stld', 56, 'y', angle=30), lit(lathe([(2.6, 11.0), (2.66, 10.9), (2.66, 10.2), (2.6, 10.1)], 'gilt', 56, 'y', angle=30), 1)]
    for i in range(3):
        ps = [rbox((9.6, 2.2, 0), (4.6, 3.4, 3.0), .3, 'stl', 2), rbox((7.6, 3.2, 0), (1.4, 1.2, 2.6), .2, 'gilt'), lathe([(12.0, .5), (12.6, .5), (12.6, 0)], 'stl', 10, 'x', (0, 1.8, 0)), fluted([(12.4, 0, 0), (12.4, 1.2, 0), (12.6, 1.35, .05), (13.6, 1.35, .05), (13.8, 1.1, 0), (13.8, 0, 0)], 'gilt', 40, 10, 'x', (0, 1.8, 0), 50)] + screw(10.4, 3.9, 0, .7, .3); a = i * TAU / 3 + .4; out += at(ps, ry=-a)
    return out
def brush():      # lying along X from -12.5 to 22, axis at y = 0 (1.5 above the bench)
    b = lathe([(14.4, 1.35), (16.5, 1.45), (19.5, 1.7), (22.0, 1.95), (22.3, 1.6), (22.3, 0)], 'bri', 22, 'x', angle=40).tint(lambda x, y, z: mix((.70, .60, .42), (.95, .91, .80), np.clip((x - 14.5) / 7 + .22 * np.sin(np.arctan2(z, y) * 11), 0, 1)))
    out = [lathe([(-12.5, 0), (-12.5, .5), (-12.2, 1.0), (-10.5, 1.35), (-6, 1.25), (0, 1.0), (6, 1.15), (10, 1.35), (11.5, 1.3)], 'wood', 16, 'x', angle=50), lit(col(lathe([(-9.6, 1.36), (-9.4, 1.40), (-8.9, 1.38), (-8.8, 1.32)], 'gloss', 16, 'x'), (.75, .16, .12)), 1), lathe([(11.2, 1.42), (11.4, 1.5), (12.2, 1.5), (12.4, 1.38), (12.7, 1.5), (13.9, 1.5), (14.2, 1.62), (14.5, 1.62), (14.6, 1.4)], 'gilt', 18, 'x', angle=30), b]
    return out + [fuzz(b, 420, 1.6, w=.16, lean=.96, k=(.8, 1.15), where=lambda x, y, z: x > 17)]
def putty():      # cleaning putty: a kneaded lump with a finger mark, 7.6 long
    f = Field((-4.4, 4.4), (-.2, 3.4), (-3.7, 3.7), .16); d = f.ball((-.5, 1.0, 0), 1.0, (3.2, 1.6, 2.7)); d = smin(d, f.ball((2.1, .8, .8), 1.0, (1.7, 1.15, 1.7)), .8); d = smax(d, -f.ball((-.7, 3.5, .2), 1.0, (1.7, 1.45, 1.2)), .5) + .06 * np.sin(f.X * 2.1 + f.Z * 1.3) * np.sin(f.Z * 2.7); return [solid(f, np.maximum(d, .02 - f.Y), 'putty', 520, sym=False, longest=1.6, hard=70)]
def blower():      # rubber dust blower along X: bulb round the origin (6 above the bench), nozzle to 14
    b = fluted([(-7.5, 0, 0), (-7.4, 1.4, 0)] + [(7.4 * sin(t), 5.95 * cos(t) ** .85, .012) for t in np.linspace(-1.2, 1.15, 13)] + [(7.6, 2.3, 0), (8.0, 2.1, 0)], 'rub', 48, 8, 'x', ang=60)
    return [b, lathe([(-8.2, 0), (-8.2, .8), (-8.0, 1.1), (-7.2, 1.3)], 'blk', 14, 'x', angle=35), lathe([(7.6, 2.5), (7.9, 2.7), (8.7, 2.7), (9.0, 2.3), (9.6, 1.7), (13.6, .85), (14.1, .8), (14.1, .5), (13.6, .45)], 'blk', 18, 'x', angle=35), lit(disc(.5, .05, 'hole', 10, 'x', (13.8, 0, 0)), 1)]
def maglamp():      # magnifier lamp: clamp foot, two sprung arms, ring head at (34, 66, -26); 72 high
    out = [rbox((0, 1.2, 0), (13, 2.4, 9), .5, 'lampw', 2), rbox((0, 4.4, -1), (7, 4.6, 6), .7, 'lampw', 2), lathe([(6.4, 2.4), (7.4, 2.4), (7.7, 2.0), (9.5, 1.6)], 'stl', 18, 'y', (0, 0, -2), 30), lathe([(4.4, 0), (4.4, 1.4), (4.7, 1.6), (6.2, 1.6), (6.4, 1.3), (6.4, 0)], 'blk', 14, 'z', (0, 4.6, 0), 35)]
    A, B, C = np.array((0, 9.2, -2.)), np.array((2, 47, -13.)), np.array((31, 69, -24.))
    def arm(a, b, k):
        d = (b - a) / np.linalg.norm(b - a); s = np.cross(d, (0, 0, 1.)); s /= np.linalg.norm(s); u = np.cross(d, s); L = np.linalg.norm(b - a); out.extend([lit(tube([a + s * e * 1.5, b + s * e * 1.5], .62, 'lampw', 8), .95) for e in (-1, 1)])
        q = np.linspace(0, 1, 85); base = a + d * L * .12; W = L * .36; out.append(lit(tube([base + d * W * t + (s * cos(t * TAU * 14) + u * sin(t * TAU * 14)) * .62 for t in q], .17, 'stl', 4), .9)); out.append(lit(tube([base + d * W, base + d * (W + L * .2)], .16, 'stl', 5), .9))
    arm(A, B, 0); arm(B, C, 1)
    for p in (A, B, C): out += [lit(lathe([(-1.6, 0), (-1.6, 2.2), (-1.3, 2.5), (1.3, 2.5), (1.6, 2.2), (1.6, 0)], 'lampw', 18, 'z', tuple(p), 35), .95), fluted([(1.5, 0, 0), (1.6, 1.3, 0), (1.8, 1.5, .05), (3.0, 1.5, .05), (3.2, 1.2, 0), (3.2, 0, 0)], 'blk', 32, 8, 'z', tuple(p), 50)]
    M = rot('x', .35) @ rot('z', .15); t = np.linspace(0, TAU, 49)
    head = [lathe([(-2.6, 17.6), (-2.4, 21.6), (-1.0, 22.6), (1.4, 22.2), (2.8, 20.4), (3.0, 18.2), (2.0, 16.6), (-1.6, 16.6), (-2.6, 17.6)], 'lampw', 56, 'y', angle=40), lit(tube([(19.6 * cos(a), -2.4, 19.6 * sin(a)) for a in t[:-1]], .8, 'tubl', 7, closed=True), 1), lathe([(-.6, 16.7), (-.6, 16.0), (.6, 16.0), (.6, 16.7)], 'stl', 48, 'y', angle=30)]
    return out + [lit(p.moved(M, (34, 66, -26)), p.lit) for p in head]


PROPS = dict(jewel=jewel, chaton=chaton, screwtop=screwtop, screwany=screwany, loose=loose, cock=cock, fork=fork, crown=crown, crownwheel=crownwheel, tweezers=tweezers, driverstand=driverstand, driver=driver, oilpot=oilpot, dome=dome, oiler=oiler, loupe=loupe, anvil=anvil, tray=tray,
             watchcase=watchcase, caselid=caselid, hand0=lambda: hand(30, 2.6), hand1=lambda: hand(22, 3.4), holder=holder, brush=brush, putty=putty, blower=blower, maglamp=maglamp)
