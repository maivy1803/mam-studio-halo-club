// Khop dau ✦ phu co dinh bang mat cat ngang mep: trung binh (theo nhieu diem mep x nhieu frame) cua nen phuc hoi
// tai khoang cach d doc phap tuyen phai phang (khong bac, khong vien) va do dao dong ben trong = ben ngoai.
// Dung: node khop_mat_cat.js <video> <x0> <y0> <thu_muc_co_tham_so_dau.json>
const { readFrames } = require('./rawio');
const fs = require('fs');
const [vid, x0s, y0s, dir] = process.argv.slice(2);
const X0 = +x0s, Y0 = +y0s, WS = 160, WN = WS * WS;
let q = JSON.parse(fs.readFileSync(dir + '/tham_so_dau.json', 'utf8'));
q.a0 = 0.33; q.wc = 250; q.sig = 0.7;
const frames = [];
function starS(qq, x, y) { // do phu sao tai diem (x,y) lien tuc, xap xi bang khoang cach co dau + lam mo sig
  const u = (x - qq.cx) / qq.r, v = (y - qq.cy) / qq.r; const au = Math.abs(u) + 1e-6, av = Math.abs(v) + 1e-6;
  const f = Math.pow(au, qq.p) + Math.pow(av, qq.p); const gx = qq.p * Math.pow(au, qq.p - 1) / qq.r, gy = qq.p * Math.pow(av, qq.p - 1) / qq.r;
  const sd = (f - 1) / Math.hypot(gx, gy); // >0 ngoai
  const s = Math.max(0.35, qq.sig); return 1 / (1 + Math.exp(sd / (0.6 * s))); }
function samples(qq) { const pts = [];
  for (let k = 0; k < 400; k++) { const t = 2 * Math.PI * k / 400, c = Math.cos(t), s = Math.sin(t);
    const rho = 1 / Math.pow(Math.pow(Math.abs(c), qq.p) + Math.pow(Math.abs(s), qq.p), 1 / qq.p); const px = qq.cx + qq.r * rho * c, py = qq.cy + qq.r * rho * s;
    const u = (px - qq.cx) / qq.r, v = (py - qq.cy) / qq.r; if (Math.abs(u) < 0.06 || Math.abs(v) < 0.06) continue; // bo gan dinh nhon
    let gx = Math.sign(u) * Math.pow(Math.abs(u), qq.p - 1), gy = Math.sign(v) * Math.pow(Math.abs(v), qq.p - 1); const gn = Math.hypot(gx, gy); gx /= gn; gy /= gn;
    pts.push([px, py, gx, gy]); }
  return pts; }
const DS = [-8, -6, -5, -4, -3, -2, -1, 0, 1, 2, 3, 4, 5, 6, 8];
function bil(L, x, y) { const x0 = Math.floor(x), y0 = Math.floor(y), fx = x - x0, fy = y - y0; if (x0 < 0 || y0 < 0 || x0 >= WS - 1 || y0 >= WS - 1) return NaN;
  return (L[y0 * WS + x0] * (1 - fx) + L[y0 * WS + x0 + 1] * fx) * (1 - fy) + (L[(y0 + 1) * WS + x0] * (1 - fx) + L[(y0 + 1) * WS + x0 + 1] * fx) * fy; }
function cost(qq, report) {
  const pts = samples(qq); const m = DS.map(() => 0), s2 = DS.map(() => 0); let n = 0;
  // mean & do dao dong theo thoi gian tai tung (diem, d)
  const acc = pts.map(() => DS.map(() => [0, 0]));
  for (const L of frames) pts.forEach(([px, py, gx, gy], pi) => DS.forEach((d, di) => { const x = px + gx * d, y = py + gy * d; const o = bil(L, x, y); const a = qq.a0 * starS(qq, x, y); const r = (o - a * qq.wc) / (1 - a); acc[pi][di][0] += r; acc[pi][di][1] += r * r; }));
  const nf = frames.length; const prof = DS.map(() => 0), sdp = DS.map(() => 0);
  acc.forEach((row) => { const far = (row[0][0] + row[DS.length - 1][0]) / (2 * nf); row.forEach(([s, ss], di) => { const mu = s / nf; prof[di] += mu - far; sdp[di] += Math.sqrt(Math.max(0, ss / nf - mu * mu)); }); });
  const np = acc.length; for (let i = 0; i < DS.length; i++) { prof[i] /= np; sdp[i] /= np; }
  const sdFar = (sdp[0] + sdp[DS.length - 1]) / 2; // so sanh do dao dong ben trong (d<0) voi ngoai (d>0) cung khoang cach
  let c = 0; for (let i = 0; i < DS.length; i++) c += prof[i] * prof[i]; let cs = 0; for (let i = 0; i < DS.length; i++) { const j = DS.length - 1 - i; cs += (sdp[i] - sdp[j]) ** 2; }
  if (report) console.log('  mat cat (lech sang theo d):', DS.map((d, i) => d + ':' + prof[i].toFixed(1)).join(' '), '| dao dong trong/ngoai', sdp[2].toFixed(1), sdp[DS.length - 3].toFixed(1));
  return c + 2 * cs; }
(async () => {
  await readFrames(vid, WS, WS, `crop=${WS}:${WS}:${X0}:${Y0}`, (b, i) => { if (i >= 8 && i % 2 === 0) { const L = new Float32Array(WN); for (let p = 0; p < WN; p++) L[p] = 0.299 * b[p * 3] + 0.587 * b[p * 3 + 1] + 0.114 * b[p * 3 + 2]; frames.push(L); } });
  console.log(dir.split('/').pop(), 'ban dau', JSON.stringify(q)); cost(q, true);
  const st = { a0: 0.04, wc: 6, r: 1, sig: 0.3, cx: 0.5, cy: 0.5, p: 0.03 }; let C = cost(q);
  const lim = { a0: [0.1, 0.8], wc: [200, 255], sig: [0.2, 2.5], p: [0.45, 0.85] };
  for (let it = 0; it < 80; it++) { let imp = false;
    for (const k of Object.keys(st)) for (const d of [1, -1]) { const t = { ...q, [k]: q[k] + d * st[k] }; if (lim[k] && (t[k] < lim[k][0] || t[k] > lim[k][1])) continue; const Ct = cost(t); if (Ct < C) { C = Ct; q = t; imp = true; } }
    if (!imp) { for (const k in st) st[k] /= 2; if (st.a0 < 0.004) break; } }
  console.log(dir.split('/').pop(), 'ket qua', JSON.stringify(q), 'chi phi', C.toFixed(2)); cost(q, true);
  fs.writeFileSync(dir + '/tham_so_dau.json', JSON.stringify(q));
})();
