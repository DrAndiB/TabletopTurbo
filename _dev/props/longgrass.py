"""Long Grass: goals with nets, the match ball, moles, molehills, corner flags, advertising boards, a stand with peg people, floodlights, boot, whistle, trophy, bottle, flowers."""
from topsy import *


def goal():      # posts at z = -11.5 and 11.5, 9 high, net 7 deep towards -x
    out = []; Hh, Z, B = 9., 11.5, 7.
    for s in (-1, 1):
        out += [two_tone(lathe([(0, .62), (9.0, .60)], 'tg', 14, 'y', (0, 0, s * Z)), lambda x, y, z: .9 - y, WHITE, (.10, .11, .13)), turned([(0, 1.5), (.35, 1.5), (.55, 1.25), (.6, .6)], 'tm', (.13, .14, .16), 14, c0=(0, 0, s * Z)), col(ball((0, Hh, s * Z), .66, 'tg', 14, 8), WHITE),
                rod([(0, Hh - .2, s * Z), (-3.2, Hh - .5, s * Z), (-B, Hh - 3.4, s * Z), (-B - .4, .3, s * Z)], .24, 'tp', (.80, .82, .84), 8, round_=1.4), rod([(-B - .4, .25, s * Z), (0, .25, s * Z)], .20, 'tp', (.80, .82, .84), 7)]
    out += [col(lathe([(-Z, .60), (Z, .60)], 'tg', 14, 'z', (0, Hh, 0)), WHITE), rod([(-B - .4, .25, -Z), (-B - .4, .25, Z)], .20, 'tp', (.80, .82, .84), 7)]
    # net: cords from the bar over the stays down to the ground, sagging between them
    side = [(0, Hh - .25), (-2.6, Hh - .75), (-5.2, Hh - 1.9), (-6.7, Hh - 4.2), (-B - .15, 2.2), (-B - .3, .4)]
    def at_(k, z): x, y = side[k]; return (x, y - .45 * (1 - (z / Z) ** 2) * (.4 + k * .35) * (k < 5), z)
    for z in np.linspace(-Z, Z, 21)[1:-1]: out.append(rod([at_(k, z) for k in range(6)], .055, 'tm', WHITE, 3, caps=False))
    P = np.array(side); L = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    for t in np.linspace(.08, .98, 11): u = t * L[-1]; k = min(int(np.searchsorted(L, u)) - 1, 4); q = (u - L[k]) / (L[k + 1] - L[k]); out.append(rod([tuple(np.array(at_(k, z)) * (1 - q) + np.array(at_(k + 1, z)) * q) for z in np.linspace(-Z, Z, 9)], .055, 'tm', WHITE, 3, caps=False))
    for s in (-1, 1):
        for x in np.arange(-6.6, -.4, 1.15): y1 = np.interp(-x, -P[:, 0], P[:, 1]); out.append(rod([(x, .3, s * Z), (x, y1, s * Z)], .05, 'tm', WHITE, 3, caps=False))
        for y in np.arange(1.3, 8, 1.15): x1 = np.interp(-y, -P[:, 1], P[:, 0]); out.append(rod([(-.5, y, s * Z), (x1, y, s * Z)], .05, 'tm', WHITE, 3, caps=False))
    return [lit(p, .6) for p in out]


def football(R=3.6):      # 12 black, 20 white panels, each a little raised, centre at the origin
    g = (1 + 5 ** .5) / 2; V = np.array([v for a in (-1, 1) for b in (-g, g) for v in ((0, a, b), (a, b, 0), (b, 0, a))]); V /= np.linalg.norm(V[0]); D = V @ V.T; near = [np.flatnonzero((D[i] > .4) & (D[i] < .9)) for i in range(12)]; panels = []
    third = lambda i, j: (V[i] * 2 + V[j]) / 3
    def ring(P, n): P = np.array(P); c = P.mean(0); u = P[0] - c; u /= np.linalg.norm(u); w = np.cross(c / np.linalg.norm(c), u); return P[np.argsort(np.arctan2((P - c) @ w, (P - c) @ u))]
    for i in range(12): panels.append((ring([third(i, j) for j in near[i]], 5), (.05, .05, .06)))
    for i in range(12):
        for j in near[i]:
            for k in near[i]:
                if i < j < k and D[j, k] > .4: panels.append((ring([third(a, b) for a in (i, j, k) for b in (i, j, k) if a != b], 6), (.95, .95, .92)))
    out = {}
    for P, c in panels:
        m = P.mean(0); E = np.array([P[a] * (1 - t) + P[(a + 1) % len(P)] * t for a in range(len(P)) for t in (0, 1 / 3, 2 / 3)]); E = np.r_[E, E[:1]]; rows = [np.tile(m, (len(E), 1))]
        for q, h in ((.55, 1.012), (.93, 1.010), (1.0, .975)): Q = m + (E - m) * q; rows.append(Q)
        rows = [r / np.linalg.norm(r, axis=1)[:, None] * R * h for r, h in zip(rows, (1.012, 1.012, 1.010, .972))]; p = grid_part(rows, 'tp', 45); a, b, d = (p.V[p.F[:, i]] for i in range(3))
        if np.einsum('ij,ij->i', a, np.cross(b, d)).sum() < 0: p = grid_part(rows, 'tp', 45, True)
        out.setdefault(c, []).append(col(p, c))
    return [join(v) for v in out.values()]


def mole():      # looks along +z; a miner's helmet with a lamp, round glasses, big pink hands
    f = Field((-1.7, 1.7), (-1.6, 1.7), (-1.5, 2.2), .05); d = f.ball((0, -.25, 0), 1, (1.12, 1.3, 1.02)); d = smin(d, f.ball((0, .45, .12), 1, (.86, .80, .86)), .35); d = smin(d, chain(f, [(0, .30, .70, .46), (0, .28, 1.28, .22)]), .30); out = [col(solid(f, d, 'tf', 900, longest=.6), (.17, .15, .19), lambda x, y, z: .85 + .5 * step(.2, 1.4, z))]
    out += [col(ball((0, .30, 1.50), .23, 'tg', 12, 8), (.96, .50, .58)), rod([(-.24, .02, 1.12), (0, -.05, 1.22), (.24, .02, 1.12)], .035, 'tm', (.05, .03, .04), 5)]
    for s in (-1, 1):
        g = Field((-.7, .7), (-.35, .35), (-.8, .8), .045); h = ell(g, (0, 0, -.15), (.36, .17, .38))
        for k in (-1.5, -.5, .5, 1.5): h = smin(h, cap(g, (k * .15, 0, .05), (k * .24, -.03, .46), .095, .05), .06)
        out.append(col(solid(g, h, 'tp', 300, sym=False, longest=.5), (.95, .62, .62)).moved(rot('y', s * .5) @ rot('x', .25), (s * 1.02, -.22, .62)))
        T = lambda a: (s * .35 + .29 * cos(a), .56 + .29 * sin(a), 1.20 - .12 * abs(cos(a))); out += [rod([T(a) for a in np.arange(16) * TAU / 16], .045, 'tg', (.06, .06, .07), 5, closed=True), col(ball((s * .35, .56, 1.04), .27, 'tg', 12, 8, (1, 1, .32)), (.70, .84, .92)), col(ball((s * .30, .54, 1.13), .10, 'tg', 8, 6, (1, 1, .5)), (.03, .03, .04))]
    out += [rod([(-.08, .60, 1.24), (.08, .60, 1.24)], .04, 'tg', (.06, .06, .07), 5), turned([(.92, 1.14), (.96, 1.18), (1.01, 1.12), (1.04, .96), (1.32, .92), (1.60, .71), (1.76, .38), (1.80, 0)], 'tg', (.98, .74, .08), 24, c0=(0, 0, -.06)), rod([(0, 1.20, .84), (0, 1.55, .72), (0, 1.80, .30), (0, 1.84, -.10), (0, 1.76, -.50), (0, 1.40, -.96)], .10, 'tg', (.98, .74, .08), 7, round_=.2)]
    out += [turned([(0, .26), (.18, .26), (.24, .22)], 'tk', STEEL, 14, 'z', (0, 1.36, .80)), lit(col(ball((0, 1.36, 1.04), .20, 'tgl', 12, 6, (1, 1, .5)), (1, .90, .55)), 1)]
    return out


def heap():      # molehill with the hole on top
    f = Field((-3.5, 3.5), (-.15, 2.0), (-3.5, 3.5), .09); r = np.hypot(f.X, f.Z); t = np.arctan2(f.Z, f.X); top = 1.62 * np.clip(1 - (r / (2.85 + .22 * np.cos(3 * t + 1) + .12 * np.cos(7 * t))) ** 2, 0, 1) ** .85 - .9 * np.exp(-(r / 1.05) ** 4) + .13 * wob(f.X, 0 * f.Y, f.Z, 2.2) * np.clip(r, 0, 1) * np.clip((2.9 - r) * 2, 0, 1) - 1.2 * np.clip(r - 2.75, 0, 1); d = (f.Y - top) * .8; g = np.random.default_rng(3)
    for i in range(30): a, q, s = g.uniform(0, TAU), g.uniform(1.2, 3.1), g.uniform(.14, .36); d = smin(d, f.ball((q * cos(a), max(.05, 1.35 * (1 - (q / 2.9) ** 2)), q * sin(a)), s, (1, .8, 1)), .08)
    return [solid(f, smax(d, -.10 - f.Y, .05), 'soil', 1500, sym=False, longest=1.2).tint(lambda x, y, z: mix((.17, .10, .055), (.36, .23, .13), .5 + .55 * wob(x, y, z, 2.)))]


def flagpole():      # corner flag, 9 high; the cloth is made in the game
    y = np.linspace(.9, 8.8, 60); p = lathe([(a, .24) for a in np.linspace(1.3, 9, 26)], 'tg', 12, 'y'); out = [two_tone(p, lambda x, y, z: np.sin(np.arctan2(z, x) + y * 2.4) - .1, WHITE, (.86, .16, .10)), col(ball((0, 9.05, 0), .34, 'tg', 12, 8), (.98, .74, .08)), turned([(0, 1.25), (.25, 1.25), (.5, .95), (.62, .4), (.62, 0)], 'tm', (.12, .13, .14), 18)]
    a = np.linspace(0, TAU * 4.5, 46); return out + [rod(np.c_[.30 * np.cos(a), .55 + .85 * a / a[-1], .30 * np.sin(a)], .055, 'tk', STEEL, 5)]


def hoarding():      # frame of an advertising board: 24 wide, 4 high, front towards +z
    c = (.78, .80, .82); out = [rbox((0, y, 0), (24.5, .30, .75), .08, 'tkb') for y in (.18, 4.05)] + [rbox((x, 2.1, 0), (.32, 4.1, .75), .08, 'tkb') for x in (-12.1, 12.1)]; out = [col(p, c) for p in out]
    for x in (-8, 0, 8): out += [col(rbox((x, .14, -1.0), (.5, .28, 3.0), .08, 'tkb'), (.62, .64, .66)), rod([(x, .3, -2.2), (x, 3.6, -.3)], .14, 'tkb', c, 6)]
    return out


def stand():      # wooden toy stand, 34 wide, 13 deep, with peg people in the four colours; looks towards +z
    out = [col(rbox((0, 1.1 + 2.2 * k, 3.6 - 3.6 * k), (34, 2.2 + .02 * k, 3.7), .14, 'tw'), c) for k, c in enumerate(((.86, .67, .42), (.80, .60, .36), (.86, .67, .42)))]; out += [col(rbox((0, 2.2, 0 - .1), (33.6, 4.3, 3.3), .05, 'tw'), (.55, .38, .22)), col(rbox((0, 3.3, -3.7), (33.6, 6.4, 3.2), .05, 'tw'), (.55, .38, .22))]
    out += [col(rbox((x, 7.8, -5.8), (.9, 15.6, .9), .12, 'twu'), WHITE) for x in (-16, 0, 16)] + [rod([(x, 15.2, -5.8), (x, 14.2, 3.6)], .22, 'tp', WHITE, 6) for x in (-16, 0, 16)]
    n = 17
    for i in range(n): out.append(col(rbox((-17 + 34 * (i + .5) / n, 15.45, -1.0), (34 / n + .01, .35, 10.4), .06, 'tm', 1, rot('x', .10)), (.82, .13, .10) if i % 2 else WHITE))
    g = np.random.default_rng(8); C = [(.86, .14, .10), (.12, .36, .84), (.98, .76, .10), (.14, .60, .26)]
    for k in range(3):
        for i in range(9):
            if g.uniform() < .14: continue
            x = -14.8 + 3.7 * i + g.uniform(-.4, .4); y = 2.2 + 2.2 * k; z = 3.4 - 3.6 * k + g.uniform(-.2, .2); c = C[g.integers(0, 4)]; s = g.uniform(.92, 1.08); skin = [(.95, .76, .56), (.80, .56, .36), (.52, .33, .20)][g.integers(0, 3)]
            out += [turned([(0, .86 * s), (.12, .92 * s), (1.2, .80 * s), (2.1 * s, .52 * s), (2.35 * s, .34 * s)], 'tg', c, 12, c0=(x, y, z)), col(ball((x, y + 2.95 * s, z), .74 * s, 'tg', 12, 8), skin), col(ball((x, y + 3.02 * s, z - .05), .78 * s, 'tg', 12, 6, (1, 1, 1), .25, PI / 2), C[g.integers(0, 4)] if i % 3 == 0 else [(.20, .12, .07), (.75, .55, .25), (.10, .08, .07)][i % 3])]
            if i % 4 == 1: out += [rod([(x + q * .7, y + 1.9 * s, z), (x + q * 1.15, y + 3.6, z + .15)], .16, 'tg', c, 6) for q in (-1, 1)] + [col(rbox((x, y + 4.0, z + .2), (3.0, .75, .12), .04, 'tm'), c), col(rbox((x, y + 4.0, z + .2), (1.0, .76, .14), .04, 'tm'), WHITE)]
    return out


def flood():      # floodlight mast, 30 high, lamps towards +z
    out = [col(rbox((0, .6, 0), (5, 1.2, 5), .3, 'tm'), (.55, .56, .57))]
    for a in range(4): s, t = (-1, 1)[a & 1], (-1, 1)[a >> 1]; out.append(lit(rod([(s * 1.6, 1, t * 1.6), (s * .55, 24, t * .55)], .22, 'tkb', (.72, .74, .76), 6), .9))
    for k in range(8):
        y0, y1 = 1.4 + 2.8 * k, 1.4 + 2.8 * (k + 1); w = lambda y: 1.6 - 1.05 * (y - 1) / 23
        for a in range(4): c0, c1 = [((-1, -1), (1, -1), (1, 1), (-1, 1))[(a + j) % 4] for j in (0, 1)]; out.append(lit(rod([(c0[0] * w(y0), y0, c0[1] * w(y0)), (c1[0] * w(y1), y1, c1[1] * w(y1))], .11, 'tkb', (.66, .68, .70), 4, caps=False), .9))
    M = rot('x', .5); out += [q.moved(M, (0, 26.2, .6)) for q in [col(rbox((0, 0, -.4), (9.4, 6.2, .4), .12, 'tkb'), (.40, .42, .45))] + [p for i in range(4) for j in range(3) for p in (turned([(-.3, .5), (.1, 1.0), (.5, 1.05), (.45, .92)], 'tk', STEEL, 14, 'z', ((i - 1.5) * 2.25, (j - 1) * 2.0, 0)), lit(col(disc(.92, .1, 'tgl', 14, 'z', ((i - 1.5) * 2.25, (j - 1) * 2.0, .36)), (1, .96, .82)), 1))]]
    return out


def boot():      # football boot, 25 long, toe towards +x
    f = Field((-13.2, 13.2), (.4, 13.0), (-5.4, 5.4), .22); X, Y, Z = f.X, f.Y, f.Z; zc = .7 * np.sin((X + 4) / 9); w = np.interp(X, [-12.5, -9, -4, 3, 8, 11, 12.8], [2.6, 3.5, 3.0, 4.3, 4.1, 2.9, 1.0]); top = np.interp(X, [-12.5, -10.5, -5, -1, 4, 9, 12.5], [11.5, 11.8, 10.6, 8.6, 6.2, 4.8, 3.2]); n = 2.6; body = ((np.abs((Z - zc) / w) ** n + np.abs((Y - 2.0) / np.maximum(.4, top - 2.0)) ** n) ** (1 / n) - 1) * 2.2
    body = smax(body, 1.9 - Y, .3); body = smax(body, np.abs(X) - 12.4 + .06 * Z ** 2, 1.6); hole = np.sqrt(((X + 7.0) / 4.6) ** 2 + ((Z - zc) / 2.35) ** 2) - 1; body = smax(body, -np.maximum(hole * 2.3, 3.4 - Y), .35)
    sole = smax(np.abs(Z - zc) - w - .15 + .02 * (X < -8), np.abs(Y - 1.75) - .42, .25); sole = smax(sole, np.abs(X) - 12.7 + .05 * Z ** 2, 1.5)
    p = solid(f, body, 'tl', 3000, sym=False, longest=3); p = col(p, (.10, .30, .72))
    for c in (1.6, 3.5, 5.4): p = area(p, [lambda x, y, z, c=c: .55 - np.abs(x + .45 * y - c), lambda x, y, z: np.abs(z - .5) - 1.9, lambda x, y, z: y - 2.3], WHITE)
    p = area(p, [lambda x, y, z: x - 9.4 + .10 * z ** 2], (.96, .80, .12))
    out = [p, col(solid(f, sole, 'tp', 800, sym=False, longest=3), (.95, .78, .10))]
    out += [turned([(0, .55), (1.4, .72)], 'tp', (.95, .95, .92), 10, c0=(x, 0, z)) for x, z in ((-11, -1.6), (-11, 1.6), (-8, -1.9), (-8, 1.9), (3, -2.9), (3, 3.6), (7, -2.6), (7, 3.6), (10.3, .8))]
    for k in range(6): x = -2.2 + 1.35 * k; y = np.interp(x, [-12.5, -10.5, -5, -1, 4, 9], [11.5, 11.8, 10.6, 8.6, 6.2, 4.8]) + .15; z = .7 * sin((x + 4) / 9); out.append(rod([(x, y - .55, z - 1.9), (x + .1, y + .12, z - .7), (x + .1, y + .12, z + .7), (x, y - .55, z + 1.9)], .24, 'tso', WHITE, 6, round_=.6))
    return out + [rod([(-2.4, 9.3, -.5), (-3.4, 10.2, -3.4), (-1.6, 9.4, -5.0), (-1.9, 9.4, -1.6), (-2.4, 9.3, -.2)], .22, 'tso', WHITE, 6, round_=.8), rod([(-2.4, 9.3, .3), (-3.2, 10.2, 3.6), (-1.2, 9.3, 5.6), (-1.7, 9.4, 2.0), (-2.4, 9.3, .4)], .22, 'tso', WHITE, 6, round_=.8), rod([(-2.4, 9.35, 0), (-.6, 8.6, 3.8), (.4, 4.6, 5.6)], .22, 'tso', WHITE, 6, round_=1.2)]


def whistle():      # referee's whistle, 11 long, with its cord
    f = Field((-4.2, 8.4), (-.1, 5.2), (-3.0, 3.0), .13); d = np.maximum(f.cyl_z(-1, 2.55, 2.5), np.abs(f.Z) - 2.0); m = f.box((4.2, 3.95, 0), (4.0, .95, 1.6), .25); d = smax(smin(d, m, .6), np.abs(f.Z) - 2.0, .3); d = np.maximum(d, -np.maximum(f.cyl_z(-1, 2.55, 1.9), np.abs(f.Z) - 1.55) if False else d); d = np.maximum(d, -f.box((1.9, 4.9, 0), (.75, 1.5, 1.3), .1)); d = np.maximum(d, -f.box((8.3, 3.95, 0), (1.5, .38, 1.15), .1))
    out = [col(solid(f, d, 'tk', 1500, longest=2.5), (.95, .72, .28)), col(ball((.4, 3.4, 0), .9, 'tco', 12, 8), (.75, .52, .32)), rod([(-3.4 + .75 * cos(a), 3.6 + .75 * sin(a), 0) for a in np.arange(12) * TAU / 12], .16, 'tk', STEEL, 6, closed=True)]
    return out + [rod([(-3.9, 3.6, 0), (-5.6, .5, 1.0), (-9, .3, 4.2), (-13, .3, 2.0), (-12, .3, -3.6), (-7, .3, -4.6), (-5.0, .6, -1.6), (-4.0, 3.2, -.2)], .30, 'tso', (.80, .12, .10), 6, round_=1.6)]


def trophy():      # the cup, 15 high, with ribbons
    gold = (.98, .76, .28); out = [turned([(0, 3.6), (2.4, 3.4), (2.6, 3.0), (2.6, 0)], 'tg', (.24, .13, .07), 28), col(rbox((0, 1.25, 3.50), (3.0, 1.2, .5), .05, 'tk'), gold), turned([(2.55, 2.4), (2.8, 2.4), (3.2, 1.5), (3.9, .7), (5.0, .55), (5.3, 1.0), (5.6, .7), (6.6, 1.6), (8.4, 3.3), (10.6, 4.0), (12.6, 4.15), (12.8, 4.4), (13.05, 4.4), (13.1, 4.1), (12.4, 3.85), (10.4, 3.6), (8.6, 2.9), (7.4, 1.4), (7.2, 0)], 'tk', gold, 32)]
    for s in (-1, 1): out.append(rod([(s * 3.9, 11.6, 0), (s * 6.0, 12.0, 0), (s * 6.4, 9.6, 0), (s * 4.6, 7.8, 0), (s * 3.1, 8.2, 0)], .32, 'tk', gold, 8, round_=1.2))
    for s, c in ((-1, (.86, .14, .10)), (1, (.12, .36, .84))): w = lambda t: s * (4.7 + .4 * sin(t * 5)); out += two([[(w(t) + j * .55, 8.2 - 6.8 * t, .35 + 1.1 * t + .25 * sin(t * 7)) for j in (-1, 1)] for t in np.linspace(0, 1, 9)], 'tm', c, (0, 0, .03))
    return out


def drink():      # sports bottle, lying about 21 high
    out = [two_tone(lathe([(0, 0), (0, 2.9), (.3, 3.3), (6.0, 3.3), (7.0, 2.85), (9.0, 2.85), (10, 3.3), (14.6, 3.3), (15.4, 3.0), (15.6, 2.6)], 'tp', 26, 'y'), lambda x, y, z: np.minimum(y - 1.2, 5.6 - y), (.80, .90, .96), (.12, .50, .86)), turned([(15.4, 2.9), (15.6, 3.1), (17.0, 3.0), (17.8, 2.2), (18.0, 1.2), (18.2, .9), (19.4, .9), (19.6, 1.25), (20.6, 1.15), (20.8, .8), (20.8, 0)], 'tg', (.95, .42, .06), 24)]
    return out + [col(rbox((3.1 * cos(a), 16.2, 3.1 * sin(a)), (.18, 1.1, .3), .06, 'tg', 1, rot('y', -a)), (.95, .42, .06)) for a in np.arange(18) * TAU / 18]


def seedbox():      # a box of lawn seed nobody has opened yet: 16 wide, 22 high, 6 deep, front towards +z
    out = [col(rbox((0, 11, 0), (16, 22, 6), .15, 'tm'), (.20, .52, .20)), col(rbox((0, 16.6, 3.0), (15.9, 7.6, .06), .02, 'tm'), (.96, .84, .30)), col(rbox((0, 3.6, 3.0), (15.9, 7.0, .06), .02, 'tm'), (.42, .27, .15))]
    out += [flatword('LAWN', 6.4, .10, 'tm', (.12, .34, .12), 13.4).moved(t=(0, 17.7, 3.04)), flatword('grows by itself', 2.2, .08, 'tm', (.12, .34, .12), 12.6).moved(t=(0, 14.2, 3.04)), flatword('MOW IT!', 3.6, .10, 'tm', WHITE, 11).moved(t=(0, 3.2, 3.04))]; g = np.random.default_rng(5)
    for i in range(30): x = -7.4 + 14.8 * i / 29; out.append(two([[(x - .32, 6.6, 3.10), (x + .32, 6.6, 3.10)], [(x + g.uniform(-.6, .6), 6.6 + g.uniform(3.2, 6.2), 3.12), (x + .05, 6.6 + 3.2, 3.12)]], 'tm', [(.48, .74, .24), (.34, .62, .18)][i % 2], (0, 0, .01))[0])
    return out


def clover(): return [join([leafdisc((.42 * cos(a), .9, .42 * sin(a)), .42, .1, -a, (.22, .46, .14), 8) for a in (0, 2.1, 4.2)]), col(ball((.7, 1.35, .3), .42, 'tm', 9, 6), (.92, .80, .86))]


PROPS = dict(goal=goal, football=football, mole=mole, heap=heap, flagpole=flagpole, hoarding=hoarding, stand=stand, flood=flood, boot=boot, whistle=whistle, trophy=trophy, drink=drink, seedbox=seedbox, lawndaisy=lawndaisy, dandelion=dandelion, clover=clover)
