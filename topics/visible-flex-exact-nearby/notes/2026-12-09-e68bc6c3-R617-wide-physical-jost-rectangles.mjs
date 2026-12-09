// R607: wider complex scalar mass, directed endpoint norms, and the exact mixed mask.
import * as A160 from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readFileSync} from 'node:fs';
import {createHash} from 'node:crypto';
const {I,U,Z,ONE,add,sub,mul,div,sqrt,exp,log,toFloat}=A160;
const A=(...v)=>v.map(I).reduce(add), P=(...v)=>v.map(I).reduce(mul);
const D=(x,y)=>div(I(x),I(y)), S=x=>sqrt(I(x)), sq=x=>P(x,x);
const mn=(a,b)=>a[1]<b[1]?a:b, up=x=>toFloat(I(x))[1];
const lt=(a,b)=>{if(!(I(a)[1]<I(b)[0]))throw Error('gate '+up(a)+' / '+up(b));};
const pi=I('3.141593'),m=I('.376354'),M=I('1.740'),h=I('.0008');
const frontier=P('2.353704',D(P('.00042','1.188630'),3),exp(I('.534672')));
lt(frontier,'.00114');lt(D(frontier,'2.353704'),'.000759');
const coreGap=P(6,'.106','1.603',D(2,3),S(30),h,S(h));
lt(A('.00042',coreGap),'.00056');
const bodyBare=D(A('2345.452945','8755.014641'),m);
const bodyPole=P('63325.055917',D(M,'1.603'),sq(D('.718',m)));
const small=I('.0003'), germ=I('.0000199'),mphi=I('.718');
let core=Z;
for(const [mu,muMax,k2,k3,HH,Ht,dh,B,old] of [
 ['20.35','20.539','231.543857','86.250207','.044352370','.998182880','5.776442369','45.003137','1.044085'],
 ['2.1964','2.274','95.719262','.000001','.037796969','.157697888','1.823234824','3.852408','10.693008']]){
 const l=D(k2,P(4,mu)), dl=A(D(k3,P(6,mu)),P(2,sq(l)));
 const R=P(D(P(2,S(30)),'.0805'),exp(P(HH,h)),Ht);
 const b=A(l,HH,P(R,h,S(h))),K=exp(P(b,h)),S1=P('.4',K,b),iv=D(1,sub(U,P(S1,h)));
 const point=A(D(A(dl,dh),12),D(P(K,sq(b)),14),
   P(D(5,16),sq(S1),A(3,P(2,S1,h)),sq(iv)),
   P(R,S(h),A(D(5,32),D(P(exp(P('.4',R,sq(h),S(h))),sq(iv)),8))),
   D(sq(l),4),D(dl,2),D(P(HH,l),2),B);
 const inner=D(P(4,S(S(small)),point),P(mphi,S(mu),S(S(mu))));
 const outer=D(old,S(S(P(mu,small))));
 const label=P(4981000,'1.603',D(4,5),S(S(muMax)),h,S(S(h)));
 core=A(core,inner,outer,label);
}
lt(P(1062,'.00114'),'1.211');lt(exp(P(1062,'.00114')),'3.36');
const pureOuter=D(P('.4700','3.36','2.82'),P(m,S(P('2.1964',germ)),S(S(P('2.1964',germ)))));
const pureCore=P(D(P(4,S(S(germ)),'3.36','2.82'),mphi),
 A(D(1,P(S('2.1964'),S(S('2.1964')))),D(1,P(S('20.35'),S(S('20.35'))))));
const mass=P('2.072',A(P(5,A(bodyBare,bodyPole)),core,pureOuter,pureCore));lt(mass,2950000);
const eta=I('.747'),v=exp(P(pi,eta)),r1=A(1,v),
 cosh=x=>D(A(exp(x),exp(P(-1,x))),2), ratio=P(v,cosh(D(P(pi,eta),2)),D(M,m));
const sec=S(D(sub(U,D(eta,S(A(1,sq(eta))))),2));
const pow=(x,n,d)=>exp(P(D(n,d),log(I(x))));
const cdf=A(1,P(pow(sec,-7,6),A(pow(ratio,1,7),D(P(r1,sub(pow(r1,1,6),U)),sub(r1,U)))));
lt(cdf,'7.22');
const jac=P(D(m,M),D(sub(U,sq(eta)),A(1,sq(eta))));lt('.061',jac);
const ph=D(A(1,D(log(I(29)),P(S(2),exp(U)))),S(jac));lt(ph,'7.62');
const dense=P(128,sq(cdf),ph,mass),thin=P(32,cdf,'1.548',mass);
lt(dense,'1.6e11');lt(thin,'1.15e9');

function pinned(name,blob){
 const path=new URL('./'+name,import.meta.url);
 const bytes=readFileSync(path);
 if(createHash('sha1').update('blob '+bytes.length+'\0').update(bytes).digest('hex')!==blob)throw Error(name);
 return bytes.toString();
}
function piece(src,a,b){
 const i=src.indexOf(a),j=src.indexOf(b,i);
 if(i<0||j<0)throw Error('section '+a);
 return src.slice(i,j);
}
const legacy=pinned('2026-12-08-e68bc6c3-R617-effective-matching.mjs','19c676188f7743f6af2081649c4eaf2f2fde7847');
const layers=pinned('2026-12-08-e68bc6c3-R617-jost-layer-bounds.mjs','487b1f78fdf73eef47bd6a1c819f3d714f3b4dac');
pinned('2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs','7f6bc48900087f2fd2fe174210849a15fe3d9ab9');
const names='const {I,U,Z,ONE,scale,add,sub,mul,div,sqrt,exp,log,toFloat}=ALG;\n';
const helpers='const lt=(x,y)=>{if(I(x)[1]>=I(y)[0])throw Error("comparison")};const A=(...v)=>v.map(I).reduce(add),P=(...v)=>v.map(I).reduce(mul),D=(a,b)=>div(I(a),I(b)),S=v=>sqrt(I(v)),sq=v=>P(v,v),lo=v=>toFloat(v)[0],up=v=>toFloat(v)[1];\n';
const oldGreen=piece(legacy,'const tau=','export function schur');
const sieve=piece(legacy,'export let enumerateDyadic;','const isEntry=').replace('export ','')+'}\n';
const middle=Function('ALG',names+helpers+oldGreen+sieve+'\nreturn {originalEdges:cuts,firstR,repeat,enumerateDyadic,lo,up};')(A160);
const bounds=piece(layers,'const trims=','// Complex pole cancellation');
const equal=piece(layers,'function evaluate(','const rows=');
const old=piece(equal,'  const leak=n=>','  const a=[');
const repl=`  const leak=n=>{
   function branch(price,low){
     const step=exp(di(sub(pr(low,n),pr('.00042',j)),8));
     let z=I(price);for(let i=0;i<8;i++)z=pr(z,step);return z;
   }
   const saved=pr(branch('1.079e13','.00084'),sr(mn(U,pr('.00168',n))));
   const wide=branch('1.6e11','.00090'), small=pr(branch('1.15e9','.00084'),sr(I(2*n-1)));
   return mn(saved,mn(wide,small));
  };\n`;
const evaluate=Function('ALG','m',names+bounds+equal.replace(old,repl)+'\nreturn evaluate;')(A160,middle);
const rows=[[68000,9000,[800,135,65]],[68000,9000,[850,145,85]],[65536,8000,[1000,135,65]],[69500,10000,[750,135,65]]];
const result=rows.map(([l,k,ts])=>evaluate(l,k,[28,34],ts,48,I('1.079e13')));
console.log('R617_WIDE_RECTANGLES '+JSON.stringify({mass:up(mass),core:up(core),pure:up(A(pureCore,pureOuter)),
 cdf:up(cdf),variable:up(ph),dense:up(dense),thin:up(thin),rows:result}));
