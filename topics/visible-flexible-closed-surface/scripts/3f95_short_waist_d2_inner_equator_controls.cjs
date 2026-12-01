'use strict';
// For a Cartesian spatial mode k, continuation across an inner equator obeys
// Z(-q,u)=-Z(q,u+pi). Thus radial profiles are even for odd k and odd for even k.
const {cubic}=require('./3f95_short_waist_d2_whole_meridian_mark.cjs');
function radial(q,L,R) {
 const x=R*q/L,scale=R/L,rows=[];
 function add(i,v,parity) {
  if(v.some(t=>t!==0))rows.push([i,v[0],v[1]*scale,v[2]*scale*scale,parity]);
 }
 for(let i=Math.max(0,Math.floor(x)-1);i<=Math.min(R-2,Math.floor(x)+2);i++){
   const a=cubic(x-i);
   if(i===0){add(i,a,1);continue;}
   const b=cubic(x+i);
   if(b.some(t=>t!==0)){
     add(i,a.map((v,k)=>v+b[k]),1);
     add(i,a.map((v,k)=>v-b[k]),0);
   }else add(i,a,null);
 }
 return rows;
}
function angles(az,modes) {
 return [0,1].map(parity=>az.map((a,i)=>{
  const k=i<=modes?i:i<=2*modes?i-modes:i-2*modes-1;
  return k%2===parity?a:[a[0],0,0,0];
 }));
}
module.exports={radial,angles};

if(require.main===module){
 const six=require('./3f95_short_waist_d2_marked_meridian_physical_step.cjs').positionSix;
 const R=17,M=6,L=2.282881076306275,N=(R-1)*(3*M+2);
 const c=Array.from({length:N},(_,i)=>(Math.sin(.71*i)+.8*Math.cos(.31*i))/4000);
 const max=a=>Math.max(...a.flat(3).map(Math.abs));
 let seam=0,right=0,vary=0,jetFD=0;
 for(const u of [0,.43,1.17,2.34,4.13]){
   const a=six(0,u,L,R,M,c,true),b=six(0,u+Math.PI,L,R,M,c,true);
   for(let d=0;d<6;d++)for(let k=0;k<3;k++){
     const sign=(d===1||d===4)?1:-1;
     seam=Math.max(seam,Math.abs(a[d][k]-sign*b[d][k]));
   }
   vary=Math.max(vary,max(a[0]),max(a[1]),max(a[3]));right=Math.max(right,max(six(L,u,L,R,M,c,true)));
   const q=.027,h=2**-21,y=six(q,u,L,R,M,c,true);
   const ord=(l,r,j,d)=>{for(let k=0;k<3;k++)jetFD=Math.max(jetFD,Math.abs((r[j][k]-l[j][k])/(2*h)-y[d][k]));};
   const lo=six(q-h,u,L,R,M,c,true),hi=six(q+h,u,L,R,M,c,true);
   const left=six(q,u-h,L,R,M,c,true),rightU=six(q,u+h,L,R,M,c,true);
   ord(lo,hi,0,1);ord(left,rightU,0,2);ord(lo,hi,1,3);ord(left,rightU,1,4);ord(left,rightU,2,5);
 }
 if(seam>2e-13||right!==0||vary<1e-5||jetFD>1e-8)throw Error('free inner rim differential or seam mismatch');
 console.log(JSON.stringify({seam,right,vary,jetFD}));
}
