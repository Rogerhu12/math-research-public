'use strict';

// The test uses material angle xi+h in chart 5. Only the additional
// time-dependent displacement survives the subtraction of body derivatives.
function table(I,n,M) {
  const circle=I.trig(n),m=n/2+1,cs=[],sn=[];
  let err=0;
  for(let k=0;k<=M;k++) {
    const a=new Float64Array(m),b=new Float64Array(m);
    for(let j=0;j<m;j++) {
      const [c,s]=circle[k*j%n];
      a[j]=(c[0]+c[1])/2;b[j]=(s[0]+s[1])/2;
      err=Math.max(err,I.up(c[1]-c[0]),I.up(s[1]-s[0]));
    }
    cs.push(a);sn.push(b);
  }
  return {n,m,cs,sn,err};
}

function lower(I,v,u,G,p,q) {
  const ray=I.sum(...v.map((x,i)=>{
    const z=I.add(I.scale(p,x),I.scale(q,u[i]));
    const d=Math.max(0,z[0],-z[1]);
    return I.mul(I.c(d),I.c(d));
  }));
  const denom=I.scale(8,I.add(I.mul(I.c(p),I.c(p)),I.mul(G,I.mul(I.c(q),I.c(q)))));
  if(!(denom[0]>0))throw Error('invalid material ray');
  return Math.max(0,I.down(ray[0]/denom[1]));
}

function probe(I,v,u,G) {
  // Floating operations select a literal material direction; lower() alone
  // computes its certified value using the complete interval columns.
  const mid=x=>(x[0]+x[1])/2, f=Math.sqrt(mid(G));
  const a=v.map(mid),b=u.map(x=>mid(x)/f),dot=(s,t)=>s.reduce((z,x,i)=>z+x*t[i],0);
  const h=Math.atan2(2*dot(a,b),dot(a,a)-dot(b,b))/2;
  const rays=[[1,0],[0,1],[Math.cos(h),Math.sin(h)/f]];
  return rays.reduce((best,[p,q])=>{
    const value=lower(I,v,u,G,p,q);
    return value>best.value?{value,p,q}:best;
  },{value:0,p:1,q:0});
}

function run(manifest,n=256,nr=48) {
  const fs=require('node:fs');
  const selected=require('./3f95_short_waist_d2_frozen_first_temporal_vertex.cjs');
  const temporal=require('./3f95_short_waist_d2_independent_phase_positions.cjs');
  const I=require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs').interval;
  const G=require('./3f95_short_waist_d2_marked_meridian_complete_gram.cjs').geometry;
  const R=require('./3f95_short_waist_d2_complete_meridian_reference.cjs');
  const arc=require('./3f95_short_waist_d2_complete_meridian_taylor_arclength.cjs');
  if(!Number.isSafeInteger(n)||n<32||n>16384||n%4||
     !Number.isSafeInteger(nr)||nr<1||nr>8192) throw Error('invalid site count');
  const g=JSON.parse(fs.readFileSync(manifest));
  temporal.validate(g);
  if(g.sha!==selected.carrier||g.ids[0]!==selected.first||
     g.origin!==selected.parent||g.previousStatic!==selected.parent||
     g.controls.length!==3||g.R!==40||g.M!==11)throw Error('different temporal controls');
  arc.install(256);
  const T=table(I,n,g.M),tab=R.table(1,256,true,true);
  const cut=R.asNumber(R.table(.5564285714285715,256,true,true).Q);
  const best=[{value:0},{value:0}];
  for(let j=0;j<=nr;j++) {
    const t=.56+.44*j/nr,z=R.lookup(tab,5,t,t);
    if(!(z.q[0]>cut[1]))throw Error('registration may move this material point');
    const rows=g.controls.map(c=>G.evaluateGroups(G.groupPolynomials(
      [{R:g.R,M:g.M,c,inner_equator_free:true}],z,false),T));
    for(let i=0;i<2;i++)for(let k=0;k<T.m;k++) {
      const diff=d=>rows[i].map((axis,a)=>I.sub(rows[i+1][a][d][k],axis[d][k]));
      const result=probe(I,diff(1),diff(2),z.g);
      if(result.value>best[i].value)best[i]={...result,chart:5,t,angularIndex:k,n,pair:i};
    }
  }
  return {field:g.sha,ids:g.ids,n,nr,pairs:best,lower:Math.max(...best.map(r=>r.value))};
}

module.exports={lower,probe,run};
if(require.main===module) {
  const [file,n='256',nr='48']=process.argv.slice(2);
  if(!file)throw Error('usage: THREE_VERTEX_MANIFEST [ANGLE_COUNT RADIAL_INTERVALS]');
  console.log(JSON.stringify(run(file,Number(n),Number(nr))));
}
