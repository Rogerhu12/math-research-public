/** Construct a real polynomial material trial by integrating its chosen velocity.
 * Outward exact endpoints are propagated between cells. Proposals are canonical
 * dyadic Fourier coefficients, while the defining radial primitive is rational.
 */
import {pairedFieldPrimitives} from './2026-12-06-e68bc6c3-R487-low-schur-paired-balanced-fields.mjs';
const {ONE,I,qr,as,zero,one,neg,div,add,sub,mul,absTop,fd,cd,scalar,max}=pairedFieldPrimitives();
const blank=(n,z=zero)=>Array(n).fill(z),pt=v=>[v,v],zeros=(m,n)=>Array.from({length:m},()=>blank(n,0n));
export function canonicalMaterialPolynomial(T,P,K,d){
 const p=Math.min(d+1,P.re.length),re=zeros(p,2*K+1),im=zeros(p,2*K+1);
 for(let i=0;i<p;i++)for(let j=0;j<=Math.min(K,P.K);j++){re[i][K+j]=re[i][K-j]=P.re[i][P.K+j];
  if(j){im[i][K+j]=P.im[i][P.K+j];im[i][K-j]=-im[i][K+j];}}
 return T.model(re,im);
}
export function exactMaterialIntegral(T,incoming,V,width){
 const K=V.K,n=2*K+1,p=V.re.length,half=qr(width,2n*ONE),outgoing=Array(2*(K+1));
 if(incoming.length!==2*(K+1)||V.error)throw Error('exact chosen material derivative required');
 function part(rows,imag){
  const result=Array.from({length:p+1},()=>blank(n));
  for(let j=0;j<=K;j++){let c=incoming[2*j+imag],e=c;
   for(let i=0;i<p;i++){const v=rows[i][K+j];if(!v)continue;const q=div(mul(half,pt(v)),I(i+1));
    c=sub(c,q);if(!(i%2))e=sub(e,scalar(q,2));result[i+1][K+j]=q;result[i+1][K-j]=imag?neg(q):q;}
   result[0][K+j]=c;result[0][K-j]=imag?neg(c):c;outgoing[2*j+imag]=e;}
  return result;
 }
 const re=part(V.re,0),im=part(V.im,1);return {U:T.fromIntervals(re,im),Us:V,outgoing};
}
export function outgoingMaterialClock(T,K,warp=.43){
 const a=as(warp),x=blank(2*(K+1));let p=one;for(let j=1;j<=K;j++){
  p=mul(p,a);x[2*j+1]=div(j%2?p:neg(p),I(j));}return x;
}
/** All iterates are just choices of a finite polynomial, so a stopping criterion
 * or a low iteration count cannot invalidate a subsequently verified residual.
 * The returned candidate itself is an integral matching the supplied top trace. */
export function buildMaterialCell(T,{incoming,width,coefficient,angularModes,timeDegree=8,maxIterations=12,initialVelocity=null,source=null,stop='0.00000000000000000001'}){
 const K=angularModes,one=T.constant(1),negative=T.subtract(T.constant(0),coefficient),b=canonicalMaterialPolynomial(T,negative,coefficient.K,timeDegree),
  precision=I(stop)[1];let flow=initialVelocity??canonicalMaterialPolynomial(T,T.constant(0),K,0),prev=exactMaterialIntegral(T,incoming,flow,width),delta=0n;
 for(let n=1;n<=maxIterations;n++){
  const raw=source?T.subtract(T.multiply(b,T.derivative(prev.U)),source):T.multiply(b,T.add(one,T.derivative(prev.U))),next=canonicalMaterialPolynomial(T,raw,K,timeDegree);delta=T.subtract(next,flow).norm;
  prev=exactMaterialIntegral(T,incoming,next,width);flow=next;if(delta<=precision)return {...prev,iterations:n,change:delta};
 }
 return {...prev,iterations:maxIterations,change:delta};
}

/** Correct the velocity itself, so a shorter reciprocal C polynomial does not
 * set the precision floor at all resolved angular frequencies. */
export function opticalSpeedDesign(T,C,numerator,inverse,K,degree,corrections=1){
 let result=canonicalMaterialPolynomial(T,T.multiply(numerator,inverse),K,degree);
 for(let j=0;j<corrections;j++){const defect=T.subtract(numerator,T.multiply(C,result));
  result=canonicalMaterialPolynomial(T,T.add(result,T.multiply(inverse,defect)),K,degree);}
 return result;
}
