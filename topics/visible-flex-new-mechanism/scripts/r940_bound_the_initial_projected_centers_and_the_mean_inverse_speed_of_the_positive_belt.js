'use strict';

const { profile, sin } = require('./r940_certify_all_supporting_normals_of_the_moving_positive_belt_before_closing_it_by_two_flat_polar_disks.js');

function initialBounds() {
  const count=65536, halfPi=Math.PI/2, step=halfPi/count;
  const q=[], loSin=[], hiSin=[], loCos=[], hiCos=[];
  let angleLow=0,angleHigh=0,meanW=0;
  for (let i=0; i<count; ++i) {
    const w=profile(i*step-1e-14,(i+1)*step+1e-14);
    const nextLow=angleLow+step*(1/w[1]-1e-10);
    const nextHigh=angleHigh+step*(1/w[0]+1e-10);
    const low=Math.max(0,angleLow-2e-9);
    const high=Math.min(halfPi,nextHigh+2e-9);
    loSin[i]=Math.max(0,sin(low)-2e-12);
    hiSin[i]=Math.min(1,sin(high)+2e-12);
    loCos[i]=Math.max(0,sin(halfPi-high)-2e-12);
    hiCos[i]=Math.min(1,sin(halfPi-low)+2e-12);
    q[i]=w;
    meanW+=step*w[1];
    angleLow=nextLow; angleHigh=nextHigh;
  }
  let xLower=0,xUpper=0,yLower=0,yUpper=0,radius=0;
  const left=[],right=[];
  for (let i=count-1;i>=0;--i) {
    left[i]=xLower;
    xLower+=step*loSin[i];
    xUpper+=step*hiSin[i];
    right[i]=xUpper;
  }
  const maximum=(a,b)=>Math.max(Math.abs(a),Math.abs(b));
  for (let i=0;i<count;++i) {
    const w=q[i];
    const kLow=1-Math.pow(.06627*w[1],2);
    const kHigh=1-Math.pow(.06621*w[0],2);
    const k=Math.sqrt(kLow),K=Math.sqrt(kHigh);
    if (Math.abs(k*k-kLow)>2e-15 || Math.abs(K*K-kHigh)>2e-15) throw Error('square root');
    const Y=yUpper+step*hiCos[i];
    const xMax=maximum(1.05894*left[i]-.3031*K*hiCos[i],1.059*right[i]-.303*k*loCos[i])+2e-9;
    const yMax=maximum(1.05894*yLower-.3031*K*hiSin[i],1.059*Y-.303*k*loSin[i])+2e-9;
    radius=Math.max(radius,Math.sqrt(xMax*xMax+yMax*yMax)+1e-9);
    yLower+=step*loCos[i]; yUpper=Y;
  }
  return {radius, integralW:4*meanW+2e-8};
}
if(require.main===module){
  const result=initialBounds();
  console.log(result);
  if(result.radius>=1.164 || result.integralW>=22.44)process.exitCode=1;
}
module.exports={initialBounds};
