'use strict';

// Interval Taylor integration of the ORIGINAL R395 Volterra system.
// Integrate P and S=F*B. The independent variable on each step is
// t=(v-v0)/h, so every Taylor coefficient is already scaled by h^k.
const SCALE=1n<<400n;
function floor(a,b) { if(b<=0n) throw Error('denominator'); return a>=0n?a/b:-((-a+b-1n)/b); }
const ceil=(a,b)=>-floor(-a,b);
function rational(x,y=1) {const a=BigInt(x)*SCALE,b=BigInt(y);return [floor(a,b),ceil(a,b)];}
const add=(a,b)=>[a[0]+b[0],a[1]+b[1]], sub=(a,b)=>[a[0]-b[1],a[1]-b[0]];
const max=(a,b)=>a>b?a:b, min=(a,b)=>a<b?a:b, mag=a=>max(-a[0],a[1]);
function mul(a,b) {
  const p=a[0]*b[0],q=a[0]*b[1],r=a[1]*b[0],s=a[1]*b[1];
  return [floor(min(min(p,q),min(r,s)),SCALE),ceil(max(max(p,q),max(r,s)),SCALE)];
}
function div(a,b) {
  if(b[0]<=0n) throw Error('nonpositive interval divisor');
  return mul(a,[floor(SCALE*SCALE,b[1]),ceil(SCALE*SCALE,b[0])]);
}
function iroot(x) {
  if(x<2n)return x;
  let a=1n<<BigInt(Math.ceil(x.toString(2).length/2));
  for(;;) {const b=(a+x/a)/2n;if(b>=a)return a;a=b;}
}
function sqrt(a) {
  if(a[0]<0n)throw Error('sqrt');
  const b=iroot(a[1]*SCALE);return [iroot(a[0]*SCALE), b*b===a[1]*SCALE?b:b+1n];
}
const z=rational(0),one=rational(1),d=rational(9,200),b=[...rational(-3883029695,10000000000)];
b[1]=rational(-3883029692,10000000000)[1];
function jets(v,h,early,n) {
  const constant=a=>[a,...Array(n).fill(z)], C=(a,b=1)=>constant(rational(a,b));
  const plus=(a,b)=>a.map((x,i)=>add(x,b[i])), minus=(a,b)=>a.map((x,i)=>sub(x,b[i]));
  const scale=(a,h)=>a.map(q=>mul(q,h));
  const times=(a,b)=>a.map((_,i)=>a.slice(0,i+1).reduce((s,x,j)=>add(s,mul(x,b[i-j])),z));
  function ratio(a,b) {const q=[];for(let i=0;i<=n;i++){
    let r=a[i];for(let j=1;j<=i;j++)r=sub(r,mul(b[j],q[i-j]));q.push(div(r,b[0]));
  }return q;}
  function root(a) {const q=[sqrt(a[0])];for(let i=1;i<=n;i++) {
    let w=a[i];for(let j=1;j<i;j++)w=sub(w,mul(q[j],q[i-j]));q.push(div(w,add(q[0],q[0])));
  }return q;}
  function power(a,k) {if(!k)return C(1);if(k===1)return a;
    const p=power(a,k>>1),q=times(p,p);return k%2?times(a,q):q;}
  const x=constant(v);if(n)x[1]=h;
  const x2=power(x,2),w=root(minus(C(2),x2)), y=times(x,w), t=minus(C(1),x2);
  const yp=ratio(scale(t,rational(2)),w);
  const ypp=minus(ratio(scale(times(x,t),rational(2)),power(w,3)),ratio(scale(x,rational(4)),w));
  const rr=plus(plus(C(28,25),scale(y,rational(3,4))),scale(power(y,6),b));
  const ry=plus(C(3,4),scale(power(y,5),mul(rational(6),b)));
  const rv=times(ry,yp),rw=plus(times(ry,ypp),scale(times(power(y,4),power(yp,2)),mul(rational(30),b)));
  let F,Fv,be,al;
  if(early) {
    const a=scale(x,div(one,d)),a2=power(a,2);
    const qa=plus(minus(C(1),a),scale(a2,rational(2,7)));
    const qb=plus(minus(C(5),scale(a,rational(6))),scale(a2,rational(2)));
    const qc=plus(minus(C(20),scale(a,rational(30))),scale(a2,rational(12)));
    F=scale(times(power(a,5),qa),mul(d,d)); Fv=scale(times(power(a,4),qb),d);
    be=ratio(times(x,qa),qb); al=ratio(times(qa,qc),power(qb,2));
  } else {
    F=plus(minus(x2,scale(x,d)),scale(C(2,7),mul(d,d))); Fv=minus(scale(x,rational(2)),constant(d));
    be=ratio(F,Fv);al=ratio(scale(F,rational(2)),power(Fv,2));
  }
  const A=ratio(scale(minus(times(rv,al),times(rw,be)),rational(8)),rr);
  return {F,Fv,A};
}
function derivatives(J,P0,S0,h,order) {
  const P=[P0],S=[S0],PB=[];
  for(let i=0;i<order;i++) {
    let x=S[i];
    for(let j=1;j<=i;j++)x=sub(x,mul(J.F[j],PB[i-j]));
    PB.push(div(x,J.F[0]));
    let u=z,v=z;
    for(let j=0;j<=i;j++){
      u=add(u,mul(J.A[j],PB[i-j]));
      v=add(v,mul(J.Fv[j],P[i-j]));
    }
    const s=div(h,rational(i+1)); P.push(mul(u,s));S.push(mul(v,s));
  }
  return [P,S];
}
function integrate(count=1024,order=9,ratio=64) {
  if(!Number.isSafeInteger(count)||count<2||!Number.isSafeInteger(order)||order<2||!Number.isSafeInteger(ratio)||ratio<4)throw Error('panels/order');
  // All endpoints of numerical steps are dyadics. The exact d=9/200
  // interface is treated as an interval enclosing that rational endpoint.
  const start=rational(1,1n<<45n), near=jets([0n,start[1]],z,true,0);
  // B is a positive average of P. The Volterra integral inequality gives
  // |P-1|,|B-1| <= start*sup|A|/(1-start*sup|A|).
  const a=mul(start,[0n,mag(near.A[0])]), err=div(a,sub(one,a))[1];
  let P=[SCALE-err,SCALE+err],S=mul(P,jets(start,z,true,0).F[0]), steps=0;
  let left=start;
  for(const [end,early] of [[d,true],[one,false]]) {
    while(left[0]<end[0]) {
      const hmax=min(SCALE/BigInt(count), left[0]/BigInt(ratio));
      const r=left[0]+hmax>=end[0]?end:[left[0]+hmax,left[0]+hmax];
      const h=sub(r,left),box=[left[0],r[1]];
      const J=jets(left,h,early,order-1), E=jets(box,h,early,order-1);
      const B=div(S,J.F[0]), a=mul(h,[0n,mag(E.A[0])]);
      const C=div([0n,max(mag(P),mag(B))],sub(one,a))[1];
      // From the weighted-average formula for B, both P and B stay in
      // [-C,C]. In the Taylor remainder S is bounded by F times that box.
      const gap=mul(a,[C,C])[1], M=[P[0]-gap,P[1]+gap];
      const Bwhole=[min(B[0],M[0]),max(B[1],M[1])], Sm=mul(E.F[0],Bwhole);
      const t=derivatives(J,P,S,h,order-1), tail=derivatives(E,M,Sm,h,order);
      P=add(t[0].reduce(add,z),tail[0][order]);S=add(t[1].reduce(add,z),tail[1][order]);
      left=r;steps++;
    }
  }
  if(P[0]>0n||P[1]<0n)throw Error('shooting zero is outside the final enclosure');
  const R=add(add(rational(28,25),rational(3,4)),b), Rvv=mul(rational(-4),add(rational(3,4),mul(rational(6),b)));
  const F=sub(add(one,mul(rational(2,7),mul(d,d))),d), Fv=sub(rational(2),d);
  const B=div(S,F),amp=mul(mul(rational(28,25),rational(28,25)),mul(rational(28,25),rational(28,25)));
  const coef=mul(rational(-5,4),amp), Y=mul(coef,S);
  const E=mul(mul(rational(5,4),Fv),mul(rational(5,4),Fv));
  const G=add(mul(R,R),mul(rational(64,320000),mul(Y,Y)));
  const P1=mul(div(mul(rational(-8),mul(Rvv,div(F,Fv))),R),B);
  const Y2=mul(coef,mul(Fv,P1));
  const G2=mul(rational(2),add(mul(R,Rvv),mul(rational(64,320000),mul(Y,Y2))));
  // P(1)=r_v(1)=0 is the defining shooting boundary. Hence G_v=0.
  const K=div(sub(z,G2),mul(rational(2),mul(E,G)));
  return {P,S,f:sqrt(G),K,steps,count,order,ratio};
}
module.exports={integrate,SCALE};
if(require.main===module){
  const r=integrate(Number(process.argv[2]||1024),Number(process.argv[3]||9),Number(process.argv[4]||64));
  console.log(JSON.stringify({bits:400,...r},(_,v)=>typeof v==='bigint'?String(v):v));
}
