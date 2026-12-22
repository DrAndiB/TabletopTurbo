"""How loud the recorded jingles are next to the bleeps they replace, rendered offline.
usage: python jingle_levels.py      (game served at TT_BASE)
"""
import asyncio, base64, os, sys, tempfile, numpy as np, soundfile as sf
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(os.path.dirname(HERE), 'sound', 'tools'))
from musemix import lufs
BASE = os.environ.get('TT_BASE', 'http://localhost:8123/')
JS = """async ([what, old]) => { const { Sound } = await import('/js/audio.js'); const sr = 44100, ctx = new OfflineAudioContext(2, sr * 9, sr), s = new Sound();
  s.fxOn = true; s.musicOn = false; s.old = old; s.attach(ctx); await s.lib.preload(null, null, 60); s.ensure();
  what === 'finish' ? s.roundWin() : s.matchWin(what === 'podium');
  const b = await ctx.startRendering(), o = new Float32Array(b.length * 2); for (let c = 0; c < 2; c++) { const d = b.getChannelData(c); for (let i = 0; i < d.length; i++) o[i * 2 + c] = d[i]; }
  let t = ''; const u = new Uint8Array(o.buffer); for (let i = 0; i < u.length; i += 32768) t += String.fromCharCode(...u.subarray(i, i + 32768)); return btoa(t); }"""
async def main():
    async with async_playwright() as p:
        try: b = await p.chromium.launch()
        except Exception: b = await p.chromium.launch(channel='msedge')
        pg = await b.new_page(); pg.on('pageerror', lambda e: print('ERROR', e)); await pg.route('**/blank', lambda r: r.fulfill(content_type='text/html', body='<html></html>')); await pg.goto(BASE + 'blank')
        for w in ('finish', 'win', 'podium'):
            r = []
            for old in (True, False):
                x = np.frombuffer(base64.b64decode(await pg.evaluate(JS, [w, old])), np.float32).reshape(-1, 2).astype(float)
                on = np.flatnonzero(np.abs(x).max(1) > 1e-3); x = x[on[0]:on[-1] + 1]
                r.append((lufs(x), 20 * np.log10(np.abs(x).max()), len(x) / 44100, on[0] / 44.1))
            print(f'{w:7s} bleeps {r[0][0]:6.1f} LUFS peak {r[0][1]:5.1f} dB {r[0][2]:.1f} s | recorded {r[1][0]:6.1f} LUFS peak {r[1][1]:5.1f} dB {r[1][2]:.1f} s, starts after {r[1][3]:.0f} ms | difference {r[1][0] - r[0][0]:+.1f}')
        await b.close()
asyncio.run(main())
