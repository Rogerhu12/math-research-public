'use strict';

const { profile, sin } = require('./r940_certify_all_supporting_normals_of_the_moving_positive_belt_before_closing_it_by_two_flat_polar_disks.js');

function initialArea() {
  const radiusLow = 1.05894, radiusHigh = 1.059, n = 65536;
  const half = Math.PI/2, step = half/n;
  const sl = [], su = [], cl = [], cu = [];
  let lo = 0, hi = 0;
  for (let i=0; i<n; ++i) {
    const w = profile(i*step-1e-14, (i+1)*step+1e-14);
    const upper = hi + step*(1/w[0]+1e-10);
    const l = Math.max(0,lo-2e-9), u = Math.min(half,upper+2e-9);
    sl.push(Math.max(0,sin(l)-2e-12)); su.push(Math.min(1,sin(u)+2e-12));
    cl.push(Math.max(0,sin(half-u)-2e-12)); cu.push(Math.min(1,sin(half-l)+2e-12));
    lo += step*(1/w[1]-1e-10);
    hi = upper;
  }
  let xl = 0, xu = 0, lower = 0, upper = 0;
  for (let i=n-1; i>=0; --i) {
    xu += step*su[i];
    lower += step*xl*cl[i];
    upper += step*xu*cu[i];
    xl += step*sl[i];
  }
  return [4*radiusLow**2*lower-1e-8,4*radiusHigh**2*upper+1e-8];
}

function price() {
  const area = initialArea(), b = .320, l = 2*Math.PI*1.05894;
  const diameter = Math.hypot(2*1.1602,.900)+2*.3203+1e-9;
  const height = .900+2*(2.28668-Math.PI*1.059**2)/l-1e-9;
  const core = 2.28668-b*(2*Math.PI*1.059)+Math.PI*b*b;
  const halfArea = core+.450*l+(l-2*Math.PI*b)*(Math.PI*b/2-.00005)
                    +2*Math.PI*(b*b-.00005)-1e-9;
  if (!(area[0]>2.28668 && area[1]<2.29138 && diameter<3.12943 &&
        height>.52829 && halfArea>6.4498 && .983/diameter>.3141))
    throw Error('capsule enclosure');
  return {area,diameter,height,halfArea,materialRatio:.983/diameter};
}
if (require.main === module) console.log(price());
module.exports = {initialArea,price};
