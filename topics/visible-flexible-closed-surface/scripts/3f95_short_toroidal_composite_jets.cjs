'use strict';
// Native motion is multiplied by its physical windows before adding the
// separately extracted, signed local and global Cartesian corrections.
const KEYS=[[0,0],[1,0],[0,1],[2,0],[1,1],[0,2]],key=(a,b)=>KEYS.findIndex(([x,y])=>x===a&&y===b);
const windows=[[.015,.103],[.085,.205],[.185,.315],[.245,.315]];
function bind(K,P,F,N,base,full,raw,nodes,read){
 const {pt,add,sub,mul,div,scale,sq,hull}=K,one=pt(1),zero=pt(0),L=pt(base.phys.length);
 const actualKind={p:base.actual.shape[0],q:base.actual.shape[1]},refKind={p:base.reference.shape[0],q:base.reference.shape[1]};
 function window(s,l0,h0){
  const l=K.dec(l0),h=K.dec(h0);
  if(s[0]>=h[1])return [zero,zero,zero];
  if(s[1]<=l[0])return [one,zero,zero];
  const width=sub(h,l),t=div(sub(s,l),width),clamp=x=>Math.max(0,Math.min(1,x)),x=[clamp(t[0]),clamp(t[1])],y=sub(one,x);
  function at(v){const u=pt(v);return mul(mul(sq(u),u),add(pt(10),mul(u,sub(scale(6,u),pt(15)))))}
  return [sub(one,hull(at(x[0]),at(x[1]))),div(scale(-30,mul(sq(x),sq(y))),width),
      div(scale(-60,mul(mul(x,y),sub(one,scale(2,x)))),sq(width))];
 }
 function make(nt,nu){
  const states=[null,null],angles=F.fittedAngles(K,nu);
  function get(c){
   if(!states[c])states[c]={inlet:P.prefixProvider(K,raw,base.phys.cut,{...base.phys,nu,centerOnly:!!c},base.kind),
      memo:new Map(),domain:new Map(),spline:{}};
   return states[c];
  }
  function correction(state,which,c,i){if(!state.spline[which])state.spline[which]=F.fittedSpline(K,which==='all'?full.correction:base[which],base.phys.length,nu,!!c,angles);return state.spline[which](i,nt)}
  function original(i,c,which){
   const state=get(c);if(!state.memo.has(i))state.memo.set(i,state.inlet(i,nt,nu));const inlet=state.memo.get(i),ss=correction(state,which,c,i);
   return inlet?ss.map((row,a)=>row.map((col,x)=>col.map((v,j)=>add(v,inlet[a][x][j])))):ss;
  }
  function actual(i,c){
   const state=get(c),orig=original(i,c,'actual'),rest=correction(state,'all',c,i);
   const sum=orig.map((jet,a)=>jet.map((axis,x)=>axis.map((v,j)=>add(v,rest[a][x][j]))));
   const sig=mul(L,div(c?pt(i+.5):[i,i+1],pt(nt))),last=K.dec(.315);
   if(sig[0]>=last[1])return sum;
   if(!state.donor)state.donor=N.donor(K,nodes,read,nu,!!c);
   const active=[sig[0],Math.min(sig[1],last[1])],sigma=add(pt(base.phys.cut),active);
   const native=state.donor(sigma),par=[];
   const only=()=>orig;only.onlyRows=new Set([i]);only.metricOnly=true;only.centerOnly=!!c;only.domainCache=state.domain;
   only.jetCell=(r,j,J)=>{if(r!==i)throw Error('Changed physical radial row');par[j]=J};
   K.prove(nt,nu,actualKind,only);
   if(par.length!==nu)throw Error('Incomplete parent two-jet row');
   if(!state.ang)state.ang=Array.from({length:nu},(_,j)=>[0,3,6].map(m=>{
    if(!m)return [one,zero,zero];const x=mul(div(c?pt(j+.5):[j,j+1],pt(nu)),K.U),[si,co]=K.sincos(scale(m,x));
    return [co,scale(-m,si),scale(-m*m,co)];
   }));
   const w=windows.map(([l,h])=>window(sig,l,h));
   // Sum angular projections separately in each horizontal/vertical bundle.
   const amplitudes=Array.from({length:3},(_,a)=>Array.from({length:3},(_,k)=>Array.from({length:2},(_,v)=>
      w.reduce((acc,row,h)=>add(acc,mul(row[a],pt(full.atoms[(3*h+k)*2+v]))),zero))));
   const comb=(n,o)=>n===2&&o===1?2:1;
   for(let j=0;j<nu;j++){
    const scalar=KEYS.map(([a,b])=>[0,1].map(v=>amplitudes[a].reduce((acc,vec,k)=>add(acc,mul(vec[v],state.ang[j][k][b])),zero)));
    const diff=KEYS.map((_,h)=>[0,1,2].map(x=>sub(native[h][x][j],par[j][h][x])));
    for(const [h,[a,b]] of KEYS.entries())for(let p=0;p<=a;p++)for(let q=0;q<=b;q++){
     const s=scalar[key(p,q)],d=diff[key(a-p,b-q)],m=comb(a,p)*comb(b,q);
     for(let x=0;x<3;x++)sum[h][x][j]=add(sum[h][x][j],scale(m,mul(s[Number(x===2)],d[x])));
    }
   }
   return sum;
  }
  function modes(isActual){const v=[0,1].map(c=>(i,n,a)=>{if(n!==nt||a!==nu)throw Error('Mesh mismatch');return isActual?actual(i,c):original(i,c,'reference')});
   v.kind=isActual?actualKind:refKind;return v}
  return {actual:modes(true),reference:modes(false),clear:()=>states.forEach(s=>s&&s.memo.clear())};
 }
 return make;
}
module.exports={bind};
