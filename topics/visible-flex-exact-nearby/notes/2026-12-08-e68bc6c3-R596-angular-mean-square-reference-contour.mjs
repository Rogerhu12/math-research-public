import {readFileSync} from 'node:fs';
import * as A from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
export function materialContour(A,c){
 const {I,U,Z,add,sub,mul,div,sq,sqrt,scale,exp,toFloat}=A;
 if(c.length!==195)throw Error('different signed field degrees');
 const nodes=2048,pi=[I('3.14159265358979323846264338327950288')[0],I('3.14159265358979323846264338327950289')[1]],
  a=I(.43),s=I('.07158'),r=exp(scale(s,-1)),rr=sq(r),aa=sq(a),ar=scale(mul(a,r),2),W=I('.37684');
 let total=Z,peak=Z;
 for(let i=0;i<nodes;i++){
  const x=scale(pi,i,nodes),xx=sq(x);let term=U,cos=U;
  for(let k=1;k<=12;k++){term=scale(mul(xx,term),1,2*k*(2*k-1));cos=(k%2?sub:add)(cos,term);}
  const z=mul(ar,[cos[1],cos[1]]),ratio=div(sub(add(U,mul(aa,rr)),z),sub(add(rr,aa),z));
  const q=sqrt(ratio),iq=div(U,q);let qp=U,qm=U,v=Z;
  if(q[0]<U[0]||q[1]>exp(I('.18'))[0])throw Error('outside the verified positive chart');
  for(const coefficient of c){
   v=add(v,mul(mul(I(coefficient),I('1.00000000000002')),scale(add(qp,qm),1,2)));
   qp=mul(qp,q);qm=mul(qm,iq);
  }
  total=add(total,sq(v));if(v[1]>peak[1])peak=v;
 }
 const M=div(sqrt(scale(total,1,nodes)),mul(W,sqrt(W))),e=exp(scale(s,-355)),
  whole=div(mul(mul(mul(sqrt(I(2)),e),M),sqrt(I('10.438858742'))),sqrt(I(1+1065**2)));
 return {contourL2:toFloat(M)[1],angularTailL2:toFloat(mul(mul(sqrt(I(2)),e),M))[1],physicalBodyDual:toFloat(whole)[1]};
}
const read=p=>JSON.parse(readFileSync(new URL(p,import.meta.url),'utf8'));
const rows=read('2026-12-07-e68bc6c3-R567-balanced-angular-strip-receipt.json').rows;
if(!rows.some(r=>r.widthY==='.18'&&r.physicalPhi>=.07158&&r.ReW>.37684))throw Error('unchanged positive real part required');
const c=read('2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json').parts.residual.coefficientwiseWholeRadialBounds;
console.log(JSON.stringify(materialContour(A,c)));
