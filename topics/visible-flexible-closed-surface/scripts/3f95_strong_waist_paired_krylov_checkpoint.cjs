'use strict';
const N=require('./3f95_root_paired_full_normal.cjs');
function create(op,binding,warm,tolerance=1e-8){
 if(!binding||!(tolerance>0&&tolerance<1e-4))throw Error('missing problem binding or invalid tolerance');
 const x=warm?Float64Array.from(warm):new Float64Array(op.unknowns);
 if(x.length!==op.unknowns||!x.every(Number.isFinite))throw Error('invalid warm vector');
 const eq=Math.max(0,...op.equalities.map(a=>Math.abs(N.dot(a,x))/Math.max(1e-300,N.norm(a)*N.norm(x))));
 if(eq>tolerance)throw Error('warm vector violates material equality');
 const b=op.project(op.rhs),Hx=warm?op.project((op.normalDense||op.normal)(x)):new Float64Array(x.length);
 const r=Float64Array.from(b,(v,i)=>v-Hx[i]),z=op.precondition(r),n=N.norm(b),rel=N.norm(r)/Math.max(n,1e-300);
 return {version:1,binding,tolerance,x,r,p:Float64Array.from(z),rz:N.dot(r,z),iterations:0,
  history:[rel],minPAP:null,maxPAP:null,termination:rel<=tolerance?'true-initial-residual':null};
}
function advance(op,s,binding,end,write=()=>{},frequency=50){
 if(s.version!==1||s.binding!==binding||!Number.isInteger(end)||end<s.iterations||
     !Number.isInteger(frequency)||frequency<1||s.history.length!==s.iterations+1)throw Error('invalid continuation state');
 for(const x of [s.r,s.x,s.p])if(x.length!==op.unknowns||!x.every(Number.isFinite))throw Error('damaged recurrence');
 const b=op.project(op.rhs),bn=N.norm(b);
 while(!s.termination&&s.iterations<end){
  const ap=op.project(op.normal(s.p)),pAp=N.dot(s.p,ap);
  if(!(pAp>0&&s.rz>0&&Number.isFinite(pAp)))throw Error('nonpositive normal recurrence');
  s.minPAP=s.minPAP===null?pAp:Math.min(pAp,s.minPAP);s.maxPAP=s.maxPAP===null?pAp:Math.max(pAp,s.maxPAP);
  const alpha=s.rz/pAp;for(let i=0;i<s.x.length;i++){s.x[i]+=alpha*s.p[i];s.r[i]-=alpha*ap[i];}
  s.iterations++;
  if(s.iterations%20===0){const actual=op.project(op.normal(s.x));for(let i=0;i<s.r.length;i++)s.r[i]=b[i]-actual[i];}
  const relative=N.norm(s.r)/bn;s.history.push(relative);
  if(relative<=s.tolerance)s.termination='recursive-residual';
  else{const z=op.precondition(s.r),next=N.dot(s.r,z),beta=next/s.rz;
   for(let i=0;i<z.length;i++)s.p[i]=z[i]+beta*s.p[i];s.rz=next;
  }
  if(s.iterations%frequency===0||s.termination||s.iterations===end)write(s);
 }
 return s;
}
function audit(op,s){
 const Hx=(op.normalDense||op.normal)(s.x),b=op.project(op.rhs);
 for(let i=0;i<Hx.length;i++)Hx[i]-=op.rhs[i];
 const residual=N.norm(op.project(Hx))/Math.max(N.norm(b),1e-300);
 const equality=Math.max(0,...op.equalities.map(a=>Math.abs(N.dot(a,s.x))/Math.max(N.norm(a)*N.norm(s.x),1e-300)));
 const predicted=op.apply(s.x).map((v,i)=>v+op.residual[i]);
 return {iterations:s.iterations,tolerance:s.tolerance,stationarity:residual,equality,
  minPAP:s.minPAP,maxPAP:s.maxPAP,termination:s.termination||'iteration-limit',
  linear_converged:residual<=s.tolerance&&equality<=s.tolerance,
  original_linear_objective:.5*N.dot(op.residual,op.residual),
  predicted_linear_objective:.5*(N.dot(predicted,predicted)+op.metadata.ridge*N.dot(s.x,s.x))};
}
module.exports={create,advance,audit};
