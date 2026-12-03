'use strict';
// R286: posterior physical-angle transport and the actual second fundamental form.
// Every integer bound is nonnegative and scaled by 2^-240; h is an exact rational.
// A quotient residual bound must be the original numerator norm divided by D_min.
const p=require('./certified_signed_polynomial.cjs');
const S=p.SCALE;
function transportAngularUpper(z){
 const {A,B,Au,Bu,ee,ev,eeu,evu,T}=z;
 for(const x of [A,B,Au,Bu,ee,ev,eeu,evu,T])if(typeof x!=='bigint'||x<0n)throw Error('Nonnegative fixed-point upper bounds required');
 const n=BigInt(z.h[0]),d=BigInt(z.h[1]);if(n<0n||d<=0n)throw Error('Invalid cell width');
 const times=(x,power=1,denominator=1n)=>p.ceil(x*n**BigInt(power),denominator*d**BigInt(power));
 const TA=p.productUp(T,A),TB=p.productUp(T,B),Te=p.productUp(T,ee),Tv=p.productUp(T,ev);
 return {
  A:A+times(ee),
  B:B+times(A+ev)+times(ee,2,2n),
  Au:Au+times(TA+eeu)+times(Te,2,2n),
  Bu:Bu+times(TB+Au+evu)+times(Tv+2n*TA+eeu,2,2n)+times(Te,3,3n)
 };
}
function physicalResidualDerivativeUpper(z){
 const {epsilon,Jmin,Jx,Nmin,Nx}=z,frequency=BigInt(z.frequency);
 for(const x of [epsilon,Jx,Nx])if(typeof x!=='bigint'||x<0n)throw Error('Nonnegative fixed-point upper bounds required');
 if(Jmin<=0n||Nmin<=0n||frequency<0n)throw Error('Positive original J and abs(N) lower bounds required');
 const logarithmic=p.quotientUp(Jx,Jmin)+2n*p.quotientUp(Nx,Nmin);
 return p.productUp(epsilon,p.quotientUp(frequency*S+logarithmic,Jmin));
}
// Pure identity, evaluated in the caller's exact or outward arithmetic.
// The caller must verify r>0 and h>0. Ordinary Number arithmetic is diagnostic.
function bodySecondForm(z,arithmetic){
 const {add,sub,mul,div,sqrt}=arithmetic;
 const {r,rp,L,M,N,a,b,c,P,Q,S,Qu,Su}=z;
 const V=add(r,Q),h=sqrt(add(mul(V,V),mul(S,S))),two=x=>add(x,x);
 const ss=div(mul(L,V),h);
 const su=div(sub(mul(V,sub(M,b)),mul(S,add(rp,c))),h);
 const uu=add(add(mul(add(div(N,r),a),h),mul(P,su)),div(sub(mul(V,Su),mul(S,Qu)),h));
 const k11=ss,k12=div(sub(su,mul(P,ss)),h);
 const k22=div(add(sub(uu,two(mul(P,su))),mul(mul(P,P),ss)),mul(h,h));
 return {h,second:{ss,su,uu},orthonormal:{k11,k12,k22}};
}
module.exports={transportAngularUpper,physicalResidualDerivativeUpper,bodySecondForm};
