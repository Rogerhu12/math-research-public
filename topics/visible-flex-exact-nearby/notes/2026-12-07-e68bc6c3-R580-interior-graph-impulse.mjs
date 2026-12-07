import {I,U,Z,add,sub,mul,div,sqrt,exp,log,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
const A=(...v)=>v.map(I).reduce(add),P=(...v)=>v.map(I).reduce(mul),D=(a,b)=>div(I(a),I(b)),S=x=>sqrt(I(x)),up=x=>toFloat(I(x))[1];
const lt=(a,b)=>{if(I(a)[1]>=I(b)[0])throw Error('enclosure: '+up(a)+' vs '+up(b));};
const w='1.724',u='.40',xi='2.483e-7',sh='.00342',sw=P(sh,sh),n=['3.266e-10',P(w,'8.844e-9'),P(w,'1.40e-9'),A(P(w,w,'1.37955e-6'),P(u,w,'8.844e-9')),A(P(w,w,'3.42514e-7'),P(u,w,'1.40e-9')),A(P(w,w,'7.3185e-8'),P(u,w,'8.844e-9'))];
const shape=[P(sw,'2.32'),P(sh,'2.32'),P(sw,'.789'),'2.32',P(sh,'.789'),P(sw,'3.14')];
const v=n.map((x,i)=>A(x,P(xi,shape[i]))),ss=D(A(v[3],P('.41',v[1])),P('.99','.99')),mm=D(A(v[4],P('.41',v[2])),P('.99','.99')),cc=D(A(v[5],P('.41',v[1])),P('.99','.99'));
lt(v[0],'1.36e-8');lt(v[1],'6.7e-7');lt(v[2],'4.2e-8');
lt(ss,'5e-6');lt(mm,'1.1e-6');lt(cc,'3e-7');
const dw='2.2e-10',du='1.4e-8',rr=P(3,dw);
const ds=A(ss,P(rr,'9.2'),D(P(du,'2.7'),P('.99','.99'))),dm=A(mm,P(rr,'1.15'),D(P(du,'.91'),P('.99','.99'))),dc=A(cc,P(rr,'8.7'),D(P(du,'2.7'),P('.99','.99')));
const dW=A(P(2,v[0]),D(A(P(A(P(2,'2.62'),v[1]),v[1]),P(A(P(2,'.891'),v[2]),v[2]),P(rr,A(P('2.62','2.62'),P('.891','.891')))),P('.99','.99')));
const dF=A('2.4e-9',P(ds,'7.62'),P(dc,'8.16'),P(dm,'2.30'),D(A(P('5e-7','4.43'),P('.94',dW),P(rr,'.94','4.43')),P('.99','.99')));
lt(dF,'.00010');
lt(D(P(2,A(D(P('2.62','1.144'),'.386'),'.891')),P('.992',S('.630'))),23);
const ZD=P(w,S('16.012')),dmin='.8186367',dmax='1.3637143',coef=P(D('.395062',P(3,S(dmin))),'6.646966','6.088851'),c1=P('11.5',S(D(P(dmax,'7.61'),P('.627',S('.627')))));
const base=P(coef,A(S(dmax),P(D(ZD,3),c1))),dp='.984331';
const grid=[[6144,8],[8192,35],[12288,146],[16384,291],[24576,612],[32768,950],[49152,1645],[65536,2351],[131072,5214],[262144,10996],[524288,22609]];
const table=(rows,width,lower)=>[[1,base],...rows.map(([j,k])=>{
 const d=P(lower,sub(I(width),D(1,j))),l=exp(A(P(-j,d),P('.052',k)));
 const eps=P('4.08',j,S(D(2*(2*k+1),sub(U,exp(P(-2,d))))),l);
 return [j,P(coef,A(S(dmax),P(D(ZD,3),A(D(c1,k+1),eps))))];})];
export const graphTable=table(grid,'.00235',dp);
// Reflected finite feet on the wider material graph, at the identical R580 field.
export const reflectedTable=table([[3072,2],[4096,14],[5120,38],[6144,76],[7168,123],[8192,175],[12288,413],[16384,670],[24576,1205],[32768,1753],[49152,2865],[65536,3986],[131072,8507],[262144,17601]],'.00380','.954469');
lt(D('1.923981','6.088851'),'.329');lt(D('2.180194','6.646966'),'.329');lt(P(D('1.923981','6.088851'),D('2.180194','6.646966')),'.104');
const inc='1.646',HS=A(1434,P(inc,A(P('2.801','24.786253'),P(10,'2.389210'),P('1.60','4.101002')))),HN=A(4427,P(inc,A(P('4.890','4.101002'),P(10,'10.643271'))));
lt(HS,1599);lt(HN,4636);
const d=I('1e-9'),mass=A(P(150,'1e17'),D(P(4,2,2,'2.1e18',S(S(d))),S(S(2))));
const rho='.00231',ap='.62',constW=D(P(2,'3.2',mass),S(P(sub(U,exp(P(-2,rho,ap))),sub(U,exp(P(-2,rho))))));
lt(D('.630','1.015669'),'.622');lt(ap,D('.630','1.015669'));lt(rho,P('.00235',dp));lt(constW,'3e22');

// Two primitives on each physical source graph, including the resulting mean.
const physicalEll=I('.775490'),weightedEll=I('.779929'),physicalCombo=I('5.896817');
const hUpper=I('1.010295'),hLower=I('.989718'),band=I('.010'),center=I('.981'),half=I('.257');
lt(sub(center,half),D(1,P(dmax,hUpper)));
lt(D(1,P(dmin,hLower)),A(center,half));
const scaled=D(A('2.168',center),half);
// Maximum over a circle of the Green function of C minus [-1,1] is asinh(scaled).
const bSlope=D(P(half,log(A(scaled,S(A(1,P(scaled,scaled)))))),band);
const bmax=D(1,P(dmin,hLower));
const rx=P(3,D(A(P(hUpper,bSlope),P('4.31',bmax)),hLower));
lt(rx,270);
const den=P(dmax,S(dmax)),C2=P(den,A(physicalCombo,P(weightedEll,rx)));
const freeCost=P(coef,S(dmax)),firstCost=P(coef,A(S(dmax),P(D(ZD,3),S(dmax),weightedEll)));
const secondCost=P(D(coef,3),A(P(den,physicalEll),P(D(ZD,3),C2)));
export const primitivePrice=j=>minCost(firstCost,A(freeCost,D(secondCost,j)));
function minCost(a,b){return a[1]<b[1]?a:b;}

export const weightedMass=[I(1599),I(4636)];
if(process.argv.includes('--receipt'))console.log(JSON.stringify({dF:up(dF),fullGain:[[6.646966,2.180194],[6.088851,1.923981]],graph:graphTable.map(([j,c])=>[j,up(c)]),mass:[up(HS),up(HN)],outer:up(constW)}));
