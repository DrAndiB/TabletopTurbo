"""What the four winter versions add to their tables (Crémant Curves, Wantermaart, Grund, Old Town): sieve with icing sugar, waiting children, banner, sack, mulled wine, plate, candle holder, light pole, party hat, paper streamer, sledge. 1 unit = 1 cm."""
from slippers import *
import slippers
MAT.update(tinx=((.80, .81, .84), .28, 1, .1, 0), mesh=((.66, .67, .70), .45, .8, 0, 0), wine=((.30, .02, .06), .05, 0, 1, 0), cinna=((.48, .24, .10), .8, 0, 0, 28), flesh=((.98, .60, .12), .35, 0, .5, 0), pith=((.99, .88, .64), .5, 0, .2, 0), woodh=((.62, .42, .24), .6, 0, .2, 35), hatp=((1, 1, 1), .34, 0, .5, 1), wool=((1, 1, 1), .9, 0, 0, 1), goldp=((.96, .74, .26), .30, .15, .7, 0), dotw=((.97, .96, .92), .4, 0, .4, 0), ironx=((.10, .12, .11), .45, .5, .2, 0), paperc=((1, 1, 1), .6, 0, 0, 1))


def sieve():      # flour sieve lying on a heap of icing sugar, 14 across, handle towards +X
    out = [lathe([(2.45, 6.55), (2.45, 7.0), (4.9, 7.0), (5.08, 7.12), (5.16, 6.98), (5.08, 6.82), (4.7, 6.82), (2.75, 6.55)], 'tinx', 40, 'y', angle=32)]
    out.append(lit(lathe([(2.62, 6.7), (2.60, 0)], 'mesh', 32, 'y'), .8))
    for k in range(-7, 8): r = math.sqrt(6.6 ** 2 - (k * .86) ** 2); out += [lit(tube([(-r, 2.68, k * .86), (r, 2.68, k * .86)], .055, 'tinx', 4, caps=False), .7), lit(tube([(k * .86, 2.74, -r), (k * .86, 2.74, r)], .055, 'tinx', 4, caps=False), .7)]
    out += [tube([(6.9, 4.2, s * 1.0), (9.5, 3.9, s * .8), (12.2, 3.7, s * .35)], .26, 'tinx', 7) for s in (-1, 1)] + [lathe([(11.6, 0), (11.6, .62), (12.0, .82), (15.5, 1.0), (18.6, .88), (19.4, .62), (19.6, 0)], 'woodh', 14, 'x', (0, 3.62, 0), angle=40), tube([(19.4, 3.6, 0), (20.2, 3.7, .35), (20.5, 3.7, 0), (20.2, 3.7, -.35), (19.4, 3.6, 0)], .10, 'tinx', 5)] + [tube([(-6.9, 4.4, s * .9), (-8.2, 4.1, s * .6), (-8.4, 4.05, 0)], .24, 'tinx', 6) for s in (-1, 1)]
    f = Field((-9.6, 9.6), (-.1, 4.4), (-9.6, 9.6), .22); r = np.hypot(f.X * .98 + .4, f.Z); d = (f.Y - (3.5 * np.exp(-(r / 5.6) ** 2) + .42 * wob(f.X * .5, f.Y * 0, f.Z * .5, 3) - .20)) * .75; d = np.maximum(d, .0 - f.Y)
    h = Field((-5.6, 5.6), (2.5, 4.7), (-5.6, 5.6), .16); q = np.hypot(h.X + .5, h.Z - .3); e = (h.Y - (2.72 + 1.45 * np.exp(-(q / 3.0) ** 2) + .22 * wob(h.X, h.Y * 0, h.Z, 2) - .16)) * .8; e = np.maximum(e, 2.66 - h.Y)
    return out + [lit(solid(f, d, 'snow', 620, sym=False, longest=2.6, hard=70), .5), lit(solid(h, e, 'snow', 420, sym=False, longest=1.6, hard=70), .6)]


def child(girl):      # waiting for Kleeschen, 3.5 high, faces +X, one arm up; coat and hat in the instance's colour
    f = Field((-1.05, 1.05), (.25, 2.35), (-1.1, 1.1), .06); r = np.hypot(f.X * 1.05, f.Z); d = smax(r - np.interp(f.Y, [.5, 1.2, 2.0, 2.3], [.92 if girl else .78, .74, .52, .34]) - (.04 * np.sin(np.arctan2(f.Z, f.X) * 9) if girl else 0) * np.clip(1.3 - f.Y, 0, 1), np.maximum(.55 - f.Y, f.Y - 2.2), .16)
    out = [solid(f, d, 'wool', 260, sym=False, longest=.9, hard=60).tint(lambda x, y, z: grey(.80 + .24 * step(.6, 2.0, y)))]
    out += [col(tube([(0, .75, s * .28), (.02, .12, s * .30)], [.24, .20], 'dark', 7), (.16, .18, .30)) for s in (-1, 1)] + [col(ball((.12, .14, s * .31), .24, 'bootx', 8, 5, (1.35, .75, .85)), (.35, .20, .12)) for s in (-1, 1)]
    out += [tube([(0, 1.95, -.42), (.18, 1.45, -.74), (.42, 1.15, -.62)], [.20, .19, .16], 'wool', 7), col(ball((.48, 1.08, -.58), .17, 'fluff', 7, 5), (.95, .92, .85)), tube([(0, 1.95, .42), (.12, 2.45, .80), (.18, 3.05, .92)], [.20, .18, .15], 'wool', 7), col(ball((.19, 3.18, .94), .17, 'fluff', 7, 5), (.95, .92, .85))]
    out += [lit(ball((.04, 2.68, 0), .54, 'skinx', 14, 9), .5), ball((.60, 2.62, 0), .075, 'skinx', 6, 4)] + [ball((.52, 2.76, s * .18), .065, 'inkeye', 6, 4) for s in (-1, 1)] + [col(ball((.47, 2.58, s * .30), .10, 'skinx', 6, 4, (.5, .8, 1)), (.95, .52, .42)) for s in (-1, 1)] + [tube([(.50, 2.48, -.14), (.54, 2.43, 0), (.50, 2.48, .14)], .03, 'cope', 4)]
    out += [lathe([(2.80, .575), (3.02, .60), (3.25, .46), (3.38, .20), (3.41, 0)], 'wool', 14, 'y', (.0, 0, 0), angle=60).tint(lambda x, y, z: grey(.92 + .10 * np.sin(np.arctan2(z, x) * 14))), lit(lathe([(2.72, .585), (2.78, .67), (2.94, .67), (3.00, .59)], 'fluff', 14, 'y', angle=70), .7), lit(ball((0, 3.52, 0), .22, 'fluff', 8, 6), .8)]
    out += [col(tube([(.44 * cos(t), 2.18 + .04 * sin(2 * t), .44 * sin(t)) for t in np.linspace(0, TAU, 13)[:-1]], .15, 'fluff', 6, True), (.93, .80, .35) if girl else (.95, .94, .90)), col(rbox((.62, 1.80, .16), (.10, .72, .22), .04, 'fluff', M=rot('z', .12)), (.93, .80, .35) if girl else (.95, .94, .90))]
    if girl: out += [col(tube([(-.10, 2.75, s * .52), (-.05, 2.4, s * .66), (-.02, 2.05, s * .64)], [.13, .13, .07], 'beardx', 6), (.62, .40, .16)) for s in (-1, 1)]
    return out


def banner():      # "Wëllkomm Kleeschen!" on a cloth between two poles 18 apart, faces +Z
    X = np.linspace(-8.9, 8.9, 25); Y = np.linspace(0, 1, 5); g = lambda x, v: (x, 6.35 - .50 * (1 - (x / 8.9) ** 2) - v * (2.7 + .12 * math.sin(x * 2)), .28 * math.sin(x * .9) * v + .10 * math.sin(x * 2.3 + 1))
    P = [[g(x, v) for x in X] for v in Y]; c = grid_part(P, 'cloths', 70, True); ed = lambda x, y, z: np.zeros(len(x)); out = [lit(c, .8)]
    for v in (.02, .98): out.append(lit(col(tube([np.array(g(x, v)) + [0, 0, .03] for x in X], .10, 'cope', 5), RED), .8))
    t = text('Wëllkomm Kleeschen!', 2.0, 'cope', (.72, .06, .13), 15.8, 0.); V = t.V.copy(); xs, ys = V[:, 0], V[:, 1]; v = (1.40 - ys * 1.0) / 2.76
    t.V = np.stack([xs, 6.35 - .50 * (1 - (xs / 8.9) ** 2) - v * (2.7 + .12 * np.sin(xs * 2)), .28 * np.sin(xs * .9) * v + .10 * np.sin(xs * 2.3 + 1) + .07], 1); out.append(t)
    for s in (-1, 1): out += [lathe([(0, .19), (6.9, .15), (7.0, .24), (7.25, .27), (7.45, .16), (7.5, 0)], 'woodh', 9, 'y', (s * 9.05, 0, 0)).tint(lambda x, y, z: np.where((y > 6.95)[:, None], np.array([(.92, .70, .27)]), np.array([(.62, .42, .24)]))), lit(tube([(s * 9.05 + .18 * cos(a), 6.3, .18 * sin(a)) for a in np.linspace(0, TAU, 8)[:-1]], .05, 'rope', 4, True), .7), lit(ball((s * 9.05, 0, 0), .9, 'snow', 10, 4, (1.1, .45, 1), 0), .7)]
    return out


def bag_():      # Kleeschen's sack for the boat, 2.7 high, presents peeping out
    f = Field((-1.35, 1.35), (-.05, 2.6), (-1.35, 1.35), .07); r = np.hypot(f.X, f.Z * 1.05); a = np.arctan2(f.Z, f.X); d = smax(r - np.interp(f.Y, [0, .4, 1.1, 1.8, 2.2, 2.5], [.90, 1.12, 1.10, .80, .72, .92]) - .035 * np.sin(a * 8 + f.Y) * np.clip(f.Y - .9, 0, 1), np.maximum(-f.Y, f.Y - 2.45), .15); d = smax(d, -smax(r - .66, 1.9 - f.Y, .1), .08)
    return [solid(f, d, 'jute', 420, sym=False, longest=1, hard=60), lit(col(tube([(.80 * cos(t), 1.93, .78 * sin(t)) for t in np.linspace(0, TAU, 15)[:-1]], .09, 'cope', 5, True), RED), .6)] + present_((.02, 2.0, .16), (.62, .75, .6), (.15, .42, .70), WHITE) + present_((-.28, 2.1, -.32), (.5, .55, .5), (.12, .48, .26), (.93, .70, .25)) + [col(ball((.34, 2.42, -.34), .22, 'peel', 9, 6), (.95, .50, .08))]


def gluhwein():      # the Christmas market's mug of mulled wine: orange slice, cinnamon stick, star anise; handle towards +X
    out = [p.moved(rot('y', PI)) for p in gingerbread.mug()] + [lit(lathe([(8.55, 4.24), (8.62, 4.0), (8.60, 0)], 'wine', 30, 'y'), .7)]; M = rot('x', .16) @ rot('z', .10)
    sl = [lathe([(-.25, 0), (-.25, 2.25), (-.18, 2.42), (.18, 2.42), (.25, 2.25)], 'peel', 26, 'y', angle=40), lit(lathe([(.25, 2.27), (.27, 2.05), (.27, 0)], 'pith', 26, 'y'), .8)]
    for k in range(9): a = k * TAU / 9 + .35; sl.append(lit(tube([(q * cos(a), h, q * sin(a)) for q, h in ((.38, .24), (1.0, .26), (1.78, .24))], [.08, .28, .46], 'flesh', 7), .9))
    out += [p.moved(M, (-1.3, 8.72, .9)) for p in sl]
    for s in (-1, 1): out.append(tube([(1.0 + 0 * s, 7.0, -.9 + s * .30), (3.6, 12.2, -1.9 + s * .30)], .34, 'cinna', 9))
    an = (1.3, 8.72, 1.9); out += [col(ball((an[0] + .42 * cos(k * PI / 4), an[1], an[2] + .42 * sin(k * PI / 4)), 1, 'cinna', 6, 4, (.36, .10, .13)).moved(rot('y', 0)), (.36, .17, .08)) if k % 4 == 0 else col(tube([an, (an[0] + .75 * cos(k * PI / 4), an[1] + .02, an[2] + .75 * sin(k * PI / 4))], [.15, .06], 'cinna', 5), (.36, .17, .08)) for k in range(8)]
    return out


def holder():      # brass chamber candlestick, 1 high under the candle, ring at +X
    return [lathe([(0, 0), (0, 3.3), (.12, 3.55), (.55, 3.75), (.62, 3.62), (.32, 3.2), (.24, 2.0), (.40, 1.75), (1.0, 1.62), (1.25, 1.72), (1.28, 1.55), (1.0, 1.42), (1.0, 0)], 'brassx', 32, 'y', angle=36), tube([(3.55, .5, 0), (4.3, 1.0, 0), (5.1, .95, 0), (5.35, .45, 0), (4.8, .15, 0), (4.0, .22, 0)], .20, 'brassx', 7, True)]


def lightpole():      # thin iron pole with a hook for a string of lights, 7.4 high
    return [lathe([(0, .55), (.12, .55), (.30, .30), (.8, .22), (1.0, .17), (7.0, .11), (7.15, .19), (7.35, .15), (7.45, 0)], 'ironx', 9, 'y', angle=40), lit(ball((0, 0, 0), .8, 'snow', 9, 4, (1, .35, 1), 0), .7)]


def hat():      # party hat, 8.4 high, radius 3, in the instance's colour with gold dots and tinsel
    out = [lathe([(.1, 2.7), (.05, 3.02), (.20, 3.0), (2.0, 2.27), (3.8, 1.55), (5.6, .85), (7.5, .12), (7.6, 0)], 'hatp', 30, 'y', angle=50)]; lit(out[0], .7)
    for h, n in ((1.2, 9), (2.5, 7), (3.8, 5), (5.0, 3)):
        for k in range(n): a = (k + .5 * (n % 4 == 1)) * TAU / n; r = 3.0 * (1 - h / 7.6) + .06; out.append(lit(disc(.40 - .03 * h, .06, 'dotw', 10, 'x').moved(rot('y', -a) @ rot('z', math.atan2(3.0, 7.5)), (r * cos(a), h, r * sin(a))), .8))
    q = lathe([(7.2, .3), (7.5, .5), (7.9, .3)], 'gilt', 7, 'y'); P = np.array([(0, 7.4, 0)] * 90, float); N = RNG.normal(size=(90, 3)); N /= np.linalg.norm(N, axis=1)[:, None]; N[:, 1] = np.abs(N[:, 1]) * .8 + .1
    pm = [col(tube([P[k], P[k] + N[k] * 1.15], [.07, .03], 'goldp', 3, caps=False), GOLD if k % 3 else WHITE) for k in range(0, 90, 2)]; ring = np.linspace(0, TAU, 57)[:-1]
    return out + [lit(p, .8) for p in pm] + [lit(tube([(3.02 * cos(t), .22 + .16 * (k % 2), 3.02 * sin(t)) for k, t in enumerate(ring)], .17, 'goldp', 4, True), .7)]


def streamer(k):      # curled paper streamer lying on the table, about 14 long, in the instance's colour; two-sided material
    n = 100; t = np.linspace(0, 1, n); a = t * TAU * (5.5, 4)[k]; R = np.interp(t, [0, .5, 1], [(1.0, 1.35)[k], (1.25, .95)[k], .8]); x = (t - .5) * (13, 11)[k]; z = np.cos(a) * R + (1.4 * np.sin(t * 4), 1.6 * np.sin(t * 5 + 1))[k]; y = .06 + R * (1 + np.sin(a)) * .85
    A = np.stack([x, y, z], 1); T_ = np.gradient(A, axis=0); T_ /= np.linalg.norm(T_, axis=1)[:, None]; w = np.array([.98, 0, .2]); w = w - (T_ @ w)[:, None] * T_; w /= np.linalg.norm(w, axis=1)[:, None]
    return [lit(grid_part([list(A - w * .42), list(A + w * .42)], 'paperc', 80), .8)]


def sledge():      # wooden toboggan along X, 11 long, snow on its runners
    out = [rbox((0, 1.75, z), (8.6, .22, .62), .08, 'woodh') for z in (-1.15, -.38, .38, 1.15)] + [rbox((x, 1.52, 0), (.6, .26, 3.0), .08, 'woodh') for x in (-3.2, 0, 3.0)]
    for s in (-1, 1): out += [tube([(-5.2, .18, s * 1.35), (3.6, .16, s * 1.35), (4.9, .5, s * 1.35), (5.7, 1.4, s * 1.33), (5.5, 2.1, s * 1.3), (4.6, 2.0, s * 1.25)], .17, 'cope', 7)] + [tube([(x, .2, s * 1.35), (x, 1.5, s * 1.25)], .15, 'woodh', 6) for x in (-3.2, 0, 3.0)]
    return out + [lit(tube([(5.6, 1.9, -1.3), (6.5, 1.2, -.7), (7.6, .16, 0), (6.6, 1.0, .8), (5.6, 1.9, 1.3)], .07, 'rope', 5), .6), lit(ball((-1.2, 1.85, .2), 1, 'snow', 12, 4, (2.6, .35, 1.2), 0), .7)]


PROPS = dict(sieve=sieve, child1=lambda: child(False), child2=lambda: child(True), banner=banner, sackful=bag_, gluhwein=gluhwein, plate=slippers.PROPS['plate'], holder=holder, lightpole=lightpole, hat=hat, streamer1=lambda: streamer(0), streamer2=lambda: streamer(1), sledge=sledge)
