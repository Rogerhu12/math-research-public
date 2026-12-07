"use strict";

// Run with Node.js. Exact arithmetic in (Z/227^3)[omega], omega^2+omega+1=0.
// After each arithmetic operation both coordinates lie between 0 and 227^3-1.
// The sums of at most three products in mul are less than 2^53.
const p = 227, modulus = p ** 3;
const mod = (a, m=modulus) => ((a % m) + m) % m;
function invInt(a, m=modulus) {
  let r=m, s=mod(a,m), u=0, v=1;
  while(s) { const q=Math.floor(r/s); [r,s]=[s,r-q*s]; [u,v]=[v,u-q*v]; }
  if(r!==1) throw Error("nonunit denominator");
  return mod(u,m);
}
const base = a => [mod(a), 0], zero=base(0), one=base(1), omega=[0,1];
const add=(x,y)=>[mod(x[0]+y[0]),mod(x[1]+y[1])];
const sub=(x,y)=>[mod(x[0]-y[0]),mod(x[1]-y[1])];
const scale=(x,c)=>[mod(x[0]*c),mod(x[1]*c)];
const mul=(x,y)=>[mod(x[0]*y[0]-x[1]*y[1]),mod(x[0]*y[1]+x[1]*y[0]-x[1]*y[1])];
const conj=x=>[mod(x[0]-x[1]),mod(-x[1])];
function inv(x) { const c=conj(x); return scale(c,invInt(mul(c,x)[0])); }
function pow(x,n) {
  if(n<0) return pow(inv(x),-n);
  let z=one;
  while(n) { if(n%2) z=mul(z,x); x=mul(x,x); n=Math.floor(n/2); }
  return z;
}
const m = (p-2)/3, N = 2*m+1, P = p-1;
const zeta = scale(pow(omega,2),-1), delta = add(one,scale(omega,2));
function check(value, message) { if (!value) throw Error(message); }
function equal(x,y) { return x[0]===y[0] && x[1]===y[1]; }
function blank() { return Array.from({length:N+1},()=>zero); }
const identity=blank(); identity[0]=one;
const addSeries=(u,v)=>u.map((a,i)=>add(a,v[i]));
const subSeries=(u,v)=>u.map((a,i)=>sub(a,v[i]));
const scaleSeries=(u,c)=>u.map(a=>mul(a,c));
function product(u,v) {
  const w=blank();
  for(let n=0;n<=N;n++) for(let i=0;i<=n;i++) w[n]=add(w[n],mul(u[i],v[n-i]));
  return w;
}
function reciprocal(u) {
  const w=blank(), lead=inv(u[0]); w[0]=lead;
  for(let n=1;n<=N;n++) {
    let total=zero;
    for(let i=1;i<=n;i++) total=add(total,mul(u[i],w[n-i]));
    w[n]=mul(scale(total,-1),lead);
  }
  return w;
}
function powerSeries(u,n) {
  let w=identity;
  while(n) {
    if(n%2) w=product(w,u);
    u=product(u,u); n=Math.floor(n/2);
  }
  return w;
}
function tateZeta(a,b) {
  const v=blank();
  v[0]=base((a-3)*invInt(6));
  for(let h=a;h<=N;h+=6) for(let k=1;h*k<=N;k++) {
    v[h*k]=sub(v[h*k],pow(zeta,mod(b*k,6)));
  }
  for(let h=6-a;h<=N;h+=6) for(let k=1;h*k<=N;k++) {
    v[h*k]=add(v[h*k],pow(zeta,mod(-b*k,6)));
  }
  return v;
}
function polynomial(coeff,x) {
  let total=zero;
  for(let i=coeff.length-1;i>=0;i--) total=add(mul(total,x),coeff[i]);
  return total;
}
// Li_{-n}(x) = (x d/dx)^n x/(1-x).
function polylogNegative(n,x) {
  let a=[zero,one];
  for(let k=0;k<n;k++) {
    const b=Array.from({length:a.length+1},()=>zero);
    for(let i=0;i<a.length;i++) {
      b[i]=add(b[i],scale(a[i],i));
      b[i+1]=add(b[i+1],scale(a[i],k+1-i));
    }
    a=b;
  }
  return mul(polynomial(a,x),pow(sub(one,x),-n-1));
}
const sourceConstant=scale(mul(pow(delta,-p),
  sub(polylogNegative(P,zeta),polylogNegative(P,inv(zeta)))),invInt(3));
const z0=scale(pow(delta,-P),-1), twoThirds=base(2*invInt(3));
function exactDivisorSums() {
  const a=blank();
  for(let u=1;u<=N;u++) {
    if(u%3===0) continue;
    for(let v=1;u*v<=N;v++) {
      let phase=(u%2 && v%2)?delta:base((u%2 || v%2)?1:-1);
      if(u%3===2) phase=scale(phase,-1);
      const difference=sub(pow(base(v),P),mul(z0,pow(base(u),P)));
      a[u*v]=add(a[u*v],mul(twoThirds,mul(phase,difference)));
    }
  }
  return a;
}
function eulerCoefficient(n) {
  let s=0,t=0;
  while(n%2===0) { s++; n/=2; }
  while(n%3===0) { t++; n/=3; }
  const chi=(s%2?-1:1)*(n%3===1?1:-1);
  const leading=sub(pow(base(3),t*P),scale(z0,chi));
  let dyadic=delta;
  if(s) {
    const x=pow(base(2),P), sign=s%2?-1:1;
    dyadic=sub(scale(add(pow(x,s),base(sign)),2),
      mul(add(pow(x,s+1),base(sign)),inv(add(x,one))));
  }
  let total=mul(twoThirds,mul(leading,dyadic));
  for(let ell=5;ell<=n;ell+=2) {
    let v=0;
    while(n%ell===0) { v++; n/=ell; }
    if(!v) continue;
    let local=zero;
    for(let i=0;i<=v;i++) {
      const sign=(ell%3===2 && i%2)?-1:1;
      local=add(local,scale(pow(base(ell),(v-i)*P),sign));
    }
    total=mul(total,local);
  }
  return total;
}
const positive=exactDivisorSums();
for(let n=1;n<=N;n++) check(equal(positive[n],eulerCoefficient(n)),'Euler row '+n);
const M=addSeries(addSeries(tateZeta(2,3),scaleSeries(tateZeta(5,0),omega)),
  scaleSeries(tateZeta(5,3),pow(omega,2)));
const flex=scaleSeries(tateZeta(2,0),base(-3));
const t=product(flex,reciprocal(M)), Z=subSeries(identity,powerSeries(t,6));
check(equal(Z[0],zero) && equal(Z[1],scale(delta,-12)),'chart normalization');
const powers=[identity];
for(let n=1;n<=N;n++) powers.push(product(powers[n-1],Z));
function convertToZ(f) {
  const a=blank();
  for(let n=0;n<=N;n++) {
    let residual=f[n];
    for(let i=0;i<n;i++) residual=sub(residual,mul(a[i],powers[i][n]));
    a[n]=mul(inv(powers[n][n]),residual);
  }
  return a;
}
const period=convertToZ(M); let hyper=M[0];
for(let n=1;n<=N;n++) {
  hyper=mul(hyper,base((2*n-1)*(3*n-2)*invInt(6*n*n)));
  check(equal(hyper,period[n]),'hypergeometric row '+n);
}
const inversePeriod=powerSeries(reciprocal(M),p);
const constantRow=convertToZ(inversePeriod), positiveRow=convertToZ(product(positive,inversePeriod));
let index=m+1;
while(index<=N && constantRow[index].every(x=>x%(p*p)===0)) index++;
check(index<=N,'missing invertible high row');
function divideByP(a) { check(a.every(v=>v%p===0),'nonintegral quotient');return a.map(v=>v/p); }
const recovered=scale(mul(divideByP(positiveRow[index]),inv(divideByP(constantRow[index]))),-1)
  .map(v=>v%(p*p));
check(equal(recovered,sourceConstant.map(x=>x%(p*p))),'constant from polylog');
const normalized=positiveRow.map((v,i)=>add(v,mul(recovered,constantRow[i])));
for(let n=m+1;n<=N;n++) check(equal(normalized[n],zero),'polynomial degree at '+n);
let d=[31,62]; // The root selected by the ordered 37-isogeny frame.
for(let j=0;j<2;j++) d=sub(d,mul(sub(pow(d,6),base(37)),inv(scale(pow(d,5),6))));
check(equal(pow(d,6),base(37)),'sixth root');
const values=[];
for(let i=0;i<6;i++) {
  const di=mul(d,pow(zeta,i));
  const tau=scale(polynomial([39503642,40124095,-2149885,427720,-7000585,541585].map(base),di),
    invInt(41430528));
  const mass=polynomial([7,9,4,0,1].map(base),di);
  values.push(mul(polynomial(normalized.slice(0,m+1),sub(one,inv(tau))),pow(mass,p)));
}
const digits=[1,3].map(k=>{
  let total=zero;
  for(let i=0;i<6;i++) total=add(total,mul(pow(zeta,-k*i),values[i]));
  const coordinate=mul(scale(total,invInt(6)),pow(d,-k));
  check(coordinate[1]===0 && coordinate[0]%(p*p)===0,'native projected coordinate');
  return coordinate[0]/(p*p);
});
const result={p,positive_cutoff:N,degree:m,first_invertible_row:index,
  cusp_constant_mod_p3:sourceConstant,reconstructed_constant_mod_p2:recovered,
  native_third_digits:digits};
check(index===76 && equal(sourceConstant,[10031659,0]) && equal(recovered,[35033,0])
  && equal(digits,[170,176]),'final independent readings');
console.log(JSON.stringify(result));
