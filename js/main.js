// Boot, menus, championship flow and the main loop.
import { GameRenderer } from './render.js';
import { Perf } from './perf.js';
import { Input } from './input.js';
import { Sound } from './audio.js';
import { PILOT } from './samples.js';
import { Game, ordinal } from './game.js';
import { Hud } from './hud.js';
import { WORLDS, CUPS, SHOW_WORLD, worldById, cupById, cupWorlds } from './worlds/index.js';
import { PLAYER_COLORS } from './util.js';
import { simpleCars, setSimpleCars } from './carmodels.js';
import { formatTime, loadBest, loadTrophies, awardTrophy, MEDALS, loadStars, paces } from './records.js';
import { RaceLog, addRace, addFinal, addError, logText, logCount, clearLog } from './log.js';
import { XMAS, EARLY, EARLY_TAP, setEarly, storeKey } from './edition.js';
import { setupCopy } from './copy-edit.js';
import { COLLECT_N, BOXE_SVG, loadCollected, collectedCount } from './collect.js';

// Gudde Rutsch!: every menu text comes from text/gudde-rutsch.json and can be edited in the page (add #edit to
// the address). T(key, vars) reads a text; table and cup names and blurbs are filled into their definitions.
const COPY = XMAS ? await setupCopy({ url: new URL('../text/gudde-rutsch.json', import.meta.url), demo: 'gudde-rutsch' }) : null;
const T = (key, vars, fallback = key) => { const s = COPY ? COPY.t(key, vars) : key; return s === key ? fallback : s; };
function applyCopy() {
  if (!COPY) return;
  for (const c of CUPS) {
    c.name = T(`cup.${c.id}.name`, null, c.name); c.blurb = T(`cup.${c.id}.blurb`, null, c.blurb);
    if (c.soon) c.soon = T('lobby.opens', { date: c.opensText });
  }
  for (const w of WORLDS) { w.name = T(`table.${w.id}.name`, null, w.name); w.blurb = T(`table.${w.id}.blurb`, null, w.blurb); }
}
applyCopy();

// career stars as text: three places, filled for the ones won
const starStr = (n) => '★'.repeat(n) + '☆'.repeat(3 - n);
const starTotal = (pro = false) => { const s = loadStars(pro); return WORLDS.reduce((a, w) => a + (s[w.id] || 0), 0); };
const starNote = (st) => (st ? `${st.pro ? 'Pro ' : ''}${starStr(st.n)}${st.improved ? ' new best' : st.best > st.n ? ` (your best: ${starStr(st.best)})` : ''}` : '');
// Gudde Rutsch!: Boxemännercher found on the open tables
const boxeTotal = () => {
  if (!XMAS) return '';
  const all = loadCollected(), n = WORLDS.reduce((a, w) => a + collectedCount(w.id, all), 0), total = WORLDS.length * COLLECT_N;
  return `<span class="boxe-total" title="${T('collect.hint', { found: n, total }, '')}">${BOXE_SVG}${n}/${total}</span>`;
};

const $ = (s) => document.querySelector(s);
const params = new URLSearchParams(location.search);
// Running inside the Android app (Capacitor): no fullscreen button or website link, the system back
// button drives the menus (see window.__ttBack below).
const IN_APP = !!(window.Capacitor && window.Capacitor.isNativePlatform && window.Capacitor.isNativePlatform());
document.documentElement.classList.toggle('in-app', IN_APP);
const SETTINGS_KEY = storeKey('tabletop-turbo.settings.v1');
const MODES = ['h2h', 'race', 'tt', 'champ'];
// championships are raced per cup; the "Grand Tour" visits every table, cup after cup
const GRAND_TOUR = XMAS ? { id: 'all', name: T('tour.name'), blurb: T('tour.blurb'), color: '#4a413a' }
  : { id: 'all', name: 'Grand Tour', blurb: 'Every table, cup after cup', color: '#4a413a' };
const CUP_IDS = [...CUPS.map((c) => c.id), GRAND_TOUR.id];

const defaults = {
  world: SHOW_WORLD.id,
  mode: 'h2h',
  cup: (CUPS.find((c) => cupWorlds(c).length) || CUPS[0]).id,
  points: 5,
  laps: 3,
  skill: 'auto', // easy | normal | hard | auto (Matched: pace per table follows the player's results)
  pro: false, // championships: the Pro version of the cup (unlocked by winning it; one human driver)
  catchup: 'mild',
  quality: 'auto',
  fps: 60, // 60: at most ~60 fps, evenly paced on high-refresh screens; 'max': every refresh
  minimap: 'auto', // auto: races, championships and time trials with one human driver
  music: 'on', // race and menu music
  sfx: 'on', // engines, crashes, cues and background sounds (the corner button mutes everything)
  orient: 'landscape', // Android app only: landscape, portrait, or auto (follows the phone)
  slots: [{ type: 'keys' }, { type: 'cpu' }, { type: 'cpu' }, { type: 'cpu' }],
};
let settings = loadSettings();
// a table or cup that is not open (yet, or any more) falls back to the first open one
if (!WORLDS.some((w) => w.id === settings.world)) settings.world = defaults.world;
if (settings.cup !== GRAND_TOUR.id && !cupWorlds(cupById(settings.cup)).length) settings.cup = defaults.cup;
function loadSettings() {
  try {
    const s = JSON.parse(localStorage.getItem(SETTINGS_KEY) || 'null');
    if (s && Array.isArray(s.slots) && s.slots.length === 4) {
      const out = { ...defaults, ...s, slots: s.slots.map((x) => (x.type === 'pad' ? { type: 'cpu' } : x)) };
      if (!MODES.includes(out.mode)) out.mode = defaults.mode;
      if (!['off', 'mild', 'strong'].includes(out.catchup)) out.catchup = defaults.catchup;
      if (!CUP_IDS.includes(out.cup)) out.cup = defaults.cup;
      if (out.fps !== 60 && out.fps !== 'max') out.fps = defaults.fps;
      if (!['auto', 'low', 'medium', 'high'].includes(out.quality)) out.quality = defaults.quality;
      if (!['auto', 'on', 'off'].includes(out.minimap)) out.minimap = defaults.minimap;
      if (out.music !== 'off') out.music = 'on';
      if (out.sfx !== 'off') out.sfx = 'on';
      out.pro = out.pro === true;
      if (!['landscape', 'portrait', 'auto'].includes(out.orient)) out.orient = defaults.orient;
      return out;
    }
  } catch (e) { /* ignore */ }
  return JSON.parse(JSON.stringify(defaults));
}
function saveSettings() {
  try { localStorage.setItem(SETTINGS_KEY, JSON.stringify(settings)); } catch (e) { /* ignore */ }
}

// ---------- engine objects ----------
const canvas = $('#game');
let quality = params.get('quality') || settings.quality;
let R;
try {
  R = new GameRenderer(canvas, quality === 'auto' ? Perf.rememberedTier() : quality);
} catch (err) {
  // No WebGL (hardware acceleration off, a blocked or crashed graphics driver, remote desktop): say so on the
  // loading screen instead of leaving it spinning, and stop here.
  showNoWebGL();
  throw err;
}

function showNoWebGL() {
  const boot = $('#boot');
  boot.classList.add('failed');
  boot.innerHTML = IN_APP
    ? '<p>3D graphics could not start on this device.</p>'
      + '<p class="boot-help">Close the app completely and open it again. If that does not help, restart the phone.</p>'
      + '<button id="btn-retry" class="btn">Try again</button>'
    : '<p>Your browser could not start 3D graphics (WebGL).</p>'
      + '<p class="boot-help">Closing and reopening the browser usually fixes this. If not, check that hardware '
      + 'acceleration is switched on in the browser settings, update the graphics driver, or try another browser.</p>'
      + '<button id="btn-retry" class="btn">Try again</button>';
  $('#btn-retry').addEventListener('click', () => location.reload());
}
const input = new Input();
const sound = new Sound();
sound.setMusic(settings.music !== 'off');
sound.setEffects(settings.sfx !== 'off');
const hud = new Hud($('#hud'));
const game = new Game(R, input, sound, hud);
if (XMAS) game.collectLabels = { one: T('collect.one', null, 'Boxemännchen'), all: T('collect.all', null, 'All {total} Boxemännercher!') };
const perf = new Perf(R, {
  onScaleChange: () => game.updateParticleScale(),
  onTierChange: (q) => { R.setQuality(q); game.updateParticleScale(); },
});
perf.setAuto(quality === 'auto');
perf.cap = params.get('fps') ? params.get('fps') !== 'max' : settings.fps !== 'max';
if (params.get('debug')) perf.toggleOverlay(true);
window.__tt = { game, R, input, sound, perf, settings: () => settings };

// ?cars=switch: a button in the race flips between the Blender cars and the ones built in code, and shows the frame rate
if (params.get('cars') === 'switch') {
  const b = document.createElement('button');
  b.id = 'btn-cars'; b.className = 'icon-btn'; $('#corner').prepend(b);
  let n = 0, t0 = performance.now(), fps = '';
  const show = () => { b.textContent = `${simpleCars() ? 'OLD' : 'NEW'} cars${fps}`; };
  b.onclick = () => { setSimpleCars(!simpleCars()); game.swapCars(); n = 0; t0 = performance.now(); fps = ''; show(); };
  perf.onFrame = () => {
    const t = performance.now(); n++;
    if (t - t0 >= 1000) { fps = ` · ${Math.round(n * 1000 / (t - t0))} fps`; n = 0; t0 = t; show(); }
  };
  show();
}

let screen = 'title';
let loadedWorld = null;
let lastT = performance.now();
let warming = false; // shaders are being built before a race: the loop waits
let settingsFrom = 'title'; // the screen Settings was opened from: title, lobby or pause
let champ = null; // championship in progress: {cup, ids, index, drivers, totals, wins, names, last, award}

function showScreen(name) {
  screen = name;
  if (name !== 'none' && perf.shouldHint()) showGpuHint();
  for (const el of document.querySelectorAll('.screen')) el.classList.toggle('active', el.id === 'screen-' + name);
  document.body.dataset.screen = name;
  // (Settings and Keys keep the music of the menu they were opened from; opened from the pause menu there is none)
  if (name === 'title' || name === 'lobby' || ((name === 'settings' || name === 'controls') && settingsFrom !== 'pause')) sound.startMusic(); else sound.stopMusic();
}

// Build every shader and upload every texture before the first frame of a race (or the title
// background), behind the loading card, so the race doesn't stutter in its first seconds.
// After a world load the loading card is still up and covers it; a restart on the same table
// finds almost everything built already and takes a few milliseconds.
async function warmUp() {
  warming = true;
  try { await R.warmUp(); } catch (e) { console.warn('warm-up skipped', e); }
  $('#loading').classList.remove('show');
  warming = false;
  lastT = performance.now();
  perf.resetWindow();
}

function showGpuHint() {
  const el = $('#gpu-hint');
  if (!el || !el.hidden) return;
  el.hidden = false;
}

async function ensureWorld(id) {
  if (loadedWorld === id && game.world) return;
  $('#loading').classList.add('show');
  await new Promise((r) => setTimeout(r, 30));
  await game.loadWorld(worldById(id), {});
  loadedWorld = id;
  document.body.classList.toggle('snowing', !!game.def.snow); // Gudde Rutsch!: snow falls over the outdoor tables
  // the card stays up until warmUp() has built the shaders
}

// Graphics on Auto: the preset for the next race, from how the last one ran
async function nextQuality() {
  const q = perf.nextTier();
  if (!q) return;
  $('#loading').classList.add('show');
  await new Promise((r) => setTimeout(r, 30));
  R.setRenderScale(1);
  R.setQuality(q);
  game.updateParticleScale();
}

// ---------- lobby ----------
const TYPE_ORDER = ['keys', 'simple', 'cpu', 'off'];
// on touch screens (and in the app) Touch is part of the cycle too, first, for one seat at a time
const CAN_TOUCH = IN_APP || matchMedia('(any-pointer: coarse)').matches;
const TYPE_LABEL = { keys: 'Keyboard', simple: 'Easy keys', cpu: 'CPU', off: 'Off', pad: 'Gamepad', touch: 'Touch' };
const HUMAN_TYPES = ['keys', 'simple', 'pad', 'touch'];
const CHAMP_POINTS = { 1: [10], 2: [10, 4], 3: [10, 5, 2], 4: [10, 6, 3, 1] };
const MODE_HELP = {
  h2h: 'Head-to-head: the screen follows the leader. Drop off its edge and you\'re out. Last car on screen scores a point.',
  race: 'Race: a set number of laps, first across the line wins. The view frames the human drivers.',
  tt: 'Time trial: just you, no CPU cars, as many laps as you like. Beat your best lap and chase its ghost. Esc to stop.',
  champ: 'Championship: race every table of a cup in turn, 10 · 6 · 3 · 1 points per finish. Finish in the top three to win a gold, silver or bronze trophy.',
};

function slotHint(i, s) {
  const b = input.bindings[i];
  const k = (c) => `<kbd>${input.keyLabel(c)}</kbd>`;
  if (s.type === 'keys') return `${k(b.up)} gas ${k(b.down)} brake ${k(b.left)}${k(b.right)} steer`;
  if (s.type === 'simple') return `Auto gas · ${k(b.left)}${k(b.right)} steer · both = brake`;
  if (s.type === 'pad') return `Pad ${s.pad + 1}: stick steers, RT/A gas, LT/B brake`;
  if (s.type === 'touch') return 'Auto gas · hold left or right side to steer · red BRAKE buttons brake and reverse';
  if (s.type === 'cpu') return 'Computer driver';
  return 'Empty seat';
}
// time trial: the first human seat drives (Red on the keyboard if every seat is a CPU)
function ttSlot() {
  const i = settings.slots.findIndex((s) => HUMAN_TYPES.includes(s.type));
  return i;
}

// ---------- cups and trophies ----------
const MEDAL_NAME = { gold: 'Gold', silver: 'Silver', bronze: 'Bronze' };
function cupInfo(id) { return (id === GRAND_TOUR.id ? GRAND_TOUR : cupById(id)) || GRAND_TOUR; }
// the tables a championship of this cup visits, in order (tables still being built are skipped)
function champIds(id) {
  const ws = id === GRAND_TOUR.id ? WORLDS : cupWorlds(cupById(id));
  return (ws.length ? ws : WORLDS).map((w) => w.id);
}
// lobby rows: one per cup that has a playable table, plus any table that is not in a cup yet
function menuGroups() {
  const groups = CUPS.map((cup) => ({ cup, worlds: cupWorlds(cup) })).filter((g) => g.worlds.length);
  const inCup = new Set(CUPS.flatMap((c) => c.worlds));
  const rest = WORLDS.filter((w) => !inCup.has(w.id));
  if (rest.length) groups.push({ cup: { id: 'more', name: 'More tables', level: 0, blurb: '', color: '#4a413a' }, worlds: rest });
  return groups;
}
function medalOf(trophies, cupId) { return trophies[cupId] ? MEDALS[trophies[cupId].place] : null; }
// Pro championships: a cup's Pro version opens once the cup is won (gold); its trophies are kept as '<cup>:pro'
const proKey = (cupId) => `${cupId}:pro`;
const proUnlocked = (cupId, trophies = loadTrophies()) => !XMAS && !!( // (Gudde Rutsch! has no Pro version)
  trophies[cupId] && trophies[cupId].place === 1);
function humanCount() { return settings.slots.filter((s) => s.type !== 'off' && s.type !== 'cpu').length; }
// the Pro version is on for this championship: chosen, unlocked, and one human driver
const proOn = (cupId = settings.cup) => settings.mode === 'champ' && settings.pro && proUnlocked(cupId) && humanCount() === 1;
// little trophy drawn in the medal's colours (null: not won yet, a pale outline) on a base in the cup's colour
function trophySvg(medal, color, cls = '') {
  return `<svg class="trophy-ico m-${medal || 'none'}${cls ? ' ' + cls : ''}" viewBox="0 0 64 64" aria-hidden="true" style="--base:${color || 'var(--red)'}">`
    + '<path class="t-handles" d="M19 13H9c0 9 4 15 12 16M45 13h10c0 9-4 15-12 16"/>'
    + '<path class="t-body" d="M18 7h28v15c0 9-6 16-14 16S18 31 18 22z"/>'
    + '<path class="t-shine" d="M24 12v10c0 4 2 7 5 9"/>'
    + '<path class="t-stem" d="M28 38h8v7h-8z"/>'
    + '<rect class="t-base" x="18" y="45" width="28" height="11" rx="3"/>'
    + '<path class="t-plate" d="M26 50.5h12"/></svg>';
}
// difficulty: 1-4 chili peppers
function chilis(level) {
  if (!level) return '';
  let s = '';
  for (let i = 1; i <= 4; i++) {
    s += `<svg class="chili${i > level ? ' off' : ''}" viewBox="0 0 20 20" aria-hidden="true">`
      + '<path class="c-body" d="M4.8 7.2C3.6 12.4 7.6 17.4 16.2 17.6c1.3 0 1.5-1.1.4-1.6C12 13.8 10.6 10.6 10.6 7.2z"/>'
      + '<path class="c-stem" d="M3.8 7.8c1.8-1.8 5.6-2 7.6-.3M7.6 6.3c-.2-2 .8-3.6 2.9-4.1"/></svg>';
  }
  return `<span class="chilis" role="img" aria-label="Difficulty ${level} of 4" title="Difficulty ${level} of 4">${s}</span>`;
}

function worldTile(w, num) {
  const champMode = settings.mode === 'champ';
  const b = document.createElement('button');
  b.className = 'world-card' + (settings.world === w.id && !champMode ? ' selected' : '');
  const best = loadBest(w.id);
  const pro = champMode && proOn();
  const stars = loadStars(pro)[w.id] || 0;
  const starTag = `<span class="wstars${stars ? '' : ' none'}${pro ? ' pro' : ''}" title="Your best${pro ? ' Pro' : ''} race result here: 3 stars for a win, 2 for second, 1 for third">${pro ? '<b>PRO</b> ' : ''}${starStr(stars)}</span>`;
  const bestTag = best ? `<span class="wbest" title="Your best time-trial lap"><span class="wbl">Best </span>${formatTime(best.t)}</span>` : '';
  const found = XMAS ? collectedCount(w.id) : 0;
  const boxeTag = XMAS ? `<span class="wboxe${found === COLLECT_N ? ' all' : found ? '' : ' none'}" title="${T('collect.name', null, 'Boxemännercher')}: ${found}/${COLLECT_N}">${BOXE_SVG}${found}/${COLLECT_N}</span>` : '';
  b.innerHTML = `<span class="thumb" style="background-image:url(img/${w.id}.jpg)">${num ? `<span class="wnum">${num}</span>` : ''}${starTag}${boxeTag}</span><span class="wname">${w.name}${bestTag}</span><span class="wblurb">${w.blurb}</span>`;
  if (champMode) b.setAttribute('aria-disabled', 'true');
  b.title = `${w.name}: ${w.blurb}`;
  b.onclick = () => { if (settings.mode === 'champ') return; sound.click(); settings.world = w.id; saveSettings(); renderLobby(); };
  return b;
}

// Championships: Standard or Pro. Pro opens per cup once it is won, for one human driver against the CPUs.
function renderProRow(cup, trophies) {
  const open = proUnlocked(cup.id, trophies), solo = humanCount() === 1, on = settings.pro && open && solo;
  for (const b of document.querySelectorAll('#pro-row [data-pro]')) {
    const isPro = b.dataset.pro === '1';
    b.classList.toggle('on', isPro === on);
    b.classList.toggle('locked', isPro && !(open && solo));
    b.setAttribute('aria-pressed', String(isPro === on));
  }
  $('#pro-row .pro-lock').hidden = open;
  $('#pro-note').textContent = !open ? `Win the ${cup.name} to open its Pro version.`
    : !solo ? 'Pro is for one driver against the CPUs.'
    : on ? 'Faster rivals who race you, the close camera of old, no catch-up, drifting on every table (tap the brake while steering), walls that cost you. Its own trophies and stars.'
    : 'Pro is open for this cup.';
}

function renderLobby() {
  const mode = settings.mode;
  const champMode = mode === 'champ';
  const trophies = loadTrophies();
  const cupId = settings.cup;
  // championship: pick a cup (or the Grand Tour)
  const cl = $('#cup-list');
  cl.innerHTML = '';
  cl.hidden = !champMode;
  $('#pro-row').hidden = !champMode || XMAS;
  if (champMode) {
    for (const cup of [...CUPS, GRAND_TOUR]) {
      const count = cup === GRAND_TOUR ? WORLDS.length : cupWorlds(cup).length;
      if (!count && cup.soon) {
        const b = document.createElement('button');
        b.className = 'cup-card soon'; b.disabled = true; b.style.setProperty('--cc', cup.color);
        b.innerHTML = `${trophySvg(null, cup.color)}<span class="cup-name">${cup.name}</span><span class="cup-count">${cup.soon}</span>`;
        b.title = `${cup.name}: ${cup.blurb}. ${cup.soon}.`;
        cl.appendChild(b);
        continue;
      }
      if (!count) continue;
      const pro = settings.pro && proUnlocked(cup.id, trophies) && humanCount() === 1;
      const medal = medalOf(trophies, pro ? proKey(cup.id) : cup.id);
      const b = document.createElement('button');
      b.className = 'cup-card' + (cup.id === cupId ? ' selected' : '') + (medal ? ' won' : '') + (pro ? ' pro' : '');
      b.style.setProperty('--cc', cup.color);
      b.setAttribute('aria-pressed', String(cup.id === cupId));
      b.innerHTML = `${trophySvg(medal, cup.color)}<span class="cup-name">${cup.name}</span>${pro ? '<span class="pro-tag">PRO</span>' : cup.level ? chilis(cup.level) : `<span class="cup-count">all ${count}</span>`}`;
      b.title = `${cup.name}${pro ? ' (Pro)' : ''}: ${cup.blurb}${medal ? ` · your best: ${MEDAL_NAME[medal]}` : ''}`;
      b.onclick = () => { sound.click(); settings.cup = cup.id; saveSettings(); renderLobby(); };
      cl.appendChild(b);
    }
  }
  // tables, one row per cup (championship: the chosen cup's tables, numbered in race order)
  const wl = $('#world-list');
  wl.innerHTML = '';
  wl.classList.toggle('champ', champMode);
  let groups = menuGroups();
  if (champMode && cupId !== GRAND_TOUR.id) {
    const only = groups.filter((g) => g.cup.id === cupId);
    if (only.length) groups = only;
  }
  const heads = !champMode || groups.length > 1;
  let n = 0;
  for (const g of groups) {
    const box = document.createElement('div');
    box.className = 'cup-group';
    box.style.setProperty('--cc', g.cup.color);
    if (heads) {
      const medal = medalOf(trophies, g.cup.id);
      const head = document.createElement('div');
      head.className = 'cup-head';
      head.innerHTML = `<span class="cup-tag">${g.cup.name}</span>${chilis(g.cup.level)}<span class="cup-blurb">${g.cup.blurb}</span>`
        + (medal ? `<span class="cup-won" title="Your best in the ${g.cup.name}: ${MEDAL_NAME[medal]}">${trophySvg(medal, g.cup.color)}</span>` : '');
      box.appendChild(head);
    }
    const row = document.createElement('div');
    row.className = 'cup-row';
    for (const w of g.worlds) row.appendChild(worldTile(w, champMode ? ++n : 0));
    box.appendChild(row);
    wl.appendChild(box);
  }
  const soon = !champMode ? CUPS.filter((c) => c.soon && !cupWorlds(c).length) : [];
  if (soon.length) {
    const box = document.createElement('div');
    box.className = 'cup-group soon-group'; box.style.setProperty('--cc', '#6b5f55');
    box.innerHTML = `<div class="cup-head"><span class="cup-tag">${T('lobby.closed', null, 'Coming soon')}</span><span class="cup-blurb">${soon.map((c) => `<b style="color:${c.color}">${c.name}</b> · ${c.soon}`).join('<br>')}</span></div>`;
    wl.appendChild(box);
  }
  if (champMode) {
    const cup = cupInfo(cupId);
    const count = champIds(cup.id).length;
    const pro = proOn(cup.id);
    const medal = medalOf(trophies, pro ? proKey(cup.id) : cup.id);
    const soon = cup.worlds && count < cup.worlds.length ? ' More tables coming soon.' : '';
    $('#worlds-h').innerHTML = `1 · Pick a cup <span class="sub">top three wins a trophy</span>${boxeTotal()}<span class="star-total">${pro ? 'PRO ' : ''}★ ${starTotal(pro)}/${WORLDS.length * 3}</span>`;
    $('#world-blurb').innerHTML = `<b>${cup.name}${pro ? ' · Pro' : ''}</b> · ${cup.blurb}. ${count === 1 ? '1 race.' : `${count} races, in this order.`}${soon}`
      + (medal ? ` Your best${pro ? ' in Pro' : ''}: <span class="medal-word m-${medal}">${MEDAL_NAME[medal]}</span>` : '');
    renderProRow(cup, trophies);
  } else {
    // the tiles only show names: describe the selected table underneath
    const sel = WORLDS.find((w) => w.id === settings.world) || SHOW_WORLD;
    $('#worlds-h').innerHTML = `1 · Pick a table${boxeTotal()}<span class="star-total">★ ${starTotal()}/${WORLDS.length * 3}</span>`;
    $('#world-blurb').innerHTML = `<b>${sel.name}</b> · ${sel.blurb}`;
  }
  // players
  const pl = $('#player-list');
  pl.innerHTML = '';
  const solo = mode === 'tt' ? Math.max(0, ttSlot()) : -1;
  settings.slots.forEach((s, i) => {
    const c = PLAYER_COLORS[i];
    const card = document.createElement('div');
    const idle = mode === 'tt' && i !== solo;
    card.className = 'slot slot-' + s.type + (idle ? ' slot-idle' : '');
    card.style.setProperty('--pc', c.hex);
    let hint = slotHint(i, s);
    if (mode === 'tt' && i === solo && !HUMAN_TYPES.includes(s.type)) hint = 'Drives the time trial on the keyboard: ' + slotHint(i, { type: 'keys' });
    else if (idle) hint = 'Sits this one out: time trial is solo';
    card.innerHTML = `<div class="slot-head"><span class="slot-car"></span><span class="slot-name">${c.name}</span>${mode === 'tt' && i === solo ? '<span class="slot-tag">Time trial</span>' : ''}</div>
      <button class="slot-type" aria-label="Change ${c.name} driver">${TYPE_LABEL[s.type]}<span class="cyc">⟳</span></button>
      <div class="slot-hint">${hint}</div>`;
    card.querySelector('.slot-type').onclick = () => {
      sound.click();
      const order = CAN_TOUCH && !settings.slots.some((o) => o !== s && o.type === 'touch') ? ['touch', ...TYPE_ORDER] : TYPE_ORDER;
      const idx = order.indexOf(s.type);
      s.type = order[(idx + 1) % order.length];
      delete s.pad;
      if (activeCount() < 2) s.type = 'keys';
      saveSettings(); renderLobby();
    };
    pl.appendChild(card);
  });
  renderOptions();
  $('[data-mode-help]').textContent = MODE_HELP[mode] || '';
  $('#opt-points').hidden = mode !== 'h2h';
  $('#opt-laps').hidden = mode !== 'race' && mode !== 'champ';
  // (Pro championships set their own rivals; neither they nor Matched drivers have catch-up, see Game.startMatch)
  const matched = settings.skill === 'auto' && humanCount() === 1 && (mode === 'race' || champMode);
  $('#opt-catchup').hidden = mode === 'tt' || proOn() || matched;
  $('#opt-skill').hidden = mode === 'tt' || proOn();
  const warn = $('#kbd-warn');
  const keyPlayers = settings.slots.filter((s) => s.type === 'keys').length;
  warn.hidden = keyPlayers < 3 || mode === 'tt';
  fitNames();
}
// the buttons of the lobby's rules and of the Settings screen
function renderOptions() {
  for (const el of document.querySelectorAll('[data-opt]')) el.classList.toggle('on', String(settings[el.dataset.opt]) === el.dataset.val);
}
function activeCount() { return settings.slots.filter((s) => s.type !== 'off').length; }

for (const el of document.querySelectorAll('#pro-row [data-pro]')) {
  el.addEventListener('click', () => {
    if (el.classList.contains('locked')) return;
    sound.click();
    settings.pro = el.dataset.pro === '1';
    saveSettings(); renderLobby();
  });
}

for (const el of document.querySelectorAll('[data-opt]')) {
  el.addEventListener('click', () => {
    sound.click();
    const k = el.dataset.opt, v = el.dataset.val;
    settings[k] = isNaN(+v) ? v : +v;
    if (k === 'quality') applyQuality(v);
    if (k === 'fps') perf.cap = v !== 'max';
    if (k === 'orient') applyOrientation(v);
    if (k === 'music') sound.setMusic(v !== 'off');
    if (k === 'sfx') sound.setEffects(v !== 'off');
    if (k === 'minimap' && settingsFrom === 'pause') hud.minimap?.show(minimapWanted());
    saveSettings();
    if (screen === 'lobby') renderLobby(); else renderOptions();
  });
}

// Android app: lock the screen the way the player chose (the app remembers it natively for the next start)
function applyOrientation(mode) {
  if (!IN_APP) return;
  // the app's own native plugin (OrientationPlugin.java), called through Capacitor's bridge directly since the
  // game loads no Capacitor JavaScript; an older app build without the plugin just rejects
  try { window.Capacitor.nativePromise('Orientation', 'set', { mode }).catch(() => {}); } catch (e) { /* ignore */ }
}
applyOrientation(settings.orient);

function applyQuality(q) {
  quality = q;
  // choosing Auto again re-tests the device from Medium
  if (q === 'auto') Perf.forgetTier();
  R.setRenderScale(1);
  R.setQuality(q === 'auto' ? 'medium' : q);
  perf.setAuto(q === 'auto');
  game.updateParticleScale();
}

// ---------- settings screen ----------
function openSettings(from) {
  settingsFrom = from;
  sound.click();
  renderOptions(); renderLog();
  showScreen('settings');
}
function closeSettings() {
  sound.click();
  showScreen(settingsFrom);
  if (settingsFrom === 'lobby') renderLobby();
}

// ---------- the game log (js/log.js) ----------
// one entry per race with a human driver, written when it is over or given up
let lastRun = { key: '', n: 0 };
function openLog() {
  if (!game.humanCount()) { game.log = null; return; }
  const mode = champ ? 'champ' : game.mode, key = [game.def.id, mode, champ && champ.cup, game.pro].join();
  lastRun = { key, n: lastRun.key === key ? lastRun.n + 1 : 1 };
  game.log = new RaceLog(game, { mode, nth: lastRun.n, ...(champ ? { cup: champ.cup, nr: champ.index + 1, races: champ.ids.length } : {}) });
}
function fileLog(end, standings) {
  const L = game.log;
  if (!L) return;
  game.log = null;
  // (a slip in the bookkeeping must never keep the player from the results)
  try { addRace(L.entry(end, standings)); } catch (e) { addError(`log: ${e.message}`); }
}
// the end of a championship, or where it was given up
function fileFinal(rows) {
  const human = new Set(champ.drivers.filter((d) => d.type !== 'cpu').map((d) => d.color)), i = rows.findIndex((r) => human.has(r.color));
  if (i >= 0) addFinal({ cup: champ.cup, pro: champ.pro, place: i + 1, pts: rows[i].total, best: rows[0].total, after: champ.done, of: champ.ids.length });
}
function theLog() {
  const pads = R.gpu ? `, ${R.gpu}` : '', trophies = loadTrophies(), T1 = Object.entries(trophies).map(([id, t]) => `${cupInfo(id.replace(/:pro$/, '')).name}${id.endsWith(':pro') ? ' Pro' : ''} ${MEDALS[t.place]}`);
  return logText({
    title: XMAS ? 'GUDDE RUTSCH' : 'TABLETOP TURBO',
    names: { table: (id) => (WORLDS.find((w) => w.id === id) || { name: id }).name, cup: (id) => cupInfo(id).name },
    tables: WORLDS.map((w) => w.id), levels: paces(),
    device: `${IN_APP ? 'app' : 'web'} ${innerWidth}x${innerHeight} at ${devicePixelRatio.toFixed(2)}, ${R.qualityName}${settings.quality === 'auto' ? ' (auto)' : ''}, ${Math.round(1000 / perf.refreshMs)} Hz${settings.fps === 'max' ? ', no frame cap' : ''}${pads}`,
    won: `stars ${starTotal()}${XMAS ? '' : `, Pro ${starTotal(true)}`} of ${WORLDS.length * 3}, trophies: ${T1.join(', ') || 'none'}`,
  });
}
const CAN_SEND = IN_APP || !!navigator.share;
let logSayT = 0, logSure = false;
function renderLog(said = '') {
  const n = logCount();
  clearTimeout(logSayT); logSure = false;
  $('#log-n').textContent = said || (n ? `${n} race${n === 1 ? '' : 's'} so far, kept on this device until you send ${n === 1 ? 'it' : 'them'}` : 'every race you drive, kept on this device');
  $('#log-clear').textContent = 'Clear';
  $('#log-send').hidden = !CAN_SEND;
  for (const b of document.querySelectorAll('#log-buttons button')) b.disabled = !n;
  if (said) logSayT = setTimeout(renderLog, 4000);
}
// the app's own plugin first (TextSharePlugin.java): Android's web view does not always allow the clipboard
const nativeText = (what, text) => window.Capacitor.nativePromise('TextShare', what, { text });
async function copyLog() {
  const text = theLog();
  let ok = false;
  if (IN_APP) try { await nativeText('copy', text); ok = true; } catch (e) { /* the web way then */ }
  if (!ok) try { await navigator.clipboard.writeText(text); ok = true; } catch (e) { /* the old way then */ }
  if (!ok) {
    const a = document.createElement('textarea');
    a.value = text; a.style.cssText = 'position:fixed;opacity:0'; document.body.appendChild(a); a.select();
    try { ok = document.execCommand('copy'); } catch (e) { /* no luck */ }
    a.remove();
  }
  renderLog(ok ? 'Copied. Now paste it into a message' : 'This browser does not allow copying');
}
async function sendLog() {
  const text = theLog();
  try { if (IN_APP) await nativeText('share', text); else await navigator.share({ title: `${XMAS ? 'Gudde Rutsch' : 'Tabletop Turbo'} log`, text }); } catch (e) { if (e?.name !== 'AbortError') copyLog(); }
}
$('#log-copy').onclick = () => { sound.click(); copyLog(); };
$('#log-send').onclick = () => { sound.click(); sendLog(); };
$('#log-clear').onclick = (e) => {
  sound.click();
  if (logSure) { clearLog(); renderLog(); return; }
  renderLog('Tap again to delete the whole log'); logSure = true; e.currentTarget.textContent = 'Sure?';
};
window.addEventListener('error', (e) => addError(`${e.message} ${String(e.filename || '').split('/').pop()}:${e.lineno}`));
window.addEventListener('unhandledrejection', (e) => addError(e.reason?.message || e.reason));

// ---------- controls screen ----------
function renderControls() {
  const box = $('#controls-grid');
  box.innerHTML = '';
  PLAYER_COLORS.forEach((c, i) => {
    const b = input.bindings[i];
    const col = document.createElement('div');
    col.className = 'ctl-col';
    col.style.setProperty('--pc', c.hex);
    col.innerHTML = `<h3>${c.name}</h3>`;
    for (const [act, label] of [['up', 'Gas'], ['down', 'Brake / reverse'], ['left', 'Steer left'], ['right', 'Steer right']]) {
      const row = document.createElement('button');
      row.className = 'ctl-row';
      row.innerHTML = `<span>${label}</span><kbd>${input.keyLabel(b[act])}</kbd>`;
      row.onclick = () => {
        row.classList.add('listening');
        row.querySelector('kbd').textContent = 'press a key…';
        input.capture = (code) => {
          if (code !== 'Escape') {
            // a key can only belong to one action: swap if needed
            for (const bb of input.bindings) for (const kk of Object.keys(bb)) if (bb[kk] === code) bb[kk] = b[act];
            b[act] = code;
            input.saveBindings();
          }
          renderControls();
        };
      };
      col.appendChild(row);
    }
    box.appendChild(col);
  });
}

// ---------- start / end ----------
function buildDrivers() {
  const drivers = [];
  if (settings.mode === 'tt') {
    const i = ttSlot();
    const s = i >= 0 ? settings.slots[i] : { type: 'keys' };
    const d = { type: s.type, slot: Math.max(0, i), color: Math.max(0, i) };
    if (s.type === 'pad') d.pad = s.pad;
    return [d];
  }
  settings.slots.forEach((s, i) => {
    if (s.type === 'off') return;
    const d = { type: s.type, slot: i, color: i };
    if (s.type === 'pad') d.pad = s.pad;
    drivers.push(d);
  });
  return drivers;
}

async function afterStart() {
  openLog();
  hud.setup(game);
  const touch = game.cars.some((e) => e.driver.type === 'touch');
  $('#touch').classList.toggle('show', touch);
  document.body.classList.toggle('touch-ui', touch);
  releaseTouch();
  hud.minimap?.show(minimapWanted());
  updateAbBtn();
  await warmUp();
}

// Mini map: Auto shows it in races, championships and time trials with exactly one human driver
function minimapWanted() {
  if (settings.minimap === 'on' || settings.minimap === 'off') return settings.minimap === 'on';
  return game.mode !== 'h2h' && game.humanCount() === 1;
}

// A fresh session from the lobby (or "Again"): championships start over at the first table.
async function startRace() {
  sound.ensure();
  if (settings.mode !== 'tt' && activeCount() < 2) return;
  if (settings.mode === 'champ') return startChampionship();
  champ = null;
  showScreen('none');
  await nextQuality();
  await ensureWorld(settings.world);
  game.startMatch({ drivers: buildDrivers(), mode: settings.mode, pointsToWin: settings.points, laps: settings.laps, skill: settings.skill, catchup: settings.catchup });
  await afterStart();
}

// Pause menu "Restart": the same race again (inside a championship: the current table, scores kept).
function restartCurrent() {
  fileLog('restart');
  if (champ) return runChampRace();
  return startRace();
}

// ---------- championship ----------
function startChampionship() {
  const drivers = buildDrivers();
  const cup = cupInfo(settings.cup).id;
  champ = {
    cup, ids: champIds(cup), index: 0, drivers, pro: proOn(cup),
    totals: Object.fromEntries(drivers.map((d) => [d.color, 0])),
    wins: Object.fromEntries(drivers.map((d) => [d.color, 0])),
    names: {}, last: [], award: undefined, done: 0,
  };
  return runChampRace();
}

async function runChampRace() {
  if (!champ) return;
  sound.ensure();
  showScreen('none');
  const id = champ.ids[champ.index];
  await nextQuality();
  await ensureWorld(id);
  game.startMatch({ drivers: champ.drivers, mode: 'race', laps: settings.laps, skill: settings.skill, catchup: settings.catchup, pro: champ.pro });
  await afterStart();
  hud.flash(`${cupInfo(champ.cup).name}${champ.pro ? ' Pro' : ''} · race ${champ.index + 1} of ${champ.ids.length}`, '#ffc93c');
}

function scoreChampRace(standings) {
  champ.done = champ.index + 1;
  const table = CHAMP_POINTS[standings.length] || CHAMP_POINTS[4];
  champ.last = standings.map((e, i) => {
    const pts = table[i] || 0;
    champ.totals[e.colorIndex] = (champ.totals[e.colorIndex] || 0) + pts;
    if (i === 0) champ.wins[e.colorIndex] = (champ.wins[e.colorIndex] || 0) + 1;
    champ.names[e.colorIndex] = { name: e.name, hex: e.color.hex };
    return { color: e.colorIndex, place: i + 1, pts, time: e.finished ? e.finishTime : null, gap: e.finished ? null : e.gapLaps };
  });
}

// order by total points, then race wins, then the latest race
function champTable() {
  const lastPlace = Object.fromEntries(champ.last.map((r) => [r.color, r.place]));
  return Object.keys(champ.totals).map(Number)
    .map((c) => ({ color: c, total: champ.totals[c], wins: champ.wins[c] || 0, ...champ.names[c], race: champ.last.find((r) => r.color === c) }))
    .sort((a, b) => b.total - a.total || b.wins - a.wins || (lastPlace[a.color] ?? 9) - (lastPlace[b.color] ?? 9));
}

function showStandings() {
  if (!champ) return;
  if (champ.index >= champ.ids.length - 1) return showPodium();
  const w = worldById(champ.ids[champ.index]);
  const next = worldById(champ.ids[champ.index + 1]);
  $('#standings-kicker').textContent = `${cupInfo(champ.cup).name}${champ.pro ? ' Pro' : ''} · race ${champ.index + 1} of ${champ.ids.length}`;
  $('#standings-sub').textContent = `after ${w.name}${game.stars ? ' · ' + starNote(game.stars) : ''}`;
  const list = $('#standings-list');
  list.innerHTML = '';
  champTable().forEach((r, i) => {
    const li = document.createElement('li');
    li.style.setProperty('--pc', r.hex);
    const race = r.race ? `${ordinal(r.race.place)} <b>+${r.race.pts}</b>` : '';
    li.innerHTML = `<span class="pos">${ordinal(i + 1)}</span><span class="who">${r.name}</span><span class="gain">${race}</span><span class="tot">${r.total}</span>`;
    list.appendChild(li);
  });
  $('#next-thumb').style.backgroundImage = `url(img/${next.id}.jpg)`;
  $('#next-name').textContent = next.name;
  hud.visible(false);
  showScreen('standings');
}

function nextChampRace() {
  if (!champ || screen !== 'standings') return;
  sound.click();
  champ.index++;
  runChampRace();
}

// The best-placed human driver takes a trophy for the cup (1st gold, 2nd silver, 3rd bronze);
// the best result per cup is kept. CPU-only championships award nothing (null).
function champAward(rows) {
  const humans = new Set(champ.drivers.filter((d) => d.type !== 'cpu').map((d) => d.color));
  const i = rows.findIndex((r) => humans.has(r.color));
  if (i < 0) return null;
  return { ...awardTrophy(champ.pro ? proKey(champ.cup) : champ.cup, i + 1, champ.ids.length), who: rows[i], solo: humans.size === 1 };
}

function showPodium() {
  const rows = champTable();
  const champion = rows[0];
  const cup = cupInfo(champ.cup);
  if (champ.award === undefined) { champ.award = champAward(rows); fileFinal(rows); }
  const a = champ.award;
  $('#podium-kicker').textContent = `${cup.name}${champ.pro ? ' Pro' : ''} final`;
  $('#podium-trophy').innerHTML = trophySvg(a && a.medal ? a.medal : 'gold', cup.color, 'trophy');
  $('#podium-title').textContent = `${champion.name} wins!`;
  $('#podium-title').style.setProperty('--pc', champion.hex);
  const aw = $('#podium-award');
  aw.hidden = !a;
  if (a && a.medal) {
    const M = MEDAL_NAME[a.medal];
    const prev = a.prev ? MEDAL_NAME[MEDALS[a.prev]].toLowerCase() : '';
    const note = a.improved ? (prev ? `New best: up from ${prev}.` : 'A new trophy for the shelf.') : `Your best here: ${prev}.`;
    aw.className = 'podium-award m-' + a.medal;
    const cn = `${cup.name}${champ.pro ? ' Pro' : ''}`;
    const opened = !champ.pro && a.place === 1 && a.improved ? ' The Pro version of this cup is now open.' : '';
    aw.innerHTML = `<b>${a.solo ? `${M} in the ${cn}!` : `${a.who.name} takes ${a.medal} in the ${cn}!`}</b><small>${note}${opened}</small>`;
  } else if (a) {
    aw.className = 'podium-award m-none';
    const best = a.prev ? ` Your best here: ${MEDAL_NAME[MEDALS[a.prev]].toLowerCase()}.` : '';
    aw.innerHTML = `<b>${ordinal(a.place)} place${a.solo ? '' : ` for ${a.who.name}`}</b><small>Finish in the top three to win a trophy.${best}</small>`;
  }
  const n = champ.ids.length, laps = settings.laps;
  $('#podium-sub').textContent = `${n} table${n === 1 ? '' : 's'} · ${laps} lap${laps === 1 ? '' : 's'} each`;
  // podium blocks: 2nd, 1st, 3rd
  const pod = $('#podium');
  pod.innerHTML = '';
  for (const k of [1, 0, 2]) {
    const r = rows[k];
    if (!r) continue;
    const el = document.createElement('div');
    el.className = 'pod pod-' + (k + 1);
    el.style.setProperty('--pc', r.hex);
    el.innerHTML = `<span class="pod-car"></span><span class="pod-name">${r.name}</span><span class="pod-pts">${r.total} pts</span><span class="pod-block">${k + 1}</span>`;
    pod.appendChild(el);
  }
  const list = $('#podium-list');
  list.innerHTML = '';
  rows.forEach((r, i) => {
    if (i < 3) return;
    const li = document.createElement('li');
    li.style.setProperty('--pc', r.hex);
    li.innerHTML = `<span class="pos">${ordinal(i + 1)}</span><span class="who">${r.name}</span><span class="gain"></span><span class="tot">${r.total}</span>`;
    list.appendChild(li);
  });
  list.hidden = rows.length <= 3;
  hud.visible(false);
  sound.matchWin(true);
  showScreen('podium');
}

game.onMatchEnd = ({ winner, standings, mode }) => {
  fileLog('done', standings);
  if (champ && mode === 'race') {
    scoreChampRace(standings);
    setTimeout(() => { if (champ && screen === 'none') showStandings(); }, 1200);
    return;
  }
  setTimeout(() => {
    const list = $('#results-list');
    list.innerHTML = '';
    standings.forEach((e, i) => {
      const li = document.createElement('li');
      li.style.setProperty('--pc', e.color.hex);
      const detail = mode === 'h2h' ? `${e.points} point${e.points === 1 ? '' : 's'}` : raceDetail(e);
      li.innerHTML = `<span class="pos">${ordinal(i + 1)}</span><span class="who">${e.name}</span><span class="det">${detail}</span>`;
      list.appendChild(li);
    });
    $('#results-title').textContent = winner ? `${winner.name} wins!` : 'Finished';
    const rs = $('#results-stars'); if (rs) { rs.textContent = mode === 'race' && game.stars ? starNote(game.stars) : ''; rs.hidden = !rs.textContent; }
    $('#results-title').style.setProperty('--pc', winner ? winner.color.hex : '#fff');
    hud.visible(false);
    showScreen('results');
  }, 1200);
};

// a finish time, or for a car still out on the track the distance it had left: "+0.3 lap"
function raceDetail(e) {
  if (e.finished) return formatTime(e.finishTime);
  if (e.gapLaps == null) return 'did not finish';
  const g = Math.max(0.1, Math.round(e.gapLaps * 10) / 10);
  return `+${g.toFixed(1)} lap${g > 1 ? 's' : ''}`;
}

function quitToMenu() {
  fileLog('quit');
  if (champ && champ.done && champ.done < champ.ids.length) fileFinal(champTable());
  champ = null;
  hud.visible(false);
  $('#touch').classList.remove('show');
  sound.stopEngines();
  game.startAttract();
  showScreen('lobby');
  renderLobby();
}

function togglePause() {
  if (screen === 'pause') { game.pause(false); showScreen('none'); return; }
  if (screen === 'none' && game.pause(true)) {
    if (game.log) game.log.pauses++;
    $('#btn-restart').textContent = champ ? 'Restart this race' : game.mode === 'tt' ? 'Restart time trial' : 'Restart';
    $('#btn-quit').textContent = champ ? 'Quit championship' : 'Quit to menu';
    showScreen('pause');
  }
}

// ---------- buttons ----------
$('#btn-play').onclick = () => { if (!WORLDS.length) return; sound.ensure(); sound.click(); showScreen('lobby'); renderLobby(); };
if (XMAS) {
  // before the first cup opens: nothing to play yet
  if (!WORLDS.length) { const b = $('#btn-play'); b.disabled = true; b.textContent = T('title.locked', { date: CUPS[0].opensText }); }
  // early access for Andreas: five quick taps on the logo open (or lock) every cup, then the page reloads.
  // Not on the public website (see EARLY_TAP in edition.js).
  let taps = 0, tapT = 0;
  if (EARLY_TAP) $('.logo').addEventListener('click', () => {
    const now = performance.now();
    taps = now - tapT < 600 ? taps + 1 : 1; tapT = now;
    if (taps >= 5) { setEarly(!EARLY); location.reload(); }
  });
  // texts edited in the page (#edit) show at once
  COPY.onChange(() => { applyCopy(); GRAND_TOUR.name = T('tour.name'); GRAND_TOUR.blurb = T('tour.blurb'); if (screen === 'lobby') renderLobby(); });
}
$('#btn-settings').onclick = () => { sound.ensure(); openSettings('title'); };
$('#btn-lobby-settings').onclick = () => openSettings('lobby');
$('#btn-pause-settings').onclick = () => openSettings('pause');
$('#btn-settings-back').onclick = () => closeSettings();
$('#btn-controls').onclick = () => { sound.click(); showScreen('controls'); renderControls(); };
$('#btn-controls-back').onclick = () => { sound.click(); input.capture = null; showScreen('settings'); };
$('#btn-controls-reset').onclick = () => { input.resetBindings(); renderControls(); };
$('#btn-lobby-back').onclick = () => { sound.click(); showScreen('title'); };
$('#btn-start').onclick = () => startRace();
$('#btn-resume').onclick = () => togglePause();
$('#btn-restart').onclick = () => { game.pause(false); restartCurrent(); };
$('#btn-quit').onclick = () => { game.pause(false); quitToMenu(); };
$('#btn-again').onclick = () => startRace();
$('#btn-menu').onclick = () => quitToMenu();
$('#btn-next').onclick = () => nextChampRace();
$('#btn-champ-quit').onclick = () => { sound.click(); quitToMenu(); };
$('#btn-champ-again').onclick = () => { sound.click(); startRace(); };
$('#btn-champ-menu').onclick = () => { sound.click(); quitToMenu(); };
$('#btn-sound').onclick = () => { sound.ensure(); sound.setMuted(!sound.muted); updateSoundBtn(); };
$('#btn-fs').onclick = () => toggleFullscreen();
$('#btn-pause').onclick = () => { sound.click(); togglePause(); };
$('#btn-gpu-hint').onclick = () => { sound.click(); perf.dismissHint(); $('#gpu-hint').hidden = true; };
function updateSoundBtn() { $('#btn-sound').textContent = sound.muted ? '🔇' : '🔊'; $('#btn-sound').setAttribute('aria-label', sound.muted ? 'Sound off' : 'Sound on'); }
updateSoundBtn();
// ?ab=1: a button in the race that flips between the new and the previous sound of this table (samples.js PILOT)
let updateAbBtn = () => {};
if (params.get('ab') === '1') {
  sound.ab = true;
  const b = document.createElement('button');
  b.id = 'btn-ab'; b.className = 'icon-btn'; $('#corner').prepend(b);
  updateAbBtn = () => {
    const id = game.def && game.def.id, what = [PILOT.fx.has(id) && 'effects', PILOT.music.has(id) && 'music'].filter(Boolean);
    b.disabled = !what.length;
    b.textContent = !what.length ? 'A = B' : sound.old ? 'OLD' : 'NEW';
    b.setAttribute('aria-label', what.length ? `${sound.old ? 'Old' : 'New'} ${what.join(' and ')} playing, tap to switch` : 'No new sound on this table yet');
    b.style.background = !what.length ? '' : sound.old ? '#8a4b12' : '#1d6b3a';
  };
  b.onclick = () => { sound.setOld(!sound.old); updateAbBtn(); b.blur(); }; // (blur: Space and Enter are driving keys)
}
function toggleFullscreen() {
  if (document.fullscreenElement) document.exitFullscreen?.();
  else document.documentElement.requestFullscreen?.().catch(() => {});
}

input.on((type, e) => {
  if (type === 'layout') { if (screen === 'lobby') renderLobby(); if (screen === 'controls') renderControls(); return; }
  if (type !== 'keydown') return;
  if (input.capture) return;
  if (e.code === 'Escape' || e.code === 'KeyP') {
    if (screen === 'none' || screen === 'pause') togglePause();
    else if (screen === 'lobby' && e.code === 'Escape') showScreen('title');
    else if (screen === 'controls' && e.code === 'Escape') $('#btn-controls-back').click();
    else if (screen === 'settings' && e.code === 'Escape') closeSettings();
    else if ((screen === 'standings' || screen === 'podium') && e.code === 'Escape') quitToMenu();
  }
  if (e.code === 'KeyF' && (screen === 'none' || screen === 'pause')) toggleFullscreen();
  if (e.code === 'F3') { e.preventDefault?.(); perf.toggleOverlay(); }
  if ((e.code === 'KeyM' || e.key === 'm' || e.key === 'M') && screen === 'none' && !input.isGameKey('KeyM') && game.state !== 'attract') hud.minimap?.toggle();
  if (e.code === 'Enter') {
    if (screen === 'none') { if (game.canSkipWait()) game.skipWait(); }
    else if (screen === 'title') $('#btn-play').click();
    else if (screen === 'lobby') startRace();
    else if (screen === 'results') startRace();
    else if (screen === 'standings') nextChampRace();
    else if (screen === 'podium') startRace();
  }
});

// touch zones
for (const side of ['left', 'right']) {
  const z = $('#touch-' + side);
  const on = (v) => (e) => { e.preventDefault(); if (v && !input.touch[side]) input.touch[side + 'At'] = performance.now(); input.touch[side] = v; z.classList.toggle('down', v); };
  z.addEventListener('pointerdown', on(true));
  z.addEventListener('pointerup', on(false));
  z.addEventListener('pointercancel', on(false));
  z.addEventListener('pointerleave', on(false));
}
// brake buttons, one above each steering button: their own pointers (never steering their half), so the other
// thumb keeps steering; braking at a standstill reverses
const brakesDown = new Set();
for (const b of document.querySelectorAll('.touch-brake')) {
  const on = (v) => (e) => {
    e.preventDefault(); e.stopPropagation();
    if (v) brakesDown.add(b); else brakesDown.delete(b);
    input.touch.brake = brakesDown.size > 0;
    b.classList.toggle('down', v);
  };
  b.addEventListener('pointerdown', on(true));
  b.addEventListener('pointerup', on(false));
  b.addEventListener('pointercancel', on(false));
  b.addEventListener('pointerleave', on(false));
}
function releaseTouch() {
  input.touch.left = input.touch.right = input.touch.brake = false;
  brakesDown.clear();
  for (const el of document.querySelectorAll('#touch .down')) el.classList.remove('down');
}
// a tap anywhere skips the wait for the other cars at the end of a race (not on the pause and sound buttons)
window.addEventListener('pointerdown', (e) => {
  if (screen === 'none' && game.canSkipWait() && !(e.target.closest && e.target.closest('#corner'))) game.skipWait();
}, true);
let firstVisit = false;
try { firstVisit = !localStorage.getItem(SETTINGS_KEY); } catch (e) { /* ignore */ }
if (matchMedia('(pointer: coarse)').matches && !matchMedia('(pointer: fine)').matches && firstVisit) {
  settings.slots[0] = { type: 'touch' };
}

// gamepads: press A in the lobby to take a seat, Start to begin
function pollPads() {
  const presses = input.pollPadPresses();
  for (const p of presses) {
    if (screen === 'title' && (p.button === 0 || p.button === 9)) { $('#btn-play').click(); continue; }
    if (screen === 'lobby') {
      if (p.button === 9) { startRace(); continue; }
      if (p.button === 0) {
        if (settings.slots.some((s) => s.type === 'pad' && s.pad === p.pad)) continue;
        let idx = settings.slots.findIndex((s) => s.type === 'cpu' || s.type === 'off');
        if (idx < 0) idx = settings.slots.findIndex((s) => s.type !== 'pad');
        if (idx >= 0) { settings.slots[idx] = { type: 'pad', pad: p.pad }; sound.click(); renderLobby(); }
      }
      if (p.button === 1) { const i = settings.slots.findIndex((s) => s.type === 'pad' && s.pad === p.pad); if (i >= 0) { settings.slots[i] = { type: 'cpu' }; renderLobby(); } }
    }
    if ((screen === 'none' || screen === 'pause') && p.button === 9) togglePause();
    if (screen === 'none' && p.button === 0 && game.canSkipWait()) game.skipWait();
    if (screen === 'results' && p.button === 0) startRace();
    if (screen === 'standings' && (p.button === 0 || p.button === 9)) nextChampRace();
    if (screen === 'podium' && p.button === 0) startRace();
  }
}
window.addEventListener('gamepadconnected', () => { if (screen === 'lobby') renderLobby(); $('#pad-hint').hidden = false; });

window.addEventListener('resize', () => { R.resize(); game.updateParticleScale(); });
// Names in the boxes of the lobby: a word that is wider than its box (narrow phones, a large system font) makes the
// whole row's type smaller, never the box wider. Measured when the lists are drawn, shown or resized, and with the font.
function fitNames() {
  const rows = [...document.querySelectorAll('#world-list .cup-row, #cup-list')].filter((r) => r.clientWidth);
  for (const r of rows) r.style.removeProperty('--fit');
  const fit = rows.map((r) => {
    let k = 1;
    for (const n of r.querySelectorAll('.wname, .cup-name')) {
      const card = n.parentElement, inner = (e) => { const c = getComputedStyle(e); return e.clientWidth - parseFloat(c.paddingLeft) - parseFloat(c.paddingRight); };
      const box = Math.min(card.clientWidth - 8, inner(card), n.matches('.wname') ? inner(n) : Infinity), q = document.createRange(); q.selectNodeContents(n.firstChild); // (a tile's name also holds the best time)
      for (const l of q.getClientRects()) if (l.width * k > box) k = box / l.width;
    }
    return Math.max(0.5, k);
  });
  rows.forEach((r, i) => { if (fit[i] < 1) r.style.setProperty('--fit', (fit[i] * 0.99).toFixed(3)); });
}
{ let w = 0; new ResizeObserver(() => { const n = $('#world-list').clientWidth; if (n !== w) { w = n; fitNames(); } }).observe($('#world-list')); }
document.fonts?.ready.then(fitNames);
document.addEventListener('visibilitychange', () => {
  if (document.hidden && screen === 'none') togglePause();
  // silence the music and engines while the tab or app is in the background
  if (document.hidden) { if (sound.ctx && sound.ctx.state === 'running') sound.ctx.suspend(); }
  else if (sound.ctx) sound.ensure();
});

// Android back button (called by the app's MainActivity): one step back through the menus, pause while
// racing. Returns 'exit' on the title screen, where the app then goes to the background.
// Between championship races back does nothing (one stray press mustn't lose a cup; Quit is on screen).
window.__ttBack = () => {
  if (input.capture) { input.capture = null; if (screen === 'controls') renderControls(); return 'ok'; }
  if (screen === 'title') return 'exit';
  if (screen === 'none' || screen === 'pause') togglePause();
  else if (screen === 'lobby') $('#btn-lobby-back').click();
  else if (screen === 'controls') $('#btn-controls-back').click();
  else if (screen === 'settings') closeSettings();
  else if (screen === 'results' || screen === 'podium') quitToMenu();
  return 'ok';
};

// ---------- main loop ----------
// Even pacing. The physics runs in fixed steps of 1/120 s and a frame shows the last step, so a frame that gets one
// step more or fewer than its neighbours shows as a small jerk. Frame times from the browser wobble by a fraction of
// a millisecond, which near 60 Hz made that happen 30 to 45 times a minute. So a frame that arrives on time (or one,
// two refreshes late) is given exactly that many refresh periods, and a period within 3 % of a whole number of steps
// (60 Hz: 2, 120 Hz: 1) counts as exactly that. Screens at 90 or 144 Hz still alternate (1-1-2, 2-2-1).
const STEP_MS = 1000 / 120;
function evenDt(dtMs) {
  let T = perf.targetMs;
  const m = Math.round(dtMs / T);
  if (m < 1 || m > 3 || Math.abs(dtMs - m * T) > 0.15 * T) return dtMs;
  const n = Math.round(T / STEP_MS);
  if (n >= 1 && Math.abs(T - n * STEP_MS) < 0.03 * T) T = n * STEP_MS;
  return m * T;
}
function frame(now) {
  requestAnimationFrame(frame);
  // on 120–240 Hz screens render every k-th refresh (evenly paced, ~60–80 fps) unless "Max" is chosen
  if (!perf.frameStart(now) || warming) return;
  const dtMs = now - lastT;
  lastT = now;
  pollPads();
  game.update(Math.min(0.1, evenDt(dtMs) / 1000));
  const racing = screen === 'none' && game.state === 'race';
  perf.frameDone(dtMs, racing);
  if (racing) game.log?.frame(dtMs, perf.targetMs, R.renderScale);
  perf.onFrame?.();
}

// ---------- boot ----------
(async function boot() {
  try {
    await Promise.race([
      Promise.all([document.fonts.load('40px "Lilita One"'), document.fonts.load('16px Rubik')]),
      new Promise((r) => setTimeout(r, 1500)),
    ]);
  } catch (e) { /* fonts optional */ }
  const w = params.get('world') || settings.world;
  await ensureWorld(w);
  if (params.get('view') === 'top') {
    // layout overview for development
    game.startAttract();
    game.state = 'idle';
    R.elevation = Math.PI / 2 - 0.001;
    const b = game.def.bounds;
    R.placeCamera((b.minX + b.maxX) / 2, (b.minZ + b.maxZ) / 2, (b.maxX - b.minX) * 1.08);
    game.updateCamera = () => {};
    $('#loading').classList.remove('show');
    showScreen('none');
  } else if (params.get('autostart')) {
    if (params.get('p')) params.get('p').split(',').forEach((t, i) => { settings.slots[i] = { type: t }; });
    if (params.get('mode')) settings.mode = params.get('mode');
    if (CUP_IDS.includes(params.get('cup'))) settings.cup = params.get('cup');
    settings.world = w;
    await startRace();
  } else {
    game.startAttract();
    await warmUp();
    showScreen('title');
  }
  $('#boot').classList.add('done');
  if (params.get('test')) {
    // automated tests drive the clock themselves
    window.__tt.step = (sec = 0) => { const info = R.renderer.info; info.autoReset = false; game.simulate(sec); info.reset(); game.update(0.0001); return { ...info.render, geometries: info.memory.geometries, textures: info.memory.textures }; };
    window.__tt.start = startRace;
    window.__tt.screen = () => screen;
    window.__tt.champ = () => champ;
    window.__tt.trophies = loadTrophies;
    window.__tt.lobby = () => { showScreen('lobby'); renderLobby(); };
    window.__tt.ready = true;
  } else requestAnimationFrame(frame);
})().catch((err) => {
  console.error(err);
  $('#boot').innerHTML = `<p>Sorry, the game could not start.<br><small>${String(err && err.message || err)}</small></p>`;
});
