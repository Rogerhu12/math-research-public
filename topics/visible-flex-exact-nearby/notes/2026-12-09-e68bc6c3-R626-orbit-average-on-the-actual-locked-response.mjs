/** Directed scalar inequalities for the R626 orbit average. Run with Node. */
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const old=readFileSync(new URL('./2026-12-06-e68bc6c3-amplitude-two-control-conformal-turning-certificate.mjs',import.meta.url),'utf8');
if(createHash('sha256').update(old).digest('hex')!=='5141bce5785467d51ee425f75f88d1819cf23133db7fc90632c04bc3b55353fa')throw Error('Q128 source');
const {ONE,I,qr,fd,add,sub,mul,div,sq,sqrt,ex,abs,neg,one,zero,two}=Function(old.split('function stepBox')[0]+';return {ONE,I,qr,fd,add,sub,mul,div,sq,sqrt,ex,abs,neg,one,zero,two};')();
const times=(...xs)=>xs.reduce(mul,one),plus=(...xs)=>xs.reduce(add,zero);
const upper=(x,y)=>{if(x[1]>=I(y)[0])throw Error('upper '+y);};
const lower=(x,y)=>{if(x[0]<=I(y)[1])throw Error('lower '+y);};
const alpha=div(add(I(-1114),mul(I(3),sqrt(I(3)))),I(1693));
let least=I(7);for(let k=1;k<24;k++){
 const v=mul(I(k),alpha),n=fd(add(v,qr(1n,2n))[0],ONE);
 const d=times(two,I('3.14159'),abs(sub(v,qr(n))));
 if(d[0]<least[0])least=d;
}
lower(least,'.22114');
const D0=I('.00000001'),A=I('.000013'),Af=I('.0000115');
const E=I('.00001394880'),Gmetric=I('.000001014');
const L=mul(I('1.222896'),I('1.01011')),Lambda=I('1.08378');
const rup=div(times(L,Lambda,I('1.02'),ex(I('.006102'))),I('.739814705'));
upper(rup,'1.858');
const S=div(mul(mul(I(6),I('.63305')),I('.37343099776')),add(one,div(I('.00001'),I('.64'))));
lower(S,'1.4183');
const slack=(a,metric)=>sub(mul(S,sub(a,mul(I(14),D0))),plus(E,mul(I(174),D0),metric));
lower(slack(A,Gmetric),'.00000153');lower(slack(Af,zero),'.00000040');
const zupper=sqrt(mul(I('1.562'),I('2.02')));
upper(zupper,'1.777');
const step=plus(E,mul(I(174),D0),Gmetric,div(times(I(6),rup,zupper,add(A,mul(I(14),D0))),I('.6399')));
upper(step,'.000424');
const C=div(times(L,Lambda,I('7.058')),I('.98989'));
upper(C,'9.547');
const separation=div(sub(I('.22114'),mul(I(24),I('.000424'))),I('9.547'));
lower(separation,'.02209');
let numer=I(709);
for(let j=1;j<=12;j++){const t=div(mul(I(j),I('.02209')),two),sinLow=sub(t,div(mul(t,sq(t)),I(6)));numer=add(numer,div(two,sinLow));}
const gram=div(numer,I(24));upper(gram,'53');
const radial=div(I('400.387576'),mul(sqrt(I(92)),ex(times(I(46),I('.0771')))));
upper(radial,'1.204');
const pairNorm=(a,b)=>sqrt(mul(I('1.561'),add(sq(I(a)),sq(I(b)))));
const KP=I('5.547077');
const orig=mul(KP,add(times(I('1.003'),sqrt(I(3)),radial),pairNorm('.000025','.0013')));
const current=times(I('1.00005'),I('1.009'),add(mul(I('1.022'),orig),mul(KP,pairNorm('.008001','.130318'))));
upper(current,'12.90');
const scalar=times(I('12.90'),sqrt(I(53)),I('.00000001080154'));
const averaged=times(two,L,add(mul(Lambda,scalar),I('.00000003056446')));
upper(averaged,'.000002793');
const actual=div(averaged,I('1.4184'));
const fixed=add(mul(I(14),D0),div(add(averaged,mul(I(174),D0)),S));
const variable=add(mul(I(14),D0),div(plus(averaged,mul(I(174),D0),Gmetric),S));
upper(actual,'.00000197');upper(fixed,'.00000335');upper(variable,'.00000406');
const cost={lowestRotationDistance:least,hybridUpper:rup,rate:S,variableSlack:slack(A,Gmetric),
 fixedSlack:slack(Af,zero),perReturnDrift:step,separation,gram,threeCoefficientL2:current,
 averaged,actual,fixed,variable};
console.log(JSON.stringify(Object.fromEntries(Object.entries(cost).map(([k,v])=>[k,v.map(n=>Number(n)/2**128)])),null,2));
