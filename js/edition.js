// Which game this page plays: Tabletop Turbo (index.html) or Gudde Rutsch!, the Luxembourg Christmas racer built on it
// (gudde-rutsch.html sets <html data-edition="xmas">; ?edition=xmas works on any page, e.g. for the test tools).
// Gudde Rutsch! has its own tables, cups, texts (copy.json) and keeps its own settings, records, trophies and stars.
const q = new URLSearchParams(location.search);
const tag = (document.documentElement.dataset.edition || q.get('edition') || '').toLowerCase();
export const XMAS = tag === 'xmas';
export const EDITION = XMAS ? 'xmas' : 'main';
if (XMAS) document.documentElement.classList.add('xmas');
// localStorage key for this game ('tabletop-turbo.stars.v1' -> 'gudde-rutsch.stars.v1')
export const storeKey = (k) => (XMAS ? k.replace(/^tabletop-turbo\./, 'gudde-rutsch.') : k);

// Gudde Rutsch! opens its cups on set dates. "Early access" opens them all at once: ?early=1 (and ?early=0 to lock
// again), the test tools (?test=1), or five quick taps on the logo of the title screen. The taps only work on a
// page that asks for them (<html data-early-tap>): the development page and the private preview do, the public
// website does not (make_gudde_rutsch.py --public).
const EARLY_KEY = 'gudde-rutsch.early';
function stored() { try { return localStorage.getItem(EARLY_KEY) === '1'; } catch (e) { return false; } }
export function setEarly(on) { try { if (on) localStorage.setItem(EARLY_KEY, '1'); else localStorage.removeItem(EARLY_KEY); } catch (e) { /* private mode */ } }
if (q.has('early')) setEarly(q.get('early') !== '0');
export const EARLY = q.has('test') || stored();
export const EARLY_TAP = document.documentElement.hasAttribute('data-early-tap');
// today's date on this device as 'YYYY-MM-DD'
export function today() { const d = new Date(), p = (n) => String(n).padStart(2, '0'); return `${d.getFullYear()}-${p(d.getMonth() + 1)}-${p(d.getDate())}`; }
