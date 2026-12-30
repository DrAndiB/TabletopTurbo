// The game log: one line about every race, so the game can be tuned to how it is really played. It stays on this
// device until the player copies or sends it (Settings); nothing is uploaded.
//
// main.js opens a RaceLog when a race starts (game.log) and files it when the race is over or given up. game.js tells
// it what happens on the way (this.log?.…); it only listens and never changes the driving. RULES goes up by one
// whenever the rivals, the cars or the tables change in a way that matters for results, so that races under different
// rules are not mixed up.
import { storeKey } from './edition.js';
import { formatTime } from './records.js';

const KEY = storeKey('tabletop-turbo.log.v1');
export const RULES = 3;                  // 2: rivals find their way past more hazards, 3: The Big Cheese's holes easier to see (December 2026)
const KEEP = 400, SHOWN = 100;           // entries kept, entries in a copy
const HIT = 15, HIT_GAP = 0.6;           // a knock counts from this strength on, once per so many seconds

// ---------- what happens during one race ----------
export class RaceLog {
  // info: { mode, cup, nr, races, nth } (mode as in the lobby; cup, nr, races: which race of which championship)
  constructor(game, info) {
    this.game = game; this.info = info;
    this.level = game.paced ? game.paceLevel : null; // the rivals' level before the race
    this.me = new Map();     // per human driver: what happened to them
    this.cross = new Map();  // per car: race time at the end of each lap
    this.tenths = new Map(); // per car: race time at every tenth of a lap, from the first time over the line
    this.rounds = '';        // head-to-head: who won each round
    this.pauses = 0; this.frames = 0; this.ms = 0; this.slow = 0; this.scale = 1;
  }
  of(e) {
    let m = this.me.get(e.colorIndex);
    if (!m) this.me.set(e.colorIndex, m = { lost: {}, walls: 0, cars: 0, boosts: 0, turbo: 0, bog: 0, laps: [], places: [], hitAt: {} });
    return m;
  }
  // put back on the road, or thrown back to a lower floor: why ('fall', 'off', 'cut', 'stuck', 'behind', 'drop') and where on the lap, in percent
  lost(e, why) {
    if (!e.human) return;
    const g = this.game, l = this.of(e).lost;
    (l[why] = l[why] || []).push(Math.round((g.relS(e.lastGoodS) / g.track.length) * 100));
  }
  launch(e, what) { if (e.human) this.of(e)[what]++; }
  // knocks and drift boosts, from the physics events
  event(ev) {
    const now = this.game.time;
    const knock = (car, kind) => {
      const e = car && car.ent;
      if (!e || !e.human || e.finished || this.game.state !== 'race') return;
      const m = this.of(e);
      if (now - (m.hitAt[kind] ?? -9) >= HIT_GAP) m[kind]++;
      m.hitAt[kind] = now; // (scraping along a wall is one knock)
    };
    if (ev.type === 'hit' && ev.strength >= HIT) knock(ev.car, 'walls');
    else if (ev.type === 'bump' && ev.other && ev.strength >= HIT) { knock(ev.car, 'cars'); knock(ev.other, 'cars'); }
    else if (ev.type === 'driftBoost') { const e = ev.car && ev.car.ent; if (e && e.human && !e.finished) this.of(e).boosts++; }
  }
  // a car (any driver) ends a lap
  lap(e, lapTime) {
    const g = this.game;
    if (!this.cross.has(e)) this.cross.set(e, []);
    this.cross.get(e)[e.lap] = g.raceTime;
    if (!e.human) return;
    const m = this.of(e);
    m.laps.push(lapTime);
    m.places.push(1 + g.cars.filter((o) => o !== e && (o.finished || o.progress > e.progress)).length);
  }
  // where a car is, every physics step of a race
  at(e) {
    const g = this.game, k = Math.floor((e.progress / g.track.length) * 10);
    if (k < 0 || k > g.laps * 10 || g.mode !== 'race') return;
    let t = this.tenths.get(e);
    if (!t) this.tenths.set(e, t = []);
    for (let j = k; j >= 0 && t[j] == null; j--) t[j] = g.raceTime; // (put back on the road: only the first time counts)
  }
  // seconds a lap won (+) or lost (-) on the average rival in each tenth of the lap
  sectors(e) {
    const mean = (cars) => {
      const sum = Array(10).fill(0), n = Array(10).fill(0);
      for (const o of cars) { const t = this.tenths.get(o) || []; for (let j = 0; j + 1 < t.length; j++) { sum[j % 10] += t[j + 1] - t[j]; n[j % 10]++; } }
      return sum.map((s, i) => (n[i] ? s / n[i] : null));
    };
    const mine = mean([e]), theirs = mean(this.game.cars.filter((o) => !o.human));
    return mine.some((s, i) => s == null || theirs[i] == null) ? null : mine.map((s, i) => round(theirs[i] - s));
  }
  // about when a car still on the road would have finished: as far behind e (home already) as it is now
  finishOf(o, e) {
    const t = this.tenths.get(e), x = (o.progress / this.game.track.length) * 10, i = Math.floor(x);
    if (!t || !e.finished || i < 0 || t[i + 1] == null) return null;
    return e.finishTime + this.game.raceTime - (t[i] + (x - i) * (t[i + 1] - t[i]));
  }
  round(w) { this.rounds += w ? (w.human ? w.name[0] : 'c') : '-'; }
  frame(ms, target, scale) {
    if (ms > 250) return;
    this.frames++; this.ms += ms; this.scale = Math.min(this.scale, scale);
    if (ms > target * 1.5) this.slow++;
  }
  // seconds to the first of the others at the end of lap n: + ahead of all, - behind the leader
  gapAt(e, n) {
    const mine = this.cross.get(e)?.[n];
    let first = Infinity;
    for (const [o, t] of this.cross) if (o !== e && t[n] != null) first = Math.min(first, t[n]);
    return mine == null || first === Infinity ? null : first - mine;
  }
  // the entry for this race. end: 'done', 'quit' or 'restart'; standings only when done
  entry(end, standings) {
    const g = this.game, race = g.mode === 'race', out = { id: g.def.id, ...this.info, end, sec: Math.round(g.raceTime) };
    const humans = g.cars.filter((e) => e.human);
    if (race && !standings && humans.length && humans.every((e) => e.finished)) {
      // left with everyone home who matters: a race like any other
      standings = [...g.finishOrder, ...g.cars.filter((e) => !e.finished).sort((a, b) => b.progress - a.progress)];
      out.end = 'done'; out.left = true;
    }
    out.kind = g.pro ? 'pro' : g.matched ? 'matched' : g.mode === 'tt' ? '' : g.skillSetting === 'auto' ? 'normal' : g.skillSetting;
    if (g.catchup !== 'off' && g.mode !== 'tt') out.catchup = g.catchup;
    if (race) out.of = g.laps; else if (g.mode === 'h2h') out.of = g.pointsToWin;
    if (this.level != null) out.lv = [this.level, g.paceLevel];
    out.cars = g.cars.length;
    out.me = g.cars.filter((e) => e.human).map((e) => {
      const m = this.of(e), i = standings ? standings.indexOf(e) : -1;
      const d = { name: e.name, by: e.driver.type, lost: m.lost };
      for (const k of ['walls', 'cars', 'boosts', 'turbo', 'bog']) if (m[k]) d[k] = m[k];
      if (i >= 0) d.place = i + 1;
      if (race) {
        if (e.finished) d.t = round(e.finishTime);
        const tenths = this.sectors(e);
        if (tenths) d.tenths = tenths;
        d.laps = m.laps.map((t, k) => { const gap = this.gapAt(e, k + 1); return [round(t), m.places[k], gap == null ? null : round(gap)]; });
      } else if (g.mode === 'tt') d.laps = m.laps.map((t) => [round(t)]);
      else d.points = e.points;
      return d;
    });
    if (race && standings) {
      const home = humans.find((e) => e.finished);
      out.others = standings.filter((e) => !e.human).map((e) => {
        if (e.finished) return round(e.finishTime);
        const t = home && this.finishOf(e, home); // the wait at the end was skipped
        return t ? { about: round(t) } : `+${Math.max(0, g.laps - e.progress / g.track.length).toFixed(1)} lap`;
      });
    }
    if (this.rounds) out.rounds = this.rounds;
    if (this.pauses) out.pauses = this.pauses;
    if (this.frames > 60) out.fps = [Math.round((this.frames * 1000) / this.ms), this.slow, Math.round(this.scale * 100)];
    out.q = g.R.qualityName;
    return out;
  }
}
const round = (t) => Math.round(t * 100) / 100;

// ---------- the list on this device ----------
let list = null;
function all() {
  if (!list) {
    try { const s = JSON.parse(localStorage.getItem(KEY) || '[]'); list = Array.isArray(s) ? s : []; } catch (e) { list = []; }
  }
  return list;
}
function add(entry) {
  const L = all();
  L.push({ at: Date.now(), r: RULES, ...entry });
  if (L.length > KEEP) L.splice(0, L.length - KEEP);
  // storage full: let go of the older half and try once more
  try { localStorage.setItem(KEY, JSON.stringify(L)); } catch (e) { L.splice(0, L.length >> 1); try { localStorage.setItem(KEY, JSON.stringify(L)); } catch (e2) { /* only in memory then */ } }
}
const isRace = (g) => !g.err && !g.final;
export const logCount = () => all().filter(isRace).length;
export function clearLog() { list = []; try { localStorage.removeItem(KEY); } catch (e) { /* ignore */ } }
export const addRace = (entry) => add(entry);
// the end of a championship: { cup, pro, place, pts, best, after, of } (best: the winner's points; after < of: given up)
export const addFinal = (final) => add({ final });
// something went wrong in the program itself
let errors = 0;
let lastError = '';
export function addError(text) {
  const err = String(text).slice(0, 300);
  if (err === lastError || ++errors > 20) return; // (one that comes back every frame is noted once)
  lastError = err;
  add({ err });
}

// ---------- as text ----------
const two = (n) => String(n).padStart(2, '0');
const when = (t) => { const d = new Date(t); return `${two(d.getDate())}.${two(d.getMonth() + 1)} ${two(d.getHours())}:${two(d.getMinutes())}`; };
const nth = (n) => n + (['th', 'st', 'nd', 'rd'][(n % 100 - 20) % 10] || ['th', 'st', 'nd', 'rd'][n % 100] || 'th');
const plus = (n, d = 1) => (n < 0 ? '-' : '+') + Math.abs(n).toFixed(d);
const many = (n, one, more = one + 's') => `${n} ${n === 1 ? one : more}`;
const MODE = { h2h: 'head-to-head', race: 'race', tt: 'time trial', champ: 'cup' };
const WHY = { fall: 'fell', off: 'off the road', cut: 'shortcut', stuck: 'stuck', behind: 'left behind', drop: 'dropped a floor' };

function driver(g, d) {
  const out = [];
  const gap = () => {
    const sec = (t) => (typeof t === 'number' ? t : t.about), o = (g.others || []).filter((t) => sec(t) != null).sort((a, b) => sec(a) - sec(b))[0];
    return d.t != null && o != null ? `, ${typeof o === 'number' ? '' : '~'}${plus(sec(o) - d.t, 2)} s` : '';
  };
  if (d.place) out.push(`${g.me.length > 1 ? d.name + ' ' : ''}${nth(d.place)} of ${g.cars}${d.t != null ? ` in ${formatTime(d.t)}${gap()}` : ''}${d.points != null ? `, ${many(d.points, 'point')}` : ''}`);
  else if (g.me.length > 1) out.push(d.name);
  if (d.laps && d.laps.length) out.push(`laps ${d.laps.map(([t, p, k]) => `${t.toFixed(2)}${p ? ` P${p}` : ''}${k == null ? '' : ` ${plus(k)}`}`).join(', ')}`);
  if (d.tenths) out.push(`tenths ${d.tenths.map((t) => plus(t, 2)).join(' ')}`);
  const what = Object.entries(d.lost).map(([w, at]) => `${WHY[w] || w} at ${at.join(' ')}%`);
  if (d.walls) what.push(many(d.walls, 'wall'));
  if (d.cars) what.push(many(d.cars, 'car'));
  if (d.boosts) what.push(many(d.boosts, 'boost'));
  if (g.mode !== 'tt') what.push(d.turbo ? (d.turbo > 1 ? `${d.turbo} turbo starts` : 'turbo start') : 'no turbo start');
  if (d.bog) what.push(d.bog > 1 ? `${d.bog} too early` : 'too early');
  out.push(`${d.by}${what.length ? `, ${what.join(', ')}` : ''}`);
  return out.join(' | ');
}
function line(g, names) {
  if (g.err) return `${when(g.at)} ERROR ${g.err}`;
  if (g.final) {
    const f = g.final, name = `${names.cup(f.cup)}${f.pro ? ' Pro' : ''}`;
    return `${when(g.at)} == ${name}: ${f.after < f.of ? `left after race ${f.after} of ${f.of}` : `${nth(f.place)}, ${f.pts} points (winner ${f.best})`}`;
  }
  const out = [`${when(g.at)} ${names.table(g.id)}`];
  out.push(`${g.mode === 'champ' ? `${names.cup(g.cup)} ${g.nr}/${g.races}` : MODE[g.mode] || g.mode}${g.kind ? ` ${g.kind === 'pro' ? 'PRO' : g.kind}` : ''}${g.lv ? ` ${plus(g.lv[0])}${g.lv[1] !== g.lv[0] ? ` > ${plus(g.lv[1])}` : ''}` : ''}${g.mode === 'h2h' ? `, to ${g.of}` : g.of ? `, ${many(g.of, 'lap')}` : ''}${g.catchup ? `, catch-up ${g.catchup}` : ''}${g.nth > 1 ? `, try ${g.nth}` : ''}`);
  if (g.end !== 'done') out.push(`${g.end === 'restart' ? 'RESTARTED' : g.mode === 'tt' ? 'ended' : 'GIVEN UP'} after ${g.sec} s`);
  for (const d of g.me) out.push(driver(g, d));
  if (g.others && g.others.length) out.push(`others ${g.others.map((t) => (typeof t === 'number' ? formatTime(t) : t.about ? `~${formatTime(t.about)}` : t)).join(' ')}`);
  if (g.left) out.push('left right after the finish');
  if (g.rounds) out.push(`rounds ${g.rounds}`);
  if (g.pauses) out.push(many(g.pauses, 'pause'));
  if (g.fps) out.push(`${g.fps[0]} fps${g.fps[1] ? `, ${many(g.fps[1], 'slow frame')}` : ''}, ${g.q}${g.fps[2] < 100 ? ` at ${g.fps[2]} %` : ''}`);
  return out.join(' | ');
}
// "3 races: 1st 1, 2nd 2" for one driver's races
function tally(G) {
  const n = {};
  let left = 0;
  for (const g of G) { const p = g.end === 'done' && g.me[0]?.place; if (p) n[p] = (n[p] || 0) + 1; else left++; }
  return [...Object.keys(n).sort().map((p) => `${nth(+p)} ${n[p]}`), left ? `given up ${left}` : ''].filter(Boolean).join(', ');
}

// What gets copied or sent: a few lines about the device and what is won, the results per table under the rules of
// today (one human driver), then the latest races, oldest first. names: { table(id), cup(id) }
export function logText({ title, names, tables, device, won, levels }) {
  const L = all(), races = L.filter(isRace);
  const out = [`${title} LOG`, `${when(Date.now())} | rules ${RULES} | ${device}`, `${won}, ${races.length} races kept`];
  const known = tables.filter((id) => typeof levels[id] === 'number');
  if (known.length) out.push(`Matched levels: ${known.map((id) => `${names.table(id)} ${plus(levels[id])}`).join(', ')}`);
  out.push('');
  const solo = races.filter((g) => g.r === RULES && g.mode !== 'tt' && g.me.length === 1);
  for (const id of tables) {
    const G = solo.filter((g) => g.id === id);
    if (!G.length) continue;
    const kinds = [...new Set(G.map((g) => (g.mode === 'h2h' ? 'head-to-head ' : '') + g.kind))];
    out.push(`${names.table(id)}: ${kinds.map((k) => `${k} ${tally(G.filter((g) => (g.mode === 'h2h' ? 'head-to-head ' : '') + g.kind === k))}`).join('; ')}`);
  }
  out.push('', 'laps: time, place, seconds ahead (+) or behind (-) at the line; tenths: seconds a lap won (+) or lost (-) on the average rival in each tenth of the lap; places on the lap in percent; ~ worked out, the wait at the end was skipped; a number after the rivals is their level; rounds: c = computer', ...L.slice(-SHOWN).map((g) => line(g, names)));
  return out.join('\n');
}
