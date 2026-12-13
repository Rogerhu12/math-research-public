'use strict';

const path = require('node:path');
const base = require('./r940_construct_the_two_exact_deep_blind_cap_spheres_with_two_same_signed_hard_disks.js');

const {b, p, h, H, B} = base.info;
const tipAngle = Math.PI / 2 - 1e-5;
const sineMax = Math.sin(tipAngle);
const smoothing = 1e-6;
const duration = b * tipAngle;
const end = duration + 2 * smoothing;
const arm = base.bend(b, tipAngle, smoothing, 160);
const terminal = arm.at(-1);

function angle(x) {
  if(x<=2*smoothing)return x*x/(4*b*smoothing);
  if(x<=duration)return (x-smoothing)/b;
  return tipAngle-(end-x)**2/(4*b*smoothing);
}

function integrate(f, x, y, tol=2e-12) {
  const m=(x+y)/2, fx=f(x), fm=f(m), fy=f(y);
  function refine(l, r, a, midValue, z, whole, budget, depth) {
    const mid=(l+r)/2, q1=f((l+mid)/2), q2=f((mid+r)/2);
    const first=(mid-l)*(a+4*q1+midValue)/6;
    const second=(r-mid)*(midValue+4*q2+z)/6;
    const err=first+second-whole;
    if(depth===0 || Math.abs(err)<=15*budget)return first+second+err/15;
    return refine(l,mid,a,q1,midValue,first,budget/2,depth-1) +
           refine(mid,r,midValue,q2,z,second,budget/2,depth-1);
  }
  return refine(x,y,fx,fm,fy,(y-x)*(fx+4*fm+fy)/6,tol,24);
}

function blindRows(time, depth=h, preserveBothLengths=true, bumpSign=1) {
  if(!(time>=0 && time<=1))throw Error('time must lie in [0,1]');
  const k=1-2*time, q=2*Math.sqrt(time*(1-time));
  const pipe=(depth-2*terminal.z)/sineMax;
  if(pipe<0)throw Error("depth does not accommodate both rounded bends");
  const outer=p+2*terminal.r+pipe*Math.cos(tipAngle);
  const result=[[outer,0,0]];
  let height=0, phase=0;
  // Follow the true generator from its fixed rim inward. Rates use endpoint
  // arclength; hypot evaluates sqrt(1-k^2 sin^2 alpha) near a steep wall.
  function rates(a,r) {
    const sn=Math.sin(a), cs=Math.cos(a);
    const den=Math.hypot(cs,q*sn);
    return [-k*sn*cs/den,preserveBothLengths?q*sn/(r*den):0];
  }
  function step(ds, rEnd, sample) {
    height+=integrate(v=>sample(v)[0],0,ds);
    if(preserveBothLengths)phase+=integrate(v=>sample(v)[1],0,ds);
    result.push([rEnd,height,phase]);
  }
  function bendSegment(left,right,returning) {
    const ds=right.s-left.s;
    const midRadius=(u)=>{
      // Cubic Hermite interpolation of the numerical radius at mesh stations.
      const v=(u-left.s)/ds;
      return (1-v)**2*((1+2*v)*left.r+v*ds*Math.cos(left.t)) +
             v*v*((3-2*v)*right.r-(1-v)*ds*Math.cos(right.t));
    };
    const bounds=returning?p+left.r:outer-right.r;
    step(ds,bounds,v=>{
      const u=returning?right.s-v:left.s+v;
      return rates(angle(u),returning?p+midRadius(u):outer-midRadius(u));
    });
  }
  for(let i=0;i+1<arm.length;i++)bendSegment(arm[i],arm[i+1],false);
  const start=outer-terminal.r, cs=Math.cos(tipAngle);
  // The long straight wall is physically sampled, since it can carry twist.
  for(let j=0;j<64;j++) {
    const ds=pipe/64, r0=start-cs*j*ds;
    step(ds,r0-cs*ds,v=>rates(tipAngle,r0-cs*v));
  }
  for(let i=arm.length-2;i>=0;i--)bendSegment(arm[i],arm[i+1],true);
  for(let j=1;j<=48;j++) {
    const radius=p*(1-j/48);
    result.push([radius,height+bumpSign*base.patch(radius),phase]);
  }
  return result;
}

function state(time, preserveBothLengths=true) {
  return base.meridian(-1,true).concat(blindRows(time,h,preserveBothLengths).slice(1));
}

const areaUpper=2*Math.PI*B*(2*(B-b)+H+Math.PI*b+1 +
  p+2*(duration+2*smoothing)+h/sineMax+.001);
const volumeSlopeLower=Math.PI*b*((p+b*sineMax)**2*sineMax**2 +
                                b*b*sineMax**4/6);
const chordSlopeLower=b*sineMax*sineMax;
const midpointAreaUpper=2*Math.PI*(B-b)**2+2*Math.PI*B*(H-2*b)+
  2*Math.PI**2*(B-b)*b+4*Math.PI*b*b+1e-7;
const straightLengthLower=(h-2*b*(1-Math.cos(tipAngle))-8*smoothing)/sineMax;
const areaLossLower=4*Math.PI*b*(p+b*sineMax)*(tipAngle-sineMax)+
  2*Math.PI*(p+b*sineMax)*straightLengthLower*(1-Math.cos(tipAngle));
const metricErrorLower=areaLossLower/(2*midpointAreaUpper+areaLossLower);
if(require.main===module) {
  console.log(JSON.stringify({...base.info,areaUpper,volumeSlopeLower,chordSlopeLower,
    midpointAreaUpper,areaLossLower,metricErrorLower,midpointShear:sineMax,signMassDifference:2*Math.PI*(1-Math.cos(tipAngle))}));
  if(process.argv.length>=4)base.writeObj(path.resolve(process.argv[3]),state(Number(process.argv[2])));
}
module.exports={state,blindRows,areaUpper,volumeSlopeLower,chordSlopeLower};
