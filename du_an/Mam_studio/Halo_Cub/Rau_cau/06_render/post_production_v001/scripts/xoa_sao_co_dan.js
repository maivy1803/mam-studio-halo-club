// Xoa dau ✦ thu hai (AI ve tu anh khung dau, co dan roi bien mat) o vai frame dau cua clip 9:16.
// Mat na theo tung frame: dom sang vuot nen (nen noi suy pull-push tu vanh), noi rong 5 px.
// Va bang vung long canh ben trong cung frame (do lech chon theo khop mep), bu mau theo mep (membrane).
// Chay SAU khi da xoa dau co dinh (doc video ffv1 da xoa), ghi video ffv1 moi.
// Dung: node xoa_sao_co_dan.js <in.mkv> <out.mkv> <cx> <cy> <so_frame> <thu_muc_soat>
const { readFrames, writeImage } = require('./rawio');
const { spawn } = require('child_process');
const [inV, outV, cxs, cys, nfs, dir] = process.argv.slice(2);
const VW = 1080, VH = 1920, CX = +cxs, CY = +cys, NFR = +nfs;
const WX = CX - 160, WY = CY - 160, WW = 320, WH = 320, WN = WW * WH;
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
  const enc = spawn('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', `${VW}x${VH}`, '-r', '24', '-i', '-', '-vf', 'scale=out_color_matrix=bt601:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv444p', '-c:v', 'ffv1', '-level', '3', '-pix_fmt', 'yuv444p', '-colorspace', 'smpte170m', '-color_range', 'tv', outV], { stdio: ['pipe', 'inherit', 'inherit'] });
  let n = 0, off = null;
  await readFrames(inV, VW, VH, null, (b, i) => {
    if (i < NFR) {
      const tv = new Float32Array(WN * 3), L = new Float32Array(WN);
      for (let j = 0; j < WN; j++) { const q = (((j / WW) | 0) + WY) * VW * 3 + ((j % WW) + WX) * 3; tv[j * 3] = b[q]; tv[j * 3 + 1] = b[q + 1]; tv[j * 3 + 2] = b[q + 2]; L[j] = 0.299 * b[q] + 0.587 * b[q + 1] + 0.114 * b[q + 2]; }
      // nen noi suy tu vanh ban kinh 60..100 quanh tam dau thu hai
      const rw = new Float32Array(WN); for (let y = 0; y < WH; y++) for (let x = 0; x < WW; x++) { const d = Math.hypot(x - 160, y - 160); rw[y * WW + x] = d > 58 && d < 100 ? 1 : 0; }
      const bg = pp(L, rw, WW, WH, 1);
      const m = new Uint8Array(WN); let cnt = 0;
      const hi = new Uint8Array(WN); for (let y = 0; y < WH; y++) for (let x = 0; x < WW; x++) { const j = y * WW + x; if (Math.hypot(x - 160, y - 160) > 56) continue; if (L[j] - bg[j] > 20) hi[j] = 1; }
      // chi giu dom sang lien thong chua vung tam (ban kinh 6 px)
      const st = []; for (let y = 154; y <= 166; y++) for (let x = 154; x <= 166; x++) { const j = y * WW + x; if (hi[j] && !m[j]) { m[j] = 1; st.push(j); } }
      while (st.length) { const q = st.pop(); const qx = q % WW; for (const d of [1, -1, WW, -WW]) { const r = q + d; if (r < 0 || r >= WN || Math.abs((r % WW) - qx) > 1) continue; if (hi[r] && !m[r]) { m[r] = 1; st.push(r); } } }
      for (let j = 0; j < WN; j++) if (m[j]) cnt++;
      if (cnt < 12) { enc.stdin.write(Buffer.from(b)); n++; console.log('frame', i, 'khong con dau'); return; }
      const dM = dist(m); const mask = new Uint8Array(WN); for (let j = 0; j < WN; j++) mask[j] = dM[j] <= 5 && Math.hypot((j % WW) - 160, ((j / WW) | 0) - 160) < 64 ? 1 : 0;
      const dO = dist(mask);
      // chon do lech nguon (lan dau): khop dai mep 3..10 px
      if (!off) { let best = 1e18; for (let dy = -120; dy <= 120; dy += 4) for (let dx = -140; dx <= 140; dx += 4) { if (Math.hypot(dx, dy) < 90) continue; let s = 0, k = 0, bad = false;
          for (let j = 0; j < WN; j += 3) { if (!(dO[j] > 2 && dO[j] <= 10)) continue; const x = (j % WW) + dx, y = ((j / WW) | 0) + dy; if (x < 0 || y < 0 || x >= WW || y >= WH) { bad = true; break; } const t = (y * WW + x) * 3; for (let c = 0; c < 3; c++) s += (tv[j * 3 + c] - tv[t + c]) ** 2; k++; }
          if (!bad && k && s / k < best) { best = s / k; off = [dx, dy]; } }
        console.log('do lech nguon', off, 'diem', best.toFixed(1)); }
      const [dx, dy] = off;
      const dv = new Float32Array(WN * 3), dw = new Float32Array(WN);
      for (let j = 0; j < WN; j++) { if (!(dO[j] >= 3 && dO[j] <= 7)) continue; const x = (j % WW) + dx, y = ((j / WW) | 0) + dy; if (x < 0 || y < 0 || x >= WW || y >= WH) continue; const t = y * WW + x; dw[j] = 1; for (let c = 0; c < 3; c++) dv[j * 3 + c] = tv[j * 3 + c] - tv[t * 3 + c]; }
      const corr = pp(dv, dw, WW, WH, 3);
      for (let j = 0; j < WN; j++) { const w = mask[j] ? 1 : dO[j] < 3 ? 1 - dO[j] / 3 : 0; if (w <= 0) continue; const x = (j % WW) + dx, y = ((j / WW) | 0) + dy; const t = y * WW + x; const q = (((j / WW) | 0) + WY) * VW * 3 + ((j % WW) + WX) * 3;
        for (let c = 0; c < 3; c++) b[q + c] = Math.max(0, Math.min(255, Math.round(w * (tv[t * 3 + c] + corr[j * 3 + c]) + (1 - w) * tv[j * 3 + c]))); }
      console.log('frame', i, 'dom sang', cnt, 'px');
      if (dir) writeImage(Buffer.from(b), VW, VH, `${dir}/co_dan_f${i}.png`);
    }
    enc.stdin.write(Buffer.from(b)); n++;
  });
  enc.stdin.end(); await new Promise((r) => enc.on('close', r)); console.log('da ghi', n, 'frame');
})();
