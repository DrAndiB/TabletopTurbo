"""Gudde Rutsch! (the Luxembourg Christmas racer built on Tabletop Turbo).

  python _dev/tools/make_gudde_rutsch.py              writes gudde-rutsch.html from index.html (run after every
                                                      change to index.html)
  python _dev/tools/make_gudde_rutsch.py --dist DIR   also assembles the standalone game in DIR: its page as
                                                      index.html, only its own tables (js/worlds/index-xmas.js
                                                      becomes js/worlds/index.js), models, thumbnails and sound files
  ... --dist DIR --public                             the same for the public website: without the five taps on
                                                      the logo that open every cup early
"""
import os, re, shutil, subprocess, sys
root = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
URL = 'https://andreasbraun.lu/demos/gudde-rutsch/'
DESC = ('Gudde Rutsch! The Luxembourg Christmas racer: toy cars slide across Luxembourg tables through the festive '
        'season, from Kleeschen on 6 December to the Christmas markets, Christmas Eve and New Year. A new cup opens '
        'each week in December. Keyboard, gamepad and touch, up to four players.')
s = open(os.path.join(root, 'index.html'), encoding='utf-8').read()
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, a
    s = s.replace(a, b)
def attr(start, value):
    global s
    a = s.index(start); b = s.index('">', a)
    s = s[:a] + start + value + s[b:]
rep('<html lang="en">', '<html lang="en" data-edition="xmas" data-early-tap>')
rep('<title>Tabletop Turbo: Andreas Braun</title>', '<title>Gudde Rutsch! The Luxembourg Christmas racer</title>')
attr('<meta name="description" content="', DESC)
rep('<link rel="canonical" href="https://andreasbraun.lu/demos/tabletop-turbo/">', f'<link rel="canonical" href="{URL}">')
rep('<meta property="og:title" content="Tabletop Turbo">', '<meta property="og:title" content="Gudde Rutsch!">')
attr('<meta property="og:description" content="', 'The Luxembourg Christmas racer: toy cars slide from Kleeschen to New Year. A new cup each week in December.')
rep('<meta property="og:url" content="https://andreasbraun.lu/demos/tabletop-turbo/">', f'<meta property="og:url" content="{URL}">')
s = s.replace('https://andreasbraun.lu/demos/tabletop-turbo/img/og.jpg', URL + 'img/og-xmas.jpg').replace('img/og.jpg', 'img/og-xmas.jpg')
rep('<meta name="theme-color" content="#1f1a17">', '<meta name="theme-color" content="#14233a">')
rep('<h1 class="logo"><span class="l1">Tabletop</span><span class="l2">Turbo</span></h1>',
    '<h1 class="logo"><span class="l1" data-copy="title.line1">Gudde</span> <span class="l2" data-copy="title.line2">Rutsch!</span></h1>\n'
    '    <p class="edition-tag" data-copy="title.tag">The Luxembourg Christmas racer</p>')
rep('<p class="tagline">Tiny cars, big furniture. Up to four drivers on one keyboard. Fall off the screen and you\'re out.</p>',
    '<p class="tagline" data-copy="title.tagline">Toy cars slide across Luxembourg tables, from Kleeschen to New Year\'s Eve.</p>')
rep('<p class="small back"><a href="https://andreasbraun.lu/demos/">← Back to the demos on andreasbraun.lu</a></p>',
    '<p class="small back" data-copy="title.back"><a href="https://andreasbraun.lu/demos/">← Back to the demos on andreasbraun.lu</a></p>\n'
    '    <p class="small credit" data-copy="title.credit">Built on Tabletop Turbo</p>')
rep('<section id="screen-title" class="screen">', '<section id="screen-title" class="screen">\n  <div class="snow" aria-hidden="true"></div>')
rep('<div id="hud"', '<div id="snowfall" class="snow" aria-hidden="true"></div>\n<div id="hud"')
rep('<div id="boot"><div class="boot-car"></div><p>Setting the table…</p></div>', '<div id="boot"><div class="boot-car"></div><p>Laying the Christmas table…</p></div>')
open(os.path.join(root, 'gudde-rutsch.html'), 'w', encoding='utf-8').write(s)
print('gudde-rutsch.html written')

if '--dist' in sys.argv:
    dist = os.path.abspath(sys.argv[sys.argv.index('--dist') + 1])
    if os.path.isdir(dist): shutil.rmtree(dist)
    os.makedirs(dist)
    W = os.path.join(root, 'js', 'worlds')
    # the world files Gudde Rutsch! needs: what index-xmas.js imports, followed through their own imports
    need, todo = set(), ['index-xmas.js']
    while todo:
        f = todo.pop()
        if f in need: continue
        need.add(f)
        for m in re.findall(r"from '\./([\w-]+\.js)'", open(os.path.join(W, f), encoding='utf-8').read()): todo.append(m)
    tables = [f[:-3] for f in need]
    src = open(os.path.join(root, 'js', 'samples.js'), encoding='utf-8').read()
    def copy(rel, to=None):
        d = os.path.join(dist, to or rel); os.makedirs(os.path.dirname(d), exist_ok=True); shutil.copyfile(os.path.join(root, rel), d)
    copy('gudde-rutsch.html', 'index.html')
    if '--public' in sys.argv:
        # the public site: no hidden gesture that opens the cups before their dates
        ip = os.path.join(dist, 'index.html'); h = open(ip, encoding='utf-8').read()
        assert h.count(' data-early-tap') == 1
        open(ip, 'w', encoding='utf-8').write(h.replace(' data-early-tap', ''))
    tracked = subprocess.run(['git', 'ls-files', '--cached', '--others', '--exclude-standard'], cwd=root, capture_output=True, text=True).stdout.split()
    extra = [f for f in os.listdir(os.path.join(root, 'img')) if f.endswith('.jpg')]
    for f in tracked + ['img/' + f for f in extra]:
        if f.startswith(('css/', 'fonts/', 'vendor/', 'text/', 'audio/eng/')) or f == 'audio/CREDITS.md': copy(f)
        elif f.startswith('js/') and not f.startswith('js/worlds/'): copy(f)
        elif f.startswith('js/worlds/') and os.path.basename(f) in need and f != 'js/worlds/index-xmas.js': copy(f)
        elif f.startswith('img/') and (os.path.basename(f)[:-4] in tables or f == 'img/og-xmas.jpg'): copy(f)
    copy('js/worlds/index-xmas.js', 'js/worlds/index.js')
    # models: the objects of its tables (loadProps('<table> xmas')) and the vehicles they are raced in
    srcs = {f: open(os.path.join(W, f), encoding='utf-8').read() for f in need}
    models = {f'{n}.props' for t in srcs.values() for m in re.findall(r"loadProps\('([\w -]+)'", t) for n in m.split()}
    models |= {f'{v}.car' for t in srcs.values() for v in re.findall(r"^  vehicle: '(\w+)'", t, re.M)}
    for m in sorted(models):
        if os.path.exists(os.path.join(root, 'models', m)): copy('models/' + m)
        else: print('no model file', m)
    # recordings: the menu theme, the jingles, the hits, and per table its own or the ones it borrows (`sound: '<id>'`),
    # its skid and the liquids it has
    for f in ('music/menux.mp3', 'music/fanfare.mp3', 'fx/hits.mp3'): copy('audio/' + f)
    for t in tables:
        w = open(os.path.join(W, t + '.js'), encoding='utf-8').read(); m = re.search(r"sound: '([\w-]+)'", w)
        a = src.find(f"\n  {m.group(1) if m else t}: {{", src.index('export const WORLDS'))
        if a < 0: print('no recorded sound', t); continue  # (xmas-kit.js is no table)
        b = src.index('\n  },', a)
        block = src[a:b]
        files = set(re.findall(r"'((?:amb|music)/[\w-]+\.mp3)'", block)) | {f'fx/skid-{k}.mp3' for k in re.findall(r"skid: '(\w+)'", block)}
        files |= {f'fx/liquid-{k}.mp3' for q in re.findall(r"liquid: ([^,}]+)", w) for k in re.findall(r"'(\w+)'", q)} - {'fx/liquid-sticky.mp3'}
        for sid in re.findall(r"song\('([\w-]+)'", block): files |= {f'music/{sid}.mp3', f'music/{sid}-final.mp3'}
        for f in files:
            if os.path.exists(os.path.join(root, 'audio', f)): copy('audio/' + f)
    n = sum(len(fs) for _, _, fs in os.walk(dist)); size = sum(os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(dist) for f in fs)
    print(f'{dist}: {n} files, {size / 1e6:.1f} MB')
