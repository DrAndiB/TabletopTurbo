"""Build the sounds of driving through liquids: audio/fx/liquid-<name>.mp3, one small mono sprite per liquid.

usage: python -E liquids.py GAME_DIR [name,name]     prints the numbers for LIQUIDS in js/samples.js
A sprite holds takes for going `in` and `out`, and what is heard while rolling: `roll` (short smacks, played one by one as the car
moves) or a `loop` (steady spray, stored twice so that the loop points need not be exact).
A take is a list of layers:
  hit(source, start, length, level in dB, delay in ms, rate)              cut from a recording at the start of a sound; rate 0.7: slower and deeper
  wash(source, start, length, level, delay, rate, attack ms, decay ms)    a steady stretch of a recording given a new rise and fall
like(name, rate, ...) makes a relative of a liquid: the same takes at another pitch and length, with single parts replaced.
Look for sounds with hit_scan.py. Sources are raw/liquid/<id>.mp3.
"""
import os, sys, numpy as np
from scipy.signal import butter, sosfiltfilt
from hits import raw, hp, lp, loud, even, mp3, SR
L = 'liquid/'
SPLAT1, SPLAT2, SYRUP, GEL, SQUISH, SLIME, SLIME2 = L + '495118', L + '495117', L + '320041', L + '593990', L + '575333', L + '848946', L + '433840'
POPS, HONEY, STICKY, MUD, SWAB = L + '325582', L + '764992', L + '832473', L + '207142', L + '521948'
SPLASH, CAR, PUDDLE, STEP, STREAM, DROPS, DRIPS, ROAD, PLASH = L + '390391', L + '563021', L + '841834', L + '249930', L + '637948', L + '543649', L + '155457', L + '613963', L + '398039'
SQUELCH, MUCK, MIRE, GOO, JELLO, SLAP = L + '802616', L + '676372', L + '543775', L + '221089', L + '559768', L + '794272'  # heavy
TACK, LOTION, RUB, SHAVE, CREAM = L + '431541', L + '528529', L + '640598', L + '352359', L + '197761'  # tacky, greasy
FOAM, FIZZ, BUBBLES = L + '541224', L + '382634', L + '683100'
SHALLOW, SPLASHES, DIVE, WADE = L + '861369', L + '207371', L + '398032', L + '531566'  # water
def hit(src, t, d, db=0, ms=0, rate=1): return ('hit', src, t, d, db, ms, rate)
def wash(src, t, d, db=0, ms=0, rate=1, att=8, dec=120): return ('wash', src, t, d, db, ms, rate, att, dec)

# hp / lp: filters in Hz (a phone plays nothing much below 300); soften: dB by which sharp ticks are rounded off
SETS = {
    # thick and wet: a slap into it with a gel squelch right behind; smacks of single tyres; a pop as they pull free
    'jam': dict(hp=220, lp=7000,
        **{'in': dict(soften=3, takes=[
            [hit(SYRUP, 20.07, .30), hit(GEL, 6.63, .16, -3, 45, .85), hit(SQUISH, 5.60, .10, -8, 190, .8)],
            [hit(SYRUP, 33.98, .28), hit(GEL, 8.85, .17, -3, 35, .8), hit(HONEY, 6.23, .12, -7, 200, .9)],
            [hit(SPLAT1, .07, .26), hit(GEL, 24.86, .15, -2, 50, .8), hit(SQUISH, 3.66, .17, -7, 130, .75)]]),
           'roll': dict(soften=4, takes=[
            [hit(HONEY, 25.73, .10), hit(STICKY, 29.16, .09, -4, 18)], [hit(MUD, 2.70, .11), hit(HONEY, 9.78, .07, -5, 30)],
            [hit(STICKY, 11.41, .12), hit(HONEY, 22.21, .07, -3, 8)], [hit(SYRUP, 14.73, .09), hit(GEL, 27.69, .10, -5, 30, .9)],
            [hit(MUD, 7.73, .08), hit(STICKY, 45.90, .10, -2, 20)], [hit(HONEY, 11.36, .08), hit(GEL, 14.99, .10, -4, 24, .85)],
            [hit(SYRUP, 11.80, .09), hit(STICKY, 29.43, .09, -3, 22)], [hit(SWAB, .41, .10, 0, 0, .8), hit(HONEY, 8.05, .06, -4, 12)]]),
           'out': dict(soften=3, takes=[
            [hit(STICKY, 29.05, .10, -7), hit(POPS, 1.82, .09, 0, 70), hit(HONEY, 25.73, .09, -9, 180)],
            [hit(STICKY, 11.33, .10, -7), hit(POPS, .25, .09, 0, 62, 1.1), hit(MUD, 5.57, .08, -9, 165)],
            [hit(GEL, 24.86, .09, -8, 0, .9), hit(POPS, 3.55, .09, 0, 75, .93), hit(HONEY, 14.64, .06, -8, 190)]])}),
    # the same, slower, deeper and stretchier, and less of it: slowed-down recordings, no top end
    'honey': dict(hp=170, lp=2600,
        **{'in': dict(soften=3, takes=[
            [hit(SYRUP, 12.70, .30, 0, 0, .62), hit(SQUISH, 25.14, .24, -4, 90, .5)],
            [hit(SYRUP, 7.42, .30, 0, 0, .66), hit(SQUISH, 4.68, .20, -4, 80, .45)],
            [hit(SPLAT2, .03, .26, 0, 0, .6), hit(SLIME, 9.08, .24, -4, 100, .5)]]),
           'roll': dict(soften=4, takes=[
            [hit(SQUISH, 23.59, .20, 0, 0, .5)], [hit(GEL, 8.85, .14, 0, 0, .42)], [hit(SLIME, 14.62, .20, 0, 0, .5)],
            [hit(SQUISH, 2.42, .19, 0, 0, .45)], [hit(SLIME2, .14, .18, 0, 0, .48)]]),
           'out': dict(soften=3, takes=[
            [hit(SLIME, 9.08, .20, -6, 0, .6), hit(POPS, 7.71, .10, 0, 230, .62), hit(HONEY, 9.78, .08, -8, 400, .6)],
            [hit(SQUISH, 21.24, .13, -6, 0, .5), hit(POPS, 9.25, .10, 0, 200, .66), hit(HONEY, 19.48, .08, -8, 380, .62)],
            [hit(SLIME, 12.36, .22, -6, 0, .65), hit(POPS, 11.00, .10, 0, 240, .58)]])}),
    # thin and light: small splashes, a soft spray, drips
    'milk': dict(hp=350, lp=6500,
        **{'in': dict(soften=2, takes=[[hit(SPLASH, 8.24, .42), hit(PLASH, .10, .22, -8, 60)], [hit(SPLASH, 15.60, .38), hit(PUDDLE, .0, .10, -4, 0, .8)], [hit(SPLASH, 2.62, .36), hit(PLASH, .13, .24, -3)]]),
           'out': dict(soften=5, takes=[
            [hit(DRIPS, 9.58, .09), hit(DROPS, 6.11, .08, -2, 120), hit(DRIPS, 18.83, .09, -5, 290)],
            [hit(DROPS, 6.85, .10), hit(DRIPS, 28.35, .09, -1, 95), hit(DROPS, 2.34, .08, -6, 250)],
            [hit(DRIPS, 35.66, .10), hit(DRIPS, 2.12, .08, -3, 150), hit(DROPS, 6.11, .08, -6, 240, 1.15)]])},
        loop=dict(base=(STREAM, 1.65, 1.2), over=(CAR, 1.0, -4), xf=.15, hp=750, lp=7500), pad='odd'),
    # a shallow puddle on asphalt: over in a moment, so a quick, bright burst; then the wet tyres hiss for a moment on the road
    'water': dict(hp=700, lp=13000,
        **{'in': dict(soften=3, takes=[
            [wash(CAR, .80, .42, 0, 0, 1.1, 5, 75), hit(STEP, 2.49, .10, -3), hit(PUDDLE, 0, .16, -3, 25, 1.1)],
            [wash(CAR, 1.15, .42, 0, 0, 1.15, 9, 85), hit(STEP, 1.79, .10, -2), hit(SPLASH, 8.24, .25, -5, 20, 1.25)],
            [wash(CAR, 1.55, .42, 0, 0, 1.05, 4, 70), hit(PUDDLE, 0, .14, -1, 0, 1.2), hit(STEP, 2.13, .12, -4, 45)]]),
           'out': dict(soften=1, takes=[
            [wash(CAR, 1.9, .60, 0, 0, 1.1, 25, 150), hit(DROPS, 5.56, .07, -12, 190)],
            [wash(ROAD, 13.1, .60, 0, 0, 1.35, 25, 140), wash(CAR, 2.2, .55, -2, 0, 1.2, 25, 160)]])},
        loop=dict(base=(CAR, .75, 1.3), over=(ROAD, 13.0, -9), xf=.15, hp=1100, lp=13000), pad='odd'),
}

def like(name, rate=1, **over):
    S = {**SETS[name]}
    for p in ('in', 'roll', 'out'):
        if p in S: S[p] = {**S[p], 'takes': [[l[:6] + (l[6] * rate,) + l[7:] for l in tk] for tk in S[p]['takes']]}
    for k, v in over.items():
        k = 'in' if k == 'in_' else k
        if v is None: S.pop(k)
        else: S[k] = {**S[k], **v} if k in ('in', 'roll', 'out') and k in S else v
    return S
def plus(takes, *extra):
    """one more layer for each take"""
    return [tk + [extra[i % len(extra)]] for i, tk in enumerate(takes)]

# ---- heavy and squelching ----
# mud: a wet step into it with a long squelch; heavy smacks; a rising suck as the tyres come free
SETS['mud'] = dict(hp=190, lp=6000, **{
    'in': dict(soften=3, takes=[
        [hit(MUCK, 8.82, .14, 0, 0, .8), hit(SQUELCH, 7.29, .20, 0, 20, .85)],
        [hit(MIRE, 24.27, .13, 0, 0, .85), hit(SQUELCH, 20.80, .24, 0, 10, .9)],
        [hit(MUCK, 14.03, .13, 0, 0, .8), hit(SQUELCH, 22.34, .26, 0, 20, .95)]]),
    'roll': dict(soften=4, takes=[
        [hit(MUCK, 4.08, .09), hit(SQUELCH, 41.86, .10, -4, 15)], [hit(MUCK, 4.34, .10), hit(MUD, 2.70, .10, -3, 25)], [hit(MIRE, 10.69, .13)],
        [hit(MUCK, 6.64, .10), hit(SQUELCH, 20.86, .11, -4, 10)], [hit(MIRE, 49.88, .12), hit(MUCK, 12.92, .08, -3, 30)], [hit(MUCK, 5.85, .10), hit(MUD, 7.73, .08, -3, 20)],
        [hit(MUCK, 12.23, .11), hit(SQUELCH, 7.33, .10, -5, 20)], [hit(MIRE, 21.75, .09), hit(MUD, 5.57, .09, -2, 25)]]),
    'out': dict(soften=3, takes=[
        [hit(SQUELCH, 20.02, .20, 0, 0, 1.05), hit(POPS, 1.82, .09, -4, 165, .75)],
        [hit(SQUELCH, 31.72, .22, 0, 0, 1.0), hit(MUCK, 12.92, .08, -5, 190)],
        [hit(SQUELCH, 28.45, .20, 0, 0, .95), hit(POPS, 3.55, .09, -4, 170, .7)]])})
# cocoa: the same, warmer and runnier, with some splash
SETS['cocoa'] = like('mud', 1.12, hp=230, lp=5000, in_=dict(takes=[
        [hit(SPLASH, 8.24, .34, 0, 0, .75), hit(SQUELCH, 20.80, .22, -2, 25, 1.05)],
        [hit(SPLASH, 15.60, .32, 0, 0, .75), hit(SQUELCH, 7.29, .20, -2, 25, 1.0)],
        [hit(SPLASH, 2.62, .32, 0, 0, .8), hit(SQUELCH, 22.34, .24, -2, 20, 1.1)]]))
# slime: stretchy, full of blobs that bounce
SETS['slime'] = dict(hp=240, lp=8000, **{
    'in': dict(soften=3, takes=[
        [hit(SLAP, 2.72, .06, -4, 0, .7), hit(SQUELCH, 43.72, .30, 0, 10, 1.0), hit(JELLO, 16.17, .08, -4, 150, .8)],
        [hit(SLAP, 1.70, .06, -4, 0, .7), hit(SQUELCH, 45.72, .30, 0, 10, .95), hit(JELLO, 29.74, .08, -4, 170, .85)],
        [hit(SLAP, 6.08, .06, -4, 0, .7), hit(SQUELCH, 28.40, .28, 0, 10, 1.05), hit(JELLO, 29.62, .08, -4, 130, .8)]]),
    'roll': dict(soften=5, takes=[
        [hit(GOO, .42, .13, 0, 0, .9), hit(JELLO, 16.17, .07, -3, 40, 1.0)], [hit(GOO, .74, .14, 0, 0, .9)], [hit(GEL, 27.69, .10), hit(JELLO, 29.74, .07, -2, 35, .9)],
        [hit(GOO, 1.48, .14, 0, 0, .85), hit(JELLO, 42.22, .06, -4, 60)], [hit(SLIME, 14.62, .11, 0, 0, .9), hit(JELLO, 29.62, .07, -3, 45, 1.1)], [hit(GOO, .98, .14, 0, 0, .9)],
        [hit(GEL, 14.99, .10, 0, 0, .85), hit(JELLO, 16.17, .07, -4, 30, 1.2)]]),
    'out': dict(soften=3, takes=[
        [hit(SQUELCH, 20.02, .18, -2, 0, 1.3), hit(JELLO, 16.17, .09, 0, 130, 1.1), hit(JELLO, 29.74, .07, -5, 230, 1.3)],
        [hit(SQUELCH, 31.72, .18, -2, 0, 1.25), hit(JELLO, 29.62, .09, 0, 140, 1.0), hit(JELLO, 16.17, .07, -5, 235, 1.4)],
        [hit(SQUELCH, 28.45, .17, -2, 0, 1.3), hit(JELLO, 29.74, .09, 0, 125, 1.05)]])})
# tar: the deepest and slowest
SETS['tar'] = like('mud', .62, hp=160, lp=3000, out=dict(takes=[
        [hit(SQUELCH, 20.02, .20, 0, 0, .7), hit(POPS, 7.71, .10, -1, 250, .55)], [hit(SQUELCH, 31.72, .20, 0, 0, .66), hit(POPS, 9.25, .10, -1, 260, .58)],
        [hit(SQUELCH, 28.45, .18, 0, 0, .66), hit(POPS, 11.00, .10, -1, 240, .52)]]))
# wasabi: a stiff paste, short and dry
SETS['wasabi'] = like('jam', .84, hp=260, lp=5500, in_=dict(takes=[
        [hit(GEL, 6.63, .16, 0, 0, .7), hit(SQUELCH, 41.80, .16, -1, 20, .9)], [hit(GEL, 8.85, .17, 0, 0, .66), hit(SQUELCH, 40.19, .12, -1, 40, .8)], [hit(GEL, 24.86, .15, 0, 0, .66), hit(SQUELCH, 20.86, .14, -1, 25, .8)]]))
# paint: a fat splat, wet smacks, less squelch than mud
SETS['paint'] = dict(hp=230, lp=6500, **{
    'in': dict(soften=3, takes=[
        [hit(SPLAT1, .07, .26, 0, 0, .9), hit(SPLASH, 8.24, .30, -4, 15, .8)], [hit(SPLAT2, .03, .24, 0, 0, .85), hit(SPLASH, 15.60, .30, -4, 15, .85)],
        [hit(SYRUP, 20.07, .26, 0, 0, .9), hit(SPLASH, 2.62, .30, -3, 10, .8)]]),
    'roll': dict(soften=4, takes=[
        [hit(MUD, 2.70, .10, 0, 0, 1.1), hit(PUDDLE, 0, .09, -5, 15, .9)], [hit(SWAB, .41, .10, 0, 0, .85), hit(MUD, 5.57, .08, -3, 25)], [hit(SYRUP, 14.73, .09), hit(STEP, 2.49, .08, -5, 20, .8)],
        [hit(MUD, 7.73, .09, 0, 0, 1.1), hit(GEL, 14.99, .08, -5, 20)], [hit(SYRUP, 11.80, .09, 0, 0, 1.05), hit(PUDDLE, 0, .08, -6, 25, 1.0)], [hit(MUCK, 4.08, .08, 0, 0, 1.15), hit(STEP, 1.79, .08, -5, 20, .8)]]),
    'out': dict(soften=4, takes=[
        [hit(STICKY, 29.05, .10, -2), hit(DROPS, 6.85, .10, -2, 90, .8), hit(DRIPS, 9.58, .09, -5, 210, .8)], [hit(STICKY, 11.33, .10, -2), hit(DRIPS, 28.35, .10, -2, 85, .8), hit(DROPS, 2.34, .08, -5, 200, .85)],
        [hit(GEL, 24.86, .09, -3, 0, .9), hit(DROPS, 6.11, .09, -2, 95, .8), hit(DRIPS, 35.66, .09, -5, 220, .8)]])})
# ---- tacky, pulling at the tyres ----
# syrup: honey, a little thinner. glue: dry sticky pulls. cola: a thin splash with fizz, then only tacky tyres
SETS['syrup'] = like('honey', 1.22, hp=200, lp=3600)
SETS['glue'] = dict(hp=230, lp=5000, **{
    'in': dict(soften=3, takes=[
        [hit(SYRUP, 12.70, .28, 0, 0, .75), hit(TACK, 3.10, .16, -2, 60, .8)], [hit(SYRUP, 7.42, .28, 0, 0, .8), hit(TACK, 1.76, .14, -2, 70, .8)], [hit(SPLAT2, .03, .24, 0, 0, .7), hit(TACK, 10.58, .16, -2, 60, .85)]]),
    'roll': dict(soften=5, takes=[
        [hit(TACK, 1.76, .11), hit(STICKY, 29.16, .09, -3, 60, .8)], [hit(TACK, 3.80, .10), hit(STICKY, 45.90, .10, -3, 55, .8)], [hit(TACK, 7.72, .12), hit(HONEY, 9.78, .07, -4, 80, .7)],
        [hit(TACK, 10.59, .12), hit(STICKY, 11.41, .10, -3, 60, .8)], [hit(TACK, 3.12, .12), hit(HONEY, 22.21, .07, -4, 75, .7)]]),
    'out': dict(soften=3, takes=[
        [hit(STICKY, 29.05, .13, -3, 0, .8), hit(STICKY, 45.90, .10, -3, 110, .9), hit(POPS, 1.82, .09, 0, 215, .85)], [hit(STICKY, 11.33, .13, -3, 0, .8), hit(TACK, 3.80, .09, -3, 105), hit(POPS, .25, .09, 0, 205, .9)],
        [hit(TACK, 1.76, .10, -3, 0, .9), hit(STICKY, 29.43, .10, -3, 100, .85), hit(POPS, 3.55, .09, 0, 200, .8)]])})
SETS['cola'] = dict(hp=330, lp=8500, **{
    'in': dict(soften=2, takes=[
        [hit(SPLASH, 8.24, .32), wash(FIZZ, 1.5, .55, -5, 20, 1.0, 20, 190)], [hit(SPLASH, 15.60, .30), wash(FIZZ, 2.4, .55, -5, 15, 1.05, 20, 180)], [hit(SPLASH, 2.62, .30), wash(FIZZ, 3.6, .55, -5, 20, .95, 20, 200)]]),
    'roll': dict(soften=5, takes=[
        [hit(TACK, 1.76, .10, 0, 0, 1.15), hit(STICKY, 29.16, .08, -3, 40)], [hit(STICKY, 11.41, .10), hit(HONEY, 22.21, .06, -4, 40)], [hit(TACK, 3.80, .09, 0, 0, 1.15), hit(STICKY, 45.90, .09, -3, 35)],
        [hit(STICKY, 29.43, .09), hit(HONEY, 8.05, .06, -4, 45)], [hit(TACK, 7.72, .10, 0, 0, 1.2), hit(STICKY, 29.05, .08, -4, 45)]]),
    'out': dict(soften=4, takes=[
        [hit(STICKY, 29.05, .10), hit(DRIPS, 9.58, .09, -3, 100), wash(FIZZ, 1.8, .45, -8, 0, 1.05, 30, 170)], [hit(STICKY, 11.33, .10), hit(DROPS, 6.85, .09, -3, 95), wash(FIZZ, 2.8, .45, -8, 0, 1.0, 30, 170)],
        [hit(TACK, 3.80, .09), hit(DRIPS, 35.66, .09, -3, 110), wash(FIZZ, 4.0, .45, -8, 0, 1.1, 30, 170)]])})
# ---- greasy: a soft smear, hardly a splash ----
SETS['oil'] = dict(hp=320, lp=9000, **{
    'in': dict(soften=3, takes=[
        [wash(RUB, 2.50, .40, 0, 0, .85, 14, 110), hit(LOTION, 5.82, .22, 0, 5, .9), hit(DROPS, 6.85, .10, -8, 60, .6)], [wash(RUB, 27.70, .40, 0, 0, .9, 14, 120), hit(LOTION, 7.02, .20, 0, 0, .85), hit(DRIPS, 28.35, .10, -8, 70, .6)],
        [wash(RUB, 19.60, .40, 0, 0, .85, 12, 110), hit(LOTION, 7.02, .18, 0, 0, 1.0), hit(CREAM, 6.18, .10, -4, 0, .8)]]),
    'out': dict(soften=3, takes=[
        [wash(RUB, 1.40, .34, 0, 0, 1.1, 30, 90), wash(CAR, 1.9, .34, -5, 0, .9, 30, 90), hit(DROPS, 6.11, .09, -5, 150, .65)], [wash(RUB, 28.30, .34, 0, 0, 1.15, 30, 95), wash(CAR, 1.2, .34, -5, 0, .9, 30, 90), hit(DRIPS, 9.58, .09, -5, 160, .65)], [wash(RUB, 18.70, .30, 0, 0, 1.1, 28, 90), wash(CAR, 1.55, .30, -5, 0, .9, 30, 90), hit(DROPS, 6.85, .09, -5, 145, .65)]])},
    loop=dict(base=(RUB, 27.6, 1.35), over=(CAR, 1.0, -5), xf=.15, hp=400, lp=9000))
SETS['butter'] = like('oil', .82, hp=280, lp=3000, loop=dict(base=(RUB, 27.6, 1.35), over=(SHAVE, 12.0, -6), xf=.15, hp=320, lp=2800))
SETS['wax'] = like('oil', 1.25, hp=420, lp=5200, loop=dict(base=(RUB, 27.6, 1.35), over=(SHAVE, 12.0, -2), xf=.15, hp=500, lp=5000))
# ---- thin splash ----
SETS['wine'] = dict(hp=380, lp=8000, **{
    'in': dict(soften=2, takes=[
        [hit(SPLASHES, 19.70, .34), hit(SPLASH, 8.24, .34, -3, 10)], [hit(SPLASHES, 14.82, .34), hit(SHALLOW, .96, .18, -4, 45)], [hit(SPLASHES, 1.21, .22), hit(SPLASH, 15.60, .34, -2, 5)]]),
    'out': dict(soften=5, takes=[
        [hit(DRIPS, 9.58, .09, 0, 0, 1.1), hit(DROPS, 2.34, .08, -2, 105), hit(DRIPS, 2.12, .08, -5, 240)], [hit(DROPS, 6.11, .09, 0, 0, 1.1), hit(DRIPS, 18.83, .09, -2, 90), hit(DROPS, 6.85, .08, -6, 230)],
        [hit(DRIPS, 28.35, .09, 0, 0, 1.1), hit(DRIPS, 35.66, .08, -3, 130), hit(DROPS, 2.34, .08, -6, 260, 1.1)]])},
    loop=dict(base=(STREAM, 1.65, 1.2), over=(CAR, 1.0, -2), xf=.15, hp=850, lp=8500))
SETS['soy'] = like('wine', .92, lp=6500, loop=dict(base=(STREAM, 1.65, 1.2), over=(CAR, 1.0, -5), xf=.15, hp=700, lp=6500))
SETS['ink'] = like('wine', .84, hp=340, lp=5200, loop=dict(base=(STREAM, 1.65, 1.2), over=(CAR, 1.0, -7), xf=.15, hp=600, lp=5200))
SETS['cocktail'] = like('wine', 1.12, lp=9500, in_=dict(takes=plus(SETS['wine']['in']['takes'], wash(FIZZ, 1.5, .45, -9, 30, 1.1, 20, 150), wash(FIZZ, 2.6, .45, -9, 30, 1.1, 20, 150))))
SETS['coolant'] = like('wine', .88, hp=420, lp=6800, out=dict(takes=plus(SETS['oil']['out']['takes'], hit(DRIPS, 28.35, .09, 0, 60, .9), hit(DROPS, 2.34, .08, 0, 70, .9))))
# coffee: sticky on one table, slippery on the other: a splash, a soft spray, and light wet smacks on top of it
SETS['coffee'] = like('wine', .95, hp=330, lp=7000, roll=dict(soften=5, takes=[
        [hit(STEP, 2.49, .09, 0, 0, .8), hit(STICKY, 29.16, .08, -4, 25)], [hit(PUDDLE, 0, .10, 0, 0, .8), hit(STICKY, 45.90, .08, -4, 30)], [hit(STEP, 1.79, .09, 0, 0, .8), hit(HONEY, 22.21, .06, -5, 30)],
        [hit(MUD, 2.70, .09, 0, 0, 1.25), hit(STEP, 2.13, .08, -3, 15, .85)], [hit(STEP, 2.13, .09, 0, 0, .75), hit(STICKY, 11.41, .08, -4, 25)]]))
# thicker than wine
SETS['fakeblood'] = like('wine', .85, hp=300, lp=5500, in_=dict(takes=[
        [hit(SPLASH, 8.24, .32, 0, 0, .8), hit(SPLAT1, .07, .22, -1, 0, 1.0)], [hit(SPLASH, 15.60, .32, 0, 0, .8), hit(SPLAT2, .03, .22, -1, 0, 1.05)], [hit(SPLASHES, 19.70, .30, 0, 0, .8), hit(SYRUP, 33.98, .22, -1, 0, 1.0)]]),
    loop=dict(base=(STREAM, 1.65, 1.2), over=(ROAD, 13.0, -8), xf=.15, hp=500, lp=5000))
# with something going on in them: acid hisses, vinegar foams up, the potion bubbles
SETS['acid'] = like('wine', .9, lp=11000, in_=dict(takes=plus(SETS['wine']['in']['takes'], wash(FIZZ, 1.5, .70, -1, 15, .85, 15, 260), wash(FIZZ, 2.4, .70, -1, 15, .8, 15, 260), wash(FIZZ, 3.4, .70, -1, 15, .9, 15, 260))),
    out=dict(takes=[[hit(DROPS, 6.11, .09), wash(FIZZ, 1.7, .55, 0, 0, .85, 25, 210)], [hit(DRIPS, 9.58, .09), wash(FIZZ, 2.9, .55, 0, 0, .8, 25, 210)], [hit(DRIPS, 28.35, .09), wash(FIZZ, 3.8, .55, 0, 0, .9, 25, 210)]]),
    loop=dict(base=(FIZZ, 1.6, 1.2), over=(STREAM, 1.65, -3), xf=.15, hp=1100, lp=11000))
SETS['vinegar'] = like('wine', 1.0, lp=12000, in_=dict(takes=plus(SETS['wine']['in']['takes'], wash(FIZZ, 1.5, .75, 1, 20, 1.15, 40, 280), wash(FIZZ, 2.4, .75, 1, 20, 1.2, 40, 280), wash(FIZZ, 3.4, .75, 1, 20, 1.1, 40, 280))),
    out=dict(takes=[[wash(FOAM, 24.1, .55, 0, 0, 1.1, 20, 230), wash(FIZZ, 1.7, .50, -2, 0, 1.2, 25, 200)], [wash(FOAM, 20.3, .55, 0, 0, 1.15, 20, 230), wash(FIZZ, 2.9, .50, -2, 0, 1.2, 25, 200)], [wash(FOAM, 29.0, .55, 0, 0, 1.1, 20, 230), wash(FIZZ, 3.8, .50, -2, 0, 1.15, 25, 200)]]),
    loop=dict(base=(FIZZ, 1.6, 1.2), over=(FOAM, 24.0, -2), xf=.15, hp=1300, lp=12000))
SETS['potion'] = like('wine', .9, lp=7000, in_=dict(takes=plus(plus(SETS['wine']['in']['takes'], hit(BUBBLES, .24, .05, -3, 90, .8), hit(BUBBLES, .16, .05, -3, 110, .9), hit(BUBBLES, .05, .06, -3, 100, 1.0)), hit(BUBBLES, .39, .05, -5, 200, 1.1), hit(BUBBLES, .05, .06, -5, 210, 1.2), hit(BUBBLES, .16, .05, -5, 190, .8))),
    roll=dict(soften=4, takes=[[hit(BUBBLES, .05, .06), hit(BUBBLES, .16, .05, -4, 70, 1.2)], [hit(BUBBLES, .24, .05, 0, 0, .8), hit(BUBBLES, .39, .05, -4, 60)], [hit(BUBBLES, .16, .05, 0, 0, 1.1)], [hit(BUBBLES, .39, .05, 0, 0, .75), hit(BUBBLES, .51, .06, -4, 80, 1.1)], [hit(BUBBLES, .51, .06, 0, 0, .9)]]),
    out=dict(takes=[[hit(DRIPS, 9.58, .09), hit(BUBBLES, .05, .06, -1, 90, 1.0), hit(BUBBLES, .24, .05, -4, 190, 1.2)], [hit(DROPS, 6.11, .09), hit(BUBBLES, .16, .05, -1, 80, .9), hit(BUBBLES, .39, .05, -4, 200, 1.1)], [hit(DRIPS, 28.35, .09), hit(BUBBLES, .51, .06, -1, 95, .9), hit(BUBBLES, .16, .05, -4, 180, 1.3)]]))
# ---- foam: hovercraft push through it, so no tyres at all ----
SETS['suds'] = dict(hp=600, lp=11000, **{
    'in': dict(soften=3, takes=[
        [wash(FOAM, 24.10, .55, 0, 0, 1.0, 25, 170), wash(CAR, .80, .40, -5, 0, .7, 20, 90)], [wash(FOAM, 20.30, .55, 0, 0, 1.05, 25, 170), wash(CAR, 1.15, .40, -5, 0, .7, 20, 90)], [wash(FOAM, 29.00, .55, 0, 0, 1.0, 25, 180), wash(CAR, 1.55, .40, -5, 0, .7, 20, 90)]]),
    'out': dict(soften=3, takes=[
        [wash(FOAM, 21.20, .60, 0, 0, 1.1, 30, 220)], [wash(FOAM, 26.40, .60, 0, 0, 1.1, 30, 220)], [wash(FOAM, 24.40, .60, 0, 0, 1.15, 30, 220)]])},
    loop=dict(base=(FOAM, 24.0, 1.5), over=(FIZZ, 1.6, -5), xf=.15, hp=900, lp=11000))
SETS['lather'] = like('suds', .8, hp=450, lp=7500, in_=dict(takes=plus(SETS['suds']['in']['takes'], hit(CREAM, 6.18, .10, -5, 0, .9), hit(CREAM, 6.42, .12, -5, 0, .9))),
    loop=dict(base=(FOAM, 20.2, 1.5), over=(SHAVE, 12.0, -4), xf=.15, hp=650, lp=7500))
# ---- a pond: deeper than the puddles, a real splash and wheels that wade ----
SETS['lake'] = dict(hp=260, lp=9000, **{
    'in': dict(soften=3, takes=[
        [hit(DIVE, .10, .42, 0, 0, .85), hit(WADE, 7.38, .16, -2, 20, .9)], [hit(SPLASHES, 24.80, .42, 0, 0, .8), hit(WADE, 7.38, .16, 0, 0, .8), hit(DIVE, .12, .30, -4, 10, 1.0)], [hit(DIVE, .13, .40, 0, 0, .75), hit(SPLASHES, 19.70, .36, -2, 0, .8)]]),
    'roll': dict(soften=4, takes=[
        [hit(SHALLOW, .96, .18, 0, 0, .8)], [hit(SHALLOW, 1.48, .20, 0, 0, .8)], [hit(SHALLOW, 3.62, .22, 0, 0, .8)], [hit(WADE, 8.04, .16, 0, 0, .85)], [hit(SHALLOW, 4.85, .18, 0, 0, .8)]]),
    'out': dict(soften=3, takes=[
        [wash(CAR, 1.9, .60, 0, 0, .8, 25, 170), hit(DROPS, 5.56, .09, -4, 170, .8), hit(DRIPS, 9.58, .09, -6, 290, .8)], [wash(CAR, 2.2, .60, 0, 0, .8, 25, 170), hit(DRIPS, 28.35, .10, -4, 150, .8), hit(DROPS, 6.85, .09, -6, 280, .8)]])},
    loop=dict(base=(CAR, .75, 1.3), over=(STREAM, 1.65, 0), xf=.15, hp=520, lp=9000))

# level over time. 'odd' is how the approved milk and water were made; it can fall below zero at the ends and blow them up there
def env(y, hz, pad, lo): return np.sqrt(sosfiltfilt(butter(1, hz, fs=SR, output='sos'), y ** 2, padtype=pad).clip(lo))
def layer(l, pad='even'):
    kind, src, t, d, db, ms, rate = l[:7]; x = raw(src); a = max(0, int(t * SR))
    if kind == 'hit':  # from the first moment within 26 dB of the peak near t
        a = max(0, a - int(.012 * SR)); e = np.abs(x[a:a + int(.05 * SR)]); a = max(0, a + int(np.flatnonzero(e > e.max() * .05)[0]) - 40)
    y = x[a:a + int(d * SR)].copy()
    if rate != 1: y = np.interp(np.arange(0, len(y) - 1, rate), np.arange(len(y)), lp(y, min(20000, SR * .45 * min(1, 1 / rate)), 4))
    if kind == 'wash':
        e = env(y, 6, pad, 1e-10); k = np.arange(len(y)) / SR * 1000
        y = y / e * np.minimum(1, k / l[7]) * np.exp(-np.maximum(0, k - l[7]) / l[8]); n = int(len(y) * .3)
    else: y[:60] *= np.linspace(0, 1, 60); n = int(len(y) * .45)
    y[-n:] *= np.cos(np.linspace(0, np.pi / 2, n)) ** 2
    return np.concatenate([np.zeros(int(ms / 1000 * SR)), y * 10 ** ((db - loud(y)) / 20)])
def take(tk, S):
    P = [layer(l, S.get('pad', 'even')) for l in tk]; y = np.zeros(max(map(len, P)))
    for q in P: y[:len(q)] += q
    return lp(hp(y, S['hp']), S['lp'])
def loop(D, pad='even'):
    flat = lambda y: y / env(y, 5, pad, 1e-9) * .1
    (src, a, d), (src2, a2, db) = D['base'], D['over']; n = int(D['xf'] * SR); f = lambda x: lp(hp(x, D['hp'], 4), D['lp'])
    y = flat(f(raw(src))[int(a * SR):int((a + d) * SR)]); z = flat(f(raw(src2))[int(a2 * SR):int(a2 * SR) + len(y)]); y = y[:len(z)]
    y = flat(y + z * 10 ** (db / 20))
    if pad == 'even': y = np.tanh(y / .35) * .35  # (single sharp ticks rounded off, 11 dB over the average)
    m = len(y) - n; w = np.sin(np.linspace(0, np.pi / 2, n)); o = y[:m].copy(); o[:n] = y[:n] * w + y[m:] * w[::-1]
    return o
def sources():
    """raw ids per file, for credits.py"""
    return {f'fx/liquid-{k}.mp3': list(dict.fromkeys([l[1] for p in ('in', 'roll', 'out') if p in S for tk in S[p]['takes'] for l in tk] + ([S['loop']['base'][0], S['loop']['over'][0]] if 'loop' in S else []))) for k, S in SETS.items()}

if __name__ == '__main__':
    game = sys.argv[1]; only = sys.argv[2].split(',') if len(sys.argv) > 2 else list(SETS)
    for k in only:
        S = SETS[k]; T = {}
        # every take of a phase equally loud (loudness while it sounds: energy over its length would favour short ones)
        for p in ('in', 'roll', 'out'):
            if p not in S: continue
            ys = [take(tk, S) for tk in S[p]['takes']]; q = 10 ** (-S[p].get('soften', 0) / 20)
            for i in range(4): ys = [even(y, q if i < 3 else 1) for y in ys]
            m = max(np.abs(y).max() for y in ys); T[p] = [y * .8 / m for y in ys]
        pos = .1; out = [np.zeros(int(.1 * SR))]; print(f"    {k}: {{ src: 'fx/liquid-{k}.mp3',")
        for p, ys in T.items():
            cuts = []
            for y in ys: cuts.append(f'[{pos:.3f}, {len(y) / SR:.3f}]'); g = int(.09 * SR); out += [y, np.zeros(g)]; pos += (len(y) + g) / SR
            print(f"      {p}: [{', '.join(cuts)}],   // loud {loud(ys[0]):.1f}")
        if 'loop' in S:
            o = loop(S['loop'], S.get('pad', 'even')); o *= .5 / np.abs(o).max(); rms = 20 * np.log10(np.sqrt((hp(o, 200) ** 2).mean())); out += [o, o]
            e = np.sqrt((np.tile(o, 2)[:len(o) * 2 // 2400 * 2400].reshape(-1, 2400) ** 2).mean(1)); print(f"      loop: [{pos:.3f}, {len(o) / SR:.4f}],   // rms {rms:.1f} dB, swing {20 * np.log10(e.max() / e.min()):.1f} dB")
        print('    },'); mp3(np.concatenate(out), os.path.join(game, f'audio/fx/liquid-{k}.mp3'), 96)
