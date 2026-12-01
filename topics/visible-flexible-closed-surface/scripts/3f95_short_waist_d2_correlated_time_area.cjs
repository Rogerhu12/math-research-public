'use strict';
// A fixed vector d with |d| <= 1 gives a polynomial lower bound d.N for
// the moving area |N|. Retain its covariance with I throughout the slab.
const I=require('./3f95_short_waist_d2_marked_meridian_size_and_material.cjs').interval;
const F=require('./3f95_short_waist_d2_three_four_time_forms.cjs');
const old=require('./3f95_short_waist_d2_temporal_curvature_bernstein.cjs');
const {product,scalar,vector}=F;
const dot=(x,y)=>x.reduce((s,p,i)=>I.add(s,I.mul(p,y[i])),I.zero);
const cross=(x,y)=>x.map((_,i)=>I.sub(I.mul(x[(i+1)%3],y[(i+2)%3]),I.mul(x[(i+2)%3],y[(i+1)%3])));
const sq=a=>{const z=I.mul(a,a);return [a[0]<=0&&a[1]>=0?0:z[0],z[1]];};
const middle=a=>(a[0]+a[1])/2;
function support(N){
 const a=N[0].map((_,i)=>N.reduce((s,n)=>s+middle(n[i]),0)/N.length);
 const length=Math.hypot(...a);
 if(!(length>0))return [0,0,0];
 const unit=2**28,p=a.map(x=>Math.trunc(x/length*unit));
 // Only these literal dyadic components are used in the proof.
 while(p.reduce((s,x)=>s+BigInt(x)**2n,0n)>BigInt(unit)**2n){
   const k=p.indexOf(p.reduce((x,y)=>Math.abs(x)>=Math.abs(y)?x:y));p[k]-=Math.sign(p[k]);
 }
 return p.map(x=>x/unit);
}
function tangentCoefficients(a,v,u){
 const center=z=>z[0].map((_,i)=>z.reduce((s,n)=>s+middle(n[i]),0)/z.length);
 const V=center(v),U=center(u),A=center(a);
 const d=(x,y)=>x.reduce((s,t,i)=>s+t*y[i],0);
 const E=d(V,V),G=d(U,U),F=d(V,U),det=E*G-F*F,AV=d(A,V),AU=d(A,U);
 return det>1e-22?[(G*AV-F*AU)/det,(E*AU-F*AV)/det]:[0,0];
}
function pd([A,B,D]){
 const diagonal=Math.max(A[0],D[0]),det=I.sub(I.mul(A,D),sq(B))[0];
 return Math.min(diagonal,det);
}
function bound(jets,radius){
 if(![2,6].includes(jets.length)||!(radius>0))throw Error('affine or quintic six-jet time slab required');
 const v=jets.map(j=>j[1]),u=jets.map(j=>j[2]),degree=jets.length-1;
 const N=product(v,u,cross,vector),d=support(N).map(I.c),W=N.map(n=>dot(d,n));
 const first=[[v,v],[v,u],[u,u]].map(([a,b])=>product(a,b,dot,scalar));
 const lhs=first.map(a=>product(W,a,I.mul,scalar));
 const rhs=[3,4,5].map(k=>{
   const acc=jets.map(j=>j[k]),[p,q]=tangentCoefficients(acc,v,u);
   const adj=acc.map((z,i)=>z.map((c,j)=>I.sub(I.sub(c,I.scale(p,v[i][j])),I.scale(q,u[i][j]))));
   const raw=product(N,acc,dot,scalar),projected=product(N,adj,dot,scalar);
   const h=raw.map((z,i)=>{
     const lo=Math.max(z[0],projected[i][0]),hi=Math.min(z[1],projected[i][1]);
     if(lo>hi)throw Error('incompatible coefficient bounds on the same second form');
     return [lo,hi];
   });
   return product(h,Array(degree+1).fill(I.one),I.mul,scalar);
 });
 let value=Infinity;
 const R=I.constant(radius);
 for(let i=0;i<lhs[0].length;i++)for(const s of [-1,1]){
   value=Math.min(value,pd(lhs.map((a,j)=>I.add(a[i],I.scale(s,I.mul(R,rhs[j][i]))))));
 }
 return value;
}
function fixture(){
 const a=(s,k)=>[[0,0,0],[s,0,0],[0,s,0],[0,0,k],[0,0,0],[0,0,k]].map(x=>x.map(I.c));
 const x=a(1,.5),y=a(2,2),ordinary=old.bound(x,y,1),affine=bound([x,y],1);
 const quintic=bound([x,x,x,y,y,y],1),bad=bound([x,a(1,1.5)],1);
 if(ordinary>0||!(affine>0)||!(quintic>0)||bad>0)throw Error('time-support fixture');
 return {ordinary,affine,quintic,bad};
}
function install(){
 const original=old.bound;
 old.bound=(x,y,r)=>{const result=original(x,y,r);return result>0?result:Math.max(result,bound([x,y],r));};
}
module.exports={bound,install,fixture};
if(require.main===module)console.log(JSON.stringify(fixture()));
else if(typeof process!=='undefined'&&process.env.R395_CORRELATED_AREA==='1')install();
