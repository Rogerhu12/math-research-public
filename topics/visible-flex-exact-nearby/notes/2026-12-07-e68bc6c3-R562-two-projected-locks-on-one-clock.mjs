// Directed comparison at common material time inside the annulus of the original cuts.
import {I,Z,U,add,sub,mul,div,sq,sqrt,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readFileSync} from 'node:fs';
import {middleDirectionalRows} from './2026-12-07-e68bc6c3-R539-middle-radial-jet-prices.mjs';
import {polarDirectionalRows} from './2026-12-07-e68bc6c3-R539-outer-polar-green-prices.mjs';
const sum=(...x)=>x.reduce(add,Z),prod=(...x)=>x.reduce(mul,U),max=(a,b)=>[0n,a[1]>b[1]?a[1]:b[1]],top=x=>toFloat(x)[1];
export function relativeCross(mid,outer){
 const eta=div(I('5.601067e-9'),I(16)),eta3=div(I('2.135727e-9'),I(16)),eta7=div(I('3.46534e-9'),I(16));
 const ref=I('3.25e-6'),cur=I('3.30e-6'),s3=I(7/2048),s7=I(1/2048),gmm=max(mul(ref,sq(s3)),mul(cur,sq(s7))),
  gp=max(mul(ref,s3),mul(cur,s7)),gpp=max(ref,cur),g=I('1.235'),A=I('2.32'),Ap=I('.789'),App=I('3.132'),w=I('1.58'),u=I('.4');
 const log=sum(gmm,mul(g,eta)), slope=sum(gp,mul(I('22.87'),eta)),curve=sum(div(gpp,sq(w)),mul(I('2499.092'),eta));
 const sh=[mul(A,gmm),div(mul(A,gp),w),div(mul(Ap,gmm),w),div(mul(A,sum(gpp,mul(u,gp))),sq(w)),div(mul(Ap,sum(gp,mul(u,gmm))),sq(w)),div(sum(mul(App,gmm),prod(u,A,gp)),sq(w))];
 const q=[I('2.85e-12'),I('2.048e-11'),I('2.437e-12'),I('1.006e-9'),I('1.006e-9'),I('1.006e-9')].map(v=>mul(I(2),v));
 // The polar group and middle group outputs already use the base-frame strong tube.
 function rows(m){
   const r=middleDirectionalRows(mid,m).map(row=>row.map(x=>mul(I('2.24'),I(x))));
   const p=[false,true].flatMap(n=>polarDirectionalRows(outer,m,n).jets.map(row=>row.map(x=>mul(I(2),I(x)))));
   const cap=(rs)=>Array.from({length:6},(_,j)=>rs.reduce((v,row)=>max(v,row[j]),Z));
   const at=t=>r[mid.groups.findIndex((l,i)=>l<=t&&mid.groups[i+1]>t)];
   return {whole:cap([...r,...p]),negative:cap(r.filter((_,i)=>mid.groups[i+1]>4.66&&mid.groups[i]<6.24)),southRoot:at(4.6714),northRoot:at(6.23092)};
 }
 const a=rows(3),b=rows(7),both={};for(const k of Object.keys(a)){
   const shell=k==='southRoot'?Array(6).fill(Z):sh;
   // Smooth metric changes from w_b are bounded by gmm on the original Newton tube.
   // This conversion also works if the Hessian was quoted in the eta-shifted frame:
   // connection difference (u-u_b) normalized by w is <= 14 eta + gp/1.58.
   const v=a[k].map((v,j)=>sum(v,b[k][j])),ep=exp(mul(I(2),log)),grad=sum(v[1],v[2]),conn=mul(sum(mul(I(14),eta),div(gp,w)),grad);
   both[k]=v.map((v,j)=>top(sum(q[j],shell[j],j<1?v:j<3?mul(ep,v):sum(mul(ep,v),conn))));
 }
 const S=div(mul(I('2.221'),eta),I(20)),N=div(sum(cur,mul(I('4.467'),eta7),I('2e-15')),I('2.23256')),N3=div(mul(I('4.467'),eta3),I('2.2'));
 const derivativeUpper=sum(prod(exp(mul(I('.026651'),I('.000432'))),sqrt(div(I('.000432'),I('2.23256'))),I('1.001')),I('.000006'));
 const base7=sum(I('2.535e-10'),mul(cur,derivativeUpper),prod(I('1.006'),I('12.660'),I('3.46534e-9'))),base3=sum(I('2.635e-10'),mul(ref,I('.006784')),I('1.682e-8'));
 const endpoint7S=sum(div(prod(I('13.1'),I('3.46534e-9')),I('.384')),prod(I(3),div(prod(I('2.221'),eta7),I(20))));
 const endpoint7N=sum(mul(I('.242'),N),div(prod(I('13.1'),I('3.46534e-9')),I('1.26')));
 const physical7=sum(endpoint7N,div(base7,I('.599')),mul(I('3.72'),endpoint7S)),physical3=sum(I('6.0e-8'),div(base3,I('.599')),prod(I('3.72'),I('6.0e-8')));
 const joined=sum(physical7,physical3);
 return {physicalReferenceR516:{directDerivativeUpper:top(derivativeUpper),weightedOddChartSingleFoot:[top(base3),top(base7)],physicalSingleFoot:[top(physical3),top(physical7)],newOddEndpointDisplacement:[top(endpoint7S),top(endpoint7N)],sameClockBetweenFeet:top(joined),southReturnDifference:top(prod(I(2),I('2.842'),joined))},etaDifference:top(eta),logRadius:top(log),uDifference:top(slope),deltaKClockOverWBaseSquared:top(curve),sameMaterialJets:both,southRootDifference:top(S),northRootDifference:top(sum(N,N3))};
}
if(process.argv[1]?.endsWith('R562-two-projected-locks-on-one-clock.mjs')){
 const get=x=>JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R539-'+x+'-coefficient-receipt.json',import.meta.url)));
 console.log(JSON.stringify(relativeCross(get('middle-radial'),get('outer-polar')),null,2));
}
