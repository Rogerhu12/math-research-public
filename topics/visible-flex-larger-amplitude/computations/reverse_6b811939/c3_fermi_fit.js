'use strict';
const pair=require('./c3_real_pair_case'),world=require('./c3_finite_pair_rich'),fermi=require('./c3_finite_fermi');
function linear(H,y){const n=y.length;for(let k=0;k<n;k++){let a=k;for(let j=k+1;j<n;j++)if(Math.abs(H[j][k])>Math.abs(H[a][k]))a=j;[H[a],H[k]]=[H[k],H[a]];[y[a],y[k]]=[y[k],y[a]];const d=H[k][k];for(let j=k+1;j<n;j++){const v=H[j][k]/d;y[j]-=v*y[k];for(let i=k;i<n;i++)H[j][i]-=v*H[k][i];}}for(let j=n-1;j>=0;j--){for(let i=j+1;i<n;i++)y[j]-=H[j][i]*y[i];y[j]/=H[j][j];}return y;}
const dot=(x,y)=>x.reduce((s,v,k)=>s+v*y[k],0);
function optimize(start,o={},read){const Q=o.Q||64,rad=o.rad||23,steps=o.raySteps||42,rays=o.rays||10,inds=o.active||[0,1,2,3,4,5,6,7,8,9,10,17,18,19,20,21,31,33,34,35,47,48,49],n=inds.length;
 let rows=[];const E=world.model(pair.word,pair.bracket,pair.eps,{q:Q,rad,steps:o.capSteps||70,N:90,capture:(s,L,w)=>rows.push({s,w})},read);
 function ev(x,detail){rows=[];const w=E(x,true),v=fermi.solve(rows,Q,rays,steps),out=v.outputs,ell=out.reduce((s,y)=>s+y.ell/out.length,0),n=Math.sqrt(out.length),r=[];for(const y of out){r.push((y.ell-ell)/(n*ell),1.1*(y.q-y.q0)/n,y.sin*.8/n,(y.J/y.rimJ-1)*.60/n,(y.p-y.rimP)*.23/n);}
 r.push(.27*v.fermiGram,.6*w.rms,.50*w.arc,Math.max(0,w.CD-9.88)*.70,Math.max(0,.204-w.ratio)*16,Math.max(0,.16-v.minJ)*2);if(detail){delete v.outputs;return {w,v,r};}return r;
 }
 let x=start.slice(),r=ev(x,false),cost=dot(r,r),logs=[],lambda=.07;
 for(let it=0;it<(o.iters||7);it++){const J=[];for(const k of inds){const z=x.slice();z[k]+=.000025;const a=ev(z,false);J.push(a.map((v,i)=>(v-r[i])/.000025));}
 const H=J.map(a=>J.map(b=>dot(a,b))),rhs=J.map(a=>-dot(a,r));let hit=false;for(let t=0;t<4&&!hit;t++){const d=linear(H.map((p,i)=>p.map((v,j)=>v+(i===j?lambda*(1+v):0))),rhs.slice());for(let f of [1,.5,.25,.125,.0625]){let z=x.slice();inds.forEach((k,i)=>{const [lo,hi]=k===0?[-1.85,1.85]:k===1?[.55,1.3]:k===2?[-.75,.45]:[-.28,.28];z[k]=Math.max(lo,Math.min(hi,x[k]+f*d[i]));});try{const e=ev(z,true),v=dot(e.r,e.r);if(v<cost*(1-1e-8)){x=z;r=e.r;cost=v;hit=true;logs.push({i:it,cost,scalar:e.v.fermiGram,sine:e.v.incidenceSine,j:e.v.rimSpeedMismatch,arc:e.w.arc,cd:e.w.CD,ratio:e.w.ratio});lambda=Math.max(.0002,lambda*.7);break;}}catch(e){}}
 if(!hit)lambda*=4;}if(!hit)break;}
 return {x,logs,final:ev(x,true)};
}
module.exports={optimize};
