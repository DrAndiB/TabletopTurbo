# Tabletop Turbo: developer notes

The project overview, controls and file layout are in the main `README.md`. This folder holds the
world-building guide (`WORLD_GUIDE.md`), the test tools (`tools/`), the sound lab that made `audio/` (`sound/`) and the roadmap with the idea bank (`ROADMAP.md`).

## Where things live

- **This repository (DrAndiB/TabletopTurbo)** is the source of truth: all code, assets, history and tools.
- **The website (DrAndiB/DrAndiB.github.io)** serves a copy of the game at
  https://andreasbraun.lu/demos/tabletop-turbo/ from its `demos/tabletop-turbo/` folder. That copy has
  everything except `_dev/`, `app/`, `.github/`, `README.md` and `.gitignore`. See "Publishing" below.
- The game's history before it moved here (October 2026) came over with it, so `git log` shows every step.

## Run it locally

From the repository root: `python _dev/tools/serve.py`, then open http://localhost:8123/. For a phone in the same network
add `8123 0.0.0.0` and use this computer's address (the Windows firewall will ask). Plain `python -m http.server` drops
connections under the game's burst of small files. If the phone can't get through, `python _dev/tools/publish_test.py
WEBSITE_DIR` writes an unlisted sound-test copy into `demos/tabletop-turbo-sound-test/` of the website repository.
Useful URL parameters: `?world=<id>`, `?quality=low|medium|high`, `?view=top`,
`?autostart=1&p=keys,cpu,cpu,cpu&mode=race`, `?cup=<id>`, `?test=1` (no render loop; used by the tools),
`?debug=1` (performance overlay, also F3 in game), `?fps=max` (no frame cap), `?ab=1` (a button in the race that flips
between the new and the previous sound of the tables listed in `PILOT`, samples.js; check it with `ab_check.py`).

## Performance

- **Warm-up:** before every race (and the title background) `R.warmUp()` compiles every material in the
  scene, hidden ones included, uploads every texture and renders two frames, then waits for the GPU. After a
  world load this happens behind the loading card; a restart on the same table takes milliseconds. Materials a
  world creates later, inside `animate` or `tick`, are not covered: create them in `build()` and hide them.
- **Quality presets** (`QUALITY` in `render.js`): High is two-pass tilt-shift, 4096 shadows, pixel ratio up to 2.
  Medium uses a one-pass disk blur for the tilt-shift, 2048 shadows, pixel ratio up to 1.35. Low has no
  tilt-shift, 1024 shadows, pixel ratio 1, no MSAA. Worlds read `K.quality.tilt === false` to thin out props on Low.
- **Auto** starts on Medium (or on what suited this device within the last day) and, while racing, lowers the render
  scale to 60 % in steps when frames take too long, then drops one preset. It probes back up with growing pauses
  between attempts. Between two races (`perf.nextTier()`, behind the loading card) it goes to High after a race that
  Medium drew at full resolution with under 1 % slow frames, and back to Medium, for a day, when High had to go below
  85 % resolution. Picking Auto in the menu again re-tests the device. Fixed presets never change by themselves.
- **Frame cap** (menu "Frame rate", default 60 fps): on 120–240 Hz screens the loop renders every 2nd, 3rd or 4th
  refresh, so pacing stays even. "Max" renders every refresh. Physics always runs at a fixed 120 Hz step.
- **Overlay** (F3 or `?debug=1`): fps, frame time, refresh rate and cap, render size and scale, preset,
  draw calls and triangles for the whole frame (shadow, scene and post passes), shaders, textures, GPU name.
- **Built-in graphics hint:** on Windows, when the GPU name looks integrated (Intel, AMD APU) and a race ran
  slowly (or Auto had to cut resolution), a dismissible note on the next menu screen explains how to set the
  browser to High performance. Once dismissed it doesn't come back.

## Settings and the game log

The lobby holds only what belongs to the next race (table or cup, drivers, mode, laps or points, rivals, catch-up; the
catch-up row is hidden where it has no effect: time trial, Pro, Matched). Everything about the device and taste is on the
Settings screen (`#screen-settings`), opened from the title, the lobby and the pause menu.

`js/log.js` keeps one entry per race with a human driver, written when the race is over, given up or restarted (400 kept,
the latest 100 in a copy). The player sends it with Settings, Game log, Copy or Send. `game.log` is a `RaceLog` during such
a race; `game.js` tells it what happens (`this.log?.…`) and nothing in the game reads from it, so it cannot change the
driving. **Raise `RULES` in `log.js` with every change to rivals, cars or tables that matters for results**: the summary per
table counts only races under the current number. A line reads:

    27.12 18:04 Breakfast Rush | Crumb Cup 1/4 PRO +5.0, 3 laps, try 2 | 2nd of 4 in 1:14.32, -0.84 s | laps 25.10 P4 -1.9,
    24.60 P3 -1.2, 24.62 P2 -0.8 | tenths +0.03 -0.41 … (ten numbers) | touch, fell at 41%, 4 walls, 3 cars, turbo start | others 1:13.48 1:14.90 1:16.02 | 58 fps, …

(level of the rivals, `>` the level afterwards; lap time, place and seconds ahead or behind at the line; seconds a lap won or
lost on the average rival in each tenth of the lap; where on the lap a car was put back, in percent (`dropped a floor`: through a hole of The Big Cheese that throws it back). `~`: worked out from
how far the others still had to go when the wait at the end was skipped. A race left after the finish line counts.)

## Android app

`app/` holds the Android app (Capacitor), built on GitHub by `.github/workflows/android.yml`. See `app/README.md`.

## Gudde Rutsch! (the second game in this repository)

`js/edition.js` decides which game the page plays: `<html data-edition="xmas">` (set by `gudde-rutsch.html`) or
`?edition=xmas` (handy with the test tools: add `&edition=xmas` to a `tt.py` query; `?test=1` also opens every cup).
- **Tables and cups:** `js/worlds/index-xmas.js` (the main game's `index.js` hands over to it, and lists the same four cups
  after its own nine, all open, with the winter versions renamed: Snowy Crémant, Grund on Ice, New Year's Jigsaw; Pro
  championships and the main game's stars apply there, collecting and the opening dates only here). Each cup has an `opens`
  date; a closed cup shows "Opens 13 December". Early access: `?early=1` (`?early=0` locks again) or five quick taps
  on the title logo; it is only a check in the browser. The taps work on the development page and in the private
  preview only: the public website is built with `--public`, which leaves them out.
- **Texts:** every menu text is in `text/gudde-rutsch.json`; `js/copy-edit.js` (shared with the website's explainers)
  gives the in-page editor at `#edit`. Table and cup names in the world files are fallbacks.
- **Collecting:** `js/collect.js` places twelve Boxemännercher along each table and saves what was found.
- **Hazard warnings:** a world's `aiHazards()` entries with `warn: 'name'` are announced to a solo driver about
  2.6 s ahead (`Game.warnHazards`; `early`: another number of seconds, `warnBusy`: warn for longer than rivals wait).
- **Rivals and hazards:** the same entries steer the computer drivers (`Game.aiDodge`). `busy(t)` with `lo`/`hi`: pass on
  the free side or wait. `hit(t, u, lat)` with `run` and `lanes` (and `stop`): time the run past it (`Game.aiTiming`; the
  rolling pin, the skaters). `side`: the better side past a puddle. `ai: false`: only a warning for people.
- **Shortcuts:** `Game.warnCuts` looks `CUT.warn` s ahead along the car's path and warns before it would be put back.
- **Snow:** `snow: true` on a world shows the falling-snow overlay during races.
- **Storage:** `storeKey()` gives it its own localStorage entries (`gudde-rutsch.*`); mute and key bindings are shared.
- **Build:** `python _dev/tools/make_gudde_rutsch.py` writes `gudde-rutsch.html` from `index.html` (run it after
  changing `index.html`); with `--dist DIR` it also assembles the standalone game (its page as `index.html`, only its
  own tables, models, thumbnails and sounds), which is what the website serves at `/demos/gudde-rutsch/`.
- Shared Christmas props (Kleeschen, the Housecker, Boxemännchen, chalets, lit firs, the Gëlle Fra, snow) are in
  `js/worlds/xmas-kit.js`, their Blender models in `_dev/props/xmas.py` (`models/xmas.props`, loaded with the table's own:
  `loadProps('slippers xmas')`; then `TM.use(BL)`, and `toy(X.fir(18), …)` puts up the model). What only the winter versions need
  is in `_dev/props/winter.py`; there `X.snowOn` lets snow lie on every model of the table underneath (`material.snow`, worked out
  in the shader from the way a surface faces), `X.dusting` draws the snow or sugar on the ground, `X.weed` takes out plants that
  would stand inside something new. A world can borrow another's music and background with `sound: '<id>'` (the winter
  Crémant Curves, Wantermaart Frenzy and the snowy Grund Prix wrap `moselle.js`, `fouer.js` and `grund.js`;
  `grund.js` exports `grundInfo()` with its height field, road and river fields and roofs for the snow).
- **Performance rules (from the audit of 4 December 2026; scripts and data in the session's scratch/perf):**
  - *Nothing new on the GPU during a race.* `GameRenderer.warmUp()` draws one frame with everything shown and
    nothing culled after a world has loaded, plus one frame per kind of shadow caster, so every geometry is
    uploaded and every program (shadow-depth variants included) exists before the countdown. Keep it that way:
    create run-time effects during `build()`, hidden, not on first use.
  - *The number of lights never changes while racing* (`showCar()` in cars.js keeps a hidden car's headlight).
  - *A table that is left is freed.* `kit.dispose()` releases GPU objects and makes every object let go of its
    geometry and material; each world file has `unload() { A = null; }` (wrappers also call `base.unload()`),
    called from `Game.unloadWorld()`. A new world needs that hook, or its whole scene stays in memory. The
    noise-field cache in textures.js is emptied too, and `SampleLib.preload()` drops other tables' decoded
    recordings (50 to 60 MB each). Measured over 12 tables: heap 30 → 291 MB before, 40 → 49 MB after.
  - *No expensive layers over the canvas*: no `backdrop-filter` or `filter` on anything shown during a race;
    hidden cards are `visibility: hidden`; snow is drawn by the game (js/snow.js), not as CSS layers.
  - *Even pacing*: main.js `evenDt()` gives an on-time frame exactly one refresh period, so 60 and 120 Hz
    screens get the same number of physics steps every frame. 90 and 144 Hz still alternate (would need
    interpolation between steps).
  - *Collisions*: `Physics.refreshColliderCache()` (once per step) holds the colliders' boxes and heights in
    flat arrays for `collideCarStatic` and the AI's `blocked`. Worlds may still write collider fields freely.
  - Not done, by choice: real headlights only on human cars, the shadow map every second frame, a depth
    material of their own for instanced shadow casters (three.js re-keys the shared one every frame).
- **Per-table tuning:** `def.spec` overrides fields of the table's vehicle (the Old Town's drift cars have more
  grip), `def.aiDrift` scales how often computer drivers slide (0.2 there).
- **Dark tables:** never hide a car's whole model: `showCar()` in `cars.js` keeps its headlight in the scene,
  switched off. three.js compiles lit shaders per number of lights, so a vanishing light stalls the game.
- **Hazards:** an entry of `aiHazards()` with `warn: 'text'` is announced to a solo driver about 2.6 s ahead; it can
  give `warnBusy(t)` when the warning should cover more than the moment the computer drivers wait for (a spool-up).

## Adding a world

Read `WORLD_GUIDE.md` (units, camera, kit API, quality bar, performance budget). In short:
1. Create `js/worlds/<id>.js` exporting the world definition (track points, bounds, lighting, `build(K)`,
   optional `animate` and `tick`).
2. Register it in `js/worlds/index.js`: add it to `ALL` and to a cup in `CUPS` (cups are ordered by difficulty;
   a world in no cup shows up in a "More tables" row). List it in `IN_PROGRESS` while working on it: it stays out
   of the menu but loads with `?world=<id>`.
3. Add a thumbnail `img/<id>.jpg` (352×220).
4. Run the checks below, then remove it from `IN_PROGRESS`.

## Drifting (Drift Cup)

Drift cars (`drift: true` in `VEHICLES`, physics.js) have a slide mode, tuned in `DRIFT`:
- A brake tap while steering at speed (`minSpeed`, `minSteer`) starts a slide in the steering direction. For a moment
  (`tap`) the brake doesn't slow the car.
- While sliding, the path turns at a share of the grip turn rate (`turn`: wide with the steering centred, tight with
  it held into the slide, a little wider with slight countersteer) and the body runs at a slip angle to it (`angle`).
  The engine pulls along the path, and the slide scrubs `scrub` of the speed per second.
- Steering out (`out`, for `release` seconds) or centring the steering for `fizzle` seconds ends the slide. Sliding at
  speed charges it: blue sparks after `levels[0]` s, orange after `levels[1]`; ending it by steering out fires the
  turbo (`boost`). A crash (`stunEnd`) or dropping below `minEnd` ends it without a boost.
- CPU drivers (`AIDriver.driftDrive`) tap into slides at the entry of corners that turn far enough (chance per skill:
  `SKILLS.drift`), steer the slide by pure pursuit on the path, and steer out when the road ahead straightens. Their
  ordinary braking sets `car.noDriftTap`, so it never starts a slide by accident.
- The game shows the hints ("Tap the brake while steering to drift!", then "Steer out of the slide to boost!") once,
  sparks at the rear wheels, and plays `driftLevel` and the turbo sound.

## Audio

Engines, race music, the menu theme, the jingles, each world's background, crashes, landings, skids and driving through liquids are
recordings in `audio/` (about 92 MB: music 65 MB, backgrounds 25 MB, engines and effects about 1 MB each), listed with their loop points and
levels in `js/samples.js`. `Game.loadWorld` waits behind the loading card for that world's files (about 2.5 MB, at most 4 s); the menu
theme starts downloading while the title waits for the first click. Anything missing or not loaded in time falls back to the
synthesised version below, from the next race on with the recording. Beeps and other cues are synthesised. Sources and licences:
`audio/CREDITS.md`. Scores, sources and build tools are in `_dev/sound/` (its README explains them). `?ab=1` shows a button in the race
that flips between this sound and the one before December 2026.

- `js/samples.js`: the recordings. Engine loops are stored twice back to back and pitched by the revs
  (`rate = (f / f0) ^ bend`); beds loop by crossfading two copies; music copies overlap so the reverb tail rings
  over the next loop, and the `-final` layer runs in sync and fades in on the final lap. Watchmaker's music is
  locked to the balance wheel (`sync`).

- `js/audio.js`: the `Sound` object. It owns the buses: master (the corner mute button) is fed by effects
  (engines, one-shots, cues and ambience; setting "Effects") and by music (setting "Music"). Music runs
  through a duck that dips it by up to 3 dB under loud engines, and through a small mono reverb. This file also
  holds the engine and skid voice for each vehicle type (`VEH`, `SKID`), the crash and landing sounds, the jingles,
  `cue()` and the race lifecycle. Muted, or with the app in the background, the AudioContext is suspended, so
  nothing runs.
- `js/music.js`: one piece per world plus the menu theme (`PIECES`), a sequencer with look-ahead (`Player`) and
  the instruments. Plucked strings, bells, mallets, pianos and drums are rendered once per pitch into small buffers
  before the race (`MusicKit.prepare`). Leads and basses are persistent voices driven by automation. Melodies are
  generated from a seed, so they are original.
- `js/ambience.js`: the background of each world (`AMBIENT`: a quiet bed plus occasional events) and the cue
  sounds (`CUES`).

How `game.js` drives it:

| When | Call |
|---|---|
| `startMatch` | `createEngines(n, vehicleType)`, `prepareRace(worldId)` (compiles the piece and renders its notes behind the loading card) |
| every frame | `frame(game)`, then `updateEngine(...)` per car. These only set AudioParam targets and never create nodes. |
| GO | `raceGo(game)`: music and ambience start. Head-to-head rounds keep them going. |
| "Final lap!" | `finalLapReached()`: the piece adds its `layer: 'final'` parts and plays about 4 % faster |
| pause / resume | `setPaused(on)`; music or effects switched on in the pause (Settings) start with the resume |
| `endMatch` | `raceEnd()`: fades out |
| physics events | `bump(strength, pan, 'car' or 'bounce')`, `land(strength, pan)`, `crunch()`. These follow the vehicle type, and `spec.carBounce` gives the rubbery bumper-car boing. |

The menu theme plays on the title and lobby screens, and on Settings and Keys when opened from there (`startMusic`/`stopMusic` from `showScreen`).

**A new world** gets its sound in three places:
1. Add a piece under the world's id in `PIECES` (`music.js`). Give it a key, `bpm`, `meter`, chord charts for two
   or three `sections` (one string per bar), a `form` (aim for a 30–60 s loop) and `parts` (melody, bass, comp,
   drums, double, counter; mark one `layer: 'final'` for the last lap). Changing a part's `seed` gives a new tune.
   A world without a piece borrows Breakfast Rush's.
2. Add an entry under the world's id in `AMBIENT` (`ambience.js`): `bed` layers and `ev` events with their gaps
   in seconds.
3. Optionally add cues. In the world's `tick` or `animate`, call `game.sound.cue(name, { x, z, game })` once when
   something is about to happen. Keep the previous value in the world's state and fire on the transition, as
   `gingerbread.js` (whistle), `watertable.js` (clank), `toybox.js` (toot), `watchmaker.js` (tick), `nile.js`
   (snap), `tomb.js` (grind) and `valley.js` (gust) do. Cues
   are panned and get quieter away from the middle of the view, but never go silent. They only play while racing.
   For new cue sounds, add them to `CUES`.

Then run `audio_render.py worlds --only <id>` and set the piece's `level` so its music RMS lands near the others
(about −31.5 dBFS). Listen to the WAV and look at `worlds.png`.

**Recorded hits** (Breakfast Rush so far): give a table `hits: { land, skid }` in `WORLDS` (`samples.js`) and tag what stands on
it with a material, `K.circle(x, z, r, h, { mat: 'glass' })`, `K.mover({ ..., mat })`, `addDynamic({ ..., mat })` or
`K.ramp(...).mat = 'soft'`. Materials are the keys of `HITS.sets`. Anything without a tag, or before the file has loaded, keeps
the synthesised sound. The tag never touches the driving: `checks/drive_fingerprint.js` must print the same hash before and after.
`hit_levels.py` compares old and new loudness, peaks and delay; `hit_live.py` counts the hits in real races.

**A new vehicle type:** add a `VEH` entry (oscillators, gears or electric or CVT, firing pulses, filter, extras)
and pick or add a `SKID` layer in `audio.js`. If it needs its own landing or crash, add a branch to `land`,
`bump` and `crunch`. Run `audio_render.py engines --only <type>` and adjust `vol` until the full-throttle RMS is
about −27.5 dBFS (the SUV is quieter on purpose). Check `engines.png` against the other types.

**Mix targets** (one car at full throttle, offline render): engines −26 to −28 dBFS RMS. Race music is about
about −35.5 dBFS ±2 dB, roughly 8 dB below one engine before the duck (lowered in October 2026: the music was
too present). The menu theme (a softened version of the original chiptune) is at about −34.5 dBFS. Keep sustained leads (fiddle, theremin, oboe,
accordion, organ) dark and with little vibrato, and melodies mostly below A5, or they turn whiny. Ambience is
−39 to −55 dBFS. Peaks are at −6 dBFS or below.

**Performance:** each car's voice is about 15 nodes, built once per race. Music adds 2 nodes per note, about
40 nodes per second, with roughly 30–55 sources playing at once in a 4-car race. Note buffers for one world are
kept in memory and dropped when another world loads. The music and ambience timer runs only while something plays.

## Test tools (`_dev/tools/`)

Requires Python with Playwright (`pip install playwright`, then `playwright install chromium`).
Start the local server, then run the tools from `_dev/tools/`. Set `TT_BASE` if the game is served
somewhere other than http://localhost:8123/.

- `tt.py "<query>" "<steps>"` drives the game in test mode (no render loop; the script advances the clock).
  Steps are separated by `;;`: `sim:<seconds>`, `shot:<name>` (saved to `$TT_OUT`, default `./out`),
  `js:<code>`. Example:
  `python tt.py "autostart=1&world=desk&p=cpu,cpu,cpu,cpu&quality=medium" "sim:5;;shot:desk_a"`
- JavaScript checks are passed as one `js:` step. In bash: `python tt.py "quality=low" "js:$(cat checks/allworlds.js | tr '\n' ' ')"`.
  In PowerShell: `python tt.py "quality=low" ("js:" + ((Get-Content checks\allworlds.js) -join ' '))`.
  - `simcheck.js`: 90 s head-to-head with four CPU cars (use with `autostart=1&world=<id>&p=cpu,cpu,cpu,cpu`).
  - `checks/allworlds.js`: 60 s race in every world: respawns, shortcut resets (`cuts`, must be 0 for CPUs), laps.
  - `checks/ramps.js`: drives straight at every ramp and reports whether it launches and what blocks it.
  - `checks/startcheck.js`: race starts in every world (no car may roll backwards at GO).
  - `checks/shortcut.js`: drives across the infield in a few worlds; every attempt must be caught.
  - `checks/cuts.js`: shortcut scanner. Finds straight lines across the infield that gain more than 15 units of
    track while slipping under the engine's catch (no nearest-road jump beyond `maxShortcut`, not too long past
    `offCourse`, under the off-road gain limit `CUT` in game.js, nothing in the way), then drives the best ones for real and prints the time gained; `EXPLOIT`
    marks a cut that isn't caught and gains more than 0.3 s. Every world in the menu by default; pass world ids
    (in the menu or not) in the query: `python tt.py "quality=low&ids=moselle,fouer" "js:$(cat checks/cuts.js | tr '\n' ' ')"`.
    Options: `gain=15`, `top=4` (candidates per world), `confirm=0` (scan only, no test drives).
  - `checks/h2h.js`, `checks/race.js`: full matches through to the results screen.
  - `checks/rivals.js`: full races with a computer driver in the human seat against three CPUs: place, gap, the
    Matched level before and after, stuck resets and respawns. Query: `ids=`, `skill=auto|easy|normal|hard`, `pro=1`,
    `bot=hard|pro`, `races=`, `laps=`, `fresh=1`, `nodrift=1`. It starts with comment lines, so pass it without them:
    `python tt.py "quality=low&ids=desk&races=5&fresh=1" "js:$(grep -v '^//' checks/rivals.js | tr '\n' ' ')"`.
- Stuck cars: a car with less than 3 units of progress along the track in 6 s is put back on the road (CPUs too).
  A world whose cars legitimately wait (a closed level crossing, a gate) sets `e.holdT = <seconds>` from `tick`
  for every car queuing there; the stuck timer pauses while it is above zero (the engine counts it down). See
  gingerbread, railway, toybox and watertable. `game.stuckResets` counts the resets in a race.
- Lint before every release. It catches undefined names in code paths the frame-less tests never reach:
  `npm i -D eslint@9 globals@15`, then `npx eslint -c _dev/tools/eslint.config.mjs js/*.js js/worlds/*.js`.
- `shot.py <url> <out.png> [wait] [w h]`: plain screenshot of any page (e.g. `?view=top`).
- `lettercheck.py <worldId>...`: audit of every lettered surface of a world, from the geometry (no screenshots,
  about 20 s a world). Per label it reports whether the text faces the player's camera (`AWAY`), is laid on back to
  front (`MIRROR`), is seen from behind (`BACKSIDE`), stands behind something solid (`HIDDEN`, with what and where),
  runs upside down or sideways on screen, or was drawn past the edge of its canvas (`CUT`). `squeezed` lines list
  text the game narrowed itself to keep it on its label. `TT_ALL=1` lists every surface. Expect a few harmless
  flags: props lying at an angle, cars parked on the start grid, art laid out across two canvases (pinball).
- `assetshots.py <worldId>...`: close-ups of every lettered or drawn-on object, as contact sheets
  (`$TT_OUT/assets_<world>.jpg`, 24 objects a sheet). Use it to look at what `lettercheck.py` flags.
- `audio_render.py [engines] [worlds] [menu] [--only id,...]`: renders the audio offline in headless Chromium (or Edge),
  with the recordings as in the game; `--synth` renders the fallbacks, `--old` what a pilot table played before
  (OfflineAudioContext). It writes WAVs, `levels.json` and spectrograms (`engines.png`, `worlds.png`) to
  `out/audio/` and flags clipping, NaN and silence. Each vehicle gets an acceleration sweep with a slide and
  one-shots. Each world gets 20 s of music + ambience, with the final-lap layer switching on at 10 s.
- `audio_live.py [world] [seconds]`: a real race with sound (4 CPUs, the game clock paced to real time). It counts
  the nodes created (by type and per 5 s), the sources playing, any nodes created inside `updateEngine` (must be
  0), the cues played and page errors. It then checks pause, mute (the context suspends) and the way back to the
  menu.
- `trk.py <points.json>`: checks a track layout (length, tightest radius, places where the track comes
  close to itself).

## Vehicle models (Blender)

The vehicles are modelled by script in Blender 5.3 (`_dev/vehicles/`) and shipped as `models/<type>.car`: one gzipped
file per vehicle type with positions, normals, colour, roughness, metal, lacquer and ambient occlusion per vertex, no textures.
`js/carmodels.js` loads the file of the table's vehicle with the world, and `buildCar()` in `js/cars.js` hangs wheels and
moving parts on their pivots. If the file can't be loaded, the car built in code is used, so keep that code working.

- Build (PowerShell; the last argument is a list of types, all if left out). `VH_LOD` is the share of the full
  triangle count: the shipped files use 0.5, the rally car 0.8.
  `$env:VH_LOD = '0.5'; & 'C:\Program Files\Blender Foundation\Blender 5.3\blender.exe' --background --factory-startup --python _dev/vehicles/build.py -- <work folder> sports,truck`
- `compare.py` photographs old and new, `sidebyside.py` puts the pictures next to each other, `game_check.py` races both
  on 13 tables and prints errors, draw calls, triangles and render time.
- `?cars=old` races the cars built in code, `?cars=switch` adds a button that flips between both and shows the frame rate.

## Scenery models (Blender)

`_dev/props/<table>.py` models a table's objects with the same tools; `_dev/props/build.py` writes `models/<table>.props`.
`js/props.js` loads them (`loadProps(table, K.group)`, then `mesh(name)` or `place(name, x, y, z, { ry, scale })`). It returns
null when the file can't be had: keep the simple version in the world file as the fallback, and keep every call to `K.r`
in both branches, so that the rest of the table stays the same. `?props=old` shows the simple versions.

Many copies: `P.many(name, list, { cell, plain, cast, mat })` draws them instanced, one mesh per square of the table (`cell`), so that
what is out of sight costs nothing; `plain` lets only the first part of a model cast a shadow. In the Python file, `lit` on a part keeps
long faces from turning dark when their corners are buried in another part, and `META` puts extra data into the file's header (Neon
Rooftop: the strokes of its neon signs, from which the world file also draws the halos and reflections). `DBG=1` prints the big parts.
Material codes (vh_lib.py, props.js): 20 glows, 21 and 22 are concrete, 24 is the view down into the atrium, 25 pebble (instance colour),
26 stone, 27 fired clay, 28 weathered wood with its grain along X, 29 sand,
30 gingerbread (times the instance's colour), 31 icing and sugar, 32 a sugar coat over the instance's colour,
33 fur and wool, 34 dinosaur skin, 35 and 36 toy wood with its grain along X and upright, 37 needles, 38 bowling ball, 39 cork, 40 leather,
41 gift wrap (for the box of xmas.py; the instance's colour also picks the pattern), 42 glowing in the instance's colour, 43 sackcloth. The relief of 30 and above is only worked out
really close up: they cover whole streets, and per-pixel relief there costs an Intel chip about 7 ms a frame.
The surfaces are pieces of shader in `RELIEF` and `TINT` (props.js); a material compiles only those its objects use, because all of them
together keep Windows browsers busy for 20 seconds on the first visit. `mesh`, `place`, `many` and `dress` see to that; anything else that
gets a `PropMaterial` needs `material.wear(geometry)`.
Pass a list of names to `many` to get a different variant per square without extra draw calls. `mat: P.thin` draws leaves and petals from
both sides. `P.dress(geometry, { color, rough, code }, x, y, z)` gives a mesh built in the world file one of these surfaces.

Neon Rooftop keeps its wet ground in the world file: `roofMap` draws one picture of all roofs (red: brightness, green: wetness) after
everything stands, and `damp` materials read it. The two puddles on the road use `Stir` with the liquid name `water`.

Gingerbread Village runs the old building code with a placer that does nothing (`simple`), so that all random numbers stay the same, and collects the
models with `put` (many copies) and `one`. Houses are stretched per axis (`sx`, `sy`, `sz` in `many`) to the size of the old ones. The snow keeps its
plain coverage in the vertex alpha and draws its grainy edge in the shader; closed snow is a separate opaque mesh, which is cheaper.

Toy Box Mayhem: letter blocks, books, playmat, marbles and curtains stay in the world file, with better pictures and normal maps when the models are
there (`BL`). `softBlob` is its texture for contact shadows and glows, a little softer than the shared `TX.blobShadowTexture`.

Butter Slide builds its old shapes in any case and leaves them out (`Mo`, `Bo`, `SPo`) when there is a model, again for the random numbers. The icing
border is one shell (`pipe`) repeated along both edges; the flour thins out into grains like the sugar snow (`flourSoft`).

Switchback Pass has a forest of about 500 trees, so a tree is small: folded boughs of two triangles each (`boughs`) around a dark jagged core, and only the
core casts the shadow (`plain`). The inn's first part is a hidden set of boxes with the same job. Models go in after the table's merge pass.

Ten-Pin Drift: `split` and `paint` (`_dev/props/garden.py`) cut a mesh along lines, so that colours end with a crisp edge (panels of the shoe, piping of
the glove). The towel is a small cloth simulation (`towel`). The pins stay a turned shape in the world file, with one drawn texture for print and marks.

Crémant Curves: a vineyard is one bay of trellis (`vine`: post, four vines, wires) repeated along the rows; its dark green heart alone casts the shadow. The
two-sided leaves get a copy of `BL.thin` without lacquer. `clear` in the world file makes glass denser at its flanks, so that flutes and decanter can be seen.

Fouer Frenzy: one function (`stall`) makes all nine kinds of stall from a table of sizes and colours; `moving` in the world file hands out the copies that `animate()` places every frame. A bar whose ends are both inside other parts needs `.lit`, otherwise it is taken for hidden and left out.

Grund Prix: houses come in one size per kind (`town`, `shop`, `cottage`; `upper` is the light version for the row on the cliffs) and are stretched to the length, depth and height the world file asks for. Houses that would touch are narrowed there, and trees are moved off the walls. `SHOWN_AT` in `_dev/viewer/assets.js` picks the moment the viewer shows of tables with moving things.

Old Town Jigsaw: while `quiet` is set, `part` and `partW` in the world file build nothing; the lines between are the simple version of the model noted just before.

Objects without any lacquer get `matte` instead of `mat` by themselves (`fit` in `js/props.js`): the same picture without the clearcoat step, up to 1.5 ms
less on an Intel chip. Merge passes must leave out whatever has the attribute `aCol`.

Spilt liquids are not models: `js/liquids.js` (`pour`) builds them from the outlines `K.spill` returns, which stay the physics
surface, and merges all puddles of one liquid into one mesh. `water` mirrors painted clouds, `mud` closes slowly behind the wheels (Garden), `cocoa` a little faster (Gingerbread Village),
`slime` in between, with a glowing rim (Toy Box Mayhem); `butter` is thin and closes fastest (Butter Slide). `near: true` on a pool colours it by the
distance to the nearest edge, which looks calmer in puddles with deep lobes;
`look: 'lake'` gives a surface its own colours while it keeps the behaviour of the liquid (Switchback Pass); the last argument of `pour` takes extra material settings. Creases in the breakfast tablecloth are shading only.

Driving through them (looks only, the driving is in physics.js): give the surface a name, `K.surface('sticky', { poly, liquid: 'jam' })`.
Wheels then carry tracks out (`WetTracks`, fx.js; colour from the table's `wetColors`), droplets use `dust.<name>` if there is one, and a
puddle made with `pour` gets grooves or ripples (`Stir`, liquids.js). `car.liquid` is the name while a car is in it, otherwise null.

What it sounds like goes by the same name (`LIQUIDS` in samples.js; a name that is not there is silent): `sound.liquid(name, 'in' | 'out',
speed, pan, human)` at the edge, and `sound.updateLiquid(...)` every frame for the smacks or the spray while rolling, which ends as soon as
`car.liquid` is null. A table needs nothing else, its recordings load by the names of its surfaces (`sound.setLiquids`). The files come from
`_dev/sound/tools/liquids.py`. One name has one sound on every table, whether it is sticky or slippery there (`coffee` is both).
Checks: `liquid_probe.py` (how fast and how long cars go through, on all tables), `liquid_levels.py` (loudness next to the engine and
crashes; a new name needs a line in its `RUN`), `liquid_live.py` (real races, pause, effects switch, missing files), `liquid_clips.py`
(short clips to listen to).

The race behind the menus is seen, not heard: `sound.behindMenu` (set by `startAttract`) lets only the menu's own clicks through
(`tone(..., { menu: true })`). `menu_quiet.py` checks it.

`_dev/viewer/` is a page that shows old and new next to each other; its entries are in `assets.js`, `check.py` goes through all
of them as a phone, `publish.py` copies it for the website (unlisted, `demos/tabletop-turbo-asset-viewer`).
`whole` shows a place on the table itself: use it where objects are instanced or need the table's light (tables shown in their own light are listed in `OWN`, viewer.js).

## Publishing to the website

1. Run the checks and the lint, commit and push here. Tag or branch the release (`release/vX.Y`).
2. Copy the game into the website repo, without the developer files. From this repository's root, with the
   website repo checked out next to it as `..\DrAndiB.github.io` (PowerShell):

   ```
   robocopy . ..\DrAndiB.github.io\demos\tabletop-turbo /MIR /XD .git .github _dev app node_modules out /XF README.md .gitignore
   ```

   (`/MIR` also removes files that no longer exist here, so the copy matches exactly.)
3. Commit and push the website repo's `main`; GitHub Pages publishes within a few minutes.
