import {I,U,Z,fromFloat,add,sub,mul,div,scale,abs,exp,sqrt,sq,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';

export function projectedMovingRoots(data,old,selected=null){
 const opt={lambda:old.lambdaMetric,order:9};
 const m=directedR487Metric(data,{...opt,eta:old.eta}),m0=directedR487Metric(data,{...opt,eta:0}),m1=directedR487Metric(data,{...opt,eta:1});
 const radius=I(selected?.eta||'1.879e-10')[1],eta=[-radius,radius];
 function at(box){
  const x=sub(box,m.southJoin),B=m.evaluate(x,U,x),L=m0.evaluate(x,U,x),H=m1.evaluate(x,U,x);
  if([B,L,H].some(a=>abs(a.kError)||abs(a.uError)))throw Error('local germ contains a flat error');
  const d=L.k.map((a,i)=>sub(H.k[i],a));
  const K=B.k.map((k,i)=>add(k,mul(eta,d[i])));
  const vu=B.u.map((k,i)=>sub(H.u[i],L.u[i]));
  const W=B.u.map((k,i)=>add(k,mul(eta,vu[i])));
  return {K,d,u:W,vu};
 }
 return old.roots.map((p,i)=>{
  const t=[BigInt(p.lowerQ160),BigInt(p.upperQ160)],w=I('4e-10')[1];
  const z=at(t),first=at([t[0]-w,t[1]+w]),ds=mul(eta,div(z.d[0],first.K[1]));
  if(abs(ds)>=w||first.K[1][0]*first.K[1][1]<=0n)throw Error('unproved root capture');
  const raw=abs(ds),interval=[t[0]-raw,t[1]+raw],a=at(interval);
  const wide=I('.00025')[1],local=at([interval[0]-wide,interval[1]+wide]);
  const etaMax=[0n,radius],shift=[0n,raw],A=(...x)=>x.reduce(add,Z),P=(...x)=>x.reduce(mul,U);
  const oldW=i?[I('1.5927925183504474')[0],I('1.5927925183504532')[1]]:[I('1.0019709582258167')[0],I('1.0019709582258176')[1]],uAbs=[0n,abs(a.u[0])];
  const wLog=A(mul(I('1.235'),etaMax),mul(uAbs,shift)),newW=mul(oldW,exp([-wLog[1],wLog[1]]));
  const row=selected?.jets?.[i],v=I(row?.[0]||'9.605e-9'),zp=I(row?.[1]||(i?'6.655e-8':'9.430e-8')),za=I(row?.[2]||(i?'9.791e-9':'1.540e-8')),zC=I(row?.[5]||(i?'6.222e-8':'1.189e-7')),du=mul(etaMax,[0n,abs(a.vu[0])]),dg=mul(I('1.235'),etaMax);
  const dist=sqrt(add(sq(zp),sq(za))),grad=add(I('2.106'),dist);
  const dW=A(scale(v,2),P(add(I('4.212'),dist),dist),P(sq(grad),sub(exp(scale(dg,2)),U)));
  const dC=A(zC,P(div(grad,I('.995')),du),P(I('8.54'),sub(exp(scale(dg,2)),U)));
  const logQat=A(dg,div(dC,I('.3869')),div(dW,I('1.259')));
  const qOld=i?[I('.9195273961498135')[0],I('.919527396149947')[1]]:[I('1.0070042426722345')[0],I('1.0070042426723733')[1]];
  // Original infinity costs from the R536 quintic and the locked constant. Neither shell touches the roots.
  const oldAdjustment=A(div(I('8.287e-11'),I('.387')),div(I('3.488e-10'),I('1.259')),div(I('8.960e-11'),I('.629')));
  const total=A(oldAdjustment,logQat,mul(I('22'),shift)),meanQ=mul(qOld,exp([-total[1],total[1]]));
  return {side:i,displacement:toFloat([0n,raw])[1],intervalQ160:interval.map(String),interval:toFloat(interval),
  radius:toFloat(newW),meanQ:toFloat(meanQ),fieldAndMetricWChange:toFloat(dW)[1],fieldAndMetricCChange:toFloat(dC)[1],partialEtaK:toFloat(z.d[0]),rootUEta:toFloat(a.vu[0]),rootUTaylor:a.u.slice(0,4).map(toFloat),rootKTaylor:a.K.slice(1,7).map(toFloat),
  collarWidth:'.00025',collarKprime:toFloat(local.K[1]),collarKsecondHalf:toFloat(local.K[2]),
  collarKthirdSixth:toFloat(local.K[3]),collarDEtaK:toFloat(local.d[0])};
 });
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('projected-moving-roots.mjs')){
 const {readFileSync}=await import('node:fs'),read=x=>JSON.parse(readFileSync(new URL(x,import.meta.url),'utf8'));
 console.log(JSON.stringify(projectedMovingRoots(read('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),read('./2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json')),null,2));
}
