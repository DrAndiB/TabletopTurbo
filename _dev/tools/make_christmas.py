"""Write christmas.html (the Christmas edition) from index.html. Run it after every change to index.html.
usage (from the repository root): python _dev/tools/make_christmas.py"""
import os
root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
s = open(os.path.join(root, 'index.html'), encoding='utf-8').read()
DESC = ('Tabletop Turbo, Christmas edition: tiny toy cars race across Luxembourg tables through the festive season, '
        'from Kleeschen on 6 December to the Christmas markets, Christmas Eve and New Year. Up to four players on one '
        'keyboard, plus gamepads, touch and computer drivers.')
def rep(a, b, n=1):
    global s
    assert s.count(a) == n, a
    s = s.replace(a, b)
rep('<html lang="en">', '<html lang="en" data-edition="xmas">')
rep('<title>Tabletop Turbo: Andreas Braun</title>', '<title>Tabletop Turbo, Christmas edition: Andreas Braun</title>')
a = s.index('<meta name="description" content="'); b = s.index('">', a)
s = s[:a] + f'<meta name="description" content="{DESC}' + s[b:]
rep('<link rel="canonical" href="https://andreasbraun.lu/demos/tabletop-turbo/">', '<link rel="canonical" href="https://andreasbraun.lu/demos/tabletop-turbo/christmas.html">')
rep('<meta property="og:title" content="Tabletop Turbo">', '<meta property="og:title" content="Tabletop Turbo: Christmas edition">')
a = s.index('<meta property="og:description" content="'); b = s.index('">', a)
s = s[:a] + '<meta property="og:description" content="Toy cars on Luxembourg tables, from Kleeschen to New Year. Up to four players on one keyboard.' + s[b:]
rep('<meta property="og:url" content="https://andreasbraun.lu/demos/tabletop-turbo/">', '<meta property="og:url" content="https://andreasbraun.lu/demos/tabletop-turbo/christmas.html">')
rep('img/og.jpg', 'img/og-xmas.jpg')
rep('<meta name="theme-color" content="#1f1a17">', '<meta name="theme-color" content="#1b2a3a">')
rep('<h1 class="logo"><span class="l1">Tabletop</span><span class="l2">Turbo</span></h1>',
    '<h1 class="logo"><span class="l1">Tabletop</span><span class="l2">Turbo</span></h1>\n    <p class="edition-tag">Christmas edition <span>· Lëtzebuerg</span></p>')
rep('<p class="tagline">Tiny cars, big furniture. Up to four drivers on one keyboard. Fall off the screen and you\'re out.</p>',
    '<p class="tagline">Toy cars on Luxembourg tables, from Kleeschen to New Year. Up to four drivers on one keyboard.</p>')
rep('<section id="screen-title" class="screen">', '<section id="screen-title" class="screen">\n  <div class="snow" aria-hidden="true"></div>')
rep('<div id="boot"><div class="boot-car"></div><p>Setting the table…</p></div>', '<div id="boot"><div class="boot-car"></div><p>Laying the Christmas table…</p></div>')
open(os.path.join(root, 'christmas.html'), 'w', encoding='utf-8').write(s)
print('christmas.html written')
