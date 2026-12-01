'use strict';
const J=require('./3f95_short_waist_d2_temporal_outer_angle.cjs');
const I=require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs').interval;

function packed(R,M,coefficients) {
  if(coefficients.length!==(R-3)*M||!coefficients.every(Number.isFinite))throw Error('wrong outer angle');
  const c=Array((4*R-3)*(2*M+1)).fill(0);
  for(let i=0;i<R-3;i++)for(let k=1;k<=M;k++)c[(3*R+i)*(2*M+1)+M+k]=coefficients[i*M+k-1];
  // A meridian coordinate of zero is independent of this positive normalization.
  return {R:4*R,M,c,length:1};
}
function chartFor(old,outer,reference) {
  if(reference.q[1]<=I.down(.75*reference.Q[0]))return old;
  if(reference.q[0]>=old.normalizationRange[1])return outer;
  // Split the radial interval until one of the two separated supports is selected.
  return null;
}
function operator(R,M,a,b,Qlow,fmax) {
  if(!(Qlow>0&&fmax>0)||a.length!==(R-3)*M||b.length!==a.length)throw Error('incompatible interval controls');
  const count=R-3, row=i=> Array.from({length:M},(_,k)=>i<0||i>=count?I.zero:I.sub(I.c(a[i*M+k]),I.c(b[i*M+k])));
  let mq=0,mu=0,prior=row(-1);
  for(let i=0;i<=count;i++){
    const next=row(i);let dq=0,du=0;
    for(let k=0;k<M;k++){dq=I.ua(dq,I.abs(I.sub(next[k],prior[k])));du=I.ua(du,I.um(k+1,I.abs(next[k])));}
    mq=Math.max(mq,dq);mu=Math.max(mu,du);prior=next;
  }
  const q=I.um(fmax,I.um(I.up(4*R/Qlow),mq));
  return {q,u:mu,op:I.norm([q,mu])};
}
function endpointCone(R,M,a,b,Qlow,fmax,oldSigma,physicalSquared,vertexError) {
  const zero=a.map(()=>0);
  const first=operator(R,M,a,zero,Qlow,fmax),last=operator(R,M,b,zero,Qlow,fmax);
  const sigma=Math.min(oldSigma,I.down(1-Math.max(first.op,last.op)));
  if(!(sigma>0))throw Error('unpaid material singular bound');
  const difference=operator(R,M,a,b,Qlow,fmax);
  const inverse=I.up(1/I.down(sigma*sigma));
  const upper=I.um(.25,I.um(inverse,I.um(I.ua(1,vertexError),I.um(difference.op,difference.op))));
  const lower=I.um(.25,I.um(inverse,physicalSquared));
  return {first,last,difference,sigma,upper,lower,error:I.ua(vertexError,Math.max(upper,lower))};
}
function fixture(){
  const R=9,M=4,Q=2.8,f=1.8,a=Array.from({length:(R-3)*M},(_,i)=>.0007*Math.sin(i+1));
  const b=a.map((_,i)=>.0004*Math.cos(i-2)),diff=operator(R,M,a,b,Q,f),full=packed(R,M,a);
  let max=0,maxEmbedding=0;
  for(let i=0;i<=109;i++)for(let j=0;j<67;j++){
    const q=Q*i/109,u=2*Math.PI*(j+.37)/67,s=J.basis(R,M,Q,q,u,f);
    let x=0,y=0,local=0,global=0;
    for(let l=0;l<s.ids.length;l++){const v=a[s.ids[l]]-b[s.ids[l]];x+=s.a[l]*v;y+=s.b[l]*v;}
    const cubic=t=>{t=Math.abs(t);return t>=2?0:t>=1?(2-t)**3/6:2/3-t*t+.5*t**3;};
    for(let r=0;r<R-3;r++)for(let k=1;k<=M;k++)local+=a[r*M+k-1]*cubic(4*R*q/Q-3*R-r-2)*Math.sin(k*u);
    for(let r=0;r<full.R-3;r++)for(let k=1;k<=M;k++)global+=full.c[r*(2*M+1)+M+k]*cubic(full.R*q/Q-r-2)*Math.sin(k*u);
    max=Math.max(max,Math.hypot(x,y));maxEmbedding=Math.max(maxEmbedding,Math.abs(local-global));
  }
  if(max>diff.op||maxEmbedding>3e-16)throw Error('mismatched whole-meridian angular representation');
  return {observed:max,certified:diff.op,maxEmbedding};
}
module.exports={packed,chartFor,operator,endpointCone,fixture};
