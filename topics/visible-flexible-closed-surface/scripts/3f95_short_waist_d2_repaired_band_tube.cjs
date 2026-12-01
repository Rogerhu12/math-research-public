'use strict';

const prefix=require('./3f95_root_material_margin_d2_prefix.cjs');
const observer=require('./3f95_r262_d2_planar_band_observe.cjs');
const uniform=require('./3f95_short_waist_d2_analytic_rim_uniform_bounds.cjs');
const {up,dn,pt,add,sub,neg,mul,div,abs}=uniform.fp;
const plus=(a,b)=>up(a+b), times=(a,b)=>up(a*b), quot=(a,b)=>up(a/b);
function norm(v) {return up(Math.sqrt(v.reduce((s,x)=>plus(s,times(x,x)),0)));}

// Each vector here is a Hermite scalar polynomial with literal endpoint data.
// Use differences about the same zero constant to avoid loss at small steps.
function secondJetBounds(body,cut) {
  const all=[0,0,0], grid=body.knots;
  for(let l=0;l<body.panels && grid[l]>=cut;l++) {
    const h=sub(pt(grid[l]),pt(grid[l+1])), sq=mul(h,h), totals=[[],[],[]];
    for(let ax=0;ax<3;ax++){
      const start=body.rows[l][ax],end=body.rows[l+1][ax];let A=0,B=0,C=0;
      for(let k=0;k<start[0].length;k++){
        const a=pt(start[0][k]),delta=sub(pt(end[0][k]),a);
        const b0=div(neg(mul(h,pt(start[1][k]))),pt(5));
        const b1=div(neg(mul(h,pt(end[1][k]))),pt(5));
        const c0=div(mul(sq,pt(start[2][k])),pt(20));
        const c1=div(mul(sq,pt(end[2][k])),pt(20));
        const co=[pt(0),b0,add(add(b0,b0),c0),add(sub(delta,add(b1,b1)),c1),sub(delta,b1),delta];
        const d=co.slice(1).map((v,i)=>sub(v,co[i]));
        const dd=d.slice(1).map((v,i)=>sub(v,d[i]));
        A=plus(A,abs(div(mul(pt(20),pt(Math.max(...dd.map(abs)))),sq)));
        B=plus(B,abs(div(mul(pt(5*k),pt(Math.max(...d.map(abs)))),h)));
        C=plus(C,times(k*k,Math.max(...co.map(v=>abs(add(v,a))))));
      }
      [A,B,C].forEach((x,j)=>totals[j].push(x));
    }
    all.forEach((_,j)=>all[j]=Math.max(all[j],norm(totals[j])));
  }
  return all;
}
function tube(body) {
  const base=uniform.gramBound(body), e=uniform.bound(body,256,4,true);
  const [p,u,a,au,uu,auu]=e.maxima, width=base.width, old=base.originalR443Upper;
  const w=dn(133/80), f=dn(28/25), d1=5e-16;
  // |H0''| <= 6: the extrema are attained at (3 +/- sqrt(3))/6.
  // |h2''| and |h1''| follow by closed-interval polynomial substitution.
  let dd2=0,dd1=0;
  for(let i=0;i<1024;i++){
    const x=[i/1024,(i+1)/1024],x2=mul(x,x);
    dd2=Math.max(dd2,abs(mul(x,add(sub(pt(3),mul(pt(12),x)),mul(pt(10),x2)))));
    dd1=Math.max(dd1,abs(mul(x,sub(add(pt(-24),mul(pt(84),x)),mul(pt(60),x2)))));
  }
  const second=[plus(plus(quot(times(6,p),width*width),times(dd2,a)),quot(times(dd1,d1),width)),
    plus(quot(times(15/8,u),width),times(times(width,base.d2),au)),
    plus(uu,times(times(width*width,base.b2),auu))];
  const operator=x=>plus(plus(quot(x[0],dn(w*w)),quot(times(2,x[1]),dn(w*f))),quot(x[2],dn(f*f)));
  const oldHess=secondJetBounds(body,1-width);
  const eta=base.frameError, oldFrame=up(Math.sqrt(plus(1,old)));
  const cross=plus(times(times(2,oldFrame),eta),times(eta,eta));
  const normal=quot(times(2,cross),dn(1-old));
  const denom=dn(1-base.repairedWholeAnnulusUpper);
  const num=plus(plus(times(up(2.58),plus(1,old)),times(normal,operator(oldHess))),operator(second));
  const curvature=quot(num,denom);
  // h1=-4x^3+7x^4-3x^5 has magnitude <=14 on the unit interval.
  const displacement=plus(plus(p,times(times(width*width,base.b2),a)),times(14*width,d1));
  const diameter=plus(3.779647747481611,times(2,displacement));
  const radial=dn(.99744-displacement);
  // On both parent hemispheres |P|<=D/2 by central symmetry.
  const support=dn(.97785-plus(displacement,times(3.779647747481611/2,normal)));
  if(!(curvature<2.59 && up(.385*curvature)<1 && radial>0 && support>0))throw Error('open tube unresolved');
  return {coeff:prefix.registered,width,traceDifference:e.maxima,oldHess,second,
    oldHessBound:operator(oldHess),HessChange:operator(second),normalDifference:normal,
    curvature,displacement,diameter,radialOffsetLower:radial,
    projectedNormalSupportLower:support,radius:.385,wholeGram:base.repairedWholeAnnulusUpper};
}
module.exports={tube,secondJetBounds};
if(require.main===module) {
  const body=prefix.build();if(observer.coefficientDigest(body)!==prefix.registered)throw Error('band identity');
  console.log(JSON.stringify(tube(body)));
}
