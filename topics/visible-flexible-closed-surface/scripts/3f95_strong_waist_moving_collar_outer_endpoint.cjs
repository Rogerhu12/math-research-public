'use strict';
// Export the literal registered outer band into the local producer's input only.
const fs = require('node:fs');
const crypto = require('node:crypto');
const nodepath = require('node:path');
const prefix = require('./3f95_root_material_margin_d2_prefix.cjs');
const observed = require('./3f95_r262_d2_planar_band_observe.cjs');
const a = prefix.build();
const digest = observed.coefficientDigest(a);
if (digest !== prefix.registered || a.panels !== 216 || a.rows.length !== 217)
  throw Error('different finite D2 outer band');
const dir = process.argv[2];
fs.mkdirSync(dir, {recursive:true});
function save(name,values) {
  const buf=Buffer.alloc(8*values.length);
  values.forEach((v,i)=>buf.writeDoubleLE(v,8*i));
  fs.writeFileSync(nodepath.join(dir,name),buf);
  return crypto.createHash('sha256').update(buf).digest('hex');
}
const knots=save('knots.bin',a.knots);
const rows=save('physical.bin',a.rows.flat(3));
const desc={coefficient:digest,knots,rows,shape:[a.rows.length,3,3,41],cut:a.knots.at(-1),
  representation:'descending radial nodes; axes XYZ, radial derivatives 0/1/2, 41 Cartesian Fourier coefficients'};
fs.writeFileSync(nodepath.join(dir,'manifest.json'),JSON.stringify(desc));
console.log(JSON.stringify(desc));
