"""Serve the game to a phone: python _dev/tools/serve.py [port] [address]   (default 8123 127.0.0.1, this computer only;
0.0.0.0 opens it to the network, and the Windows firewall will ask)

Like `python -m http.server`, with four differences that matter on a phone: connections
queue up and are reused (the stock server queues 5, and the game's burst of small files then hits "connection
refused" and never starts), the browser asks for changes on every load
(no stale scripts after an edit), .js always has the right type (Windows' registry can say text/plain, which stops
modules), and dot folders such as .git and the raw recordings are not served.
"""
import functools, http.server, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

class Server(http.server.ThreadingHTTPServer):
    request_queue_size = 128

class Handler(http.server.SimpleHTTPRequestHandler):
    protocol_version = 'HTTP/1.1'
    timeout = 30  # idle kept-alive connections
    extensions_map = {**http.server.SimpleHTTPRequestHandler.extensions_map, '.js': 'text/javascript', '.mjs': 'text/javascript', '.mp3': 'audio/mpeg', '.woff2': 'font/woff2'}

    def send_head(self):
        parts = os.path.relpath(self.translate_path(self.path), ROOT).replace(os.sep, '/').split('/')
        if any(p.startswith('.') and p != '.' for p in parts) or parts[:3] == ['_dev', 'sound', 'raw']:
            self.send_error(404); return None
        return super().send_head()

    def end_headers(self):
        self.send_header('Cache-Control', 'no-cache')
        super().end_headers()

if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8123
    addr = sys.argv[2] if len(sys.argv) > 2 else '127.0.0.1'
    print(f'serving {ROOT} on {addr}:{port}', flush=True)
    Server((addr, port), functools.partial(Handler, directory=ROOT)).serve_forever()
