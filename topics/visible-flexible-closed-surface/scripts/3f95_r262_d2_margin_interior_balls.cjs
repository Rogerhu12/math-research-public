'use strict';

// Necessary diameter for a complete extension of this oriented antipodal rim.
const prefix = require('./3f95_root_material_margin_d2_prefix.cjs');
const observer = require('./3f95_r262_d2_planar_band_observe.cjs');
const scale = 1n << 1074n;

function units(x) {
  if (!Number.isFinite(x)) throw Error('nonfinite coefficient');
  const view = new DataView(new ArrayBuffer(8));
  view.setFloat64(0,x);
  const w = view.getBigUint64(0), e = Number(w>>52n & 2047n);
  let m = w & ((1n<<52n)-1n);
  if (e) m = (m | (1n<<52n)) << BigInt(e-1);
  return w>>63n ? -m : m;
}

function check(body) {
  if (body.panels!==216 || body.angularCutoff!==40 || body.knots.length!==217)
    throw Error('different material cut');
  const end = body.rows[216];
  const sums = [0,1].map(a => {
    let y=0n, z=0n;
    for (let k=0;k<=40;k++) {
      if (k%2) y += (k%4===1 ? 1n : -1n)*units(end[1][a][k]);
      else z += (k%4===0 ? 1n : -1n)*units(end[2][a][k]);
    }
    return [y,z];
  });
  let xu=0n;
  for (let k=1;k<=40;k+=2) xu-=BigInt(k)*(k%4===1?1n:-1n)*units(end[0][0][k]);
  if (!xu) throw Error('degenerate angular tangent');
  const [[y,z],[v,w]]=sums, s=y*y+z*z, g=v*v+w*w, h=y*w-z*v;
  // Test D0=3.82532585 and lambda0=10/D0. If either global normal is
  // chosen, |lambda P - n|^2 >= lambda^2 s - 2 lambda |h|/sqrt(g) + 1
  // in physical units. Exceeding 16 excludes all diameters <= D0.
  const num=1000000000n, den=382532585n;
  const a=s*num*num-15n*den*den*scale*scale;
  const gap=g*a*a-4n*num*num*den*den*h*h*scale*scale;
  if (g<=0n || a<=0n || gap<=0n) throw Error('strict marked lower bound failed');
  return {cut:body.end, angle:'pi/2', D_strictly_greater_than:'3.82532585',
    reach_condition:'reach >= D/10', xu_nonzero:true, positive_integer_gap_bits:gap.toString(2).length};
}

if (require.main===module) {
  const body=prefix.build(), sha=observer.coefficientDigest(body);
  if (sha !== prefix.registered) throw Error('use the exact registered input');
  console.log(JSON.stringify({sha,...check(body)}));
}
module.exports={check};
