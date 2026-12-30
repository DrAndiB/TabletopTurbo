"""Photograph vehicles in the showroom.  python compare.py <out dir> [--types a,b] [--sets old,new] [--views front,rear] [--size 900x600] [--color 0] [--scale 1]
Writes <type>-<set>-<view>.png and prints meshes, triangles and size of each vehicle."""
import argparse, functools, http.server, json, pathlib, threading
from playwright.sync_api import sync_playwright
ROOT = pathlib.Path(__file__).resolve().parents[2]
ALL = 'sports,rally,drifter,formula,truck,suv,monster,buggy,rover,boat,hover,bumper,snowmobile,bob,mower,magnet,duck,mouse'

class H(http.server.SimpleHTTPRequestHandler):
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, '.js': 'text/javascript'}
    def log_message(self, *a): pass
    def end_headers(self): self.send_header('Cache-Control', 'no-store'); super().end_headers()
class S(http.server.ThreadingHTTPServer):
    request_queue_size = 128
    def handle_error(self, *a): pass      # a page closed while it was still loading

def serve():
    s = S(('127.0.0.1', 0), functools.partial(H, directory=str(ROOT))); threading.Thread(target=s.serve_forever, daemon=True).start()
    return s, f'http://127.0.0.1:{s.server_address[1]}/'

if __name__ == '__main__':
    ap = argparse.ArgumentParser(); ap.add_argument('out'); ap.add_argument('--types', default=ALL); ap.add_argument('--sets', default='old,new'); ap.add_argument('--views', default='front,rear')
    ap.add_argument('--size', default='900x600'); ap.add_argument('--color', default='0'); ap.add_argument('--scale', type=float, default=1); ap.add_argument('--dist', type=float, default=1)
    a = ap.parse_args(); out = pathlib.Path(a.out); out.mkdir(parents=True, exist_ok=True); w, h = (int(int(v) * a.scale) for v in a.size.split('x')); srv, base = serve(); err = []
    with sync_playwright() as p:
        b = p.chromium.launch(channel='chrome', args=['--force_high_performance_gpu']); pg = b.new_page(viewport=dict(width=w, height=h))
        pg.on('console', lambda m: err.append(m.text) if m.type in ('error', 'warning') else None); pg.on('pageerror', lambda e: err.append(str(e)))
        pg.goto(base + '_dev/vehicles/showroom.html'); pg.wait_for_function('window.ready', timeout=30000)
        for i, t in enumerate(a.types.split(',')):
            for s in a.sets.split(','):
                for v in a.views.split(','):
                    c = i % 4 if a.color == 'mix' else int(a.color)
                    r = pg.evaluate('o => shoot(o)', dict(type=t, set=s, view=v, w=w, h=h, color=c, dist=a.dist)); pg.locator('canvas').screenshot(path=str(out / f'{t}-{s}-{v}.png'))
                print(json.dumps(r))
        b.close()
    srv.shutdown(); print('errors:', err or 'none')
