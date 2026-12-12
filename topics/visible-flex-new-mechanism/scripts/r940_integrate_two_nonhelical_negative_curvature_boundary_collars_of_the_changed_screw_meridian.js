'use strict';
const {certifyChangedMeridian}=require('./r940_replace_the_screw_meridian_and_certify_the_initial_inward_center_hull_and_macroscopic_marks.js');

function certifyFreeBoundaryArc(base){
 const {I,Q,one,pi,add,sub,neg,mul,div,sq,scale,root,trig}=base.g;
 const {evaluate,profile,logFirst}=base.analytic,H=base.H;
 const sum=(...a)=>a.reduce(add),co=w=>trig(w,true),si=w=>trig(w,false);
 const memo=new Map();function frequency(t){if(memo.has(t))return memo.get(t);let l=-.75,r=.375,h=mul(H,I(t)),b=sq(h);for(let i=0;i<37;i++){
  let x=(l+r)/2, v=logFirst(evaluate(I(x)),b);if(v[0]>0)l=x;else if(v[1]<0)r=x;else break;
 }const v=profile(evaluate([l,r]),b);memo.set(t,v);return v;}
 let log={K:[Infinity,-Infinity],Kprime:[Infinity,-Infinity],normalWW:[Infinity,-Infinity],
   q:[Infinity,-Infinity],boxes:0};const addBound=(k,range)=>{log[k]=[Math.min(log[k][0],range[0]),Math.max(log[k][1],range[1])];};
 for(let i=0;i<96;i++){
  const w=[Q(21408+i,1920)[0],Q(21409+i,1920)[1]],x=evaluate(w),{j,jp,jpp,jppp,K,Kp,Kpp}=x;
  const u=sub(jpp,div(mul(jp,Kp),scale(K,2))),uprime=sum(jppp,neg(div(add(mul(jpp,Kp),mul(jp,Kpp)),scale(K,2))),div(mul(jp,sq(Kp)),scale(sq(K),2)));
  const kg=neg(div(u,mul(j,K))),dkg=div(sub(neg(uprime),mul(kg,add(mul(jp,K),mul(j,Kp)))),mul(j,K));
  const sh=si(scale(w,.5)),ch=co(scale(w,.5)),csw=co(w),snw=si(w);
  const Lp=sum(mul(Q(780,2000),ch),mul(Q(4893,2000),mul(ch,mul(sq(sh),sq(sq(sh))))),
     mul(Q(241,1000),sub(mul(ch,csw),scale(mul(sh,snw),.5))),mul(Q(450,1000),co(scale(w,2))));
  addBound('K',kg);addBound('Kprime',dkg);
  for(let k=0;k<128;k++){
   const h=mul(H,[k/128,(k+1)/128]),h2=sq(h),om2=[frequency(k/128)[0],frequency((k+1)/128)[1]],
     q=div(root(mul(sub(sq(j),h2),sub(om2,profile(x,h2)))),sq(j)),m=div(mul(root(om2),h),sq(j)),
     n=add(add(mul(q,sq(mul(j,Lp))),scale(mul(mul(m,j),mul(Lp,root(K))),2)),mul(K,div(add(kg,sq(m)),q)));
   addBound('q',q);addBound('normalWW',n);log.boxes++;
  }
 }
 return log;
}

if(require.main===module){const b=certifyChangedMeridian(1024,128);if(!b.defined)throw Error('frequency cover');
 const v=certifyFreeBoundaryArc(b);if(!(v.K[1]<-.528&&v.Kprime[0]>.187&&v.normalWW[1]<-.398))throw Error('free boundary window');
 console.log(JSON.stringify(v,null,2));}
module.exports={certifyFreeBoundaryArc};
