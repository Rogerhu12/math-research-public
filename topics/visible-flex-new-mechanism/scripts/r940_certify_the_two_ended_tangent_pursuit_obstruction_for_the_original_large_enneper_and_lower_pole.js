'use strict';
// Exact rational arithmetic. Every test is a strict ordered integer comparison.
function abs(a){return a<0n?-a:a}
function gcd(a,b){return b?gcd(b,a%b):abs(a)}
function frac(n,d=1n){n=BigInt(n);d=BigInt(d);if(!d)throw Error('zero denominator');if(d<0n){n=-n;d=-d}let g=gcd(n,d);return [n/g,d/g]}
const v=x=>Array.isArray(x)?x:frac(x);
function add(x,y){let [a,b]=v(x),[c,d]=v(y);return frac(a*d+b*c,b*d)}
function neg(x){let [a,b]=v(x);return [-a,b]}
function sub(x,y){return add(x,neg(y))}
function mul(x,y){let [a,b]=v(x),[c,d]=v(y);return frac(a*c,b*d)}
function div(x,y){let [c,d]=v(y);return mul(x,frac(d,c))}
const sq=x=>mul(x,x), norm2=x=>x.reduce((t,c)=>add(t,sq(c)),frac(0)), R=frac;
function gt(x,y,name){let d=sub(x,y);if(d[0]<=0n)throw Error(name);return [name,d.join('/')]}
const q=R(23,20),a=R(1,4),h=R(5,2),q2=sq(q),q3=mul(q,q2);
const low=sub(q,div(q3,3)),strong=add(q,div(q3,3)),c=div(sub(1,q2),add(1,q2)),s=div(mul(2,q),add(1,q2));
const D=[sub(low,a),sub(h,q2)], V=[c,neg(s)], p=R(41,100),r=R(9,20);
const strongBare=[add(low,a),add(h,q2)];
const centers=t=>[add(strongBare[0],mul(t,s)),sub(strongBare[1],mul(t,add(1,c)))];
const b1=R(12,5),b2=R(8,17),C=mul(r,add(R(8,5),R(2,17))); 
const Z=[sub(add(D[0],mul(mul(b1,r),V[0])),mul(b2,r)),add(D[1],mul(mul(b1,r),V[1]))];
const chordBound=R(443,500),terminal=R(717,250),ratio=R(999998,1000000);
const logs=[
 gt(norm2(strongBare),sq(R(39,10)),'bare hard diameter > 3.90'),
 gt(norm2(centers(R(39,100))),sq(sub(R(449,100),R(78,100))),'the 0.39 balls force D > 4.49'),
 gt(norm2(centers(p)),sq(sub(R(113,25),mul(2,p))),'first two inward balls force D > 4.52'),
 gt(chordBound,C,'squared comparison right hand side is positive'),
 gt(sq(sub(chordBound,C)),norm2(Z),'every chased chord < 0.886'),
 gt(norm2([sub(strong,a),h]),sq(terminal),'terminal material chord > 2.868'),
 // Both positive pursuit angles are less than pi/2, and their sum is less
 // than 2*pi/3 since their sum cosine (5*15-12*8)/(13*17)=-21/221 > -1/2.
 gt(R(-21,221),R(-1,2),'sum of the two pursuit angles < 2*pi/3'),
 gt(sub(mul(ratio,terminal),mul(r,R(44,21))),mul(r,R(22,7)),'remaining intrinsic distance > pi*r')
];
console.log(JSON.stringify({r:r.join('/'),support_vector:Z.map(x=>x.join('/')),support_constant:C.join('/'),strict_rational_residuals:logs},null,2));
