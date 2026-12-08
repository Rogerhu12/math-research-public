import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {positivePortQ} from './2026-12-08-e68bc6c3-R607-whole-positive-poisson-ports.mjs';

export function shoulder(side,N,J){
 if(![0,1].includes(side)||!Number.isInteger(N)||N<0||N>354||!Number.isInteger(J)||J<20480||J>196608)throw Error('invalid side or band');
 const {I,add,sub,mul,div,sq,sqrt,exp,log,toFloat}=A;
 const m=(...v)=>v.map(I).reduce(mul),p=(...v)=>v.map(I).reduce(add),d=(x,y)=>div(I(x),I(y)),hi=(x,y)=>x[1]>y[1]?x:y;
 const t=I('.00014'),R=I('.0024'),s=I('.000161'),O=I('.005'),W=I('2.2'),w=I(side?'1.58':'.995'),wu=I(side?'1.61':'1.01'),b=I(side?'.404':'.454'),wl=I(side?'.94':'.53'),K=I(side?'2.288':'20.573');
 const nc=m(3,N),k0=I('2.718282'),cl=d(d('1.477','.242'),sub(O,R)),B=exp(m(t,cl)),r0=d(R,B),A0=d(m(B,W,sqrt(W)),b),D=d(B,m(sq(w),b,sqrt(wl))),V=d(p(m(2,K,t),d(m(3,sq(wu),'.14'),wl)),m(wl,sqrt(wl))),VJ=m(V,B);
 const mass=sqrt(d(VJ,A0)),rho=sqrt(d(m(K,t,D),A0)),h0=sqrt(m(A0,VJ)),der=sqrt(m(A0,K,t,D)),loss=d(m(k0,t,der),sub(I('.8'),m(k0,t,h0))),r=d(sub(r0,loss),B);
 const low=m(sqrt(I(2*N+1)),exp(m(nc,r0))),heightScale=hi(mass,m(rho,nc)),base=m(5,low);
 const raw=[m(base,d(heightScale,mass)),m(base,t,A0),m(base,B,heightScale),m(base,B)];
 if(!(r[0]>0n))throw Error('empty physical output strip');
 const q=positivePortQ(side,Math.max(J,49152),N);
 const min=(a,b)=>a.map((v,i)=>v<b[i]?v:b[i]),pow=(a,z)=>exp(m(z,log(I(a))));
 const qweight=(v,exponent)=>{
  const log2=log(I(2)),e=exponent[0]/log2[1];
  const value=m(v,exp(sub(m([e*A.ONE,e*A.ONE],log2),exponent)));
  return {upper:toFloat(value)[1],powerOfTwo:-Number(e)};
 };
 const width=sub(r,q.rootDist);if(width[0]<=0n)throw Error('label outside shoulder strip');
 const delta=d(width,3),rr=sub(r0,delta),dn=sub(width,delta);
 const force=m(sqrt(I(2*N+1)),exp(m(nc,rr)),p(m(K,t,D,p(sq(nc),d(nc,delta))),VJ));
 const T=m(5,d(sq(t),2),A0,force);
 const incident=m(sqrt(B),q.realGain,exp(m(nc,B,q.rootDist))),dIncident=m(nc,B,q.rootJ,incident);
 const heights=[p(incident,T),raw[1]],slopes=[p(dIncident,d(m(q.rootJ,T),dn)),d(m(q.rootJ,raw[1]),width)];
 const momentum=[min(raw[2],m(5,t,force,B)),raw[3]];
 const physical=raw.map(z=>qweight(m(sqrt(I(2)),z),m(3,J,r)));
 const lambda=m(3,J);
 const label=[heights[0],heights[1],m(q.rootJ,momentum[0]),m(q.rootJ,momentum[1])].map(z=>qweight(m(sqrt(I(2)),z),m(lambda,s)));
 const out={side,J,physical,label,directed:Object.fromEntries(Object.entries({B,r0,r,A0,D,V,loss,force,T,incident}).map(([k,v])=>[k,toFloat(v)]))};
 if(J>=49152){
  const direct=m(pow('1.5',d(1,3)),'1.05',sqrt(I(2)),pow(lambda,d(1,6)),q.rootJ,q.me);
  out.standard=heights.map((z,i)=>{
   const lift=sqrt(p(m(p(d(1,q.l),d(q.l,3)),sq(z)),d(m(q.kt,sq(q.l),sq(slopes[i])),12)));
   const cost=qweight(m(direct,momentum[i]),m(lambda,s));
   const back=m(I(cost.upper),pow(2,cost.powerOfTwo));
   return toFloat(p(m(q.MU,q.normal,lift),back))[1];});
   const bodyR=I('.79'),Wfloor=I(side?'1.1245':'.6443'),F=I(side?'.000159047':'.000278767'),L=I(side?'5.75':'4.672');
   const Greal=d(m(sq(I('1.724')),F),m(Wfloor,sqrt(Wfloor))),nl=pow(d(6,m(q.kt,sq(lambda))),d(1,3));
   const local=a=>m(a,sqrt(a),q.Jb,bodyR),sum=p(m(sqrt(L),q.Cy,Greal),m(sqrt(q.K0),local(q.l)));
   const positive=m(q.normal,p(local(nl),d(m(q.beta,sqrt(q.K0),sum),q.crc)));
   const Yforce=m('2.5',sq(t),A0,B,bodyR),Fmom=m(5,t,sq(B),bodyR),Yx=d(m(q.rootJ,Yforce),width);
   const loadLift=sqrt(p(m(p(d(1,q.l),d(q.l,3)),sq(Yforce)),d(m(q.kt,sq(q.l),sq(Yx)),12)));
   const mCoeff=qweight(m(direct,Fmom),m(lambda,s)),directF=m(I(mCoeff.upper),pow(2,mCoeff.powerOfTwo));
   const negative=p(m(q.MU,q.normal,loadLift),directF);
   out.gauss={positive:toFloat(positive)[1],shoulder:toFloat(negative)[1],both:toFloat(p(positive,negative))[1],frozenAuxiliary:toFloat(p(q.kap,d(m(66,negative),bodyR)))[1]};
 }
 return out;
}

export function lowerPort(side){
 const {I,add,sub,mul,div,sq,sqrt,exp,toFloat}=A;
 const m=(...v)=>v.map(I).reduce(mul),p=(...v)=>v.map(I).reduce(add),d=(x,y)=>div(I(x),I(y)),pair=(s,n)=>I(side?n:s);
 const t=I('.00014'),n=I(1062),R=I('.005'),w=pair('.995','1.58'),wu=pair('1.01','1.61'),u=pair('.04468','.38956'),W=pair('1.667','1.739'),wl=pair('.64882','1.15093'),C=pair('3.042','.997'),cl=pair('.55570','.49507'),M=pair('.672','.172'),K=pair('20.573','2.288');
 const b=d(M,cl),old1=d(6,'.07158'),L=d(I('.000053'),cl),lc=p(m(p(1,L),old1),d(L,R)),mx=p(d(p(pair('11.347','1.643'),m(u,pair('2.010','.717'))),sq(w)),d('.000064',R)),cp=p(d(mx,cl),m(b,lc));
 const B=exp(m(t,cp)),Jx=m(sq(B),t,d(m(2,d('1.477','.242')),sq(R))),Wtheta=d(m(2,wu,p(m('1.531',M),m('.708',C))),wl);
 const A0=d(m(W,sqrt(W),B),cl),Am=d(m(wl,sqrt(wl)),m(C,B)),Ax=m(A0,B,p(m('1.5',Wtheta),lc,Jx)),D=d(B,m(sq(w),cl,sqrt(wl))),V=d(p(m(2,K,t),d(m(3,sq(wu),'.14'),wl)),m(wl,sqrt(wl)));
 const sc=I('.0024'),C0=pair('.454','.404'),W0=pair('.53','.94'),Bc=exp(m(t,d(d('1.477','.242'),sub(R,sc))));
 const Ac=d(m(Bc,'2.2',sqrt(I('2.2'))),C0),Dc=d(Bc,m(sq(w),C0,sqrt(W0))),Vc=d(p(m(2,K,t),d(m(3,sq(wu),'.14'),W0)),m(W0,sqrt(W0)));
 const a=I('.0012'),h=I('.0008');if(d(sc,Bc)[0]<=a[1])throw Error('complex drift');
 const order=m(I('2.718282'),t,p(sqrt(m(Ac,Vc,Bc)),d(sqrt(m(Ac,Dc,K,t)),sub(a,h))));
 if(order[1]>=I(1)[0])throw Error('series ratio');
 const budget=d(m(Ac,exp(m(n,a))),sub(I(1),order)),Ky=d(budget,h),err=m(sqrt(B),p(sub(B,I(1)),m(n,b,t)));
 const main=d(sub(m(Am,p(1,d(1,B))),m(A0,sq(err))),2);
 const terminal=m(sqrt(B),p(Ax,m(A0,p(Jx,m(n,B)))));
 const grad=d(m(K,t,sq(t),D,Ky,terminal),12),pot=d(m(V,B,sqrt(B),A0,budget,sq(t)),6);
 const gap=sub(sub(main,grad),pot);
 return Object.fromEntries(Object.entries({mx,cp,B,Jx,Am,A0,Ax,Wtheta,order,budget,Ky,err,main,grad,pot,gap,inv:d(1,gap)}).map(([k,v])=>[k,toFloat(v)]));
}

function verifiedInput(name,hash){
 const buf=readFileSync(new URL(name,import.meta.url));
 if(createHash('sha1').update('blob '+buf.length+'\0').update(buf).digest('hex')!==hash)throw Error('original input changed');
 return JSON.parse(buf);
}
export function checkRootDomain(){
 const metric=verifiedInput('2026-12-08-e68bc6c3-R603-moving-root-metric-jets-receipt.json','1b778da80d3646a1760d19a44fb8441da44198bb');
 const field=verifiedInput('2026-12-08-e68bc6c3-R603-two-sided-base-jets-receipt.json','ff5d8b4b6f7ce820c9cbe075c5f9d8e601a64182');
 const {I,add,sub,mul,div}=A,H=div(sub(I('.07158'),I('.0072')),add(I('.07158'),I('.0072')));
 function lt(x,y){if(I(x)[1]>=I(y)[0])throw Error('root box comparison');}
 for(const [side,r] of field.sides.entries()){
  const p=(s,n)=>I(side?n:s);
  lt(metric.rows[side].decimal.kappa[1],p('20.573','2.288'));
  lt(p('.53','.94'),sub(mul(H,I(r.WLower)),I('.000013')));
  lt(p('.454','.404'),sub(mul(H,I(r.minusCLower)),I('.000053')));
  lt(add(div(I(r.W),H),I('.000013')),'2.2');
  lt(p('.64882','1.15093'),sub(I(r.WLower),I('.000013')));lt(add(I(r.W),I('.000013')),p('1.667','1.739'));
  lt(p('.55570','.49507'),sub(I(r.minusCLower),I('.000053')));lt(add(I(r.C),I('.000053')),p('3.042','.997'));
  lt(add(I(r.M),I('.000064')),p('.672','.172'));
  lt(r.aa,p('2.010','.717'));lt(r.aa_tau,p('11.347','1.643'));lt(r.u,p('.04468','.38956'));
 }
}
if (process.argv[1] && new URL(import.meta.url).pathname===process.argv[1]) {
 checkRootDomain();console.log(JSON.stringify([0,1].map(lowerPort)));
 for(const J of [20480,32768,49152,65536,81920,98304,114688,131072,163840,196608])
  console.log(JSON.stringify([0,1].map(side=>shoulder(side,354,J))));
}
