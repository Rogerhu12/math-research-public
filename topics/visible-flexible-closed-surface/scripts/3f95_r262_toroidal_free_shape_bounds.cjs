'use strict';
// Independent interval-free integer comparisons on the entire amplitude rectangle.
const den=10n**40n;
const ceil=(a,b)=>-floor(-a,b);
function floor(a,b){let z=a/b;return a%b<0n?z-1n:z}
function q(a,b=1){return [BigInt(a),BigInt(b)]}
const mul=(a,b)=>[a[0]*b[0],a[1]*b[1]],add=(a,b)=>[a[0]*b[1]+b[0]*a[1],a[1]*b[1]],sub=(a,b)=>add(a,[-b[0],b[1]]);
const pow=(a,n)=>[a[0]**BigInt(n),a[1]**BigInt(n)],lt=(a,b)=>a[0]*b[1]<b[0]*a[1];
const b=q(9,20),R=q(3,5),reach=q(23,200),tau=q(4,25),delta=q(315,10000);
let term=q(1),sum=q(0);
for(let j=1;j<=12;j++){term=mul(term,mul(tau,q(1,j)));if(j>=2)sum=add(sum,term)}
const remainder=mul(mul(term,mul(tau,q(1,13))),q(100,98));
const disc=mul(b,add(add(mul(q(3,8),q(14,100)),mul(q(6,35),q(2,100))),add(sum,remainder)));
const angle=q(231,1000),arc=q(71,1000),cos=sub(q(1),mul(q(1,2),pow(angle,2)));
const sineLower=sub(arc,mul(q(1,6),pow(arc,3)));
let factorial=1n;for(let k=1n;k<=21n;k++)factorial*=k;
const trunc=mul(mul(b,q(13900,99)),mul(pow(tau,21),q(1,factorial)));
const checks={displacement:lt(disc,delta),angle:lt(delta,mul(b,sineLower)),
 transverse:lt(q(1153,10000),mul(sub(sub(R,b),delta),cos)),offset:lt(add(mul(R,q(1,2)),reach),sub(b,delta)),
 curvature:lt(add(q(1),add(q(42,100),q(12,100))),mul(b,q(3423,1000))),
 analytic_order20_nine_jets_all_shape_partials:lt(trunc,q(1,10n**33n))};
if(Object.values(checks).some(x=>!x))throw Error(JSON.stringify(checks));
// Independent double-precision Fourier implementation. shift-and-add multiplication
// differs from the provider's convolve, with a centered stencil and Fourier evaluation.
function coeff(pv,qv,dp,dq){
 let c=new Map([[0,1]]),h=new Map([[0,1]]);
 function conv(v,terms){const m=new Map;for(const [i,x] of v)for(const [j,y]of terms)m.set(i+j,(m.get(i+j)||0)+x*y);return m}
 const kernel=[[-2,-qv/2],[-1,-pv/2],[1,pv/2],[2,qv/2]];
 for(let k=1;k<=20;k++){h=conv(h,kernel);for(const [i,y]of h){h.set(i,y/k);c.set(i,(c.get(i)||0)+y/k)}}
 for(const [j,n] of [[1,dp],[2,dq]])for(let k=0;k<n;k++)c=conv(c,[[-j,-.5],[j,.5]]);
 return c;
}
function jet(c,u,der){let re=0,im=0;for(const [n,a] of c){
 const k=1+3*n,phi=3*n*u+der*Math.PI/2,w=.45*a*(k**der)/k;
 re+=w*Math.cos(phi);im+=w*Math.sin(phi)}return [re,im]}
let err=0,gram=0;const p0=.113,q0=-.014,e=2**-16,c=coeff(p0,q0,0,0);
for(const [i,j] of [[1,0],[0,1]]){
 const ch=coeff(p0+e*i,q0+e*j,0,0),cl=coeff(p0-e*i,q0-e*j,0,0),d=coeff(p0,q0,i,j);
 for(let h=0;h<41;h++){let u=2*Math.PI*h/(3*41),vel=jet(c,u,1);gram=Math.max(gram,Math.abs(vel[0]**2+vel[1]**2-.45**2));
 for(let k=0;k<=2;k++){let a=jet(ch,u,k),b=jet(cl,u,k),v=jet(d,u,k);for(let l=0;l<2;l++)err=Math.max(err,Math.abs((a[l]-b[l])/(2*e)-v[l]))}}
}
if(err>2e-8||gram>3e-14)throw Error(JSON.stringify({err,gram}));
console.log(JSON.stringify({checks,analytic_tail_upper_1e_33:true,displacement_upper_decimal_integer:ceil(disc[0]*den,disc[1]).toString(),denominator:den.toString(),sample_shape_derivative_error:err,sample_gram_error:gram}));
