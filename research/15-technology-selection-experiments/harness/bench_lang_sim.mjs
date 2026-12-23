import { performance } from "node:perf_hooks";

const rooms = parseInt(process.argv[2] ?? "300", 10);
const actorsPerRoom = parseInt(process.argv[3] ?? "10", 10);
const ticks = parseInt(process.argv[4] ?? "200", 10);
const crowdActors = parseInt(process.argv[5] ?? "1000", 10);
const seed = BigInt(process.argv[6] ?? "20261223");

const MASK64 = (1n << 64n) - 1n;
let rng = seed;
function lcgNext() {
  rng = (rng * 6364136223846793005n + 1442695040888963407n) & MASK64;
  return rng;
}

function fnv1aMix(h, v) {
  let uv = BigInt.asUintN(64, v);
  for (let i = 0; i < 8; i++) {
    h ^= (uv >> BigInt(i * 8)) & 0xffn;
    h = (h * 1099511628211n) & MASK64;
  }
  return h;
}

const totalActors = rooms * actorsPerRoom;
const xs = new Float64Array(totalActors);
const ys = new Float64Array(totalActors);
const vxs = new Float64Array(totalActors);
const vys = new Float64Array(totalActors);

for (let i = 0; i < totalActors; i++) {
  xs[i] = Number((lcgNext() >> 32n) % 10000n) / 10.0;
  ys[i] = Number((lcgNext() >> 32n) % 10000n) / 10.0;
  vxs[i] = Number(BigInt.asIntN(64, (lcgNext() >> 32n) % 200n) - 100n) / 10.0;
  vys[i] = Number(BigInt.asIntN(64, (lcgNext() >> 32n) % 200n) - 100n) / 10.0;
}

const tickMs = new Float64Array(ticks);
const cpuStart = process.cpuUsage();
const wallStart = performance.now();
let aoiPacketsTotal = 0;

for (let t = 0; t < ticks; t++) {
  const t0 = performance.now();
  const grid = new Map();
  for (let i = 0; i < totalActors; i++) {
    let x = xs[i] + vxs[i] * 0.05;
    let y = ys[i] + vys[i] * 0.05;
    if (x < 0.0) { x = -x; vxs[i] = -vxs[i]; }
    if (x >= 1000.0) { x = 1999.9 - x; vxs[i] = -vxs[i]; }
    if (y < 0.0) { y = -y; vys[i] = -vys[i]; }
    if (y >= 1000.0) { y = 1999.9 - y; vys[i] = -vys[i]; }
    xs[i] = x;
    ys[i] = y;
    const room = Math.floor(i / actorsPerRoom);
    const cx = Math.floor(x / 20);
    const cy = Math.floor(y / 20);
    const key = room * 2500 + cy * 50 + cx;
    let cell = grid.get(key);
    if (!cell) {
      cell = [];
      grid.set(key, cell);
    }
    cell.push(i);
  }
  for (let i = 0; i < totalActors; i++) {
    const room = Math.floor(i / actorsPerRoom);
    const cx = Math.floor(xs[i] / 20);
    const cy = Math.floor(ys[i] / 20);
    for (let dy = -1; dy <= 1; dy++) {
      const ny = cy + dy;
      if (ny < 0 || ny >= 50) continue;
      for (let dx = -1; dx <= 1; dx++) {
        const nx = cx + dx;
        if (nx < 0 || nx >= 50) continue;
        const cell = grid.get(room * 2500 + ny * 50 + nx);
        if (cell) aoiPacketsTotal += cell.length;
      }
    }
  }
  tickMs[t] = performance.now() - t0;
}

const wallMs = performance.now() - wallStart;
const cpuUsed = process.cpuUsage(cpuStart);
const cpuMs = (cpuUsed.user + cpuUsed.system) / 1000.0;

let worldHash = 14695981039346656037n;
for (let i = 0; i < totalActors; i++) {
  const qx = BigInt(Math.trunc(xs[i] * 1000.0));
  const qy = BigInt(Math.trunc(ys[i] * 1000.0));
  worldHash = fnv1aMix(worldHash, qx);
  worldHash = fnv1aMix(worldHash, qy);
}

// Crowd 1000-actor check
const cxs = new Float64Array(crowdActors);
const cys = new Float64Array(crowdActors);
const cvxs = new Float64Array(crowdActors);
const cvys = new Float64Array(crowdActors);
rng = seed ^ 0x9E3779B97F4A7C15n;
for (let i = 0; i < crowdActors; i++) {
  cxs[i] = Number((lcgNext() >> 32n) % 10000n) / 10.0;
  cys[i] = Number((lcgNext() >> 32n) % 10000n) / 10.0;
  cvxs[i] = Number(BigInt.asIntN(64, (lcgNext() >> 32n) % 200n) - 100n) / 10.0;
  cvys[i] = Number(BigInt.asIntN(64, (lcgNext() >> 32n) % 200n) - 100n) / 10.0;
}
let aoiCrowdMsgs = 0;
const c0 = performance.now();
for (let t = 0; t < 20; t++) {
  const cgrid = new Array(2500);
  for (let i = 0; i < crowdActors; i++) {
    let x = cxs[i] + cvxs[i] * 0.05;
    let y = cys[i] + cvys[i] * 0.05;
    if (x < 0.0) { x = -x; cvxs[i] = -cvxs[i]; }
    if (x >= 1000.0) { x = 1999.9 - x; cvxs[i] = -cvxs[i]; }
    if (y < 0.0) { y = -y; cvys[i] = -cvys[i]; }
    if (y >= 1000.0) { y = 1999.9 - y; cvys[i] = -cvys[i]; }
    cxs[i] = x;
    cys[i] = y;
    const key = Math.floor(y / 20) * 50 + Math.floor(x / 20);
    if (!cgrid[key]) cgrid[key] = [i];
    else cgrid[key].push(i);
  }
  for (let i = 0; i < crowdActors; i++) {
    const cx = Math.floor(cxs[i] / 20);
    const cy = Math.floor(cys[i] / 20);
    for (let dy = -1; dy <= 1; dy++) {
      const ny = cy + dy;
      if (ny < 0 || ny >= 50) continue;
      for (let dx = -1; dx <= 1; dx++) {
        const nx = cx + dx;
        if (nx < 0 || nx >= 50) continue;
        const cell = cgrid[ny * 50 + nx];
        if (cell) aoiCrowdMsgs += cell.length;
      }
    }
  }
}
const crowdMs = performance.now() - c0;

const sorted = Array.from(tickMs).sort((a, b) => a - b);
const rssMb = (process.resourceUsage ? process.resourceUsage().maxRSS / 1024.0 : process.memoryUsage().rss / (1024 * 1024));
console.log(JSON.stringify({
  lang: "nodejs_v26_v8_jit",
  rooms,
  actors_per_room: actorsPerRoom,
  ticks,
  wall_ms: Number(wallMs.toFixed(4)),
  cpu_ms: Number(cpuMs.toFixed(4)),
  tick_p50_ms: Number(sorted[Math.floor(ticks * 0.5)].toFixed(4)),
  tick_p95_ms: Number(sorted[Math.floor(ticks * 0.95)].toFixed(4)),
  tick_p99_ms: Number(sorted[Math.floor(ticks * 0.99)].toFixed(4)),
  tick_max_ms: Number(sorted[sorted.length - 1].toFixed(4)),
  peak_rss_mb: Number(rssMb.toFixed(3)),
  aoi_packets_total: aoiPacketsTotal,
  naive_crowd_bytes_tick: crowdActors * (crowdActors - 1) * 12,
  aoi_crowd_bytes_tick: Math.floor(aoiCrowdMsgs / 20) * 12,
  crowd_20ticks_ms: Number(crowdMs.toFixed(4)),
  world_hash: worldHash.toString(16).padStart(16, "0"),
}));
