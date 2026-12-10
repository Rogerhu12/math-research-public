// Both material-angle contours of the original 195-coefficient density.
import {readFileSync} from 'node:fs';
import * as A from '../2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';

const {I,U,Z,add,sub,mul,div,sq,sqrt,scale,exp,toFloat}=A;
const old=JSON.parse(readFileSync(new URL('../2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json',import.meta.url),'utf8'));
const c=old.parts.residual.coefficientwiseWholeRadialBounds;
if(c.length!==195)throw Error('wrong time-uniform balance');
const nodes=2048,pi=[I('3.14159265358979323846264338327950288')[0],I('3.14159265358979323846264338327950289')[1]];
const a=I(.43),s=I('.07158'),r=exp(scale(s,-1)),rr=sq(r),aa=sq(a),tw=scale(mul(a,r),2);
let total=Z,squares=Z;
for(let i=0;i<nodes;i++){
  const x=scale(pi,i,nodes),xx=sq(x);let term=U,co=U;
  for(let k=1;k<=12;k++){
    term=scale(mul(xx,term),1,2*k*(2*k-1));co=(k%2?sub:add)(co,term);
  }
  const z=mul(tw,[co[1],co[1]]);
  const q=sqrt(div(sub(add(U,mul(aa,rr)),z),sub(add(rr,aa),z))),iq=div(U,q);
  if(q[0]<U[0]||q[1]>exp(I('.18'))[0])throw Error('outside the verified balanced angle strip');
  let f=Z,h=U,l=U;
  for(const b of c){
    f=add(f,mul(mul(I(b),I('1.00000000000002')),scale(add(h,l),1,2)));
    h=mul(h,q);l=mul(l,iq);
  }
  total=add(total,f);squares=add(squares,sq(f));
}
const w=I('.37684'),den=mul(w,sqrt(w));
const norm1=div(scale(total,1,nodes),den),norm2=div(sqrt(scale(squares,1,nodes)),den);
const base=mul(sqrt(I(2)),exp(scale(s,-355)));
if(norm1[1]>=I('.002584546')[0]||norm2[1]>=I('.008854006')[0]||base[1]>=I('1.30228e-11')[0])throw Error('angular L1 or L2 budget');
console.log('ORIGINAL_MERIDIAN_CONTOUR_MOMENTS',JSON.stringify({angularL1:toFloat(norm1)[1],angularL2:toFloat(norm2)[1],
    referencePerMode:toFloat(mul(base,norm1))[1],referenceAllModes:toFloat(mul(base,norm2))[1]}));