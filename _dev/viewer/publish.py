"""Copy the old/new viewer for the website: python publish.py WEBSITE_DIR   (to demos/tabletop-turbo-asset-viewer, unlisted)"""
import os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__)); GAME = os.path.dirname(os.path.dirname(HERE)); out = os.path.join(os.path.abspath(sys.argv[1]), 'demos', 'tabletop-turbo-asset-viewer')
if os.path.isdir(out): shutil.rmtree(out)
os.makedirs(out)
for d in ('js', 'vendor', 'models'): shutil.copytree(os.path.join(GAME, d), os.path.join(out, d))
os.makedirs(os.path.join(out, 'fonts')); [shutil.copy2(os.path.join(GAME, 'fonts', f), os.path.join(out, 'fonts')) for f in os.listdir(os.path.join(GAME, 'fonts'))]
for f in ('index.html', 'viewer.css', 'viewer.js', 'assets.js'):
    s = open(os.path.join(HERE, f), encoding='utf-8').read().replace('../../', './'); open(os.path.join(out, f), 'w', encoding='utf-8', newline='\n').write(s)
print(f'{out}: {sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(out) for f in fs) / 1e6:.1f} MB')
