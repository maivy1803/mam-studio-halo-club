// So 2 video theo dung so thu tu frame (khong dua vao timestamp): PSNR va do lech trung binh RGB trong vung chon.
// Dung: node so_khung.js <a> <b> <so_frame> <x> <y> <w> <h> [vfA] [vfB]
const { spawn } = require('child_process');
const [a, b, nfs, xs, ys, ws, hs, vfA = '', vfB = ''] = process.argv.slice(2);
const NF = +nfs, X = +xs, Y = +ys, W = +ws, H = +hs, FS = W * H * 3;
function frames(file, vf) { return new Promise((res) => { const out = []; let acc = Buffer.alloc(0);
  const v = [vf, `crop=${W}:${H}:${X}:${Y}`].filter(Boolean).join(',');
  const p = spawn('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-i', file, '-frames:v', String(NF), '-vf', v, '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-']);
  p.stdout.on('data', (c) => { acc = Buffer.concat([acc, c]); while (acc.length >= FS) { out.push(acc.subarray(0, FS)); acc = acc.subarray(FS); } });
  p.on('close', () => res(out)); }); }
(async () => {
  const [A, B] = await Promise.all([frames(a, vfA), frames(b, vfB)]);
  const n = Math.min(A.length, B.length); let se = 0, cnt = 0; const bias = [0, 0, 0]; let worst = [99, -1];
  for (let i = 0; i < n; i++) { let s = 0; for (let k = 0; k < FS; k++) { const d = A[i][k] - B[i][k]; s += d * d; bias[k % 3] += d; } se += s; cnt += FS; const ps = 10 * Math.log10(255 * 255 / Math.max(1e-9, s / FS)); if (ps < worst[0]) worst = [ps, i]; }
  console.log('frame so', n, '| PSNR RGB', (10 * Math.log10(255 * 255 / (se / cnt))).toFixed(2), 'dB | lech TB R/G/B', bias.map((v) => (v / (cnt / 3)).toFixed(2)).join('/'), '| frame kem nhat', worst[1], worst[0].toFixed(2), 'dB');
})();
