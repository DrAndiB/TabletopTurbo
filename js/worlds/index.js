// World registry. Each world module exports a definition with track, bounds, lighting and build(kit).
import breakfast from './breakfast.js';
import desk from './desk.js';
import pool from './pool.js';
import garden from './garden.js';
import workshop from './workshop.js';
import mars from './mars.js';
import watertable from './watertable.js';
import pinball from './pinball.js';
import railway from './railway.js';
import bathroom from './bathroom.js';
import gingerbread from './gingerbread.js';
import toybox from './toybox.js';
import boardroom from './boardroom.js';
import watchmaker from './watchmaker.js';
import dollhouse from './dollhouse.js';
import chemlab from './chemlab.js';
import moselle from './moselle.js';
import fouer from './fouer.js';
import grund from './grund.js';
import oldtown from './oldtown.js';
import butter from './butter.js';
import pass from './pass.js';
import bowling from './bowling.js';
import rooftop from './rooftop.js';
import sushi from './sushi.js';
import vinyl from './vinyl.js';
import stage from './stage.js';
import volcano from './volcano.js';
import giza from './giza.js';
import nile from './nile.js';
import tomb from './tomb.js';
import valley from './valley.js';
import dino from './dino.js';
import castle from './castle.js';
import pirate from './pirate.js';
import robot from './robot.js';
// the Christmas edition (christmas.html)
import { XMAS } from '../edition.js';
import slippers from './slippers.js';
import bakery from './bakery.js';
import moselleX from './moselle-x.js';
import himmelsland from './himmelsland.js';

// Cups of four tables, easiest cup first and easiest table first within each cup (Mario Kart style).
// `level` (1-4) is the difficulty shown in the menu, `color` the cup's accent. Worlds that are not in
// WORLDS (still under construction) are skipped wherever cups are used, so a cup simply shows fewer
// tables until they are done.
const MAIN_CUPS = [
  { id: 'crumb', name: 'Crumb Cup', level: 1, color: '#2fae5a', blurb: 'Easy rides for warming up', worlds: ['breakfast', 'garden', 'gingerbread', 'toybox'] },
  { id: 'doodle', name: 'Doodle Cup', level: 2, color: '#2f6fe0', blurb: 'Slippery and splashy', worlds: ['desk', 'bathroom', 'pool', 'watertable'] },
  { id: 'turbo', name: 'Turbo Cup', level: 3, color: '#f07b1d', blurb: 'Jumps, trains and tight bends', worlds: ['workshop', 'boardroom', 'mars', 'railway'] },
  { id: 'chaos', name: 'Chaos Cup', level: 4, color: '#8a4fd8', blurb: 'For experts only', worlds: ['pinball', 'chemlab', 'dollhouse', 'watchmaker'] },
  // a tour of Luxembourg, easy to expert within the cup
  { id: 'duchy', name: 'Grand Duchy Cup', level: 3, color: '#00a1de', blurb: 'A tour of Luxembourg, easy to expert', worlds: ['moselle', 'fouer', 'grund', 'oldtown'] },
  // drift cars only: tap the brake while steering to slide, hold the slide to charge a boost
  { id: 'drift', name: 'Drift Cup', level: 3, color: '#e8337a', blurb: 'Slide sideways, charge sparks, boost out', worlds: ['butter', 'pass', 'bowling', 'rooftop'] },
  // the moving-floor cup: conveyor belts, spinning decks, trapdoors and lava
  { id: 'mayhem', name: 'Mayhem Cup', level: 4, color: '#ff5a1f', blurb: 'Moving floors, spinning decks, trapdoors and lava', worlds: ['sushi', 'vinyl', 'stage', 'volcano'] },
  // ancient Egypt, easy to expert: a Giza sandpit, the Nile, inside a pyramid and a sandstorm in the valley
  { id: 'egypt', name: 'Pharaoh Cup', level: 3, color: '#d9a21b', blurb: 'Sand, the Nile and a pharaoh\'s tomb', worlds: ['giza', 'nile', 'tomb', 'valley'] },
  // four toy sets from four ages, easy to expert: dinosaurs, a knights' castle, a pirate cove, a tin-robot city
  { id: 'time', name: 'Time Machine Cup', level: 3, color: '#12b5a0', blurb: 'Dinosaurs, knights, pirates and robots', worlds: ['dino', 'castle', 'pirate', 'robot'] },
];

// The Christmas edition: a season of Luxembourg tables, a cup for each stage of it. Cups without tables yet show as
// "coming soon" (`soon`: when they open).
const XMAS_CUPS = [
  { id: 'kleeschen', name: 'Kleeschen Cup', level: 1, color: '#c8283a', blurb: 'Saint Nicholas comes on 6 December', worlds: ['slippers', 'moselle-x', 'bakery', 'himmelsland'] },
  { id: 'wantermaart', name: 'Wantermaart Cup', level: 2, color: '#1f8a5b', blurb: 'Christmas markets, ice and lights', worlds: [], soon: 'Coming in Advent' },
  { id: 'chreschtdag', name: 'Chrëschtdag Cup', level: 3, color: '#c9962b', blurb: 'Christmas Eve and Christmas Day', worlds: [], soon: 'Coming for Christmas' },
  { id: 'guddeRutsch', name: 'Gudde Rutsch Cup', level: 4, color: '#3b4bb8', blurb: 'New Year\'s Eve: a good slide', worlds: [], soon: 'Coming for New Year' },
];
export const CUPS = XMAS ? XMAS_CUPS : MAIN_CUPS;

// menu order = cup order (also the order of the "Grand Tour" championship)
const ALL = XMAS ? [slippers, moselleX, bakery, himmelsland] : [
  breakfast, garden, gingerbread, toybox,
  desk, bathroom, pool, watertable,
  workshop, boardroom, mars, railway,
  pinball, chemlab, dollhouse, watchmaker,
  moselle, fouer, grund, oldtown,
  butter, pass, bowling, rooftop,
  sushi, vinyl, stage, volcano,
  giza, nile, tomb, valley,
  dino, castle, pirate, robot,
];
// Worlds still under construction can be listed here: they stay out of the menu but load with ?world=<id>.
const IN_PROGRESS = new Set([]);
export const WORLDS = ALL.filter((w) => !IN_PROGRESS.has(w.id));
export function worldById(id) { return ALL.find((w) => w.id === id) || WORLDS[0]; }
// the playable tables of a cup, in cup order
export function cupWorlds(cup) { return cup ? cup.worlds.map((id) => WORLDS.find((w) => w.id === id)).filter(Boolean) : []; }
export function cupById(id) { return CUPS.find((c) => c.id === id) || null; }
