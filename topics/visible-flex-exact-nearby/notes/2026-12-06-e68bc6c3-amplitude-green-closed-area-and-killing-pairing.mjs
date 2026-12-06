import {ONE,I,U,Z,add,sub,mul,div,sq,abs,min,max,scale,exp,log,sqrt,toFloat,fromHex} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';
export function massAllocation(harmonic,data,prior){
 if(prior.stateSha256!=='27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203'||harmonic.degree!==24||harmonic.HRows!==848||harmonic.HCols!==25||cellIdentity(data)!=='exp(-4)')throw Error('input identity');
 const p=x=>[x,x],Lq=x=>p(x[0]),pos=x=>p(max(0n,x[1])),D=I('.0853'),
  eps=I('.00001'),um=I('1.001'),ds=I(1/128),N=12*128,t0=4.625,t1=6.8125,
  s=sqrt(sub(U,sq(I('.998')))),sJoin=log(div(add(exp(I(4)),sqrt(sub(sq(exp(I(4))),sq(I('.998'))))),add(U,s))),
  L=fromHex(data.knots.at(-1)[0]),w1=prior.wAtOuterJoin.map(v=>I(v)),wmax=I('1.722'),un=w1[1][1],
  center=I(harmonic.normalization.center),T=harmonic.time.map(I),bytes=typeof Uint8Array.fromBase64==='function'?Uint8Array.fromBase64(harmonic.HBinary64LE):Uint8Array.from(Buffer.from(harmonic.HBinary64LE,'base64')),
  dv=new DataView(bytes.buffer,bytes.byteOffset,bytes.byteLength),h=T.map((_,i)=>{let a=abs(sub(I(dv.getFloat64(8*25*i,true)),center));
    for(let j=1;j<25;j++)a+=abs(I(dv.getFloat64(8*(25*i+j),true)));return a;});
 function southW(t){const x=exp(sub(t,sJoin));return div(scale(x,2),add(add(U,s),mul(sub(U,s),sq(x))));}
 function northY(t){const x=exp(scale(sub(sub(t,sJoin),L),2)),y=div(U,x);return sqrt(add(I('.4175'),add(mul(I('.29125'),add(x,y)),mul(I('.375'),sub(x,y)))));}
 const n1=mul(p(un),northY(I(t1))),a0=southW(I(t0)),growth=exp(scale(mul(ds,um),1,2)),newScale=exp(eps),
  rw=I('1.0837'),r0=I('2.1021'),cutWmin=I('.6314'),rAux=sqrt(sub(sq(r0),cutWmin)),
  metric=directedR487Metric(data,{eta:4.061398403453756e-6,lambda:6.581255954053919e-7,order:0}),lo0=t0*128,hi1=t1*128,
  nCap=div(mul(I('.00021526'),exp(scale(eps,2))),sq(I('2.05'))),
  lowerArea=div(I(2),add(U,mul(I('.0002'),exp(mul(I('13.7'),eps))))),normal=I('1.99947'),
  w=[],f=[],r=[],ws=[],ui=[],innerUpper=[];let i=0,j=0,forward=log(a0),back=log(p(un));
 const err=mul(I('9.55'),scale(sq(ds),1,4)),half=scale(mul(um,ds),1,2);
 for(let k=lo0;k<hi1;k++){const x=sub(I((k+.5)/128),sJoin),b=metric.evaluate(x,U,x);
  ui[k]=add(mul(ds,add(b.u[0],[-abs(b.uError),abs(b.uError)])),[-err[1],err[1]]);
  innerUpper[k]=exp(add(forward,half))[1];forward=add(forward,ui[k]);}
 for(let k=hi1-1;k>=lo0;k--){innerUpper[k]=min(innerUpper[k],exp(add(back,half))[1]);back=sub(back,ui[k]);}
 function radiusFloor(arc){const f=max(0n,sub(rAux,arc)[0]);return p(max(rw[0],sqrt(add(cutWmin,sq(p(f))))[0]));}
 for(let k=0;k<N;k++){const t=k/128,y=I(t+1/256);let v;
   if(t<t0)v=southW(y);else if(t>=t1)v=div(n1,northY(y));else v=p(innerUpper[k]);
   w[k]=p(min(wmax[1],mul(v,growth)[1]));ws[k]=mul(w[k],newScale); 
   while(i<T.length-2&&T[i+1][1]<sub(I(t),I('.002001'))[0])i++;j=Math.max(i+1,j);while(j<T.length-1&&T[j][0]<add(I(t+1/128),I('.002001'))[1])j++;
   let b=0n;for(let t=i;t<=j;t++)b=max(b,h[t]);const q=exp(p(b));f[k]=t>=.5&&t+1/128<=11.4375?Lq(div(I(4),sq(add(q,div(U,q))))):Z;
 }
 let arc=Z;for(let k=0;k<N;k++){arc=add(arc,mul(ds,ws[k]));r[k]=radiusFloor(arc);}
 arc=Z;for(let k=N-1;k>=0;k--){arc=add(arc,mul(ds,ws[k]));r[k]=p(max(r[k][0],radiusFloor(arc)[0]));}
 const rawW=w.reduce((s,v)=>add(s,mul(ds,sq(v))),Z),
  baseline=mul(D,I(prior.weightedWSquaredIntegralLower)),excess=sub(sub(lowerArea,mul(D,rawW)),nCap),
  cap=w.map((v,k)=>mul(mul(ds,sq(v)),sub(div(sq(newScale),sq(r[k])),D)));
 let best=Z,bestI=0;const simple=[];
 for(let i=0;i<=200;i++){const x=I(i/200);let b=add(baseline,mul(x,excess));
  for(let k=0;k<N;k++)b=sub(b,mul(pos(sub(x,f[k])),cap[k]));
  if(b[0]>best[0]){best=b;bestI=i;}if(i%20===0)simple.push(toFloat(b)[0]);}
 return {scope:'true closed augmented root, abs(kappa)<=.0001, scalar and metric jet norm<=.00001',realCutRadiusFloor:2.1021,distinctCentralMidpoints:hi1-lo0,
   annularWSquaredIntegralUpper:toFloat(rawW)[1],capGammaAreaUpperPerTwoPi:toFloat(nCap)[1],totalAreaLowerPerTwoPi:toFloat(lowerArea)[0],excessLowerPerTwoPi:toFloat(excess)[0],
   quantile:bestI/200,unscaledBulkPerTwoPi:toFloat(best)[0],normalizedBulkPerTwoPi:toFloat(mul(normal,best))[0],lowerAtTenths:simple};
}
function cellIdentity(x){return x.southCutW;}
export function localizedKillingPrice(){
 const eps=I('.00001'),j=mul(I('13.7'),eps),factor=exp(j),ak=mul(I('.0002'),factor),
  A=div(I(2),sub(U,ak)),K=add(U,ak),L=div(mul(I('1.722'),exp(eps)),I('1.0837')),D=div(I('4.424261'),I('.6314')),
  cut=I('.00026760'),energy=add(mul(mul(K,sq(L)),A),mul(D,scale(cut,50))),
  mu=add(sqrt(mul(scale(A,2),energy)),cut),effectiveError=mul(scale(mu,2),sub(factor,U));
 if(mu[1]>=I('4.55')[0]||effectiveError[1]>=I('.001248')[0])throw Error('localized Killing budget');
 return {annularRootAreaUpperPerTwoPi:toFloat(A)[1],KUpper:toFloat(K)[1],normConversion:toFloat(L)[1],
   localizedEnergyPerTwoPiPerCoordinateSupSquared:toFloat(energy)[1],cutoffDivergenceL1PerTwoPiPerCoordinateSup:toFloat(mu)[1],
   profilePairingChangePerTwoPiPerCoordinateSup:toFloat(effectiveError)[1]};
}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('amplitude-green-closed-area-and-killing-pairing.mjs')){
 const {readFileSync}=await import('node:fs'),read=name=>JSON.parse(readFileSync(new URL(name,import.meta.url),'utf8')),
  h=read('./2026-12-06-e68bc6c3-R487-scalar-harmonic-coordinate-checkpoint.json'),d=read('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),
  prior=read('./2026-12-06-e68bc6c3-amplitude-green-bulk-and-effective-profile-receipt.json').bulk;
 console.log(JSON.stringify({mass:massAllocation(h,d,prior),killing:localizedKillingPrice()},null,2));
}
