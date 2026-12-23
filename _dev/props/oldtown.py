"""Old Town puzzle: palace, cathedral, golden lady, horseman, grand duchess, market stalls, houses on the Corniche, turret, Bock, sentry, cup, glasses, pencil; trees and people like in Grund Prix. In table units."""
from vh_lib import *
import importlib
from garden import mix, lay, step, wob, grey, sheet, join, split, paint, cut_base, align, leaves
from gingerbread import col, facet, bx
from toybox import cap, chain, extr, fuzz
import moselle, breakfast, grund
from fouer import roofing, valance, lit
from grund import B, win, body, rooftop, chim, dorm, dormers, door, back, sides, band, crown, folk, STONE, SLATE, TONES, DOORS
cos, sin = math.cos, math.sin
MAT.update(bronze=((.30, .42, .35), .50, .30, 0, 0), gilt=((.95, .72, .28), .24, 1, 0, 0), porc=((.97, .96, .93), .12, 0, .8, 0), steelx=((.84, .85, .87), .18, 1, 0, 0), horn=((.40, .20, .09), .18, 0, 1, 0), rock=((1, 1, 1), .95, 0, 0, 26), gloss=((1, 1, 1), .32, 0, .6, 0))
SAND = (.88, .77, .55)


# ------------------------------------------------------------------ stone work
def spire(n, r, h, rows, per, seed, c=(.36, .39, .43), cross=True, flare=.22):      # slated spire on n sides, eaves at y = 0
    rg = np.random.default_rng(seed); V, F, C = [], [], []; R = lambda a: r * (1 - a + flare * max(0, 1 - a * 5) ** 2) / (1 + flare); P = lambda j, a, u: np.array([R(a) * sin(j), h * a, R(a) * cos(j)]) * (1 - u) + np.array([R(a) * sin(j + TAU / n), h * a, R(a) * cos(j + TAU / n)]) * u
    for i in range(rows):
        a, b = i / rows, (i + 1) / rows; k = max(1, round(per * (1 - a) + .2))
        for j in range(n):
            t = (j + .5) / n * TAU; m = np.array([sin(t + PI / n), 0, cos(t + PI / n)]) * .07
            for q in range(k):
                o = len(V); V += [P(t, a, (q + .03) / k) + m - [0, .05, 0], P(t, a, (q + .97) / k) + m - [0, .05, 0], P(t, b, (q + 1) / k), P(t, b, q / k)]; F += [[o, o + 1, o + 2], [o, o + 2, o + 3]]; g = np.array(c) * rg.uniform(.78, 1.2); C += [g * .9, g * .9, g * 1.06, g * 1.06]
    p = smooth_part(V, F, 'slate', 10); p.C = np.clip(np.array(C)[p.F], 0, 1); p.lit = .6; u = col(lathe([(-.04, 0)] + [(h * i / rows - .04, R(i / rows) * .97) for i in range(6 if flare else 1)] + [(h * .97, 0)], 'any', n, 'y', angle=20).moved(rot('y', PI / n)), (.14, .15, .17))
    out = [u, p, ball((0, h + .05, 0), .16 + .02 * r, 'gilt', 8, 5)]
    if cross: s = .5 + .18 * r; out += [lit(tube([(0, h, 0), (0, h + 1.7 * s, 0)], .05, 'gilt', 4), .5), lit(tube([(-.45 * s, h + 1.15 * s, 0), (.45 * s, h + 1.15 * s, 0)], .05, 'gilt', 4), .5)]
    return out


def lancet(w, h, seed=0, glass=True):      # pointed window facing +Z, sill at y = 0, wall at z = 0
    arc = lambda q, z: [(-w / 2 * q, 0 if q == 1 else -.10), (w / 2 * q, 0 if q == 1 else -.10), (w / 2 * q, h - w * .85), (w * .33 * q, h - w * .32), (0, h if q == 1 else h + w * .16), (-w * .33 * q, h - w * .32), (-w / 2 * q, h - w * .85)]
    n = ('-z', '-x', '+x', '-y', '+y'); out = [lit(col(extr(arc(1.32, 0), 0, .07, 'any'), STONE), .6), lit(col(extr(arc(1, 0), 0, .10, 'glass'), (.07, .11, .17)), .6)]
    if glass:
        rg = np.random.default_rng(seed); K = [(.50, .10, .10), (.12, .22, .52), (.62, .45, .12), (.12, .36, .26), (.36, .14, .42)]; m = max(3, int(h / .75))
        out += [B((e * w * .23, (i + .5) * (h - w) / m + .05, .108), (w * .30, (h - w) / m * .72, .01), 'glass', K[rg.integers(5)], n) for i in range(m) for e in (-1, 1)]
    return out + [B((0, (h - w * .2) / 2, .12), (.09, h - w * .2, .05), 'any', STONE, n), B((0, -.10, .13), (w * 1.5, .16, .26), 'any', STONE, ('-z', '-y'))]


def quoins(x, z, y0, y1, s=.42):      # corner stones, alternately long and short
    k = max(2, round((y1 - y0) / .8)); return [B((x, y0 + (i + .5) * (y1 - y0) / k, z), (s + .22 * (i % 2), (y1 - y0) / k - .06, s + .22 * ((i + 1) % 2)), 'any', np.array(STONE) * (.96 + .06 * (i % 3)), ('-y', '+y')) for i in range(k)]


def stepped(w, h, k, z0, z1, c):      # stepped gable: k steps on each side
    out = []
    for i in range(k + 1): a = w / 2 * (1 - i / (k + .7)); y = h * i / (k + 1); out += [B((0, y + h / (k + 1) / 2, (z0 + z1) / 2), (2 * a, h / (k + 1), z1 - z0), 'any', c, ('-y',)), B((0, y + h / (k + 1) + .04, (z0 + z1) / 2), (2 * a + .14, .10, z1 - z0 + .14), 'any', STONE, ('-y',))]
    return out


def palace():      # 36 x 8.4, eaves at 9.5, ridge at 13.9; front towards +Z
    w, d, h, rh = 36., 8.4, 9.5, 4.4; F = d / 2; out = body(w, d, h, rh) + rooftop(w, d, h, rh, 11, rows=8, per=40) + band(w, d, 3.45) + band(w, d, 6.55) + band(w, d, 9.35); xs = (np.arange(11) - 5) * 2.72
    for i, x in enumerate(xs):
        if i != 5: out += [p.moved(t=(x, 1.75, F)) for p in win(1.05, 1.55, arch=True)]
        out += [p.moved(t=(x, 5.0, F)) for p in win(1.05, 1.9)] + [B((x, 6.22, F + .14), (1.5, .16, .28), 'any', STONE, ('-z',))] + [p.moved(t=(x, 7.85, F)) for p in win(1.0, 1.5)]
        if i < 10:      # carved panels between the windows
            X = x + 1.36; out += [B((X, 5.0, F + .04), (.52, 1.9, .08), 'any', np.array(SAND) * 1.06, ('-z',)), B((X, 5.0, F + .09), (.42, .42, .06), 'any', STONE, ('-z',)).moved(rot('z', PI / 4), (X - (X - 5.0) * cos(PI / 4), 5.0 - (X + 5.0) * sin(PI / 4), 0)), B((X, 7.85, F + .04), (.42, 1.4, .08), 'any', np.array(SAND) * 1.06, ('-z',))]
    out += door(0, F, (.30, .17, .10), 1.7, 2.75) + [B((0, 3.50, F + .55), (4.6, .22, 1.1), 'any', STONE, ('-z',))] + [B((x, 3.15, F + .30), (.26, .55, .6), 'any', STONE, ('-z', '+y')) for x in (-1.9, -1.15, 1.15, 1.9)]
    out += [lit(tube(P, .05, 'iron', 4, caps=False), .6) for P in ([(-2.2, 4.5, F), (-2.2, 4.5, F + 1), (2.2, 4.5, F + 1), (2.2, 4.5, F)],)] + [B((x, 4.05, F + 1.0), (.05, .9, .05), 'any', (.10, .11, .12), ('-y', '+y', '-z')) for x in np.linspace(-2.2, 2.2, 15)]
    for x in (-11.5, 0, 11.5): out += [p.moved(t=(x, h + .08, F - .7)) for p in stepped(5.6, 4.2, 4, -.35, 0, SAND) + [q.moved(t=(0, 1.15, 0)) for q in win(1.0, 1.35)] + [q.moved(t=(0, 2.75, 0)) for q in win(.5, .65)] + [B((e * 1.35, -.93 * 1.2 + 2.25, -1.45), (3.6, .12, 2.3), 'slate', SLATE).moved(rot('z', -.86 * e), (0, 2.15, 0)) for e in (-1, 1)] + [ball((0, 4.55, -.17), .22, 'gilt', 7, 5)]]
    for e in (-1, 1):      # corner oriels
        o = [lit(lathe([(1.5, .10), (1.75, .42), (2.1, .55), (2.7, 1.15), (3.1, 1.30), (3.25, 1.5), (3.45, 1.52), (3.5, 1.42), (6.4, 1.42), (6.45, 1.54), (6.65, 1.54), (6.7, 1.42), (9.3, 1.42), (9.35, 1.60), (9.6, 1.62), (9.62, 0)], 'wall', 12, 'y', angle=32), .5)]
        o += [p.moved(rot('y', a) @ np.eye(3), (1.40 * sin(a), y, 1.40 * cos(a))) for a in (-1.05, 0, 1.05) for y, hh in ((5.0, 1.75), (7.95, 1.5)) for p in win(.66, hh)[:7]] + [p.moved(t=(0, 9.58, 0)) for p in spire(12, 1.85, 4.2, 9, 1.4, 5 + e)]; out += [p.moved(t=(e * 16.4, 0, F + .6)) for p in o]
    out += [q for x in (-15.2, -5.8, 5.8, 15.2) for q in chim(x, -1.2, h + 1.6, h + rh + 1.3)] + dormers((-8.0, -4.4, 4.4, 8.0), d, h, rh)
    return out + [q for x in (-17.9, 17.9) for q in back(w, d, (), ())] + sides(w, (-2.2, 1.4), (1.75, 5.0, 7.85), gy=10.9)


def cathedral():      # nave from x = 0 to 29, towers at -3 and 29.4; choir towards +X, portal towards +Z
    L, d, h, rh = 29., 9., 8.5, 5.6; F = d / 2; out = [p.moved(t=(L / 2, 0, 0)) for p in body(L, d, h, rh) + rooftop(L, d, h, rh, 23, rows=9, per=30, end=0) + band(L, d, 8.3)]
    for i in range(7):
        x = 3.0 + i * 3.45; out += [p.moved(t=(x, 1.7, F)) for p in lancet(1.45, 5.4, i)]
        if i < 6: X = x + 1.72; out += [B((X, 2.9, F + .35), (.62, 5.8, .9), 'any', STONE, ('-y', '-z')), B((X, 6.55, F + .16), (.56, 1.9, .5), 'any', STONE, ('-y', '-z')), B((X, 5.95, F + .40), (.70, .14, 1.05), 'any', np.array(STONE) * .9, ('-z',)).moved(np.eye(3)), lit(lathe([(7.45, .38), (8.9, 0)], 'stone', 4, 'y', (X, 0, F + .16), 20), .5)]
    for x in (5.0, 12.0, 19.0, 26.0): out += [p.moved(np.eye(3) * .8, (x, h + 1.7, F * .42)) for p in dorm(0, 0, 0, 1.8)]
    # choir
    n = 10; out += [lit(lathe([(-1, 4.42), (8.4, 4.4), (8.45, 4.62), (8.7, 4.66), (8.72, 0)], 'wall', n, 'y', (L, 0, 0), 20), .5)] + [p.moved(t=(L, h + .15, 0)) for p in spire(n, 5.0, 4.9, 7, 3, 31, cross=False, flare=.1)]
    for a in (PI / n * 1, PI / n * 3, PI / n * 5):
        out += [p.moved(rot('y', a), (L + 4.4 * cos(PI / n) * sin(a), 2.2, 4.4 * cos(PI / n) * cos(a))) for p in lancet(1.25, 4.6, 9 + int(a * 5))]
    # west tower
    T = 5.6; X = -3.; t = [lit(bx((0, 8.0, 0), (T, 18.0, T), 'wall', skip=('-y',)), .6)] + [q for sx in (-1, 1) for q in quoins(sx * (T / 2 - .08), T / 2 - .08, 0, 16.6)] + [B((0, y, 0), (T + .35, .28, T + .35), 'any', STONE, ('-y',)) for y in (6.4, 11.4, 16.95)]
    t += [p.moved(t=(0, 0, T / 2)) for p in lancet(2.5, 4.6, glass=False)] + door(0, T / 2 + .06, (.34, .19, .11), 1.6, 2.6) + [B((0, .10, T / 2 + .55), (3.6, .20, 1.1), 'any', STONE, ('-y', '-z'))]
    t += [lit(col(lathe([(0, 1.0), (.10, 1.0), (.14, .86), (.10, .84), (.10, 0)], 'any', 16, 'z'), STONE), .6).moved(t=(0, 8.9, T / 2)), lit(col(disc(.80, .03, 'any', 16, 'z', (0, 8.9, T / 2 + .11)), (.16, .22, .42)), .6)] + [B((sin(a) * .56, 8.9 + cos(a) * .56, T / 2 + .14), (.07, .18, .02), 'gilt', (.95, .72, .28), ('-z',)) for a in np.arange(12) / 12 * TAU] + [lit(tube([(0, 8.9, T / 2 + .17), q], .035, 'gilt', 4), .6) for q in ((.10, 9.45, T / 2 + .17), (.36, 8.72, T / 2 + .17))]
    for a in (0, PI / 2, -PI / 2): t += [p.moved(rot('y', a), (T / 2 * sin(a) + e * 1.05 * cos(a), 12.2, T / 2 * cos(a) - e * 1.05 * sin(a))) for e in (-1, 1) for p in lancet(1.05, 3.6, glass=False)] + [B((e * 1.05, 12.6 + i * .55, T / 2 + .11), (.98, .12, .12), 'any', (.42, .38, .33), ('-z', '-x', '+x')).moved(rot('y', a)) for e in (-1, 1) for i in range(4)]
    t += [p.moved(t=(0, 17.1, 0)) for p in spire(8, 2.95, 12.6, 16, 3, 41)] + [q.moved(t=(sx * 2.45, 17.05, sz * 2.45)) for sx in (-1, 1) for sz in (-1, 1) for q in [lit(bx((0, .4, 0), (.66, .9, .66), 'stone', skip=('-y',)), .5)] + spire(6, .52, 2.2, 5, 1, 3, cross=False)]
    out += [p.moved(t=(X, 0, 0)) for p in t]
    for s in (-1, 1):      # the two towers beside the choir
        e = [lit(bx((0, 6.2, 0), (3.1, 14.6, 3.1), 'wall', skip=('-y',)), .6)] + [q for sx in (-1, 1) for q in quoins(sx * 1.48, 1.48, 0, 13.3, .3)] + [B((0, y, 0), (3.35, .22, 3.35), 'any', STONE, ('-y',)) for y in (5.2, 9.6, 13.5)] + [p.moved(rot('y', a), (1.55 * sin(a), y, 1.55 * cos(a))) for a in (0, PI / 2) for y, H in ((6.0, 2.8), (10.2, 2.7)) for p in lancet(.95, H, glass=False)] + [p.moved(t=(0, 13.6, 0)) for p in spire(8, 1.78, 10.4, 14, 2, 51 + s)]
        out += [p.moved(t=(L + .4, 0, s * 4.3)) for p in e]
    return out


def narrow(k, end=False):      # Corniche: 4.72 x 9, eaves at 6.4, ridge at 10; front towards +Z, the same on its back
    w, d, h, rh = 4.72, 9., 6.4, 3.6; sc = ((.30, .42, .50), None, (.46, .20, .15), (.28, .42, .30))[k]; out = body(w, d, h, rh) + rooftop(w, d, h, rh, 61 + k, end=-.02, rows=8, per=6) + band(w - .1, d, 3.2)
    for a in (0, PI):
        q = [p.moved(t=(x, 4.6, d / 2)) for x in (-1.2, 1.2) for p in win(.95, 1.55, sc, k == 1, k)] + [p.moved(t=((1.2, -1.2)[k % 2], 1.75, d / 2)) for p in win(1.0, 1.5, sc)] + door((-1.2, 1.2)[k % 2], d / 2, DOORS[k], 1.05, 2.1) + dormers((0,), d, h, rh, .30); out += [p.moved(rot('y', a)) for p in q]
    if end: out += [p.moved(rot('y', -PI / 2), (-w / 2, y, z)) for z, y in ((-2.6, 1.8), (0, 1.8), (2.6, 1.8), (-2.6, 4.7), (0, 4.7), (2.6, 4.7), (-1.1, 7.3), (1.1, 7.3)) for p in win(.95, 1.4, sc)]
    return out + chim((.9, -.9)[k % 2], -1.3, h + 1.8, h + rh + 1.1, k != 2)


def gabled(k):      # Rue Chimay: 4.1 wide, 6.2 deep, eaves at 3.7, ridge at 6.2; gable towards +Z
    h, rh, d, w = 3.7, 2.5, 6.2, 4.1; Q = rot('y', PI / 2); out = [p.moved(Q) for p in body(d, w, h, rh) + rooftop(d, w, h, rh, 71 + k, over=.02, end=.04 if k != 1 else -.2, rows=5, per=9)]; F = d / 2; sc = ((.24, .40, .30), None, (.30, .40, .55))[k]
    out += [p.moved(t=(x, 3.55, F)) for x in (-.95, .95) for p in win(.80, 1.05, sc if k != 1 else None)] + [p.moved(t=(0, 5.0, F)) for p in win(.55, .65)] + door((-1.15, 0, 1.15)[k], F, DOORS[k], .95, 1.95) + [p.moved(t=(x, 1.45, F)) for x in ((.7,), (-1.35, 1.35), (-.7,))[k] for p in win(1.15 if k != 1 else .75, 1.15, None, True, k)] + [B((0, 2.55, F + .05), (w, .12, .12), 'any', STONE, ('-z',))]
    if k == 1: out += [p.moved(t=(0, h - .2, F)) for p in stepped(4.25, 3.3, 4, -.30, .02, (.93, .86, .72))] + [p.moved(t=(0, 5.0, F + .02)) for p in win(.55, .75)]
    return out + [q.moved(t=(0, 0, 0)) for q in chim(.9, -1.5, h + .9, h + rh + .75)]


def turret():      # Spanish turret on its corbel, 11 high with the cone
    s = lathe([(-1.3, .7), (-.9, 1.1), (0, 1.75), (.25, 1.82), (.3, 1.72), (4.4, 1.60), (4.45, 1.75), (4.7, 1.76), (4.72, 1.62), (6.0, 1.60), (6.05, 1.84), (6.3, 1.88), (6.32, 0)], 'stone', 16, 'y', angle=35); s = col(s, (.90, .82, .66)); s.lit = .4; out = [s] + [p.moved(t=(0, 6.25, 0)) for p in spire(16, 2.25, 4.3, 9, 1.3, 81, cross=False)] + [lit(tube([(0, 10.5, 0), (0, 11.6, 0)], .05, 'gilt', 4))]
    for a in np.arange(5) / 5 * TAU - .7: out += [p.moved(rot('y', a), (1.60 * sin(a), 5.2, 1.60 * cos(a))) for p in [B((0, 0, .03), (.42, .95, .08), 'any', STONE, ('-z',)), B((0, 0, .06), (.22, .72, .06), 'glass', (.03, .03, .04), ('-z',))]]
    return out


def bock():      # rock with the openings of the casemates, ruined wall and round tower; about 5.4 in radius
    f = Field((-6.4, 6.4), (-.3, 4.1), (-5.6, 5.6), .15); a = np.arctan2(f.Z / .85, f.X); r = np.hypot(f.X, f.Z / .85); R = 5.0 + .30 * np.sin(3 * a + 1) + .22 * np.sin(7 * a + .5) + .25 * wob(f.X * .9, f.Y * 1.6, f.Z * .9) - .20 * f.Y + .10 * np.sin(f.Y * 7)
    d = smax((r - R) * .8, f.Y - 3.3 - .16 * wob(f.X * 1.1, 0, f.Z * 1.1), .35); d = np.maximum(d, -f.Y - .2); holes = [(x, y, w) for x, y, w in ((-2.4, .9, .55), (-.6, .8, .7), (1.35, .95, .6), (2.9, .8, .45), (-1.5, 2.15, .32), (.45, 2.2, .36), (2.1, 2.2, .3))]
    for x, y, w in holes: q = np.maximum(np.abs(f.X - x) - w, np.minimum(np.abs(f.Y - y + .35) - .5 * w / .55 - .1, np.hypot(f.X - x, f.Y - y - .25 * w) - w)); d = smax(d, -np.maximum(q, 2.6 - f.Z), .08)
    def tc(x, y, z):
        c = mix((.64, .56, .42), (.86, .77, .60), .5 + .5 * wob(x, y * 3, z, 1.3)); c = lay(c, (.42, .52, .25), .75 * step(3.05, 3.35, y + .1 * wob(x, y, z, 2))); k = np.zeros(len(x))
        for hx, hy, hw in holes: k = np.maximum(k, (np.abs(x - hx) < hw * 1.02) * (np.abs(y - hy) < hw * 1.5) * (z < 4.05 - .25 * np.abs(x) * .4))
        return lay(c, (.10, .085, .07), .9 * k)
    out = [solid(f, d, 'rock', 2300, sym=False, hard=45, longest=1.6).tint(tc)]; rg = np.random.default_rng(5); S = np.array((.86, .78, .62))
    top = [1.5, 2.3, 2.2, 2.7, 2.4, 1.7, 1.2, .6]      # broken wall of blocks
    for i, H in enumerate(top):
        k = max(1, round(H / .55)); out += [B((-3.5 + i * .72, 3.15 + (j + .5) * H / k, -.6), (.70, H / k - .03, .9 - .04 * (j % 2)), 'any', S * rg.uniform(.86, 1.08), ('-y',)) for j in range(k)]
    out += [lit(col(extr([(-.34, 0), (.34, 0), (.34, .7), (0, 1.1), (-.34, .7)], 0, .06, 'any'), (.12, .10, .09)), .6).moved(t=(-1.7, 3.6, -.14))]
    t = col(lathe([(3.0, 1.32), (3.6, 1.25), (6.9, 1.15), (6.95, 1.30), (7.25, 1.32), (7.3, 1.28), (7.3, .95), (7.0, .92), (7.0, 0)], 'stone', 14, 'y', (2.6, 0, .4), 35), S * 1.02); t.lit = .4; out.append(t)
    out += [B((0, 7.55, 1.12), (.46, .55, .34), 'any', S * rg.uniform(.92, 1.08), ('-y',)).moved(rot('y', a), (2.6, 0, .4)) for a in np.arange(7) / 7 * TAU] + [p.moved(rot('y', a), (2.6 + 1.2 * sin(a), y, .4 + 1.2 * cos(a))) for a, y in ((-.5, 5.6), (.6, 4.5), (1.6, 5.8)) for p in [B((0, 0, .0), (.40, .95, .14), 'any', STONE, ('-z',)), B((0, 0, .05), (.18, .70, .08), 'glass', (.03, .03, .04), ('-z',))]]
    P = np.array([(x, 3.35, z) for x, z in rg.uniform(-3.6, 3.6, (80, 2)) if math.hypot(x, z) < 4 and abs(z + .6) > .7 and math.hypot(x - 2.6, z - .4) > 1.4][:34]); return out + [crown(P, np.tile((0., 1, 0), (len(P), 1)), .34, [np.array((.36, .50, .20)), np.array((.48, .60, .26))], rg)]


# ------------------------------------------------------------------ monuments
def patina(p, k=1.):
    p.tint(lambda x, y, z: lay(np.tile((.29, .41, .35), (len(x), 1)) * (.9 + .25 * wob(x, y, z, 2.2))[:, None], (.50, .70, .60), .45 * step(.1, .8, wob(x * 1.3, y * .6, z * 1.3, 1.7)))); p.lit = .35; return p


def plinth(ws, c=(.90, .85, .74)):      # stack of (width, depth, y0, y1)
    return [lit(col(rbox((0, (a + b) / 2, 0), (w, b - a, d), .06, 'stone'), np.array(c) * k), .3) for (w, d, a, b), k in zip(ws, (1, .95, .92, 1, 1))]


def gellefra():      # golden lady on her obelisk, 25.5 high
    out = plinth([(7, 7, 0, .8), (5.4, 5.4, .8, 1.6), (3.4, 3.4, 1.6, 4.2), (3.8, 3.8, 4.15, 4.5)]); o = lathe([(4.45, 1.45), (18.9, .98), (19.65, .45), (19.66, 0)], 'stone', 4, 'y', angle=20).moved(rot('y', PI / 4)); o = split(split(split(o, lambda x, y, z: y, 8), lambda x, y, z: y, 12), lambda x, y, z: y, 16); out.append(lit(facet(o, lambda x, y, z: np.array((.90, .86, .77)) * (.96 + .05 * sin(int(y) * 5.1))), .4))
    out += [B((0, 3.0, 1.71), (2.2, 1.2, .06), 'bronze', (.25, .34, .30), ('-z',)), col(tube([(.62 * cos(t), 6.6 + .62 * sin(t), .99) for t in np.linspace(0, TAU, 13)[:-1]], .13, 'bronze', 5, True), (.30, .42, .34))]
    f = Field((-1.25, 1.25), (-.1, 6.1), (-1.0, 2.0), .062); A = type('B', (), {})(); A.X, A.Y, A.Z = np.abs(f.X), f.Y, f.Z; a = np.arctan2(f.Z, f.X); y = f.Y
    robe = np.hypot(f.X, f.Z * 1.12) - np.interp(y, [0, .15, .8, 1.8, 2.7, 3.1, 3.6, 4.0], [.74, .70, .50, .47, .44, .33, .42, .30]) - .045 * np.sin(a * 9 + y * .8) * np.clip((3.0 - y) / 1.5, 0, 1); d = np.maximum(robe * .8, np.maximum(-y, y - 4.05))
    d = smin(d, f.ball((0, 3.72, .0), .40, (1.12, .75, .8)), .18); d = smin(d, chain(A, [(.17, 3.50, .24, .17), (.17, 3.48, .26, .15)], .1), .08); d = smin(d, chain(f, [(0, 4.0, 0, .15), (0, 4.45, .05, .14)], .05), .1); d = smin(d, f.ball((0, 4.72, .08), .30, (.88, 1.08, .98)), .05); d = smin(d, f.ball((0, 4.78, -.10), .32, (.96, .95, .95)), .06); d = smin(d, f.ball((0, 4.85, -.42), .15), .08)
    d = smin(d, chain(A, [(.42, 3.85, .02, .17), (.62, 3.62, .62, .13), (.44, 3.45, 1.25, .10)], .06), .08); d = np.minimum(d, np.hypot(np.hypot(f.X, f.Z - 1.38) - .48, f.Y - 3.40) - .13 - .03 * np.sin(8 * np.arctan2(f.Z - 1.38, f.X)))
    lady = solid(f, d, 'gilt', 1700, sym=False, hard=60, longest=1.2); lady.lit = .5; out += [lady.moved(t=(0, 19.95, 0)), lit(lathe([(19.6, .72), (19.95, .62), (20.0, 0)], 'gilt', 12, 'y'), .5)]
    # a soldier keeping watch, sitting, and a fallen one at his feet
    g = Field((-2.0, 2.0), (-.1, 2.0), (-.8, .9), .055); q = chain(g, [(-.7, .55, -.1, .27), (-.72, 1.05, -.12, .30), (-.70, 1.30, -.06, .20)], .1); q = smin(q, g.ball((-.68, 1.62, .02), .20), .05); q = smin(q, g.ball((-.68, 1.70, 0), .23, (1.1, .62, 1.1)), .03); q = smin(q, chain(g, [(-.7, .5, .0, .22), (-.35, .62, .45, .17), (-.30, .1, .60, .13), (-.18, .08, .78, .12)], .06), .08); q = smin(q, chain(g, [(-.8, .5, 0, .2), (-1.05, .30, .50, .16), (-1.1, .08, .70, .12)], .06), .08); q = smin(q, chain(g, [(-.45, 1.22, -.05, .13), (-.28, .85, .25, .11), (-.42, .72, .42, .09)], .05), .06); q = smin(q, chain(g, [(-.95, 1.22, -.05, .13), (-1.10, .85, .18, .11), (-.9, .62, .42, .09)], .05), .06)
    q = np.minimum(q, chain(g, [(.35, .20, .25, .24), (.95, .24, .22, .27), (1.25, .24, .20, .16)], .1)); q = smin(q, g.ball((1.55, .24, .22), .19), .05); q = smin(q, chain(g, [(.35, .18, .15, .17), (-.05, .36, .02, .13), (-.38, .08, -.02, .11)], .06), .07); q = smin(q, chain(g, [(1.1, .3, .4, .12), (.95, .08, .72, .09), (.6, .06, .78, .08)], .05), .05); q = np.maximum(q, -g.Y)
    return out + [patina(solid(g, q, 'bronze', 900, sym=False, hard=60, longest=1)).moved(np.eye(3) * 1.15, (0, 1.6, 2.15))]


def william():      # William II on his horse, hat in his raised hand; faces +X, on a plinth 3.9 high
    out = plinth([(6.4, 4.6, 0, .6), (5.2, 3.4, .6, 3.5), (5.9, 4.0, 3.45, 3.9)]) + [B((0, 2.05, e * 1.73), (3.2, 1.5, .06), 'bronze', (.25, .34, .30), ('-z' if e > 0 else '+z',)) for e in (-1, 1)]
    f = Field((-3.2, 3.6), (-.05, 6.9), (-1.35, 1.35), .075); b = smin(f.ball((-1.05, 2.72, 0), .92, (1.12, 1.0, .82)), f.ball((.95, 2.78, 0), .86, (1.18, 1.0, .82)), .7); b = smin(b, chain(f, [(1.45, 3.15, 0, .62), (2.0, 3.95, 0, .42), (2.25, 4.50, 0, .34)], .25), .3); b = smin(b, chain(f, [(2.25, 4.62, 0, .33), (2.75, 4.20, 0, .23), (3.02, 3.92, 0, .19)], .12), .12); b = smax(b, -np.hypot(f.X + 3.0, (f.Y - 1.1)) + .1, .1)
    leg = lambda s, P: chain(f, [(x, y, s * z, r) for x, y, z, r in P], .08); hf = [(1.35, 2.3, .36, .34), (1.42, 1.30, .38, .19), (1.36, .35, .38, .13), (1.46, .12, .38, .19)]; hl = [(1.35, 2.35, .36, .34), (2.15, 1.95, .38, .20), (1.95, 1.15, .38, .13), (1.75, .92, .38, .18)]; rr = [(-1.35, 2.35, .38, .46), (-1.55, 1.45, .40, .24), (-1.95, .95, .40, .15), (-1.70, .12, .40, .19)]; rl = [(-1.3, 2.35, .38, .46), (-1.15, 1.45, .40, .24), (-1.50, .95, .40, .15), (-1.15, .12, .40, .19)]
    for q in (leg(1, hf), leg(-1, hl), leg(1, rr), leg(-1, rl)): b = smin(b, q, .18)
    for s in (-1, 1): b = smin(b, cap(f, (2.12, 4.85, s * .16), (2.08, 5.15, s * .20), .10, .03), .05)
    b = smin(b, chain(f, [(-2.0, 3.05, 0, .18), (-2.45, 2.85, 0, .26), (-2.62, 1.9, 0, .28), (-2.50, 1.1, 0, .10)], .15), .1); a = np.maximum(np.abs(f.Z) - .11, 0); m = smax(np.hypot(f.X - 1.72 + (f.Y - 4.0) * -.55, a) - .34, np.abs(f.Y - 4.15) - .75, .1) + .03 * np.sin(f.Y * 14); b = smin(b, m, .08)
    r = chain(f, [(-.05, 3.55, 0, .52), (0, 4.15, 0, .40), (.02, 4.75, 0, .44)], .15); r = smin(r, chain(f, [(.02, 5.0, 0, .17), (.05, 5.3, 0, .15)], .05), .1); r = smin(r, f.ball((.08, 5.55, 0), .27, (1, 1.12, .92)), .05)
    for s in (-1, 1): r = smin(r, chain(f, [(0, 3.55, s * .40, .33), (.70, 3.05, s * .82, .25), (.55, 2.15, s * .88, .18), (.60, 1.72, s * .88, .15), (.88, 1.66, s * .88, .13)], .1), .12)
    r = smin(r, chain(f, [(0, 4.85, -.42, .18), (.45, 4.35, -.62, .15), (.95, 4.15, -.25, .12)], .06), .08); r = smin(r, chain(f, [(0, 4.85, .42, .18), (.35, 5.05, .85, .14), (.75, 5.65, 1.0, .11)], .06), .08); r = smin(r, smax(f.ball((.95, 5.95, 1.0), .42, (1.25, .62, .30)), -(f.Y - 5.72), .05), .04); r = smin(r, smax(np.hypot(f.X + .42 - (4.4 - f.Y) * -.22, f.Z * .62) - .42, np.abs(f.Y - 3.95) - .85, .15), .12)
    return out + [patina(solid(f, np.minimum(b, r), 'bronze', 2600, sym=False, hard=60, longest=1.2)).moved(t=(0, 3.88, 0))]


def duchess():      # bronze grand duchess with an outstretched hand, on a plinth 2.9 high
    out = plinth([(3.4, 3.4, 0, .9), (2.2, 2.2, .9, 2.65), (2.5, 2.5, 2.6, 2.9)]); f = Field((-1.05, 1.2), (-.05, 3.9), (-.9, 1.2), .05); a = np.arctan2(f.Z, f.X); y = f.Y
    d = np.hypot(f.X, f.Z) - np.interp(y, [0, .3, 1.2, 1.8, 2.1, 2.5, 2.7], [.72, .66, .50, .34, .27, .36, .24]) - .03 * np.sin(a * 10) * np.clip((1.8 - y) / 1, 0, 1); d = np.maximum(d * .85, np.maximum(-y, y - 2.72)); d = smin(d, chain(f, [(0, 2.6, 0, .13), (0, 2.95, .03, .11)], .05), .08); d = smin(d, f.ball((0, 3.18, .05), .23, (.9, 1.1, 1)), .04); d = smin(d, f.ball((0, 3.30, -.04), .27, (1, .72, 1)), .05); d = smin(d, f.ball((0, 3.42, -.16), .15), .05)
    d = smin(d, chain(f, [(.30, 2.52, 0, .14), (.62, 2.15, .30, .11), (.85, 2.25, .85, .08)], .05), .07); d = smin(d, chain(f, [(-.30, 2.52, 0, .14), (-.52, 2.0, .10, .11), (-.22, 1.72, .38, .08)], .05), .07); d = smin(d, smax(f.box((-.18, 1.55, .42), (.16, .14, .08), .04), -99 + 0 * f.X, .01), .03)
    return out + [patina(solid(f, d, 'bronze', 1100, sym=False, hard=60, longest=1)).moved(t=(0, 2.88, 0))]


# ------------------------------------------------------------------ market
def stall(k):      # 6.8 x 4, counter at 1.45, awning from 4.05 down to 3.2; front towards +Z; stripes in the instance's colour
    n = 11; w = 6.9; c = [(1, 1, 1) if i % 2 == 0 else (.2, 1, .2) for i in range(n)]; a, u = roofing(w, [(-1.95, 3.85, 0), (-.7, 4.05, .8), (.7, 3.75, 1), (1.95, 3.25, .2)], c, .09, 2); out = []
    for p in (a, valance(w, 3.27, 1.98, c, .50)):
        g = p.C.mean(1); s = g[:, 0] > g[:, 1] * .6; out += [col(Part(p.V, p.F[s], p.N[s], 'canvas'), (.96, .94, .88)), Part(p.V, p.F[~s], p.N[~s], 'toned')]
    for p in out: p.lit = .5
    W = np.array((.58, .38, .22)); rg = np.random.default_rng(k + 4); out = [join(out[0::2]), join(out[1::2]), u] + [lit(tube([(x, 0, z), (x, 3.75 if z < 0 else 3.22, z)], .08, 'bark', 5, caps=False).tint(lambda x, y, z: np.tile((.44, .29, .17), (len(x), 1)))) for x in (-2.95, 2.95) for z in (-1.55, 1.55)]
    out += [B((x, .66, 1.0), (.76, 1.24, .10), 'any', W * rg.uniform(.8, 1.15), ('-z',)) for x in np.linspace(-2.6, 2.6, 7)] + [B((e * 2.97, .66, 0), (.08, 1.24, 2.0), 'any', W * .85) for e in (-1, 1)] + [B((0, 1.36, 0), (6.2, .14, 2.4), 'any', W * 1.2)]
    P = [[((.95, .50, .08), 5), ((.80, .12, .08), 5), ((.55, .74, .22), 5), ((.94, .80, .20), 6), ((.44, .16, .42), 7)], [((.34, .56, .22), 3), ((.90, .42, .10), 5), ((.78, .14, .10), 6), ((.88, .86, .78), 4), ((.36, .20, .36), 5)], [((.93, .74, .30), 0), ((.86, .56, .22), 0), ((.92, .84, .60), 0), ((.80, .42, .16), 0), ((.93, .74, .30), 0)], [((.92, .22, .42), -1), ((.97, .80, .20), -1), ((.97, .95, .93), -1), ((.60, .34, .80), -1), ((.94, .42, .16), -1)]][k]
    for i, (c, m) in enumerate(P):
        x = -2.44 + i * 1.22; out += [B((x, 1.60, z), (1.12, .34, .06), 'any', W * 1.35, ('-y',)) for z in (-.82, .92)] + [B((x + e * .55, 1.60, .05), (.05, .34, 1.72), 'any', W * 1.25, ('-y',)) for e in (-1, 1)] + [B((x, 1.53, .05), (1.06, .10, 1.7), 'any', W * .5, ('-y',))]
        if m > 0:
            nx, nz = (4, 6) if m > 4 else (3, 4); r = 1.0 / nx / 2 * 1.02; out += [lit(col(ball((x - .5 + (a + .5) / nx, 1.62 + r * .7 + rg.uniform(0, .05), -.72 + (b + .5) * 1.56 / nz), r * rg.uniform(.92, 1.04), 'gloss', 6 if m < 5 else 5, 3 if m < 5 else 2, (1, .92, 1), -.35), np.array(c) * rg.uniform(.82, 1.12)), .5) for a in range(nx) for b in range(nz)]
        elif m == 0:      # cheese
            out += [col(lathe([(1.60, .0), (1.60, .40), (1.66, .45), (1.90, .45), (1.96, .40), (1.96, 0)], 'any', 12, 'y', (x, 0, z)), np.array(c) * rg.uniform(.9, 1.06)) for z in (-.42, .52)] + ([col(lathe([(1.97, 0), (1.97, .36), (2.24, .36), (2.28, .30), (2.28, 0)], 'any', 12, 'y', (x, 0, -.42)), np.array(c) * .9)] if i % 2 else [])
        else:      # flowers
            out += [lit(col(ball((x + a, 1.86, z), .34, 'any', 6, 3, (1, .75, 1), -.3), (.24, .42, .16)), .5) for a in (-.25, .25) for z in (-.4, .45)] + [lit(col(ball((x + rg.uniform(-.46, .46), 2.05 + rg.uniform(-.06, .10), rg.uniform(-.70, .80)), .13, 'any', 5, 2, (1, .7, 1), -.5), np.array(c) * rg.uniform(.85, 1.08)), .5) for _ in range(20)]
    out += [B((x, .30, -1.45), (.95, .58, .70), 'any', W * s) for x, s in ((-1.9, 1.0), (1.9, 1.15))]; q = folk((3, 0, 4, 1)[k]); s = [(.90, .88, .82), (.24, .42, .34), (.72, .20, .16), (.30, .40, .62)][k]
    for p in q:
        if p.mat == 'tint': p.mat = 'any'; p = col(p, s)
        out.append(p.moved(t=(0, .02, -1.55)))
    return out


# ------------------------------------------------------------------ gardens, squares
def posy(seed):      # tuft of five blossoms with leaves, blossoms in the instance's colour; about .5 in radius, .55 high
    rg = np.random.default_rng(seed); P = [(0, .42, 0)] + [(.36 * cos(a), .30 + rg.uniform(0, .1), .36 * sin(a)) for a in np.arange(5) / 5 * TAU + seed]; out = [col(ball((0, .08, 0), .44, 'any', 7, 3, (1.1, .62, 1.1), -.1), (.20, .36, .12))]
    V, F, C = [], [], []
    for x, y, z in P:
        n = np.array([x * .9, .8, z * .9]); n /= np.linalg.norm(n); M = align(n); o = len(V); V.append(np.array((x, y - .02, z))); C.append((1, .80, .35)); a0 = rg.uniform(0, 6)
        for i in range(10): r = .19 if i % 2 else .10; V.append(M @ np.array((r * cos(a0 + i * PI / 5), .06 if i % 2 else .02, r * sin(a0 + i * PI / 5))) + (x, y, z)); C.append((1, 1, 1) if i % 2 else (.8, .8, .8))
        F += [[o, o + 1 + (i + 1) % 10, o + 1 + i] for i in range(10)]
    p = smooth_part(V, F, 'petal', 80); fn = np.cross(p.V[p.F[:, 1]] - p.V[p.F[:, 0]], p.V[p.F[:, 2]] - p.V[p.F[:, 0]])
    if fn[:, 1].sum() < 0: p = smooth_part(V, [t[::-1] for t in F], 'petal', 80)
    p.C = np.array(C)[p.F]; p.lit = .8; return out + [p]


def baluster(): p = lathe([(0, .21), (.12, .21), (.16, .12), (.34, .20), (.50, .17), (.72, .09), (.90, .12), (.95, .20), (1.1, .20)], 'stone', 7, 'y', angle=40); return [lit(col(p, (.94, .88, .76)), .5)]


def sentry():      # sentry box in red, white and blue, 4.7 high, opening towards +Z
    b = bx((0, 1.65, 0), (1.9, 3.3, 1.9), 'any', skip=('-y',)); f = lambda x, y, z: y - .9 * np.minimum(np.abs(x), np.abs(z)) + 1
    for q in (lambda x, y, z: x, lambda x, y, z: z): b = split(b, q, 0)
    for i in range(1, 11): b = split(b, f, i * .42)
    K = [(.74, .10, .10), (.95, .94, .90), (.16, .42, .72)]; b = facet(b, lambda x, y, z: K[int(float(f(np.array(x), np.array(y), np.array(z))) / .42) % 3]); n = ('-z', '-y'); out = [b, B((0, 1.32, .96), (1.14, 2.64, .05), 'any', (.10, .10, .11), n)] + [B((e * .64, 1.36, 1.0), (.14, 2.72, .12), 'any', (.95, .94, .90), n) for e in (-1, 1)] + [B((0, 2.76, 1.0), (1.42, .14, .12), 'any', (.95, .94, .90), n), B((0, 3.36, 0), (2.2, .16, 2.2), 'any', (.95, .94, .90), ('-y',))]
    r = lathe([(3.44, 1.52), (3.9, .72), (4.55, 0)], 'gloss', 4, 'y', angle=20).moved(rot('y', PI / 4)); return out + [lit(col(r, (.70, .10, .09)), .5), ball((0, 4.62, 0), .14, 'gilt', 7, 5)]


def guard():      # soldier with beret and rifle, 2.5 high, faces +Z
    q = folk(0); out = []; navy = (.10, .14, .25)
    for p in q[:-1]:
        if p.mat == 'tint': p.mat = 'any'; p = col(p, navy)
        elif p.mat == 'any': p = col(p, (.07, .09, .15))
        out.append(p)
    out += [col(lathe([(1.02, .245), (1.02, .27), (1.13, .27), (1.13, .245)], 'any', 10, 'y').moved(np.diag([1, 1, .78])), (.95, .94, .90)), col(ball((.03, 1.96, -.02), .21, 'any', 8, 5, (1.08, .55, 1.0), -.4), (.08, .10, .18)), lit(col(tube([(.40, .30, .14), (.36, 1.35, .10)], .055, 'any', 5), (.36, .22, .12))), lit(col(tube([(.36, 1.3, .10), (.33, 2.15, .08)], .03, 'any', 4), (.12, .12, .13)))]
    return [p.moved(np.eye(3) * 1.18) for p in out]


# ------------------------------------------------------------------ on the table around the puzzle
def coffeecup():      # cup and saucer, 6.9 in radius, 5.7 high, handle towards +X; the coffee comes from the game (radius 3.66 at 4.85)
    BL, GO = (.10, .22, .52), (.90, .68, .28); s = lathe([(0, 3.9), (0, 4.2), (.12, 4.55), (.42, 5.6), (.95, 6.85), (1.04, 6.92), (1.05, 6.78), (.70, 5.7), (.50, 4.3), (.44, 2.9), (.40, 0)], 'porc', 44, 'y', angle=32)
    c = lathe([(.44, 0), (.44, 2.35), (.52, 2.5), (.66, 2.45), (.80, 2.5), (1.3, 3.0), (2.1, 3.42), (3.4, 3.78), (4.8, 3.98), (5.6, 4.08), (5.70, 4.02), (5.66, 3.90), (4.8, 3.80), (3.4, 3.58), (2.1, 3.2), (1.3, 2.6), (1.2, 0)], 'porc', 44, 'y', angle=32)
    for y in (4.62, 5.02, 5.18, 5.30): c = split(c, lambda x, q, z: q, y)
    for r in (4.75, 4.90, 6.10, 6.45): s = split(s, lambda x, y, z: np.hypot(x, z), r)
    s = facet(s, lambda x, y, z: BL if 6.09 < math.hypot(x, z) < 6.46 and y > .6 else GO if (4.74 < math.hypot(x, z) < 4.91 and y > .47) or math.hypot(x, z) > 6.80 else (.97, .96, .93))
    c = facet(c, lambda x, y, z: BL if 4.62 < y < 5.02 and math.hypot(x, z) > 3.9 else GO if 5.18 < y < 5.30 and math.hypot(x, z) > 3.9 or y > 5.6 else (.97, .96, .93)); h = tube([(3.75, 4.55, 0), (4.6, 4.75, 0), (5.5, 4.35, 0), (5.7, 3.45, 0), (5.1, 2.55, 0), (4.2, 2.15, 0), (3.25, 2.1, 0)], [.34, .30, .27, .26, .26, .28, .36], 'porc', 10, round_=1.5, caps=False)
    return [s, c, h] + [col(ball((3.93 * cos(a), 4.05 - .0, 3.93 * sin(a)), .13, 'porc', 6, 3, (1, 1, 1)), BL if i % 2 else GO) for i, a in enumerate(np.arange(24) / 24 * TAU + .13)]


def teaspoon(): return [p.moved(np.eye(3) * .40) for p in breakfast.spoon()]


def spectacles():      # reading glasses with folded arms: rims round (+-2.55, .22, 0), 2.3 x 2.05 in radius; the lenses come from the game
    T = lambda p: p.tint(lambda x, y, z: mix((.20, .09, .04), (.70, .40, .14), .5 + .5 * wob(x * 1.4, y * 2, z * 1.4, 1.1))); out = []
    for s in (-1, 1):
        R = [(s * 2.55 + 2.30 * cos(a) * (1 + .03 * sin(a)), .24, -2.05 * sin(a)) for a in np.linspace(0, TAU, 29)[:-1]]; out.append(T(tube(R, .20, 'horn', 8, True))); out += [T(rbox((s * 4.85, .30, -.75), (.55, .42, .75), .10, 'horn')), col(ball((s * 4.90, .54, -.70), .07, 'gilt', 6, 3), (.95, .72, .28))]
        y = .42 if s < 0 else .82; out.append(T(tube([(s * 4.95, .34, -1.05), (s * 4.70, y, -1.55), (s * 2.0, y + .05, -2.55), (-s * 2.6, y + .08, -3.75), (-s * 3.9, y - .05, -4.35), (-s * 4.5, y - .22, -5.0)], [.16, .17, .16, .17, .22, .16], 'horn', 7)))
        out.append(col(ball((s * .62, .42, -.05), .22, 'porc', 6, 4, (.5, 1, 1.3)), (.93, .90, .84)))
    return out + [T(tube([(-.42, .30, -.55), (-.2, .50, -.80), (.2, .50, -.80), (.42, .30, -.55)], .17, 'horn', 7, round_=1.0))]


def pencil(): return [col(lathe([(-8.2, 0), (-8.2, .36), (-8.05, .43), (-7.2, .44)], 'any', 12, 'x'), (.90, .50, .50)), lathe([(-7.2, .47), (-7.0, .49), (-6.9, .46), (-6.75, .49), (-6.6, .46), (-6.4, .47)], 'gilt', 12, 'x'), col(lathe([(-6.4, .45), (6.9, .45)], 'gloss', 6, 'x', angle=20), (.95, .70, .08)), lathe([(6.9, .45), (8.2, .13)], 'wood', 12, 'x'), col(lathe([(8.2, .13), (8.65, 0)], 'any', 8, 'x'), (.14, .14, .15))]


def jetting(): return moselle.fountain()


PROPS = {'palace': palace, 'cathedral': cathedral, **{f'narrow{k + 1}': (lambda k=k: narrow(k, k == 3)) for k in range(4)}, **{f'gabled{k + 1}': (lambda k=k: gabled(k)) for k in range(3)}, 'turret': turret, 'bock': bock, 'gellefra': gellefra, 'william': william, 'duchess': duchess, **{f'stall{k + 1}': (lambda k=k: stall(k)) for k in range(4)},
         'fountain': jetting, 'posy1': lambda: posy(1), 'posy2': lambda: posy(2), 'hedge1': lambda: grund.hedge(1), 'hedge2': lambda: grund.hedge(2), 'tree1': lambda: grund.tree(1, 130, 1.05), 'tree2': lambda: grund.tree(2, 130, 1.05), 'baluster': baluster, 'lamp': grund.lamp, 'sentry': sentry, 'guard': guard,
         **{f'folk{k}': (lambda k=k: folk(k)) for k in range(5)}, 'ctable': grund.ctable, 'sunshade': grund.sunshade, 'coffeecup': coffeecup, 'teaspoon': teaspoon, 'spectacles': spectacles, 'pencil': pencil}
