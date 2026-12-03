"use strict";
/*
 * Nonzero radial normal rate for the ORIGINAL Frenet developable.
 * This uses its rank-one shape matrix, not an affine-ray or n_s=0 assumption.
 */
const {Q}=require("./keep_macro_variable_anisotropy.cjs");
const q=(n,d=1n)=>new Q(BigInt(n),BigInt(d)),parse=x=>x instanceof Q?x:new Q(...String(x).split("/")),S=1n<<240n;
function rootUpper(x){
 x=parse(x);if(x.n<0n)throw Error("Negative squared rate");
 const n=(x.n*S*S+x.d-1n)/x.d;if(n===0n)return q(0);
 let a=1n<<BigInt(Math.ceil(n.toString(2).length/2));
 for(;;){const b=(a+n/a)/2n;if(b>=a)break;a=b;}
 return q(a*a<n?a+1n:a,S);
}
function radialNormalRate({curvature,bound_b,R,radius_lower}){
 const K=parse(curvature),B=parse(bound_b),r=parse(radius_lower),rr=parse(R);
 if(K.n<0n||B.n<0n||r.n<=0n||rr.n<=0n)throw Error("Positive original geometry is required");
 const square=rr.pow(2).mul(B.pow(2)).div(r.pow(2).mul(q(1).add(B.pow(2))));
 const rawFactor=rootUpper(square),factor=rawFactor.cmp(q(1))<0?rawFactor:q(1);
 return{factor,rate:K.mul(factor),squared_factor:square,
   assumptions:"R295 original Frenet developable, positive u0/J/r, |kappa|<=curvature, |b(theta)|<=bound_b, and r>=radius_lower",
   radial_normal_is_not_assumed_constant:true};
}
module.exports={radialNormalRate,rootUpper,parse,q};
