// Which edition this page plays: the main game (index.html) or the Christmas edition (christmas.html sets
// <html data-edition="xmas">; ?edition=xmas works on any page, e.g. for the test tools). The Christmas edition
// has its own cups and keeps its own settings, records, trophies and stars.
const tag = (document.documentElement.dataset.edition || new URLSearchParams(location.search).get('edition') || '').toLowerCase();
export const XMAS = tag === 'xmas';
export const EDITION = XMAS ? 'xmas' : 'main';
if (XMAS) document.documentElement.classList.add('xmas');
// localStorage key for this edition ('tabletop-turbo.stars.v1' -> 'tabletop-turbo-xmas.stars.v1')
export const storeKey = (k) => (XMAS ? k.replace(/^tabletop-turbo\./, 'tabletop-turbo-xmas.') : k);
