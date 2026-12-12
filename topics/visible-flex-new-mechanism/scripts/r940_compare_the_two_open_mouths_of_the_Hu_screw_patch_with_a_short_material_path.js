'use strict';
const source=require('./r940_enclose_the_causal_curvature_of_the_genuinely_changed_initial_Hu_meridian.js');
function encloseHuFarMouthShortcut(g,steps=2000,numerator=8,denominator=10,edgePercent=46,profileOnly=false){
 const {I,Q,one,zero,pi,k,add,sub,mul,div,scale,neg,sq,root}=g;
 if(!Number.isSafeInteger(steps)||!Number.isSafeInteger(edgePercent)||steps<100||steps%100||edgePercent<30||edgePercent>(profileOnly?100:70)||!Number.isSafeInteger(numerator)||!Number.isSafeInteger(denominator)||denominator<=0)throw Error('align the mouth, plateau and midpoint with the integration edges');
 const B=mul(Q(2,5),pi),W=mul(Q(3,10),B),a=Q(7,25),d=mul(k,a),p=Q(numerator,denominator),p2=sq(p),du=div(B,I(steps));
 const edgeCount=steps*edgePercent/100,edge=mul(I(edgeCount),du),turn=div(W,scale(a,2));
 const loose=x=>I(Math.max(0,x[0]),Math.min(1,x[1]));
 function bin(n,j){let s=1;for(let i=1;i<=j;i++)s=s*(n+1-i)/i;return s;}
 function pw(a,j){let u=one;for(let i=0;i<j;i++)u=mul(u,a);return u;}
 function lowAngle(x){let sum=zero;const y=loose(x),z=loose(sub(one,y));
  for(let j=9;j<=16;j++)sum=add(sum,mul(Q((j-8)*bin(16,j),16),mul(pw(y,j),pw(z,16-j))));
  return mul(div(W,a),sum);
 }
 const angleAt=i=>i*10<=3*steps?lowAngle(div(I(i),I(3*steps/10))):i*10<=7*steps?add(turn,div(sub(scale(du,i),W),a)):sub(pi,lowAngle(div(I(steps-i),I(3*steps/10))));
 function trig(q,co){
  const u=I((q[0]+q[1])/2),r=Math.max(sub(u,I(q[0]))[1],sub(I(q[1]),u)[1]),xx=sq(u);
  let term=co?one:u,z=term;
  for(let j=1;j<=15;j++){const m=2*j+(co?0:1);term=div(mul(term,xx),I(m*(m-1)));z=(j%2?sub:add)(z,term);}
  const n=32+(co?0:1),next=div(mul(term,xx),I(n*(n-1))),err=add(I(Math.max(-next[0],next[1])),I(r));
  return [Math.max(-1,sub(z,err)[0]),Math.min(1,add(z,err)[1])];
 }
 const J=[one],cs=[],sn=[];
 for(let i=0;i<steps;i++){const theta=[angleAt(i)[0],angleAt(i+1)[1]];cs.push(trig(theta,true));sn.push(trig(theta,false));J.push(add(J[i],mul(mul(k,du),sn[i])));}
 const C=J[steps/2];
 if(profileOnly)return {C,Jedge:J[edgeCount],B,W,J,sn,cs,du,lowAngle,angleAt,trig};
 function sign(c,K){const j=sub(K,mul(d,I(c)));return sub(mul(mul(I(c),j),sub(sq(j),p2)),mul(mul(d,p2),sub(one,sq(I(c)))));}
 function bracket(K){if(!numerator)return zero;let l=0,u=.15;
  const j=sub(K,mul(d,I(u)));
  if(sub(sq(j),p2)[0]<=0||sub(K,scale(mul(d,I(u)),4))[0]<=0||sign(l,K)[1]>=0||sign(u,K)[0]<=0)throw Error('positive monotone root bracket failed');for(let i=0;i<45;i++){const m=(l+u)/2,q=sign(m,K);if(q[0]>0)u=m;else if(q[1]<0)l=m;else break;}return [l,u];}
 const c0=[bracket(I(C[1]))[0],bracket(I(C[0]))[1]],D=add(one,sub(div(mul(C,c0),d),scale(sq(c0),2))),om=mul(k,root(D));
 const q2=sq(d),q1=scale(sub(mul(c0,q2),mul(C,d)),2),q0=sub(add(add(sq(C),mul(sub(D,one),q2)),scale(mul(c0,q1),2)),mul(sq(c0),q2));
 let Z=zero,V=zero;
 function sum(zp,j,h){Z=sub(Z,mul(h,zp));V=add(V,div(mul(mul(mul(p,om),zp),h),sub(sq(j),p2)));}
 for(let i=edgeCount;i<steps;i++){const j=[J[i][0],J[i+1][1]],c=cs[i];let zp;
  if(i<7*steps/10){const qq=add(q0,mul(c,add(q1,mul(c,q2))));zp=div(mul(sub(c,c0),root(qq)),mul(root(D),j));}
  else{zp=neg(root(sub(sub(one,div(p2,sq(j))),div(sq(sn[i]),D))));}
  sum(zp,j,du);
 }
 const jf=J[steps];sum(neg(root(sub(one,div(p2,sq(jf))))),jf,Q(32,1000));
 const radius=div(root(sub(sq(J[edgeCount]),p2)),om),angle=add(mul(om,Q(2,5)),V);
 const halfChord=root(add(sq(mul(radius,trig(angle,false))),sq(add(Z,mul(p,Q(2,5))))));
 let halfRoute=zero;const dvds=div(Q(2,5),edge),shift=Math.ceil(div(mul(Q(65,1000),mul(Q(4,10),B)),du)[1]);
 // Original transverse derivatives have unit length, the two shifted maps have
 // positive derivatives summing to two, so the modified transverse speed is at most one.
 for(let i=0;i<edgeCount;i++){const off=i<4*steps/10?shift:0,j=I(J[Math.min(steps,i+1+off)][1]);
  halfRoute=add(halfRoute,mul(du,root(add(one,sq(mul(dvds,j))))));}
 const pathUpper=add(scale(halfRoute,2),Q(64,1000))[1],chordLower=scale(halfChord,2)[0],ratio=sq(div(I(chordLower),I(pathUpper)));
 return {steps,pitch:[numerator,denominator],edgePercent,C,c0,Z,V,angle,chordLower,pathUpper,fixedMetricErrorLower:sub(ratio,one)[0],freeCommonErrorLower:div(sub(ratio,one),add(ratio,one))[0]};
}
module.exports=encloseHuFarMouthShortcut;
if(require.main===module)console.log(JSON.stringify(encloseHuFarMouthShortcut(source(100,0,true),Number(process.argv[2]||2000),Number(process.argv[3]||8),Number(process.argv[4]||10),Number(process.argv[5]||46))));
