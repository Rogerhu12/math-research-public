import {I,U,add,mul,div,sqrt,exp,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const A=(...a)=>a.map(I).reduce(add),P=(...a)=>a.map(I).reduce(mul),D=(a,b)=>div(I(a),I(b)),hi=a=>toFloat(I(a))[1],lo=a=>toFloat(I(a))[0];
const observed=[
 [[1.530e-12,1.000e-12,2.032e-10],[1.374e-12,4.404e-11,1.371e-8],[2.291e-11,6.009e-9,2.172e-6],[3.264e-7,4.581e-5,.006705]],
 [[2.066e-12,1.814e-12,2.503e-10],[3.670e-12,4.522e-11,1.426e-8],[5.895e-11,4.608e-9,1.221e-6],[1.100e-6,.000113,.015505]]];
const boxes=[[3.673e-10,1.214e-8,2.151e-9,3.834e-6,9.743e-7,2.128e-7,.023984146],
 [3.673e-10,6.411e-9,1.368e-9,6.549e-7,3.269e-7,8.733e-8,.057928054]];
for(let e=0;e<2;e++){
 const [v,p,a,q,pa,aa,qt]=boxes[e].map(I),w=I('1.724'),u=I('.40');
 const pt=P(w,p),at=P(w,a),ht=A(P(w,w,aa),P(u,pt)),mt=A(P(w,w,pa),P(u,at)),ss=A(P(w,w,q),P(u,pt));
 const row=t=>[t,P(138,t),P(138,138,t),P(138,138,138,t)];
 const old=[[v,at,ht,P(138,ht)],[pt,mt,P(138,mt),P(138,138,mt)],row(ss),row(qt)];
 observed[e].forEach((o,i)=>[...o,P(1062,o[2])].forEach((b,j)=>{if(hi(D(b,old[i][j]))>.008)throw Error('launch');}));
}
const L=I('.00032916'),trial=A('5.152',D('.014',P(L,sqrt(L))),D('1.246',sqrt(L)));
const coeff=A(P(D(30,8),D('5.30','.627'),29,29,29),P(29,A(D(265,'1.254'),D(P('1.5','1.726','1.726'),'.627'))),P(A(D('1.003','.385'),D('2.65','.627')),trial));
const extra=P('3.461998e-12','1.112','1.112',coeff);
const dA=A('3.953781',P('2.653','1.30',A(extra,'2e-10')));
const r=D(P('.98981345','.820988'),P('1.3700900','1.000230'));
const body=A(D('8.479',r),D(dA,P(r,'.567294')));
const face=(q,M,B,m)=>A(P(q,M,D(1,sqrt(I('.630'))),A(D(P('1.515','1.142'),'.386'),'.515')),D(P(5,B),P(12,m)));
const s=face('1.008','1.52922261','11.363129','.81038798'),n=face('.921','1.13941657','3.363890','.90156111');
const round=A(D(P(2,body),3),D(s,3),P('6.284','.706')),single=D(A(body,D(A(s,n),2),P('9.426','.706')),3);
if(hi(extra)>=3.5e-6||hi(dA)>=3.955||hi(body)>=26.057||hi(round)>=27||hi(single)>=14.86)throw Error('direction');
console.log(JSON.stringify({excess:hi(extra),density:hi(dA),coordinateRatio:lo(r),body:hi(body),south:hi(s),north:hi(n),round:hi(round),single:hi(single)}));