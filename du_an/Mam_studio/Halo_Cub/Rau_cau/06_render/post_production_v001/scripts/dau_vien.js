// Dau ✦ phu co dinh, mo hinh co vien mep:
//   alpha = a0*logistic(-sd/(0.6*sig)) + ar*exp(-(sd-cr)^2/(2*wr^2)),  sd = khoang cach co dau toi mep sao (>0 ngoai)
// sd tinh tren luoi sieu mau 4x bang chamfer (chinh xac ca o dinh nhon va tren truc).
// Khop a0, wc, sig, ar, cr, wr theo mat cat ngang mep (trung binh nhieu diem x nhieu frame), hinh hoc giu nguyen tu tham_so_dau.json.
// Dung: node dau_vien.js <video> <VW> <VH> <x0> <y0> <thu_muc> fit
//       node dau_vien.js <video> <VW> <VH> <x0> <y0> <thu_muc> apply <f1,f2|all> [out.mkv]
const { readFrames, writeImage } = require('./rawio');
const { spawn } = require('child_process');
const fs = require('fs');
const [vid, vws, vhs, x0s, y0s, dir, mode, arg, outVid] = process.argv.slice(2);
const VW = +vws, VH = +vhs, X0 = +x0s, Y0 = +y0s, WS = 160, WN = WS * WS;
const g = JSON.parse(fs.readFileSync(dir + '/tham_so_dau.json', 'utf8'));
// ban do sd
function sdMap(q) {
  const U = 4, M = WS * U, MN = M * M, inside = new Uint8Array(MN);
  for (let y = 0; y < M; y++) for (let x = 0; x < M; x++) { const u = Math.abs((x + 0.5) / U - 0.5 - q.cx) / q.r, v = Math.abs((y + 0.5) / U - 0.5 - q.cy) / q.r; inside[y * M + x] = Math.pow(u, q.p) + Math.pow(v, q.p) <= 1 ? 1 : 0; }
  const ch = (fn) => { const d = new Float32Array(MN).fill(1e9); for (let i = 0; i < MN; i++) if (fn(i)) d[i] = 0;
    for (let y = 0; y < M; y++) for (let x = 0; x < M; x++) { const i = y * M + x; let v = d[i]; if (x) v = Math.min(v, d[i - 1] + 1); if (y) v = Math.min(v, d[i - M] + 1); if (x && y) v = Math.min(v, d[i - M - 1] + 1.4142); if (x < M - 1 && y) v = Math.min(v, d[i - M + 1] + 1.4142); d[i] = v; }
    for (let y = M - 1; y >= 0; y--) for (let x = M - 1; x >= 0; x--) { const i = y * M + x; let v = d[i]; if (x < M - 1) v = Math.min(v, d[i + 1] + 1); if (y < M - 1) v = Math.min(v, d[i + M] + 1); if (x < M - 1 && y < M - 1) v = Math.min(v, d[i + M + 1] + 1.4142); if (x && y < M - 1) v = Math.min(v, d[i + M - 1] + 1.4142); d[i] = v; } return d; };
  const dIn = ch((i) => inside[i] === 1), dOut = ch((i) => inside[i] === 0);
  const sd = new Float32Array(WN);
  for (let y = 0; y < WS; y++) for (let x = 0; x < WS; x++) { const i = (y * U + 2) * M + x * U + 2; sd[y * WS + x] = (dIn[i] - dOut[i]) / U; } // >0 ngoai
  return sd;
}
const SD = sdMap(g);
const alphaOf = (q, sd) => { const s = Math.max(0.3, q.sig); return q.a0 / (1 + Math.exp(sd / (0.6 * s))) + q.ar * Math.exp(-((sd - q.cr) ** 2) / (2 * q.wr * q.wr)); };
(async () => {
  if (mode === 'fit') {
    const frames = []; await readFrames(vid, WS, WS, `crop=${WS}:${WS}:${X0}:${Y0}`, (b, i) => { if (i >= 8 && i % 2 === 0) { const L = new Float32Array(WN); for (let p = 0; p < WN; p++) L[p] = 0.299 * b[p * 3] + 0.587 * b[p * 3 + 1] + 0.114 * b[p * 3 + 2]; frames.push(L); } });
    // diem mau theo vanh |sd| <= 9, gom theo bin sd 0.5 px; bo vung dinh nhon (gan truc trong 5 px cua dinh)
    const bins = new Map();
    for (let y = 0; y < WS; y++) for (let x = 0; x < WS; x++) { const p = y * WS + x, sd = SD[p]; if (Math.abs(sd) > 9) continue;
      const u = Math.abs(x - g.cx) / g.r, v = Math.abs(y - g.cy) / g.r; if (u < 0.12 || v < 0.12) continue; const k = Math.round(sd * 2) / 2; if (!bins.has(k)) bins.set(k, []); bins.get(k).push(p); }
    const keys = [...bins.keys()].sort((a, b) => a - b);
    const nf = frames.length;
    // vi tri pixel bang nhau: chuoi nen trung binh moi bin = mean(rec), dao dong = mean_t |rec - mean_t rec|
    function prof(q) { const mu = [], sdv = []; for (const k of keys) { const ps = bins.get(k); let m = 0, v = 0; const a = alphaOf(q, k);
        for (const p of ps) { let s = 0, ss = 0; for (const L of frames) { const r = (L[p] - a * q.wc) / (1 - a); s += r; ss += r * r; } const mm = s / nf; m += mm; v += Math.sqrt(Math.max(0, ss / nf - mm * mm)); }
        mu.push(m / ps.length); sdv.push(v / ps.length); } return { mu, sdv }; }
    // muc tieu: mu va do dao dong theo sd phai lien tuc (khong buoc nhay): phat sai phan bac 2 + do lech trong/ngoai
    function cost(q) { const { mu, sdv } = prof(q); let c = 0; for (let i = 1; i < keys.length - 1; i++) { const d2 = mu[i - 1] - 2 * mu[i] + mu[i + 1]; c += d2 * d2; const e2 = sdv[i - 1] - 2 * sdv[i] + sdv[i + 1]; c += 0.5 * e2 * e2; }
      // muc trong (sd<-5) so voi ngoai (sd>5)
      let mi = 0, mo = 0, si = 0, so = 0, ni = 0, no = 0; keys.forEach((k, i) => { if (k <= -5) { mi += mu[i]; si += sdv[i]; ni++; } if (k >= 5) { mo += mu[i]; so += sdv[i]; no++; } });
      c += 0.3 * ((mi / ni - mo / no) ** 2) + 1.0 * ((si / ni - so / no) ** 2); return c; }
    let q = { ...g, a0: g.a0 || 0.33, wc: g.wc || 250, sig: Math.max(0.4, g.sig || 0.7), ar: 0.0, cr: 0, wr: 1 };
    let C = cost(q); const st = { a0: 0.03, wc: 5, sig: 0.25, ar: 0.04, cr: 0.5, wr: 0.3 }; const lim = { a0: [0.1, 0.8], wc: [200, 255], sig: [0.3, 3], ar: [-0.4, 0.6], cr: [-3, 3], wr: [0.4, 4] };
    for (let it = 0; it < 120; it++) { let imp = false;
      for (const k of Object.keys(st)) for (const d of [1, -1]) { const t = { ...q, [k]: q[k] + d * st[k] }; if (t[k] < lim[k][0] || t[k] > lim[k][1]) continue; const Ct = cost(t); if (Ct < C) { C = Ct; q = t; imp = true; } }
      if (!imp) { for (const k in st) st[k] /= 2; if (st.a0 < 0.002) break; } }
    const { mu } = prof(q);
    console.log(dir.split('/').pop(), 'khop vien:', JSON.stringify(q), 'chi phi', C.toFixed(2));
    console.log('  mat cat sau khop:', keys.filter((k, i) => i % 2 === 0).map((k) => k + ':' + mu[keys.indexOf(k)].toFixed(1)).join(' '));
    fs.writeFileSync(dir + '/tham_so_vien.json', JSON.stringify(q)); return;
  }
  const q = JSON.parse(fs.readFileSync(dir + '/tham_so_vien.json', 'utf8'));
  const AL = new Float32Array(WN); for (let p = 0; p < WN; p++) { const a = alphaOf(q, SD[p]); AL[p] = Math.abs(a) < 0.003 ? 0 : Math.min(0.95, a); }
  const BAND = +(process.env.BAND || 0);
  function pp(vals, wts, w, h) { if (w <= 2 || h <= 2) return vals; const w2 = Math.ceil(w / 2), h2 = Math.ceil(h / 2), v2 = new Float32Array(w2 * h2 * 3), t2 = new Float32Array(w2 * h2);
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const j = y * w + x, k = (y >> 1) * w2 + (x >> 1), t = wts[j]; if (t > 0) { t2[k] += t; for (let c = 0; c < 3; c++) v2[k * 3 + c] += vals[j * 3 + c] * t; } }
    for (let k = 0; k < w2 * h2; k++) if (t2[k] > 0) { for (let c = 0; c < 3; c++) v2[k * 3 + c] /= t2[k]; t2[k] = Math.min(1, t2[k]); }
    const low = pp(v2, t2, w2, h2), o = new Float32Array(w * h * 3);
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const j = y * w + x, t = Math.min(1, wts[j]); const fx = Math.min(w2 - 1, Math.max(0, (x - 0.5) / 2)), fy = Math.min(h2 - 1, Math.max(0, (y - 0.5) / 2));
      const x0 = fx | 0, y0 = fy | 0, x1 = Math.min(w2 - 1, x0 + 1), y1 = Math.min(h2 - 1, y0 + 1), ax = fx - x0, ay = fy - y0;
      for (let c = 0; c < 3; c++) o[j * 3 + c] = t * vals[j * 3 + c] + (1 - t) * ((low[(y0 * w2 + x0) * 3 + c] * (1 - ax) + low[(y0 * w2 + x1) * 3 + c] * ax) * (1 - ay) + (low[(y1 * w2 + x0) * 3 + c] * (1 - ax) + low[(y1 * w2 + x1) * 3 + c] * ax) * ay); }
    return o; }
  const fix = (b) => { for (let y = 0; y < WS; y++) for (let x = 0; x < WS; x++) { const a = AL[y * WS + x]; if (!a) continue; const k = ((y + Y0) * VW + x + X0) * 3;
    for (let c = 0; c < 3; c++) b[k + c] = Math.max(0, Math.min(255, Math.round((b[k + c] - a * q.wc) / (1 - a)))); }
    if (BAND > 0) { // lam sach dai mep |sd| <= BAND bang noi suy tu hai ben (|sd| trong (BAND, BAND+5])
      const v = new Float32Array(WN * 3), w = new Float32Array(WN);
      for (let p = 0; p < WN; p++) { const k = (((p / WS) | 0) + Y0) * VW * 3 + ((p % WS) + X0) * 3; v[p * 3] = b[k]; v[p * 3 + 1] = b[k + 1]; v[p * 3 + 2] = b[k + 2]; const d = Math.abs(SD[p]); w[p] = d > BAND && d <= BAND + 5 ? 1 : 0; }
      const f = pp(v, w, WS, WS);
      for (let p = 0; p < WN; p++) { const d = Math.abs(SD[p]); const t = Math.max(0, Math.min(1, BAND + 0.5 - d)); if (t <= 0) continue; const k = (((p / WS) | 0) + Y0) * VW * 3 + ((p % WS) + X0) * 3;
        for (let c = 0; c < 3; c++) b[k + c] = Math.round(b[k + c] * (1 - t) + f[p * 3 + c] * t); } }
  };
  if (arg !== 'all') { const want = new Set(arg.split(',').map(Number)); await readFrames(vid, VW, VH, null, (b, i) => { if (want.has(i)) { fix(b); writeImage(Buffer.from(b), VW, VH, `${dir}/sach_f${i}.png`); } }); }
  else { const enc = spawn('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', `${VW}x${VH}`, '-r', '24', '-i', '-', '-vf', 'scale=out_color_matrix=bt601:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv444p', '-c:v', 'ffv1', '-level', '3', '-pix_fmt', 'yuv444p', '-colorspace', 'smpte170m', '-color_range', 'tv', outVid], { stdio: ['pipe', 'inherit', 'inherit'] });
    let n = 0; await readFrames(vid, VW, VH, null, (b) => { fix(b); enc.stdin.write(Buffer.from(b)); n++; }); enc.stdin.end(); await new Promise((r) => enc.on('close', r)); console.log('da ghi', n, 'frame'); }
})();
