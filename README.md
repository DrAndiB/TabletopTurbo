# Tabletop Turbo

Tabletop multiplayer racing game for the browser: tiny toy vehicles racing across household furniture,
up to four players on one keyboard, plus gamepads and computer drivers.

**Play it:** https://andreasbraun.lu/demos/tabletop-turbo/

- **56 miniature worlds in fourteen cups**, from easy to expert:
  - Crumb Cup: Breakfast Rush, Garden Grand Prix, Gingerbread Village, Toy Box Mayhem
  - Doodle Cup: Homework Hustle, Bath Time Overflow, Corner Pocket, Splash Lagoon Regatta
  - Turbo Cup: Workbench Rally, Quarterly Review, Mars Rover Run, Branch Line Bash
  - Chaos Cup: Pinball Wizard, Reaction Rally, Haunted Dollhouse, Watchmaker's Bench
  - Grand Duchy Cup (Luxembourg, easy to expert): Crémant Curves, Fouer Frenzy, Grund Prix, Old Town Jigsaw
  - Drift Cup (drift cars, easy to expert): Butter Slide, Switchback Pass, Ten-Pin Drift, Neon Rooftop
  - Mayhem Cup (moving floors, the hardest): Sushi Express, Vinyl Frenzy, Opening Night, Eruption!
  - Pharaoh Cup (Egypt, easy to expert): Giza Sandpit, Nile Cruise, Pharaoh's Tomb, Sandstorm Valley
  - Time Machine Cup (four toy sets from four ages, easy to expert): Dino Dash, Castle Siege, Pirate Cove, Robo Rumble
  - Topsy-Turvy Cup (one new idea per table, easy to expert): Long Grass, Fridge Door, Duck Triathlon, The Big Cheese
  - Kleeschen Cup (Christmas in Luxembourg, easy): Slipper Sprint, Snowy Crémant, Boxemännchen Bakery, Am Himmelsland
  - Wantermaart Cup (medium): Wantermaart Frenzy, Kinnekswiss on Ice, Viichten Advent, Barbara's Gallery
  - Chrëschtdag Cup (hard): Grund on Ice, Beemchen Circuit, Midnight Träipen, Findel Freight
  - Silvester Cup (expert, all drift): New Year's Jigsaw, Rout Bréck Rush, Mëllerdall Icefall, Stroke of Midnight
- **Eighteen vehicle types:** sports cars, formula racers, rally cars, 4x4 trucks, Mars rovers, speedboats,
  hovercraft, snowmobiles, monster trucks, luxury SUVs, fairground bumper cars, drift coupés, dune buggies,
  bobsleighs, ride-on mowers, fridge magnets, rubber ducks and clockwork mice, with recorded engine sounds.
- **Drifting (Drift Cup):** at speed, tap the brake while steering to kick the tail out; hold the slide through
  the corner to charge sparks (blue, then orange) and steer out of it for a boost.
- **Music and sound:** an original piece for every world and the menu, with a layer added on the final lap, and
  recorded background sounds for every world. Crashes, landings and skids are recordings that follow what was hit, and so is
  driving through 29 different liquids, from jam and mud to bath foam.
- **Modes:** head-to-head (the screen follows the leader; drop off its edge and you're out), lap races,
  cup championships with gold/silver/bronze trophies, and time trial against your own ghost car.
- **Playing alone:** with one human driver the camera looks about a second down the road and widens when the road
  runs across the short side of the screen (a phone held upright). "Matched" rivals (the default) start at a Hard
  driver's pace and follow your results, on each table and across all of them, so races stay close. Computer drivers
  race you: they defend against a car close behind, tuck into a slipstream, and Pro drivers lean on you. Each table
  keeps your best race result as one to three stars.
- **Pro championships:** win a cup and its Pro version opens: faster rivals (sharper in the corners, but in the same
  cars, so a rival who got away can be caught; far ahead of you they ease off a little), the close camera without the look-ahead, no catch-up,
  drifting on every table, walls that cost more, and its own trophies and stars.
- **Hazard warnings:** a marker at the screen edge points at a hazard on the road ahead that is about to act while it
  is still out of view.
- **Arcade touches:** adjustable catch-up, slipstream, crashes that shove and spin, turbo starts,
  moving hazards in every world, a mini map, and no shortcuts across the infield.

## Gudde Rutsch! (the Christmas racer)

The four Christmas cups also stand alone:
`gudde-rutsch.html` is a game of its own built on this one: **Gudde Rutsch!**, a Luxembourg Christmas racer
(https://andreasbraun.lu/demos/gudde-rutsch/). Sixteen tables in four cups follow the season; a cup opens each week
in December (6, 13, 20, 27). It has its own title, menu theme, texts (`text/gudde-rutsch.json`, editable in the page
with `#edit`), records and trophies, golden Boxemännercher to collect on every table, and early hazard warnings for
solo drivers.
  - Kleeschen Cup: Slipper Sprint, Crémant Curves (winter), Boxemännchen Bakery, Am Himmelsland
  - Wantermaart Cup: Wantermaart Frenzy (the Fouer as the Christmas market), Kinnekswiss on Ice (hovercraft, skaters,
    an ice machine; the park's fountain, Villa Vauban and the pirate ship stand about), Viichten Advent (snowmobiles on an Advent calendar below Vianden castle, doors that drop open),
    Barbara's Gallery (a Minett mine: ore tubs crossing, a timbered gallery, a blast)
  - Chrëschtdag Cup: Grund Prix (in snow, lights on the bridges, black ice), Beemchen Circuit (under the Christmas
    tree: a wrapping-paper road, a wooden toy train crossing twice), Midnight Träipen (the kitchen after midnight
    mass: a spitting pan, mash, apple sauce), Findel Freight (the airport at night: freighters landing beside you
    and taxiing across, jet blast)
  - Silvester Cup (all drift): Old Town Jigsaw (the jigsaw on New Year's Eve, in drift cars), Rout Bréck Rush
    (Kirchberg at midnight: the frozen red bridge over a valley cut into the table, the roundabout, the tram), Mëllerdall Icefall (a bobsleigh run
    through the sandstone gorges, falling ice), Stroke of Midnight (the party table: round the clock against its
    second hand, a table bomb). The bobsleigh is a vehicle of its own (`bob`: drift handling on runners).

## Controls

| Player | Gas | Brake / reverse | Steer |
|---|---|---|---|
| Red | ↑ | ↓ | ← → |
| Blue | W | S | A D |
| Yellow | I | K | J L |
| Green | Numpad 8 | Numpad 5 | Numpad 4 6 |

Keys can be changed under Settings (from the title, the lobby or the pause menu). "Easy keys" gives a driver automatic gas, so they only steer
with two keys, which helps when three or four people share one keyboard. Gamepads work without setup
(press A in the lobby to take a seat). On a phone, one player can race with touch controls: automatic gas,
hold the left or right half of the screen to steer, and press one of the red BRAKE buttons (above the
steering buttons) to brake while the other thumb steers; held at a standstill it reverses.
Touch and Easy-keys drivers get a turbo start by tapping (or pressing a steering key) right at GO.
Esc or P pauses, F toggles fullscreen, M shows or hides the mini map, F3 shows a performance overlay.
A car that makes no progress for 6 s is put back on the track; when you finish a race first, Enter, A or a
tap skips the wait for the other cars.

## Run it locally

No build step and no dependencies: the browser loads the ES modules directly. Serve the repository root
with any static web server, for example (PowerShell or any shell):

```
python -m http.server 8123
```

then open http://localhost:8123/. Useful URL parameters: `?world=<id>`, `?quality=low|medium|high`,
`?view=top` (top-down overview of a world), `?autostart=1&p=keys,cpu,cpu,cpu&mode=race`,
`?debug=1` (performance overlay), `?fps=max` (no 60 fps cap).

## Project layout

```
index.html          menus, HUD and screens
css/game.css        all styling
js/main.js          boot, lobby, settings, cups and championship flow, main loop
js/game.js          race logic: modes, laps, elimination, catch-up, slipstream, turbo start,
                    shortcut detection, time trial and ghost, camera, particles
js/physics.js       arcade physics: vehicles, surfaces, colliders, movers, kickers, spinners,
                    ramps, platforms, holes and trapdoors
js/ai.js            CPU drivers
js/cars.js          vehicle models
js/render.js        three.js renderer, lighting, tilt-shift "miniature" effect, camera shake,
                    shader warm-up, dynamic render scale
js/perf.js          frame pacing, Auto quality (dynamic resolution), performance overlay, GPU hint
js/kit.js           helpers for world builders
js/textures.js      procedural textures
js/track.js         spline track and road ribbons
js/input.js         keyboard (4 players), gamepads, touch
js/audio.js         sound: engines per vehicle, crashes, cues, mixing
js/samples.js       the recordings in audio/ (engines, music, backgrounds), how they loop and play
js/music.js         synthesised music, used where a recording is missing or still loading
js/ambience.js      synthesised backgrounds (same fallback) and cue sounds (train whistles, sluice gate, escapement,
                    crocodiles, stone doors, sandstorm)
audio/              engine loops, music and background recordings (sources in audio/CREDITS.md)
js/hud.js, js/fx.js, js/records.js (best laps, ghosts, trophies), js/util.js
js/log.js           the game log: a line per race, kept on the device until the player copies or sends it (Settings)
js/carmodels.js     loads the vehicle models in models/ (made in Blender by _dev/vehicles)
js/worlds/*.js      one file per world; js/worlds/index.js holds the cups and the menu order
img/                menu thumbnails and social preview images
vendor/             three.js r186 bundle
fonts/              Lilita One and Rubik
_dev/               developer notes, the world-building guide and test tools
app/                Android app (Capacitor wrapper, built by GitHub Actions; see app/README.md)
```

## Developing

- `_dev/README.md`: architecture notes, adding a world, test tools, publishing to the website.
- `_dev/WORLD_GUIDE.md`: how to build a world (units, camera, kit API, quality bar, performance budget).
- `_dev/tools/`: headless test driver and automated checks (AI laps, ramps, race starts, shortcuts).

## Credits and licences

- [three.js](https://threejs.org/) r186, MIT licence (`vendor/LICENSE-three.txt`).
- Fonts [Lilita One](https://fonts.google.com/specimen/Lilita+One) and [Rubik](https://fonts.google.com/specimen/Rubik),
  SIL Open Font License (`fonts/LICENSE-*.txt`).
- Recorded sounds: Freesound recordings released under CC0 1.0, edited for the game; each source is credited in
  `audio/CREDITS.md`. Music: original compositions, played by MuseScore with Muse Sounds, Surge XT and the Versilian Community
  Sample Library, or by FluidSynth with the GeneralUser GS SoundFont by S. Christian Collins (which piece is which: `audio/CREDITS.md`).
- Everything else (code, worlds, textures, cue sounds) is procedural and original to this project.
  No licence has been chosen for the project itself yet.
