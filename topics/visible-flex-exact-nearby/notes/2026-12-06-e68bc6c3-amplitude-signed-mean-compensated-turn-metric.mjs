import {I,U,Z,ONE,rat,add,sub,mul,div,sq,sqrt,neg,exp,abs,max,min,scale,toFloat,fromFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {supportMetricLadder} from './2026-12-06-e68bc6c3-amplitude-scalar-witness-global-metric-enclosures.mjs';
export function compensatedMetricColumn(metric,{cells=8192}={}){
 if(cells%32||cells<4096)throw Error('unresolved shape partition');
 const h=rat(1n,3072n),a=rat(1n,1024n),nu=I('.00002'),l=I('2.23'),u=I('2.317'),N=BigInt(cells),dx=rat(1n,N),
  pt=x=>[x,x],pos=x=>[max(0n,x[0]),max(0n,x[1])],eps=div(nu,h),y=I(32),r32=rat(32n,31n),
  // For 0<x<=1/32, q<=32/(31x), exp(4-q)<=exp(4-1/x);
  // exp(-1/x)/x^j increases for x<=1/32, 0<=j<=4.
  qmax=mul(y,r32),tiny=scale(exp(I(-28)),1,32),tiny1=mul(tiny,sq(qmax)),
  tiny2=mul(tiny,add(sq(sq(qmax)),add(scale(sq(qmax),2),scale(mul(qmax,sq(qmax)),2)))),
  c22=exp(mul(I(22),mul(h,add(U,a)))),metricRadius=supportMetricLadder(metric)(6.2304-4.631767316312726,6.2312-4.631767316312726);
 if(metricRadius[0]*.9999799<=1.589)throw Error('lower radius');
 let positive=Z,negative=Z,i0=Z,i1=Z,peakD=0n,peakD1=0n,peakP=0n,minM=ONE,minMargin=ONE;
 for(let j=0;j<cells;j++){
  const x=rat(BigInt(j),N),X=[x[0],rat(BigInt(j+1),N)[1]],s=add(a,X);
  let b,d,dd;
  if(j<cells/32||j>=cells-cells/32){b=[0n,tiny[1]];d=[-tiny1[1],tiny1[1]];dd=[-tiny2[1],tiny2[1]];}
  else{const v=div(U,mul(X,sub(U,X))),z=sub(U,scale(X,2)),v2=sq(v);
   b=scale(exp(sub(I(4),v)),1,32);d=mul(b,mul(z,v2));
   dd=mul(b,sub(sub(mul(sq(z),sq(v2)),scale(v2,2)),scale(mul(sq(z),mul(v,v2)),2)));}
  const p=abs(dd),fl=sub(mul(l,s),mul(eps,pt(p))),fu=add(mul(u,s),mul(eps,pt(p)));
  if(fl[0]<=0n)throw Error('the new negative band lost its sign');
  positive=add(positive,mul(dx,div(pos(dd),sqrt(fu))));negative=add(negative,mul(dx,div(pos(neg(dd)),sqrt(fl))));
  i0=add(i0,mul(dx,b));i1=add(i1,mul(dx,pt(abs(d))));peakD=max(peakD,p);peakD1=max(peakD1,abs(d));peakP=max(peakP,abs(b));
  minM=min(minM,fl[0]);minMargin=min(minMargin,div(fl,s)[0]);}
 const head=scale(mul(sqrt(h),sub(div(positive,c22),mul(negative,c22))),1,2),
  h2=sq(h),h3=mul(h,h2),rawMean=div(mul(I(82),add(mul(h2,i1),mul(h3,i0))),I('3.998')),
  nonLeading=mul(c22,add(mul(I(39),mul(h2,i1)),mul(I(109),mul(h3,i0)))),
  direct=div(sub(head,nonLeading),I('1.154693')),total=sub(direct,mul(I('11.224'),rawMean)),
  deltaC=add(I('.000000000001225'),mul(nu,rawMean)),cutFee=mul(I('1.17'),mul(I(3),mul(I('11.224'),I('.000000000001225')))),
  width=mul(nu,mul(I(3),total)),radius=mul(I('.848'),width),eBudget=sub(radius,cutFee),
  logFee=mul(nu,mul(h2,pt(peakP))),slopeFee=div(mul(nu,mul(h,pt(peakD1))),I('1.589')),curvFee=div(mul(nu,pt(peakD)),sq(I('1.589')));
 if(curvFee[1]>=I('.00001')[0]||deltaC[1]>=I('.00000001')[0]||total[0]<=0n)throw Error('joint physical column budget');
 return {stateSha256:'27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203',cells,radialWindowWidth:'1/3072',rootGapInWidths:'1/1024',
  halfParameter:.00002,baseMetricRadiusLower:metricRadius[0],windowSlope:[2.23,2.317],profileSup:toFloat(pt(peakP))[1],firstDerivativeSup:toFloat(pt(peakD1))[1],secondDerivativeSup:toFloat(pt(peakD))[1],profileIntegralUpper:toFloat(i0)[1],
  absoluteFirstIntegralUpper:toFloat(i1)[1],curvaturePerDistanceLower:toFloat(pt(minMargin))[0],singularIntegralPositive:toFloat(positive),
  singularIntegralNegative:toFloat(negative),directLeadingColumnLower:toFloat(head)[0],regularVolumeUpper:toFloat(nonLeading)[1],meanCompensatorDerivativeUpper:toFloat(rawMean)[1],
  fullCompensatorUpper:toFloat(deltaC)[1],unnormalizedPointwiseCombinedSlopeLower:toFloat(total)[0],normalizedHalfExcursionLower:toFloat(width)[0],
  maximumAllowedRealDefectAtUncompensatedCenter:toFloat(eBudget)[0],newLogMetricFee:toFloat(logFee)[1],newSlopeFee:toFloat(slopeFee)[1],newCurvatureFee:toFloat(curvFee)[1]};}
if(typeof process!=='undefined'&&process.argv[1]?.endsWith('amplitude-signed-mean-compensated-turn-metric.mjs')){
 const{readFileSync}=await import('node:fs'),metric=JSON.parse(readFileSync(new URL('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json',import.meta.url),'utf8'));console.log(JSON.stringify(compensatedMetricColumn(metric),null,2));}