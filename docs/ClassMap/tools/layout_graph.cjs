// Usage: NODE_PATH=<dir with cytoscape + cytoscape-fcose> node layout_graph.cjs <graph.json> <out.json>
// Lays out each Visual Studio section with fcose on its own links, shelf-packs the
// sections inside their subsystem, then stacks the subsystems in layer rows, so
// group boxes never overlap.
const fs = require('fs');
const cytoscape = require('cytoscape'); const fcose = require('cytoscape-fcose'); cytoscape.use(fcose);
const [inp, out] = process.argv.slice(2);
const G = JSON.parse(fs.readFileSync(inp, 'utf8'));
const hubs = new Set(G.hubs), LB = new Set(['ListItem', 'LinkedList']);
const secOf = {}, secs = {};
for (const n of G.nodes) { const k = n.sub + '\u0000' + n.sec; secOf[n.id] = k; (secs[k] ||= []).push(n.id); }
const secEdges = {};
for (const [a, b, t] of G.edges) {
  if (t === 'inherit' ? LB.has(a) : hubs.has(b)) continue;
  if (a !== b && secOf[a] && secOf[a] === secOf[b]) (secEdges[secOf[a]] ||= []).push([a, b]);
}
const PAD_SEC = 40, PAD_SUB = 90, GAP = 60;
const local = {}, box = {};
for (const [k, ids] of Object.entries(secs)) {
  const els = ids.map((id) => ({ data: { id } }));
  const seen = new Set();
  (secEdges[k] || []).forEach(([a, b], i) => { const key = a + '>' + b; if (!seen.has(key)) { seen.add(key); els.push({ data: { id: 'e' + i, source: a, target: b } }); } });
  const cy = cytoscape({ headless: true, styleEnabled: true, elements: els, style: [{ selector: 'node', style: { width: 26, height: 26 } }] });
  if (ids.length > 1) cy.layout({ name: 'fcose', randomize: true, animate: false, nodeRepulsion: 6000, idealEdgeLength: 60, gravity: 0.6, packComponents: true, nodeSeparation: 60, tile: true, tilingPaddingVertical: 24, tilingPaddingHorizontal: 24 }).run();
  const bb = cy.nodes().boundingBox();
  local[k] = {}; cy.nodes().forEach((n) => { const p = n.position(); local[k][n.id()] = [p.x - bb.x1, p.y - bb.y1]; });
  box[k] = { w: Math.max(bb.w, 60) + 2 * PAD_SEC, h: Math.max(bb.h, 60) + 2 * PAD_SEC + 30 };
  cy.destroy();
}
function shelf(items, target) {     // items: {w,h,key} -> positions
  items = [...items].sort((a, b) => b.h - a.h);
  let x = 0, y = 0, sh = 0, W = 0; const pos = {};
  for (const it of items) {
    if (x > 0 && x + it.w > target) { x = 0; y += sh + GAP; sh = 0; }
    pos[it.key] = [x, y]; x += it.w + GAP; sh = Math.max(sh, it.h); W = Math.max(W, x - GAP);
  }
  return { pos, w: W, h: y + sh };
}
const subBox = {}, secPos = {};
for (const [sub] of G.subs) {
  const items = Object.keys(secs).filter((k) => k.startsWith(sub + '\u0000')).map((key) => ({ key, ...box[key] }));
  const area = items.reduce((s, i) => s + i.w * i.h, 0);
  const r = shelf(items, Math.max(Math.max(...items.map((i) => i.w)), Math.sqrt(area) * 1.4));
  secPos[sub] = r.pos; subBox[sub] = { w: r.w + 2 * PAD_SUB, h: r.h + 2 * PAD_SUB + 60 };
}
// layers from Product (top) to Foundation (bottom)
const pos = {}; let y = 0;
const layers = [...G.layers].reverse();
const rowW = (subs) => subs.reduce((s, sub) => s + subBox[sub].w, 0) + 160 * (subs.length - 1);
const maxW = Math.max(...layers.map(([, , subs]) => rowW(subs)));
for (const [, , subs] of layers) {
  let x = (maxW - rowW(subs)) / 2, rowH = 0;
  for (const sub of subs) {
    const sx = x, sy = y;
    for (const [k, [px, py]] of Object.entries(secPos[sub])) {
      for (const [id, [lx, ly]] of Object.entries(local[k])) {
        pos[id] = [Math.round(sx + PAD_SUB + px + PAD_SEC + lx), Math.round(sy + PAD_SUB + 60 + py + PAD_SEC + 30 + ly)];
      }
    }
    x += subBox[sub].w + 160; rowH = Math.max(rowH, subBox[sub].h);
  }
  y += rowH + 200;
}
fs.writeFileSync(out, JSON.stringify(pos));
console.log(Object.keys(pos).length, 'positions');
process.exit(0);
