import {readFileSync} from 'node:fs';
import {fileURLToPath} from 'node:url';
import {crossMetric} from './2026-12-07-e68bc6c3-R562-crossing-turn-metric.mjs';
import {crossingPhaseVolume} from './2026-12-07-e68bc6c3-R562-crossing-turn-phase.mjs';
import {I,Z,U,add,sub,mul,div,sq,sqrt,neg,abs,toFloat,exp} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {nonlinearRadialDegree} from './2026-12-07-e68bc6c3-R539-nonlinear-radial-degree.mjs';
// Independently widen the signed display endpoints of the Q128 observer before use.
export function crossingBudget(r,phase,met,mid,outer) {
 const sum=(...x)=>x.reduce(add,Z),prod=(...x)=>x.reduce(mul,U),size=x=>[abs(x),abs(x)],top=x=>toFloat(x)[1],bot=x=>toFloat(x)[0],ci=x=>I(String(x));
 const B=Object.fromEntries(Object.entries(r.allAngleBounds).map(([key,[l,h]])=>{
   const lo=I(l),hi=I(h),fee=mul(ci('2e-13'),sum(U,size(lo),size(hi)));return [key,[sub(lo,fee)[0],add(hi,fee)[1]]];}));
 const W=B.W,w=B.w,iw=div(U,w),iw2=sq(iw),J=div(U,mul(W,sqrt(W))),JL=div(prod(I('1.5'),J),W),D=B.D;
 const C=size(B.C),X=size(B.X),M=size(B.M),p=size(B.p),aa=size(B.a),v=size(B.v),u=size(B.u),K=size(B.K),k=size(B.k),F=size(B.F);
 const L=I(1/2048),t=I('1.000008'),len=mul(I('4.015625'),L),xi=I('8e-6'),A=I('2.32'),A1=I('.789'),A2=I('3.132');
 const V=sum(mul(I(2),K),div(mul(I(3),F),W)), cp=sum(C,X);
 const beta=mul(J,sum(mul(sum(mul(u,A),p),cp),prod(V,p,A),prod(I(2),M,sum(aa,A1))));
 const G=mul(J,sum(mul(X,A2),mul(sum(prod(I(2),u,M),mul(V,aa)),A1),prod(sq(w),V,A),
   mul(sq(w),sum(mul(I(2),cp),prod(I(4),K,v),mul(F,sum(I(2),div(mul(I(3),sum(mul(I(2),v),W)),W)))))));
 const d2=prod(sq(L),xi),d1=prod(L,xi),ee=mul(I('2.000001'),d2),Y0=I('2.85e-12'),Y1=I('2.048e-11'),Ya=I('2.437e-12'),Y2=I('1.006e-9');
 const dv=sum(Y0,mul(d2,A)),dp=sum(mul(w,Y1),mul(d1,A)),da=sum(mul(w,Ya),mul(d2,A1));
 const dw=sum(mul(I(2),dv),mul(ee,I('2.56')),prod(sum(U,ee),iw2,sum(prod(I(2),p,dp),sq(dp),prod(I(2),aa,da),sq(da))));
 const hij=(base,extra)=>sum(prod(ee,sum(U,base)),prod(sum(U,ee),sum(Y2,mul(iw2,extra))));
 const dC=hij(C,sum(mul(d2,A2),prod(u,d1,A),mul(d1,p)));
 const dM=hij(M,sum(mul(d1,A1),prod(u,d2,A1),mul(d1,aa)));
 const dX=hij(X,sum(mul(xi,A),prod(u,d1,A),mul(d1,p)));
 const DJ=mul(JL,dw),DD=sum(mul(J,dC),mul(C,DJ)),DS=sum(mul(J,dM),mul(M,DJ)),DG=sum(mul(J,dX),mul(X,DJ));
 const dK=sum(prod(ee,K),prod(sum(U,ee),xi,iw2));
 const bareN=I('4.017e-8'), actualN=mul(F,J),dn=sum(bareN,actualN);
 const dPot=sum(mul(I(2),sum(mul(k,DJ),mul(J,xi))),prod(I(3),sq(w),sum(div(dn,W),prod(I('.000001'),sum(div(ee,W),div(dw,sq(W)))))));
 const op=sum(DD,prod(I(2),DS,t,sqrt(mul(I(21),len))),prod(sq(t),len,sum(mul(I(21),DG),dPot)));
 const d1g=sum(mul(DD,p),mul(D,dp),mul(DS,aa),prod(M,J,da));
 const dg=mul(I(2),sum(DG,DD,mul(I(2),sum(prod(K,J,dv),prod(K,v,DJ),prod(J,v,dK)))));
 const oy=sum(I(2),div(I('7.68'),W));
 const een=sum(mul(dn,oy),prod(I('.000003'),sum(div(sum(mul(I(2),dv),dw),W),div(mul(I('2.56'),dw),sq(W)))));
 const mg=mul(sq(w),sum(dg,een,mul(ee,I(150))));
 const opeta=div(sum(prod(sqrt(len),I('22.87'),div(dw,prod(I(2),W,sqrt(W)))),prod(len,t,sum(mul(I('22.87'),d1g),mul(I('1.234'),mg)))),I(16));
 const totalD=sqrt(sum(sq(sum(I('.000008478624'),I('.000056230411'),op)),sq(sum(I('.000016528658'),I('4e-9'),opeta)),sq(I('3.5e-7'))));
 const inv=div(I('1885.25'),sub(U,mul(I('1885.25'),totalD)));
 if(met.amplitudeSupport[0]>=2||met.amplitudeSupport[1]>=32)throw Error('amplitude support transfer');
 const e=I('1.212665e-11'),f=I('1.720428e-9'),def=I('1.511e-15');
 const zerostep=sum(e,mul(sum(U,mul(inv,totalD)),f),mul(inv,sum(def,mul(totalD,e))));
 const shell=mul(I(r.unitResidual),xi),reference=sum(zerostep,mul(inv,shell));
 const baseF=sum(mul(J,I('1.885e-9')),prod(J,sum(C,X,mul(I(2),M)),Y2),prod(I(2),J,sq(Y2)),prod(J,K,I('7.1e-11')));
 const fStrong=sum(baseF,prod(xi,iw2,sum(I(r.fourWeakCoefficients[0]),mul(L,beta),prod(sq(L),G))));
 const rawEta=mul(J,sum(mul(iw2,sum(mul(W,I('32')),mul(I('2'),sum(mul(p,cp),prod(I(2),aa,M))))),
 mul(I('1.235'),sum(mul(I(2),cp),prod(I(4),K,v),mul(F,sum(I(2),div(mul(I(3),sum(mul(I(2),v),W)),W)))))));
 const locus=[div(U,D),div(mul(J,X),D),div(prod(I(2),J,M),D),div(mul(J,sum(mul(u,cp),mul(V,p))),D),div(mul(J,sum(prod(I(2),u,M),mul(V,aa))),D),div(mul(J,V),D),div(rawEta,D),w,iw,u,div(mul(J,cp),D),J,D,mul(J,M),mul(J,X),K].map(top);
 const coefficients={...mid,upper:mid.upper.map(r=>r.slice())};if(!(mid.groups[56]<6.23048&&mid.groups[57]>6.23247))throw Error('middle group');
 coefficients.upper[56]=coefficients.upper[56].map((v,j)=>Math.max(v,locus[j]));
 const extra=top(fStrong)>5.52433e-9?top(sub(fStrong,I('5.52433e-9'))):0;
 const d=nonlinearRadialDegree(mid,outer,7,{coefficients,middleScale:'2.24',reference:top(reference),extraStrong:{56:extra}});
 const energy=sum(reference,mul(inv,I(d.rawWeak.total)));
 const R=I('7.1e-9'),maxE=top(energy),Aflow=size(B.opticalDrift),supportMinus=I('.000432');
 const C1=prod(I('2.00001'),sum(U,C),sq(L)),c1=sum(C1,prod(iw2,sum(mul(sq(L),A2),mul(L,sum(mul(u,A),p)))));
 const m1=sum(prod(I('2.00001'),sq(L),M),mul(iw2,sum(mul(L,A1),prod(u,sq(L),A1),mul(L,aa))));
 const w1=sum(prod(I(2),sq(L),A),prod(I(2),iw2,sum(prod(p,L,A),prod(aa,sq(L),A1))),mul(I('5.13'),sq(L)));
 const cmin=[-B.C[1],-B.C[1]],zmax=I('.033');
 const reg=sum(prod(w,div(U,sqrt(W)),sum(m1,mul(size(B.MC),c1))),mul(zmax,sum(sq(L),div(c1,cmin),div(w1,mul(I(2),W)))));
 const edgeE=exp(mul(Aflow,supportMinus)),lead=div(I(met.singularOneLegLower),edgeE);
 const dir=sub(lead,prod(reg,supportMinus,edgeE));
 const pivot=div(dir,I('1.001'));
 const drift=sqrt(sum(sq(I(phase.scalarMaterial)),sq(div(I(phase.metricMaterial),I(16)))));
 const residual=mul(I('1.006'),mul(drift,energy));
 const rowAt=t=>{const scale=I(t),err=sum(zerostep,mul(inv,mul(I(r.unitResidual),scale)),mul(inv,I(d.rawWeak.total)));return {radius:t,energy:top(err),margin:bot(sub(sub(mul(scale,pivot),mul(I('1.006'),mul(drift,err))),I('2.535e-10')))};};
 const margin=sub(sub(mul(xi,pivot),residual),I('2.535e-10'));
 return {fieldChange:top(op),etaChange:top(opeta),operatorChange:top(totalD),inverse:top(inv),rawWeak:top(shell),shellFreeStep:top(zerostep),linearStep:top(reference),strongProjected:top(fStrong),supportUpper:locus,
 weakRemainder:d.rawWeak.total,energy:maxE,energyRatio:top(div(energy,R)),middleRatio:d.middleJetRatio,polar:d.polarJetRatios,cuts:d.polarCutRatios,actualNorthDrift:top(Aflow),direct:bot(pivot),solvedFoot:top(residual),faceMargin:bot(margin),
 narrow:['4e-6','3.4e-6','3.3e-6','3.28e-6','3.27e-6','3.26e-6'].map(rowAt),geometry:[dw,dC,dM,dX,beta,G].map(top),pointwiseLowerWarp:bot(cmin)};
}

if(process.argv[1]===fileURLToPath(import.meta.url)){
 const get=file=>JSON.parse(readFileSync(new URL(file,import.meta.url),'utf8'));
 const base=get('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json');
 const mid=get('./2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json'), outer=get('./2026-12-07-e68bc6c3-R539-outer-polar-coefficient-receipt.json');
 const r=get('./2026-12-07-e68bc6c3-R562-crossing-turn-receipt.json').field;
 const met=crossMetric(base),phase=crossingPhaseVolume(base,mid),d=crossingBudget(r,phase,met,mid,outer);
 if(!(d.energyRatio<1&&+d.middleRatio<1&&[...d.polar,...d.cuts].every(v=>+v<1)&&d.faceMargin>6e-8))throw Error('nonlinear degree budget');
 console.log(JSON.stringify({metric:met,phase,degree:d},null,2));
}
