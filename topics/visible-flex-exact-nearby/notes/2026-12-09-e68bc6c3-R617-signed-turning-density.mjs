import fs from 'node:fs';
import {createHash} from 'node:crypto';
import * as Q from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {directedR487Metric} from './2026-12-06-e68bc6c3-R487-directed-metric-time-model.mjs';

function original(name,blob){
  const bytes=fs.readFileSync(new URL(name,import.meta.url));
  const hash=createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex');
  if(hash!==blob)throw Error('different input '+name);
  return bytes.toString('utf8');
}
const aligned=original('2026-12-07-e68bc6c3-R549-projected-finite-part.mjs','73f1cbb219d36b6f552184e65b1f90dec0d5b9a9');
const data=JSON.parse(original('2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json','b844742506799542ecd964a445608022326d098d'));
const old=JSON.parse(original('2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json','d593df4b9ce3130ca00fc10c3c2facbc354ae243'));
function metric(point){
  let code=aligned.slice(aligned.indexOf('function generateAlignedCaps('),aligned.indexOf('\nfunction amplitudeCells('));
  code=code.replace('for(let n=0;n<=180;n++){','for(let n=0;n<'+(point?1:60)+';n++){');
  if(point)code=code.replace("const ta=mul(I('.000005'),I(n)),tb=mul(I('.000005'),I(n+1));","const ta=I(0),tb=I(0);");
  return Function('Q','directedR487Metric','data','old',
    'const {I,U,Z,abs,sub,add,mul,div,hull,sym,scale,exp,toFloat}=Q;\n'+code+
    "\nreturn generateAlignedCaps(data,old,{eta:'8.449e-13',southShift:'3e-13',northShift:'1.9e-12'});")(Q,directedR487Metric,data,old);
}
const {I,U,add,sub,neg,mul,div,sqrt,exp,log,sym,sq,scale,toFloat}=Q;
const A=(...xs)=>xs.map(I).reduce(add), P=(...xs)=>xs.map(I).reduce(mul), D=(a,b)=>div(I(a),I(b));
const power=(a,n,d)=>exp(P(D(n,d),log(I(a))));
const T=I('.0003'), time=[0n,T[1]], rootRange=[I('.7369748')[0],I('1.216867')[1]];
const RAY=I('1.341647');
function trueKap(row){
  return row.kap.slice(0,3).map((x,i)=>add([I(x[0])[0],I(x[1])[1]],
    [I(row.deltaKap[i][0])[0],I(row.deltaKap[i][1])[1]]));
}
export const point=metric(true);
const interval=metric(false);
function core(side){
  const pointK=trueKap(point[side][0]),k=trueKap(interval[side].at(-1));
  const mu=k[0],l=D(k[1],P(2,mu)),lp=sub(D(k[2],mu),P(2,sq(l)));
  const hMax=I(side?'.036794':'.044862'),h=sym(hMax),dh=sym(I(side?'1.829173':'5.962383'));
  const b=sym(I(side?'3.855954':'45.056664')), db=I(side?'177.271':'708.213');
  const ht=I(side?'.144185':'1.028235'),v=sub(l,h);
  const K=P(sqrt(D([mu[1],mu[1]],[mu[0],mu[0]])),exp(P(3,hMax,T)));
  const e=P(sqrt([mu[1],mu[1]]),ht,17,exp(P(2,hMax,T)),D(1,sq(I('.16'))));
  const diffRatio=P(D(2,5),e,exp(P(3,hMax,T)));
  const integrand=A(lp,neg(dh),sq(v),P(v,sym(P(e,T,sqrt(T)))));
  const d2=A(P(D(4,35),[D(1,K)[0],K[1]],integrand),sym(P(D(2,5),K,e,sqrt(T))));
  const du=A(P(D(-2,5),v),P(time,d2)),d=P(time,du),den=sq(A(1,d));
  const diffSquared=[0n,P(sq(diffRatio),T,T,T)[1]];
  const withoutB=A(P(-.5,lp),P(.25,sq(l)),P(-.5,h,l),P(D(5,16),
    A(P(2,d2),neg(D(P(sq(du),A(3,P(2,d))),den)),D(diffSquared,den))));
  const Z=add(withoutB,b), bare=D(Z,P(sqrt(mu),rootRange));
  const labelSlope=P(RAY,1.5,D(side?'.728640':'21.209019',P('.0008',sqrt(I('.0008')))));
  const radial=scale(sq(D(pointK[1],pointK[0])),9,35),zc=add(radial,b);
  const l0=D(pointK[1],pointK[0]),k0=D(pointK[2],pointK[0]);
  const rootZ=A(zc,scale(k0,-3,7),scale(P(h,l0),-6,35),scale(sq(h),-11,140),scale(dh,-1,14));
  const increment=sqrt(A(1,D(P(time,k[1]),pointK[0]))), transport=exp(sym(P(T,hMax)));
  const width=D(P(6,'86.1',exp(P(hMax,T)),D(2,3),sqrt(mu),T,sqrt(T)),rootRange);
  const timeRatio=P(increment,add(transport,sym(width)));
  const normRatio=D(1,P(increment,transport)), rootUnits=P(rootRange,sqrt(pointK[0]));
  const shape=sub(A(withoutB,sym(P(T,db))),radial);
  const remainder=D(A(P(shape,normRatio),P(zc,sub(normRatio,U)),
    P(zc,sub(U,power(timeRatio,1,3)))),rootUnits);
  const maxModel=D(P(2,zc,sqrt(T),power(timeRatio,1,3)),rootUnits);
  if(Q.abs(maxModel)>I(5)[0])throw Error('model mass');
  return {mu:[mu[0],mu[0]],bare,rootZ,rootDensity:D(rootZ,rootUnits),numerator:Z,
    full:add(bare,sym(P(T,labelSlope))),labelSlope,radial,timeRatio,remainder};
}
const ends=[core(0),core(1)];
function price(L,model){
  const nu=D(1,6),cl=I('.99999995'),delta=D(P(nu,sub(U,nu)),A(1,D(3*L,'4.59'))),amp=A(1,delta);
  const c1=D(P(nu,amp),cl),rate=D(P(nu,power(2,1,6),sub(U,nu)),A('4.5',3*L));
  const c2=D(rate,sq(cl)),fees=[];
  for(const [side,c] of ends.entries()){
    const s0=P(D(2,3),'.7369748',sqrt(c.mu),T,sqrt(T));
    const x=D(c2,P(c1,s0));
    if(x[0]<=0n||x[1]>=U[0]||sq(P('4.59',s0))[1]>P(6,sub(U,cl))[0])throw Error('optical split');
    const f13=A(P(3,c1,power(x,1,3)),P(D(3,2),D(c2,s0),sub(power(x,-2,3),U)));
    const f1=A(P(c1,x),P(D(c2,s0),neg(log(x))));
    const m=Q.abs(model?c.remainder:c.bare);
    const inside=A(P(2,[m,m],sqrt(T),f13),P(D(2,3),c.labelSlope,T,sqrt(T),f1));
    const outside=P(A(side?'336.35855':'297.44020',model?5:0),D(rate,s0));
    fees.push(P(2,amp,A(inside,outside)));
  }
  const middle=P(A('38.91836',model?10:0),A(P(2,delta),sq(delta)));
  return toFloat(P(sqrt(I(3)),D(A(1,3*L),6*L),A(...fees,middle,P(3,'.000012005'))))[1];
}
const prices=[2**25,2**26,2**28,2**29,2**30,2**34,2**42,2**48].map(L=>[L,price(L,false),price(L,true)]);
console.log(JSON.stringify({ends:ends.map(e=>Object.fromEntries(Object.entries(e).map(([k,v])=>[k,toFloat(v)]))),prices}));
