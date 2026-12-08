import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-07-e68bc6c3-R557-wider-positive-langer.mjs';
const {I,U,add,sub,mul,div,sq,exp,scale,toFloat}=A;
const n=x=>Array.isArray(x)?x:I(String(x)),plus=(...x)=>x.map(n).reduce(add),times=(...x)=>x.map(n).reduce(mul),over=(a,b)=>div(n(a),n(b));
function below(x,b){if(x[1]>=n(b)[0])throw Error('upper '+b+' got '+toFloat(x));}
export function positiveRegular(){
 // Fixed R607 cap, full simultaneous coefficientwise histories (both Fourier signs).
 const w=n('.01833'),ii=n('1.02'),r=n('.007'),dcut=n('.0000012'),rho=n('.02'),rlen=n('.01834');
 const tangent0=plus('.040044',times(rho,'.375','.004033'));
 const dSup=n('1.002'),tangent=plus(tangent0,times(rlen,plus(over(1,'2.09'),times(ii,dSup))));
 const dChange=plus(dcut,times(rlen,ii,tangent));
 below(tangent,'.069');below(dChange,'.0013');
 const etaI=n('.000025'),formI=plus(etaI,times(plus(1,etaI),over(plus(r,'.000022',sq(r)),sub(U,r))));
 const aDiag=plus(over(formI,sq(sub(U,dChange))),sub(over(1,sq(sub(U,dChange))),U));
 const aOff=over(times(plus(1,etaI),r),sq(sub(U,dChange)));
 below(aDiag,'.011');below(aOff,'.0071');
 const fP=over(aDiag,sub(U,aDiag)),gP=over(aOff,sub(U,aDiag)),gY=plus(aDiag,over(sq(aOff),sub(U,aDiag)));
 // Both historical variable coefficients and scalar potentials are in the 1.01^j norm.
 const fsum=plus(fP,gP,over(plus(gP,gY),2));
 below(fsum,'.03');
 const lapse=exp(over('.00034','1.9994')),potential=over(times(2,sq(w),sq(lapse)),times('2.09',sub(U,dChange),sq(sub(U,dChange))));
 below(lapse,'1.001');below(potential,'.00034');
 const hCoef=plus(over(plus(1,fP,over(gP,2)),2),over(1,6)),L=plus(times(5,fsum),times('1.9',potential,hCoef));
 below(hCoef,'.8');below(L,'.152');
 const analyticSlope=over(3,logSafe()),T=over(plus(2,times('1.9',potential)),sub(U,L));
 below(T,'2.37');
 const T1=over(plus(2,times(5,analyticSlope,fsum,T),times('1.9',potential,analyticSlope,plus(1,times(hCoef,T)))),sub(U,L));
 below(T1,148);
 const eCap=over(1,sq(n('.00972')));
 // The physical cap equation at F=0 recovers h_tt without differentiating any radial interpolation.
 const val=plus(1,times(hCoef,T)),first=times(2,T),mixed=plus(times(2,T1),times(analyticSlope,fsum,T));
 const hess=over(plus(times(5,mixed),times(3,T1),times(6,first),times(5,T),times(2,sq(w),sq(lapse),val),times(4,w,'2.2',first)),1);
 const slots=plus(val,times(eCap,plus(hess,mixed,T1,first,T)));
 below(slots,'5e7');
 return {dChange,aDiag,aOff,fsum,potential,L,T,T1,slots};
}
function logSafe(){return A.log(I('1.01'));}

export function positiveAway(data,original){
const group=[original.eta-1.336e-10,original.eta+1.336e-10].map(eta=>directedR487Metric(data,{eta,lambda:original.lambdaMetric,order:2}));
const join=group[0].southJoin,out=[];
for(const [aa,bb] of [['4.62','4.671418214869'],['6.230920331054','6.79']]){
const left=sub(I(aa),join),right=sub(I(bb),join);
if(aa==='4.62') {right[0]-=I('.00007')[1];right[1]-=I('.00007')[0];}
else {left[0]+=I('.00007')[0];left[1]+=I('.00007')[1];}
let count=0,minK=null,mind=0,errs=0;
function cell(l,r,depth){const box=[l,r];let low=null;
try{for(const g of group){const v=g.evaluate(box,U,box),k=v.k[0][0]-v.kError[1];low=low===null||k<low?k:low;}}catch(e){if(!/split|wide switch/.test(String(e)))throw e;low=null;errs++;}
if(low!==null&&low>I('.00001')[1]){minK=minK===null||low<minK?low:minK;count++;mind=Math.max(mind,depth);return;}
if(depth>=48)throw Error('positivity '+toFloat(box)+' '+String(low)+' '+depth);
const mid=(l+r)>>1n;cell(l,mid,depth+1);cell(mid,r,depth+1);}
cell(left[0],right[1],0);out.push({count,errors:errs,maxdepth:mind,lower:toFloat([minK,minK])});}
return out;}

function fullWing(A){
 const {I,U,add,sub,mul,div,sq,sqrt,exp,toFloat}=A,n=x=>Array.isArray(x)?x:I(String(x)),s=(...x)=>x.map(n).reduce(add),m=(...x)=>x.map(n).reduce(mul),d=(a,b)=>div(n(a),n(b)),E=x=>exp(n(x)),rt=x=>sqrt(n(x)),upper=x=>toFloat(x)[1];
 const chk=(x,u)=>{if(x[1]>=n(u)[0])throw Error('upper '+u+': '+upper(x));};
 const low=(x,l)=>{if(x[0]<=n(l)[1])throw Error('lower '+l+': '+toFloat(x)[0]);};
 const dur=n('.00014'),rs=n('.0001'),H=d('1.477','.242'),H1=d(H,'.0025'),dist=m(rs,E(m(H1,dur))),jac=E(m(H1,dur)),jmin=sub(I(2),jac),ct=m(3,H);
 chk(dist,'.0025');low(jmin,'.59');chk(jac,'1.41');chk(ct,'18.32');
 // Pointwise transverse ground price k^{-1} times the angular Schur coefficient.
 const ellTurn=d(1,m(rt('7.278'),'1.726','1.726','12.252')),ellOuter=d('1.71',m('7.278',rt('7.278'),'12.252',15));
 low(ellTurn,'.009');low(ellOuter,'.00046');
 const small=I('1e-5'),k0=I('1e-7'),y=m('646.515',rt('5.75')),dc=s(rt(d(m('7.278',rt('7.278')),'.4723')),m('3.043',y)),a=d(1,rt(small));
 const at=m(d(1,rt(jmin)),s(dc,m(d(s(ct,H),rt(k0)),a))),ax=m(rt(jac),a),ay=d(y,rt(jmin)),cut=n('486376');
 const inv=s(sq(at),sq(ax),sq(ay),cut);chk(inv,'1e16');
 // Complex N-form upper. On the drift-straightened near slice k divides the
 // transverse Schur coefficient. On the far slice use the primitive matrix.
 const D=d('12.252',m('.612',rt('.612'))),mixed=d('1.477',m('.612',rt('.612'))),W=n('7.278'),wl=n('.00972');
 const Xtheta=s(d('8.218',m('.612',rt('.612'))),d('.79',m(sq(wl),'.242'))),V=s(m(2,15,d(1,m('.612',rt('.612')))),d(m(3,'.79'),'.612'));
 const farTT=m(jac,D),farTX=d(s(m(D,ct),mixed),rt(k0)),farXX=d(s(m(D,sq(ct)),m(2,mixed,ct),Xtheta),m(k0,jmin));
 const nearTT=farTT,nearXX=d(1,m(jmin,sq(wl),'.242',rt('.612')));
 const form=s(nearTT,nearXX,farTT,m(2,farTX),farXX,m(jac,V),1);chk(form,'1e13');
 const cont=m(inv,d(m(2,form),'1e-4'),'1e-35');chk(cont,'.5');
 // Analytic lift from a normalized K head. K>=170000, l=.1 K^-2/3.
 const input=n('60'),inputD=n('6000'),tent=rt(s(d(sq(input),'.1'),m('.1',sq(input)),m(60,'.01',sq(inputD))));
 chk(tent,10000);
 const graph=m(s(1,m(2,inv,form)),tent);chk(graph,'3e33');
 const hist=m(6,graph,'1e105'),flux=m(hist,form),timeFlux=m(s(1,rt(15)),flux);
 chk(hist,'2e139');chk(timeFlux,'1e154');
 const timeV=m(8,hist),timeP=m(4,s(flux,timeFlux)),p1=m(4,s(timeP,m(d(jac,'1e-4'),timeP)),d(1,m(jmin,sq(jmin))));
 const h2=m(4,timeV,s(d(1,sq(jmin)),d(d(jac,'1e-4'),m(jmin,sq(jmin)))));
 chk(p1,'1e160');chk(h2,'1e146');
 const physical=m('1e9',s(p1,h2));chk(physical,'1e170');
 const strong=m('1e10',physical);chk(strong,'1e181');
 return Object.fromEntries(Object.entries({dist,jac,jmin,ellTurn,ellOuter,inv,form,cont,graph,hist,flux,timeFlux,p1,h2,strong}).map(([k,v])=>[k,upper(v)]));
}

function read(name,sha){const buf=readFileSync(new URL(name,import.meta.url));if(createHash('sha1').update('blob '+buf.length+'\0').update(buf).digest('hex')!==sha)throw Error(name);return JSON.parse(buf);}
const data=read('./2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json','b844742506799542ecd964a445608022326d098d');
const state=read('./2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json','d593df4b9ce3130ca00fc10c3c2facbc354ae243');
const cap=positiveRegular();
below(cap.slots,'1.904e7');const strong=fullWing(A);
if(!(strong.strong<2e174))throw Error('positive strong recovery bound');
console.log(JSON.stringify({far:positiveAway(data,state),strong,cap:Object.fromEntries(Object.entries(cap).map(([k,v])=>[k,toFloat(v)[1]]))}));
