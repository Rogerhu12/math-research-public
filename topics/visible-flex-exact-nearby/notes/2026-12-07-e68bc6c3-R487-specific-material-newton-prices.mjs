import {I,U,Z,fromFloat,add,sub,mul,div,sq,sqrt,scale,abs,toFloat} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {readFileSync} from 'node:fs';
const s=(...a)=>a.reduce(add,Z),p=(...a)=>a.reduce(mul,U),up=x=>toFloat(x)[1];
export function exactResponseCosts(receipt){
 return receipt.result.map(e=>{
  const h=e.trialMaterialHessianAndSlopeSup.map(fromFloat),a=e.auxiliaryCoordinates.map(x=>fromFloat(Math.abs(x))),w=I('1.722'),len=I('11.970'),err=fromFloat(e.trueH1ErrorUpper),
  ts=sqrt(add(mul(len,s(sq(h[0]),sq(mul(w,h[1])),sq(mul(w,h[2])))),add(sq(a[0]),sq(a[1])))),total=add(ts,err),eta=scale(add(a[0],err),1,16),etap=mul(eta,I('2499.092')),
  sg=[0,0,0].map((_,ord)=>{let q=ord===0?U:Z;for(let j=1;j<=e.m;j++){const n=I(3*j),den=sqrt(add(U,sq(n)));let v=U;for(let k=0;k<2*ord;k++)v=mul(v,n);q=add(q,scale(div(v,den),2));}return mul(I('1.000008'),sqrt(q));}),
  v=add(h[0],mul(sg[0],err)),vt=add(mul(w,h[2]),mul(sg[1],err)),
  // The raw tangential second derivative of the frozen quintic is controlled
  // by its own finite Fourier coefficients: sum_j n^2 |z_j| <= 3m sum_j n |z_j|.
  vtt=add(mul(I(3*e.m),mul(w,h[2])),mul(sg[2],err));
  return {m:e.m,trialH1Product:up(ts),trueH1Product:up(total),trueEta:up(eta),amplitudeJet:up(etap),wholeScalarSup:up(v),materialAngularFirst:up(vt),materialAngularSecond:up(vtt),materialErrorH1:up(err)};
 });
}
if(import.meta.url===`file://${process.argv[1]}`){const u=new URL('./2026-12-07-e68bc6c3-R487-specific-material-newton-receipt.json',import.meta.url);console.log(JSON.stringify(exactResponseCosts(JSON.parse(readFileSync(u,'utf8'))),null,2));}