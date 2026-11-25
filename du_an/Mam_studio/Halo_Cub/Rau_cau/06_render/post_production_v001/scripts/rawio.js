// Doc / ghi khung hinh raw rgb24 qua ffmpeg (khong can Python).
const { spawn, spawnSync } = require('child_process');
const fs = require('fs');

// Doc tung frame cua video; goi onFrame(buf, index) (buf dung lai, copy neu can giu).
function readFrames(file, W, H, vf, onFrame) {
  return new Promise((resolve, reject) => {
    const args = ['-hide_banner', '-loglevel', 'error', '-i', file];
    // file nguon khong khai ma tran mau: doc theo bt709 (HD) de khong lech mau
    vf = (vf ? vf + ',' : '') + (process.env.C709 ? 'scale=in_color_matrix=bt709:in_range=tv:flags=accurate_rnd+full_chroma_int' : 'scale=flags=accurate_rnd+full_chroma_int');
    if (vf) args.push('-vf', vf);
    args.push('-an', '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-');
    const p = spawn('ffmpeg', args, { stdio: ['ignore', 'pipe', 'inherit'] });
    const FS = W * H * 3;
    let acc = Buffer.alloc(FS), fill = 0, idx = 0;
    p.stdout.on('data', (chunk) => {
      let off = 0;
      while (off < chunk.length) {
        const n = Math.min(FS - fill, chunk.length - off);
        chunk.copy(acc, fill, off, off + n);
        fill += n; off += n;
        if (fill === FS) { onFrame(acc, idx++); fill = 0; }
      }
    });
    p.on('close', (code) => code === 0 ? resolve(idx) : reject(new Error('ffmpeg exit ' + code)));
  });
}

// Ghi 1 anh rgb24 (hoac rgba) ra png qua ffmpeg.
function writeImage(buf, W, H, out, pix = 'rgb24') {
  const r = spawnSync('ffmpeg', ['-hide_banner', '-loglevel', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', pix,
    '-s', `${W}x${H}`, '-i', '-', '-frames:v', '1', out], { input: buf, maxBuffer: 1 << 30 });
  if (r.status !== 0) throw new Error('writeImage failed: ' + r.stderr);
}

// Doc 1 anh bat ky ra rgb24/rgba.
function readImage(file, W, H, pix = 'rgb24', vf) {
  const args = ['-hide_banner', '-loglevel', 'error', '-i', file];
  if (vf) args.push('-vf', vf);
  args.push('-frames:v', '1', '-f', 'rawvideo', '-pix_fmt', pix, '-');
  const r = spawnSync('ffmpeg', args, { maxBuffer: 1 << 30 });
  if (r.status !== 0) throw new Error('readImage failed: ' + r.stderr);
  return r.stdout;
}

module.exports = { readFrames, writeImage, readImage };
