// Tach nen xanh duong cua logo Halo Club -> RGBA (mau da khu nhiem xanh) + lop bong do nen xanh toi di.
// Dung: node tach_nen_logo.js <logo.jpg> <thu_muc_ra>
const { readImage, writeImage } = require('./rawio');
const fs = require('fs');
const [inFile, outDir] = process.argv.slice(2);
const S = 1024, N = S * S;
const P = readImage(inFile, S, S, 'rgb24');
const px = (i) => [P[i * 3], P[i * 3 + 1], P[i * 3 + 2]];
const lum = (r, g, b) => 0.299 * r + 0.587 * g + 0.114 * b;

// 1) Nen xanh "chac chan": xanh bao hoa, khong phai mau pastel.
const bgLike = new Uint8Array(N);
for (let i = 0; i < N; i++) {
  const [r, g, b] = px(i);
  const mx = Math.max(r, g, b), mn = Math.min(r, g, b);
  if (b === mx && mx > 0 && (mx - mn) / mx > 0.5 && b - r > 40) bgLike[i] = 1;
}
// khoang cach toi pixel khong-nen gan nhat (chamfer) de lay mau nen o xa chu
function distTo(maskFn) {
  const d = new Float32Array(N).fill(1e9);
  for (let i = 0; i < N; i++) if (maskFn(i)) d[i] = 0;
  for (let y = 0; y < S; y++) for (let x = 0; x < S; x++) { const i = y * S + x; let v = d[i];
    if (x > 0) v = Math.min(v, d[i - 1] + 1); if (y > 0) v = Math.min(v, d[i - S] + 1);
    if (x > 0 && y > 0) v = Math.min(v, d[i - S - 1] + 1.414); if (x < S - 1 && y > 0) v = Math.min(v, d[i - S + 1] + 1.414); d[i] = v; }
  for (let y = S - 1; y >= 0; y--) for (let x = S - 1; x >= 0; x--) { const i = y * S + x; let v = d[i];
    if (x < S - 1) v = Math.min(v, d[i + 1] + 1); if (y < S - 1) v = Math.min(v, d[i + S] + 1);
    if (x < S - 1 && y < S - 1) v = Math.min(v, d[i + S + 1] + 1.414); if (x > 0 && y < S - 1) v = Math.min(v, d[i + S - 1] + 1.414); d[i] = v; }
  return d;
}
const dFg = distTo((i) => !bgLike[i]);

// 2) Tam nen (plate) muot: chi lay pixel nen cach chu > 45 px, noi suy pull-push vao vung chu.
function pullPush(vals, wts, size) {
  // vals: Float32Array(size*size*3), wts: Float32Array(size*size)
  if (size <= 4) return { vals, wts };
  const h = size >> 1;
  const v2 = new Float32Array(h * h * 3), w2 = new Float32Array(h * h);
  for (let y = 0; y < h; y++) for (let x = 0; x < h; x++) {
    let sw = 0, s0 = 0, s1 = 0, s2 = 0;
    for (let dy = 0; dy < 2; dy++) for (let dx = 0; dx < 2; dx++) { const j = (2 * y + dy) * size + 2 * x + dx; const w = wts[j]; sw += w; s0 += vals[j * 3] * w; s1 += vals[j * 3 + 1] * w; s2 += vals[j * 3 + 2] * w; }
    const k = y * h + x; w2[k] = Math.min(1, sw); if (sw > 0) { v2[k * 3] = s0 / sw; v2[k * 3 + 1] = s1 / sw; v2[k * 3 + 2] = s2 / sw; }
  }
  const low = pullPush(v2, w2, h);
  const out = new Float32Array(size * size * 3);
  for (let y = 0; y < size; y++) for (let x = 0; x < size; x++) {
    const j = y * size + x;
    // noi suy song tuyen tu tang thap
    const fx = Math.min(h - 1, Math.max(0, (x - 0.5) / 2)), fy = Math.min(h - 1, Math.max(0, (y - 0.5) / 2));
    const x0 = Math.floor(fx), y0 = Math.floor(fy), x1 = Math.min(h - 1, x0 + 1), y1 = Math.min(h - 1, y0 + 1), ax = fx - x0, ay = fy - y0;
    const w = wts[j];
    for (let c = 0; c < 3; c++) {
      const L = (low.vals[(y0 * h + x0) * 3 + c] * (1 - ax) + low.vals[(y0 * h + x1) * 3 + c] * ax) * (1 - ay) + (low.vals[(y1 * h + x0) * 3 + c] * (1 - ax) + low.vals[(y1 * h + x1) * 3 + c] * ax) * ay;
      out[j * 3 + c] = w * vals[j * 3 + c] + (1 - w) * L;
    }
  }
  return { vals: out, wts: new Float32Array(size * size).fill(1) };
}
function smoothPlate(vals, rad) { // box blur tach rieng truc
  const tmp = new Float32Array(N * 3), out = new Float32Array(N * 3);
  for (let y = 0; y < S; y++) for (let c = 0; c < 3; c++) { let acc = 0; for (let x = -rad; x <= rad; x++) acc += vals[(y * S + Math.min(S - 1, Math.max(0, x))) * 3 + c];
    for (let x = 0; x < S; x++) { tmp[(y * S + x) * 3 + c] = acc / (2 * rad + 1); acc += vals[(y * S + Math.min(S - 1, x + rad + 1)) * 3 + c] - vals[(y * S + Math.max(0, x - rad)) * 3 + c]; } }
  for (let x = 0; x < S; x++) for (let c = 0; c < 3; c++) { let acc = 0; for (let y = -rad; y <= rad; y++) acc += tmp[(Math.min(S - 1, Math.max(0, y)) * S + x) * 3 + c];
    for (let y = 0; y < S; y++) { out[(y * S + x) * 3 + c] = acc / (2 * rad + 1); acc += tmp[(Math.min(S - 1, y + rad + 1) * S + x) * 3 + c] - tmp[(Math.max(0, y - rad) * S + x) * 3 + c]; } }
  return out;
}
const bv = new Float32Array(N * 3), bw = new Float32Array(N);
for (let i = 0; i < N; i++) if (bgLike[i] && dFg[i] > 45) { bw[i] = 1; bv[i * 3] = P[i * 3]; bv[i * 3 + 1] = P[i * 3 + 1]; bv[i * 3 + 2] = P[i * 3 + 2]; }
const Bfar = smoothPlate(pullPush(bv, bw, S).vals, 6);
const nv = new Float32Array(N * 3), nw = new Float32Array(N);
for (let i = 0; i < N; i++) if (bgLike[i] && dFg[i] > 3) { nw[i] = 1; nv[i * 3] = P[i * 3]; nv[i * 3 + 1] = P[i * 3 + 1]; nv[i * 3 + 2] = P[i * 3 + 2]; }
let B = smoothPlate(pullPush(nv, nw, S).vals, 2);

// 3) Mau chu uoc luong F: pixel chac chan la chu (cach nen > 6 px), pull-push ra ngoai.
const dBg = distTo((i) => bgLike[i]);
const fv = new Float32Array(N * 3), fw = new Float32Array(N);
for (let i = 0; i < N; i++) if (!bgLike[i] && dBg[i] > 7) { fw[i] = 1; fv[i * 3] = P[i * 3]; fv[i * 3 + 1] = P[i * 3 + 1]; fv[i * 3 + 2] = P[i * 3 + 2]; }
const F = smoothPlate(pullPush(fv, fw, S).vals, 3);

// 4) Alpha theo hinh chieu (P-B) len (F-B). Loi chu (cach nen > 7 px) = 1.
const A = new Float32Array(N), C = new Float32Array(N * 3), SH = new Float32Array(N);
for (let i = 0; i < N; i++) {
  const p = px(i), b = [B[i * 3], B[i * 3 + 1], B[i * 3 + 2]], f = [F[i * 3], F[i * 3 + 1], F[i * 3 + 2]];
  const d = [p[0] - b[0], p[1] - b[1], p[2] - b[2]], e = [f[0] - b[0], f[1] - b[1], f[2] - b[2]];
  const ee = e[0] * e[0] + e[1] * e[1] + e[2] * e[2];
  let a = ee > 400 ? (d[0] * e[0] + d[1] * e[1] + d[2] * e[2]) / ee : 0;
  if (!bgLike[i] && dBg[i] > 7) a = 1;
  a = Math.max(0, Math.min(1, a));
  // nhieu nho quanh nen -> 0, gan 1 -> 1 (mem)
  a = Math.max(0, Math.min(1, (a - 0.06) / 0.86));
  A[i] = a;
  // mau khu nhiem xanh
  for (let c = 0; c < 3; c++) {
    const un = a > 0.02 ? b[c] + d[c] / a : f[c];
    const w = Math.min(1, Math.max(0, (a - 0.25) / 0.5)); // a thap -> dung mau F cho on dinh
    C[i * 3 + c] = Math.max(0, Math.min(255, w * un + (1 - w) * f[c]));
  }
  // bong: nen toi hon tam nen xa (chi lay o pixel nen thuan)
  if (bgLike[i]) {
    const lb = lum(Bfar[i * 3], Bfar[i * 3 + 1], Bfar[i * 3 + 2]), lp = lum(...p);
    let s = 1 - lp / lb; SH[i] = Math.max(0, (s - 0.03) / 0.97);
  }
}
// khu anh xanh o vien long: doi sac do ve mau chu F, giu do sang
for (let i = 0; i < N; i++) {
  if (A[i] <= 0 || bgLike[i]) continue;
  const wsp = Math.max(0, Math.min(1, 1 - dBg[i] / 12)) * 0.9;
  if (wsp <= 0) continue;
  const lc = lum(C[i * 3], C[i * 3 + 1], C[i * 3 + 2]), lf = Math.max(1, lum(F[i * 3], F[i * 3 + 1], F[i * 3 + 2]));
  for (let c = 0; c < 3; c++) { const t = Math.min(255, F[i * 3 + c] * lc / lf); C[i * 3 + c] = C[i * 3 + c] * (1 - wsp) + t * wsp; }
}
// bong mem: chap nhan chuan hoa (chi tu pixel nen), keo xuong duoi vien long, gioi han do dam
{
  const R = 6, sv = new Float32Array(N * 3), sw = new Float32Array(N);
  for (let i = 0; i < N; i++) if (bgLike[i]) { sv[i * 3] = SH[i]; sw[i] = 1; }
  const wv = new Float32Array(N * 3); for (let i = 0; i < N; i++) wv[i * 3] = sw[i];
  const num = smoothPlate(sv, R), den = smoothPlate(wv, R);
  for (let i = 0; i < N; i++) { const s = den[i * 3] > 0.01 ? num[i * 3] / den[i * 3] : 0; SH[i] = Math.min(0.30, 0.8 * s); }
}
// bo dau ✦ goc duoi phai cua file logo va moi thu ngoai cum chu: tim bbox chu tu loi chac chan
let x0 = S, x1 = 0, y0 = S, y1 = 0;
for (let y = 0; y < 870; y++) for (let x = 0; x < S; x++) { const i = y * S + x; if (!bgLike[i] && dBg[i] > 7) { if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; } }
console.log('bbox loi chu', x0, y0, x1, y1);
const pad = 40, cx0 = Math.max(0, x0 - pad), cy0 = Math.max(0, y0 - pad), cx1 = Math.min(S - 1, x1 + pad), cy1 = Math.min(S - 1, y1 + pad);
const cw = cx1 - cx0 + 1, ch = cy1 - cy0 + 1;
// vung bong mo dan ve 0 o mep khung cat
const out = Buffer.alloc(cw * ch * 4), shOut = Buffer.alloc(cw * ch * 4), prev = Buffer.alloc(cw * ch * 3);
let sMax = 0;
for (let y = 0; y < ch; y++) for (let x = 0; x < cw; x++) {
  const i = (y + cy0) * S + (x + cx0), o = y * cw + x;
  const edge = Math.min(x, y, cw - 1 - x, ch - 1 - y), fade = Math.min(1, edge / 25);
  const a = A[i] * (edge < 4 ? 0 : 1);
  out[o * 4] = C[i * 3]; out[o * 4 + 1] = C[i * 3 + 1]; out[o * 4 + 2] = C[i * 3 + 2]; out[o * 4 + 3] = Math.round(a * 255);
  const s = SH[i] * fade; if (s > sMax) sMax = s;
  shOut[o * 4] = shOut[o * 4 + 1] = shOut[o * 4 + 2] = 0; shOut[o * 4 + 3] = Math.round(Math.min(1, s) * 255);
  // xem truoc tren nen trang: bong + chu
  for (let c = 0; c < 3; c++) { const bgc = 255 * (1 - s); prev[o * 3 + c] = Math.round(a * C[i * 3 + c] + (1 - a) * bgc); }
}
console.log('khung cat', cx0, cy0, cw, ch, 'bong max', sMax.toFixed(3));
writeImage(out, cw, ch, outDir + '/logo_chu_rgba.png', 'rgba');
writeImage(shOut, cw, ch, outDir + '/logo_bong_rgba.png', 'rgba');
writeImage(prev, cw, ch, outDir + '/logo_xem_nen_trang.png');
const prev2 = Buffer.alloc(cw * ch * 3);
for (let o = 0; o < cw * ch; o++) { const a = out[o * 4 + 3] / 255; for (let c = 0; c < 3; c++) prev2[o * 3 + c] = Math.round(a * out[o * 4 + c] + (1 - a) * 255); }
writeImage(prev2, cw, ch, outDir + '/logo_xem_khong_bong.png');
// alpha xem
const am = Buffer.alloc(cw * ch * 3);
for (let o = 0; o < cw * ch; o++) am[o * 3] = am[o * 3 + 1] = am[o * 3 + 2] = out[o * 4 + 3];
writeImage(am, cw, ch, outDir + '/logo_alpha.png');
fs.writeFileSync(outDir + '/logo_khung.json', JSON.stringify({ cx0, cy0, cw, ch }));
