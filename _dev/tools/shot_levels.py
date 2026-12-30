"""Compare recorded one-shots (samples.js SHOTS) with the synthesised cues they replace, in the game's own mix: python shot_levels.py [world,world]
Per cue: loudness (ear-weighted energy, dB) synthesised and recorded, the same on a phone speaker, and other tables' cues to compare with. Game served at TT_BASE."""
import asyncio, base64, os, sys, numpy as np
from scipy.signal import butter, sosfilt
from playwright.async_api import async_playwright
BASE = os.environ.get('TT_BASE', 'http://localhost:8123/'); SR = 44100; WS = sys.argv[1].split(',') if len(sys.argv) > 1 else ['fridge', 'cheese', 'duck']
def ear(x): y = sosfilt(butter(2, 60, 'highpass', fs=SR, output='sos'), x); return y + 0.58 * sosfilt(butter(1, 1500, 'highpass', fs=SR, output='sos'), y)      # as in hit_levels.py
def phone(x): return sosfilt(butter(4, 350, 'highpass', fs=SR, output='sos'), x)
def db(v): return 10 * np.log10(v + 1e-14)
JS = r"""
async ({ world, name, synth }) => {
  const { Sound } = await import('/js/audio.js');
  const ctx = new OfflineAudioContext(2, 44100 * 15, 44100), s = new Sound(); s.musicOn = false; s.want = [world, 'sports']; s.attach(ctx); await s.lib.preload(world, 'sports', 60);
  if (synth) s.lib.shot = () => null;
  for (let i = 0; i < 6; i++) ctx.suspend(Math.round((0.1 + i * 2.4) * 44100 / 128) * 128 / 44100).then(() => { if (name.startsWith('bump')) s.bump(+name.slice(4), 0, 'car'); else s.cue(name, {}); ctx.resume(); });
  const b = await ctx.startRendering(), d = b.getChannelData(0), o = new Float32Array(d.length); o.set(d);
  const u = new Uint8Array(o.buffer); let r = ''; for (let i = 0; i < u.length; i += 0x8000) r += String.fromCharCode.apply(null, u.subarray(i, i + 0x8000)); return btoa(r);
}"""
async def main():
    async with async_playwright() as p:
        try: b = await p.chromium.launch(args=['--autoplay-policy=no-user-gesture-required'])
        except Exception: b = await p.chromium.launch(channel='msedge', args=['--autoplay-policy=no-user-gesture-required'])
        pg = await b.new_page(); pg.set_default_timeout(300000); pg.on('pageerror', lambda e: print('PAGEERROR', e)); await pg.goto(BASE + 'fonts/LICENSE-rubik.txt')
        async def go(w, n, synth):
            x = np.frombuffer(base64.b64decode(await pg.evaluate(JS, dict(world=w, name=n, synth=synth))), np.float32).astype(float); seg = [x[int((.09 + i * 2.4) * SR):int((2.4 + i * 2.4) * SR)] for i in range(6)]
            e = lambda f: db(np.mean([(ear(f(q)) ** 2).sum() / SR for q in seg])); return e(lambda q: q), e(phone), 2 * db(np.abs(x).max())
        for w, n in (('railway', 'whistle'), ('toybox', 'toot'), ('watertable', 'clank'), ('sushi', 'bell'), ('nile', 'snap')): r = await go(w, n, True); print(f'{w:11}{n:9} {r[0]:6.1f}  phone {r[1]:6.1f}  peak {r[2]:6.1f}   (for comparison)')
        for w in WS:
            for n in dict(fridge=['creak', 'slam'], cheese=['trap', 'meow'], duck=['bump10', 'bump20', 'bump40']).get(w, []):
                a, r = await go(w, n, True), await go(w, n, False); print(f'{w:11}{n:9} synth {a[0]:6.1f}  phone {a[1]:6.1f}  peak {a[2]:6.1f} | recorded {r[0]:6.1f}  phone {r[1]:6.1f}  peak {r[2]:6.1f}')
        await b.close()
asyncio.run(main())
