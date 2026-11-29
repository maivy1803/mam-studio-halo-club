// Bang so sanh crop 100% vung dau ✦: moi shot 1 hang, 3 thoi diem (dau/giua/cuoi), moi thoi diem 3 o: goc | cu | moi.
// Dung: node bang_so_sanh.js <thu_muc_wm> <out.png> [tu_shot] [den_shot]
const { readImage, writeImage } = require('./rawio');
const fs = require('fs');
const [dir, out, s0 = '0', s1 = '9'] = process.argv.slice(2);
const FR = [0, 25, 50, 51, 68, 85, 86, 97, 108, 109, 139, 168, 169, 187, 205, 206, 218, 229, 230, 245, 259, 260, 273, 285, 286, 308, 330, 331, 363, 394];
const plan = JSON.parse(fs.readFileSync(dir + '/ke_hoach_xoa_sao.json', 'utf8'));
const CW = 150, CH = 130, GAP = 4, LBL = 0;
const shots = []; for (let s = +s0; s <= +s1; s++) shots.push(s);
const OW = 3 * (3 * CW + 2 * 2) + 2 * 12, OH = shots.length * (CH + GAP);
const img = Buffer.alloc(OW * OH * 3, 30);
const cache = {};
const get = (f) => cache[f] || (cache[f] = readImage(f, 1920, 1080));
shots.forEach((s, row) => {
  const [x0, y0, x1, y1] = plan[s].bbox; const cx = (x0 + x1) >> 1, cy = (y0 + y1) >> 1;
  const sx = Math.min(1920 - CW, Math.max(0, cx - CW / 2)), sy = Math.min(1080 - CH, Math.max(0, cy - CH / 2));
  for (let t = 0; t < 3; t++) {
    const k = s * 3 + t, fi = FR[k], nn = String(k + 1).padStart(2, '0');
    const srcs = [`${dir}/goc/g_${nn}.png`, `${dir}/cu/c_${nn}.png`, `${dir}/xs_f${fi}.png`];
    srcs.forEach((f, c) => {
      const b = get(f); const ox = t * (3 * CW + 4 + 12) + c * (CW + 2), oy = row * (CH + GAP);
      for (let y = 0; y < CH; y++) for (let x = 0; x < CW; x++) { const q = ((sy + y) * 1920 + sx + x) * 3, o = ((oy + y) * OW + ox + x) * 3; img[o] = b[q]; img[o + 1] = b[q + 1]; img[o + 2] = b[q + 2]; }
    });
  }
});
writeImage(img, OW, OH, out);
console.log('ok', OW, OH);
