"""Menu theme: bright racing pop-rock in A, 132 bpm, 32 bars (hook, verse, hook, bridge). Original material. Brass hook, a
square-wave lead in the verse as a nod to the old chiptune theme, guitars, bass, kit, strings in the bridge. No final layer
(menus only). Same notes as the first version (Dec 2026: Muse Sounds brass, strings and drums, MuseScore's guitars and bass, a Surge XT lead)."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'tools'))
from band import *
from amp import crunch

HOOK_CH = ['A', 'E/G#', 'F#m', 'D', 'Bm7', 'E', 'A D', 'E']
VERSE_CH = ['D', 'A/C#', 'Bm7', 'E', 'D', 'A/C#', 'Bm7', 'E']
BRIDGE_CH = ['F#m', 'D', 'A', 'E', 'F#m', 'D', 'B', 'E']
SEC = lambda b: 'H1' if b < 8 else 'V' if b < 16 else 'H2' if b < 24 else 'C'
A_MAJ = {9, 11, 1, 2, 4, 6, 8}
B = Band('menu', 132, 32, HOOK_CH + VERSE_CH + HOOK_CH[:7] + ['A'] + BRIDGE_CH, target=-16.4, scale=A_MAJ, seed=3)

HOOK = [
    'E5:0.5 A5:0.5 r:0.5 A5:0.5 B5:0.5 C#6:1 A5:0.5',
    'B5:1.5 G#5:0.5 E5:1 r:1',
    'r:0.5 C#5:0.5 F#5:0.5 A5:0.5 G#5:0.5 F#5:0.5 E5:1',
    'F#5:2 r:0.5 D5:0.5 E5:0.5 F#5:0.5',
    'D5:0.5 F#5:0.5 r:0.5 A5:0.5 B5:0.5 A5:1 F#5:0.5',
    'G#5:1.5 E5:0.5 B4:1 E5:1',
    'C#6:1 B5:0.5 A5:0.5 F#5:1 A5:1',
    'B5:2 r:1 E5:0.5 G#5:0.5',
]
HOOK2 = HOOK[:7] + ['A5:2.5 r:1.5']
VERSE = [
    'F#5:0.5 F#5:0.5 E5:0.5 F#5:0.5 A5:1 F#5:1',
    'E5:0.5 E5:0.5 C#5:0.5 E5:0.5 A5:1 E5:1',
    'D5:0.5 D5:0.5 B4:0.5 D5:0.5 F#5:1 A5:0.5 G#5:0.5',
    'G#5:1.5 E5:0.5 B4:2',
    'F#5:0.5 F#5:0.5 E5:0.5 F#5:0.5 A5:1 B5:1',
    'C#6:0.5 B5:0.5 A5:0.5 E5:0.5 A5:1 C#6:1',
    'B5:0.5 A5:0.5 F#5:0.5 D5:0.5 A5:1 B5:0.5 A5:0.5',
    'G#5:2 B5:1 E5:0.5 G#5:0.5',
]
BRIDGE = [
    'C#6:2 A5:2', 'F#5:2 A5:1 D6:1', 'C#6:2 E6:2', 'B5:3 G#5:1',
    'A5:2 C#6:2', 'D6:2 F#6:1 E6:1', 'D#6:2 F#6:2', 'E6:1 D6:1 B5:1 G#5:1',
]
kit = B.part('kit', 'muse:kit', -19, send=.08, width=.6); bass = B.part('bass', 'basic:ebass', -20, send=.02, width=.3)
gtr = B.part('gtr', 'basic:egtr:clean', -22.5, send=.1, pan=-.35, fx=crunch(.25)); gtr2 = B.part('gtr2', 'basic:egtr:clean', -26, send=.2, pan=.4, width=.5)
brass = B.part('brass', 'muse:tpt', -15.3, send=.18, width=.4); brass2 = B.part('brass2', 'muse:hn', -21, send=.2, pan=.15, width=.4); low = B.part('low', 'muse:tbn', -23, send=.12, pan=-.15, width=.4)
lead = B.part('lead', 'surge:Leads/Square', -19, send=.25, width=.5); glock = B.part('glock', 'muse:glk', -28, send=.2, pan=.3, width=.4)
strs = B.part('strs', 'muse:vn1', -17, send=.15, width=.4); strs2 = B.part('strs2', 'muse:va', -24, send=.15, width=.5); pno = B.part('pno', 'muse:pno', -26, send=.12, pan=-.2, width=.5)

A2 = [re.sub(r':0\.5(?= |$)', ":0.5'", x) for x in HOOK]                       # short quavers: the brass spits them out
B.tune(brass, 0, A2, 96, legato=.9); B.tune(brass, 16, [re.sub(r':0\.5(?= |$)', ":0.5'", x) for x in HOOK2], 104, legato=.9)
B.harmonize(brass, brass2, A_MAJ, -2, vel=-10)
B.tune(lead, 8, VERSE, 90, legato=.85); B.tune(glock, 16, HOOK2, 88, shift=12, legato=1.0); B.tune(strs, 24, BRIDGE, 92, legato=1.0)
for t, d, sym in B.chords:
    b = int(t // 4); r = B.bass_root(sym, 45)
    if SEC(b) in ('H1', 'H2'): low.add(t, .5, r, 100, ['staccato']); low.add(t + 1.5, .5, r, 92, ['staccato'])
    if SEC(b) == 'C':
        for m in voicing(sym, 64, 3): strs2.add(t, d * .95, m, 76)
    if SEC(b) == 'V':
        for m in voicing(sym, 66, 3): strs2.add(t, d * .95, m, 58)
B.comp_(gtr, 'x...x.o...o.x.o.', 60, 4, 90, only=lambda b: SEC(b) in ('H1', 'H2')); B.comp_(gtr, '..x...x...x...x.', 64, 3, 84, length=.2, only=lambda b: SEC(b) == 'V'); B.comp_(gtr, 'x...............', 60, 4, 84, only=lambda b: SEC(b) == 'C')
B.arp(gtr2, 69, step=.5, shape='updown', n=3, vel=74, only=lambda b: SEC(b) in ('V', 'C')); B.comp_(pno, 'x.....x.....x...', 69, 3, 84, length=.4, only=lambda b: SEC(b) == 'H2')

# bass
B.bassline(bass, midi('E1') + 0, 'root8', 98, only=lambda b: SEC(b) in ('H1', 'H2', 'V'))
B.bassline(bass, midi('E1'), 'root2', 94, only=lambda b: SEC(b) == 'C' and b < 30)
for b in (30, 31):
    for i in range(8): bass.add(b * 4 + i * 0.5, 0.42, B.bass_root(B.chart[b], midi('E1')), 92 + i)

# drums
for b in range(32):
    s, t = SEC(b), b * 4
    if s in ('H1', 'H2'):
        B.pattern(kit, b, 'x.....x.x.......', KICK, 104)
        B.pattern(kit, b, '....x.......x...', SNARE, 100)
        B.pattern(kit, b, 'x.x.x.x.x.x.x.xo', HAT if b % 4 != 3 else OHAT, 64)
        if s == 'H2': B.pattern(kit, b, '....x.......x...', CLAP, 70)
    elif s == 'V':
        B.pattern(kit, b, 'x.....x...x.....', KICK, 98)
        B.pattern(kit, b, '....x.......x..o', SNARE, 88)
        B.pattern(kit, b, 'xoxoxoxoxoxoxoxo', HAT, 54)
    else:
        if b < 28:
            B.pattern(kit, b, 'x.......x.......', KICK, 94); B.pattern(kit, b, 'x...x...x...x...', RIDE, 62)
            B.pattern(kit, b, '....x.......x...', STICK, 70)
        elif b < 31:
            B.pattern(kit, b, 'x...x...x...x...', KICK, 92 + (b - 28) * 4); B.pattern(kit, b, 'x.x.x.x.x.x.x.x.', HAT, 58 + (b - 28) * 6)
            B.pattern(kit, b, '....x.......x...', SNARE, 92)
        else:
            for j in range(8): B.hit(kit, t + j * 0.5, [HTOM, HTOM, MTOM, MTOM, LTOM, LTOM, LFTOM, LFTOM][j], 86 + j * 3)
            B.pattern(kit, b, 'x...x...x...x...', KICK, 100)
    if b in (0, 8, 16, 24): B.hit(kit, t, CRASH, 100)
    if b in (7, 15, 23) : B.pattern(kit, b, '............xxxx', SNARE, 84)

if __name__ == '__main__': B.finish(lead=('brass', 'lead', 'strs'))
