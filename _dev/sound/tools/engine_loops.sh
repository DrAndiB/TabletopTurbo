#!/bin/sh
# Cut the seamless engine loops (work/loops/<type>.wav) from the raw recordings; build_assets.py engine encodes them.
# Each window starts at the steadiest stretch found by steady.py; --flat 0.3 levels out slow swell (it made the engine throb).
# usage (from _dev/sound): sh tools/engine_loops.sh      needs ffmpeg on PATH
set -e
python -E -P tools/make_loop.py raw/engine/669623.mp3 work/loops/sports_mid.wav --from 15.5 --to 20.5 --len 3.0 --f0lo 100 --f0hi 140 --mono --hp 25 --flat 0.3
while read t f a; do
  b=$(python -c "print($a+4.6)")
  python -E -P tools/make_loop.py raw/$f.mp3 work/loops/$t.wav --from $a --to $b --len 3.0 --mono --hp 25 --flat 0.3
done <<'END'
formula veh/481726 10.2
rally veh/141459 34.0
truck veh/487152 3.5
monster veh/213977 18.5
suv engine/748027 8.6
boat veh/637744 69.6
hover veh/162251 22.6
snowmobile veh/560870 2.3
rover veh/824119 36.1
bumper veh/846905 6.7
END
# these two wander in pitch, so they are held steady first
mkdir -p work/flat
python -E tools/flat_pitch.py raw/veh/331707.mp3 work/flat/buggy.wav --from 38.4 --to 44.0
python -E tools/flat_pitch.py raw/veh/496171.mp3 work/flat/drifter.wav --from 12.8 --to 18.4
for t in buggy drifter; do python -E tools/make_loop.py work/flat/$t.wav work/loops/$t.wav --from 0.1 --to 5.0 --len 2.4 --mono --hp 25 --flat 0.3; done
# the bobsleigh has no engine: skis racing down a slope, a little heavier
python -E tools/make_loop.py raw/engine/558792.mp3 work/loops/bob.wav --from 147.6 --to 153.0 --len 3.0 --mono --hp 25 --flat 0.3 --noise --low 7
# Topsy-Turvy Cup: a lawn tractor; a mains hum with a small motor under it; a bath toy's motor; clockwork, once more at half speed below itself
python -E tools/blend.py work/flat/mower.wav 4.9 raw/topsy/371454.mp3@115.7,hp=70 raw/topsy/371454.mp3@115.7,hp=600,db=-2
python -E tools/make_loop.py work/flat/mower.wav work/loops/mower.wav --from 0.05 --to 4.85 --len 3.0 --mono --hp 30 --flat 0.3
python -E tools/blend.py work/flat/magnet.wav 5 raw/topsy/613565.mp3@25,drive=2.5,hp=90,lp=2600 raw/veh/846905.mp3@6.7,db=-3,hp=120
python -E tools/blend.py work/flat/duck.wav 4.2 raw/topsy/437637.mp3@19.5,hp=90,lp=5000
python -E tools/blend.py work/flat/mouse.wav 5 raw/topsy/698991.mp3@16,hp=250,lp=4200 raw/topsy/698991.mp3@30,hp=120,lp=1500,rate=0.5,db=-4
python -E tools/make_loop.py work/flat/magnet.wav work/loops/magnet.wav --from 0.1 --to 4.9 --len 2.6 --mono --hp 60 --flat 0.3
python -E tools/make_loop.py work/flat/duck.wav work/loops/duck.wav --from 0.05 --to 4.15 --len 2.6 --mono --hp 60 --flat 0.3 --noise
python -E tools/make_loop.py work/flat/mouse.wav work/loops/mouse.wav --from 0.05 --to 4.9 --len 3.0 --mono --hp 80 --flat 0.2 --noise
