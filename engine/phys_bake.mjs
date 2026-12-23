// Rigid-body bake with Rapier, the engine inside react-three-rapier. stdin: spec, stdout: per-frame transforms.
import { createRequire } from "module"; import { pathToFileURL } from "url"; import fs from "fs"; import os from "os";
const kit = process.env.WS_KIT || os.homedir() + "/.warstory";
const R = (m => m.default ?? m)(await import(pathToFileURL(createRequire(kit + "/node/x.js").resolve("@dimforge/rapier3d-compat")).href));
await R.init();
const s = JSON.parse(fs.readFileSync(0, "utf8")), w = new R.World({ x: 0, y: 0, z: s.gravity }), SUB = 4; w.timestep = 1 / s.fps / SUB;
if (s.ground !== null) w.createCollider(R.ColliderDesc.cuboid(500, 500, 1).setTranslation(0, 0, s.ground - 1).setFriction(.9).setRestitution(.1));
const bs = s.bodies.map(b => {
  const d = (b.fixed ? R.RigidBodyDesc.fixed() : R.RigidBodyDesc.dynamic()).setTranslation(...b.pos).setRotation({ w: b.rot[0], x: b.rot[1], y: b.rot[2], z: b.rot[3] }).setLinvel(...b.vel).setAngvel({ x: b.spin[0], y: b.spin[1], z: b.spin[2] }).setLinearDamping(b.drag).setCcdEnabled(true);
  const r = w.createRigidBody(d); if (b.hold > 0 && !b.fixed) r.setEnabled(false);
  w.createCollider((b.ball ? R.ColliderDesc.ball(b.half[0]) : R.ColliderDesc.cuboid(...b.half)).setDensity(b.density).setFriction(b.friction).setRestitution(b.bounce), r); return r; });
const out = [];
for (let f = 0; f < s.frames; f++) {
  out.push(bs.map(r => { const p = r.translation(), q = r.rotation(); return [p.x, p.y, p.z, q.w, q.x, q.y, q.z].map(x => +x.toFixed(4)); }));
  for (let k = 0; k < SUB; k++) {
    const t = (f + k / SUB) / s.fps, dt = 1 / s.fps / SUB;
    s.bodies.forEach((b, i) => { if (b.hold > 0 && !b.fixed && t >= b.hold && t - dt < b.hold) bs[i].setEnabled(true); });
    for (const b of s.blasts) if (t >= b.t && t - dt < b.t) bs.forEach((r, i) => {
      if (s.bodies[i].fixed) return; if (!r.isEnabled()) r.setEnabled(true);
      const p = r.translation(), d = [p.x - b.pos[0], p.y - b.pos[1], p.z - b.pos[2]], L = Math.hypot(...d) || 1e-3; if (L > b.radius) return;
      // set speeds directly: a body switched on this instant has no mass yet, so an impulse would do nothing
      const v = b.speed * (1 - L / b.radius), o = r.linvel(), h = Math.max(.3, ...s.bodies[i].half), k = v / h * .35, j = n => Math.sin(i * 12.9898 + n * 78.233);
      r.setLinvel({ x: o.x + d[0] / L * v, y: o.y + d[1] / L * v, z: o.z + (d[2] / L * .8 + .35) * v }, true);
      r.setAngvel({ x: (-d[1] / L + j(1) * .6) * k, y: (d[0] / L + j(2) * .6) * k, z: j(3) * k }, true); });
    w.step();
  }
}
process.stdout.write(JSON.stringify(out));
