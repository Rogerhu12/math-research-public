'use strict';
// The actual outer solver chooses only the trial radial coordinates.
// Every lower value is recomputed using the complete physical two-jet field.
function lower(K,make,packet,nt,nu,suggestions,directional=null){
 const {pt,dec,add,sub,mul,div,scale,sq,ball}=K,zero=pt(0),one=pt(1),L=pt(packet.phys.length);
 const ids=new Set();
 for(const t of suggestions){
  if(!Number.isFinite(t)||t<0||t>1)throw Error('Bad sampled material radius');
  const c=Math.min(nt-1,Math.floor(t*nt));
  for(const i of [c-1,c,c+1])if(i>=0&&i<nt){
   const s=mul(L,div(pt(i+.5),pt(nt)));
   // The genuine complete metric equals its literal 181-angle value on this open region.
   if(s[0]>dec(.0001)[1]&&sub(L,s)[0]>dec(.0001)[1])ids.add(i);
  }
 }
 if(!ids.size)throw Error('No parent sampling suggestion is in the unblended metric');
 const dot=(a,b)=>a.reduce((x,v,i)=>add(x,mul(v,b[i])),zero);
 const abs=x=>Math.max(-x[0],x[1]),mid=x=>x[0]/2+x[1]/2;
 const mids=Array.from({length:181},(_,k)=>Math.floor((2*k+1)*nu/362));
 const nearby=j=>[Math.max(0,j-1),j,Math.min(nu-1,j+1)];
 const wanted=new Set(mids.flatMap(nearby)),cache=new Map(),m=make(nt,nu);
 let best=0,place=null,axis=null,line=null;
 function run(side,center,i,visit){
  const f=(r,n,a)=>side[Number(center)](r,n,a);
  f.onlyRows=new Set([i]);f.metricOnly=true;f.centerOnly=center;f.domainCache=cache;f.jetCell=visit;
  K.prove(nt,nu,side.kind,f);
 }
 for(const i of [...ids].sort((a,b)=>a-b)){
  const slopes=[],centers=[];
  run(m.reference,false,i,(r,j,J)=>{if(wanted.has(j))
   slopes[j]=[scale(2,dot(J[1],J[4])),scale(2,dot(J[2],J[5]))]});
  run(m.reference,true,i,(r,j,J,E,F,G)=>{if(wanted.has(j))centers[j]=[E,G]});
  let e=zero,g=zero;
  for(let k=0;k<181;k++){
   const j=mids[k],dist=Math.abs((k+.5)/181-(j+.5)/nu)*K.U[1]+2e-14;
   const values=centers[j].map((v,h)=>{
    if(directional)return directional.meanSample(K,v,nearby(j).map(jj=>slopes[jj][h]),k,j,nu);
    const err=dist*Math.max(...nearby(j).map(jj=>abs(slopes[jj][h])))*(1+1e-12)+1e-15;
    return ball(v[0]-err,v[1]+err);
   });
   e=add(e,values[0]);g=add(g,values[1]);
  }
  e=div(e,pt(181));g=div(g,pt(181));
  const eg=mul(e,g),den=ball(Math.sqrt(eg[0])-2e-13,Math.sqrt(eg[1])+2e-13);
  if(den[0]<=0||sq(pt(den[0]))[1]>eg[0]||sq(pt(den[1]))[0]<eg[1])throw Error('Unverified spectral normalization');
  run(m.actual,true,i,(r,j,J,E,F,G)=>{
   const A=div(sub(E,e),e),B=div(F,den),D=div(sub(G,g),g);
   const angle=.5*Math.atan2(2*mid(B),mid(A)-mid(D));
   // The midpoint merely suggests two dyadic vectors. Each final numerator
   // and denominator is bounded on the exact mathematical target and field.
   for(const alpha of [angle,angle+Math.PI/2]){
    const c=Math.cos(alpha),s=Math.sin(alpha),swap=Math.abs(c)<Math.abs(s);
    const q=Math.round((swap?c/s:s/c)*4096)/4096;
    const a=swap?D:A,d=swap?A:D;
    const ray=div(add(a,add(scale(2*q,B),scale(q*q,d))),pt(1+q*q));
    const v=Math.max(ray[0],-ray[1]);
    if(v>best){best=v;place=[i,j];axis=swap?[q,1]:[1,q];line=ray;}
   }
  });
  m.clear();
 }
 if(!place||!(best>0))throw Error('No positive actual physical witness');
 return {grid:[nt,nu],radii:[...ids].sort((a,b)=>a-b),point:place,normalized_dyadic_vector:axis,
         signed_rayleigh:line,strict_lower:ball(best,best)[0]};
}
module.exports={lower};
