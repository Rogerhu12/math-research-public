"use strict";
// A posterior correction on one already paid cell. No original field is solved.
// P is the chosen exact 2^-240 polynomial primitive of the center of the
// scaled residual F. All derivatives are of exact finite coefficients.
// Uniform input remainders are never differentiated.
const p=require("./certified_signed_polynomial.cjs");
const S=p.SCALE;
const plus=xs=>xs.reduce(p.add);
const upQ=(a,n,d)=>p.ceil(a*n,d);
const down=(a,b)=>p.floor(a*b,S);
const center=f=>new p.Poly(f.degree,f.order,f.parity,Array.from(f.a),0n);
function primitive(f,h){
 const width=2*f.order+1,a=Array((f.degree+2)*width).fill(0n);
 for(let j=0;j<=f.degree;j++)for(let k=0;k<width;k++){
  const n=f.a[j*width+k]*h.n,d=h.d*BigInt(j+1),sign=n<0n?-1n:1n;
  a[(j+1)*width+k]=sign*p.floor(p.abs(n)+d/2n,d);
 }
 return new p.Poly(f.degree+1,f.order,f.parity,a,0n);
}
function radialDerivative(f,h){
 if(f.error!==0n)throw Error("Cannot differentiate an unknown radial remainder");
 if(f.degree===0)return p.zero(f.parity);
 const width=2*f.order+1,words=[];
 for(let j=1;j<=f.degree;j++)for(let k=0;k<width;k++)words.push([BigInt(j)*f.a[j*width+k]*h.d,S*h.n]);
 return p.fromRationals(f.degree-1,f.order,f.parity,words);
}
function angularDerivative(f){
 if(f.error!==0n)throw Error("Cannot differentiate an unknown angular remainder");
 const a=[];
 for(let j=0;j<=f.degree;j++)for(let k=-f.order;k<=f.order;k++)
  a.push(2n*BigInt(f.parity?-k:k)*f.a[j*(2*f.order+1)+k+f.order]);
 return new p.Poly(f.degree,f.order,1-f.parity,a,0n);
}
function normBound(xs){return p.normUp(xs.map(p.bound));}
function budget({F,J,V,D,Ds,Dx,B,C,h,denominator_lower,jacobian_lower,primitive_offset=null}){
 if(F.length!==3||h.n<=0n||h.d<=0n||denominator_lower<=0n||jacobian_lower<=0n)throw Error("Invalid original cell");
 if(primitive_offset&&(!Array.isArray(primitive_offset)||primitive_offset.length!==3||primitive_offset.some((f,i)=>f.degree!==0||f.error!==0n||f.parity!==F[i].parity)))throw Error("The carried primitive must be exact finite endpoint coefficients");
 const P=F.map((f,i)=>primitive_offset?p.add(primitive(f,h),primitive_offset[i]):primitive(f,h)),Ps=P.map(f=>radialDerivative(f,h)),Px=P.map(angularDerivative);
 const FminusPs=F.map((f,i)=>p.sub(f,Ps[i]));
 const primitive_sup=p.quotientUp(normBound(P),denominator_lower);
 const primitive_right=p.quotientUp(normBound(P.map(f=>p.endpoint(f,1))),denominator_lower);
 const direct_remainder=p.quotientUp(normBound(FminusPs),denominator_lower);
 const omega=p.quotientUp(p.normUp([p.bound(B),p.bound(C)]),denominator_lower);
 const rotation=p.productUp(omega,primitive_sup);
 const advection=p.productUp(p.quotientUp(p.bound(V),jacobian_lower),p.quotientUp(normBound(Px),denominator_lower));
 const LDnum=p.sub(p.mul(J,Ds),p.mul(V,Dx));
 const JDlower=down(jacobian_lower,denominator_lower);
 if(JDlower<=0n)throw Error("Lost positive denominator in material derivative");
 const relative_denominator_derivative=p.quotientUp(p.bound(LDnum),JDlower);
 const denominator_change=p.productUp(primitive_sup,relative_denominator_derivative);
 const residual=direct_remainder+rotation+advection+denominator_change;
 const A_increment=primitive_right+upQ(residual,h.n,h.d);
 const B_local_from_e=upQ(primitive_sup,h.n,h.d)+upQ(residual,h.n*h.n,2n*h.d*h.d);
 return {primitive_sup,primitive_right,direct_remainder,rotation,advection,denominator_change,residual,
   omega,relative_denominator_derivative,A_increment,B_local_from_e,
   primitive_centers:P,FminusPs,LDnum,
   original_remainder_norm:p.normUp(F.map(f=>f.error)),
   exact_primitive_left_zero:P.every(f=>p.bound(p.endpoint(f,0))===0n),
   exact_primitive_left_matches_offset:P.every((f,i)=>p.bound(p.sub(p.endpoint(f,0),primitive_offset?primitive_offset[i]:p.zero(f.parity)))===0n)};
}
module.exports={primitive,radialDerivative,angularDerivative,budget,normBound,center};
