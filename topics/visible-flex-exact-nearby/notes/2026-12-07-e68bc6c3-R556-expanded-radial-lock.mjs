import {readFileSync} from 'node:fs';
import {nodeTransfer,priceModerate} from './2026-12-07-e68bc6c3-R539-moderate-shell-node-transfer.mjs';
import {nonlinearRadialDegree} from './2026-12-07-e68bc6c3-R539-nonlinear-radial-degree.mjs';
import {closedRadialPhaseMetric} from './2026-12-07-e68bc6c3-R549-projected-rotation-drift.mjs';
// Directed costs for the enlarged smooth shell and its material source.

const U=1n<<128n;
const floor=(a,b)=>a>=0n?a/b:-((-a+b-1n)/b);
const ceil=(a,b)=>-floor(-a,b);
function I(v){
 const [part,ex='0']=String(v).toLowerCase().split('e');
 const [integer,frac='']=part.split('.');
 const power=Number(ex)-frac.length;
 const numerator=BigInt((integer||'0')+frac)*U*10n**BigInt(Math.max(0,power));
 const den=10n**BigInt(Math.max(0,-power));
 return [floor(numerator,den),ceil(numerator,den)];
}
const low=a=>a.reduce((x,y)=>x<y?x:y),high=a=>a.reduce((x,y)=>x>y?x:y);
const plus=(...a)=>a.reduce(([l,h],[s,t])=>[l+s,h+t],I(0));
const minus=(a,b)=>[a[0]-b[1],a[1]-b[0]];
const times=(...a)=>a.reduce((x,y)=>{const t=x.flatMap(v=>y.map(w=>v*w));return[floor(low(t),U),ceil(high(t),U)];},I(1));
const div=(a,b)=>{if(b[0]<=0n)throw Error('denominator');return times(a,[floor(U*U,b[1]),ceil(U*U,b[0])]);};
const sq=a=>times(a,a),abs=a=>[0n,high([-a[0],a[1]])];
function intsqrt(n){
 if(n<0n)throw Error('radicand');if(n<2n)return n;
 let r=1n<<BigInt(Math.ceil(n.toString(2).length/2));
 for(;;){const y=(r+n/r)>>1n;if(y>=r)return r;r=y;}
}
const rt=a=>[intsqrt(a[0]*U),1n+intsqrt(a[1]*U)];
const hyp=(a,b)=>rt(plus(sq(a),sq(b)));
const up=x=>Number(x[1])/Number(U)*(1+3e-15)+1e-30;
const down=x=>Number(x[0])/Number(U)*(1-3e-15)-1e-30;
const fee=(m,r)=>plus(I(m),[-I(r)[1],I(r)[1]]);

// In this section v, p, a are the physical field and its two material
// derivatives. Each Q tracks a common upper bound and its absolute change.
function prices(){
 const Z=I(0),unit=I(1), Q=(x,dx=0)=>({x:I(x),dx:I(dx)}),T=(x,dx)=>({x,dx});
 const add=(...a)=>T(plus(...a.map(e=>e.x)),plus(...a.map(e=>e.dx)));
 const prod=(a,b)=>T(times(a.x,b.x),plus(times(a.x,b.dx),times(a.dx,b.x),times(a.dx,b.dx)));
 const mul=(...v)=>v.reduce(prod,Q(1));
 const width=I('6.25e-6'), h=div(I(7),I(2048)),w=I('1.594'),g=times(width,sq(h)),gp=times(width,h),em=times(I('2.00001'),g);
 const ix=div(unit,sq(I('1.5816'))),iw2=T(ix,times(ix,em)),w2=T(sq(w),times(sq(w),em));
 const A=Q('2.32'),A1=Q('.789'),A2=Q('3.132');
 const v=T(I('1.552'),times(g,A.x)),p=T(I('2.096'),times(gp,A.x)),a=T(I('.1781'),times(g,A1.x)),u=T(I('.391'),gp),k=T(I('.045'),width),K=prod(k,iw2);
 const X=Q('.0401','.000006'),M=Q('.1781','.000000017'),C=Q('1.097','.000000045');
 const W=Q('4.426','.000000105'),Wmin=I('1.1488'),iW=T(div(unit,Wmin),div(W.dx,times(Wmin,minus(Wmin,W.dx))));
 const J0=I('.815'),jrel=div(times(I('1.501'),W.dx),minus(Wmin,W.dx)),J=T(J0,times(J0,jrel));
 const F=T(I('.000010'),plus(prod(X,C).dx,prod(M,M).dx,prod(K,W).dx)),V=add(mul(Q(2),K),mul(Q(3),F,iW));
 const U0=mul(J,add(mul(X,A2),mul(add(mul(Q(2),u,M),prod(V,a)),A1),mul(w2,V,A),
     prod(w2,add(mul(Q(2),add(X,C)),mul(Q(4),K,v),mul(F,add(Q(2),mul(Q(3),add(mul(Q(2),v),W),iW)))))));
 const U1=mul(J,add(mul(add(prod(u,A),p),add(X,C)),mul(V,p,A),mul(Q(2),M,add(a,A1))));
 const dAlpha=plus(times(plus(J.x,J.dx),plus(W.dx,times(A.x,C.dx))),times(jrel,I('.04794')));
 const dMixed=mul(J,A,M).dx,dValue=mul(J,add(mul(add(a,A1),M),mul(p,C))).dx;
 const weak=plus(times(hyp(dAlpha,dMixed),I('.0002308')),times(I('1.000008'),I(2),sq(h),plus(dValue,times(h,U0.dx))));
 const proj=div(plus(I('7.33e-9'),times(width,plus(I('.00876716'),dAlpha,times(h,plus(I('1.02551'),U1.dx)),times(sq(h),plus(I('2.209'),U0.dx))))),sq(I('1.5816')));
 const sup=div(plus(times(I('4.017e-8'),sq(I('1.594'))),times(width,plus(I('.04794'),dAlpha,times(h,plus(U1.x,U1.dx)),times(sq(h),plus(U0.x,U0.dx))))),sq(I('1.5816')));
 const smoothI=I('8452.69'),drift=I('.000098'),factor=plus(unit,times(smoothI,drift)),e=I('1.336288e-11');
 const base=plus(e,times(factor,I('9.07365e-10')),times(smoothI,plus(I('1.176e-16'),I('4e-16'),I('1e-15'),times(drift,e))));
 const newton=plus(base,times(width,plus(times(factor,plus(I('.000077557'),I('.000013634'))),times(smoothI,weak))));
 const margin=minus(times(I('.00517906290'),I('6e-6')),plus(times(I('1.004'),I('2.773494e-8')),I('2.634925e-10')));
 const entries={dgamma:g,dgamma1:gp,dv:v.dx,dp:p.dx,da:a.dx,dK:K.dx,dF:F.dx,dV:V.dx,alphaDifference:dAlpha,betaDifference:U1.dx,gammaDifference:U0.dx,mixed:dMixed,value:dValue,weak,weightedToProjected:proj,weightedToSup:sup,shellFreeNewton:base,smoothNewton:newton};
 const out=Object.fromEntries(Object.entries(entries).map(([k,b])=>[k,up(b)]));
 out.strictEndGap=down(margin);
 if(out.weak>=1.1e-9||out.weightedToProjected>=3.55e-8||out.weightedToSup>=2.6e-7||out.smoothNewton>=2.8e-9||out.strictEndGap<=2.9e-9)throw Error(JSON.stringify(out));
 return out;
}
export function expandedRadialLock(data,middle,outer){
 const shell = {smooth:true,sum:'6.25e-6',projected:'3.55e-8',unprojected:'2.6e-7'};
 const geometry=priceModerate(3,false,shell);
 const operator=nodeTransfer(3,shell);
 const load=prices();
 const coefficients={...middle,upper:middle.upper.map(r=>[...r])};
 const supportMax=[2.588,.09,.77,1.13,.34,.14,60,1.594,.633,.391,2.42,.815,.894,.146,.035,.0181];
 coefficients.upper[56]=coefficients.upper[56].map((v,j)=>Math.max(v,supportMax[j]));
 if(!(middle.groups[56]<6.2128 && middle.groups[57]>6.2300))throw Error('shape in another panel');
 const degree=nonlinearRadialDegree(middle,outer,3,{
     coefficients,middleScale:'2.24',reference:'2.80e-9',extraStrong:{56:'3.05e-8'}
 });
 const phase=closedRadialPhaseMetric(data,coefficients,{
    eta:'.000000000227',srad:'.0000000001',nrad:'.0000000010',
    relative:'1.001',suffix:'1.04',energy:'.000000003592606',shell:'.00000625',
    ratioAddition:'.0002',flux:'.009'
 });
 if(Number(operator.fullInverse)>=8452.69||Number(degree.fieldAfterInverse)>=3.592606e-9||
    Number(degree.energyRatio)>=1||Number(degree.middleJetRatio)>=1||
    [...degree.polarJetRatios,...degree.polarCutRatios].some(x=>Number(x)>=1)||
    phase.completeWeightedFoot>=2.773494e-8)throw Error('failed enclosure');
 return {input:'27cddce / 86e3bde, genuine four-mode radial shooting, y=0',
         xFace:'0.000006',xBudget:shell.sum,load,geometry,operator,degree,phase};
}
if(process.argv[1]?.endsWith('R556-expanded-radial-lock.mjs')){
 const read=name=>JSON.parse(readFileSync(new URL(name,import.meta.url),'utf8'));
 const result=expandedRadialLock(read('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json'),
   read('./2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json'),
   read('./2026-12-07-e68bc6c3-R539-outer-polar-coefficient-receipt.json'));
 console.log(JSON.stringify(result,null,2));
}
