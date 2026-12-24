"""Is it quiet behind the menus? A race runs behind the title, the lobby and the controls: it is seen, not heard.
usage: python menu_quiet.py [world] [seconds]      (game served at TT_BASE)
Listens to the effects bus: silent on every menu, the button click and the menu music sound, effects are back in a race, and
silent again after quitting to the menu. `wanted`: how many effects the race behind the menu asked for in that time."""
import asyncio, os, sys
from playwright.async_api import async_playwright
BASE = os.environ.get('TT_BASE', 'http://localhost:8123/'); WORLD = sys.argv[1] if len(sys.argv) > 1 else 'toybox'; SECS = int(sys.argv[2]) if len(sys.argv) > 2 else 25
ARGS = ['--autoplay-policy=no-user-gesture-required', '--ignore-gpu-blocklist'] + (['--use-angle=d3d11'] if os.name == 'nt' else [])
TAP = """() => { const S = __tt.sound; if (!S.ctx) return false; if (window.__m) return true; const an = (n) => { const a = S.ctx.createAnalyser(); a.fftSize = 32768; n.connect(a); return a; }, A = { sfx: an(S.sfx), music: an(S.musicIn) }, b = new Float32Array(32768);
  window.__m = { sfx: 0, music: 0, wanted: 0 }; setInterval(() => { for (const k in A) { A[k].getFloatTimeDomainData(b); for (const v of b) __m[k] = Math.max(__m[k], Math.abs(v)); } }, 150);
  for (const f of ['bump', 'crunch', 'land', 'splash', 'fall', 'tone', 'noiseBurst', 'whoosh', 'turbo']) { const o = S[f].bind(S); S[f] = (...a) => { __m.wanted++; return o(...a); }; } return true; }"""
async def main():
    async with async_playwright() as p:
        try: b = await p.chromium.launch(args=ARGS)
        except Exception: b = await p.chromium.launch(channel='msedge', args=ARGS)
        pg = await b.new_page(viewport={'width': 900, 'height': 460}); pg.set_default_timeout(120000); bad = []; pg.on('pageerror', lambda e: bad.append(str(e)[:200]))
        async def listen(what, sec):
            await pg.wait_for_timeout(1200); await pg.evaluate('() => { __m.sfx = __m.music = __m.wanted = 0; }'); await pg.wait_for_timeout(int(sec * 1000))
            r = await pg.evaluate("() => ({ ...__m, screen: document.body.dataset.screen, state: __tt.game.state })"); print(f"{what:34s} screen {r['screen']:9s} {r['state']:9s} effects {r['sfx']:.4f}  music {r['music']:.3f}  wanted {r['wanted']}"); return r
        await pg.goto(f'{BASE}?quality=low&world={WORLD}'); await pg.wait_for_selector('#screen-title.active'); await pg.wait_for_function("__tt.game.state === 'attract'")
        await pg.mouse.click(5, 5); await pg.wait_for_function(TAP); t = await listen('title', SECS)
        await pg.click('#btn-play'); l = await listen('lobby', SECS)
        await pg.evaluate('() => { __m.sfx = 0; __tt.sound.click(); }'); await pg.wait_for_timeout(500); c = await pg.evaluate('__m.sfx'); print(f'button click: effects {c:.4f}')
        await pg.evaluate("(w) => { const s = __tt.settings(); s.mode = 'race'; s.laps = 3; s.world = w; s.slots = [0, 1, 2, 3].map(() => ({ type: 'cpu' })); }", WORLD)
        await pg.click('#btn-start'); await pg.wait_for_function("__tt.game.state === 'race'"); r = await listen('race', 15)
        await pg.click('#btn-pause'); await pg.click('#btn-quit'); await pg.wait_for_function("__tt.game.state === 'attract'"); q = await listen('back in the lobby', SECS)
        ok = max(t['sfx'], l['sfx'], q['sfx']) == 0 and t['wanted'] + l['wanted'] + q['wanted'] > 0 and min(t['music'], l['music'], q['music']) > .01 and c > .005 and r['sfx'] > .02
        print('OK' if ok and not bad else 'FAILED', bad); await b.close()
asyncio.run(main())
