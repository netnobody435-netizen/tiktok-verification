// Plays a pixelfx effect and reduces each frame to coarse coloured cells, which engine/lp.py rebuilds as 3D facets.
// node fx_bake.mjs explosions/big-explosion <cell px> <fps> <colours> [options json]
import { pathToFileURL } from "url"; import os from "os";
const K = (process.env.WS_KIT || os.homedir() + "/.warstory") + "/pixelfx/src/"; const [id, cs, fp, nc, oj] = process.argv.slice(2), C = +cs, fps = +fp;
const { createFrame, clearFrame, createFx } = await import(pathToFileURL(K + "core/index.js").href), mod = await import(pathToFileURL(K + `fx/${id}.js`).href);
const [W, H] = mod.meta.size, [ox, oy] = mod.meta.origin, F = createFrame(W, H), fx = createFx(mod, { x: ox, y: oy, light: 0, ...JSON.parse(oj || "{}") }), fr = [];
for (let f = 0; f < mod.meta.duration * fps; f++) {
  clearFrame(F); fx.draw(F); const cells = [];
  for (let y = 0; y + C <= H; y += C) for (let x = 0; x + C <= W; x += C) {
    let r = 0, g = 0, b = 0, n = 0;
    for (let j = 0; j < C; j++) for (let i = 0; i < C; i++) { const c = F.color[(y + j) * W + x + i]; if ((c >>> 24) > 120) { r += c & 255; g += (c >>> 8) & 255; b += (c >>> 16) & 255; n++; } }
    if (n > C * C * .3) cells.push([(x + C / 2 - ox) / C, (oy - y - C / 2) / C, r / n, g / n, b / n, n / (C * C)]); }
  fr.push(cells); fx.update(1 / fps); }
// k-means on colour, so each facet keeps one material
const all = fr.flat(), pick = all.filter((_, i) => i % Math.ceil(all.length / 6000) === 0); pick.sort((a, b) => a[2] + a[3] + a[4] - b[2] - b[3] - b[4]);
let P = Array.from({ length: +nc }, (_, i) => pick[Math.floor((i + .5) / +nc * pick.length)].slice(2, 5)); const near = c => { let m = 1e9, k = 0; P.forEach((p, i) => { const d = (p[0] - c[2]) ** 2 + (p[1] - c[3]) ** 2 + (p[2] - c[4]) ** 2; if (d < m) { m = d; k = i; } }); return k; };
for (let it = 0; it < 12; it++) { const S = P.map(() => [0, 0, 0, 0]); for (const c of pick) { const k = near(c); S[k][0] += c[2]; S[k][1] += c[3]; S[k][2] += c[4]; S[k][3]++; } P = P.map((p, i) => S[i][3] ? S[i].slice(0, 3).map(v => v / S[i][3]) : p); }
process.stdout.write(JSON.stringify({ fps, palette: P.map(p => "#" + p.map(v => Math.round(v).toString(16).padStart(2, "0")).join("")), frames: fr.map(f => f.map(c => [c[0], c[1], near(c), +c[5].toFixed(2)])) }));
