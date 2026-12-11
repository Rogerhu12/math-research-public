// Finite real arc and angle prices. Run with node.
import assert from 'node:assert/strict';

const dig=10n**15n;
function integerRoot(a){
  if(a<2n)return a;
  let x=1n<<BigInt(Math.ceil(a.toString(2).length/2));
  while(true){const y=(x+a/x)/2n;if(y>=x)return x;x=y;}
}
const number = x=>BigInt(Math.round(x*1e9))*(dig/1000000000n);
const span = a=>[a,a];
const iv=x=>span(number(x));
const plus=(a,b)=>[a[0]+b[0],a[1]+b[1]];
const neg=a=>[-a[1],-a[0]];
const sub=(a,b)=>plus(a,neg(b));
const mn=a=>a.reduce((x,y)=>x<y?x:y),mx=a=>a.reduce((x,y)=>x>y?x:y);
function product(a,b){
 const p=[a[0]*b[0],a[1]*b[0],a[0]*b[1],a[1]*b[1]];
 return [mn(p)/dig-1n,mx(p)/dig+1n];
}
const square=x=>product(x,x);
function ratio(a,b){assert(b[0]>0n);return product(a,[dig*dig/b[1]-1n,dig*dig/b[0]+1n]);}
const root=a=>{assert(a[0]>=0n);return [integerRoot(a[0]*dig),integerRoot(a[1]*dig)+1n]};
const one=iv(1),tw=iv(2);
const co=x=>root(sub(one,square(x)));
function second(t,j){
 const g=c=>co(ratio(iv(c),iv(j)));
 return sub(sub(product(tw,g(t[1])),g(t[0])),g(t[2]));
}
for(const [t,jl,j0,b,goal] of [
 [[.10,.25,.40],.780,1.220,.7608,.0174614],
 [[.05,.275,.50],.857,1.145,.762,.0210399]
]){
 assert(sub(product(iv(b),second(t,jl)),second(t,j0))[0]>number(goal));
}
for(const [a,b,x0j,x1j,x0max,bmin,d1,d2,rgoal,detgoal] of [
 [.22,.28,1.220,.780,2.378,.7608,.06,.06,1.05233,.000000114],
 [.25,.30,1.145,.857,1.252,.762,.10,.10,1.02970,.00000149]
]){
 const x0=ratio(one,square(iv(x0j))),x1=ratio(one,square(iv(x1j)));
 const t=(c,x)=>sub(one,product(square(iv(c)),x));
 const c=product(ratio(t(b,x0),t(b,x1)),ratio(t(a,x1),t(a,x0)));
 const cross=product(c,root(c));assert(cross[0]>number(rgoal));
 const det=[square(iv(bmin)),sub(cross,one),ratio(one,square(iv(x0max))),x1,
            square(iv(d1)),square(iv(d2))].reduce(product);
 assert(det[0]>number(detgoal));
}
console.log('Both fixed-metric spherical mouth gates pass.');
