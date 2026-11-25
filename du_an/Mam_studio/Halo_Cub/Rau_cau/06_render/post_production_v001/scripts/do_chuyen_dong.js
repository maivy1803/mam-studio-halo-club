// Do vung va co "dung yen" khong: trung binh |frame(t) - frame(t-1)| trong mat na vs vanh 12..30 px quanh mat na, tung shot.
// Dung: node do_chuyen_dong.js <video> <ke_hoach.json> [so_frame_toi_da]
const { readFrames } = require('./rawio');
const fs = require('fs');
const [vid, planFile] = process.argv.slice(2);
const WX = 1440, WY = 740, WW = 480, WH = 340, WN = WW * WH;
const plan = JSON.parse(fs.readFileSync(planFile, 'utf8'));
function dist(m) { const d = new Float32Array(WN).fill(1e9); for (let i = 0; i < WN; i++) if (m[i]) d[i] = 0;
  for (let y = 0; y < WH; y++) for (let x = 0; x < WW; x++) { const i = y * WW + x; let v = d[i]; if (x) v = Math.min(v, d[i - 1] + 1); if (y) v = Math.min(v, d[i - WW] + 1); d[i] = v; }
  for (let y = WH - 1; y >= 0; y--) for (let x = WW - 1; x >= 0; x--) { const i = y * WW + x; let v = d[i]; if (x < WW - 1) v = Math.min(v, d[i + 1] + 1); if (y < WH - 1) v = Math.min(v, d[i + WW] + 1); d[i] = v; } return d; }
for (const p of plan) { p.m = new Uint8Array(Buffer.from(p.mask, 'base64')); p.d = dist(p.m); p.acc = [0, 0, 0, 0]; }
let prev = null;
(async () => {
  await readFrames(vid, WW, WH, `crop=${WW}:${WH}:${WX}:${WY}`, (b, i) => {
    const s = plan.findIndex((p) => i > p.range[0] && i <= p.range[1]);
    if (s >= 0 && prev) { const p = plan[s];
      for (let j = 0; j < WN; j++) { const inM = p.m[j], inR = !inM && p.d[j] >= 12 && p.d[j] <= 30; if (!inM && !inR) continue;
        const q = j * 3; const dv = (Math.abs(b[q] - prev[q]) + Math.abs(b[q + 1] - prev[q + 1]) + Math.abs(b[q + 2] - prev[q + 2])) / 3;
        if (inM) { p.acc[0] += dv; p.acc[1]++; } else { p.acc[2] += dv; p.acc[3]++; } } }
    prev = Buffer.from(b);
  });
  console.log('shot  trong_vung_va  vanh_quanh  ti_le');
  for (const p of plan) { const a = p.acc[0] / Math.max(1, p.acc[1]), r = p.acc[2] / Math.max(1, p.acc[3]); console.log(p.shot.padEnd(5), a.toFixed(2).padStart(8), r.toFixed(2).padStart(12), (a / Math.max(0.01, r)).toFixed(2).padStart(8)); }
})();
