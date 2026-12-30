"""Build world backgrounds (beds + one-shot sprite) from raw/amb into <game>/audio/amb, print samples.js entries.

usage: python -E -P amb.py GAME_DIR world [world ...]      (worlds: keys of W below; 'all' for every one)

A bed is the calmest stretch of a recording (lowest peak above its loudness, little level swing), loop + xf
seconds long; the game crossfades copies over xf. One-shots are cut at onsets (or at given times) and packed in
one mono sprite with silence between; the printed `cuts` are [start, dur] in it.
Levels as Breakfast (which the user approved): beds -30 LUFS each, one-shots per group (lufs), played at `ev` levels.
"""
import json, os, subprocess, sys, numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt

FF = os.environ.get('FFMPEG', 'ffmpeg')
LAB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SR = 44100
try:
    import pyloudnorm; meter = pyloudnorm.Meter(SR).integrated_loudness
except ImportError:                                                           # not installed: ffmpeg's meter gives the same number
    from musemix import lufs as meter

def load(i, ch=2):
    p = os.path.join(LAB, 'raw', 'amb', f'{i}.mp3')
    if not os.path.exists(p): p = next(os.path.join(LAB, 'raw', d, f'{i}.mp3') for d in os.listdir(os.path.join(LAB, 'raw')) if os.path.exists(os.path.join(LAB, 'raw', d, f'{i}.mp3')))
    raw = subprocess.run([FF, '-v', 'error', '-i', p, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, ch).astype(np.float64)

def filt(x, hp=0, lp=0):
    if hp: x = sosfiltfilt(butter(2, hp, 'highpass', fs=SR, output='sos'), x, axis=0)
    if lp: x = sosfiltfilt(butter(2, lp, 'lowpass', fs=SR, output='sos'), x, axis=0)
    return x

def lufs(x):
    if x.shape[0] < SR: x = np.tile(x, (int(SR / max(1, x.shape[0])) + 2, 1))
    return meter(x if x.shape[1] == 2 else np.repeat(x, 2, 1) / 2 ** .5)       # (mono counts as one channel in both)

def norm(x, target):
    y = x * 10 ** ((target - lufs(x)) / 20); pk = np.abs(y).max()
    return y * (0.97 / pk) if pk > 0.97 else y

def fades(x, fi, fo):
    x = x.copy(); a, b = int(fi * SR), int(fo * SR)
    if a: x[:a] *= np.linspace(0, 1, a)[:, None]
    if b: x[-b:] *= np.linspace(1, 0, b)[:, None]
    return x

def mp3(x, out, kbps):
    os.makedirs(os.path.dirname(out), exist_ok=True)
    tmp = out + '.tmp.wav'; sf.write(tmp, x.astype(np.float32), SR, subtype='FLOAT')
    subprocess.run([FF, '-v', 'error', '-y', '-i', tmp, '-c:a', 'libmp3lame', '-b:a', f'{kbps}k', '-ac', str(x.shape[1]), out], check=True)
    os.remove(tmp)
    return os.path.getsize(out)

def calm_start(x, n, at=None):
    """start of the n-sample window with the smallest (peak over loudness + level swing)"""
    if at is not None: return int(at * SR)
    m = x.mean(1); hop = int(0.5 * SR); w = int(0.4 * SR)
    c = np.concatenate([[0], np.cumsum(m ** 2)]); idx = np.arange(0, len(m) - w, hop)
    env = 10 * np.log10((c[idx + w] - c[idx]) / w + 1e-12)
    pk = np.array([np.abs(m[i:i + w]).max() for i in idx]); pkd = 20 * np.log10(pk + 1e-9)
    k = n // hop; best = (1e9, 0)
    for s in range(0, max(1, len(idx) - k)):
        e = env[s:s + k]
        if len(e) == 0: continue
        score = (pkd[s:s + k] - e).max() * 0.5 + e.std() + 0.02 * (env.max() - e.mean())  # spikes, swell, not the quiet tail
        best = min(best, (score, s * hop))
    return best[1]

def onsets(x, thr_db=-30, gap=0.25):
    m = np.abs(x.mean(1)); w = int(0.005 * SR)
    env = np.convolve(m, np.ones(w) / w, 'same'); d = 20 * np.log10(env + 1e-9); d -= d.max()
    out, last = [], -1e9
    for i in np.flatnonzero((d[1:] > thr_db) & (d[:-1] <= thr_db)):
        if (i - last) / SR > gap: out.append(i); last = i
    return out

def hits(src, n, dur, thr=-30, gap=0.25, hp=150, lp=0, skip=(), fo=None):
    x = filt(load(src), hp, lp); cuts = []
    for k, i in enumerate(onsets(x, thr, gap)):
        if k in skip: continue
        a = max(0, i - int(0.01 * SR)); c = x[a:a + int(dur * SR)]
        if len(c) < dur * SR * 0.9: continue
        cuts.append(fades(c, 0.004, fo if fo else dur * 0.5))
        if len(cuts) == n: break
    return cuts

def spans(src, items, hp=150, lp=0, fi=0.05, fo=0.4):
    """explicit cuts: [(start, dur), ...]"""
    x = filt(load(src), hp, lp)
    return [fades(x[int(a * SR):int((a + d) * SR)], fi, fo) for a, d in items]

def loud(src, n, dur, hp=150, lp=0, fi=0.05, fo=0.4):
    """the n loudest non-overlapping stretches of dur seconds (where the event actually is)"""
    x = filt(load(src), hp, lp); m = x.mean(1) ** 2; w = int(dur * SR)
    if len(m) <= w: return [fades(x, fi, fo)]
    c = np.concatenate([[0], np.cumsum(m)]); hop = int(0.1 * SR); idx = np.arange(0, len(m) - w, hop)
    e = c[idx + w] - c[idx]; out = []
    for k in np.argsort(-e):
        a = idx[k]
        if all(abs(a - b) >= w for b in out): out.append(a)
        if len(out) == n: break
    return [fades(x[a:a + w], fi, fo) for a in sorted(out)]

# ---------------------------------------------------------------- worlds
# beds: (source id, loop s, xf s, hp, lp, pan, g)   fx: name -> (lufs, [cuts])   ev: [name, min gap, max gap, first, level]
def W():
    return {
    'garden': dict(note='a summer garden: birds, a breeze in the leaves; bees and a mower far off',
        beds=[(157778, 44, 2, 60, 0, 0, 0.24)],
        fx={'bee': (-26, loud(528935, 2, 4.5, fi=0.8, fo=1.2) + loud(717861, 1, 5, fi=0.8, fo=1.5)),
            'mower': (-30, loud(496734, 1, 16, fi=3, fo=4))},
        ev=[['bee', 8, 18, 4, 0.16], ['mower', 40, 70, 15, 0.13]]),
    'gingerbread': dict(note='a cosy room with a crackling fire',
        beds=[(484338, 40, 2, 80, 0, -0.2, 0.24)],
        fx={'pop': (-24, hits(370938, 8, 0.5, thr=-14, gap=0.6, hp=400))},
        ev=[['pop', 3, 9, 2, 0.15]]),
    'toybox': dict(note="a quiet child's room; wind-up toys and squeaks",
        beds=[(196267, 30, 2, 60, 0, 0, 0.24)],
        fx={'windup': (-24, loud(118816, 1, 4.5, fi=0.05, fo=0.8) + loud(376195, 1, 3, fi=0.05, fo=0.6)),
            'squeak': (-26, hits(468444, 2, 0.6, thr=-20) + hits(483921, 2, 0.6, thr=-20))},
        ev=[['windup', 9, 20, 3, 0.15], ['squeak', 12, 28, 7, 0.12]]),
    'desk': dict(note='a study: a clock ticking, pencil scratches',
        beds=[(211192, 40, 2, 60, 0, 0.2, 0.24)],
        fx={'scratch': (-26, loud(376705, 3, 2.5, fi=0.1, fo=0.6))},
        ev=[['scratch', 5, 12, 2, 0.16]]),
    'bathroom': dict(note='a bathroom: drips, the drain gurgles, bubbles',
        beds=[(641338, 22, 2, 80, 0, 0, 0.24)],
        fx={'gurgle': (-25, loud(543465, 1, 5, fi=0.2, fo=1.5)),
            'bubbles': (-26, hits(539823, 3, 1.2, thr=-20, gap=1.0))},
        ev=[['gurgle', 12, 25, 6, 0.15], ['bubbles', 6, 14, 3, 0.15]]),
    'pool': dict(note='a pub with a pool table',
        beds=[(376456, 50, 2, 80, 0, 0, 0.22)],
        fx={'clacks': (-24, hits(350918, 6, 1.4, thr=-16, gap=1.0))},
        ev=[['clacks', 6, 14, 2, 0.17]]),
    'watertable': dict(note='water lapping; gulls',
        beds=[(318064, 50, 2, 60, 0, 0, 0.24)],
        fx={'gulls': (-28, loud(510917, 3, 4, fi=0.3, fo=1.0))},
        ev=[['gulls', 10, 24, 5, 0.13]]),
    'workshop': dict(note='a wooden workshop; a radio being tuned, a drill',
        beds=[(451176, 50, 2, 60, 0, 0, 0.24)],
        fx={'radio': (-28, loud(259706, 2, 4, fi=0.3, fo=1.0)),
            'drill': (-27, loud(505054, 2, 3, fi=0.1, fo=0.6))},
        ev=[['radio', 10, 22, 4, 0.13], ['drill', 18, 35, 9, 0.13]]),
    'boardroom': dict(note='an office: air conditioning, people at work; keyboards',
        beds=[(541117, 50, 2, 80, 0, 0, 0.22)],
        fx={'typing': (-27, loud(334990, 3, 3, fi=0.1, fo=0.6))},
        ev=[['typing', 5, 12, 1.5, 0.15]]),
    'mars': dict(note='thin wind over a desert; radio blips',
        beds=[(697217, 38, 2, 40, 0, 0, 0.26)],
        fx={'beeps': (-28, loud(418963, 2, 2.6, fo=0.6) + loud(204968, 2, 3, fo=0.6))},
        ev=[['beeps', 9, 20, 3, 0.12]]),
    'railway': dict(note='open country, birds; a train passing far off',
        beds=[(458113, 50, 2, 60, 0, 0, 0.24)],
        fx={'train': (-30, loud(475501, 1, 18, hp=60, fi=4, fo=5))},
        ev=[['train', 45, 80, 20, 0.12]]),
    'pinball': dict(note='an amusement arcade; pinball bells and flippers',
        beds=[(343150, 50, 2, 80, 0, 0, 0.2)],
        fx={'ding': (-26, hits(438241, 5, 1.2, thr=-14, gap=0.8)),
            'flip': (-26, hits(450270, 4, 0.6, thr=-14, gap=0.4))},
        ev=[['ding', 4, 10, 1, 0.14], ['flip', 3, 8, 2, 0.13]]),
    'chemlab': dict(note='a lab: equipment hum, bubbling flasks',
        beds=[(688249, 50, 2, 60, 0, 0, 0.22), (95052, 18, 2, 100, 0, 0.3, 0.16)],
        fx={'boil': (-27, loud(42811, 1, 5, fi=0.5, fo=1.5))},
        ev=[['boil', 12, 24, 6, 0.13]]),
    'dollhouse': dict(note='wind howling round an old house; creaks; distant thunder',
        beds=[(815100, 50, 2, 40, 0, 0, 0.24)],
        fx={'creak': (-26, hits(428133, 6, 1.6, thr=-18, gap=1.2)),
            'thunder': (-24, loud(347562, 1, 14, hp=30, fi=0.3, fo=4))},
        ev=[['creak', 6, 14, 3, 0.15], ['thunder', 24, 45, 12, 0.18]]),
    'watchmaker': dict(note="a quiet workshop with clocks; winding",
        beds=[(520467, 50, 2, 60, 0, 0, 0.22)],
        fx={'wind': (-26, loud(171233, 1, 5, fi=0.1, fo=1.0) + loud(125320, 1, 3.5, fi=0.05, fo=0.6))},
        ev=[['wind', 14, 28, 6, 0.13]]),
    'moselle': dict(note='the Moselle valley from the Moselhöhenweg; glasses clink',
        beds=[(844067, 50, 2, 60, 0, 0, 0.24)],
        fx={'glasses': (-26, hits(235726, 5, 1.2, thr=-16, gap=0.8) + hits(458408, 1, 2.0, thr=-16))},
        ev=[['glasses', 8, 18, 3, 0.15]]),
    'fouer': dict(note='a funfair: the dodgem rink and the crowd; cheers',
        beds=[(524697, 50, 2, 60, 0, 0, 0.22), (702222, 40, 2, 80, 0, 0.3, 0.16)],
        fx={'cheer': (-26, loud(264377, 2, 5, fi=0.3, fo=1.5))},
        ev=[['cheer', 16, 32, 8, 0.13]]),
    'grund': dict(note='a stream by the old quarter; church bells now and then',
        beds=[(734931, 30, 2, 60, 0, 0, 0.22)],
        fx={'bells': (-28, loud(266525, 1, 20, hp=100, fi=1, fo=5))},
        ev=[['bells', 45, 75, 15, 0.13]]),
    'oldtown': dict(note='a town square; pigeons',
        beds=[(119934, 50, 2, 80, 0, 0, 0.22)],
        fx={'coo': (-27, loud(154865, 3, 3.5, fi=0.2, fo=0.8))},
        ev=[['coo', 6, 14, 2, 0.14]]),
    }

# the sixteen tables of 2026 (one entry at a time, so that a single world can be rebuilt)
NEW = {
    'longgrass': lambda: dict(note='a pitch in the garden: children playing far off, wind in the trees; bees, a whistle, a cheer',
        beds=[(788479, 44, 2, 90, 0, 0, 0.24)],
        fx={'bee': (-26, loud(528935, 2, 4.5, fi=0.8, fo=1.2) + loud(717861, 1, 5, fi=0.8, fo=1.5)),
            'whistle': (-30, spans(218318, [(0.06, 1.4)], fi=0.01, fo=0.8)),
            'cheer': (-28, loud(264377, 2, 3.6, lp=3800, fi=0.6, fo=1.6))},
        ev=[['bee', 8, 18, 4, 0.136], ['whistle', 22, 45, 9, 0.07], ['cheer', 26, 55, 14, 0.09]]),
    'fridge': lambda: dict(note='a quiet kitchen with the fridge humming; bottles, the egg timer, a drip',
        beds=[(616830, 34, 2, 45, 0, 0, 0.30)],
        fx={'clink': (-24, hits(565723, 6, 0.9, thr=-28, gap=0.18)),
            'drip': (-28, hits(155457, 5, 0.5, thr=-24, gap=0.4, hp=250)),
            'timer': (-26, loud(204103, 1, 3.5, fi=0.02, fo=1.2))},
        ev=[['clink', 6, 15, 3, 0.16], ['drip', 5, 14, 6, 0.10], ['timer', 45, 80, 22, 0.10]]),
    'duck': lambda: dict(note='a kitchen in use, water lapping in the sink; toy ducks, bubbles, the kettle',
        beds=[(512511, 40, 2, 70, 0, 0, 0.26), (318064, 30, 2, 120, 0, 0, 0.30)],
        near={1: ([[-30, 0], [12, 0], [55, 0]], 60)},
        fx={'quack': (-26, spans(348791, [(0.08, 0.56), (0.96, 0.58), (1.86, 0.60), (3.04, 0.58)], fi=0.01, fo=0.12)),
            'bubbles': (-27, loud(539823, 2, 2.4, fi=0.3, fo=0.8)),
            'clink': (-24, hits(565723, 5, 0.9, thr=-28, gap=0.18)),
            'kettle': (-26, spans(181718, [(1.6, 11.3)], hp=200, fi=1.2, fo=0.6))},
        ev=[['quack', 9, 20, 5, 0.10], ['bubbles', 7, 16, 3, 0.12], ['clink', 9, 20, 6, 0.14], ['kettle', 50, 85, 24, 0.10]]),
    'cheese': lambda: dict(note='a dinner party around the board; glasses, a cork, and mice',
        beds=[(72848, 34, 2, 100, 0, 0, 0.22)],
        fx={'glasses': (-24, hits(235726, 4, 1.1, thr=-26, gap=0.5)),
            'cork': (-26, spans(392624, [(0.12, 0.5)], fi=0.002, fo=0.2)),
            'mice': (-29, spans(463789, [(1.40, 1.4), (7.70, 1.2), (14.10, 1.2), (19.0, 1.3)], hp=600, fi=0.02, fo=0.2))},
        ev=[['glasses', 7, 16, 3, 0.14], ['cork', 28, 60, 16, 0.12], ['mice', 10, 24, 7, 0.07]]),
    'butter': lambda: dict(note='a kitchen with the fridge humming; cutlery and glasses, the oven timer',
        beds=[(338115, 40, 2, 80, 0, 0, 0.313)],
        fx={'clink': (-24, hits(339676, 7, 0.9, thr=-16, gap=0.8)), 'timer': (-30, loud(204103, 1, 3.5, fi=0.01, fo=1.2))},
        ev=[['clink', 5, 13, 3, 0.171], ['timer', 40, 70, 18, 0.114]]),
    'pass': lambda: dict(note='high up: wind, a stream, birds; cow bells far off',
        beds=[(647659, 44, 2, 80, 0, 0, 0.352), (454092, 36, 2, 80, 0, 0.3, 0.211)],
        fx={'bells': (-28, loud(359125, 3, 5, fi=0.8, fo=1.6))},
        ev=[['bells', 12, 26, 4, 0.172]]),
    'bowling': lambda: dict(note='a bowling alley; strikes on other lanes, a cheer',
        beds=[(398078, 46, 2, 80, 0, 0, 0.363)],
        fx={'pins': (-24, loud(128969, 1, 2.6, fi=0.05, fo=0.8) + loud(441856, 1, 2.6, fi=0.05, fo=0.8) + loud(514385, 1, 1.2, fi=0.01, fo=0.5) + loud(766871, 1, 1.2, fi=0.01, fo=0.5)), 'cheer': (-28, loud(333404, 1, 3.6, fi=0.2, fo=1.2))},
        ev=[['pins', 6, 14, 2, 0.16], ['cheer', 24, 45, 12, 0.123]]),
    'rooftop': lambda: dict(note='a city at night after the rain; a siren far off, car horns; close by, the fans of the air conditioners and the flickering cat sign',
        beds=[(532392, 46, 2, 80, 0, 0, 0.417), (515859, 14, 1.5, 150, 3000, 0, 0.3), (637729, 9, 1, 250, 7000, 0, 0.3)],
        near={1: ([[121, 10], [154, -30], [125, -96], [24, -40], [158, 50]], 45), 2: ([[34, -96]], 60)},
        fx={'siren': (-30, loud(469363, 1, 12, fi=3, fo=4)), 'horn': (-30, loud(575262, 3, 1.6, fi=0.05, fo=0.6))},
        ev=[['horn', 12, 28, 6, 0.132], ['siren', 45, 80, 20, 0.132]]),
    'sushi': lambda: dict(note='a busy restaurant; dishes, the bell at the pass',
        beds=[(616359, 48, 2, 80, 0, 0, 0.314)],
        fx={'clink': (-24, hits(339676, 14, 0.9, thr=-16, gap=0.8)[7:]), 'bell': (-28, loud(149268, 1, 2.5, fi=0.005, fo=1.2))},
        ev=[['clink', 4, 10, 2, 0.167], ['bell', 14, 28, 6, 0.12]]),
    'vinyl': lambda: dict(note='a club filling up; a record crackling, a cheer',
        beds=[(394290, 46, 2, 80, 4500, 0, 0.381), (719879, 34, 2, 300, 0, -0.3, 0.191)],
        fx={'cheer': (-28, loud(333404, 1, 3.6, fi=0.2, fo=1.2))},
        ev=[['cheer', 16, 32, 7, 0.166]]),
    'stage': lambda: dict(note='a full house, hushed; the boards creak, applause',
        beds=[(850562, 46, 2, 80, 3500, 0, 0.2)],
        fx={'creak': (-28, loud(346140, 4, 1.6, fi=0.05, fo=0.5)), 'applause': (-28, loud(376006, 2, 5, fi=0.6, fo=2))},
        ev=[['creak', 9, 20, 4, 0.11], ['applause', 28, 55, 14, 0.12]]),
    'volcano': lambda: dict(note='a school hall during the science fair; fizz, the volcano grumbling',
        beds=[(266961, 46, 2, 100, 3500, 0, 0.351), (433811, 36, 2, 400, 0, 0.2, 0.234)],
        fx={'rumble': (-26, loud(385098, 2, 6, hp=60, fi=1.2, fo=2.5))},
        ev=[['rumble', 18, 36, 8, 0.224]]),
    'giza': lambda: dict(note='a sunny garden: birds, a breeze; a bee',
        beds=[(731819, 46, 2, 80, 0, 0, 0.174)],
        fx={'bee': (-26, loud(528935, 2, 4.5, fi=0.8, fo=1.2) + loud(717861, 1, 5, fi=0.8, fo=1.5))},
        ev=[['bee', 9, 20, 4, 0.111]]),
    'nile': lambda: dict(note='the river lapping at the bank; splashes, frogs',
        beds=[(689647, 48, 2, 60, 0, 0, 0.496)],
        fx={'splash': (-26, loud(398039, 1, 1.4, fi=0.01, fo=0.6)), 'frog': (-30, loud(391520, 1, 3.2, fi=0.05, fo=0.6))},
        ev=[['splash', 8, 18, 3, 0.187], ['frog', 14, 30, 8, 0.129]]),
    'tomb': lambda: dict(note='deep inside the stone: a hollow draught, drips',
        beds=[(740041, 46, 2, 60, 0, 0, 0.24)],
        fx={'drip': (-26, hits(234554, 7, 0.9, thr=-14, gap=0.6, hp=300))},
        ev=[['drip', 4, 10, 2, 0.13]]),
    'valley': lambda: dict(note='desert wind; sand blown over the road',
        beds=[(557552, 46, 2, 70, 0, 0, 0.447)],
        fx={'sand': (-28, loud(182868, 1, 5, fi=1, fo=2))},
        ev=[['sand', 9, 22, 4, 0.191]]),
    'dino': lambda: dict(note='a jungle full of birds and insects; the volcano grumbling',
        beds=[(479573, 46, 2, 100, 0, 0, 0.24)],
        fx={'rumble': (-28, loud(385098, 2, 6, hp=60, fi=1.2, fo=2.5))},
        ev=[['rumble', 24, 46, 12, 0.13]]),
    'castle': lambda: dict(note='a castle courtyard in the morning; horses, the smith',
        beds=[(240582, 46, 2, 80, 0, 0, 0.191)],
        fx={'horse': (-28, loud(149024, 1, 3, fi=0.05, fo=0.8) + loud(347036, 1, 3, fi=0.05, fo=0.8)), 'anvil': (-29, loud(363169, 3, 2.6, fi=0.02, fo=0.8))},
        ev=[['horse', 16, 34, 6, 0.098], ['anvil', 14, 30, 10, 0.0802]]),
    'pirate': lambda: dict(note='waves and gulls; timbers creaking',
        beds=[(198521, 48, 2, 60, 0, 0, 0.513)],
        fx={'creak': (-27, loud(397620, 4, 2.2, fi=0.1, fo=0.7)), 'gulls': (-28, loud(166710, 2, 3.5, fi=0.2, fo=1))},
        ev=[['creak', 8, 18, 3, 0.175], ['gulls', 10, 24, 6, 0.161]]),
    'robot': lambda: dict(note='a machine hall humming; computers beeping',
        beds=[(211683, 46, 2, 60, 0, 0, 0.359)],
        fx={'beeps': (-30, loud(432335, 1, 3, fi=0.02, fo=0.6) + loud(260103, 1, 3, fi=0.02, fo=0.6) + loud(363251, 1, 1.8, fi=0.02, fo=0.4))},
        ev=[['beeps', 9, 20, 3, 0.122]]),
    # Gudde Rutsch: the twelve Christmas tables (Dec 2026)
    'slippers': lambda: dict(note='the hall on Kleeschen morning: a robin outside the door, the house waking up, church bells far off',
        beds=[(563153, 46, 2, 100, 0, 0.2, 0.221)],
        fx={'creak': (-28, loud(346140, 4, 1.6, fi=0.05, fo=0.5)), 'jingle': (-29, loud(261006, 2, 2.4, hp=400, fi=0.03, fo=0.9)), 'bells': (-29, loud(266525, 1, 16, hp=120, fi=2, fo=5))},
        ev=[['creak', 9, 20, 4, 0.129], ['jingle', 14, 30, 7, 0.111], ['bells', 45, 80, 20, 0.111]]),
    'bakery': lambda: dict(note='a bakery before dawn: people at work, trays, the oven timer',
        beds=[(870512, 40, 2, 90, 9000, 0, 0.316)],
        fx={'tray': (-26, loud(848945, 3, 1.6, fi=0.02, fo=0.6)), 'clink': (-25, hits(339676, 14, 0.9, thr=-16, gap=0.8)[7:]), 'timer': (-31, loud(204103, 1, 3.5, fi=0.01, fo=1.2))},
        ev=[['tray', 8, 18, 3, 0.185], ['clink', 5, 13, 2, 0.185], ['timer', 35, 65, 16, 0.145]]),
    'himmelsland': lambda: dict(note='the letter office in the evening: a hushed hall, stamps, a typewriter',
        beds=[(460082, 46, 2, 80, 5000, 0, 0.207)],
        fx={'stamp': (-26, hits(160879, 6, 0.7, thr=-12, gap=0.7, hp=80)), 'typing': (-28, loud(334458, 3, 3.2, fi=0.05, fo=0.4))},
        ev=[['stamp', 5, 13, 2, 0.121], ['typing', 9, 20, 5, 0.103]]),
    'kinnekswiss': lambda: dict(note='an ice rink outdoors: skates and voices, a cheer',
        beds=[(593605, 46, 2, 80, 0, 0, 0.219), (260707, 40, 2, 100, 0, 0.3, 0.109)],
        fx={'skate': (-28, loud(593623, 2, 2.2, hp=250, fi=0.1, fo=0.7)), 'cheer': (-28, loud(264377, 2, 5, fi=0.3, fo=1.5))},
        ev=[['skate', 6, 14, 2, 0.119], ['cheer', 18, 36, 8, 0.109]]),
    'viichten': lambda: dict(note='a snowy road at night: wind, a raven, church bells far off',
        beds=[(473815, 46, 2, 70, 0, 0, 0.432)],
        fx={'raven': (-30, loud(328846, 2, 2.6, hp=250, fi=0.1, fo=0.8)), 'bells': (-29, loud(266525, 1, 18, hp=120, fi=2, fo=5))},
        ev=[['raven', 14, 30, 6, 0.216], ['bells', 40, 70, 15, 0.234]]),
    'barbara': lambda: dict(note='down in the mine: water running, picks in another gallery, a tub on the rails',
        beds=[(398830, 24, 1.5, 60, 9000, 0, 0.309), (627789, 44, 2, 80, 0, 0.3, 0.155)],
        fx={'pick': (-28, hits(457585, 6, 1.0, thr=-12, gap=0.8, hp=120, lp=5000)), 'tub': (-28, loud(351382, 2, 4, hp=80, fi=0.6, fo=1.4))},
        ev=[['pick', 5, 12, 2, 0.167], ['tub', 16, 34, 8, 0.167]]),
    'beemchen': lambda: dict(note='the parlour: a fire in the hearth, glasses, a clockwork train',
        beds=[(501417, 46, 2, 80, 0, -0.2, 0.309)],
        fx={'clink': (-26, hits(235726, 5, 1.2, thr=-16, gap=0.8)), 'train': (-29, loud(698992, 2, 4.5, hp=150, lp=5000, fi=0.8, fo=1.4))},
        ev=[['clink', 8, 18, 4, 0.167], ['train', 14, 30, 8, 0.155]]),
    'traipen': lambda: dict(note='a stand at the Christmas market: sausages in the pan, glasses, the bells at midnight',
        beds=[(862622, 46, 2, 120, 8000, 0, 0.17)],
        fx={'clink': (-26, hits(339676, 7, 0.9, thr=-16, gap=0.8)), 'bells': (-28, loud(266525, 1, 18, hp=120, fi=1.5, fo=5))},
        ev=[['clink', 7, 16, 4, 0.092], ['bells', 26, 50, 8, 0.092]]),
    'findel': lambda: dict(note='the apron at night: engines idling, a jet passing, a loader backing up',
        beds=[(465440, 33, 2, 70, 0, 0, 0.38)],
        fx={'jet': (-28, loud(431206, 1, 9, hp=60, fi=2, fo=3.5)), 'reverse': (-32, loud(668980, 1, 4, hp=300, fi=0.3, fo=0.8))},
        ev=[['jet', 28, 55, 10, 0.222], ['reverse', 26, 52, 5, 0.127]]),
    'routbreck': lambda: dict(note='on the bridge: wind and the town far below, a tram and its bell',
        beds=[(342176, 46, 2, 70, 0, 0, 0.339)],
        fx={'tram': (-28, loud(614003, 1, 7, hp=70, fi=1.5, fo=2.5)), 'bell': (-31, spans(543825, [(5.13, 1.05)], hp=600, fi=0.01, fo=0.4))},
        ev=[['tram', 20, 42, 7, 0.198], ['bell', 13, 30, 4, 0.141]]),
    'mellerdall': lambda: dict(note='the frozen valley: a stream under the ice, the ice cracking, an owl',
        beds=[(262647, 46, 2, 80, 0, 0, 0.408)],
        fx={'ice': (-28, loud(316603, 3, 2.2, hp=100, fi=0.02, fo=0.9)), 'owl': (-31, loud(745208, 1, 2.6, hp=300, lp=2200, fi=0.3, fo=0.7))},
        ev=[['ice', 9, 20, 4, 0.221], ['owl', 22, 45, 10, 0.204]]),
    'midnight': lambda: dict(note="New Year's Eve: a party, corks and glasses, fireworks over the town",
        beds=[(576456, 46, 2, 90, 6000, 0, 0.207)],
        fx={'cork': (-27, loud(32264, 1, 1.4, hp=100, fi=0.01, fo=0.6) + loud(392624, 1, 1.4, hp=100, fi=0.01, fo=0.6)), 'glasses': (-27, hits(458408, 1, 2.0, thr=-16) + hits(235726, 3, 1.2, thr=-16, gap=0.8)), 'fireworks': (-28, spans(212671, [(6.3, 3), (10.8, 3), (37.8, 3.5)], hp=50, lp=1500, fi=0.02, fo=1.4))},
        ev=[['cork', 12, 28, 5, 0.112], ['glasses', 7, 16, 3, 0.112], ['fireworks', 10, 24, 7, 0.121]]),
}

def build(game, wid, c):
    aud = os.path.join(game, 'audio', 'amb'); beds = []
    for k, (src, loop, xf, hp, lp, pan, g) in enumerate(c['beds']):
        x = filt(load(src), hp, lp); dur = x.shape[0] / SR
        if dur < loop + xf + 0.5: loop = round(dur - xf - 0.5, 1)
        n = int((loop + xf) * SR); a = calm_start(x, n)
        seg = norm(x[a:a + n], -30)
        name = f'{wid}-bed{k + 1}.mp3'
        kb = mp3(seg, os.path.join(aud, name), 80) // 1024
        e = {'src': f'amb/{name}', 'loop': loop, 'xf': xf, 'g': g}
        if pan: e['pan'] = pan
        if k in c.get('near', {}): e['near'], e['r'] = c['near'][k]  # heard only close to these places [x, z], within r
        beds.append(e); print(f'  {name}: from {src} @{a / SR:.1f}s, {loop}+{xf}s, {kb} KB')
    cuts = {}
    if c.get('fx'):
        pad = int(0.3 * SR); parts = [np.zeros((pad, 1))]; pos = pad
        for nm, (lv, cs) in c['fx'].items():
            cuts[nm] = []
            for cl in cs:
                cl = norm(cl.mean(1, keepdims=True), lv)
                cuts[nm].append([round((pos - int(0.02 * SR)) / SR, 3), round(cl.shape[0] / SR + 0.04, 3)])
                parts += [cl, np.zeros((pad, 1))]; pos += cl.shape[0] + pad
            if not cuts[nm]: print('  WARNING: no cuts for', nm)
        kb = mp3(np.concatenate(parts), os.path.join(aud, f'{wid}-fx.mp3'), 96) // 1024
        print(f'  {wid}-fx.mp3: {sum(map(len, cuts.values()))} cuts, {kb} KB')
    return {'note': c['note'], 'beds': beds, 'fx': {'src': f'amb/{wid}-fx.mp3', 'cuts': cuts} if cuts else None, 'ev': c['ev']}

if __name__ == '__main__':
    game, ids = sys.argv[1], sys.argv[2:]
    cfg = {} if set(ids) <= set(NEW) else W(); ids = list(cfg) + list(NEW) if ids == ['all'] else ids
    out = {}
    for w in ids:
        print(w); out[w] = build(game, w, NEW[w]() if w in NEW else cfg[w])
    p = os.path.join(LAB, 'work', 'amb.json'); old = json.load(open(p)) if os.path.exists(p) else {}
    old.update(out); json.dump(old, open(p, 'w'), indent=1)
    print('wrote', p)
