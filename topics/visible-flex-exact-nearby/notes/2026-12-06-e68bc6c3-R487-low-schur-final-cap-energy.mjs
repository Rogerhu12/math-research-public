import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,I,as,add,sub,mul,div,sq,neg,one,two,zero,min,max,absTop,ep,upper}=pairedFieldPrimitives();
function isq(n){if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){let y=(x+n/x)>>1n;if(y>=x)return x;x=y;}}
const rt=a=>[isq(a[0]*ONE),isq(a[1]*ONE)+1n],high=a=>upper(a[1]),down=x=>Number(x)/2**128*(1-4e-15)-1e-15,tiny=a=>[0n,absTop(a)];
export function capFromFinalTrace(trace,side){
 const north=side===1,mu=[as(trace.physicalMeanEnclosure[0])[0],as(trace.physicalMeanEnclosure[1])[1]],S=[0n,as(trace.weightedUpper)[1]],ex=[ep(I('10.4')[0])[0],ep(I('10.4')[1])[1]],iv=div(one,ex),co=div(add(ex,iv),two),si=div(sub(ex,iv),two),xx=div(one,rt(add(I('.4175'),add(mul(I('.5825'),co),mul(I('.75'),si))))),
 w=north?[I('.0097332741')[0],I('.0097333034')[1]]:ep(I(-4)[0]),rho=north?mul(xx,rt(sub(I('.835'),mul(I('.3975'),sq(xx))))):mul(I('.998'),w),u=rt(sub(one,sq(rho))),H0=north?div(mul(xx,rt(I('.835'))),w):I('.998'),
 vMin=div(S,mul(I(3),I('2.0003'))),vtheta=div(S,I('2.0003')),r=I(north?'.00030':'.0025'),c=I('.9997');
 const inputFloor=I('2.09'),inputCeil=I('2.12');if(div(S,mul(w,mul(rho,inputFloor)))[1]>=I('.00296745')[0]||div(w,inputFloor)[1]>I('.02')[0]||mul(sq(inputFloor),I('1.001604'))[1]>=mul(two,mu)[0]||sq(inputCeil)[0]<=mul(two,mu)[1])throw Error('R484 admissible center bracket failed');
 let d0=[rt(div(mul(two,mu),I('1.001604')))[0],rt(mul(two,mu))[1]],T,x,delta,beta,hMean,hOsc,phip;
 for(let i=0;i<5;i++){
  const ww=mul(w,mul(rho,d0));T=div(S,ww);x=div(T,I('.989153'));delta=mul(I('.000343201'),x);beta=mul(I('1.0315'),x);const ab=mul(x,add(I('.013'),delta));
  hMean=div(add(neg(div(w,d0)),mul(rho,add(one,[-ab[1],ab[1]]))),u);phip=div(vtheta,ww);hOsc=add(mul(mul(u,rho),div(vMin,ww)),div(mul(rho,mul(beta,add(one,delta))),I(3)));
  const base=add(one,sq(hMean)),plus=add(sq(hOsc),add(sq(delta),mul(sq(rho),sq(phip)))),z=rt(div(mul(two,mu),[base[0],add(base,plus)[1]]));d0=[max(d0[0],z[0]),min(d0[1],z[1])];
 }
 const rb=add(mul(two,x),mul(I('6.42'),add(div(sq(r),sub(one,r)),mul(north?I('.000022'):zero,r)))),rate=mul(I('6.42'),add(add(div(mul(two,r),sub(one,r)),div(sq(r),sq(sub(one,r)))),north?I('.000022'):zero));if(rb[1]>=r[0]||rate[1]>=ONE||T[1]>=I('.00296745')[0]||d0[0]>d0[1])throw Error('cap trace or invariant ball rejected');
 const kg=north?I('.99995'):one,shape=div(H0,sub(one,r)),length=div(w,c),turn=mul(shape,length),tangent=add(add(tiny(hMean),hOsc),mul(rho,phip)),
 dev=add(delta,add(div(mul(add(one,delta),sq(turn)),two),add(mul(tangent,turn),div(mul(turn,length),d0)))),
 l=div(mul(kg,sub(one,r)),sq(add(one,dev))),h=div(one,mul(sub(one,r),sq(sub(one,dev)))),pot=div(mul(two,mul(H0,sq(w))),mul(d0,mul(sq(sub(one,dev)),sub(one,dev)))),emax=add(sub(one,l),add(div(pot,mul(two,sq(c))),div(pot,c))),error=max(sub(h,one)[1],emax[1]),
 astar=div(H0,sq(d0)),norm=mul(astar,[0n,error]),support=mul(d0,[sub(one,dev)[0],add(one,dev)[1]]);
 return {side:north?'north':'south',trueTraceT:high(T),trueSourceX:high(x),marginT:down(I('.00296745')[0]-T[1]),invariantBall:high(r),mapImage:high(rb),contraction:high(rate),centerMagnitude:[down(d0[0]),high(d0)],cutQOverRho:[down(sub(one,mul(I('1.013'),x))[0]),high(add(one,mul(I('1.013'),x)))],wholeQOverRho:[down(sub(one,r)[0]),high(add(one,r))],wholeShapeMaximum:high(shape),wholeNormalTurn:high(turn),relativeSupportDeviation:high(dev),wholeAbsSupport:[down(support[0]),high(support)],capAstar:[down(astar[0]),high(astar)],normalizedCapDNEnergyError:upper(error),absoluteCapDNEnergyError:high(norm)};
}

if(process.argv[1]?.endsWith('R487-low-schur-final-cap-energy.mjs')){
 const {readFileSync}=await import('node:fs');
 const r=JSON.parse(readFileSync(process.argv[2]??new URL('./2026-12-06-e68bc6c3-amplitude-R489-C4-directed-geometry-receipt.json',import.meta.url),'utf8'));
 if(!JSON.stringify(r.state).includes('27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203')||r.polarTraces.ends.length!==2)throw Error('unexpected physical scalar identity');
 console.log(JSON.stringify(r.polarTraces.ends.map(capFromFinalTrace),null,2));
}
