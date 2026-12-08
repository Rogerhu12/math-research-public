import { I, add, sub, mul, div, exp, sqrt, toFloat } from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import { readFileSync } from 'node:fs';
import { createHash } from 'node:crypto';

const dataName = '2026-12-08-e68bc6c3-R603-two-sided-base-jets-receipt.json';
const metName = '2026-12-08-e68bc6c3-R603-moving-root-metric-jets-receipt.json';
function input(name,hash){
  const data=readFileSync(new URL(name,import.meta.url));
  if(createHash('sha1').update('blob '+data.length+'\0').update(data).digest('hex')!==hash)
    throw Error('changed input '+name);
  return JSON.parse(data);
}
export function shoulder(row,metric,side){
 const m=(...args)=>args.map(I).reduce(mul), a=(...args)=>args.map(I).reduce(add);
 const d=(num,den)=>div(I(num),I(den)), x=t=>exp(I(t)), rt=t=>sqrt(I(t)), sq=t=>m(t,t);
 const wl=d(1,'1.112'),R='.07158',T='.00014',N=I(1062),K=I(side?'2.288':'20.573');
 if(I(metric.decimal.kappa[1])[1]>=K[0]) throw Error('root curvature slope');
 const gs=I(side?'1.923982':'6.088852'),gw=I(side?'2.180195':'6.646967');
 const C=row.minusCLower,W=row.WLower,b=d(row.M,C),lc=d(6,R),cc2=d(36,sq(R));
 const wx=m(2,a(m(row.p,row.M),m(row.a,row.C))),wlog=d(wx,W);
 const sx=d(a(row.pa_tau,m(row.u,row.pa)),sq(wl)),mx=d(a(row.aa_tau,m(row.u,row.aa)),sq(wl));
 const bx=a(d(mx,C),m(b,lc)), bxx=a(d(m(740,mx),C),m(2,bx,lc),m(b,cc2));
 const ss=a(1,d(a(row.v_tau_tau,m(row.u,row.p)),sq(wl))),fr='.00061',fx=a(m(row.C,sx),m(ss,row.C,lc),m(2,row.M,mx),d(m(K,T,wx),sq(wl)));
 const H=a(d(m(row.u,ss),C),d(m(row.p,fr),m(W,C)));
 const Hx=a(d(m(row.u,a(sx,m(ss,lc))),C),d(a(m(row.pa,fr),m(row.p,a(fx,m(fr,a(wlog,lc))))),m(W,C)));
 const Q=d(m(row.w,row.C),rt(W)),iq=d(rt(row.W),m(wl,C)),J=x(m(bx,T)), D=d(m(x(m(H,T)),iq),m(wl,W));
 const A=m(x(m(H,T)),row.w,row.W,iq),lo=d(m(wl,W),m(Q,x(m(H,T))));
 const Ax=m(A,a(m(J,wlog),lc,d(wlog,2),m(T,J,Hx)));
 const Jx=m(sq(J),T,bxx),qt=rt(J),qtx=m(qt,a(Jx,m(N,J)));
 const err=m(qt,a(sub(J,I(1)),m(N,b,T)));
 const main=d(sub(m(lo,a(1,d(1,J))),m(A,sq(err))),2);
 const grad=m(d(m(gs,K,T,T,T),12),a(m(rt(D),a(Ax,m(N,A))),m(2,rt(A))),rt(D),a(m(Ax,qt),m(A,qtx)));
 const v=d(a(m(2,K,T),d(m(3,sq(row.w),fr),W)),m(W,rt(W)));
 const pot=d(m(gw,v,J,sq(A),qt,sq(T)),6),fee=a(grad,pot),gap=sub(main,fee);
 const up=t=>toFloat(t)[1],down=t=>toFloat(t)[0];
 return {alphaMin:down(lo),alphaMax:up(A),J:up(J),driftError:up(err),principal:down(main),gradient:up(grad),potential:up(pot),gap:down(gap)};
}
export function farPort(row,side){
 const m=(...v)=>v.map(I).reduce(mul), a=(...v)=>v.map(I).reduce(add),
       d=(u,v)=>div(I(u),I(v)), minus=(u,v)=>sub(I(u),I(v)), rt=v=>sqrt(I(v));
 const T=I('.00014'),K=I(side?'2.288':'20.573'),R=I(side?'.0075':'.0065'),Rbig=I('.07158'),wl=d(1,'1.112');
 const h=d(minus(Rbig,R),a(Rbig,R)),C=m(h,row.minusCLower),W=m(h,row.WLower),Wh=d(row.W,h);
 const L=exp(m(300,R)),M=d(m(L,a(row.pa,m(row.u,row.a))),m(wl,wl)),
       M1=d(m(L,a(row.aa_tau,m(row.u,row.aa))),m(wl,wl));
 const cb=a(d(M1,C),d(m(6,M),m(C,minus(Rbig,R))));
 const J=exp(m(T,cb)),rr=d(R,m(3,J)),A=d(m(J,Wh,rt(Wh)),C),D=d(J,m(wl,wl,C,rt(W)));
 const S=a(1,d(m(L,a(row.v_tau_tau,m(row.u,row.p))),m(wl,wl))),
       F=a(d(m(S,row.C),h),m(M,M),d(m(K,T,Wh),m(wl,wl))),
       V=d(a(m(2,K,T),d(m(3,row.w,row.w,F),W)),m(W,rt(W)));
 const k0=rt(m(A,V,J)),k1=rt(m(A,D,K,T)),lambda=d(k0,A),rho=d(k1,A),ed=m(exp(I(1)),T);
 const delta=d(m(ed,k1),minus('.8',m(ed,k0))),r=d(minus(rr,delta),J);
 const trialmax=[lambda,m(1062,rho)].sort((u,v)=>u[1]<v[1]?-1:1)[1];
 const exponent=minus(m(1062,rr),m(3,20480,r));
 const weight=m(rt(2),rt(709),5),base=m(weight,exp(exponent));
 const chart=m(side?'.919527625130':'1.007004839444','1.671',side?'1.349100':'1.418831');
 const labrad=d(m(3,r),chart),labbase=m(weight,exp(minus(m(1062,rr),m(20480,labrad))));
 const lab=[d(m(labbase,trialmax),lambda),m(labbase,T,A),m(labbase,chart,J,trialmax),m(labbase,chart,J)];
 const block=[d(m(base,trialmax),lambda),m(base,T,A),m(base,J,trialmax),m(base,J)];
 return {initialTheta:toFloat(rr)[0],outputTheta:toFloat(r)[0],coefficientGrowth:toFloat(J)[1],
         block:block.map(v=>toFloat(v)[1]),labelRadius:toFloat(labrad)[0],rootLabelBlock:lab.map(v=>toFloat(v)[1])};
}

if(process.argv[1]?.endsWith('R596-physical-shoulder-ports.mjs')){
 const rows=input(dataName,'ff5d8b4b6f7ce820c9cbe075c5f9d8e601a64182').sides;
 const metric=input(metName,'1b778da80d3646a1760d19a44fb8441da44198bb').rows;
 console.log(JSON.stringify(rows.map((r,i)=>({physical:shoulder(r,metric[i],i),far:farPort(r,i)}))));
}
