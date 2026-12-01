'use strict';
const T=require('./3f95_short_waist_d2_marked_meridian_normal_tube.cjs');
const S=require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs');
const G=require('./3f95_short_waist_d2_marked_meridian_complete_gram.cjs').geometry;
const {up,down,c,zero,add,sub,mul,neg,sqrtLo,sqrtUp,abs,hull,trig}=S.interval;
function marker(field,groups,steps=2048){
 const o=T.setup(field,groups,steps,true),nodes=trig(120),lo=down(1/12),hi=up(1/12);
 function point(k,phase){
   const upper=k<3,index=((upper?4*k+6:0)-phase+12)%12,cs=[],sn=[];let err=0;
   for(let j=0;j<=40;j++){const [a,b]=nodes[(index*10*j)%120];cs.push([(a[0]+a[1])/2]);sn.push([(b[0]+b[1])/2]);
      err=Math.max(err,up(a[1]-a[0]),up(b[1]-b[0]));}
   const grid={n:120,m:1,err,cs,sn};let p=null,det=null;
   for(let i=0;i<o.spans[1].length;i++){
     const span=o.spans[1][i],l=Math.max(lo,span.a),r=Math.min(hi,span.b);if(l>r)continue;
     const [P,v,u]=T.six(o,4,i,l,r,grid)[0],d=sub(mul(v[0],u[1]),mul(v[1],u[0]));
     p=p?P.map((v,j)=>hull(v,p[j])):P;det=det?hull(det,d):d;
   }
   if(!p||!det)throw Error('mark center outside the flat annulus');
   return {p:upper?p.map(neg):p,transverse:Math.max(0,det[0],-det[1])};
 }
 const sets=[0,3].map(i=>[0,1,2,3].map(k=>point(k,i))),transverse=Math.min(...sets.flat().map(x=>x.transverse));
 function distance(a,b){const ss=a.reduce((s,z,i)=>add(s,G.sq(sub(z,b[i]))),zero);return [sqrtLo(ss[0]),sqrtUp(ss[1])];}
 let lower=0,pair=null;
 for(let i=0;i<4;i++)for(let j=0;j<i;j++){
   const d=sets.map(p=>distance(p[i].p,p[j].p)),change=sub(d[0],d[1]),val=Math.max(0,change[0],-change[1]);
   if(val>lower){lower=val;pair=[j+1,i+1];}
 }
 return {reference_steps:steps,minimum_transversality:transverse,marks:pair,chord_difference_lower:lower};
}
module.exports={marker};
