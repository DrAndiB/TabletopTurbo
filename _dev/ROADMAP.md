# Tabletop Turbo: roadmap and idea bank

## After 1.9.1 (30 December 2026): the holes of The Big Cheese

The first log with the new cup (Hard, a phone held upright): Long Grass, Fridge Door and Duck Triathlon won by 2 to 4 s; on
The Big Cheese two races lost in the 5th and 6th tenth of the lap, where three holes throw a car back to the tunnel.
- A fall costs 6 to 9 s (measured), and that stays: it is the expert table. But the holes were hard to make out: the white
  road of the tunnel showed through them, and on an upright phone they come into view 1.1 to 1.2 s ahead. Now they are
  dark inside with a black and yellow edge, "Holes! Right, left, right" is announced 3 s before the first, and the markers
  at the screen edge point at them (`mark` on an `aiHazards()` entry: something that is always there).
- **Loophole closed**: straight across from the start of the spiral to the big drop skipped a sixth of the lap. A table
  can now say which drops to another floor count (`mayDrop`); 160 clumsy drives through the legal short cut all pass.
- **Log** (`RULES` 3): `dropped a floor at 47%`.
- Left alone: the rivals on the other three tables may be slow for a good driver, also in Pro (3 to 4 s behind the times in
  this log). To be decided with a log of Matched or Pro races there.

## After 1.9.1 (30 December 2026): the Topsy-Turvy Cup

Four tables that each race in a way the other 52 don't, each with a vehicle of its own (56 tables, 14 cups, 18 vehicles).
Tried out in a test copy first: "love the changed experience".

| Table | Level | New idea | Vehicle |
|---|---|---|---|
| Long Grass | easy | mown grass is faster than long grass, so the best line is the one you cut; moles | ride-on mower |
| Fridge Door | medium | the table stands upright: slow climbs, wild descents, and the door is slammed now and then | magnet car |
| Duck Triathlon | hard | one lap by road, water and air | rubber duck |
| The Big Cheese | expert | two floors; a hole drops you onto the lower one and you race on; mousetrap, cat's paw | clockwork mouse |

- **Duck Triathlon's flight** was hard to find in the first version: a rainbow road with running arrows and balloons marks
  the way, there is a hint before the first take-off, more time in the air before a car is put back, and a run-up after it.
- **The Big Cheese**: the upper floor turns to glass while your car is under it. Light is blended before the tone correction,
  so a bright floor veils far more than its opacity says: the slab goes down to 1 %. Loading took 10 s, now 3 s
  (`hollow()` only looks at the walls near by; the walls are the same to the last digit).
- Vehicles, scenery, engines, backgrounds, events and music are made like those of the other tables (`vehicles/`,
  `props/`, `sound/`). New: single recorded events such as the fridge door and the cat (`SHOTS` in `js/samples.js`).
- The other 52 tables race exactly as before (Pro and Matched, compared to the last digit).

## After 1.9.1 (29 December 2026): what the first log showed

Andreas's first pasted log (`RULES` 1, races of 29 December): Pro is close on most tables, but on a few the rivals were
held up by the table itself; put back for a shortcut without a warning; Viichten's doors caught him; Auto graphics stayed
on Medium on a phone with room to spare. `PRO` and the shortcut rule itself (`CUT`) are unchanged.
- **Rivals plan their way past what moves** (`Game.aiTiming`, hazards with `hit`, `run`, `lanes`): they pick a lane or a
  pace, and wait at the line only if nothing else works. Pro +2, average lap before and after, and the winner's time:

  | Table | Lap before | Lap after | Winner before | Winner after | Andreas |
  |---|---|---|---|---|---|
  | Boxemännchen Bakery (rolling pin, flour and egg) | 29.2 s | 24.9 s | 85 to 88 s | 72 to 75 s | 71.5 s |
  | Kinnekswiss on Ice (skaters) | 25.0 s | 23.7 s | 74 to 76.5 s | 69.5 to 72 s | 69.4 s |
  | Sushi Express (plates at the merge) | 26.6 s | 25.1 s | | | |
  | Gingerbread Village (cocoa) | 21.75 s | 21.05 s | | | |

  Toy Box Mayhem (railway, slime) and Watchmaker's Bench were tried too: no gain, left as they were. On the other 48
  tables a race runs exactly as before (52 tables, Pro and Matched, compared to the last digit).
- **Warnings**: "Shortcut! Back to the road" 0.2 to 0.6 s before the put-back (path and nose both have to lead over the
  limit, otherwise it cries wolf in every hairpin); Viichten's door 13 is announced about 3 s ahead, with the safe side.
- **Black screen at the Mëllerdall Icefall**: the ice block is put on the run in a single step, the physics took that for
  a speed of a million units a second and shot any car it touched off the map, with the camera behind it. An obstacle
  that jumps (`MOVER_JUMP`) now has no speed. Seven tables have such obstacles.
- **Auto graphics up to High**: after 20 s at full resolution on Medium with under 1 % slow frames the next race runs on
  High; back to Medium for a day if High has to cut its resolution below 85 %.
- **Log** (`RULES` 2): where on the lap time is won or lost (tenths), worked-out gaps when the wait at the end is
  skipped, and leaving after the finish counts as finished.

## After 1.9.1 (27 December 2026): settings apart, a game log

Andreas: the settings are a bit too much on the main screen; he likes the game log of Tabletop Trials and Towers; "the
balance in Pro feels great now" (so `PRO` stays as it is until a log says otherwise).
- Settings screen for sound, mini map, screen, graphics, frame rate, keys and the log; also from the pause menu.
- Game log (`js/log.js`, `RULES` 1). How it reads: `_dev/README.md`.

## After 1.9.1 (December 2026): comebacks in Pro

Phone test (24 December 2026): a lost lead in Pro still could not be won back. Two causes were left: a pack tows itself
(each car in the next one's slipstream, up to 10 % over its top speed) while the player behind drives alone, and Pro
drivers still corner up to 8 % faster.
- **Far ahead of the best human** (fading in from `PRO.easeFrom` 15 to `PRO.easeFull` 60 track units) a Pro driver gets
  no slipstream and eases off by up to `PRO.ease` (7 %) on straights and in corners. Near the player: full pace, as before.
- The ease-off has to act on the car's top speed too (`stepCar`): a computer driver over its pace only lifts, and a car
  at part throttle holds its top speed.
- Measured with a Pro driver in the player's seat, nine tables, 27 races per cell, median gap to the winner
  (wins in brackets). "Late" starts 2 s after GO, about 3.3 s behind once up to speed:

  | Player's Matched level | Start | 1.9.1 | tow off only | 2.8 % | 5 % | **7 %** | 9 % |
  |---|---|---|---|---|---|---|---|
  | 0 | clean | −1.7 s (4) | −1.3 s (3) | −1.2 s (6) | −1.1 s (3) | −0.9 s (3) | −0.7 s (5) |
  | 0 | late | −5.2 s (0) | −4.9 s (1) | −3.9 s (1) | −2.7 s (0) | −1.7 s (0) | −1.0 s (2) |
  | 6 | clean | −2.1 s (2) | −1.5 s (3) | −1.4 s (0) | −1.2 s (0) | −1.0 s (2) | −0.9 s (2) |
  | 6 | late | −6.0 s (0) | −5.4 s (0) | −4.2 s (0) | −3.0 s (1) | −1.8 s (0) | −1.1 s (0) |

## Version 1.9.1 (December 2026): Pro rivals in the same cars

Andreas (20 December 2026): in Pro, once the pack leads it seems much faster and catching up isn't really possible.
Cause: the Pro pace (three Matched levels above the player's, 1.5 % each) also raised the rivals' top speed and pull
beyond what their car can do (pull by 1.5 times as much), while the player's car stays at its own top speed and has no
catch-up. Levels built up in Matched made it worse (Matched 6 meant Pro drivers 13.5 % faster on every straight).
He chose: the same cars for everyone, and a smaller Pro margin.
- **Same cars** (`PRO.topMax`, `Game.cpuTopMax`): in Pro, a computer driver's top speed and pull are at most 2.5 %
  above its car's own, including the push for drivers behind the player. The rest of the pace still shows in the
  corners (`MATCH.corner`, up to `PRO.cornerMax`, 8 %). Matched and the fixed skills are unchanged.
- **Smaller margin**: Pro drivers are two Matched levels above the player's (was three), between 2 and 10.
- **`delay=<s>` in `_dev/tools/checks/rivals.js`**: the stand-in starts s seconds late, to test a race won back.
- Measured with a Pro driver in the player's seat, two Pro races on each of the 36 tables (72 races per row):

  | Player's Matched level | Start | 1.9 wins / podiums | 1.9.1 wins / podiums | median gap 1.9 → 1.9.1 |
  |---|---|---|---|---|
  | 0 | clean | 2 / 23 | 8 / 30 | −2.3 s → −1.6 s |
  | 0 | 2 s late | 1 / 6 | 0 / 14 | −5.8 s → −5.1 s |
  | 6 | clean | 0 / 6 | 2 / 32 | −6.4 s → −2.0 s |
  | 6 | 2 s late | 0 / 1 | 1 / 7 | −9.3 s → −6.0 s |

  A lost lead can now be closed on the straights, but a bad start is still rarely won back over three laps. If it
  still feels hopeless: a slight ease-off (under 3 %) for a Pro driver leading by a lot.

## Version 1.9 (December 2026): a challenge again

Andreas (15 December 2026): with the look-ahead camera the game became mostly too easy on the phone; the challenge
had been seeing the road, not the rivals or the driving. Matched drivers always seemed slower than Hard ones. The Nile
hippo didn't do anything. He chose: rivals that race you, driving rewards (hard to balance, but worth a try), tougher
opponents once a cup is won, the old camera back for those, and fair warnings for hazards that otherwise come down
to luck (the stage's trap doors, the Nile's boats).
- **Matched reworked** (`MATCH` in game.js, records.js): level 0 is now a Hard driver's pace (it was a Normal driver's,
  so the drivers started at about 92 % of Hard on every table), above Hard they also corner faster (a share of the
  extra pace, at most 8 %), they aim for a dead heat instead of the player winning by a second, a result moves every
  other table the player has raced by a third as much, and catch-up is off with them. New storage key (pace.v2):
  the old levels meant something else. Measured with a stand-in driver: five races in a row on two tables all
  finished within 2 s (wins and losses).
- **Racecraft** (`CRAFT`, `SKILLS.craft` in ai.js): drivers defend against a human close behind (they move across to
  cover that side, deciding again every 0.75 s / craft, so a quick switch gets past), tuck into the slipstream of a
  car ahead on straights (the old overtaking then takes them past), and Pro drivers lean on a human alongside.
  Normal 0.4, Hard and Matched 0.8, Pro 1. Measured: CPU respawns up from about 0.3 to 0.5 a race (more contact).
- **Pro championships** (`PRO` in game.js, main.js): a Standard / Pro switch under the cups; Pro opens per cup once it
  is won (gold), for one human driver. Pro drivers (a new skill: a little faster and sharper than Hard, craft 1) run
  three Matched levels above the player's level on each table (at least 2), no catch-up, the close camera without the
  look-ahead (`noSoloCam`), drifting on every table but the boats, hovercraft and bumper cars (a brake tap while
  steering, steer out to boost; CPU drivers only start a slide where the road is at least 15.5 wide, or they went
  off narrow tables), and each wall hit scrubs 0.22 of the speed along the wall instead of 0.12. Own trophies
  (`<cup>:pro`) and stars (stars-pro.v1); Catch-up and Rivals are hidden in the lobby. Measured with a stand-in at
  Matched level 0: mostly 3rd and 4th, 1-5 s behind.
- **Hazard warnings** (`Game.updateHazardMarks`, `HAZ`): a pulsing "!" at the screen edge points at a hazard on the
  road ahead (up to 80 units) that is about to act and still off screen; red while it acts. Worlds list them with
  `hazardMarks(time)`, else the Time Machine tables' `aiHazards()`. Opening Night: the traps, whose cracks now glow and
  creak for 1.3 s (0.95 s) and are heard a little before they come into view. Nile Cruise: the crocodiles, the
  feluccas (which now sound a horn as they set off across the river) and the hippo.
- **The hippo** (nile.js `HIPPO`): at the edge of its pool, its head in the river (solid while up). Every 8 s:
  bubbles, it surfaces with a grunt, yawns (head back, jaw down), shuts its jaws with a splash and a wave rolls
  across the river, pushing boats within 17 units inwards by about 10 units/s, towards the water hyacinth.
- Tools: `checks/rivals.js` (full races with a computer driver in the human seat: place, gap, Matched level).

## Version 1.8 (in progress, November 2026): playing alone on a phone

Andreas plays mostly alone, on a phone, mostly championships (12 November 2026). His two complaints: hazards that
come into view too late to avoid (worst in portrait), and computer drivers that are hard to beat on some tables and
far behind on others.
- **Done (1.8.2, 15 December): a clear message when 3D graphics can't start.** If the browser has no WebGL
  (hardware acceleration off, a blocked or crashed graphics driver, remote desktop), the loading screen now says so,
  with what to try and a Try again button, instead of spinning forever with an uncaught error in the console.
- **Done (1.8.1, 4 December): two fixes brought over from Gudde Rutsch!** The engine loops no longer swell and
  dip at top speed (loops re-cut at a clean seam and levelled, revs with a little inertia, level eased). On the dark
  tables a car that drops out, waits for a respawn or blinks after one no longer stalls the game: its headlight
  stays in the scene, switched off (`showCar` in cars.js), because three.js rebuilds every lit shader when the
  number of lights changes (measured: a 0.5 s frame and 14 to 16 shaders at each new count, now none).
- **Done: solo camera** (`soloFocus`, `SOLO_CAM` in game.js). With one human driver the view frames the car and the
  road about a second ahead, compensates the camera's trailing lag, and widens by up to 1.5x upright (1.3x flat).
  Measured with a CPU at the wheel on four tables: the road 0.9 s ahead is on screen 95-100 % of the time (before:
  6-26 %). Head-to-head and shared-screen races are unchanged.
- **Done: Matched computer drivers** (`MATCH` in game.js, levels in records.js). A fourth setting for the rivals and
  the new default: drivers that corner like Hard ones, whose top-speed level per table moves after every race
  towards the player winning by 1 s (up to 4 levels of 1.5 % a race). A table never raced starts from the average of
  the others; during a race, drivers behind the player get up to 10 % more speed. Only with one human, in races and
  championships. First version (Normal drivers, 2 levels a race) was far too slow for Andreas: reworked the same day.
- **Done: hazard-aware computer drivers** (`aiDodge` in game.js, `aiHazards()` per world): they steer for the free
  side of a timed hazard or slow down to arrive after it. Listed so far on the Time Machine Cup tables only (T-rex,
  knights, catapult, cannon, tentacles, lasers, robot arms); on Robo Rumble they lap about 15 % faster for it.
- **Done: career stars** (records.js, main.js): best race result per table with one human and at least two rivals
  (3 won, 2 second, 1 third; at most 1 against Easy), shown on the table cards, as a total, and after a race.
- **Done: visual pass over the Time Machine Cup.** Dino Dash: stegosaurus the right way round, the brachiosaurus's
  neck sways and dips and its tail swishes, a pterodactyl rocking on its wire, the skeleton's skull and tail,
  raptors, boulders, footprints, reeds, lava. Castle Siege: windmill with turning sails, wheat fields, peg-doll
  people, a dragon beating its wings, seamless grass. Pirate Cove: a galleon with a deck and bow, reefs, a wreck, a
  sea serpent, rowing boats. Robo Rumble: dark roofs with roof lights, street lamps, an energy core, a giant robot,
  a radar dish.
- **Done: detail pass over the Time Machine Cup** (Andreas: "add more detail to the new tracks"). Shared builders
  in `_tm.js` for a painted ground (`groundCanvas`: a canvas over the whole mat with soft bands along the track,
  blobs, dots, labels, borders), sign boards, bunting, flat pictures and road decals. Dino Dash: a printed play mat
  (dirt shoulder, stream and pond, place names, compass), a bigger table with a picture book, a tub of dinosaurs, a
  cup, crayons, a drawing, a ruler and a magnifying glass, an ankylosaurus, two parasaurolophus, hatchlings, logs,
  mushrooms, flowers, grass, a glowing smoking volcano, dragonflies. Castle Siege: a painted board (farmland,
  lanes, cobbled courtyard, chequered frame), arrow slits, banners, torches, sentries, a stable, a smithy, a hay
  cart, a siege camp with a fire, sheep, an orchard, a scarecrow, flags that stir. Pirate Cove: painted water
  (channel, shallows and foam, reefs, the whirlpool's pit), grass, bushes, crabs and starfish on the islands, a crew
  of peg pirates, a campfire, a fort, rigging and a crow's nest, gulls, dolphins, beach things beside the tray. Robo
  Rumble: one painted and one glowing circuit-board canvas with the neon spilling off the road, a start gantry,
  lane dashes, warning stripes before the lasers and under the guards' arms, roof units and blinking beacons,
  drones, a monorail, neon adverts, searchlights, a workbench round the mat (kit box, mug, soldering iron,
  screwdrivers, gears, plans). Dino Dash and Robo Rumble now end at the table edge, not the mat edge. New thumbnails.
- **Done: lettering pass over all 36 tables** (Andreas: "check the individual assets", a wine crate with badly
  placed lettering). Two new tools did the looking: `lettercheck.py` works out from the geometry whether each piece
  of lettering faces the player, is mirrored, upside down, hidden behind something or drawn past the edge of its
  canvas; `assetshots.py` photographs every lettered object close up. Found and fixed, among others: Crémant Curves
  (bottles through the crate's front panel, the lid's name sideways and cut, the winery sign under the eaves and too
  wide for its board), labels turned to the wall (shampoo, sake, three glue bottles, ale), signs nobody could see
  (the stage's trap room sign inside the curtain, the inn's name under its balcony, the sushi wall menu under the
  wall's cap, trees and a flag in front of the Castle Siege sign), a mirrored menu card, tent cards leaning the wrong
  way, a sideways title card and sideways drawings, an upside-down flour bag, a start grid whose slot 4 had no
  number, a calculator missing its first digit, cut-off names on stickers, signs, boxes and rulers. textures.js now
  squeezes any label text that would overshoot its canvas (`fitText`), because Georgia, Arial and Impact are
  whatever the device has.
- **Still open:** medal times in time trial; warning markers for hazards outside the view; hazard lists for the
  older cups (doors, trains, trapdoors already have their own driver logic there).
- **Idea bank from the same brainstorm:** challenges per table, a daily race, unlockable paint jobs, named rivals,
  elimination and checkpoint modes, tilt or slider steering, a left-handed layout, haptics, resuming a championship,
  a 30 fps battery saver, cloud save.

## Version 1.7 (built November 2026): the Time Machine Cup

Andreas asked for "four more tracks, surprise me" (12 November 2026). Four toy sets from four ages, easy to expert,
every hazard telegraphed and periodic. The four worlds share their builders in `js/worlds/_tm.js` (toys merged from
vertex-coloured parts into one mesh each, the table, the road ribbon, edge markers, blasts).
- **Dino Dash** (4x4, easy): a prehistoric play set on a felt mat. A toy T-rex rears back, then tips forward and snaps
  at the lane beside it; a stegosaurus sweeps its tail across the inside of the road; a rib cage to drive through, a
  dirt hump, a tar pit, eggs to shove about, a brachiosaurus with its neck over the road.
- **Castle Siege** (rally, medium): a wooden-block castle. Jump the moat off the half-raised drawbridge (fall in and
  you restart with a run-up), through the gatehouse and the courtyard with its barrels; two jousting knights on
  wheels charge across the west road (a bell first); a catapult lobs wooden balls at two marks that glow first; mud.
- **Pirate Cove** (speedboats, hard): a paddling tray with islands. A whirlpool to ride or avoid, rapids in the
  narrows, a galleon firing at two foam marks, a kraken reaching four tentacles into the lanes in turn, flotsam.
- **Robo Rumble** (formula, expert): a tin-robot city on a circuit-board mat at night. Boost pads, two laser gates
  that close one half of the road and then the other (and throw you back), two guard robots slamming an arm across
  the inside lane (red eyes first), a conveyor belt against you, a ramp over sleeping service robots, coolant.
- Synthesised music and backgrounds; no new vehicles or cue sounds (snap, bell, clank and tick are reused).
- Not done yet, worth a review round: CPU drivers do not time the knights, the arms or the lasers (they take the
  hits); the worlds are plainer than the Pharaoh Cup tables (fewer fine props, simpler ground textures).

## Version 1.6 (built October 2026): the Pharaoh Cup

Andreas asked for "an egypt cup" (30 October 2026). Four tables from easy to expert, each with a new vehicle or a
signature hazard, every hazard telegraphed and periodic:
- **Giza Sandpit** (dune buggy, easy): a child's sandpit on a garden patio sculpted into the Giza plateau. Bucket
  pyramids, a sand sphinx, a packed-sand ramp that jumps the "Nile" trench (fall in and you restart with a run-up),
  a dune hump, a toy camel caravan crossing on a string with tin bells first, a mud patch, pushable moulds.
- **Nile Cruise** (speedboats, medium): a school diorama of the Nile at Aswan. The cataract's white water carries
  you through two or three lines between granite boulders, a gentle current against you on the way back, toy
  crocodiles whose eyes surface before they lunge into the outer lane, feluccas tacking across as traffic.
- **Pharaoh's Tomb** (4x4 trucks, hard): a museum cutaway of a pyramid's chambers, dark with torches and headlights.
  Up the Grand Gallery to the King's Chamber and down again; three stone doors drop in a green wave you can learn
  (lamps, dust and a grinding rumble first; queued cars wait), sand pours from cracked ceiling blocks.
- **Sandstorm Valley** (rally, expert): a sunset diorama of a valley of royal tombs. Up the temple terraces, a
  colonnade slalom, a cliff ledge, a jump across the wadi; every 21 s a sandstorm sweeps across from the east (a
  camp horn first) and its crosswind pushes you sideways, then leaves sand drifts on the road.
- **Dune buggy** (`buggy`): light, quick off the line and sure-footed in sand; it borrows the rally car's recorded
  engine.
- Synthesised music in the hijaz scale (oud, qanun, ney, darbuka rhythms) and backgrounds; new cue sounds: the
  crocodile's snap, the stone doors' grind, the storm's gusts, a camel's tin bell.

## Version 1.5 (built October 2026): the Mayhem Cup

Andreas asked for "a new challenging cup, 4 tracks, go crazy" (28 October 2026). The hardest cup in the game, each
table built round a moving floor, every hazard telegraphed and periodic:
- **Sushi Express** (formula): a conveyor-belt sushi counter. The road rides the belt with it (a boost) and against
  it (a headwind), plates ride the belt as traffic, an express delivery tray shoots across the loop.
- **Vinyl Frenzy** (hovercraft): a club DJ booth. Two spinning records (one slingshot, one against you), tone arms
  that swing in, mixer faders sliding across the road in a wave, speakers that shove cars on every kick (124 bpm,
  the music locked to it).
- **Opening Night** (rally): a set designer's theatre model during the show. A revolving stage carrying scenery
  through the road, a trap room with trapdoors in sequence, flying flats and a swinging sandbag, the orchestra pit.
- **Eruption!** (monster truck): a science-fair volcano erupting every 20 s. Foam surges flood two crossings (beat
  it or wait), lava bombs land on glowing target rings, boulders roll down across the terrace.
- Synthesised music and backgrounds for now (Vinyl Frenzy's is beat-locked).

## Version 1.4 (built October 2026): the Drift Cup

Moved up from the idea bank on 26 October 2026. Decided with Andreas: a drift boost (not a score mode), started by a
brake tap while steering (no extra key), only on the four new tables, with a new drift car.

- **Drift mechanics** (`DRIFT` in physics.js, CPU drifting in ai.js): a brake tap while steering kicks the tail out;
  hold the slide to charge sparks (blue, then orange); steer out of it for a boost. Hints for new players.
- **Drift car** (`drifter`): a wide rear-drive coupé with flared arches, a big wing and gold wheels.
- **Four tables, easy to expert:** Butter Slide (a baking worktop), Switchback Pass (an alpine pass diorama with
  three linked hairpins and a gorge), Ten-Pin Drift (real-size bowling lanes, gutters and pins, a rolling ball),
  Neon Rooftop (a night diorama of a car park and roofs, with a jump across an alley).
- Synthesised music and backgrounds for now; recorded versions can be rendered in the sound lab later.
- Also in this round: portrait play and the Screen setting in the Android app, the camera leading the car when the
  phone is upright, recorded music and backgrounds (engines back to the synthesised voices).

## Version 1.3 (built October 2026)

All ten items below are in 1.3.

Collected while playing the 1.2 web version and the first Android preview (October 2026). Each item has a short
note on the plan agreed so far. Items 1–9 are fixes and polish; item 10 is new content.

1. **Brake button for touch controls.** Today touch only brakes when both sides are held, so you can't steer and brake
   at once (hard with boats and hovercraft). A visible brake button by the right thumb that works together with
   steering, and reverses when held at a standstill.
2. **Close the remaining shortcuts.** Cuts shorter than `maxShortcut` (45 track units) are not caught, and a sharp
   hairpin can still be cut for a big gain, e.g. the hairpin on Watchmaker's Bench. Fix it per corner (tighter
   limit or an invisible barrier), then scan all 16 tracks for other corners where cutting pays off.
3. **Automatic reset for stuck cars.** Back on track after 6 s without forward progress (measured along the track,
   so pushing against a wall counts as stuck). The timer pauses while a world says the car is waiting at a closed
   crossing or gate. A "Stuck? Back on track in 3…" hint first. For CPUs too. Measured waits with CPU drivers
   (Oct 2026): train crossings 2.4–3.3 s, sluice gates 2.6 s; the longest real stops (4–5.2 s) were cars tangled
   on Homework Hustle, Reaction Rally and Watchmaker's Bench.
4. **More time for CPUs to finish.** The race now ends 1.5 s after the last human finishes. Keep it running up to
   ~8 s longer (or until every CPU is home) so they get real finish times; the rest are ranked by distance with a
   "+0.3 lap" gap. Tap or Enter skips. Optionally the camera turns to the cars coming up to the line.
5. **Mini map.** Small top-down track outline turned to match the camera, a dot per car in player colours (humans
   bigger, ghost as a hollow dot). Setting "Mini map: Auto / On / Off", M toggles in a race. Auto shows it in Race,
   Championship and Time trial with one human; off in head-to-head and with several humans. Bottom-left on
   keyboard, bottom-centre on touch.
6. **Turbo start for touch and Easy keys.** Auto-gas drivers can't do one today (`autoGas` skips them). During the
   countdown, a touch (or either steering key for Easy keys) counts as gas: last 0.3 s before GO = turbo,
   held since before the last beep = bogged launch. Hint "Tap at GO for a turbo start!" for touch players.
7. **Engine and skid sounds per vehicle type.** Today all ten vehicles share one synth and the tyre squeal.
   Sports: as now, smoother. Formula: high whine, more gears. Rally: raspy, gravel crunch. 4x4: low diesel chug.
   Monster truck: deep burble, heavy landings. SUV: quiet purr. Rover: electric whine, servo whirr, sand hiss.
   Speedboat: outboard buzz, spray hiss, splash landings. Hovercraft: fan whoosh, air hiss. Snowmobile: two-stroke
   rattle, snow crunch.
8. **Music and background sounds per track.** Races have no music today. One original, procedurally generated
   piece and an ambient layer per track (breakfast pop with kettle and birds, lounge jazz at the pool table,
   theremin on Mars, organ waltz in the dollhouse, harpsichord in time with the balance wheel on Watchmaker's
   Bench, and so on). Sounds as cues: train whistle before a crossing, sluice gates clank before they move, the
   escapement tick. A layer added on the final lap. Music ducks under the engines. Separate music and effects
   settings. Can ship in stages.
9. **New hovercraft model**, after Andreas's RC hovercraft: white deck with long sides and rounded ends, fat
   segmented black skirt, long low cabin with dark windows and a band in the player's colour, ribbed roof with a
   mast and the race number, twin ducted fans with stripes in the player's colour and a rudder behind each fan.
   Same footprint, so handling and collisions stay as they are.
10. **Grand Duchy Cup: four Luxembourg-inspired tracks** as their own cup, a fifth cup alongside the other four, ordered
    easy to expert (moved up from the idea bank on 15 October 2026). Each one a different kind of tabletop scene of
    a real place; generic and original designs, no real logos.
    1. *Crémant Curves* (easy): a Moselle wine tasting. Vineyard terraces of stacked trays, a blue fabric runner as
       the river with a riverboat, crémant glasses and corks, grapes to push, a spilled-wine slick. 4x4 truck.
    2. *Fouer Frenzy* (medium): the Schueberfouer at night. Lit stalls (Gromperekichelcher, Fouerfësch), a Ferris
       wheel, a roller-coaster section for jumps, a run through a bumper-car rink (also the first battle arena later).
       New vehicle: **bumper cars** (decided): rubber bumper ring, pole up to a sparking ceiling grid, extra-bouncy
       collisions, an electric hum for the vehicle sound (item 7).
    3. *Grund Prix* (hard): a model-maker's diorama of Grund and Clausen. Cobbled road along the winding Alzette with
       bridges and a ford, a tunnel through the Bock casemates rock, a loop round Neimënster's cloister, weaving
       through the arches of the railway viaduct with a model train above, a hairpin climb past the Wenzel wall to the
       Rham plateau. A little tourist train as a moving hazard. Rally car.
    4. *Old Town Jigsaw* (expert): a half-finished jigsaw of the Ville Haute on a coffee table. Tight streets past the
       Knuedler market, the palace sentry box, the cathedral and the Gëlle Fra; the Chemin de la Corniche along the
       puzzle's edge (fall off); a jump between puzzle sections as the Adolphe Bridge; missing pieces are holes,
       loose pieces can be pushed. Formula racer.

## Gudde Rutsch! (December 2026)

**Done (25 December 2026):** its four cups are in the main game too (13 cups, 52 tables), and all sixteen tables and the
bobsleigh are remodelled in Blender like the rest of the game.

The Christmas edition became its own game, "Gudde Rutsch!" (`gudde-rutsch.html`, website `/demos/gudde-rutsch/`):
sixteen Luxembourg tables in four cups that follow the season, easy to expert, one Grand Duchy Cup table reused in
each cup in winter dress; a cup opens each week (6, 13, 21, 28 December; the last two moved from Sunday to Monday on 17 December 2026 for the LinkedIn posts). Andreas's decisions (3 December 2026):
the name, its own identity apart from Tabletop Turbo, no Advent-calendar menu (too late for this year), collecting
Boxemännercher as its own mechanic, Christmas vehicles, a drift-oriented final cup, build everything and release
gradually by date.

1. **Kleeschen Cup** (easy, opens 6 December), **built**: Slipper Sprint, Crémant Curves in winter dress,
   Boxemännchen Bakery, Am Himmelsland.
2. **Wantermaart Cup** (medium, 13 December), **built**: Wantermaart Frenzy (Fouer as the Christmas market, the
   Gëlle Fra by the big wheel), Kinnekswiss on Ice (hovercraft; skaters, an ice machine, the lit heart, the fountain, Villa Vauban, the pirate ship), Viichten
   Advent (snowmobiles; calendar doors as trapdoors, the chairlift, pop-up castle), Barbara's Gallery (rally cars;
   ore tubs, a timbered gallery, a blast, Saint Barbara's niche, Belval).
3. **Chrëschtdag Cup** (hard, 20 December), **built**: Grund Prix in snow (a snow sheet over the terrain, snow on
   every roof, fairy lights on the bridges and across the Rives, black ice), Beemchen Circuit (buggies under the
   Christmas tree; a wooden toy train crosses the wrapping-paper road twice, baubles, tinsel, the crib), Midnight
   Träipen (SUVs on a tea towel in the kitchen after Metten; the pan spits, mash, apple sauce, a Bûche de Noël
   ramp, the Advent wreath), Findel Freight (lorries at night; a freighter lands in the lane beside the road and
   taxis across to its hangar, jet blast from a second one, de-icing fluid). Still with stock vehicles: a wooden
   toy train and a yellow mail van were the ideas for skins.
4. **Silvester Cup** (expert, 27 December; all drift), **built**: Old Town Jigsaw on New Year's Eve (drift cars
   with more grip, rockets, confetti, the year in gold), Rout Bréck Rush (drift cars; the red bridge with black
   ice over the Pafendall valley (cut into the table: `table({ slab: false })`, a parapet round the rim), the
   roundabout, a tram shuttle crossing, Philharmonie, MUDAM with the Dräi Eechelen, the court's towers, d'Coque,
   the lift), Mëllerdall Icefall (bobsleighs in an ice channel between snow banks; sandstone
   towers, the frozen Schiessentümpel, blocks of ice that fall on half the run), Stroke of Midnight (bobsleighs
   on the party table; the bend runs round a clock face whose second hand sweeps its inside against the
   traffic, a table bomb, spilt crémant, streamers, corks). New vehicle `bob`.
Still open: the Luxembourgish on the props (letter, recipe card, signs, banners) needs a native speaker's eye;
a present-delivery round was the alternative mechanic; spares: a Stolzembourg stollen, the Schengen three-border
run, a frozen Upper Sûre lake.

## Idea bank (not for the next version)

- **Spares from the Topsy-Turvy Cup:** Toy Car Park (lift or spiral ramp, tow trucks), Tier Drop (wedding cake, teacups),
  Chest of Drawers (roller skates), Labyrinth (tilting board, hamster balls), Salad Bowl Speedway (banked walls, fruit on
  wheels), Ant Farm (forking tunnels, beetles), High Tide (sand yachts), Grand Piano (metronomes on wheels).
- **More Luxembourg tracks** (spares from the Grand Duchy Cup brainstorm): Kirchberg (red bridge, tram,
  Pfaffenthal lift), Vianden (castle, chairlift), Mullerthal (sandstone gorges), Esch-Belval blast furnaces (could
  double as an industrial drift track).
- **Drift score mode.** Points for slide angle, speed and duration, with combos, as its own mode on the Drift Cup
  tables (the boost is in 1.4).
- **Battle mode on arena tracks.** Enclosed arenas instead of laps (a dinner plate, a frying pan, a chessboard).
  Possible rules: push everyone off (sumo), tag or hot potato, capture the flag; possibly power-ups.
