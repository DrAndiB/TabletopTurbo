"""Write an unlisted test copy of the game with the Blender cars for the website: python publish_test.py WEBSITE_DIR
Goes to demos/tabletop-turbo-vehicles-test, next to the live game. It differs from the game like this: search engines are told to stay
away, ?cars=switch (the old/new button) is on by itself, saved data has its own names (the site shares one store), and the
audio is loaded from the live game's folder."""
import os, re, shutil, sys
GAME = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); site = os.path.abspath(sys.argv[1]); out = os.path.join(site, 'demos', 'tabletop-turbo-vehicles-test'); live = os.path.join(site, 'demos', 'tabletop-turbo')
missing = [r for r in (os.path.relpath(os.path.join(d, f), GAME) for d, _, fs in os.walk(os.path.join(GAME, 'audio')) for f in fs) if not os.path.exists(os.path.join(live, r)) and not r.endswith('.md')]
assert not missing, ('not in the live game', missing[:5])
if os.path.isdir(out): shutil.rmtree(out)
for d in ('js', 'css', 'fonts', 'img', 'vendor', 'models'): shutil.copytree(os.path.join(GAME, d), os.path.join(out, d))
shutil.copy2(os.path.join(GAME, 'index.html'), out)
def edit(name, pairs):
    p = os.path.join(out, *name.split('/')); s = open(p, encoding='utf-8', newline='').read()
    for a, b in pairs:
        s, n = re.subn(a, lambda m: b, s); assert n, (name, a)
    open(p, 'w', encoding='utf-8', newline='').write(s)
edit('js/samples.js', [(r"new URL\('\.\./audio/', import\.meta\.url\)", "new URL('../../tabletop-turbo/audio/', import.meta.url)")])
for f in os.listdir(os.path.join(out, 'js')):
    p = os.path.join(out, 'js', f)
    if f.endswith('.js'):
        s = open(p, encoding='utf-8', newline='').read()
        if "'tabletop-turbo." in s: open(p, 'w', encoding='utf-8', newline='').write(s.replace("'tabletop-turbo.", "'tabletop-turbo-cars."))
edit('index.html', [(r'<title>.*?</title>', '<title>Tabletop Turbo: vehicle test</title><meta name="robots" content="noindex">\n'
     "<script>if (!new URLSearchParams(location.search).has('cars')) history.replaceState(null, '', '?cars=switch' + location.search.replace('?', '&') + location.hash);</script>"),
     (r'<link rel="canonical"[^>]*>\s*', ''), (r'<meta (?:property="og:|name="twitter:|name="description")[^>]*>\s*', '')])
print(f'{out}: {sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(out) for f in fs) / 1e6:.1f} MB')
