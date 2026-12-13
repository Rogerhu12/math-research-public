'use strict';

const {certifyCurrentMetric, input} = require('./r940_change_the_initial_screw_pitch_and_the_physical_meridian_after_the_four_ball_failure.js');

// All curvatures and all material coordinates here are those of this input.
// The original .92 curvature radius was verified separately on the same front.
function priceLiftedReturn(base, options = {}) {
  if (!base.defined) throw Error('The physical screw frequency has not been certified.');
  const {I,Q,one,zero,pi,add,sub,neg,mul,div,sq,scale,root} = base.g;
  const {evaluate,extrema} = base.analytic;
  const wall=div(one,Q(options.radiusNumerator||885,1000));
  const oldWall=div(one,Q(92,100));
  const maxPitch=Q(Math.max(Math.abs(input.h0),Math.abs(input.h1)),1000);
  const maxPitch2=sq(maxPitch);
  const maxIncrement=Q(options.incrementNumerator||4,1);
  const heightBins=options.heightBins||16;
  const incrementBins=options.incrementBins||32;
  const maximumDepth=options.maximumDepth||18;
  const heightCache=new Map();
  const sectionCache=new Map();
  function timePoint(t) {
    if (!heightCache.has(t)) {
      const h=mul(maxPitch,root(I(t)));
      heightCache.set(t,{H:mul(maxPitch2,I(t)),Y:sq(extrema(h).omega)});
    }
    return heightCache.get(t);
  }
  function section(l,h) {
    const key=l+' '+h;
    if (sectionCache.has(key)) return sectionCache.get(key);
    const box=evaluate([l,h]);
    const J=sq(box.j),u=div(sq(box.jp),box.K);
    const K=neg(div(sub(box.jpp,scale(div(mul(box.Kp,box.jp),box.K),.5)),mul(box.K,box.j)));
    let lower=Infinity,upper=-Infinity;
    for (let g=0;g<incrementBins;g++) {
      const inc=mul(maxIncrement,[Q(g,incrementBins)[0],Q(g+1,incrementBins)[1]]);
      const den=add(J,inc);
      const value=sub(div(mul(J,K),den),div(mul(inc,u),sq(den)));
      lower=Math.min(lower,value[0]);upper=Math.max(upper,value[1]);
    }
    const entry={J,u,K,gauss:[lower,upper]};
    sectionCache.set(key,entry);
    return entry;
  }
  let visited=0,propagated=0,direct=0,remaining=0;
  const firstFailures=[];
  const stack=[];
  for (let i=0;i<64;i++) for (let t=0;t<heightBins;t++) {
    stack.push([mul(pi,Q(2*i-64,64))[0],mul(pi,Q(2*i+2-64,64))[1],t/heightBins,(t+1)/heightBins,0]);
  }
  while (stack.length) {
    const [lo,hi,t0,t1,depth]=stack.pop();
    visited++;
    const {J,u,K,gauss}=section(lo,hi);
    const oldTraceBound=add(oldWall,div(K,oldWall));
    const newBound=add(wall,div(gauss,wall));
    if (gauss[1]<sq(wall)[0] && newBound[0]>oldTraceBound[1]) {
      propagated++;
      continue;
    }
    const start=timePoint(t0),end=timePoint(t1);
    const T=[start.H[0],end.H[1]],Y=[start.Y[0],end.Y[1]];
    const discriminant=sub(mul(Y,sub(J,T)),mul(J,u));
    const numerator=add(sub(mul(J,K),u),Y);
    if (gauss[1]<sq(wall)[0] && newBound[0]>0 && discriminant[0]>0
        && sub(mul(sq(newBound),discriminant),sq(numerator))[0]>0) {
      direct++;
      continue;
    }
    if (depth>=maximumDepth) {
      remaining++;
      if (firstFailures.length<5) firstFailures.push({lo,hi,t0,t1});
      continue;
    }
    if (hi-lo>t1-t0) {
      const m=(lo+hi)/2;
      stack.push([lo,m,t0,t1,depth+1],[m,hi,t0,t1,depth+1]);
    } else {
      const m=(t0+t1)/2;
      stack.push([lo,hi,t0,m,depth+1],[lo,hi,m,t1,depth+1]);
    }
  }
  return {visited,propagated,direct,remaining,firstFailures};
}
if (require.main===module) {
  const base=certifyCurrentMetric(input,1024,128);
  const result=priceLiftedReturn(base);
  console.log(JSON.stringify(result));
  if (result.remaining) throw Error('Incomplete joint bound.');
}
module.exports={priceLiftedReturn};
