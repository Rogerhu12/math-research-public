/* Directed derivative transfer on the complete R549 shooting tube. */
import {readFileSync} from 'node:fs';
const U=10n**42n,ceil=(a,b)=>(a+b-1n)/b;
function q(x){
 const [a,p='0']=String(x).toLowerCase().split('e'),[b,c='']=a.split('.');
 const n=BigInt(b+c),e=Number(p)-c.length;
 return e>=0?n*10n**BigInt(e)*U:ceil(n*U,10n**BigInt(-e));
}
const add=(...x)=>x.reduce((v,z)=>v+z,0n),mult=(a,b)=>ceil(a*b,U),mul=(...x)=>x.reduce(mult,U);
const div=(a,b)=>ceil(a*U,b),sq=a=>mult(a,a),mx=(a,b)=>a>b?a:b;
const show=x=>{const a=10n**25n,n=ceil(a*x,U);return String(n/a)+'.'+String(n%a).padStart(25,'0');};
function root(a){let l=0n,r=mx(a,U);while(l+1n<r){const t=(l+r)/2n;if(t*t>=a*U)r=t;else l=t;}return r;}


const max=a=>a.reduce(mx),norm2=(...x)=>root(add(...x.map(sq)));
export function completeTubeDerivative(report){
 const y=report.rawWeak,E=q(report.energy),eta=div(E,q(16)),cm=mult(q('1.000008'),root(q(7)));
 const r=div(mul(q(2),add(...['first','second','amplitudeWithoutF','unprojectedDensityVariation','baseDensity'].map(k=>q(y[k])))),E);
 const half=q('1.000008');
 let sum=0n;
 for(let j=1;j<=3;j++){
  const n=q(3*j),weight=Array(j).fill(q('1.01')).reduce(mult,U);
  sum+=div(sq(mul(weight,n,n-q('.9997'))),root(add(U,sq(n)))-1n);
 }
 const K=root(mult(q(2),sum));
 const remainder=add(mul(K,norm2(div(q('.0431'),mul(q(3),root(q(2))-1n)),div(q('.0141'),q('.9997')))),q('.00018'));
 const R=q(4000),parts=[];
 for(let b=0;b<2;b++){
  const wc=q(b?'.009734':'.018316'),w2=sq(wc),g=b?mult(q('1.234'),eta):0n,cut=y.cap[b];
  const Y=q(cut.Y),p=mult(q(2),q(b?'5.202e-8':'5.990e-8')),a=div(Y,q(3)),
  A=mul(q('1.031'),root(q(6)),Y),h=mult(cm,E),aMax=mult(cm,a),yMax=mult(cm,Y),ps=mult(cm,p);
  const pp=mul(q('1.0003'),div(q(cut.Pprime),w2));
  const complexT=add(q('.00131'),div(mul(q('4002'),A),mul(q('.633'),q('2.06'))));
  if(complexT>=q('.00296745'))throw Error('cap chart');
  const dd=add(mul(q('.60'),h),mul(q('.002'),aMax),mul(q('.121'),yMax),mul(q(51),g),mul(q('.121'),pp));
  const ppTheta=add(mult(q('1.06'),A),mult(q('.002'),E),mult(q(4),g));
  const ds=add(mul(q('.157'),add(ppTheta,mult(q('1.002'),aMax))),q('.00000002'));
  const nonprincipal=div(mult(q('.24'),remainder),R-U),principal=mult(q(3),dd),tangent=mult(q(3),ds);
  const angularSeam=mult(q(9),add(mult(q('.111'),add(pp,ps)),mul(q('.000070'),q('.000002'))));
  const scalarSeam=mul(q(2),q('.60'),q('.000072'),w2);
  const ampSeam=div(mul(q(2),q('1.234'),q(51),q('.000072'),w2),q(16));
  const ampPort=div(mul(q('.24'),q('1.234'),w2),R-U);
  const field=add(nonprincipal,principal,tangent,angularSeam,scalarSeam),amplitude=b?add(ampSeam,ampPort):0n;
  const total=add(field,amplitude);
  parts.push({complexT:show(complexT),deltaD:show(dd),deltaS:show(ds),nonprincipal:show(nonprincipal),field:show(field),amplitude:show(amplitude),total:show(total)});
 }
 const trace=mult(sq(half),add(max(parts.map(x=>q(x.field))),q(parts[1].amplitude)));
 const densityFlux=div(mul(q('2.00003'),add(...y.cap.map(x=>q(x.flux)))),E);
 const transfer=add(r,trace,densityFlux),M=q('8452.69'),relative=mult(M,transfer);
 if(relative>=U)throw Error('complete tube transfer');
 return {nonprincipalInput:show(remainder),interior:show(r),caps:parts,densityFlux:show(densityFlux),
  operatorDifference:show(transfer),relative:show(relative),completeInverse:show(div(M,U-relative))};
}
if(process.argv[1]?.endsWith('R549-regular-shooting-graph.mjs')){
 const z=JSON.parse(readFileSync(new URL('./2026-12-07-e68bc6c3-R539-nonlinear-radial-degree-receipt.json',import.meta.url)));
 console.log(JSON.stringify(completeTubeDerivative(z),null,2));
}
