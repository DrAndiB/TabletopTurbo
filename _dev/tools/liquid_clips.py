"""Short listening clips of the liquid sounds for the sound test page: python liquid_clips.py OUT_DIR [name,name | rooftop]      (game served at TT_BASE)
Per liquid (names as in RUN of liquid_levels.py, all of them by default) three crossings by the player, with the engine as in the game and alone, all raised by the same amount; and the
Neon Rooftop background (name `rooftop`): 4 s of the street alone, then the fans or the neon sign come closer."""
import asyncio, base64, os, sys, numpy as np
sys.path[:0] = [os.path.dirname(os.path.abspath(__file__)), os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'sound', 'tools')]
from playwright.async_api import async_playwright
from hits import mp3; from hit_scan import load, SR
import liquid_levels as Q
out = os.path.abspath(sys.argv[1]); NAMES = sys.argv[2].split(',') if len(sys.argv) > 2 else [*Q.RUN, 'rooftop']; N = 3; UP = 10 ** (8 / 20)
# between the crossings the car gets back up to speed
OLD = 'v = v0 + (v1 - v0) * (T > 0 ? Math.min(1, x / dur) : 0)'; assert OLD in Q.JS
JS = Q.JS.replace(OLD, 'v = x < dur && T > 0 ? v0 + (v1 - v0) * x / dur : T < 0 ? v0 : v1 + (v0 - v1) * Math.min(1, (x - dur) / (GAP - dur - 0.3))')
async def main():
    async with async_playwright() as p:
        try: b = await p.chromium.launch()
        except Exception: b = await p.chromium.launch(channel='msedge')
        pg = await b.new_page(); pg.set_default_timeout(300000); await pg.goto(Q.BASE + 'fonts/LICENSE-rubik.txt')
        for key in NAMES:
            if key == 'rooftop': continue
            n = key.split('@')[0].rstrip('+'); w, veh, v0, v1, dur = Q.run(key)
            for what, name in (('both', 'with-engine'), ('liquid', 'alone')):
                r = await pg.evaluate(JS, dict(name=n, world=w, veh=veh, v0=v0, v1=v1, dur=dur, what=what, cars=1, human=True, N=N, GAP=3.0, missing=False, hits=0, pause=0))
                x = np.frombuffer(base64.b64decode(r['a']), np.float32).astype(float) * UP; assert np.abs(x).max() < 1, np.abs(x).max(); mp3(x, os.path.join(out, f"liquid-{key.replace('@', '-').replace('+', '-long')}-{name}.mp3"), 128)
        await b.close()
    if 'rooftop' not in NAMES: return
    A = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'audio', 'amb'); bed = lambda k: load(os.path.join(A, f'rooftop-bed{k}.mp3'))
    for k, g, name in ((2, .3 * .71, 'fans'), (3, .3 * .55, 'neon')):
        n = 10 * SR; y = np.tile(bed(k), 2)[:6 * SR]; x = bed(1)[SR:SR + n] * .417; x[4 * SR:] += y * g * np.minimum(1, np.arange(len(y)) / SR / 1.5); mp3(x * 10 ** (22 / 20), os.path.join(out, f'rooftop-{name}.mp3'), 128)
asyncio.run(main())
