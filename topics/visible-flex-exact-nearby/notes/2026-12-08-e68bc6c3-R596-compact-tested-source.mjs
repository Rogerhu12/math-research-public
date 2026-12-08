import * as Q from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const {I,U,Z,add,sub,mul,div,scale,sq,sqrt,toFloat}=Q;
const S=(...v)=>v.map(x=>typeof x==='string'?I(x):x).reduce(add,Z);
const P=(...v)=>v.map(x=>typeof x==='string'?I(x):x).reduce(mul,U);
const u=x=>toFloat(x)[1];
const xi=I('1.8463060e-7'),y=I('3.263534e-12'),eta=I('1.030581e-12');
const z=S('1.223687e-11',P('8.714168e-6',xi),y,'6e-14');
const data=[
 ['8.03818554','1.496452','2.594e-28','.01241207','.0015441','.0008070','.000807062','1.046e-14'],
 ['7.82275949','1.461813','3.110e-29','.01328935','.0016988','.0020024','.00200244','2.034e-14']
];
// In the compact region W, the metric and all first two derivatives are
// bounded on the full segment from the held reference to the actual field.
const g=I('2e-12'),gu=I('2e-11'),gk=I('3e-9'),slope=I('2e-6'),H=I('3e-5');
const e=I('1.00000000001'),base=I('10'),l0=I('1.603');
const hp=P(e,S(H,P(gu,S(l0,P('2',slope))),P('2',g,S(base,H,P(gu,S(l0,slope))))));
const hpp=P(e,S(P('2',gu,slope),P('4',g,S(H,P(gu,S(l0,P('2',slope))))),P('4',sq(g),S(base,H,P(gu,S(l0,slope))))));
const kp=P(e,S(gk,P('2',g,S('5.01',gk)))),kpp=P(e,S(P('4',g,gk),P('4',sq(g),S('5.01',gk))));
const length=sqrt(I('2.82')),sn=P(sqrt(I(2)),slope),s0=S(l0,sn);
const wp=S(P('2','4e-10'),P(e,S(P('2',s0,sn),P('2',g,sq(s0)))));
const wpp=P(e,S(P('2',sq(sn)),P('8',g,s0,sn),P('4',sq(g),sq(s0))));
const fpp=S(P('4','8.155',hpp),P('4',sq(hp)),P('4.426',kpp),P('2',kp,wp),P('5.01',wpp));
const lowW=I('.629'),r=add(U,div(wp,lowW)),ratio=mul(r,sqrt(r));
const f0=S(P('1.965','1.885e-9',length),P('.00494',xi,sqrt(I('.0142'))));
const f1=P('7.61','1.268102e-6');
if(f1[0]<f0[1])throw Error('mixture');
const actualF=S(P(ratio,f1),scale(P('1.965',length,fpp),1,8));
if(u(actualF)>.00000966)throw Error('compact source path');
let trace=I(1);for(let j=1;j<=46;j++)trace=add(trace,div(I(2),sqrt(I(1+9*j*j))));
if(u(P('1.000008',sqrt(trace)))>=2.02)throw Error('height trace');
const rows=data.map(v=>{
 const [n,hs,outer,l2,oldL,oldM,m,old]=v.map(I);
 const fnew=S(P('9.72e-6',z),P('1.72e-6','16',eta),
   P(actualF,S(P('14.2','2.02',z),P('82',eta)),div(l2,n)),
   P(S(P('.02504',z),P('.4962',eta)),div(outer,n)));
 const fold=S(P('9.72e-6','2.222100e-11'),P('1.72e-6','16','1.350335e-12'),P(S(P('.02504','2.222100e-11'),P('.4962','1.350335e-12')),oldL));
 const shell=S('5.964888e-9','1.17e-11');
 const known=add(sub(sub(sub(old,P(oldM,'8.093e-12')),fold),P(shell,'2.170102097e-7')),S(fnew,P(xi,shell,div(hs,n))));
 return {known:u(known),withOldAdjoint:u(add(known,P(m,y)))};
});
console.log(JSON.stringify({fieldEnergy:u(z),secondF:u(fpp),compactFJ:u(actualF),rows}));
