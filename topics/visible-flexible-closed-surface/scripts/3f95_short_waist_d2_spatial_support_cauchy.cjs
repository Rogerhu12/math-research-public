'use strict';

const rim=require('./3f95_short_waist_d2_spatial_support_equators.cjs');
const original=require('./3f95_short_waist_d2_periodic_cauchy_positions.cjs');
const field=require('./3f95_r262_d2_planar_band_field.cjs');
const observer=require('./3f95_r262_d2_planar_band_observe.cjs');

function build(a,n=96,radial=112,end=.7,cut=n/2-1,nativeKnots=null) {
  if(!(n%4===0&&n>=16&&radial>=2&&end>0&&end<1&&cut<n/2&&cut>=2))
    throw Error('physical Cauchy resolution');
  if(nativeKnots && (nativeKnots.length!==radial+1 || nativeKnots[0]!==1 || nativeKnots.at(-1)!==end || nativeKnots.some((v,i)=>i && !(v<nativeKnots[i-1]))))throw Error('original knot partition');
  const table=Array.from({length:cut+1},(_,k)=>Array.from({length:n},(_,j)=>{
    const u=2*Math.PI*k*j/n, w=(k===0?1:2)/n;
    return [w*Math.cos(u),w*Math.sin(u)];
  }));
  const midpointS=7.057714133507512, state0=rim.frameState(n,a,[0,midpointS]);
  let state=state0, v=1;
  const knots=[],metricState=[], rows=[], rhs=original.field(n,original.derivative(n));
  for(let i=0;i<=radial;i++){
    const x=nativeKnots ? nativeKnots[i] : i===radial?end:1+(end-1)*i/radial;
    if(i)state=original.rk(v,state,x-v,rhs);v=x;
    if(!state.every(Number.isFinite))throw Error('nonfinite Gauss-Codazzi continuation');
    let lo=Infinity;for(let j=0;j<n;j++)lo=Math.min(lo,state[2+n+j]);if(!(lo>.01))throw Error('transverse normal curvature loss');
    knots.push(v);metricState.push([state[0],state[1]]);
    const g=original.metric(v,state[0],state[1]);
    rows.push([0,1,2].map(axis=>[0,1,2].map(order=>{
      const obs=new Float64Array(n);
      for(let j=0;j<n;j++){
        const m=state[2+j],II=(g.K+m*m)/state[2+n+j],idx=2+(2+axis)*n+j;
        const p=state[idx],e1=state[idx+3*n],normal=state[idx+9*n];
        obs[j]=order===0?p:order===1?g.w*e1:g.wv*e1+g.w*g.w*II*normal;
      }
      return table.map(tr=>obs.reduce((sum,val,j)=>sum+val*tr[j][axis===1?1:0],0));
    })));
  }
  return {a,c:rim.coeff,n,panels:radial,end,knots,metricState,rows,cut};
}
// Replace the first radial endpoint by the actual analytic all-angle trace.
// Each column b is its true b-th material derivative, including mixed traces.
function repair(body,v,u,width=1/8) {
  const zero=()=>Array.from({length:6},()=>[0,0,0]);if(v<=1-width)return zero();
  const A=rim.trace(u,body.a),raw=body.rows[0].map(axis=>axis.map(co=>co.slice()));
  const old=[0,1,2].map(j=>[0,1,2].map(b=>raw.map((axis,d)=>axis[j].reduce((s,c,k)=>{
    const x=k*u+b*Math.PI/2;return s+c*k**b*(d===1?Math.sin(x):Math.cos(x));},0))));
  const t=(v-1+width)/width;
  return [[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]].map(([j,b])=>{
    const w=field.radialWeights(t,j,width).slice(3);
    return [0,1,2].map(d=>w.reduce((s,c,l)=>s+c*(A[l][b][d]-old[l][b][d]),0));
  });
}
function observe(body,angles=256,radialFactor=2,shift=.37,width=Math.min(1/8,1-body.end)) {
  if ((angles&(angles-1))!==0 || angles<=2*body.cut)throw Error('independent FFT grid');
  const cache=Array.from({length:angles},(_,i)=>{
    const u=2*Math.PI*(i+shift)/angles,A=rim.trace(u,body.a);
    const r=body.rows[0];
    return A.map((row,j)=>row.map((entry,b)=>entry.map((v,d)=>v-r[d][j].reduce((s,c,k)=>{
      const x=k*u+b*Math.PI/2;return s+c*k**b*(d===1?Math.sin(x):Math.cos(x));},0))));
  });
  let Gmax=0,Kmax=0,rmax=0,gs,ks;
  const pairs=[[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]],dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);
  if (!(width>0 && width<=1-body.end))throw Error('correction width');
  const prefixes=[];
  for(let l=0;l<body.panels;l++)for(let j=l?1:0;j<=radialFactor;j++){
    const t=j/radialFactor,v=body.knots[l]+t*(body.knots[l+1]-body.knots[l]),g=field.target(body,l,t);
    const coords=observer.radialSix(body,l,t,angles,2*Math.PI*shift/angles);
    const wh=v>1-width?[0,1,2].map(o=>field.radialWeights((v-1+width)/width,o,width).slice(3)):null;
    for(let i=0;i<angles;i++){
      const [p,V,U,A,B,C]=pairs.map(([o,b],k)=>coords[k].map((d,id)=>d[i]+(wh?
        wh[o].reduce((s,c,l)=>s+c*cache[i][l][b][id],0):0)));
      const e=dot(V,V),ff=dot(V,U),gg=dot(U,U),x=e/g.w**2-1,y=gg/g.f**2-1,z=ff/(g.w*g.f);
      const gram=(Math.abs(x+y)+Math.hypot(x-y,2*z))/2;
      const det=e*gg-ff*ff,h=Math.sqrt(det),normal=[V[1]*U[2]-V[2]*U[1],V[2]*U[0]-V[0]*U[2],V[0]*U[1]-V[1]*U[0]].map(x=>x/h);
      const a=dot(normal,A),b=dot(normal,B),c=dot(normal,C),tr=(gg*a-2*ff*b+e*c)/det;
      const cur=(Math.abs(tr)+Math.sqrt(Math.max(0,tr*tr-4*(a*c-b*b)/det)))/2;
      if(gram>Gmax){Gmax=gram;gs=[v,i];}if(cur>Kmax){Kmax=cur;ks=[v,i];}
      rmax=Math.max(rmax,2*Math.hypot(...p));
    }
    if(j===radialFactor && (l+1)%12===0)prefixes.push({cells:l+1,end:v,gram:Gmax,curvature:Kmax,twiceMaxRadius:rmax});
  }
  return {a:body.a,prefixes,angles,radialFactor,shift,n:body.n,panels:body.panels,end:body.end,cut:body.cut,
    gram:Gmax,curvature:Kmax,twiceMaxRadius:rmax,gramSite:gs,curvatureSite:ks,
    coefficientSHA:observer.coefficientDigest(body)};
}
module.exports={build,repair,observe};
if(require.main===module){
  const body=build(Number(process.argv[2]||.006),Number(process.argv[3]||64),Number(process.argv[4]||80),Number(process.argv[5]||.7));
  console.log(JSON.stringify(observe(body,Number(process.argv[6]||128),Number(process.argv[7]||2))));
}
