'use strict';
// Rational margins used in the analytic extension from the actual R266 equator.
function verify() {
 const gcd=(a,b)=>b===0n?(a<0n?-a:a):gcd(b,a%b);
 function f(p,q=1n){p=BigInt(p);q=BigInt(q);if(q<=0n)throw Error('positive denominator required');const d=gcd(p,q);return[p/d,q/d]}
 const one=f(1),two=f(2),add=(a,b)=>f(a[0]*b[1]+b[0]*a[1],a[1]*b[1]),neg=a=>[-a[0],a[1]],sub=(a,b)=>add(a,neg(b));
 const mul=(a,b)=>f(a[0]*b[0],a[1]*b[1]),div=(a,b)=>f(a[0]*b[1],a[1]*b[0]),pow=(a,k)=>Array(k).fill(a).reduce(mul,one);
 const lower=(a,b)=>a[0]*b[1]<b[0]*a[1],assert=(v,n)=>{if(!v)throw Error(n)};
 const prod=(...x)=>x.reduce(mul,one), inv=x=>div(one,x), sq=x=>mul(x,x);
 const rhoLo=f(53,100),rhoHi=f(1423,1000),rp=f(53,100),B0=f(11,5),H=f(1897,1000),J=f(668,1000),S=f(325,1000000);
 assert(lower(f(1,50),mul(f(2,25),sub(one,J))),'angle inverse disk');
 assert(lower(div(add(one,J),sub(one,S)),f(167,100)),'initial complex radius of curvature');
 const rhoCap=sub(inv(sq(rhoHi)),sq(rp));assert(lower(one,mul(rhoCap,sq(B0))),'initial characteristic amplitude');
 assert(lower(div(H,prod(two,rhoLo,sq(sub(one,sq(mul(rhoHi,rp)))))),f(10)),'positive-window real derivative');
 const r0=f(1,1024),rxi=f(1,50),firstRatio=add(div(H,mul(two,rhoLo)),div(mul(f(167,100),r0),mul(rxi,sub(rxi,r0))));
 assert(lower(firstRatio,f(25)),'initial factorial derivative sum');
 function rate(amplitude,speed,cubic,D,C) {
   const K=mul(cubic,add(add(mul(f(3),sq(amplitude)),mul(f(3),amplitude)),one));
   return add(mul(mul(speed,C),sub(mul(two,C),D)),mul(C,K));
 }
 for(const [B,s,b,D,C,L] of [[B0,f(8,5),f(3,2),f(10),f(25),f(180)],[f(3),one,f(7,10),f(21),f(50),f(200)]])
   assert(lower(rate(B,s,b,D,C),mul(L,sub(C,D))),'shrinking analytic radius');
 const decay=add(mul(f(180),f(286,1000)),mul(f(200),f(32,1000)));
 assert(lower(decay,mul(f(85),f(69,100)))&&lower(f(69,100),add(f(2,3),f(2,81))),'uniform radius exceeds 2^-95');
 const expLt=(a,U)=>{let t=one,sum=one;for(let i=1;i<=18;i++){t=div(mul(t,a),f(i));sum=add(sum,t)}
   const next=div(mul(t,a),f(19)),tail=div(next,sub(one,div(a,f(20))));return lower(add(sum,tail),U)};
 assert(expLt(mul(f(50),f(32,1000)),f(5)),'complex flow domain');
 assert(expLt(mul(f(58),f(32,1000)),div(f(32),f(9,2))),'complex W');
 assert(lower(div(f(32),f(255)),sub(f(551,1000),f(2,5))),'reciprocal W');
 const A=mul(f(33),pow(f(66),5));assert(lower(A,f(1n<<36n)),'positive-side scalar CK speed');
 assert(lower(add(f(32,(1n<<19n)-1n),f(1,1n<<19n)),f(1,8192)),'positive-side real field change');
 return {equator:'988d24cabff99e833bb21c13587717870cfa550e5e0aa07bce9caf83c18ba278',trace_order:24,characteristic_angular_radius_exponent:-95,complex_W_radius_exponent:-104,positive_initial_radius_exponent:-112,positive_meridian_width_exponent:-167,field_change_numerator:1,field_change_denominator:8192};
}
if(require.main===module)console.log(JSON.stringify(verify(),null,2));
module.exports={verify};
