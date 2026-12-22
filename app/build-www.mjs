// Copies the web game from the repository root into app/www, the folder Capacitor packs into the app.
// The game has no build step, so this is a plain copy of what the website serves.
import { cpSync, rmSync, mkdirSync, existsSync, readFileSync, writeFileSync } from 'node:fs';
import { dirname, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const here = dirname(fileURLToPath(import.meta.url));
const root = join(here, '..');
const out = join(here, 'www');
const ITEMS = ['index.html', 'css', 'js', 'img', 'fonts', 'vendor', 'audio', 'models'];

rmSync(out, { recursive: true, force: true });
mkdirSync(out, { recursive: true });
for (const item of ITEMS) {
  const src = join(root, item);
  if (!existsSync(src)) throw new Error(`missing ${item} in the repository root`);
  cpSync(src, join(out, item), { recursive: true });
}
// Test builds: TEST_QUERY="cars=switch" starts the app as if the page had been opened with ?cars=switch
const query = process.env.TEST_QUERY;
if (query) {
  if (!/^[\w=&-]+$/.test(query)) throw new Error(`TEST_QUERY not allowed: ${query}`);
  const page = join(out, 'index.html'), html = readFileSync(page, 'utf8');
  if (!html.includes('</title>')) throw new Error('no </title> in index.html');
  writeFileSync(page, html.replace('</title>', `</title>\n<script>if (!location.search) history.replaceState(null, '', '?${query}');</script>`));
}
console.log(`www: copied ${ITEMS.join(', ')}`);
