// Xoa dau ✦ (Google Flow) goc duoi phai bang va tung frame:
//  - mat na theo tung shot (tu do dam trung vi cua dau trong shot), noi rong 7 px;
//  - nguon va = vung nen ben canh trong CUNG frame (do lech chon theo shot, khop mep tot nhat);
//  - hieu chinh mau theo mep (membrane / pull-push) => va chay theo nen, khong dung yen.
// Dung: node xoa_sao.js <src.mp4> <thu_muc_ra> analyze
//       node xoa_sao.js <src.mp4> <thu_muc_ra> preview <f1,f2,...>
//       node xoa_sao.js <src.mp4> <thu_muc_ra> full <out_lossless.mkv>   (chi 395 frame dau, f1-395)
const { readFrames, writeImage } = require('./rawio');
const { spawn } = require('child_process');
const fs = require('fs');
const [src, outDir, mode, arg] = process.argv.slice(2);
const W = 1920, H = 1080;
const WX = 1440, WY = 740, WW = 480, WH = 340, WN = WW * WH; // cua so lam viec
const SHOTS = [[0, 50], [51, 85], [86, 108], [109, 168], [169, 205], [206, 229], [230, 259], [260, 285], [286, 330], [331, 394]];
const NAME = ['S01', 'S02', 'S03', 'S04', 'S05', 'S06', 'S07', 'S08', 'S09', 'S10'];
const NMAIN = 395;
const shotOf = (i) => SHOTS.findIndex(([a, b]) => i >= a && i <= b);

function pullPush(vals, wts, w, h, ch) {
  if (w <= 2 || h <= 2) return vals;
  const w2 = Math.ceil(w / 2), h2 = Math.ceil(h / 2), v2 = new Float32Array(w2 * h2 * ch), t2 = new Float32Array(w2 * h2);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const j = y * w + x, k = (y >> 1) * w2 + (x >> 1), t = wts[j];
    if (t > 0) { t2[k] += t; for (let c = 0; c < ch; c++) v2[k * ch + c] += vals[j * ch + c] * t; } }
  for (let k = 0; k < w2 * h2; k++) if (t2[k] > 0) { for (let c = 0; c < ch; c++) v2[k * ch + c] /= t2[k]; t2[k] = Math.min(1, t2[k]); }
  const low = pullPush(v2, t2, w2, h2, ch), out = new Float32Array(w * h * ch);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const j = y * w + x, t = Math.min(1, wts[j]);
    const fx = Math.min(w2 - 1, Math.max(0, (x - 0.5) / 2)), fy = Math.min(h2 - 1, Math.max(0, (y - 0.5) / 2));
    const x0 = fx | 0, y0 = fy | 0, x1 = Math.min(w2 - 1, x0 + 1), y1 = Math.min(h2 - 1, y0 + 1), ax = fx - x0, ay = fy - y0;
    for (let c = 0; c < ch; c++) { const L = (low[(y0 * w2 + x0) * ch + c] * (1 - ax) + low[(y0 * w2 + x1) * ch + c] * ax) * (1 - ay) + (low[(y1 * w2 + x0) * ch + c] * (1 - ax) + low[(y1 * w2 + x1) * ch + c] * ax) * ay;
      out[j * ch + c] = t * vals[j * ch + c] + (1 - t) * L; } }
  return out;
}
function dist(maskFn, w, h) {
  const d = new Float32Array(w * h).fill(1e9);
  for (let i = 0; i < w * h; i++) if (maskFn(i)) d[i] = 0;
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const i = y * w + x; let v = d[i];
    if (x > 0) v = Math.min(v, d[i - 1] + 1); if (y > 0) v = Math.min(v, d[i - w] + 1);
    if (x > 0 && y > 0) v = Math.min(v, d[i - w - 1] + 1.414); if (x < w - 1 && y > 0) v = Math.min(v, d[i - w + 1] + 1.414); d[i] = v; }
  for (let y = h - 1; y >= 0; y--) for (let x = w - 1; x >= 0; x--) { const i = y * w + x; let v = d[i];
    if (x < w - 1) v = Math.min(v, d[i + 1] + 1); if (y < h - 1) v = Math.min(v, d[i + w] + 1);
    if (x < w - 1 && y < h - 1) v = Math.min(v, d[i + w + 1] + 1.414); if (x > 0 && y < h - 1) v = Math.min(v, d[i + w - 1] + 1.414); d[i] = v; }
  return d;
}
const lumOf = (b, q) => 0.299 * b[q] + 0.587 * b[q + 1] + 0.114 * b[q + 2];

async function analyze() {
  // doc cua so cua 395 frame
  const win = [];
  await readFrames(src, WW, WH, `crop=${WW}:${WH}:${WX}:${WY}`, (b, i) => { if (i < NMAIN) win.push(Buffer.from(b)); });
  // 1) alpha tho tung frame trong vung 180x160 quanh dau; trung vi theo shot => mat na
  const AX0 = 230, AY0 = 85, AW = 190, AH = 170, AN = AW * AH, CXa = 324 - AX0, CYa = 170 - AY0;
  const ring = new Float32Array(AN);
  for (let y = 0; y < AH; y++) for (let x = 0; x < AW; x++) ring[y * AW + x] = Math.hypot(x - CXa, y - CYa) > 62 ? 1 : 0;
  const plan = [];
  for (let s = 0; s < SHOTS.length; s++) {
    const [a, b] = SHOTS[s], n = b - a + 1;
    const stack = []; // alpha moi frame
    for (let i = a; i <= b; i++) {
      const L = new Float32Array(AN);
      for (let y = 0; y < AH; y++) for (let x = 0; x < AW; x++) L[y * AW + x] = lumOf(win[i], ((y + AY0) * WW + x + AX0) * 3);
      const bg = pullPush(L, ring, AW, AH, 1);
      const A = new Float32Array(AN);
      for (let p = 0; p < AN; p++) A[p] = ring[p] ? 0 : Math.abs(L[p] - bg[p]) / 60;
      stack.push(A);
    }
    const med = new Float32Array(AN), tmp = new Float32Array(n);
    for (let p = 0; p < AN; p++) { for (let k = 0; k < n; k++) tmp[k] = stack[k][p]; tmp.sort(); med[p] = tmp[n >> 1]; }
    // khop hinh sao 4 canh (sieu elip |u|^p+|v|^p<=1) vao ban do trung vi: toi da do tuong phan ngang qua mep sao
    const at = (x, y) => { const xi = Math.round(x), yi = Math.round(y); if (xi < 0 || yi < 0 || xi >= AW || yi >= AH) return 0; return med[yi * AW + xi]; };
    const NT = 160, cosT = [], sinT = []; for (let k = 0; k < NT; k++) { cosT.push(Math.cos(2 * Math.PI * k / NT)); sinT.push(Math.sin(2 * Math.PI * k / NT)); }
    let fit = null, fbest = -1e9;
    for (const pp of [0.55, 0.6, 0.65, 0.7, 0.75]) {
      const rho = cosT.map((c, k) => 1 / Math.pow(Math.pow(Math.abs(c), pp) + Math.pow(Math.abs(sinT[k]), pp), 1 / pp));
      for (let r = 26; r <= 46; r++) for (let cy = CYa - 24; cy <= CYa + 34; cy++) for (let cx = CXa - 24; cx <= CXa + 34; cx++) {
        let sc = 0;
        for (let k = 0; k < NT; k++) { const R = r * rho[k]; if (R < 6) continue;
          sc += at(cx + (R - 2) * cosT[k], cy + (R - 2) * sinT[k]) - at(cx + (R + 3) * cosT[k], cy + (R + 3) * sinT[k]); }
        if (sc > fbest) { fbest = sc; fit = { cx, cy, r, p: pp }; }
      }
    }
    // dat tay cho shot khop tu dong sai (soat bang mat o 4x): S09 dau nam tren mat ban, lech xuong phai; S10 dau to hon, co vien doi
    const OVR = { S09: { X: 1801, Y: 957, r: 36, p: 0.65 }, S10: { X: 1769, Y: 912, r: 38, p: 0.65 } };
    if (OVR[NAME[s]]) { const o = OVR[NAME[s]]; fit = { cx: o.X - AX0 - WX, cy: o.Y - AY0 - WY, r: o.r, p: o.p }; }
    const DIL = NAME[s] === 'S10' ? 9 : 7;
    // vung sao theo khop, noi rong DIL px
    const keep = new Uint8Array(AN);
    for (let y = 0; y < AH; y++) for (let x = 0; x < AW; x++) { const u = Math.abs(x - fit.cx) / fit.r, v = Math.abs(y - fit.cy) / fit.r;
      const disc = (process.env.DISC || 'S04,S06,S08').split(',').includes(NAME[s]);
      if (disc ? Math.hypot(x - fit.cx, y - fit.cy) <= fit.r + 1 : Math.pow(u, fit.p) + Math.pow(v, fit.p) <= 1) keep[y * AW + x] = 1; }
    console.log(NAME[s], 'khop sao: tam', fit.cx + AX0 + WX, fit.cy + AY0 + WY, 'r', fit.r, 'p', fit.p, 'diem', fbest.toFixed(1));
    const dK = dist((p) => keep[p] === 1, AW, AH);
    const mask = new Uint8Array(WN); let cnt = 0, mx0 = WW, mx1 = 0, my0 = WH, my1 = 0;
    for (let y = 0; y < AH; y++) for (let x = 0; x < AW; x++) if (dK[y * AW + x] <= DIL) { const X = x + AX0, Y = y + AY0; mask[Y * WW + X] = 1; cnt++;
      if (X < mx0) mx0 = X; if (X > mx1) mx1 = X; if (Y < my0) my0 = Y; if (Y > my1) my1 = Y; }
    // lap lo ben trong (flood tu bien bbox)
    const outside = new Uint8Array(WN); const st = [];
    for (let X = mx0 - 1; X <= mx1 + 1; X++) for (const Y of [my0 - 1, my1 + 1]) { const p = Y * WW + X; outside[p] = 1; st.push(p); }
    for (let Y = my0 - 1; Y <= my1 + 1; Y++) for (const X of [mx0 - 1, mx1 + 1]) { const p = Y * WW + X; outside[p] = 1; st.push(p); }
    while (st.length) { const q = st.pop(); const qx = q % WW, qy = (q / WW) | 0;
      for (const [dx, dy] of [[1, 0], [-1, 0], [0, 1], [0, -1]]) { const X = qx + dx, Y = qy + dy; if (X < mx0 - 1 || X > mx1 + 1 || Y < my0 - 1 || Y > my1 + 1) continue; const r = Y * WW + X; if (!mask[r] && !outside[r]) { outside[r] = 1; st.push(r); } } }
    for (let Y = my0; Y <= my1; Y++) for (let X = mx0; X <= mx1; X++) { const r = Y * WW + X; if (!outside[r]) mask[r] = 1; }
    // 2) chon do lech nguon: khop dai mep (3..12 px ngoai mat na) giua dich va nguon, tren ~8 frame cua shot
    const dM = dist((p) => mask[p] === 1, WW, WH);
    const band = []; for (let p = 0; p < WN; p++) if (dM[p] > 2 && dM[p] <= 12) band.push(p);
    const inner = []; for (let p = 0; p < WN; p++) if (mask[p]) inner.push(p);
    const samp = []; for (let k = 0; k < 8; k++) samp.push(a + Math.round(k * (n - 1) / 7));
    let bestOff = null, bestScore = 1e18;
    const scores = [];
    // gioi han huong tim (theo cau truc nen): S04/S06 doc theo thanh sang cheo, S08 theo van kinh doc
    const LIM = { S04: [-160, -70, -50, 0, 2], S06: [-160, -70, -50, 0, 2], S08: [-14, 14, -140, 140, 2] }[NAME[s]] || [-300, 140, -150, 150, 6];
    for (let dy = LIM[2]; dy <= LIM[3]; dy += LIM[4]) for (let dx = LIM[0]; dx <= LIM[1]; dx += LIM[4]) {
      // nguon (mat na dich lech dx,dy) phai nam trong cua so, khong cham dau (cach >= 10 px), va khong ra mep frame
      if (mx0 + dx - 14 < 0 || mx1 + dx + 14 >= WW || my0 + dy - 14 < 0 || my1 + dy + 14 >= WH) continue;
      // khong chong lan voi vung dau (dM cua nguon > 14)
      let overlap = false;
      for (let k = 0; k < inner.length; k += 7) { const p = inner[k]; const X = (p % WW) + dx, Y = ((p / WW) | 0) + dy; if (dM[Y * WW + X] < 16) { overlap = true; break; } }
      if (overlap) continue;
      let sc = 0;
      for (const i of samp) { const f = win[i];
        for (let k = 0; k < band.length; k += 2) { const p = band[k]; const q = p * 3, r = (p + dy * WW + dx) * 3;
          const d0 = f[q] - f[r], d1 = f[q + 1] - f[r + 1], d2 = f[q + 2] - f[r + 2]; sc += d0 * d0 + d1 * d1 + d2 * d2; } }
      sc /= samp.length * (band.length / 2);
      // phat nhe khoang cach xa
      sc *= 1 + Math.hypot(dx, dy) / 2000;
      scores.push([sc, dx, dy]);
      if (sc < bestScore) { bestScore = sc; bestOff = [dx, dy]; }
    }
    scores.sort((u, v) => u[0] - v[0]);
    // do "van" cua nen quanh dau: phuong sai thong cao trong dai mep
    let tex = 0; { const f = win[a + (n >> 1)]; for (const p of band) { const q = p * 3; const l = lumOf(f, q), l2 = (lumOf(f, q - 3) + lumOf(f, q + 3) + lumOf(f, q - WW * 3) + lumOf(f, q + WW * 3)) / 4; tex += (l - l2) ** 2; } tex /= band.length; }
    { const img = Buffer.alloc(AN * 3); for (let p = 0; p < AN; p++) { const v = Math.min(255, med[p] * 255); const Y = ((p / AW) | 0) + AY0, X = (p % AW) + AX0;
        img[p * 3] = v; img[p * 3 + 1] = mask[Y * WW + X] ? 160 : v; img[p * 3 + 2] = v; } writeImage(img, AW, AH, outDir + '/mask_' + NAME[s] + '.png'); }
    plan.push({ shot: NAME[s], range: [a, b], mask: Buffer.from(mask).toString('base64'), bbox: [mx0 + WX, my0 + WY, mx1 + WX, my1 + WY], area: inner.length,
      off: bestOff, score: +bestScore.toFixed(1), top3: scores.slice(0, 3).map((t) => [+t[0].toFixed(1), t[1], t[2]]), tex: +tex.toFixed(2) });
    console.log(NAME[s], 'mat na', inner.length, 'px, bbox', plan[s].bbox.join(','), '| lech nguon', bestOff, 'diem', bestScore.toFixed(1), '| van', tex.toFixed(2), '| top3', JSON.stringify(plan[s].top3));
  }
  fs.writeFileSync(outDir + '/ke_hoach_xoa_sao.json', JSON.stringify(plan));
}

function loadPlan() {
  const plan = JSON.parse(fs.readFileSync(outDir + '/ke_hoach_xoa_sao.json', 'utf8'));
  for (const p of plan) {
    p.maskArr = new Uint8Array(Buffer.from(p.mask, 'base64'));
    p.dM = dist((i) => p.maskArr[i] === 1, WW, WH);
    // trong so trong vung: 1 o trong, mo dan 3 px ra ngoai mep mat na
    p.wIn = new Float32Array(WN); for (let i = 0; i < WN; i++) { const d = p.dM[i]; p.wIn[i] = p.maskArr[i] ? 1 : d < 4 ? 1 - d / 4 : 0; }
  }
  return plan;
}

const st = { shot: -1, corr: null, fill: null }; // trang thai lam muot theo thoi gian (reset moi shot)
const MEMB = new Set((process.env.MEMB || 'S04,S06,S08,S10').split(','));
function patchFrame(b, i, plan) {
  const s = shotOf(i); if (s < 0) return;
  const p = plan[s]; let [dx, dy] = p.off;
  const ov = (process.env.OFF || '').split(';').map((t) => t.split(':')).find((t) => t[0] === p.shot);
  if (ov) [dx, dy] = ov[1].split(',').map(Number);
  if (MEMB.has(p.shot)) { // lap min tu mep (nen mo/khuc xa): noi suy membrane tu dai 1..4 px ngoai mat na
    const tv = new Float32Array(WN * 3), tw = new Float32Array(WN);
    for (let j = 0; j < WN; j++) { const q = (((j / WW) | 0) + WY) * W * 3 + ((j % WW) + WX) * 3; tv[j * 3] = b[q]; tv[j * 3 + 1] = b[q + 1]; tv[j * 3 + 2] = b[q + 2];
      tw[j] = p.dM[j] >= 1 && p.dM[j] <= 4 ? 1 : 0; }
    const f0 = pullPush(tv, tw, WW, WH, 3);
    if (st.shot !== s || !st.fill) { st.shot = s; st.fill = Float32Array.from(f0); } else { const be = +(process.env.BETA_M || 0.35); for (let j = 0; j < f0.length; j++) st.fill[j] += (f0[j] - st.fill[j]) * be; }
    const f = st.fill;
    for (let j = 0; j < WN; j++) { const w = p.wIn[j]; if (w <= 0) continue; const q = (((j / WW) | 0) + WY) * W * 3 + ((j % WW) + WX) * 3;
      for (let c = 0; c < 3; c++) b[q + c] = Math.max(0, Math.min(255, Math.round(w * f[j * 3 + c] + (1 - w) * tv[j * 3 + c]))); }
    return;
  }
  // lay cua so tu frame day du
  const tv = new Float32Array(WN * 3), sv = new Float32Array(WN * 3);
  for (let y = 0; y < WH; y++) for (let x = 0; x < WW; x++) { const j = y * WW + x, q = ((y + WY) * W + x + WX) * 3; tv[j * 3] = b[q]; tv[j * 3 + 1] = b[q + 1]; tv[j * 3 + 2] = b[q + 2]; }
  // chenh lech mau o dai mep (5..9 px ngoai mat na) giua dich va nguon -> noi suy membrane vao trong
  const dv = new Float32Array(WN * 3), dw = new Float32Array(WN);
  for (let j = 0; j < WN; j++) { const d = p.dM[j]; if (d >= 5 && d <= 9) { const X = (j % WW) + dx, Y = ((j / WW) | 0) + dy; if (X < 0 || X >= WW || Y < 0 || Y >= WH) continue;
    const k = Y * WW + X; dw[j] = 1; for (let c = 0; c < 3; c++) dv[j * 3 + c] = tv[j * 3 + c] - tv[k * 3 + c]; } }
  const corr0 = pullPush(dv, dw, WW, WH, 3);
  if (st.shot !== s || !st.corr) { st.shot = s; st.corr = Float32Array.from(corr0); } else { const be = +(process.env.BETA_C || 0.2); for (let j = 0; j < corr0.length; j++) st.corr[j] += (corr0[j] - st.corr[j]) * be; }
  const corr = st.corr;
  for (let j = 0; j < WN; j++) { const w = p.wIn[j]; if (w <= 0) continue;
    const X = (j % WW) + dx, Y = ((j / WW) | 0) + dy, k = Y * WW + X;
    const q = (((j / WW) | 0) + WY) * W * 3 + ((j % WW) + WX) * 3;
    for (let c = 0; c < 3; c++) { const v = tv[k * 3 + c] + corr[j * 3 + c]; b[q + c] = Math.max(0, Math.min(255, Math.round(w * v + (1 - w) * tv[j * 3 + c]))); } }
}

(async () => {
  if (mode === 'analyze') return analyze();
  const plan = loadPlan();
  if (mode === 'preview') {
    const want = new Set(arg.split(',').map(Number));
    await readFrames(src, W, H, null, (b, i) => { if (want.has(i)) { patchFrame(b, i, plan); writeImage(Buffer.from(b), W, H, `${outDir}/xs_f${i}.png`); } });
  } else if (mode === 'full') {
    const enc = spawn('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', `${W}x${H}`, '-r', '24', '-i', '-',
      '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv444p', '-c:v', 'ffv1', '-level', '3', '-pix_fmt', 'yuv444p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-color_range', 'tv', arg], { stdio: ['pipe', 'inherit', 'inherit'] });
    let n = 0;
    await readFrames(src, W, H, null, (b, i) => { if (i >= NMAIN) return; patchFrame(b, i, plan); enc.stdin.write(Buffer.from(b)); n++; });
    enc.stdin.end(); await new Promise((r) => enc.on('close', r));
    console.error('da ghi', n, 'frame');
  }
})();
