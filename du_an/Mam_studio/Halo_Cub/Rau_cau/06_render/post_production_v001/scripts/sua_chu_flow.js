// Sua 8 lop chu: bo vien lan mau cua chu ben canh, bo hat vun (giu thanh phan chinh),
// va cho chu doi xung (O, U, H, A) thi lap cho khuyet o vung cham chu khac bang nua doi dien lat guong.
// Dung: node sua_chu_flow.js <thu_muc_chu>
const { readImage, writeImage } = require('./rawio');
const fs = require('fs');
const [dir] = process.argv.slice(2);
const meta = JSON.parse(fs.readFileSync(`${dir}/chu_meta.json`, 'utf8'));
const { W, H } = meta, N = W * H;
const NAMES = ['H', 'A', 'L1', 'O', 'C', 'L2', 'U', 'B'];
const CLS = [0, 1, 2, 3, 4, 0, 1, 2];
const SYM = new Set(['O', 'U']);
function hsv(r, g, b) { const mx = Math.max(r, g, b), mn = Math.min(r, g, b), d = mx - mn; let h = 0;
  if (d > 0) { if (mx === r) h = ((g - b) / d) % 6; else if (mx === g) h = (b - r) / d + 2; else h = (r - g) / d + 4; h *= 60; if (h < 0) h += 360; } return [h, d, mx]; }
function cls(r, g, b) { const [h, d, mx] = hsv(r, g, b); if (d < 26 || mx < 110) return -1;
  if (h >= 300 || h < 15) return 0; if (h >= 30 && h < 70) return 1; if (h >= 90 && h < 170) return 2; if (h >= 250 && h < 300) return 3; if (h >= 185 && h < 250) return 4; return -1; }
function dist(maskFn) { const d = new Float32Array(N).fill(1e9); for (let i = 0; i < N; i++) if (maskFn(i)) d[i] = 0;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const i = y * W + x; let v = d[i]; if (x > 0) v = Math.min(v, d[i - 1] + 1); if (y > 0) v = Math.min(v, d[i - W] + 1); if (x > 0 && y > 0) v = Math.min(v, d[i - W - 1] + 1.414); if (x < W - 1 && y > 0) v = Math.min(v, d[i - W + 1] + 1.414); d[i] = v; }
  for (let y = H - 1; y >= 0; y--) for (let x = W - 1; x >= 0; x--) { const i = y * W + x; let v = d[i]; if (x < W - 1) v = Math.min(v, d[i + 1] + 1); if (y < H - 1) v = Math.min(v, d[i + W] + 1); if (x < W - 1 && y < H - 1) v = Math.min(v, d[i + W + 1] + 1.414); if (x > 0 && y < H - 1) v = Math.min(v, d[i + W - 1] + 1.414); d[i] = v; }
  return d; }
function pp(vals, wts, w, h, ch) {
  if (w <= 2 || h <= 2) return vals; const w2 = Math.ceil(w / 2), h2 = Math.ceil(h / 2), v2 = new Float32Array(w2 * h2 * ch), t2 = new Float32Array(w2 * h2);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const j = y * w + x, k = (y >> 1) * w2 + (x >> 1), t = wts[j]; if (t > 0) { t2[k] += t; for (let c = 0; c < ch; c++) v2[k * ch + c] += vals[j * ch + c] * t; } }
  for (let k = 0; k < w2 * h2; k++) if (t2[k] > 0) { for (let c = 0; c < ch; c++) v2[k * ch + c] /= t2[k]; t2[k] = Math.min(1, t2[k]); }
  const low = pp(v2, t2, w2, h2, ch), o = new Float32Array(w * h * ch);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const j = y * w + x, t = Math.min(1, wts[j]); const fx = Math.min(w2 - 1, Math.max(0, (x - 0.5) / 2)), fy = Math.min(h2 - 1, Math.max(0, (y - 0.5) / 2));
    const x0 = fx | 0, y0 = fy | 0, x1 = Math.min(w2 - 1, x0 + 1), y1 = Math.min(h2 - 1, y0 + 1), ax = fx - x0, ay = fy - y0;
    for (let c = 0; c < ch; c++) { const Lv = (low[(y0 * w2 + x0) * ch + c] * (1 - ax) + low[(y0 * w2 + x1) * ch + c] * ax) * (1 - ay) + (low[(y1 * w2 + x0) * ch + c] * (1 - ax) + low[(y1 * w2 + x1) * ch + c] * ax) * ay; o[j * ch + c] = t * vals[j * ch + c] + (1 - t) * Lv; } }
  return o; }
const layers = NAMES.map((n, i) => readImage(`${dir}/chu_${i}_${n}.png`, W, H, 'rgba'));
const coreOf = layers.map((L) => (i) => L[i * 4 + 3] > 200);
for (let li = 0; li < 8; li++) {
  const L = layers[li];
  // 1) bo pixel mang mau cua chu khac
  let rm = 0;
  // chi xoa mau cua chu ke ben, trong 12 px quanh loi chu do
  const nb = [li - 1, li + 1].filter((k) => k >= 0 && k < 8);
  const dNb = nb.map((k) => ({ c: CLS[k], d: dist((i) => layers[k][i * 4 + 3] > 200) }));
  for (let i = 0; i < N; i++) { if (!L[i * 4 + 3]) continue; const c = cls(L[i * 4], L[i * 4 + 1], L[i * 4 + 2]); const [hh, dd] = hsv(L[i * 4], L[i * 4 + 1], L[i * 4 + 2]); const brown = (hh >= 10 && hh < 32 && dd > 30) || (0.299 * L[i * 4] + 0.587 * L[i * 4 + 1] + 0.114 * L[i * 4 + 2]) < 135; const nbHit = c >= 0 && c !== CLS[li] && dNb.some((o) => o.c === c && o.d[i] < 12); if (nbHit || brown) { L[i * 4 + 3] = 0; rm++; } }
  // 2) giu thanh phan lien thong lon nhat (alpha > 25)
  const lab = new Int32Array(N).fill(-1); let best = -1, bestN = 0, id = 0;
  for (let i = 0; i < N; i++) { if (L[i * 4 + 3] <= 25 || lab[i] >= 0) continue; const st = [i]; lab[i] = id; let n = 0;
    while (st.length) { const q = st.pop(); n++; const x = q % W, y = (q / W) | 0; for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [-1, -1], [1, -1], [-1, 1]]) { const X = x + dx, Y = y + dy; if (X < 0 || Y < 0 || X >= W || Y >= H) continue; const j = Y * W + X; if (lab[j] < 0 && L[j * 4 + 3] > 25) { lab[j] = id; st.push(j); } } }
    if (n > bestN) { bestN = n; best = id; } id++; }
  const dMain = dist((i) => lab[i] === best);
  let sp = 0; for (let i = 0; i < N; i++) if (L[i * 4 + 3] && dMain[i] > 1.5) { L[i * 4 + 3] = 0; sp++; }
  // 3) lat guong lap cho khuyet (chi chu doi xung, chi trong vung sat chu khac)
  let filled = 0, axis = null;
  if (SYM.has(NAMES[li])) {
    const m = meta.letters[li]; let bestIoU = -1;
    for (let ax2 = 2 * (m.x0 + m.x1) / 2 - 24; ax2 <= 2 * (m.x0 + m.x1) / 2 + 24; ax2++) { // truc = ax2/2
      let inter = 0, uni = 0;
      for (let y = m.y0; y <= m.y1; y++) for (let x = m.x0; x <= m.x1; x++) { const xm = ax2 - x; if (xm < 0 || xm >= W) continue; const a = L[(y * W + x) * 4 + 3] > 128, b = L[(y * W + xm) * 4 + 3] > 128; if (a && b) inter++; if (a || b) uni++; }
      const iou = inter / Math.max(1, uni); if (iou > bestIoU) { bestIoU = iou; axis = ax2; } }
    const others = dist((i) => { for (let k = 0; k < 8; k++) if (k !== li && layers[k][i * 4 + 3] > 200) return true; return false; });
    const src = Buffer.from(L);
    for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const i = y * W + x; if (others[i] > 16) continue; const xm = axis - x; if (xm < 0 || xm >= W) continue; const j = y * W + xm;
      const am = src[j * 4 + 3], a = src[i * 4 + 3]; if (am > a + 10) { const t = (am - a) / 255; for (let c = 0; c < 3; c++) L[i * 4 + c] = Math.round(src[i * 4 + c] * (a / 255) + src[j * 4 + c] * (1 - a / 255) ); L[i * 4 + 3] = am; filled++; } }
    { const a0 = new Float32Array(N); for (let i = 0; i < N; i++) a0[i] = L[i * 4 + 3];
      for (let y = 1; y < H - 1; y++) for (let x = 1; x < W - 1; x++) { const i = y * W + x; if (others[i] > 16) continue; let s2 = 0; for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) s2 += a0[i + dy * W + dx]; L[i * 4 + 3] = Math.round(s2 / 9); } }
    if (NAMES[li] === 'O') { // nua phai cua O con nguyen (khong cham chu nao) -> thay ca nua trai bang nua phai lat guong, hoa tron 6 px quanh truc
      const src2 = Buffer.from(L); const ax = axis / 2;
      for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { if (x > ax + 3) continue; const xm = axis - x; if (xm < 0 || xm >= W) continue; const i = y * W + x, j = y * W + xm;
        const t = Math.max(0, Math.min(1, (ax + 3 - x) / 6)); for (let c = 0; c < 4; c++) L[i * 4 + c] = Math.round(src2[i * 4 + c] * (1 - t) + src2[j * 4 + c] * t); } }
    if (NAMES[li] === 'O') { // ket day O theo nua tren lat doc (bo "vay" bong/long Bo duoi day)
      let y0 = H, y1 = 0; for (let i = 0; i < N; i++) if (L[i * 4 + 3] > 200) { const y = (i / W) | 0; if (y < y0) y0 = y; if (y > y1) y1 = y; }
      const src3 = Buffer.from(L); const cy2 = y0 + y1; let cut = 0;
      for (let y = Math.ceil(cy2 / 2); y < H; y++) { const ym = cy2 - y; for (let x = 0; x < W; x++) { const i = y * W + x; const am = ym >= 0 ? src3[(ym * W + x) * 4 + 3] : 0;
        if (src3[i * 4 + 3] > am) { L[i * 4 + 3] = am; cut++; } } }
      console.log('O ket day theo nua tren: truc y', cy2 / 2, 'bo', cut, 'px'); }
    console.log(NAMES[li], 'truc', axis / 2, 'IoU', bestIoU.toFixed(3));
  }
  { // bo cham le (it hon 3/8 lang gieng co alpha), roi lam mem mep 3x3
    for (let pass = 0; pass < 2; pass++) { const a0 = new Uint8Array(N); for (let i = 0; i < N; i++) a0[i] = L[i * 4 + 3];
      for (let y = 1; y < H - 1; y++) for (let x = 1; x < W - 1; x++) { const i = y * W + x; if (!a0[i]) continue; let n = 0; for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) if ((dx || dy) && a0[i + dy * W + dx] > 20) n++; if (n < 3) L[i * 4 + 3] = 0; } }
    const a1 = new Float32Array(N); for (let i = 0; i < N; i++) a1[i] = L[i * 4 + 3];
    for (let y = 1; y < H - 1; y++) for (let x = 1; x < W - 1; x++) { const i = y * W + x; let mn = 255, mx = 0, s2 = 0; for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) { const v = a1[i + dy * W + dx]; s2 += v; if (v < mn) mn = v; if (v > mx) mx = v; }
      if (mx - mn > 60) L[i * 4 + 3] = Math.round(s2 / 9); }
  }
  { // vien chu: mau ve dung mau chu (bo cham xam do bong goc), alpha lam mem gauss 3x3
    const coreW = new Float32Array(N), cv = new Float32Array(N * 3); const dE = dist((i) => L[i * 4 + 3] < 240);
    for (let i = 0; i < N; i++) if (dE[i] > 3) { coreW[i] = 1; cv[i * 3] = L[i * 4]; cv[i * 3 + 1] = L[i * 4 + 1]; cv[i * 3 + 2] = L[i * 4 + 2]; }
    const Fc = pp(cv, coreW, W, H, 3);
    const lumv = (r, g, b) => 0.299 * r + 0.587 * g + 0.114 * b;
    for (let i = 0; i < N; i++) { const al = L[i * 4 + 3]; if (!al || dE[i] > 3) continue; const f = [Fc[i * 3], Fc[i * 3 + 1], Fc[i * 3 + 2]];
      const lr = Math.max(0.93, Math.min(1.04, lumv(L[i * 4], L[i * 4 + 1], L[i * 4 + 2]) / Math.max(1, lumv(...f))));
      for (let c = 0; c < 3; c++) L[i * 4 + c] = Math.max(0, Math.min(255, Math.round(f[c] * lr))); }
    const a2 = new Float32Array(N); for (let i = 0; i < N; i++) a2[i] = L[i * 4 + 3];
    const K = [1, 2, 1, 2, 4, 2, 1, 2, 1];
    for (let y = 1; y < H - 1; y++) for (let x = 1; x < W - 1; x++) { const i = y * W + x; if (dE[i] > 2.5) continue; let s3 = 0, k3 = 0;
      for (let dy = -1; dy <= 1; dy++) for (let dx = -1; dx <= 1; dx++) { s3 += a2[i + dy * W + dx] * K[k3++]; } L[i * 4 + 3] = Math.round(s3 / 16); }
    // pixel moi co alpha do lam mem: mau = mau chu
    for (let i = 0; i < N; i++) if (L[i * 4 + 3] && a2[i] === 0) { L[i * 4] = Math.round(Fc[i * 3]); L[i * 4 + 1] = Math.round(Fc[i * 3 + 1]); L[i * 4 + 2] = Math.round(Fc[i * 3 + 2]); }
  }
  console.log(NAMES[li], 'bo lan mau', rm, '| bo vun', sp, '| lap guong', filled);
  writeImage(L, W, H, `${dir}/sua_${li}_${NAMES[li]}.png`, 'rgba');
}
