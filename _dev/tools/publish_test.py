"""Write an unlisted test copy of the game for the website: python publish_test.py WEBSITE_DIR [folder]
Default folder: demos/tabletop-turbo-sound-test, next to the live game (inside it, the normal publishing would delete it).

The copy differs from the game in four ways: search engines are told to stay away, ?ab=1 is on by itself, saved data has its own
names (the site shares one store, so test races must not touch real records), and only audio files the live copy doesn't have,
or has in another version, are copied: the rest is loaded from ../tabletop-turbo/audio/."""
import filecmp, json, os, re, shutil, sys
GAME = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
site = os.path.abspath(sys.argv[1]); out = os.path.join(site, *(sys.argv[2] if len(sys.argv) > 2 else 'demos/tabletop-turbo-sound-test').split('/'))
live = os.path.join(site, 'demos', 'tabletop-turbo')
assert os.path.isdir(os.path.join(live, 'audio')), 'no live game in ' + site
assert os.path.abspath(out) != os.path.abspath(live) and os.path.basename(out).startswith('tabletop-turbo-')
for d in os.listdir(out) if os.path.isdir(out) else []:  # (the listening page in samples/ stays)
    p = os.path.join(out, d)
    if d != 'samples': shutil.rmtree(p) if os.path.isdir(p) else os.remove(p)
os.makedirs(out, exist_ok=True)
for d in ('js', 'css', 'fonts', 'img', 'models', 'vendor'): shutil.copytree(os.path.join(GAME, d), os.path.join(out, d))
own = []
for r, _, fs in os.walk(os.path.join(GAME, 'audio')):
    for f in fs:
        p = os.path.join(r, f); rel = os.path.relpath(p, os.path.join(GAME, 'audio')).replace(os.sep, '/'); q = os.path.join(live, 'audio', *rel.split('/'))
        if rel == 'CREDITS.md' or not os.path.exists(q) or not filecmp.cmp(p, q, shallow=False):
            t = os.path.join(out, 'audio', *rel.split('/')); os.makedirs(os.path.dirname(t), exist_ok=True); shutil.copy2(p, t)
            if rel != 'CREDITS.md': own.append(rel)
def edit(name, pairs):
    p = os.path.join(out, *name.split('/')); s = open(p, encoding='utf-8', newline='').read()
    for a, b in pairs:
        s, n = re.subn(a, lambda m: b, s); assert n, (name, a)
    open(p, 'w', encoding='utf-8', newline='').write(s)
edit('js/samples.js', [(r"const BASE = new URL\('\.\./audio/', import\.meta\.url\)\.href;",
    f"const OWN = new Set({json.dumps(own)}); // test copy: everything else comes from the live game\n"
    "const at = (src) => new URL((OWN.has(src) ? '../audio/' : '../../tabletop-turbo/audio/') + src, import.meta.url).href;"), (r'BASE \+ src', 'at(src)')])
for f in os.listdir(os.path.join(out, 'js')):
    p = os.path.join(out, 'js', f)
    if f.endswith('.js'):
        s = open(p, encoding='utf-8', newline='').read()
        if "'tabletop-turbo." in s: open(p, 'w', encoding='utf-8', newline='').write(s.replace("'tabletop-turbo.", "'tabletop-turbo-test."))
shutil.copy2(os.path.join(GAME, 'index.html'), out)
edit('index.html', [(r'<title>.*?</title>', '<title>Tabletop Turbo: sound test</title><meta name="robots" content="noindex">\n'
     "<script>if (!new URLSearchParams(location.search).has('ab')) history.replaceState(null, '', '?ab=1' + location.search.replace('?', '&') + location.hash);</script>"),
     (r'<link rel="canonical"[^>]*>\s*', ''), (r'<meta (?:property="og:|name="twitter:|name="description")[^>]*>\s*', '')])
n = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(out) for f in fs)
print(f'{out}: {n / 1e6:.1f} MB, own audio: {own}')
