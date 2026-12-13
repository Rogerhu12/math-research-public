'use strict';

const { profile, sin } = require('./r940_certify_all_supporting_normals_of_the_moving_positive_belt_before_closing_it_by_two_flat_polar_disks.js');

function lowerMixedArea() {
  const radius = 1.05894;
  const count = 65536;
  const step = Math.PI/(2*count);
  const lower = new Float64Array(count);
  let angle = 0;
  for (let i=0; i<count; ++i) {
    lower[i] = Math.max(0,sin(Math.max(0,angle-2e-9))-1e-12);
    const w = profile(i*step-1e-14,(i+1)*step+1e-14);
    angle += step*(1/w[1]-1e-10);
  }
  let suffix = 0, quadrant = 0;
  for (let i=count-1; i>=0; --i) {
    quadrant += step*lower[count-1-i]*suffix;
    suffix += step*lower[i];
  }
  return 4*radius*radius*quadrant-5e-9;
}

if (require.main===module) {
  const area=lowerMixedArea();
  const sphereCost=4*Math.PI*.303**2/3;
  const lower=2*5.2544+sphereCost;
  const b=.758, h=.161, r=.3032;
  const upper=2*Math.PI*b*(b+h)+2*r*(Math.PI*h+Math.PI**2*b)+4*Math.PI*r*r;
  console.log({area,lower,upper,relativeGap:(lower-upper)/(lower+upper)});
  if (area<=5.25443 || lower<=10.8933 || upper>=10.37541) process.exitCode=1;
}

module.exports={lowerMixedArea};
