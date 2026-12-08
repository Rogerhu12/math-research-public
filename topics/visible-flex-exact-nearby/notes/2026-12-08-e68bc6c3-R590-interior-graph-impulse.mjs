import {I,U,Z,add,sub,mul,div,sqrt,exp,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const A=(...v)=>v.map(I).reduce(add),P=(...v)=>v.map(I).reduce(mul),D=(a,b)=>div(I(a),I(b)),S=x=>sqrt(I(x)),up=x=>toFloat(I(x))[1];
const lt=(a,b)=>{if(I(a)[1]>=I(b)[0])throw Error('enclosure: '+up(a)+' vs '+up(b));};
const w='1.724',u='.40',xi='2.208e-7',sh='.00342',sw=P(sh,sh),n=['3.673e-10',P(w,'1.217e-8'),P(w,'2.151e-9'),A(P(w,w,'3.834e-6'),P(u,w,'1.217e-8')),A(P(w,w,'9.743e-7'),P(u,w,'2.151e-9')),A(P(w,w,'2.128e-7'),P(u,w,'1.217e-8'))];
const shape=[P(sw,'2.32'),P(sh,'2.32'),P(sw,'.789'),'2.32',P(sh,'.789'),P(sw,'3.14')];
const v=n.map((x,i)=>A(x,P(xi,shape[i]))),ss=D(A(v[3],P('.41',v[1])),P('.99','.99')),mm=D(A(v[4],P('.41',v[2])),P('.99','.99')),cc=D(A(v[5],P('.41',v[1])),P('.99','.99'));
lt(v[0],'1.36e-8');lt(v[1],'6.7e-7');lt(v[2],'4.2e-8');
lt(ss,'.000032');lt(mm,'.000032');lt(cc,'.000032');
const dtheta=138;
const adj=[P(dtheta,n[4]),P(dtheta,n[5])].map((y,i)=>A(y,P(9,xi,shape[i?5:4])));
adj.forEach(y=>lt(y,'.007201'));
lt(v[4],'.0001');lt(v[5],'.0001');
const dw='2.2e-10',du='1.4e-8',rr=P(3,dw);
const ds=A(ss,P(rr,'9.2'),D(P(du,'2.7'),P('.99','.99'))),dm=A(mm,P(rr,'1.15'),D(P(du,'.91'),P('.99','.99'))),dc=A(cc,P(rr,'8.7'),D(P(du,'2.7'),P('.99','.99')));
const dW=A(P(2,v[0]),D(A(P(A(P(2,'2.62'),v[1]),v[1]),P(A(P(2,'.891'),v[2]),v[2]),P(rr,A(P('2.62','2.62'),P('.891','.891')))),P('.99','.99')));
const dF=A('2.4e-9',P(ds,'7.62'),P(dc,'8.16'),P(dm,'2.30'),D(A(P('5e-7','4.43'),P('.94',dW),P(rr,'.94','4.43')),P('.99','.99')));
lt(dF,'.0006');
const coef=P(D('.395062',P(3,S('.820988'))),'6.646966','6.088851'),ZD=P(w,S('16.012')),dmax=I('1.358273'),dmin=I('.820988');
lt(D('1.923981','6.088851'),'.329');lt(D('2.180194','6.646966'),'.329');lt(P(D('1.923981','6.088851'),D('2.180194','6.646966')),'.104');
const physicalEll=I('.775490'),weightedEll=I('.779929'),physicalCombo=I('5.896817');
const hUpper=I('1.0073413'),hLower=I('.9926651'),band=I('.0072'),center=I('.98'),half=I('.252');
lt(sub(center,half),D(1,P(dmax,hUpper)));
lt(D(1,P(dmin,hLower)),A(center,half));
const scaled=D(A('2',center),half);
// Maximum over a circle of the Green function of C minus [-1,1] is asinh(scaled).
const bSlope=D(P(half,log(A(scaled,S(A(1,P(scaled,scaled)))))),band);
const bmax=D(1,P(dmin,hLower));
const rx=P(3,D(A(P(hUpper,bSlope),P('5.38',bmax)),hLower));
lt(rx,360);
const den=P(dmax,S(dmax)),C2=P(den,A(physicalCombo,P(weightedEll,rx)));
const freeCost=P(coef,S(dmax)),firstCost=P(coef,A(S(dmax),P(D(ZD,3),S(dmax),weightedEll)));
const secondCost=P(D(coef,3),A(P(den,physicalEll),P(D(ZD,3),C2)));
export const primitivePrice=j=>minCost(firstCost,A(freeCost,D(secondCost,j)));
function minCost(a,b){return a[1]<b[1]?a:b;}

console.log(JSON.stringify({fixedFrame:[ss,mm,cc].map(up),dF:up(dF),angularDerivs:adj.map(up),rx:up(rx),C2:up(C2),price:[up(firstCost),up(freeCost),up(secondCost)]}));

// Original positive half-mass decomposition bounded termwise with the new angular and field boxes.
const HS=A(P('1.309',1434),P(sub(I('6.65'),I('1.309')),A(P('2.801','24.786253'),P(10,'2.389210'),P('1.60','4.101002'))));
const HN=A(P('1.326',4427),P(sub(I('6.65'),I('1.326')),A(P('4.890','4.101002'),P(10,'10.643271'))));
console.log(JSON.stringify({weighted:[up(HS),up(HN)]}));
