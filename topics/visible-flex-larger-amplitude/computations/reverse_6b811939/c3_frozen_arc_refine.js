'use strict';
const {controls,prep}=require('./c3_frozen_arc_design');
function refine(z,K,J,newJ){const n=2+3*J,m=2+3*newJ,out=Array((2*K+3)*m).fill(0),w=[1,4,6,4,1].map(v=>v/8);
 for(let i=0;i<K;i++)for(let j=0;j<n;j++)for(let k=0;k<5;k++)out[(2*i+k)*m+j]+=z[i*n+j]*w[k];return out;}
function factor(H,bw,alpha){
 const n=H.length,L=Array.from({length:n},()=>new Float64Array(bw+1));
 for(let i=0;i<n;i++)for(let j=Math.max(0,i-bw);j<=i;j++){let v=H[i][j]+(i===j?alpha*(.8+H[i][j]):0);
  for(let k=Math.max(0,i-bw);k<j;k++)v-=L[i][i-k]*L[j][j-k];if(i===j){if(!(v>0))throw Error('nonpositive band pivot');L[i][0]=Math.sqrt(v);}else L[i][i-j]=v/L[j][0];
 }
 return rhs=>{const x=Array.from(rhs);for(let i=0;i<n;i++){for(let j=Math.max(0,i-bw);j<i;j++)x[i]-=L[i][i-j]*x[j];x[i]/=L[i][0];}
  for(let i=n-1;i>=0;i--){for(let j=i+1;j<=Math.min(n-1,i+bw);j++)x[i]-=L[j][j-i]*x[j];x[i]/=L[i][0];}return x;};
}
function fit(x,y,read,o){const A=prep(x,y,read,o),n=A.model.n,ev=A.evaluate,anc=A.anchor,dot=(a,b)=>a.reduce((s,v,i)=>s+v*b[i],0);let z=o.start?o.start.slice():Array(n).fill(0),logs=[],damp=o.damp||.013;
 const p=dot(anc,z)/dot(anc,anc);z=z.map((v,i)=>v-anc[i]*p);
 let initial=ev(z);delete initial.H;delete initial.b;
 for(let it=0;it<o.iters;it++){const a=ev(z,true);let hit=false;
  for(let k=0;k<5&&!hit;k++){const solve=factor(a.H,4*A.model.d-1,damp),d=solve(a.b),dd=solve(anc),c=dot(d,anc)/dot(dd,anc);
   for(let f of [1,.5,.25,.125,.0625]){const zz=z.map((w,i)=>w+f*(d[i]-c*dd[i]));const t=ev(zz);if(t.loss<a.loss*(1-1e-8)&&t.disp<(o.disp||.065)&&t.C<Math.max(o.Cmax||2.015,a.C+.0006)){z=zz;delete t.H;delete t.b;logs.push(t);damp=Math.max(.00010,damp*.65);hit=true;break;}}if(!hit)damp*=5;
  }if(!hit)break;
 }return {z,initial,logs,anchorError:dot(anc,z),baseMark:A.baseMark};
}
module.exports={controls,prep,factor,refine,fit};