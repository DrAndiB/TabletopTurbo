"""Old left, new right, labelled.  python sidebyside.py <out.jpg> <title> <image dir> <view,view> <type,type>
Images come from compare.py (<type>-<set>-<view>.png) or, with view "game", from game_check.py --shots (game-<type>-<set>.png)."""
import pathlib, sys
from PIL import Image, ImageDraw, ImageFont
out, title, src, views, types = sys.argv[1:6]; src = pathlib.Path(src); W, G = 900, 12
NAMES = dict(sports='Sports car', rally='Rally car', drifter='Drifter', formula='Formula car', truck='Pickup truck', suv='SUV', monster='Monster truck', buggy='Buggy',
             rover='Mars rover', boat='Boat', hover='Hovercraft', bumper='Bumper car', snowmobile='Snowmobile', bob='Bobsleigh')
font = lambda n, b=True: ImageFont.truetype('segoeuib.ttf' if b else 'segoeui.ttf', n)
def load(t, s, v):
    im = Image.open(src / (f'game-{t}-{s}.png' if v == 'game' else f'{t}-{s}-{v}.png')).convert('RGB'); return im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
rows = [(t, [[load(t, s, v) for s in ('old', 'new')] for v in views.split(',')]) for t in types.split(',')]
H = 150 + sum(70 + sum(r[0].height + G for r in rs) for _, rs in rows); im = Image.new('RGB', (2 * W + 3 * G, H), '#f4f1ea'); d = ImageDraw.Draw(im)
d.text((G + 8, 12), title, font=font(50), fill='#222'); y = 80
for i, s in enumerate(('OLD', 'NEW')): d.text((G + 8 + i * (W + G), y), s, font=font(46), fill=('#8a8a8a', '#c2410c')[i])
y = 150
for t, rs in rows:
    d.text((G + 8, y + 8), NAMES[t], font=font(40), fill='#222'); y += 70
    for r in rs:
        for i, c in enumerate(r): im.paste(c, (G + i * (W + G), y))
        y += r[0].height + G
im.save(out, quality=90); print(out, im.size)
