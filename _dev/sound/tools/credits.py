"""Write <game>/audio/CREDITS.md from the raw/*/<id>.json metadata of every recording the game uses.
usage: python -E credits.py GAME_DIR

Only two kinds of recording pass: CC0, and our own. An own recording lies in raw/own/ with a hand-written
<name>.json: {"id": "own/ceramic", "title": "...", "user": "who recorded it", "license": "own recording"}."""
import glob, json, os, re, sys
import hits, liquids, shots
LAB = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
game = sys.argv[1]
meta = {}
for f in glob.glob(os.path.join(LAB, 'raw', '*', '*.json')):
    d = json.load(open(f, encoding='utf-8'))
    d['own'] = os.path.basename(os.path.dirname(f)) == 'own' and d.get('license') == 'own recording'
    meta[f"own/{os.path.splitext(os.path.basename(f))[0]}" if d['own'] else str(d['id'])] = d

# which source ids went into which file
ENG = {'sports': [669623], 'formula': [481726], 'rally': [141459], 'truck': [487152], 'monster': [213977], 'suv': [748027],
       'boat': [637744], 'hover': [162251], 'snowmobile': [560870], 'rover': [824119], 'bumper': [846905],
       'drifter': [496171], 'buggy': [331707], 'bob': [558792],
       'mower': [371454], 'magnet': [613565, 846905], 'duck': [437637], 'mouse': [698991]}
NEW_MUSIC = ['the menu theme', 'the jingles', 'Opening Night', 'Ten-Pin Drift', 'Robo Rumble', 'Switchback Pass', 'Neon Rooftop', 'Vinyl Frenzy', 'Sushi Express', 'Butter Slide',
             'Giza Sandpit', 'Nile Cruise', "Pharaoh's Tomb", 'Sandstorm Valley', 'Dino Dash', 'Castle Siege', 'Pirate Cove', 'Eruption!',
             'Slipper Sprint', 'Boxemännchen Bakery', 'Am Himmelsland', 'Kinnekswiss on Ice', 'Viichten Advent', "Barbara's Gallery", 'Beemchen Circuit',
             'Midnight Träipen', 'Findel Freight', 'Rout Bréck Rush', 'Mëllerdall Icefall', 'Stroke of Midnight',
             'Long Grass', 'Fridge Door', 'Duck Triathlon', 'The Big Cheese']
files = {f'eng/{k}.mp3': v for k, v in ENG.items()}
files.update({'amb/breakfast-room.mp3': [413852], 'amb/breakfast-window.mp3': [608154], 'amb/breakfast-fx.mp3': [565723, 848942, 665189, 181718]})
src = open(os.path.join(LAB, 'tools', 'amb.py'), encoding='utf-8').read()
A = json.load(open(os.path.join(LAB, 'work', 'amb.json'), encoding='utf-8'))
body = src[src.index('def W():'):src.index('def build(')]
for w, a in A.items():
    blk = body[re.search(rf"'{w}': (?:lambda: )?dict\(", body).start():]; blk = blk[:blk.index("\n    '", 10) if "\n    '" in blk[10:] else len(blk)]
    beds = re.search(r'beds=\[(.*?)\],\n', blk, re.S).group(1)
    for k, m in enumerate(re.finditer(r'\((\d+),', beds)): files[f'amb/{w}-bed{k + 1}.mp3'] = [int(m.group(1))]
    fx = blk[blk.index('fx='):] if 'fx=' in blk else ''
    ids = [int(x) for x in re.findall(r'(?:loud|spans|hits)\((\d+)', fx)]
    if ids: files[f'amb/{w}-fx.mp3'] = list(dict.fromkeys(ids))

files.update({f: [s if s.startswith('own/') else s.split('/')[1] for s in ids] for f, ids in {**hits.sources(), **liquids.sources(), **shots.sources()}.items()})  # recorded hits, driving through liquids

out = ['# Sound credits', '',
       'Recordings: Freesound previews released under CC0 1.0 (public domain dedication). Credit is not required by the',
       'licence; it is given here with thanks. Edited (cut, looped, filtered, levelled) for Tabletop Turbo.', '']
for f in sorted(files, key=lambda f: (not f.startswith('eng'), f)):
    if not os.path.exists(os.path.join(game, 'audio', f)): continue
    out.append(f'- `{f}`')
    for i in files[f]:
        d = meta.get(str(i))
        if d and d['own']: out.append(f"  - {d['title']}, recorded by {d['user']} for Tabletop Turbo"); continue
        if str(i).startswith('own/'): raise SystemExit(f'own recording without its json: {i}')
        if not d: out.append(f'  - Freesound sound {i} — https://freesound.org/s/{i}/'); continue
        t = re.sub(r'^Freesound - ', '', d['title']); t = re.sub(r' by [^ ]+$', '', t)
        out.append(f"  - {t} by {d['user']} — {d['url']} ({d['license']})")
        if 'publicdomain/zero' not in d['license']: raise SystemExit(f'not CC0: {i}')
out += ['', '# Music credits', '', 'All music is original, composed for Tabletop Turbo: the menu theme, the jingles and one piece per table.', '',
        '- Played by MuseScore 4 (https://musescore.org) with Muse Sounds (https://www.musehub.com) and its basic sound set, by',
        '  Surge XT (https://surge-synthesizer.github.io, its own patches) and with instruments of the Versilian Community Sample',
        '  Library (CC0 1.0, https://github.com/sgossner/VCSL):', '  ' + ', '.join(NEW_MUSIC) + '.',
        '- Played by FluidSynth with the GeneralUser GS SoundFont v2.0.3 by S. Christian Collins',
        '  (https://www.schristiancollins.com), whose licence allows its use in music production, including commercial use:',
        '  the other tables.', '']
open(os.path.join(game, 'audio', 'CREDITS.md'), 'w', encoding='utf-8').write('\n'.join(out))
print(len(files), 'files credited')
