# Sound lab

How the recorded sound in `audio/` was made: original music composed in Python as MIDI and rendered with
FluidSynth, and CC0 recordings from Freesound cut into engine loops, background beds and one-shots.
The finished files and their numbers (loop lengths, cut points, levels) live in `audio/` and `js/samples.js`;
this folder is only needed to change or remake them. The credits are in `audio/CREDITS.md`.

## Setup (Windows, as used)

- Python 3 with `pip install --user numpy scipy soundfile pyloudnorm mido playwright`
- ffmpeg on PATH (or `FFMPEG=...`), e.g. `winget install Gyan.FFmpeg`
- FluidSynth 2.6.1 and the GeneralUser GS 2.0.3 SoundFont. `tools/mus.py` looks in `~\tools\fluidsynth\...` and
  `~\tools\soundfonts\GeneralUser-GS.sf2`; set `FLUIDSYNTH` and `SF2` to use other places.
- Headless Edge for `render.py` and `test_game.py` (Playwright). On Windows it needs `--use-angle=d3d11` for WebGL.

Run the scripts from this folder with `python -E -P`.

## Music

- `scores/<world>.py` is one piece per table, `scores/menu.py` the menu theme; `tools/compose_breakfast.py` is the
  Breakfast piece (the pilot). They build on `tools/song.py` (chord charts, accompaniment figures, key check,
  stem mix) and `tools/mus.py` (MIDI writing, FluidSynth render).
- `python -E -P scores/garden.py` renders to `work/music/garden/` (main loop, final-lap layer, previews);
  add `--encode ../..` to write `audio/music/garden.mp3` and `garden-final.mp3` into the game.
- If the loop length changes, update the `song('<world>', <loop>)` entry in `js/samples.js` (the script prints it).
- Level check: all pieces sit at about -34 LUFS in game, like Breakfast. `tools/render.py` renders the game's own
  audio offline and prints loudness; `tools/bands.py` compares tonal balance against a reference.

### Orchestral pieces (MuseScore 4 + Muse Sounds)

`scores/stage.py` (Opening Night) is written as a score instead of MIDI: `tools/rx.py` turns it into MusicXML and has
MuseScore 4 play it with the free Muse Sounds, one stem per group; `tools/musemix.py` mixes the stems.
`python -E scores/stage.py` checks the score, `--render [stem,stem]` plays it and checks every note against
MuseScore's own MIDI, `--mix --encode ../..` mixes, prints the balance and writes both mp3s. The stems are rendered
with empty bars in front, because sampled attacks begin up to 28 ms before the beat; the file starts 30 ms early.
The files are a little louder than the others (-15 LUFS): that is the level that matches the synthesised piece in the game.

### The band kit (MuseScore, Surge XT, VCSL)

`robot, pass, rooftop, vinyl, sushi, butter, giza, nile, tomb, valley, dino, castle, pirate, volcano`, the menu theme and the
jingles (`fanfare`), the twelve Christmas tables (`slippers, bakery, himmelsland, kinnekswiss, viichten, barbara, beemchen,
traipen, findel, routbreck, mellerdall, midnight`), the Topsy-Turvy Cup (`longgrass, fridge, duck, cheese`) and the menu theme of Gudde Rutsch! (`menux`) are built on `tools/band.py`: a `Band` holds the chords and the parts, each part names its player
(`muse:tpt`, `basic:egtr:clean`, `surge:Leads/Square`, `vcsl:Harpsichord, French|Normal`, `kit:club`) and its loudness.
`python -E scores/robot.py` plays, mixes and prints a report: loudness every four bars, the tune against the rest, a phone
speaker, the seam, notes out of key, notes missing. Add `--encode ../..` for the mp3s. Parts are kept in
`work/music/<id>/parts` and only played again when their notes or sound change.
`B.under(tune, part)` writes a second voice below a tune on notes of the chord, `swing(bars)` swings a tune's quavers (himmelsland,
traipen), and `kit:xmas` is a small kit with sleigh bells and triangle. The four winter versions of other tables play that table's music.

- Surge XT 1.3.4 portable in `~/tools/surge-xt`, played through `pip install --user pedalboard` (`tools/surge.py`)
- VCSL (CC0 samples, https://github.com/sgossner/VCSL) in `~/tools/vcsl` (`tools/vcsl.py`; leave out the `_rel_` files)
- MuseScore 4 with Muse Sounds; its basic set has the accordion and a clean guitar. Ten-Pin Drift (`bowling`) uses Muse Guitars
  Vol. 1: `muse:egtr#Electric SC - Clean` names the instrument. `tools/amp.py` has the amplifiers: `crunch`, `surf` (clean, bright,
  spring reverb) and `bassamp`
- Levels in the game, against the previous version: `_dev/tools/level_table.py`, `_dev/tools/jingle_levels.py`

## Recordings

- `raw/<group>/<id>.json` holds title, author, URL and licence of every recording used (all CC0). The audio is not in
  the repository. Fetch it again with
  `python -I tools/fs_search.py --get ID,ID,... --to raw/<group>` (slow: Freesound rate-limits).
- Engines: `sh tools/engine_loops.sh` cuts the loops, `python -E -P tools/build_assets.py ../.. engine` levels and
  encodes them. `tools/flat_pitch.py` holds a recording that wanders in pitch steady first. Check new loops for slow level swell with `tools/steady.py` (that is what made the first one throb).
  A sound without a pitch (the bobsleigh's skis) needs `make_loop.py --noise`, or the seam dips.
- Backgrounds: `tools/amb.py` holds each table's beds and one-shots (source, start, length, level).
  `python -E -P tools/amb.py ../.. all` writes `audio/amb/` and `work/amb.json`; `python -E -P tools/amb_js.py ../..`
  writes them into `js/samples.js` (it only fills one-line `{ music: song(...), hits: {...} }` entries, so edit existing entries by hand).
- Hits and skids: `python -E tools/hit_scan.py raw/hits/ID.mp3` lists the separate hits in a recording (time, level, length,
  brightness, noise). Choose takes in `SETS` in `tools/hits.py`, then `python -E tools/hits.py ../..` writes `audio/fx/` and prints
  the numbers for `HITS` in `js/samples.js`. Match the levels with `_dev/tools/hit_levels.py`.
- One-shots of single tables (fridge door, mousetrap, cat, squeaking ducks): `python -E tools/shots.py ../..` writes `audio/fx/topsy.mp3` and prints the
  takes for `SHOTS` in `js/samples.js`; levels with `_dev/tools/shot_levels.py`. `tools/blend.py` lays recordings over each other before a loop is cut.
- Driving through liquids: `python -E tools/liquids.py ../.. [name]` builds `audio/fx/liquid-<name>.mp3` from the layers in its `SETS` and
  prints the numbers for `LIQUIDS` in `js/samples.js`. Match the levels with `_dev/tools/liquid_levels.py`. The liquids come in families
  (heavy, tacky, greasy, thin, foam, water); `like(name, rate, ...)` makes a relative from one that is there. Put something above 6 kHz
  into a sound that has to be heard over the engines: there they leave room.
- A background bed with `near` and `r` (`near={...}` in `tools/amb.py`) is heard only while the camera is close to those places.
- Our own recordings go in `raw/own/<name>.m4a` (or wav, mp3, flac), each with a `<name>.json` (see `tools/credits.py`).
- `python -E tools/credits.py ../..` regenerates `audio/CREDITS.md` and refuses anything that is neither CC0 nor our own.
- `-P` in the commands above needs Python 3.11 or newer; leave it out on 3.10.

## Testing

`python -E -P tools/test_game.py "" grund out.png` plays a race on a table in headless Edge and reports which audio
files were fetched and which buffers started. Both test scripts serve the repository root (or `TT_ROOT`).
