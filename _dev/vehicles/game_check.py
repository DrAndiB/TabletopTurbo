"""Race on one table per vehicle type, with the old and the new vehicles, and compare.
  python game_check.py <out dir> [--gpu nvidia|intel] [--only sports,...] [--size 1280x720] [--quality high] [--shots]
Checks page errors and that all cars end up in the same place; prints draw calls, triangles and the time to render a frame."""
import argparse, json, pathlib
from playwright.sync_api import sync_playwright
from compare import serve
TABLES = dict(sports='breakfast', rally='workshop', drifter='rooftop', formula='desk', truck='garden', suv='boardroom', monster='toybox', buggy='giza', rover='mars', boat='pirate', hover='vinyl', bumper='fouer', snowmobile='gingerbread', bob='mellerdall')
TIME = """async () => { const g = __tt.game, R = g.R, gl = R.renderer.getContext(), px = new Uint8Array(4); const one = () => { R.composer.render(); gl.readPixels(0, 0, 1, 1, gl.RGBA, gl.UNSIGNED_BYTE, px); };
  for (let i = 0; i < 20; i++) one(); const t = []; for (let i = 0; i < 90; i++) { const a = performance.now(); one(); t.push(performance.now() - a); } t.sort((a, b) => a - b); return +t[45].toFixed(2); }"""
ap = argparse.ArgumentParser(); ap.add_argument('out'); ap.add_argument('--gpu', default='nvidia'); ap.add_argument('--only'); ap.add_argument('--size', default='1280x720'); ap.add_argument('--quality', default='high'); ap.add_argument('--shots', action='store_true'); ap.add_argument('--sim', default='5'); ap.add_argument('--sets', default='old,new', help='old,old is the control'); a = ap.parse_args()
out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True); w, h = map(int, a.size.split('x')); srv, base = serve(); res = {}
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome', args=['--force_high_performance_gpu' if a.gpu == 'nvidia' else '--force_low_power_gpu'])
    for t, world in TABLES.items():
        if a.only and t not in a.only.split(','): continue
        r = res[t] = {}
        for k, s in zip(('old', 'new'), a.sets.split(',')):
            pg = b.new_page(viewport=dict(width=w, height=h)); err = []; pg.set_default_timeout(180000)
            pg.on('console', lambda m: err.append(m.text[:200]) if m.type in ('error', 'warning') and 'X4122' not in m.text and '404' not in m.text else None); pg.on('pageerror', lambda e: err.append('PAGE ' + str(e)[:200])); pg.on('response', lambda q: err.append(f'{q.status} {q.url}') if q.status >= 400 and 'favicon' not in q.url else None)
            pg.add_init_script("let q = 1, u = 7; const nx = (v) => v * 16807 % 2147483647; Math.random = () => (new Error().stack.includes('three.bundle') ? (u = nx(u)) : (q = nx(q))) / 2147483647;")
            pg.goto(f'{base}?test=1&autostart=1&world={world}&p=cpu,cpu,cpu,cpu&mode=race&quality={a.quality}&cars={s}'); pg.wait_for_function('window.__tt && window.__tt.ready')
            st = pg.evaluate(f'__tt.step({a.sim})'); pos = pg.evaluate('__tt.game.cars.map(e => [e.car.x, e.car.z, e.car.angle].map(v => +v.toFixed(3)))'); ms = pg.evaluate(TIME)
            if k == 'old': res['gpu'] = pg.evaluate("() => { const g = __tt.game.R.renderer.getContext(), e = g.getExtension('WEBGL_debug_renderer_info'); return g.getParameter(e.UNMASKED_RENDERER_WEBGL); }")
            if a.shots: pg.screenshot(path=str(out / f'game-{t}-{k}.png'))
            r[k] = dict(step=st, pos=pos, ms=ms, err=err); pg.close()
        o, n = r['old'], r['new']; print(f"{t:11}{world:12} same positions: {o['pos'] == n['pos']}  render ms {o['ms']:6} -> {n['ms']:6}  {json.dumps({k: [o['step'].get(k), n['step'].get(k)] for k in ('calls', 'triangles')}) if isinstance(o['step'], dict) else o['step']}  errors {n['err'] or 'none'}", flush=True)
    b.close()
print(res.get('gpu')); srv.shutdown()
