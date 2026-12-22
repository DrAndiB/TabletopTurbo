"""Build a table's objects:  blender --background --factory-startup --python-exit-code 1 --python build.py -- <table> <work folder> [name,name]
Writes models/<table>.props for the game (with names given only a .blend and no game file) and <work>/<table>.blend."""
import importlib, os, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path[:0] = [HERE, os.path.join(HERE, '..', 'vehicles')]; sys.dont_write_bytecode = True
from vh_lib import *
a = sys.argv[sys.argv.index('--') + 1:]; table, work = a[0], a[1]; mod = importlib.import_module(table); P = mod.PROPS; reset(); bpy.context.scene.world.light_settings.distance = 2.5; res = {}; x = 0
for n, fn in P.items():
    if len(a) > 2 and n not in a[2].split(','): continue
    t0 = time.time(); parts = fn(); ob = obj(n, parts); [setattr(q, 'hide_render', q != ob) for q in bpy.data.objects]; res[n] = pack(parts, bake_ao(ob)); "DBG" in os.environ and print(n, [(p.mat, len(p.F)) for p in parts if len(p.F) > 60]); print(f"BUILT {n:11}{len(res[n]['idx']):6} triangles {len(res[n]['pos']):6} vertices {time.time() - t0:.0f} s", flush=True)
if len(a) < 3: print(f"WROTE {write(os.path.join(HERE, '..', '..', 'models', table + '.props'), res, dict(table=table, **getattr(mod, 'META', {}))) / 1024:.0f} KB")
for q in bpy.data.objects: q.hide_render = False; q.location.x = x; x += 16
os.makedirs(work, exist_ok=True); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(work, table + '.blend'), compress=True)
