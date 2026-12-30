"""Build the vehicles:  blender --background --factory-startup --python build.py -- <work folder> [type,type,...]
Writes models/<type>.car for the game and <work>/<type>.blend to look at."""
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True
from vh_lib import *
import cars_a, importlib
mods = [cars_a] + [importlib.import_module(m) for m in ('cars_b', 'cars_c', 'cars_d') if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), m + '.py'))]
a = sys.argv[sys.argv.index('--') + 1:]; work = a[0]; ALL = ['sports', 'rally', 'drifter', 'suv', 'formula', 'truck', 'monster', 'buggy', 'rover', 'boat', 'hover', 'bumper', 'snowmobile', 'bob', 'mower', 'magnet', 'duck', 'mouse']
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'models'); os.makedirs(OUT, exist_ok=True); os.makedirs(work, exist_ok=True)
for t in (a[1].split(',') if len(a) > 1 else ALL):
    fn = next((getattr(m, t) for m in mods if hasattr(m, t)), None)
    if not fn: print('no', t); continue
    t0 = time.time(); reset(); v = fn(); groups = {'body': v['body'], **v.get('meshes', {})}; at = {k: [(np.eye(3), (0, 0, 0))] for k in groups}; res = {}
    # the body is baked with its wheels and moving parts in place, each of these on its own
    guests = [p.moved(MZ if w['p'][2] < 0 else np.eye(3), w['p']) for w in v['wheels'] for p in v['meshes'].get(w['m'], [])] + [p.moved(rot('z', n['rot'][2] if 'rot' in n else 0) @ (MZ if n.get('flip') else np.eye(3)), n['p']) for n in v.get('nodes', []) if n.get('shade', True) for p in v['meshes'][n['m']]]
    obs = {k: obj(k, g) for k, g in groups.items()}; go = obj('guests', guests) if guests else None
    for k, o in obs.items():
        for j, q in obs.items(): q.hide_render = j != k
        if go: go.hide_render = k != 'body'
        res[k] = pack(groups[k], bake_ao(o))
    if v.get('decals'):
        tg = v.get('decal_on') or [p for p in v['body'] if p.mat in ('body', 'dark', 'white', 'metallic', 'glass', 'amberpaint')]; ps = [patch(c, r, tg, dn, up) for c, r, dn, up in v['decals']]; off = np.cumsum([0] + [len(p[0]) for p in ps])
        res['decal'] = dict(pos=np.concatenate([p[0] for p in ps]), nrm=np.concatenate([p[1] for p in ps]), uv=np.concatenate([p[2] for p in ps]), idx=np.concatenate([p[3] + o for p, o in zip(ps, off)]))
    n = write(os.path.join(OUT, t + '.car'), res, dict(type=t, wheels=v['wheels'], nodes=v.get('nodes', []), **v.get('meta', {})))
    uses = {k: sum(w['m'] == k for w in v['wheels']) + sum(q['m'] == k for q in v.get('nodes', [])) for k in res}; uses['body'] = uses['decal'] = 1
    print(f"BUILT {t:10} {sum(len(m['idx']) * uses[k] for k, m in res.items()):6} triangles on screen, " + ', '.join(f"{k} {len(m['idx'])}" for k, m in res.items()) + f', {n / 1024:.0f} KB, {time.time() - t0:.0f} s', flush=True)
    for q in bpy.data.objects: q.hide_render = False
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(work, t + '.blend'), compress=True)
