// Tach logo 1 hang "HALO CLUB" tu anh nhom 16:9 cua Flow (nen trang) thanh 8 lop chu rieng (RGBA, mau da go nen trang).
// Bo sung, chom long Bo, tai meo (khong phai mau pastel cua chu). Lam tron mep chu bi chu ben canh che.
// Dung: node tach_logo_flow.js <anh_flow.jpg> <thu_muc_ra>
const { readImage, writeImage } = require('./rawio');
const fs = require('fs');
const [inF, out] = process.argv.slice(2);
const IW = 1376, IH = 768, CX0 = 250, CY0 = 18, W = 880, H = 200, N = W * H;
const full = readImage(inF, IW, IH, 'rgb24');
const P = Buffer.alloc(N * 3);
for (let y = 0; y < H; y++) full.copy(P, y * W * 3, ((y + CY0) * IW + CX0) * 3, ((y + CY0) * IW + CX0 + W) * 3);
const px = (i) => [P[i * 3], P[i * 3 + 1], P[i * 3 + 2]];
const lum = (r, g, b) => 0.299 * r + 0.587 * g + 0.114 * b;
function hsv(r, g, b) { const mx = Math.max(r, g, b), mn = Math.min(r, g, b), d = mx - mn; let h = 0;
  if (d > 0) { if (mx === r) h = ((g - b) / d) % 6; else if (mx === g) h = (b - r) / d + 2; else h = (r - g) / d + 4; h *= 60; if (h < 0) h += 360; } return [h, d, mx]; }
// lop mau: 0 hong, 1 vang, 2 xanh la, 3 tim, 4 xanh duong
function cls(r, g, b) { const [h, d, mx] = hsv(r, g, b); if (d < 30 || mx < 120) return -1;
  if (h >= 300 || h < 15) return 0; if (h >= 30 && h < 70) return 1; if (h >= 90 && h < 170) return 2; if (h >= 250 && h < 300) return 3; if (h >= 185 && h < 250) return 4; return -1; }
const C = new Int8Array(N); for (let i = 0; i < N; i++) C[i] = cls(...px(i));
// thanh phan lien thong theo lop mau
const lab = new Int32Array(N).fill(-1); const comps = [];
for (let i = 0; i < N; i++) { if (C[i] < 0 || lab[i] >= 0) continue; const id = comps.length, st = [i]; lab[i] = id; let n = 0, x0 = W, x1 = 0, y0 = H, y1 = 0;
  while (st.length) { const q = st.pop(); n++; const x = q % W, y = (q / W) | 0; if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y;
    for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const X = x + dx, Y = y + dy; if (X < 0 || Y < 0 || X >= W || Y >= H) continue; const j = Y * W + X; if (lab[j] < 0 && C[j] === C[i]) { lab[j] = id; st.push(j); } } }
  comps.push({ id, c: C[i], n, x0, x1, y0, y1 }); }
// chu = thanh phan lon (>3000 px), day khong cham mep duoi vung cat (tai meo, sung keo xuong duoi)
const letters = comps.filter((k) => k.n > 3000 && k.y1 < H - 6).sort((a, b) => a.x0 - b.x0);
console.log('chu tim duoc:', letters.length, letters.map((k) => `${['hong', 'vang', 'la', 'tim', 'duong'][k.c]}@${k.x0}-${k.x1}`).join(' '));
if (letters.length !== 8) { console.log('CANH BAO: khong du 8 chu'); }
const NAMES = ['H', 'A', 'L1', 'O', 'C', 'L2', 'U', 'B'];
// nhan loi: pixel thuoc thanh phan chu
const L = new Int8Array(N).fill(-1);
letters.forEach((k, li) => { for (let i = 0; i < N; i++) if (lab[i] === k.id) L[i] = li; });
// lap lo nho trong loi tung chu (vet khau/bong) : pixel khong loi bi bao quanh boi cung 1 chu -> gan chu do (dong hinh thai 3 px)
function dist(maskFn) { const d = new Float32Array(N).fill(1e9); for (let i = 0; i < N; i++) if (maskFn(i)) d[i] = 0;
  for (let y = 0; y < H; y++) for (let x = 0; x < W; x++) { const i = y * W + x; let v = d[i]; if (x > 0) v = Math.min(v, d[i - 1] + 1); if (y > 0) v = Math.min(v, d[i - W] + 1); if (x > 0 && y > 0) v = Math.min(v, d[i - W - 1] + 1.414); if (x < W - 1 && y > 0) v = Math.min(v, d[i - W + 1] + 1.414); d[i] = v; }
  for (let y = H - 1; y >= 0; y--) for (let x = W - 1; x >= 0; x--) { const i = y * W + x; let v = d[i]; if (x < W - 1) v = Math.min(v, d[i + 1] + 1); if (y < H - 1) v = Math.min(v, d[i + W] + 1); if (x < W - 1 && y < H - 1) v = Math.min(v, d[i + W + 1] + 1.414); if (x > 0 && y < H - 1) v = Math.min(v, d[i + W - 1] + 1.414); d[i] = v; }
  return d; }
// mo rong nhan sang pixel lan can (vien long, duong khau) bang Dijkstra mau, gioi han 7 px ngoai loi va chi qua pixel "khong phai nen trang"
const isBgish = (i) => { const [r, g, b] = px(i); const [h, d, mx] = hsv(r, g, b); return mx > 228 && d < 14; };
const cost = new Float32Array(N).fill(Infinity), heap = [];
const push = (c, i) => { heap.push([c, i]); let k = heap.length - 1; while (k > 0) { const p = (k - 1) >> 1; if (heap[p][0] <= heap[k][0]) break; [heap[p], heap[k]] = [heap[k], heap[p]]; k = p; } };
const pop = () => { const t = heap[0], l = heap.pop(); if (heap.length) { heap[0] = l; let k = 0; for (;;) { const a = 2 * k + 1, b = a + 1; let m = k; if (a < heap.length && heap[a][0] < heap[m][0]) m = a; if (b < heap.length && heap[b][0] < heap[m][0]) m = b; if (m === k) break; [heap[m], heap[k]] = [heap[k], heap[m]]; k = m; } } return t; };
const lbl = Int8Array.from(L);
for (let i = 0; i < N; i++) if (L[i] >= 0) { cost[i] = 0; push(0, i); }
const dCore = dist((i) => L[i] >= 0);
while (heap.length) { const [c, i] = pop(); if (c > cost[i]) continue; const x = i % W, y = (i / W) | 0, ci = px(i);
  for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const X = x + dx, Y = y + dy; if (X < 0 || Y < 0 || X >= W || Y >= H) continue; const j = Y * W + X;
    if (dCore[j] > 7) continue; const cj = px(j);
    // khong lan vao sung/long (trung tinh toi hoac be xam) qua 2 px
    const [hj, dj, mj] = hsv(...cj); if (dCore[j] > 2 && dj < 22 && mj < 228) continue;
    const dd = Math.abs(ci[0] - cj[0]) + Math.abs(ci[1] - cj[1]) + Math.abs(ci[2] - cj[2]); const nc = c + 1 + 0.4 * Math.max(0, dd - 10);
    if (nc < cost[j]) { cost[j] = nc; lbl[j] = lbl[i]; push(nc, j); } } }
// tam nen B: pixel nen trang/bong xa chu > 9 px -> pull-push
function pullPush(vals, wts, w, h, ch) {
  if (w <= 2 || h <= 2) return vals; const w2 = Math.ceil(w / 2), h2 = Math.ceil(h / 2), v2 = new Float32Array(w2 * h2 * ch), t2 = new Float32Array(w2 * h2);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const j = y * w + x, k = (y >> 1) * w2 + (x >> 1), t = wts[j]; if (t > 0) { t2[k] += t; for (let c = 0; c < ch; c++) v2[k * ch + c] += vals[j * ch + c] * t; } }
  for (let k = 0; k < w2 * h2; k++) if (t2[k] > 0) { for (let c = 0; c < ch; c++) v2[k * ch + c] /= t2[k]; t2[k] = Math.min(1, t2[k]); }
  const low = pullPush(v2, t2, w2, h2, ch), o = new Float32Array(w * h * ch);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const j = y * w + x, t = Math.min(1, wts[j]); const fx = Math.min(w2 - 1, Math.max(0, (x - 0.5) / 2)), fy = Math.min(h2 - 1, Math.max(0, (y - 0.5) / 2));
    const x0 = fx | 0, y0 = fy | 0, x1 = Math.min(w2 - 1, x0 + 1), y1 = Math.min(h2 - 1, y0 + 1), ax = fx - x0, ay = fy - y0;
    for (let c = 0; c < ch; c++) { const Lv = (low[(y0 * w2 + x0) * ch + c] * (1 - ax) + low[(y0 * w2 + x1) * ch + c] * ax) * (1 - ay) + (low[(y1 * w2 + x0) * ch + c] * (1 - ax) + low[(y1 * w2 + x1) * ch + c] * ax) * ay; o[j * ch + c] = t * vals[j * ch + c] + (1 - t) * Lv; } }
  return o; }
const bv = new Float32Array(N * 3), bw = new Float32Array(N);
for (let i = 0; i < N; i++) if (lbl[i] < 0 && dCore[i] > 9 && isBgish(i)) { bw[i] = 1; const p = px(i); bv[i * 3] = p[0]; bv[i * 3 + 1] = p[1]; bv[i * 3 + 2] = p[2]; }
const B = pullPush(bv, bw, W, H, 3);
// moi chu: F = mau loi (cach mep > 4 px) keo ra ngoai; alpha = hinh chieu (P-B) len (F-B)
const meta = [];
for (let li = 0; li < letters.length; li++) {
  const dIn = dist((i) => L[i] !== li); // khoang cach toi ngoai loi cua chu
  const fv = new Float32Array(N * 3), fw = new Float32Array(N);
  for (let i = 0; i < N; i++) if (L[i] === li && dIn[i] > 4) { fw[i] = 1; const p = px(i); fv[i * 3] = p[0]; fv[i * 3 + 1] = p[1]; fv[i * 3 + 2] = p[2]; }
  const F = pullPush(fv, fw, W, H, 3);
  const o = Buffer.alloc(N * 4); let x0 = W, x1 = 0, y0 = H, y1 = 0;
  // vung cham chu khac: lam tron (phep mo R=8) de khi nhay khong lo vet cat
  const others = dist((i) => L[i] >= 0 && L[i] !== li);
  const mine = (i) => lbl[i] === li;
  const dOutM = dist((i) => !mine(i)); const R = 8; const er = new Uint8Array(N); for (let i = 0; i < N; i++) er[i] = dOutM[i] > R ? 1 : 0; const dEr = dist((i) => er[i] === 1);
  for (let i = 0; i < N; i++) {
    if (!mine(i)) continue; const p = px(i), b = [B[i * 3], B[i * 3 + 1], B[i * 3 + 2]], f = [F[i * 3], F[i * 3 + 1], F[i * 3 + 2]];
    const d = [p[0] - b[0], p[1] - b[1], p[2] - b[2]], e = [f[0] - b[0], f[1] - b[1], f[2] - b[2]]; const ee = e[0] * e[0] + e[1] * e[1] + e[2] * e[2];
    let a = L[i] === li ? 1 : (ee > 300 ? (d[0] * e[0] + d[1] * e[1] + d[2] * e[2]) / ee : 0); a = Math.max(0, Math.min(1, (a - 0.05) / 0.9));
    if (others[i] < 14) { const sd = dEr[i] - R; a = Math.min(a, Math.max(0, Math.min(1, 0.5 - sd / 2))); }
    if (a <= 0) continue;
    for (let c = 0; c < 3; c++) { const un = a > 0.02 ? b[c] + d[c] / a : f[c]; const w = Math.min(1, Math.max(0, (a - 0.3) / 0.5)); o[i * 4 + c] = Math.max(0, Math.min(255, Math.round(w * un + (1 - w) * f[c]))); }
    o[i * 4 + 3] = Math.round(a * 255);
    if (a > 0.5) { const x = i % W, y = (i / W) | 0; if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; }
  }
  writeImage(o, W, H, `${out}/chu_${li}_${NAMES[li]}.png`, 'rgba');
  meta.push({ i: li, name: NAMES[li], x0, x1, y0, y1 });
}
fs.writeFileSync(`${out}/chu_meta.json`, JSON.stringify({ W, H, CX0, CY0, letters: meta }));
console.log(JSON.stringify(meta));
