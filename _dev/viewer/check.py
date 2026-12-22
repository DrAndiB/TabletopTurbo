"""Open the viewer as a phone (upright and sideways), go through every entry, take pictures: python check.py URL_OR_DIR OUT_DIR"""
import functools, http.server, pathlib, sys, threading
from playwright.sync_api import sync_playwright
src, out = sys.argv[1], pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True); url = src
class H(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, '.js': 'text/javascript'}
    def log_message(self, *a): pass
if not src.startswith('http'):
    class S(http.server.ThreadingHTTPServer): request_queue_size = 128
    srv = S(('127.0.0.1', 0), functools.partial(H, directory=src)); threading.Thread(target=srv.serve_forever, daemon=True).start(); url = f'http://127.0.0.1:{srv.server_address[1]}/'
with sync_playwright() as p:
    b = p.chromium.launch(channel='chrome')
    for name, w, h in (('up', 412, 915), ('side', 915, 412)):
        cx = b.new_context(viewport=dict(width=w, height=h), device_scale_factor=2, has_touch=True, is_mobile=True); pg = cx.new_page(); err = []
        pg.on('console', lambda m: err.append(m.text[:200]) if m.type in ('error', 'warning') and 'X4122' not in m.text else None); pg.on('pageerror', lambda e: err.append('PAGE ' + str(e)[:300])); pg.on('response', lambda q: err.append(f'{q.status} {q.url}') if q.status >= 400 and 'favicon' not in q.url else None)
        pg.goto(url); pg.wait_for_function("window.__viewer && document.querySelector('#busy').hidden", timeout=60000); pg.evaluate('__viewer.S.spin = false; __viewer.S.az = .62')
        for i, t in enumerate(pg.evaluate('__viewer.ASSETS.map(a => a.id)')):
            pg.evaluate('(i) => __viewer.load(__viewer.ASSETS[i])', i); pg.wait_for_function("document.querySelector('#busy').hidden", timeout=60000); pg.wait_for_timeout(250); pg.screenshot(path=str(out / f'{name}-{t}.png'))
        pg.tap('[data-mode=slide]'); pg.wait_for_timeout(300); pg.screenshot(path=str(out / f'{name}--slide.png'))
        pg.tap('[data-mode=side]'); pg.tap('#race'); pg.wait_for_timeout(300); pg.screenshot(path=str(out / f'{name}--race.png')); print(name, 'errors:', err or 'none'); cx.close()
    b.close()
