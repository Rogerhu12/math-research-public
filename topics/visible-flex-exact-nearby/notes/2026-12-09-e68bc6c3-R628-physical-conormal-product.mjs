/* Resolve the angular conormal at unchanged physical Dirichlet data. */
import {createHash} from 'node:crypto';
import {readFileSync,writeFileSync,unlinkSync} from 'node:fs';
import {join} from 'node:path';
import {readBalancedMeridianInput} from './2026-12-07-e68bc6c3-R580-balanced-meridian-input.mjs';

const old=new URL('./2026-12-07-e68bc6c3-R570-verified-polar-meridian.mjs',import.meta.url);
const bytes=readFileSync(old),blob=createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
if(blob!=='5af9e17d9736a138823c8fd49e82182459ce97c2')throw Error('different fixed-data verifier');
let code=bytes.toString();
function replace(before,after){
 if(code.split(before).length!==2)throw Error('unknown physical formula '+before);
 code=code.replace(before,after);
}
replace('d=hex(floatHex(C.d))','d=C.dQ');
replace('if(C.d >= -2.09 || C.d <= -2.12)','if(d[1]>=I("-2.09")[0] || d[0]<=I("-2.12")[1])');
replace('return {...wide,rawWeakWiener:',String.raw`const K=24,mw=4;
 const mag=a=>[absTop(a),absTop(a)], half=x=>div(x,two), tr=a=>each(K,j=>j?half(a[Math.abs(j)]):a[0]);
 const vs=tr(V),ps=tr(B),vc=om(vs),pc=om(ps);
 const diff=vs.map((v,i)=>mul(I(3*(i-K)),v));
 const second=vs.map((v,i)=>mul(I(-9*(i-K)**2),v));
 const sqp=p=>timesPoly(p,p);
 const deltaW=plus(scale(vc,two),scale(plus(plus(scale(pc,mul(two,B[0])),sqp(pc)),scale(sqp(diff),I(-1))),neg(invw)));
 const cl=plus([cw],scale(plus(second,scale(pc,u)),invw));
 function highPart(row,data,torder){
  let z=tail(data,torder);
  for(let j=K+1;j<=N;j++)z=add(z,mul(wt[j],mul(I((3*j)**torder),mag(row[j]))));
  return z;
 }
 const tv=highPart(V,v,0),ta=highPart(V,v,1),taa=highPart(V,v,2),tp=highPart(B,p,0);
 const deltaCoef=mul(invw,add(taa,mul(mag(u),tp)));
 const deltaMetric=add(mul(two,tv),mul(invw,add(diffSquare(wrnorm(ps),tp),diffSquare(wrnorm(diff),ta))));
 const localNorm=wrnorm(deltaW),ratio=div(localNorm,W0);
 if(ratio[1]>=I('.2')[0])throw Error('conormal binomial ratio');
 const denLo=sub(W0,localNorm),wm=base[0]<denLo[0]?base:denLo;
 if(wm[0]<=I(4)[1])throw Error('physical nonconstant conormal denominator');
 const jlower=div(one,mul(wm,rt(wm))),j0=div(one,mul(W0,rt(W0)));
 const metricFee=mul(jlower,add(deltaCoef,mul(wrnorm(cl),mul(div(I('1.5'),wm),deltaMetric))));
 let termP=[one],series=[one],bin=one,qpower=one;
 const rat=scale(deltaW,div(one,W0));
 for(let i=1;i<=mw;i++){
   termP=timesPoly(termP,rat);bin=mul(bin,div(I(-(2*i+1)),I(2*i)));qpower=mul(qpower,ratio);
   series=plus(series,scale(termP,bin));
 }
 const next=mul(mag(bin),div(I(2*mw+3),I(2*mw+2)));
 const tailSeries=div(mul(next,mul(qpower,ratio)),sub(one,mul(I('1.5'),ratio)));
 const polyFee=mul(wrnorm(cl),mul(j0,tailSeries));
 const density=scale(timesPoly(cl,series),j0);
 const normal=each(N,j=>j?half(osc[Math.abs(j)-1]):b0);
 if(jmax(g.h)>N || jmax(g.phi)>N)throw Error('witness support exceeds full slope tape');
 const product=timesPoly(density,normal);
 const normTail=add(tail(p,0),tail(v,1));
 const oscill=add(bosc,normTail),cFee=mul(add(metricFee,polyFee),wrnorm(normal));
 const rm=add(mul(add(mag(A0),ad),bmean),add(mul(ad,oscill),cFee));
 const ro=add(mul(ad,bmean),add(mul(add(mag(A0),ad),oscill),cFee));
 const centers=Array.from({length:355},(_,i)=>get(product,i).map(String));
 return {centers,meanFee:String(rm[1]),oscFee:String(ro[1]),primFee:String(rawPrimitiveRemainder[1]),
   convolution:{harmonics:K,binomialOrder:mw,metricRadius:upper(deltaMetric[1]),coefRadius:upper(deltaCoef[1]),
   relativeMetric:upper(ratio[1]),polyFee:upper(polyFee[1]),densityFee:upper(metricFee[1]),normalTail:upper(normTail[1]),
   productArithmetic:upper(cFee[1]),bmean:upper(bmean[1]),bosc:upper(bosc[1]),D0:upper(mag(A0)[1]),Dvariation:upper(ad[1])},
   ...wide,rawWeakWiener:`);
code+=String.raw`
export function angularProductAtWitness(state,model){
 if(state.degree!==96||state.warp!==.43||model.J!==12||model.K!==44)throw Error('different physical datum');
 const {side,J,K,best}=model;
 const P=pairedFieldPrimitives(),cap=actualPolarTracePrimitives(),m=fixedCutMetrics(P)[side];
 const u=Number(m.u[0])/2**128,C=approximateRadial(best.ac,side,u,J,K,12);
 Object.assign(C,{J,K,dQ:best.dQ.map(BigInt)});
 const cur=verifyRadialTrial(P,C,side,m,101);
 const v=state.Z[side?state.Z.length-1:0],z=verifyScalarTrial(P,cap,v,C,cur,m,side,101);
 if(z.physicalMeanMisfit!==best.physicalMeanMisfit || z.physicalAngularMisfit!==best.physicalAngularMisfit ||
    z.primFee!==best.primFee)throw Error('different fixed witness or true curvature radius');
 return {side,J,K,best:{...z,ac:best.ac,dQ:best.dQ,pass:best.pass}};
}`;
const tmp=new URL('./.r628-full-angular-conormal-'+process.pid+'.mjs',import.meta.url);
writeFileSync(tmp,code,{flag:'wx'});
try{
 const {angularProductAtWitness}=await import(tmp.href), packet=readBalancedMeridianInput(process.argv[2]);
 const source=join(process.argv[3],'calibrated-original-polar-rows-48288526509'),out=process.argv[4];
 for(let e=0;e<2;e++){
  const row=angularProductAtWitness(packet.cutState,JSON.parse(readFileSync(join(source,'calibrated-cap-'+e+'.json'))));
  writeFileSync(join(out,'calibrated-cap-'+e+'.json'),JSON.stringify(row)+'\n');
  const z=row.best;
  console.log('FULL_R497_CONORMAL_PRODUCT',JSON.stringify({side:e,meanFee:z.meanFee,oscFee:z.oscFee,primFee:z.primFee,...z.convolution}));
 }
}finally{unlinkSync(tmp);}
