'use strict';
// Outer R395 target on b11c. On these panels the fitted full metric agrees
// exactly with the original radial angular mean. Fixed-point scale 2^112.
const V=require('./3f95_short_waist_r433_opening_volterra.cjs').fixedPoint;
const {scale:S,frac:F,add,sub,mul,div,sqr,sqrt,times,power,parts}=V;
const zero=F(0),one=F(1),d=F(9,200),base=F(28,25),p=power(base,4),c=F(5,4),ep=F(1,320000);
const beta=[F(-3883029695,10000000000)[0],F(-3883029692,10000000000)[1]];
const max=(a,b)=>a>b?a:b,min=(a,b)=>a<b?a:b;
const hull=(a,b)=>[min(a[0],b[0]),max(a[1],b[1])];
const absup=a=>max(-a[0],a[1]);
function radial(v){
 const w=sqrt(sub(F(2),sqr(v))),y=mul(v,w),yp=div(times(2,sub(one,sqr(v))),w);
 const r=add(base,add(mul(F(3,4),y),mul(beta,power(y,6))));
 const rv=mul(add(F(3,4),times(6,mul(beta,power(y,5)))),yp);
 const f=add(sub(sqr(v),mul(d,v)),mul(F(2,7),sqr(d)));
 return {r,rv,f,fv:sub(times(2,v),d)};
}
function run(n){
 if(n<256||!Number.isSafeInteger(n*1000))throw Error('invalid panels');
 const cuts=[0,45,550,640,902,973,1000],pieces=[],states={};
 let P=one,B=one,fl=zero;
 for(let k=1;k<cuts.length;k++){
  const l=cuts[k-1],r=cuts[k],count=Math.ceil((r-l)*n/1000),h=F(r-l,1000*count);
  let L=zero,db=zero,dc=zero;
  for(let i=0;i<count;i++){
   const left=F(l*count+(r-l)*i,1000*count),right=F(l*count+(r-l)*(i+1),1000*count);
   const x=[left[0],right[1]],A=parts(x,k===1).A,fr=parts(right,k===1).F,ratio=div(fl,fr);
   if(ratio[0]<0n||ratio[1]>=S)throw Error('unverified Volterra weight');
   const q=max(absup(P),absup(B)),bound=div([q,q],sub(one,mul(h,[0n,absup(A)])))[1];
   let ps=[-bound,bound],bs=hull(B,ps);
   for(let it=0;it<3;it++){
    ps=add(P,mul([0n,h[1]],mul(A,bs)));
    bs=add(B,mul([0n,S-ratio[0]],sub(ps,B)));
   }
   if(l>=550){
    const t=radial(x),zv=mul(F(-5,4),t.fv),bv=mul(p,mul(zv,ps)),cv=times(3,mul(p,mul(t.rv,ps)));
    db=add(db,mul(h,bv));dc=add(dc,mul(h,cv));
    L=add(L,mul(h,sqrt(add(add(sqr(t.rv),sqr(zv)),mul(ep,add(times(10,sqr(bv)),sqr(cv)))))));
   }
   P=add(P,mul(h,mul(A,bs)));B=add(mul(ratio,B),mul(sub(one,ratio),ps));fl=fr;
  }
  states[r]={P,B};pieces.push({l,r,L,db,dc});
 }
 if(P[0]>0n||P[1]<0n)throw Error('shooting boundary value outside enclosure');
 const t=radial(one),rr=times(-4,add(F(3,4),times(6,beta))),bz=mul(F(-5,4),mul(p,mul(t.f,B)));
 const pp=mul(parts(one,false).A,B),bzz=mul(F(-5,4),mul(p,mul(t.fv,pp)));
 const G=add(sqr(t.r),mul(times(64,ep),sqr(bz))),E=sqr(mul(c,t.fv));
 const K=div(times(-1,add(mul(t.r,rr),mul(times(64,ep),mul(bz,bzz)))),mul(E,G));
 return {pieces,states,R:sqrt(G),K};
}
module.exports={run,radial,V,hull,absup,beta,p,c,ep};
if(require.main===module){
 const d=run(Number(process.argv[2]||65536));
 console.log(JSON.stringify({bits:112,R:d.R.map(String),K:d.K.map(String)}));
}
