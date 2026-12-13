'use strict';

// A sampled meridian is returned from the bottom pole to the top pole.
// With an argument, write one triangulated OBJ per physical endpoint.
const fs = require('node:fs');
const path = require('node:path');
const b = 1.003, p = .10, w = .03, h = 6.57, H = h + 2.05;
const B = p + 3*b + w, a = B-b, P = .05, eta = 1e-9;

function bend(radius, angle, smoothing, count) {
  // Box convolution of slope clipped between zero and angle.
  const duration = radius * angle;
  const end = duration + 2*smoothing;
  function primitive(x) {
    if (x <= 0) return 0;
    if (x < duration) return x*x/(2*radius);
    return angle*(x-duration/2);
  }
  function theta(s) {
    if (s <= 0) return 0;
    if (s >= end) return angle;
    // The two edge quadratics avoid cancellation in a small box difference.
    if (s < 2*smoothing) return primitive(s)/(2*smoothing);
    if (s > duration) return angle - primitive(end-s)/(2*smoothing);
    return (s-smoothing)/radius;
  }
  const cells = [0, 2*smoothing, duration, end];
  let r=0, z=0;
  const out=[{r,z,t:0,s:0}];
  for (let j=1;j<cells.length;j++) {
    const steps = j===2 ? count : 4;
    const ds = (cells[j]-cells[j-1])/steps;
    for(let i=0;i<steps;i++) {
      const s = cells[j-1]+i*ds;
      const t0 = theta(s), tm = theta(s+ds/2), t1 = theta(s+ds);
      r += ds*(Math.cos(t0)+4*Math.cos(tm)+Math.cos(t1))/6;
      z += ds*(Math.sin(t0)+4*Math.sin(tm)+Math.sin(t1))/6;
      out.push({r,z,t:t1,s:s+ds});
    }
  }
  return out;
}
function patch(r) { return eta*Math.max(0,1-(r/P)**2)**3; }
function meridian(sign, outerOnly=false) {
  const s = 1e-6, T = Math.PI/2-1e-5;
  const arm=bend(b,T,s,160), m=arm.at(-1);
  const v=(h-2*m.z)/Math.sin(T), av=p+2*m.r+v*Math.cos(T);
  const core=bend(.0001,Math.PI/2,1e-9,40), c=core.at(-1);
  const start=a-c.r, zb=-H+b, zt=-b;
  const profile=[];
  function point(r,z) {
    const prev=profile.at(-1);
    if(!prev || Math.hypot(r-prev[0],z-prev[1])>1e-12)profile.push([r,z]);
  }
  function graph(left,right,fn,steps) {
    for(let i=0;i<=steps;i++){const r=left+(right-left)*i/steps;point(r,fn(r));}
  }
  graph(0,P,r=>-H-patch(r),24);
  point(start,-H);
  for(const q of core)point(start+q.r+b*Math.sin(q.t),zb+q.z-b*Math.cos(q.t));
  for(const q of core.slice().reverse())point(start+q.r+b*Math.sin(q.t),zt-q.z+b*Math.cos(q.t));
  point(av,0);
  if(outerOnly)return profile;
  // Walk the blind cap from its outer planar annulus towards the moving floor.
  for(const q of arm)point(av-q.r,sign*q.z);
  for(const q of arm.slice().reverse())point(p+q.r,sign*(h-q.z));
  graph(p,0,r=>sign*h+patch(r),48);
  return profile;
}
function writeObj(file, profile, angularCount=96) {
  const lines=[],rings=[];
  let id=1;
  for(const [r,z,phase=0] of profile) {
    let ring=[];
    for(let j=0;j<(r<1e-13?1:angularCount);j++) {
      const t=phase+2*Math.PI*j/angularCount;
      lines.push('v '+[r*Math.cos(t),r*Math.sin(t),z].map(x=>x.toFixed(9)).join(' '));
      ring.push(id++);
    }
    rings.push(ring);
  }
  for(let i=0;i+1<rings.length;i++) {
    const lo=rings[i],hi=rings[i+1];
    for(let j=0;j<angularCount;j++) {
      const k=(j+1)%angularCount;
      if(lo.length===1)lines.push('f '+[lo[0],hi[k],hi[j]].join(' '));
      else if(hi.length===1)lines.push('f '+[lo[j],lo[k],hi[0]].join(' '));
      else {
        lines.push('f '+[lo[j],lo[k],hi[k]].join(' '));
        lines.push('f '+[lo[j],hi[k],hi[j]].join(' '));
      }
    }
  }
  fs.writeFileSync(file,lines.join('\n')+'\n');
}
const diameterBound=2*b+Math.hypot(2*a,H-2*b)+2*eta;
const info={b,p,w,h,H,B,diameterBound,markedRatioLower:h/diameterBound,
  unmarkedRatioLower:(H+h-diameterBound)/(2*diameterBound),tube:1.001};
if(require.main===module) {
  console.log(JSON.stringify(info));
  if(process.argv[2]) {
    fs.mkdirSync(process.argv[2],{recursive:true});
    for(const sign of [-1,1])
      writeObj(path.join(process.argv[2],sign<0?'deep-inward.obj':'deep-outward.obj'),meridian(sign));
  }
}
module.exports={info,meridian,bend,patch,writeObj};
