/** An endpoint-preserving, fully finite Eulerian defect correction.
 * r is a selected polynomial approximation to the physical transport residual.
 * chi_s=mean(r)-r, chi(left)=chi(right)=0, so adjoining corrected subcells
 * have identical actual material boundary traces. No approximate PDE is inverted. */
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,I,qr,cd,fd,zero,add,sub,neg,div,mul}=pairedFieldPrimitives();
function weights(k){const f=[];for(let j=1;j<=k;j++)f.push(qr(1n,BigInt(j+1)));return f;}
export function momentCorrection(T,{inverse,width,iterations=2,modes=144,degree=7}){
 const factor=qr(width,2n*ONE),w=weights(degree);
 return (_,{E,C,B,Dy})=>{let orientationChange=0n;
 for(let it=0;it<iterations;it++){const pred=T.multiply(E,inverse),d=Math.min(pred.re.length-1,degree),K=Math.min(pred.K,modes);
  function series(rows,imag){const vel=Array.from({length:d+1},()=>Array(2*K+1).fill(zero)),
      pos=Array.from({length:d+2},()=>Array(2*K+1).fill(zero));
   for(let j=-K;j<=K;j++){const c=j+K,idx=pred.K+Math.abs(j),sign=imag?(j<0?-1n:j===0?0n:1n):1n;
    for(let i=1;i<=d;i++){const z=sign*rows[i][idx],q=[z,z];vel[i][c]=neg(q);if(i%2===0)vel[0][c]=add(vel[0][c],mul(w[i-1],q));}
    for(let i=0;i<=d;i++){const v=mul(factor,div(vel[i][c],I(i+1)));pos[i+1][c]=v;pos[0][c]=i%2===0?add(pos[0][c],v):sub(pos[0][c],v);}}
   return [vel,pos];}
  const [vr,hr]=series(pred.re,false),[vi,hi]=series(pred.im,true),dUs=T.fromIntervals(vr,vi),dUy=T.derivative(T.fromIntervals(hr,hi));
  E=T.add(E,T.add(T.multiply(C,dUs),T.multiply(B,dUy)));Dy=T.add(Dy,dUy);orientationChange+=dUy.total;}
 return{E,Dy,orientationChange};};
}
