// Gudde Rutsch!: the tables and cups of the Luxembourg Christmas racer. Four cups follow the season and open on
// set dates (`opens`, 'YYYY-MM-DD' on the player's device; edition.js EARLY opens everything). A cup that is not
// open yet, or has no finished tables, shows in the menu with the day it opens. The standalone build
// (_dev/tools/make_gudde_rutsch.py --dist) ships this file as js/worlds/index.js, so it exports the same names.
// Tabletop Turbo has the same four cups after its own (index.js), open from the start and without the collecting.
import { EARLY, today } from '../edition.js';
import slippers from './slippers.js';
import bakery from './bakery.js';
import moselleX from './moselle-x.js';
import himmelsland from './himmelsland.js';
import wantermaart from './wantermaart.js';
import kinnekswiss from './kinnekswiss.js';
import viichten from './viichten.js';
import barbara from './barbara.js';
import grundX from './grund-x.js';
import beemchen from './beemchen.js';
import traipen from './traipen.js';
import findel from './findel.js';
import oldtownX from './oldtown-x.js';
import routbreck from './routbreck.js';
import mellerdall from './mellerdall.js';
import midnight from './midnight.js';

export const TABLES = [slippers, moselleX, bakery, himmelsland, wantermaart, kinnekswiss, viichten, barbara, grundX, beemchen, traipen, findel, oldtownX, routbreck, mellerdall, midnight];

export const DEFS = [
  { id: 'kleeschen', name: 'Kleeschen Cup', level: 1, color: '#c8283a', blurb: 'Saint Nicholas comes on 6 December', opens: '2026-12-06', worlds: ['slippers', 'moselle-x', 'bakery', 'himmelsland'] },
  { id: 'wantermaart', name: 'Wantermaart Cup', level: 2, color: '#1f8a5b', blurb: 'Christmas markets, ice and lights', opens: '2026-12-13', worlds: ['wantermaart', 'kinnekswiss', 'viichten', 'barbara'] },
  { id: 'chreschtdag', name: 'Chrëschtdag Cup', level: 3, color: '#c9962b', blurb: 'Christmas Eve and Christmas Day', opens: '2026-12-18', worlds: ['grund-x', 'beemchen', 'traipen', 'findel'] },
  { id: 'silvester', name: 'Silvester Cup', level: 4, color: '#3b4bb8', blurb: 'New Year\'s Eve: everything slides', opens: '2026-12-25', worlds: ['oldtown-x', 'routbreck', 'mellerdall', 'midnight'] },
];
const MONTHS = ['January', 'February', 'March', 'April', 'May', 'June', 'July', 'August', 'September', 'October', 'November', 'December'];
const dayName = (iso) => `${+iso.slice(8)} ${MONTHS[+iso.slice(5, 7) - 1]}`;
const now = today();
export const CUPS = DEFS.map((c) => {
  const built = c.worlds.some((id) => TABLES.some((w) => w.id === id));
  const open = built && (EARLY || now >= c.opens);
  // `soon`: the line a closed cup shows instead of its tables
  return { ...c, open, opensText: dayName(c.opens), soon: open ? null : `Opens ${dayName(c.opens)}` };
});
const closed = new Set(CUPS.filter((c) => !c.open).flatMap((c) => c.worlds));
export const WORLDS = TABLES.filter((w) => !closed.has(w.id));
export const SHOW_WORLD = WORLDS[0] || TABLES[0];
export function worldById(id) { return (EARLY ? TABLES : WORLDS).find((w) => w.id === id) || SHOW_WORLD; }
export function cupWorlds(cup) { return cup ? cup.worlds.map((id) => WORLDS.find((w) => w.id === id)).filter(Boolean) : []; }
export function cupById(id) { return CUPS.find((c) => c.id === id) || null; }
