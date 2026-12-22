"""Ten-Pin Drift: surf rock in E minor, 4/4, 152 bpm, 40 bars (63.157895 s). Original material; Muse Guitars through our own clean amp and spring reverb.

 1-8   A   the hook: a run up the chord that hangs on the fifth, answered higher
 9-16  B   the open road: long notes over C, D and G
 17-24 A   the hook again, its long notes picked fast (tremolo picking)
 25-32 C   the lane: a low riff rolls, two high stabs knock; the last bar winds up on B
 33-40 A'  the hook and a new ending that leads back round
 final lap: Hammond organ, a second guitar in thirds, tambourine and claps
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tools'))
from band import *
from amp import surf, crunch, bassamp

SC, LP = 'muse:egtr#Electric SC - Clean', 'muse:egtr#Electric LP - Clean'
A = ['Em', 'Em', 'G', 'A', 'Em', 'Em', 'C B7', 'Em']; Bc = ['C', 'D', 'G', 'Em', 'C', 'D', 'B7', 'B7']; C = ['Am', 'Am', 'Em', 'Em', 'Am', 'C', 'B7', 'B7']; Z = ['Em', 'Em', 'G', 'A', 'C', 'B7', 'Em', 'B7']
B = Band('bowling', 152, 40, A + Bc + A + C + Z, target=-15.1, scale={4, 6, 7, 9, 11, 0, 1, 2, 3}, seed=7)

HOOK = ["E4:.5 G4:.5 B4:1 A4:.5 B4:.5 E4:1", "r:.5 G4:.5 A4:.5 B4:.5 D5:1 B4:1", "D5:.5 D5:.5 B4:.5 G4:.5 A4:.5 B4:1.5", "C#5:1 A4:.5 E4:.5 A4:1 r:1",
        "E4:.5 G4:.5 B4:1 A4:.5 B4:.5 E4:1", "r:.5 G4:.5 A4:.5 B4:.5 E5:1 D5:1", "C5:.5 B4:.5 G4:.5 E4:.5 F#4:.5 A4:.5 D#5:1", "E5:.5' r:.5 B4:.5 G4:.5 E4:1.5 r:.5"]
ROAD = ["E5:1.5 D5:.5 C5:1 G4:1", "D5:1.5 C5:.5 A4:1 F#4:1", "B4:1.5 A4:.5 G4:1 B4:1", "G4:.5 A4:.5 B4:.5 G4:.5 E4:1.5 r:.5",
        "E5:1.5 D5:.5 C5:1 E5:1", "F#5:1.5 E5:.5 D5:1 A4:1", "B4:.5 D#5:.5 F#5:1 E5:.5 D#5:.5 B4:1", "A4:.5 B4:.5 D#5:.5 F#5:.5 B4:1 r:1"]
LANE = ["A3:.5 A3:.5 C4:.5 A3:.5 E4:.5 D4:.5 C4:.5 A3:.5", "", "E3:.5 E3:.5 G3:.5 E3:.5 B3:.5 A3:.5 G3:.5 E3:.5", "", "A3:.5 A3:.5 C4:.5 A3:.5 E4:.5 D4:.5 C4:.5 A3:.5", "",
        "B3:.5 D#4:.5 F#4:.5 A4:.5 B4:.5 D#5:.5 F#5:1", " ".join(["B4:.25"] * 16)]
KNOCK = ["", "r:1 C5+E5:.5' r:.5 C5+E5:.5' r:.5 A4+C5:1", "", "r:1 B4+E5:.5' r:.5 B4+E5:.5' r:.5 G4+B4:1", "", "r:1 E5+G5:.5' r:.5 E5+G5:.5' r:.5 C5+E5:1", "", ""]
END = HOOK[:4] + ["G4:.5 C5:.5 E5:1 D5:.5 C5:.5 G4:1", "F#4:.5 A4:.5 B4:.5 D#5:.5 F#5:1 D#5:1", "E5:.5' r:.5 B4:.5 G4:.5 E4:1 r:1", "B4:.5 A4:.5 F#4:.5 D#4:.5 B3:.5 D#4:.5 F#4:.5 A4:.5"]


def picked(bars):
    """notes of a beat or more as quick repeated sixteenths"""
    o = []
    for b in bars:
        t = []
        for x in b.split():
            p, d = x.split(':'); q = float(d.strip("'!")); t += [f'{p}:.25'] * int(q * 4) if p != 'r' and q >= 1 and "'" not in d else [x]
        o.append(' '.join(t))
    return o


lead = B.part('lead', SC, -18, send=.04, fx=surf(8, .8, .34))
B.tune(lead, 0, HOOK + ROAD, 96); B.tune(lead, 16, picked(HOOK), 92); B.tune(lead, 24, LANE + END, 98); lead.ride = [(24, 30, 3), (30, 32, 1.5)]
knock = B.part('knock', LP, -25, send=.06, pan=.3, fx=surf(7, .9, .4)); B.tune(knock, 24, KNOCK, 104)
P5 = {'Em': 'E3+B3', 'G': 'G3+D4', 'A': 'A3+E4', 'C': 'C3+G3', 'B7': 'B2+F#3', 'D': 'D3+A3', 'Am': 'A3+E4'}
chug = B.part('chug', LP, -24.5, send=.03, pan=-.35, fx=crunch(.18, 1.5))
for b in list(range(0, 8)) + list(range(16, 24)) + list(range(32, 40)):
    B.tune(chug, b, [' '.join(f"{P5[c]}:.5{q}" for c in (B.chart[b].split() * 2)[:2] for q in ("'!", "'", "'", "'"))], 84)
strum = B.part('strum', SC, -24.5, send=.05, pan=.35, fx=surf(6, .7, .3, trem=(152 / 60 * 2, .45)))
B.comp_(strum, 'x..x..x...x...x.', 59, 4, 88, only=lambda b: 8 <= b < 16); B.comp_(strum, '....x.......x...', 62, 3, 80, length=.3, only=lambda b: b < 8 or 16 <= b < 24 or b >= 32)
bass = B.part('bass', 'muse:ebass#Electric Bass', -20.5, send=.01, width=.2, fx=bassamp(.45))
B.bassline(bass, 28, 'root8', 98, only=lambda b: b < 8 or 16 <= b < 24 or 32 <= b < 39)
for b in range(8, 16):
    r = B.bass_root(B.chord_at(b * 4), 28)
    for i, m in enumerate((0, 0, 7, 7, 12, 12, 7, 7)): bass.add(b * 4 + i / 2, .45, r + m, 98 if i % 2 == 0 else 86)
for b in (24, 26, 28):                                                           # the low riff, doubled an octave down
    for i, m in enumerate((0, 0, 3, 0, 7, 5, 3, 0)): bass.add(b * 4 + i / 2, .45, (33 if b != 26 else 28) + m, 100)
for b in (25, 27, 29):
    r = B.bass_root(B.chord_at(b * 4), 28)
    for t in (0, 1, 2): bass.add(b * 4 + t, .4, r, 100)
for b, ms_ in ((30, (35, 35, 35, 35, 35, 35, 35, 35)), (31, (35, 35, 35, 35, 35, 35, 35, 35)), (39, (47, 45, 42, 39, 35, 39, 42, 45))):
    for i, m in enumerate(ms_): bass.add(b * 4 + i / 2, .45, m, 98)

kit = B.part('kit', 'muse:kit', -18.5, send=.07, width=.7)
ROLL = [b for b in range(40) if b < 24 or b >= 32]
B.drums(kit, [b for b in ROLL if b % 8 != 7], kick='x.....x.x.....x.', snare='....x.x.....x...'); B.drums(kit, [b for b in ROLL if b % 8 != 7 and not 8 <= b < 16], hat='x.x.x.x.x.x.x.x.'); B.drums(kit, [b for b in ROLL if b % 8 != 7 and 8 <= b < 16], ride='x.x.x.x.x.x.x.x.')
B.drums(kit, [7, 23], kick='x.......x.......', snare='....x.x.x.x.....', htom='............x...', mtom='..............x.', ltom='...............x', hat='x.x.x.x.........')
B.drums(kit, [15, 39], kick='x.......x...x...', snare='x.x.x.x.x.xxxxxx')
B.drums(kit, [24, 26, 28], kick='x...x...x...x...', ltom='x.xxx.x.x.xxx.x.', mtom='......x.......x.'); B.drums(kit, [25, 27, 29], kick='x.......x.......', snare='....x...x.......', hat='x.x.x.x.x.x.x.x.', htom='............xx..', mtom='..............xx')
B.drums(kit, [30], kick='x...x...x...x...', ltom='x.x.x.x.x.x.x.x.'); B.drums(kit, [31], kick='x...x...x...x...', snare='ooooooooxxxxxxxx'); B.drums(kit, [0, 8, 16, 32], crash='x...............')

organ = B.part('organ', 'muse:organ#Hammond Organ', -22, final=True, send=.12, pan=.2, width=.8, fx=lambda x: np.roll(x, -int(.022 * SR), axis=0))   # (it speaks late)
B.comp_(organ, '..x...x...x...x.', 67, 3, 88, length=.35, only=lambda b: b < 8 or 16 <= b < 24 or b >= 32); B.comp_(organ, 'x...............', 67, 3, 80, only=lambda b: 8 <= b < 16 or b >= 24 and b < 32)
harm = B.part('harm', LP, -24, final=True, send=.05, pan=-.3, fx=surf(7, .8, .35)); B.harmonize(lead, harm, B.scale - {1, 3}, steps=2, vel=-8); harm.notes = [(a, l, 76 if m == 77 else m, v) for a, l, m, v in harm.notes]
fkit = B.part('fkit', 'kit:darb', -26, final=True, send=.06); B.drums(fkit, ROLL, tamb='x.x.x.x.x.x.x.x.', clap='....x.......x...')

if __name__ == '__main__': B.finish(lead=('lead', 'knock'))
