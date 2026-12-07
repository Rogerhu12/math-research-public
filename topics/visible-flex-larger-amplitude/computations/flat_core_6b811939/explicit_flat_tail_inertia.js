'use strict';
// Symmetric banded spectral-element inertia for the genuine weighted
// Sturm problem at lambda=j^2(j^2-1). No generated input is required.
function makeModel(R,j=4,degree=6,sub=1,phaseStep=.0002,tailPeak=3,target){
 const r=R.returnMap(j,target,tailPeak,phaseStep),p=degree,width=p+1,lam=j*j*(j*j-1),
  knots=[];
 for(let block=0;block<R.BLOCKS;block++)for(const z of [0,1/16,1/8,1/4,5/16,11/16,3/4,7/8,15/16,1]){
  const x=R.L*(block+z)/R.BLOCKS;if(!knots.length||x-knots.at(-1)>1e-14)knots.push(x);
 }
 const mesh=[0];for(let k=1;k<knots.length;k++)for(let n=1;n<=sub;n++)mesh.push(knots[k-1]+(knots[k]-knots[k-1])*n/sub);
 const count=(mesh.length-1)*p+1,C0=new Float64Array(count*width),C1=new Float64Array(count*width),
  nodes=Array.from({length:p+1},(_,i)=>-Math.cos(Math.PI*i/p)),
  gx=[-.9602898564975363,-.7966664774136267,-.525532409916329,-.1834346424956498,.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363],
  gw=[.1012285362903763,.2223810344533745,.3137066458778873,.362683783378362,.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763];
 function basis(x){
  const a=[],b=[];
  for(let i=0;i<=p;i++){
   let v=1;for(let k=0;k<=p;k++)if(k!==i)v*=(x-nodes[k])/(nodes[i]-nodes[k]);a.push(v);
   let d=0;for(let k=0;k<=p;k++)if(k!==i){let z=1/(nodes[i]-nodes[k]);for(let h=0;h<=p;h++)if(h!==i&&h!==k)z*=(x-nodes[h])/(nodes[i]-nodes[h]);d+=z;}b.push(d);
  }return [a,b];
 }
 const shapes=gx.map(basis),origin=R.geometry(R.yy(R.R1)).logW+(2*j*j-1)*Math.log(R.R1);
 for(let e=1;e<mesh.length;e++){
  const h=(mesh[e]-mesh[e-1])/2,c=(mesh[e]+mesh[e-1])/2,off=(e-1)*p;
  for(let k=0;k<gx.length;k++){
   const x=c+h*gx[k],radius=R.R1*Math.exp(x),g=R.geometry(R.yy(radius)),chi=R.neck(radius)[0],
    w=gw[k]*h*Math.exp(g.logW+(2*j*j-1)*Math.log(radius)-origin),[B,DB]=shapes[k];
   for(let i=0;i<=p;i++)for(let z=0;z<=i;z++){
    const value=w*(DB[i]*DB[z]/(h*h)-lam*B[i]*B[z]),ix=(off+i)*width+i-z;
    C0[ix]+=value*(1-chi);C1[ix]+=value*chi;
   }
  }
 }
 const left=-j*(j*j-1)*r.left.state[1]/r.left.state[0],
  right=-j*(j*j-1)*r.right.state[1]/r.right.state[0],
  pRight=Math.exp(R.geometry(R.yy(R.R2)).logW+(2*j*j-1)*Math.log(R.R2)-origin);
 C0[0]+=left;C0[(count-1)*width]-=pRight*right;
 function inertia(t){
  const B=Float64Array.from(C0,(v,i)=>v+t*C1[i]),D=new Float64Array(count);let negative=0,small=Infinity,large=0;
  for(let i=0;i<count;i++){
   const first=Math.max(0,i-p);
   for(let z=first;z<i;z++){
    let v=B[i*width+i-z];
    for(let k=first;k<z;k++)v-=B[i*width+i-k]*D[k]*B[z*width+z-k];
    if(D[z]===0)throw Error('zero band pivot');B[i*width+i-z]=v/D[z];
   }
   let d=B[i*width];for(let k=first;k<i;k++)d-=B[i*width+i-k]**2*D[k];
   if(!Number.isFinite(d))throw Error('nonfinite band pivot');D[i]=d;
   negative+=d<0;small=Math.min(small,Math.abs(d));large=Math.max(large,Math.abs(d));
  }
  return {negative,minPivot:small,maxPivot:large};
 }
 function root(n=44){
  const index=R.BLOCKS;
  let lo=1e-6,hi=1,al=inertia(lo),ah=inertia(hi);
  if(!(al.negative>=index&&ah.negative<index))throw Error('selected eigenvalue bracket '+JSON.stringify([al,ah]));
  for(let k=0;k<n;k++){const t=Math.sqrt(lo*hi),v=inertia(t);if(v.negative>=index)lo=t;else hi=t;}
  const t=Math.sqrt(lo*hi);
  return {j,degree:p,sub,nodes:count,phaseStep,tailPeak,bracket:[lo,hi],t,leftSlope:left,rightSlope:right,low:al,high:ah,at:inertia(t),direct:r.at(t)};
 }
 return {root,inertia,count,left,right};
}
module.exports={makeModel};
if(typeof require!=='undefined'&&require.main===module){
 const R=require('./explicit_flat_tail_response'),[j='4',p='6',sub='1',h='.0002',n='3',blocks='3',panels='4']=process.argv.slice(2);
 R.setBlocks(+blocks);R.setQuadraturePanels(+panels);
 console.log(JSON.stringify(makeModel(R,+j,+p,+sub,+h,+n).root()));
}
