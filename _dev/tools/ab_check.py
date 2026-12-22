"""Check the ?ab=1 button in a real race: python ab_check.py [world]   (game served at TT_BASE)
A table that is not in the pilot yet is marked as one inside the test page only, so its recorded and synthesised
music stand in for new and old."""
import asyncio, json, os, sys
from playwright.async_api import async_playwright
BASE = os.environ.get('TT_BASE', 'http://localhost:8123/')
WORLD = sys.argv[1] if len(sys.argv) > 1 else 'breakfast'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
ARGS = ['--autoplay-policy=no-user-gesture-required', '--ignore-gpu-blocklist'] + (['--use-angle=d3d11'] if os.name == 'nt' else [])
SNAP = """() => { const S = __tt.sound, R = S.race, p = R && R.player; const b = document.querySelector('#btn-ab');
  return { world: R && R.id, btn: b && b.textContent, shown: !!b && getComputedStyle(b).display !== 'none', old: S.old, player: p && p.constructor.name, running: p && p.running, final: p && p.final,
    since: p && +(S.ctx.currentTime - (p.t0 ?? 0)).toFixed(1), level: window.__an ? +window.__an().toFixed(1) : null, state: __tt.game.state, focus: document.activeElement.id }; }"""

async def main():
    async with async_playwright() as p:
        try: b = await p.chromium.launch(args=ARGS)
        except Exception: b = await p.chromium.launch(channel='msedge', args=ARGS)
        bad = []
        ctx = await b.new_context(**{**p.devices['Galaxy S24'], 'viewport': {'width': 780, 'height': 360}})
        async def race(q):
            pg = await ctx.new_page(); pg.set_default_timeout(120000)
            pg.on('pageerror', lambda e: bad.append(str(e)))
            pg.on('console', lambda m: bad.append(m.text) if m.type in ('error', 'warning') and 'GPU stall' not in m.text and 'favicon' not in m.text else None)
            await pg.goto(f'{BASE}?quality=low&world={WORLD}{q}')
            await pg.wait_for_selector('#screen-title.active')
            if q: await pg.evaluate(f"import('{BASE}js/samples.js').then((m) => m.PILOT.music.add('{WORLD}'))")
            await pg.tap('#btn-play'); await pg.wait_for_timeout(1500)
            await pg.evaluate("""() => { const S = __tt.sound, a = S.ctx.createAnalyser(); a.fftSize = 32768; S.musicIn.connect(a); const d = new Float32Array(32768);
                window.__an = () => { a.getFloatTimeDomainData(d); let s = 0; for (const x of d) s += x * x; return 10 * Math.log10(s / d.length + 1e-12); };
                const s = __tt.settings(); s.mode = 'race'; s.world = '%s'; s.laps = 5; s.slots = [{ type: 'touch' }, { type: 'cpu' }, { type: 'cpu' }, { type: 'cpu' }]; }""".replace('%s', WORLD))
            await pg.tap('#btn-start'); await pg.wait_for_function("__tt.game.state === 'race' && __tt.sound.race"); await pg.wait_for_timeout(2500)
            return pg
        pg = await race('')
        print('without ab ', json.dumps(await pg.evaluate(SNAP))); await pg.close()
        pg = await race('&ab=1')
        async def show(n): print(f'{n:11s}', json.dumps(await pg.evaluate(SNAP)))
        await show('start'); await pg.screenshot(path=os.path.join(OUT, 'ab_landscape.png'))
        await pg.tap('#btn-ab'); await pg.wait_for_timeout(1500); await show('tap -> old')
        await pg.tap('#btn-ab'); await pg.wait_for_timeout(1500); await show('tap -> new')
        for _ in range(7): await pg.tap('#btn-ab')
        await pg.wait_for_timeout(1500); await show('7 fast taps')
        await pg.evaluate('__tt.sound.finalLapReached()'); await pg.tap('#btn-ab'); await pg.wait_for_timeout(1500); await show('final, new')
        await pg.tap('#btn-pause'); await pg.wait_for_timeout(500); await show('paused')
        await pg.tap('#btn-ab'); await pg.wait_for_timeout(400); await show('tap paused')
        await pg.tap('#btn-resume'); await pg.wait_for_timeout(1500); await show('resumed')
        await pg.tap('#btn-sound'); await pg.wait_for_timeout(500); await pg.tap('#btn-ab'); await pg.tap('#btn-sound'); await pg.wait_for_timeout(1500); await show('mute+tap')
        await pg.set_viewport_size({'width': 360, 'height': 780}); await pg.wait_for_timeout(600); await pg.screenshot(path=os.path.join(OUT, 'ab_portrait.png'))
        print('errors:', len(bad), bad[:8]); await b.close()
asyncio.run(main())
