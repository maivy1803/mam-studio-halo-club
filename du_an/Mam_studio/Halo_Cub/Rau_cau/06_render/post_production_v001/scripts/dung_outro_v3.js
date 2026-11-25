// Outro v2: xoa chu "halo club" den cu (nhu v1), dat logo 1 hang lay tu Flow (8 lop chu), moi chu nhay theo nhip nhac outro.
// Nhac outro 150 BPM: giai dieu 7 not cach 0,2s (0..1,2s), hop am ket 1,4s, nay nho 1,8s va 2,2s.
// Dung: node dung_outro_v2.js <outro169.mp4> <thu_muc_chu> <tops10.json> preview <f1,f2,..> <thu_muc_ra>
//       node dung_outro_v2.js <outro169.mp4> <thu_muc_chu> <tops10.json> full <out.mkv>
const { readFrames, writeImage, readImage } = require('./rawio');
const { spawn, spawnSync } = require('child_process');
const fs = require('fs');
const [src, chuDir, topsJson, mode, a1, a2] = process.argv.slice(2);
const W = 1920, H = 1080, N = W * H, START = 395, NF = 72;
const RX0 = 360, RX1 = 1580, RY0 = 15, RY1 = 290, RW = RX1 - RX0, RH = RY1 - RY0;
const VF = `select='gte(n,${START})'`;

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

(async () => {
  // Luot 1: thong ke vung chu (toi o moi frame), anh trung binh, co pixel nao tung co nhan vat.
  const RN = RW * RH;
  const darkCnt = new Uint16Array(RN), occCnt = new Uint16Array(RN), mean = new Float32Array(RN * 3), sq = new Float32Array(RN);
  await readFrames(src, W, H, VF, (b) => {
    for (let y = 0; y < RH; y++) for (let x = 0; x < RW; x++) {
      const q = ((y + RY0) * W + x + RX0) * 3, r = y * RW + x;
      const R = b[q], G = b[q + 1], B = b[q + 2], L = (R * 299 + G * 587 + B * 114) / 1000;
      if (L < 110) darkCnt[r]++;
      if (L < 236 || Math.max(R, G, B) - Math.min(R, G, B) > 16) occCnt[r]++;
      mean[r * 3] += R / NF; mean[r * 3 + 1] += G / NF; mean[r * 3 + 2] += B / NF; sq[r] += L * L / NF;
    }
  });
  // Loi chu = toi o moi frame; tach thanh phan, bo thanh phan keo xuong duoi y 268 (chom long Bo).
  const core = new Uint8Array(RN), other = new Uint8Array(RN), lab = new Int32Array(RN).fill(-1);
  for (let r = 0; r < RN; r++) if (darkCnt[r] === NF) core[r] = 1;
  const comps = [];
  for (let r = 0; r < RN; r++) {
    if (!core[r] || lab[r] >= 0) continue;
    const st = [r], id = comps.length, pts = []; lab[r] = id; let mxy = 0;
    while (st.length) { const q = st.pop(); pts.push(q); const y = (q / RW) | 0; if (y + RY0 > mxy) mxy = y + RY0;
      for (const d of [1, -1, RW, -RW]) { const s = q + d; if (s >= 0 && s < RN && core[s] && lab[s] < 0) { lab[s] = id; st.push(s); } } }
    const isText = mxy <= 268 && pts.length > 5000;
    comps.push(isText);
    if (!isText) { for (const q of pts) { core[q] = 0; other[q] = 1; } }
  }
  console.error('thanh phan chu:', comps.filter(Boolean).length, '/', comps.length);
  const dT = dist((r) => core[r] === 1, RW, RH);
  // "Nhan vat" (khong bao gio dung vao):
  //  a) than nhan vat o xa chu (> 14 px) va thanh phan toi khong phai chu (chom long Bo);
  //  b) lan rong tu (a) vao pixel CO MAU (sung, mao ga, tai meo) noi lien, cach loi chu >= 2 px.
  //     Chi lan qua pixel co mau nen cac cham nhieu o vien chu (khong noi voi than) khong bi tinh.
  const satM = new Float32Array(RN);
  for (let r = 0; r < RN; r++) { const R = mean[r * 3], G = mean[r * 3 + 1], B = mean[r * 3 + 2]; satM[r] = Math.max(R, G, B) - Math.min(R, G, B); }
  for (let r = 0; r < RN; r++) if (!core[r] && occCnt[r] === NF && dT[r] > 14) other[r] = 1;
  {
    const st = []; for (let r = 0; r < RN; r++) if (other[r]) st.push(r);
    while (st.length) { const q = st.pop(); const x = q % RW;
      for (const d of [1, -1, RW, -RW, RW + 1, RW - 1, -RW + 1, -RW - 1]) { const s = q + d; if (s < 0 || s >= RN) continue;
        const sx = s % RW; if (Math.abs(sx - x) > 1) continue;
        if (other[s] || core[s] || dT[s] < 2 || occCnt[s] < NF) continue;
        const R = mean[s * 3], G = mean[s * 3 + 1], B = mean[s * 3 + 2], mx = Math.max(R, G, B), Lm = 0.299 * R + 0.587 * G + 0.114 * B;
        const grow = (mx > 90 && satM[s] / mx > 0.25) || (satM[s] > 10 && Lm > 100 && darkCnt[s] === 0) || (Lm > 170 && satM[s] > 4 && darkCnt[s] === 0);
        if (grow) { other[s] = 1; st.push(s); } } }
  }
  const dO = dist((r) => other[r] === 1, RW, RH);
  // wMask: vung anh huong cua chu (loi + vien long 9 px, mo dan den 12 px)
  // contest: pixel o vien chu nhung gan nhan vat hon gan chu -> lap bang mau tu ca nhan vat lan nen (muot), khong de lai vet den
  const wMask = new Float32Array(RN), contest = new Uint8Array(RN);
  for (let r = 0; r < RN; r++) {
    if (other[r]) continue;
    const t = dT[r];
    const w = t <= 9 ? 1 : t >= 12 ? 0 : (12 - t) / 3;
    if (w <= 0) continue;
    wMask[r] = w;
    if (occCnt[r] === NF && dO[r] <= 1.5 && t >= 2) { wMask[r] = 0; continue; } // vien khu tru sat than nhan vat: giu nguyen net
    if (dO[r] <= t && t > 1) contest[r] = 1;
  }
  let nOther = 0, nCont = 0; for (let r = 0; r < RN; r++) { if (other[r] && dT[r] < 12) nOther++; if (contest[r]) nCont++; }
  console.error('pixel nhan vat sat chu (<12px):', nOther, '| pixel tranh chap:', nCont);
  if (process.env.DBG) { const [X0, Y0, X1, Y1] = process.env.DBG.split(',').map(Number);
    for (let Y = Y0; Y < Y1; Y++) { let l = Y + ': '; for (let X = X0; X < X1; X += 2) { const r = (Y - RY0) * RW + (X - RX0);
      l += (core[r] ? 'C' : other[r] ? 'O' : contest[r] ? 'x' : wMask[r] > 0 ? 'w' : '.') + String(Math.round(dT[r])).padStart(2) + ' '; } console.error(l); } process.exit(0); }

  // ===== Logo 1 hang tu Flow: 8 lop chu — chuyen dong theo design system Halo Club =====
  // Nhay: nhun 110 ms -> len 16-26% chieu cao chu trong 240 ms (giam toc) -> roi 500 ms bounce.out.
  // Khop nhac 150 BPM: cat canh dung luc not nhac (song 7 chu moi 0,2s; ca 8 chu o hop am 1,4s).
  // Bong dung yen tai cho (bong san), nhat va co lai khi chu bay len.
  const meta = JSON.parse(fs.readFileSync(chuDir + '/chu_meta.json', 'utf8'));
  const CW = meta.W, CH = meta.H, NAMES = ['H', 'A', 'L1', 'O', 'C', 'L2', 'U', 'B'];
  const ORDER = [0, 1, 3, 2, 4, 6, 5, 7]; // L1 truoc O, L2 truoc U (nhu anh goc)
  const raw = NAMES.map((n, i) => readImage(chuDir + '/sua_' + i + '_' + n + '.png', CW, CH, 'rgba'));
  const colBot = new Int32Array(CW).fill(-1); let lx0c = CW, lx1c = 0, ly0c = CH, ly1c = 0;
  for (let x = 0; x < CW; x++) for (let y = 0; y < CH; y++) for (const L of raw) if (L[(y * CW + x) * 4 + 3] > 25) {
    if (y > colBot[x]) colBot[x] = y; if (x < lx0c) lx0c = x; if (x > lx1c) lx1c = x; if (y < ly0c) ly0c = y; if (y > ly1c) ly1c = y; }
  const H_WAVE = 0.16, H_CHORD = 0.20, STRETCH = 0.05, TOP_MARGIN = 6; // diem cao nhat cua chu = dinh nhay (luc gian thi chu chua len cao)
  const tops = JSON.parse(fs.readFileSync(topsJson, 'utf8'));
  const topAt = (X) => { const kk = Math.max(0, Math.min(tops.length - 1, Math.round(X / 10))); return Math.min(tops[Math.max(0, kk - 1)], tops[kk], tops[Math.min(tops.length - 1, kk + 1)]); };
  let fit = null;
  for (let kk = 0.8; kk <= 2.0; kk += 0.005) for (let cx = 920; cx <= 1000; cx += 2) {
    const lh = (ly1c - ly0c) * kk, amax = lh * Math.max(H_CHORD, STRETCH + 0.66 * H_CHORD);
    const ox = cx - ((lx0c + lx1c) / 2) * kk, oy = TOP_MARGIN + amax - ly0c * kk; let ok = ox + lx0c * kk >= 40 && ox + lx1c * kk <= 1880;
    for (let x = 0; x < CW && ok; x++) { if (colBot[x] < 0) continue; if (oy + colBot[x] * kk + 10 > topAt(ox + x * kk) - 4) ok = false; }
    if (ok && (!fit || kk > fit.k + 1e-9 || (Math.abs(kk - fit.k) < 1e-9 && Math.abs(cx - 960) < Math.abs(fit.cx - 960)))) fit = { k: kk, cx, ox, oy };
  }
  const k = fit.k, SW = Math.round(CW * k), SH = Math.round(CH * k), OX = Math.round(fit.ox), OY = Math.round(fit.oy);
  console.error('logo 1 hang (design system): k=' + k.toFixed(3) + ' chu ' + Math.round((lx1c - lx0c) * k) + 'x' + Math.round((ly1c - ly0c) * k) + ' px, dung yen tai x ' + Math.round(OX + lx0c * k) + '-' + Math.round(OX + lx1c * k) + ', y ' + Math.round(OY + ly0c * k) + '-' + Math.round(OY + ly1c * k));
  const layers = NAMES.map((n, i) => {
    const buf = readImage(chuDir + '/sua_' + i + '_' + n + '.png', SW, SH, 'rgba', 'format=rgba,premultiply=inplace=1,scale=' + SW + ':' + SH + ':flags=lanczos+accurate_rnd');
    const f = new Float32Array(SW * SH * 4); for (let j = 0; j < SW * SH * 4; j++) f[j] = buf[j] / 255; return f; });
  function blur1(a, w, h, r) { const t = new Float32Array(w * h), o = new Float32Array(w * h);
    for (let y = 0; y < h; y++) { let s2 = 0; for (let x = -r; x <= r; x++) s2 += a[y * w + Math.min(w - 1, Math.max(0, x))]; for (let x = 0; x < w; x++) { t[y * w + x] = s2 / (2 * r + 1); s2 += a[y * w + Math.min(w - 1, x + r + 1)] - a[y * w + Math.max(0, x - r)]; } }
    for (let x = 0; x < w; x++) { let s2 = 0; for (let y = -r; y <= r; y++) s2 += t[Math.min(h - 1, Math.max(0, y)) * w + x]; for (let y = 0; y < h; y++) { o[y * w + x] = s2 / (2 * r + 1); s2 += t[Math.min(h - 1, y + r + 1) * w + x] - t[Math.max(0, y - r) * w + x]; } } return o; }
  const SHOFF = Math.round(6 * k), SHR = Math.max(2, Math.round(4 * k));
  const shadows = layers.map((Lf) => { const a = new Float32Array(SW * SH); for (let j = 0; j < SW * SH; j++) a[j] = Lf[j * 4 + 3]; const bl = blur1(blur1(a, SW, SH, SHR), SW, SH, SHR); const o = new Float32Array(SW * SH);
    for (let y = 0; y < SH; y++) for (let x = 0; x < SW; x++) { const sy = y - SHOFF; o[y * SW + x] = sy >= 0 ? bl[sy * SW + x] * 0.2 : 0; } return o; });
  const shadowsSoft = shadows.map((S0) => blur1(blur1(S0, SW, SH, SHR * 3), SW, SH, SHR * 3));
  // bbox chu (alpha) tung lop -> diem neo day giua, chieu cao chu
  const lb = layers.map((Lf) => { let x0 = SW, x1 = 0, y0 = SH, y1 = 0; for (let j = 0; j < SW * SH; j++) if (Lf[j * 4 + 3] > 0.1) { const x = j % SW, y = (j / SW) | 0; if (x < x0) x0 = x; if (x > x1) x1 = x; if (y < y0) y0 = y; if (y > y1) y1 = y; } return { x0, x1, y0, y1, ax: (x0 + x1) / 2, ay: y1, h: y1 - y0 }; });
  // duong cong
  const easeOutCubic = (u) => 1 - Math.pow(1 - u, 3);
  const easeInOut = (u) => u < 0.5 ? 2 * u * u : 1 - Math.pow(-2 * u + 2, 2) / 2;
  const bounceOut = (u) => { const n1 = 7.5625, d1 = 2.75; if (u < 1 / d1) return n1 * u * u; if (u < 2 / d1) { u -= 1.5 / d1; return n1 * u * u + 0.75; } if (u < 2.5 / d1) { u -= 2.25 / d1; return n1 * u * u + 0.9375; } u -= 2.625 / d1; return n1 * u * u + 0.984375; };
  const T_SQ = 0.11, T_UP = 0.24, T_DN = 0.5;
  // [chu | -1 = tat ca, thoi diem cat canh (giay, = not nhac), ti le do cao]
  const EV = []; for (let i = 0; i < 7; i++) EV.push([i, 0.2 * i, H_WAVE]); EV.push([-1, 1.4, H_CHORD]);
  function poseAt(li, t) { // -> { dy (px, am = len), sx, sy, hRatio }
    let best = { dy: 0, sx: 1, sy: 1, hr: 0 };
    for (const [l, t0, hr] of EV) { if (l !== -1 && l !== li) continue; const hpx = hr * lb[li].h; const u0 = t - (t0 - T_SQ);
      if (u0 < 0 || u0 > T_SQ + T_UP + T_DN) continue; let p;
      if (u0 < T_SQ) { const e = easeInOut(u0 / T_SQ); p = { dy: 0, sy: 1 - 0.12 * e, sx: 1 + 0.06 * e, hr: 0 }; }
      else if (u0 < T_SQ + T_UP) { const u = (u0 - T_SQ) / T_UP; const sy = u < 0.3 ? 0.88 + (1 + STRETCH - 0.88) * (u / 0.3) : 1 + STRETCH - STRETCH * ((u - 0.3) / 0.7); p = { dy: -hpx * easeOutCubic(u), sy, sx: 1 + (1 - sy) * 0.5, hr: easeOutCubic(u) }; }
      else { const u = (u0 - T_SQ - T_UP) / T_DN; const y = 1 - bounceOut(u); p = { dy: -hpx * y, sy: 1, sx: 1, hr: y }; }
      if (Math.abs(p.dy) >= Math.abs(best.dy) && (p.dy !== 0 || p.sy !== 1)) best = p; else if (best.dy === 0 && best.sy === 1) best = p; }
    return best; }
  function drawLetters(b, rel) {
    const t = rel / 24;
    const poses = NAMES.map((_, li) => poseAt(li, t));
    // 1) bong: khong nhay theo chu; co gian theo chu luc nhun; bay cao -> nhoe dan thanh vet mem, nhat 60%, hep 15%
    for (const li of ORDER) { const Sh = shadows[li], Ss = shadowsSoft[li], ps = poses[li], hr = ps.hr, fade = 1 - 0.6 * hr, ksx = ps.sx * (1 - 0.15 * hr), ksy = ps.sy, { ax, ay } = lb[li]; const ayS = ay + SHOFF;
      const x0 = Math.max(0, lb[li].x0 - 9 * SHR), x1 = Math.min(SW - 1, lb[li].x1 + 9 * SHR), y0 = Math.max(0, lb[li].y0 - 4 * SHR), y1 = Math.min(SH - 1, lb[li].y1 + SHOFF + 9 * SHR);
      for (let Y = y0; Y <= y1; Y++) { const syy = Math.round(ayS + (Y - ayS) / ksy); if (syy < 0 || syy >= SH) continue;
        for (let X = x0; X <= x1; X++) { const sxx = Math.round(ax + (X - ax) / ksx); if (sxx < 0 || sxx >= SW) continue; const j = syy * SW + sxx; const sv = (Sh[j] * (1 - hr) + Ss[j] * hr) * fade; if (sv <= 0.001) continue;
          const gx = X + OX, gy = Y + OY; if (gx < 0 || gx >= W || gy < 0 || gy >= H) continue; const q = (gy * W + gx) * 3; const mn = Math.min(b[q], b[q + 1], b[q + 2]); const wh = Math.max(0, Math.min(1, (mn - 235) / 20)); const fct = 1 - sv * wh; for (let c = 0; c < 3; c++) b[q + c] = Math.round(b[q + c] * fct); } } }
    // 2) chu: bien doi tuong ung neo day giua (co gian + nhay), lay mau song tuyen premultiplied
    for (const li of ORDER) { const Lf = layers[li], ps = poses[li], { ax, ay, x0, x1, y0, y1 } = lb[li];
      const gx0 = Math.floor(OX + ax + (x0 - 3 - ax) * ps.sx), gx1 = Math.ceil(OX + ax + (x1 + 3 - ax) * ps.sx), gy0 = Math.floor(OY + ay + (y0 - 3 - ay) * ps.sy + ps.dy), gy1 = Math.ceil(OY + ay + 3 + ps.dy);
      for (let gy = Math.max(0, gy0); gy <= Math.min(H - 1, gy1); gy++) { const sy = ay + (gy - OY - ay - ps.dy) / ps.sy; const yi = Math.floor(sy), fy = sy - yi; if (yi < -1 || yi >= SH) continue;
        for (let gx = Math.max(0, gx0); gx <= Math.min(W - 1, gx1); gx++) { const sx = ax + (gx - OX - ax) / ps.sx; const xi = Math.floor(sx), fx = sx - xi; if (xi < -1 || xi >= SW) continue;
          let a = 0; const acc = [0, 0, 0];
          for (const [dx2, dy2, w2] of [[0, 0, (1 - fx) * (1 - fy)], [1, 0, fx * (1 - fy)], [0, 1, (1 - fx) * fy], [1, 1, fx * fy]]) { const X2 = xi + dx2, Y2 = yi + dy2; if (X2 < 0 || Y2 < 0 || X2 >= SW || Y2 >= SH || w2 === 0) continue; const o = (Y2 * SW + X2) * 4; a += Lf[o + 3] * w2; acc[0] += Lf[o] * w2; acc[1] += Lf[o + 1] * w2; acc[2] += Lf[o + 2] * w2; }
          if (a <= 0.002) continue; const q = (gy * W + gx) * 3; for (let c = 0; c < 3; c++) b[q + c] = Math.max(0, Math.min(255, Math.round(acc[c] * 255 + b[q + c] * (1 - a)))); } } }
  }

  function pullPush(vals, wts, w, h) {
    if (w <= 2 || h <= 2) return vals;
    const w2 = Math.ceil(w / 2), h2 = Math.ceil(h / 2), v2 = new Float32Array(w2 * h2 * 3), t2 = new Float32Array(w2 * h2);
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const j = y * w + x, k2 = (y >> 1) * w2 + (x >> 1), t = wts[j];
      if (t > 0) { t2[k2] += t; v2[k2 * 3] += vals[j * 3] * t; v2[k2 * 3 + 1] += vals[j * 3 + 1] * t; v2[k2 * 3 + 2] += vals[j * 3 + 2] * t; } }
    for (let k2 = 0; k2 < w2 * h2; k2++) if (t2[k2] > 0) { v2[k2 * 3] /= t2[k2]; v2[k2 * 3 + 1] /= t2[k2]; v2[k2 * 3 + 2] /= t2[k2]; t2[k2] = Math.min(1, t2[k2]); }
    const low = pullPush(v2, t2, w2, h2), out = new Float32Array(w * h * 3);
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) { const j = y * w + x, t = Math.min(1, wts[j]);
      const fx = Math.min(w2 - 1, Math.max(0, (x - 0.5) / 2)), fy = Math.min(h2 - 1, Math.max(0, (y - 0.5) / 2));
      const x0 = fx | 0, y0 = fy | 0, x1 = Math.min(w2 - 1, x0 + 1), y1 = Math.min(h2 - 1, y0 + 1), ax = fx - x0, ay = fy - y0;
      for (let c = 0; c < 3; c++) { const L = (low[(y0 * w2 + x0) * 3 + c] * (1 - ax) + low[(y0 * w2 + x1) * 3 + c] * ax) * (1 - ay) + (low[(y1 * w2 + x0) * 3 + c] * (1 - ax) + low[(y1 * w2 + x1) * 3 + c] * ax) * ay;
        out[j * 3 + c] = t * vals[j * 3 + c] + (1 - t) * L; } }
    return out;
  }
  const fv = new Float32Array(RN * 3), fw = new Float32Array(RN);
  let protectedPx = 0;
  function processFrame(b, rel) {
    // 0) mau nen lan can: pixel trang ngoai mat na
    for (let y = 0; y < RH; y++) for (let x = 0; x < RW; x++) {
      const r = y * RW + x, q = ((y + RY0) * W + x + RX0) * 3;
      const ok = wMask[r] <= 0 && dT[r] > 13 && Math.min(b[q], b[q + 1], b[q + 2]) > 228 && !other[r];
      fw[r] = ok ? 1 : 0; fv[r * 3] = b[q]; fv[r * 3 + 1] = b[q + 1]; fv[r * 3 + 2] = b[q + 2];
    }
    const fill = pullPush(fv, fw, RW, RH);
    // 1) xoa chu
    for (let y = 0; y < RH; y++) for (let x = 0; x < RW; x++) {
      const r = y * RW + x, w = wMask[r]; if (w <= 0) continue;
      const q = ((y + RY0) * W + x + RX0) * 3;
      if (dT[r] > 2) { // o vien: neu frame khac han anh trung binh (nhan vat lot vao) thi giu nguyen
        const dv = Math.abs(b[q] - mean[r * 3]) + Math.abs(b[q + 1] - mean[r * 3 + 1]) + Math.abs(b[q + 2] - mean[r * 3 + 2]);
        const fs_ = Math.max(b[q], b[q + 1], b[q + 2]) - Math.min(b[q], b[q + 1], b[q + 2]);
        const X = x + RX0, tuftZone = X >= 870 && X <= 1050; // chom long Bo xam den: chi nhan ra bang chuyen dong
        const mxv = Math.max(b[q], b[q + 1], b[q + 2]), warm = b[q] - b[q + 2] > 9 && mxv > 60; // sung be, tai cam, mao do: am mau; chu den: trung tinh
        if (warm || (fs_ > 12 && mxv > 90 && dv > 12) || (tuftZone && dv > 90)) { protectedPx++; continue; }
      }
      const F = fill;
      for (let c = 0; c < 3; c++) b[q + c] = Math.round(b[q + c] * (1 - w) + F[r * 3 + c] * w);
    }
    drawLetters(b, rel);
  }

  if (mode === 'preview') {
    const want = new Set(a1.split(',').map(Number));
    await readFrames(src, W, H, VF, (b, i) => { if (want.has(i)) { processFrame(b, i); writeImage(Buffer.from(b), W, H, a2 + '/outro_v3_f' + i + '.png'); } });
    console.error('preview xong, pixel duoc bao ve:', protectedPx);
  } else {
    const enc = spawn('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', `${W}x${H}`, '-r', '24', '-i', '-',
      '-vf', 'scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv444p', '-c:v', 'ffv1', '-level', '3', '-pix_fmt', 'yuv444p', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-color_range', 'tv', a1], { stdio: ['pipe', 'inherit', 'inherit'] });
    let n = 0;
    const queue = [];
    await readFrames(src, W, H, VF, (b, i) => { processFrame(b, i); const ok = enc.stdin.write(Buffer.from(b)); n++; });
    enc.stdin.end();
    await new Promise((res) => enc.on('close', res));
    console.error('da ghi', n, 'frame; pixel duoc bao ve (tong):', protectedPx);
  }
})();
