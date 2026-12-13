'use strict';

const fs = require('node:fs');
const base = require('./r940_construct_the_two_exact_deep_blind_cap_spheres_with_two_same_signed_hard_disks.js');
const {blindRows} = require('./r940_move_the_two_deep_hard_disks_continuously_with_an_ordered_full_normal_tube.js');

const b=1.003, a=2.15, H=7.45, upperDepth=5.4, lowerDepth=2.04;
const offset=.02, p=.1, smoothing=1e-6, tilt=Math.PI/2-1e-5;
const shoulder=base.bend(.0001,Math.PI/2,1e-9,40);
const plateRadius=a-shoulder.at(-1).r;

function profile(time) {
  const rows=[];
  function put(r,z,cx,phase=0) {
    const prev=rows.at(-1);
    if(!prev || Math.hypot(r-prev.r,z-prev.z,cx-prev.cx,phase-prev.phase)>1e-13)
      rows.push({r,z,cx,phase});
  }
  const south=blindRows(time,lowerDepth,true,-1).reverse();
  const north=blindRows(time,upperDepth,true,1);
  for(const [r,z,phase] of south)put(r,z-H,-offset,phase);
  function join(a0,c0,a1,c1,z) {
    for(let j=0;j<=12;j++) {
      const t=j/12;
      put((1-t)*a0+t*a1,z,(1-t)*c0+t*c1);
    }
  }
  join(south.at(-1)[0],-offset,plateRadius,0,-H);
  for(const q of shoulder)put(plateRadius+q.r+b*Math.sin(q.t),-H+b+q.z-b*Math.cos(q.t),0);
  for(const q of shoulder.slice().reverse())put(plateRadius+q.r+b*Math.sin(q.t),-b-q.z+b*Math.cos(q.t),0);
  join(plateRadius,0,north[0][0],offset,0);
  for(const [r,z,phase] of north)put(r,z,offset,phase);
  return rows;
}

function mesh(time,angularCount=72) {
  const rows=profile(time), points=[], faces=[], rings=[];
  for(const row of rows) {
    const ring=[];
    for(let j=0;j<(row.r<1e-13?1:angularCount);j++) {
      const phi=row.phase+j*2*Math.PI/angularCount;
      points.push([row.cx+row.r*Math.cos(phi),row.r*Math.sin(phi),row.z]);
      ring.push(points.length);
    }
    rings.push(ring);
  }
  for(let i=1;i<rings.length;i++) {
    const lower=rings[i-1], upper=rings[i];
    for(let j=0;j<angularCount;j++) {
      const k=(j+1)%angularCount;
      if(lower.length===1)faces.push([lower[0],upper[k],upper[j]]);
      else if(upper.length===1)faces.push([lower[j],lower[k],upper[0]]);
      else faces.push([lower[j],lower[k],upper[k]],[lower[j],upper[k],upper[j]]);
    }
  }
  return {points,faces};
}

const delta=4*smoothing;
const radiusUpper=p+2*(b*Math.sin(tilt)+delta)+upperDepth/Math.tan(tilt);
const lowerInner=2*b+Math.hypot(a+offset+p,H+lowerDepth-2*b)+.00004;
const lowerOuter=b+Math.hypot(a+offset+radiusUpper-b,H)+.00004;
const shell=2*b+Math.hypot(2*a,H-2*b);
const insideLower=Math.hypot(2*radiusUpper,lowerDepth+2e-9);
const diameterUpper=Math.max(lowerInner,lowerOuter,shell,insideLower);
const horizontal=2.09-offset;
const initChordUpper=Math.hypot(horizontal,H-upperDepth+1e-9)+2e-12;
const finalChordLower=Math.hypot(horizontal,H+upperDepth)-2e-12;
const markedLower=(finalChordLower-initChordUpper)/2;
const info={shell,lowerInner,lowerOuter,insideLower,radiusUpper,diameterUpper,
  markedLower,markedRatio:markedLower/diameterUpper,
  hausdorffRatio:(finalChordLower-diameterUpper)/(2*diameterUpper),
  tube:1.001,ellipticMassPerBend:2*Math.PI*(1-Math.cos(tilt))};

if(require.main===module) {
  console.log(JSON.stringify(info));
  if(process.argv.length>=4) {
    const {points,faces}=mesh(Number(process.argv[2]));
    const lines=points.map(p=>'v '+p.map(z=>z.toFixed(9)).join(' '));
    for(const f of faces)lines.push('f '+f.join(' '));
    fs.writeFileSync(process.argv[3],lines.join('\n')+'\n');
  }
}
module.exports={profile,mesh,info};
