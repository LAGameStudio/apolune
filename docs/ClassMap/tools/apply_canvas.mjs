// Usage: node apply_canvas.mjs <macusanite checkout> <vault dir> <patches.json>
import fs from 'node:fs';
import path from 'node:path';
import { pathToFileURL } from 'node:url';
const [mac, vault, patchFile] = process.argv.slice(2).map((p) => path.resolve(p));
const { createVaultApi } = await import(pathToFileURL(path.join(mac, 'src/lib/api.js')));
const { openVault } = await import(pathToFileURL(path.join(mac, 'cli/vaultFs.js')));
const rd = async (t) => fs.readFileSync(t, 'utf8');
const api = createVaultApi({ openVault, readFile: rd, writeFile: async () => {}, readBinaryFile: rd, writeBinaryFile: async () => {} });
await api.dispatch('vault.open', { path: vault, create: true, name: 'Apolune Class Map', description: 'Every class in the Apolune engine, one canvas per subsystem' });
const patches = JSON.parse(fs.readFileSync(patchFile, 'utf8'));
for (const [vein, patch] of Object.entries(patches)) {
  delete patch.routing;
  await api.dispatch('world.mark', { path: vein, on: true });
  const r = await api.dispatch('world.set', { path: vein, patch, label: 'Generated class map', 'no-history': true });
  console.log(vein, r.cards, 'cards', r.groups, 'groups', r.bonds, 'bonds');
}
