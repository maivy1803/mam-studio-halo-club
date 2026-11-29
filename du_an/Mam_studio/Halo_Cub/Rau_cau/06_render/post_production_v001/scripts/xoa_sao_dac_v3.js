// Xoa ngoi sao trang dac (AI ve, chay theo tay cho) o outro 16:9.
// Moi frame: mat na sao = dom trang it bao hoa lon nhat trong cua so, noi rong 3 px.
//  - phan nen (long den phia sau): muon dung pixel do o frame gan nhat ma vi tri do khong bi sao va tay cho che; bu mau theo mep (membrane).
//  - phan de len tay cho: dong vien tay (closing) de noi lien mep tay, to bang mau tay noi suy tu vung tay lan can.
// Dung: node xoa_sao_dac.js <in.mkv> <out.mkv> <thu_muc_soat> [frames_soat]
const { readFrames, writeImage } = require('./rawio');
const { spawn } = require('child_process');
const [inV, outV, dir, soat = ''] = process.argv.slice(2);
const VW = 1920, VH = 1080, WX = 1660, WY = 820, WW = 260, WH = 240, WN = WW * WH;
const want = new Set(soat ? soat.split(',').map(Number) : []);
function pp(vals, wts, w, h, ch) { if (w <= 2 || h <= 2) return vals; const w2 = Math.ceil(w / 2), h2 = Math.ceil(h / 2), v2 = new Float32Array(w2 * h2 * ch), t2 = new Float32Array(w2 * h2);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const j = y * w + x, k = (y >> 1) * w2 + (x >> 1), t = wts[j]; if (t > 0) { t2[k] += t; for (let c = 0; c < ch; c++) v2[k * ch + c] += vals[j * ch + c] * t; } }
  for (let k = 0; k < w2 * h2; k++) if (t2[k] > 0) { for (let c = 0; c < ch; c++) v2[k * ch + c] /= t2[k]; t2[k] = Math.min(1, t2[k]); }
  const low = pp(v2, t2, w2, h2, ch), o = new Float32Array(w * h * ch);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const j = y * w + x, t = Math.min(1, wts[j]); const fx = Math.min(w2 - 1, Math.max(0, (x - 0.5) / 2)), fy = Math.min(h2 - 1, Math.max(0, (y - 0.5) / 2));
    const x0 = fx | 0, y0 = fy | 0, x1 = Math.min(w2 - 1, x0 + 1), y1 = Math.min(h2 - 1, y0 + 1), ax = fx - x0, ay = fy - y0;
    for (let c = 0; c < ch; c++) o[j * ch + c] = t * vals[j * ch + c] + (1 - t) * ((low[(y0 * w2 + x0) * ch + c] * (1 - ax) + low[(y0 * w2 + x1) * ch + c] * ax) * (1 - ay) + (low[(y1 * w2 + x0) * ch + c] * (1 - ax) + low[(y1 * w2 + x1) * ch + c] * ax) * ay); }
  return o; }
function dist(m) { const d = new Float32Array(WN).fill(1e9); for (let i = 0; i < WN; i++) if (m[i]) d[i] = 0;
  for (let y = 0; y < WH; y++) for (let x = 0; x < WW; x++) { const i = y * WW + x; let v = d[i]; if (x) v = Math.min(v, d[i - 1] + 1); if (y) v = Math.min(v, d[i - WW] + 1); if (x && y) v = Math.min(v, d[i - WW - 1] + 1.414); if (x < WW - 1 && y) v = Math.min(v, d[i - WW + 1] + 1.414); d[i] = v; }
  for (let y = WH - 1; y >= 0; y--) for (let x = WW - 1; x >= 0; x--) { const i = y * WW + x; let v = d[i]; if (x < WW - 1) v = Math.min(v, d[i + 1] + 1); if (y < WH - 1) v = Math.min(v, d[i + WW] + 1); if (x < WW - 1 && y < WH - 1) v = Math.min(v, d[i + WW + 1] + 1.414); if (x && y < WH - 1) v = Math.min(v, d[i + WW - 1] + 1.414); d[i] = v; } return d; }
(async () => {
  // 1) doc cua so moi frame
  const win = []; await readFrames(inV, WW, WH, `crop=${WW}:${WH}:${WX}:${WY}`, (b) => win.push(Buffer.from(b)));
  const NF = win.length;
  const star = [], paw = [];
  for (let t = 0; t < NF; t++) { const f = win[t];
    const wh = new Uint8Array(WN), pw = new Uint8Array(WN);
    for (let j = 0; j < WN; j++) { const r = f[j * 3], g = f[j * 3 + 1], b = f[j * 3 + 2], L = 0.299 * r + 0.587 * g + 0.114 * b, s = Math.max(r, g, b) - Math.min(r, g, b);
      const starish = (L > 95 && s < 40 && r - b < 22) || (L > 175 && s < 78); if (starish) wh[j] = 1; if (r - b > 28 && L > 80 && !starish) pw[j] = 1; }
    // thanh phan trang lon nhat
    const lab = new Int32Array(WN).fill(-1); let best = -1, bn = 0, id = 0;
    for (let j = 0; j < WN; j++) { if (!wh[j] || lab[j] >= 0) continue; const st = [j]; lab[j] = id; let n = 0; while (st.length) { const q = st.pop(); n++; const qx = q % WW; for (const d of [1, -1, WW, -WW]) { const r2 = q + d; if (r2 < 0 || r2 >= WN || Math.abs((r2 % WW) - qx) > 1) continue; if (wh[r2] && lab[r2] < 0) { lab[r2] = id; st.push(r2); } } } if (n > bn) { bn = n; best = id; } id++; }
    const core = new Uint8Array(WN); for (let j = 0; j < WN; j++) if (lab[j] === best) core[j] = 1;
    let bright = 0; for (let j = 0; j < WN; j++) if (core[j] && (0.299 * f[j * 3] + 0.587 * f[j * 3 + 1] + 0.114 * f[j * 3 + 2]) > 170) bright++;
    if (bright < 50) console.log('CANH BAO frame', t, 'thanh phan lon nhat khong co loi trang');
    // khop hinh sao 4 canh (sieu elip) vao ban do "do trang" de lay ca phan sao de len tay
    const Wt = new Float32Array(WN); for (let j = 0; j < WN; j++) { const r = f[j * 3], g = f[j * 3 + 1], b2 = f[j * 3 + 2], L = 0.299 * r + 0.587 * g + 0.114 * b2, sat = Math.max(r, g, b2) - Math.min(r, g, b2);
      Wt[j] = Math.max(Math.max(0, Math.min(1, (L - 110) / 70)) * Math.max(0, Math.min(1, (40 - sat) / 22)), Math.max(0, Math.min(1, (L - 165) / 25)) * Math.max(0, Math.min(1, (82 - sat) / 20))); }
    let sx = 0, sy = 0, sn = 0; for (let j = 0; j < WN; j++) if (core[j]) { sx += j % WW; sy += (j / WW) | 0; sn++; }
    const gx = sx / sn, gy = sy / sn; let fit = null, fb = -1e9;
    const at = (x, y) => { const xi = Math.round(x), yi = Math.round(y); if (xi < 0 || yi < 0 || xi >= WW || yi >= WH) return 0; return Wt[yi * WW + xi]; };
    const NT = 120, cs = [], sn2 = []; for (let k = 0; k < NT; k++) { cs.push(Math.cos(2 * Math.PI * k / NT)); sn2.push(Math.sin(2 * Math.PI * k / NT)); }
    for (const pp2 of [0.55, 0.62, 0.7]) { const rho = cs.map((c, k) => 1 / Math.pow(Math.pow(Math.abs(c), pp2) + Math.pow(Math.abs(sn2[k]), pp2), 1 / pp2));
      for (let r = 20; r <= 42; r += 1) for (let cy = gy - 16; cy <= gy + 16; cy += 1) for (let cx = gx - 22; cx <= gx + 12; cx += 1) { let sc = 0;
        for (let k = 0; k < NT; k++) { const R = r * rho[k]; if (R < 4) continue; sc += at(cx + (R - 2) * cs[k], cy + (R - 2) * sn2[k]) - at(cx + (R + 3) * cs[k], cy + (R + 3) * sn2[k]); }
        // lap day ben trong
        let fill = 0; for (const fr of [0.3, 0.6]) for (let k = 0; k < NT; k += 4) fill += at(cx + r * rho[k] * fr * cs[k], cy + r * rho[k] * fr * sn2[k]);
        sc += 0.5 * fill; if (sc > fb) { fb = sc; fit = { cx, cy, r, p: pp2 }; } } }
    const tm = new Uint8Array(WN); for (let y = 0; y < WH; y++) for (let x = 0; x < WW; x++) { const u = Math.abs(x - fit.cx) / fit.r, v = Math.abs(y - fit.cy) / fit.r; if (Math.pow(u, fit.p) + Math.pow(v, fit.p) <= 1) tm[y * WW + x] = 1; }
    for (let j = 0; j < WN; j++) if (core[j]) tm[j] = 1;
    const dC = dist(tm); const m = new Uint8Array(WN); for (let j = 0; j < WN; j++) m[j] = dC[j] <= 4 ? 1 : 0;
    if (t % 12 === 0) console.log('  khop sao', JSON.stringify(fit));
    star.push(m); paw.push(pw);
    if (t % 12 === 0) console.log('frame', t, 'sao', bn, 'px');
  }
  const starD = star.map((m) => { const d = dist(m); const o = new Uint8Array(WN); for (let j = 0; j < WN; j++) o[j] = d[j] <= 6 ? 1 : 0; return o; });
  // 2) xu ly tung frame (v3): mep tay theo tung hang (noi suy qua cho bi sao che);
  //    ngoai mep = va long den lay ngay ben phai cung frame; trong mep = va long tay lay ngay tren/duoi cung frame; bu mau theo mep.
  const enc = spawn('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', `${VW}x${VH}`, '-r', '24', '-i', '-', '-vf', 'scale=out_color_matrix=bt601:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv444p', '-c:v', 'ffv1', '-level', '3', '-pix_fmt', 'yuv444p', '-colorspace', 'smpte170m', '-color_range', 'tv', outV], { stdio: ['pipe', 'inherit', 'inherit'] });
  let n = 0;
  await readFrames(inV, VW, VH, null, (b, t) => {
    const f = win[t], m = star[t];
    const tv = new Float32Array(WN * 3); for (let j = 0; j < WN; j++) for (let c = 0; c < 3; c++) tv[j * 3 + c] = f[j * 3 + c];
    // tay: am mau, khong phai sao (gom ca vung tay toi)
    const P = new Uint8Array(WN); for (let j = 0; j < WN; j++) { if (m[j]) continue; const r = f[j * 3], g = f[j * 3 + 1], bb = f[j * 3 + 2], L = 0.299 * r + 0.587 * g + 0.114 * bb; if (r - bb > 22 && L > 55) P[j] = 1; }
    // mep tay moi hang: pixel tay phai nhat lien tuc tu ben trai
    let my0 = WH, my1 = -1, mx0 = WW, mx1 = -1; for (let j = 0; j < WN; j++) if (m[j]) { const x = j % WW, y = (j / WW) | 0; if (y < my0) my0 = y; if (y > my1) my1 = y; if (x < mx0) mx0 = x; if (x > mx1) mx1 = x; }
    const e = new Float32Array(WH).fill(NaN), known = new Uint8Array(WH);
    for (let y = 0; y < WH; y++) { let last = -1; for (let x = 0; x < WW; x++) { const j = y * WW + x; if (P[j]) last = x; else if (!m[j] && last >= 0 && x - last > 6) break; }
      if (last < 0) continue; e[y] = last;
      // chac chan neu ben phai mep la nen (khong phai sao) trong 3 px
      let occ = false; for (let k = 1; k <= 4; k++) { const x = last + k; if (x < WW && m[y * WW + x]) occ = true; }
      known[y] = occ ? 0 : 1; }
    // noi suy cac hang khong chac chan
    const ky = []; for (let y = 0; y < WH; y++) if (known[y]) ky.push(y);
    const E = new Float32Array(WH);
    for (let y = 0; y < WH; y++) { if (known[y]) { E[y] = e[y]; continue; } let a = -1, c2 = -1; for (const k of ky) { if (k < y) a = k; else { c2 = k; break; } }
      if (a >= 0 && c2 >= 0) E[y] = e[a] + (e[c2] - e[a]) * (y - a) / (c2 - a); else if (a >= 0) E[y] = e[a]; else if (c2 >= 0) E[y] = e[c2]; else E[y] = -1; }
    const Es = new Float32Array(WH); for (let y = 0; y < WH; y++) { let s2 = 0, k = 0; for (let d = -3; d <= 3; d++) { const yy = y + d; if (yy >= 0 && yy < WH && E[yy] >= 0) { s2 += E[yy]; k++; } } Es[y] = k ? s2 / k : -1; }
    // phan loai trong mat na: tay (x <= mep) / nen
    const isPaw = new Uint8Array(WN); for (let j = 0; j < WN; j++) if (m[j]) { const x = j % WW, y = (j / WW) | 0; if (Es[y] >= 0 && x <= Es[y]) isPaw[j] = 1; }
    const dM = dist(m);
    // va nen: lech sang phai (vung long den), bu mau membrane theo dai mep 2..6 px phia nen
    const dxB = Math.min(WW - 1 - mx1 - 2, mx1 - mx0 + 10);
    function cloneFill(sel, dx, dy, bandSel) {
      const dv = new Float32Array(WN * 3), dw = new Float32Array(WN);
      for (let j = 0; j < WN; j++) { if (!bandSel(j)) continue; const x = (j % WW) + dx, y = ((j / WW) | 0) + dy; if (x < 0 || y < 0 || x >= WW || y >= WH) continue; const s3 = y * WW + x; dw[j] = 1; for (let c = 0; c < 3; c++) dv[j * 3 + c] = tv[j * 3 + c] - tv[s3 * 3 + c]; }
      const corr = pp(dv, dw, WW, WH, 3); const out = new Float32Array(WN * 3);
      for (let j = 0; j < WN; j++) { if (!sel(j)) continue; let x = (j % WW) + dx, y = ((j / WW) | 0) + dy; x = Math.max(0, Math.min(WW - 1, x)); y = Math.max(0, Math.min(WH - 1, y)); const s3 = y * WW + x; for (let c = 0; c < 3; c++) out[j * 3 + c] = tv[s3 * 3 + c] + corr[j * 3 + c]; }
      return out; }
    const near = (j) => dM[j] >= 2 && dM[j] <= 6;
    const bgOut = cloneFill((j) => m[j] || dM[j] < 3, dxB, 0, (j) => near(j) && !P[j]);
    // va tay: lay ngay tren (hoac duoi) cach chieu cao mat na
    const hM = my1 - my0 + 8; const dyP = my0 - hM >= 0 ? -hM : hM;
    const pawOut = cloneFill((j) => m[j] || dM[j] < 3, 0, dyP, (j) => near(j) && P[j]);
    // tron: trong so tay mem quanh duong mep (1.5 px)
    for (let j = 0; j < WN; j++) { if (!m[j] && dM[j] >= 3) continue; const x = j % WW, y = (j / WW) | 0;
      const sdv = Es[y] >= 0 ? (Es[y] - x) : -99; const wp = Math.max(0, Math.min(1, 0.5 + sdv / 3));
      const wIn = m[j] ? 1 : Math.max(0, 1 - dM[j] / 3); const q = ((y + WY) * VW + x + WX) * 3;
      for (let c = 0; c < 3; c++) { const v = wp * pawOut[j * 3 + c] + (1 - wp) * bgOut[j * 3 + c]; b[q + c] = Math.max(0, Math.min(255, Math.round(wIn * v + (1 - wIn) * tv[j * 3 + c]))); } }
    if (want.has(t)) writeImage(Buffer.from(b), VW, VH, `${dir}/sach2_f${t}.png`);
    enc.stdin.write(Buffer.from(b)); n++;
  });
  enc.stdin.end(); await new Promise((r) => enc.on('close', r)); console.log('da ghi', n, 'frame');
})();
