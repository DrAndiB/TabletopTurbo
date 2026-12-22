"""Loudness of each table's race music in the game: python level_table.py id,id,... [--old] [--sec 56]
Prints id, LUFS of the main loop, LUFS with the final-lap layer, RMS, peak; adds them to out/levels_<new|old>.json. Game served at TT_BASE."""
import asyncio, json, os, re, subprocess, sys
import audio_render as A   # (its main() runs only as a script)
from playwright.async_api import async_playwright
ids = sys.argv[1].split(','); old = '--old' in sys.argv; sec = float(sys.argv[sys.argv.index('--sec') + 1]) if '--sec' in sys.argv else 56
def lufs(p):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-i', p, '-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return float(re.search(r'I:\s+(-?[0-9.]+) LUFS', r[r.rfind('Summary'):])[1])
async def main():
    os.makedirs(A.OUT, exist_ok=True); J = os.path.join(os.path.dirname(A.OUT), f'levels_{"old" if old else "new"}.json'); T = json.load(open(J)) if os.path.exists(J) else {}
    async with async_playwright() as p:
        b = await A.launch(p, ['--autoplay-policy=no-user-gesture-required']); pg = await b.new_page(); pg.set_default_timeout(600000)
        await pg.goto(A.BASE + '_dev/tools/'); await pg.evaluate('window.__v = Date.now()')
        for w in ids:
            r = []
            for tag, fin in (('main', 1e9), ('final', 0.05)):
                x = await pg.evaluate(A.JS, dict(kind='world', id=w, sec=sec, sr=A.SR, music=True, fx=False, synth=False, old=old, final=fin))
                f = os.path.join(A.OUT, f'lv_{w}_{tag}_{"old" if old else "new"}.wav'); A.write_wav(f, x['ch']); r.append(lufs(f))
            T[w] = dict(main=r[0], final=r[1], peak=round(A.db(max(c['peak'] for c in x['ch'])), 1)); print(f'{w:12} main {r[0]:6.1f}  final {r[1]:6.1f}  peak {T[w]["peak"]}', flush=True)
            json.dump(T, open(J, 'w'), indent=1)
        await b.close()
asyncio.run(main())
