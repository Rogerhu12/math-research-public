"use strict";

// The only prime in this certificate is the first good p = 5 (mod 222).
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
function root(A,n,test) {
  for(let a=0;a<p;a++) for(let b=0;b<p;b++) {
    let z=[a,b],h=sub(pow(z,n),A);
    if(h[0]%p || h[1]%p || (test && !test(z))) continue;
    for(let i=0;i<2;i++) z=sub(z,mul(sub(pow(z,n),A),inv(scale(pow(z,n-1),n))));
    if(sub(pow(z,n),A).some(Boolean)) throw Error("Hensel");
    return z;
  }
  throw Error("missing root in unramified quadratic ring");
}
function evalPoly(c,x) { let z=zero; for(let j=c.length-1;j>=0;j--) z=add(mul(z,x),base(c[j]));return z; }

// Length-three coefficients are for exp(t), so 2*jet[2] is the second logarithmic derivative.
const constant=x=>[x,zero,zero], jzero=constant(zero);
const ja=(x,y)=>x.map((v,i)=>add(v,y[i]));
const js=(x,y)=>x.map((v,i)=>sub(v,y[i]));
const jc=(x,n)=>x.map(v=>scale(v,n));
const jm=(x,y)=>[mul(x[0],y[0]),add(mul(x[0],y[1]),mul(x[1],y[0])),add(add(mul(x[0],y[2]),mul(x[1],y[1])),mul(x[2],y[0]))];
const by=(x,y)=>x.map(v=>mul(v,y));
const fraction=(x,n)=>scale(x,invInt(n));
const cfrac=(a,b)=>constant(fraction(base(a),b));
function exponential(x,i) { return [x,scale(x,i),fraction(scale(x,i*i),2)]; }
function markedColumns(lambda,e) {
  const lp=exponential(pow(lambda,3),3), lm=exponential(pow(lambda,-3),-3);
  const vj=ja(lp,lm), v=vj[0],w=sub(lm[0],lp[0]);
  const u=jc(ja(vj,constant(base(2))),invInt(27));
  const a=js(jc(u,2),cfrac(1,3)), b=ja(js(jm(u,u),jc(u,2*invInt(3))),cfrac(2,27));
  const marks=[];
  for(let i=0;i<3;i++) {
    const l=mul(pow(omega,-i),lambda);
    const s=jc(js(ja(exponential(l,1),exponential(inv(l),-1)),constant(one)),invInt(3));
    const ss=jm(s,ja(s,constant(one)));
    marks.push([ja(cfrac(1,3),jc(ss,2)),jc(jm(ss,ja(constant(base(2)),jc(s,3))),-1),pow(omega,-i)]);
  }
  let coeff=[jzero,constant(one)];
  const ns=[p,2*p-1,3*p-2], result=[];
  for(let k=0;k<=(ns[2]-3)/2;k++) {
    const n=2*k+3;
    if(ns.includes(n)) {
      let h=jzero;
      for(const [x,y,weight] of marks) {
        let z=jzero;
        for(let i=coeff.length-1;i>0;i--) z=ja(jm(z,x),jc(coeff[i],i));
        h=ja(h,by(jc(jm(y,z),2),weight));
      }
      h=jc(h,4*invInt(3));
      const [z,dz]=h,ddz=scale(h[2],2),a0=sub(v,e);
      if(n===ns[0]) result.push(z);
      if(n===ns[1]) result.push(add(scale(mul(a0,z),n),mul(w,dz)));
      if(n===ns[2]) {
        const kv=add(sub(mul(e,e),scale(mul(v,e),2)),base(4));
        const c0=scale(sub(sub(scale(mul(a0,a0),n+2),scale(mul(w,w),3)),kv),n);
        const c1=mul(w,sub(scale(a0,2*n+2),scale(v,3)));
        result.push(add(add(mul(c0,z),mul(c1,dz)),mul(mul(w,w),ddz)));
      }
    }
    if(n===ns[2]) break;
    const next=Array.from({length:coeff.length+1},()=>jzero);
    for(let i=1;i<coeff.length;i++) {
      const z=coeff[i];
      next[i+1]=ja(next[i+1],jc(z,2*i*(2*i+1)));
      next[i-1]=ja(next[i-1],jc(jm(a,z),2*i*(2*i-1)));
      if(i>=2) next[i-2]=ja(next[i-2],jc(jm(b,z),4*i*(i-1)));
    }
    coeff=next;
  }
  return result;
}
function binom(n,k) { let h=1n; for(let i=1;i<=k;i++) h=h*BigInt(n-i+1)/BigInt(i);return h; }
function main() {
  const half=(p-1)/2, kappa=Number(6n*BigInt(half)*binom(half-1,(p-2)/3)%BigInt(modulus));
  const den=invInt(9*37), factor=[mod(2*kappa*kappa),mod(-4*mod(kappa*den)),mod(den*den)];
  const d=root(base(37),6,z=>pow(z,2)[1]%p===0),zeta=scale(pow(omega,2),-1);
  const values=[];
  for(let j=0;j<6;j++) {
    const a=mul(d,pow(zeta,j));
    const tau=fraction(evalPoly([39503642,40124095,-2149885,427720,-7000585,541585],a),41430528);
    const M=evalPoly([7,9,4,0,1],a);
    const E=fraction(evalPoly([36556592,3107771,-262813,3842528,385343,284477],a),39135393);
    const l=root(tau,6),e=mul(E,pow(l,3)),m=mul(M,inv(l));
    const x=markedColumns(l,e), y=markedColumns(scale(l,-1),scale(e,-1));
    let t=zero;
    for(let i=0;i<3;i++) t=add(t,scale(mul(pow(m,(i+1)*p+i),fraction(sub(x[i],y[i]),2)),factor[i]));
    if(t.some(c=>c%(p*p))) throw Error("native p^2 integrality");
    values.push(t.map(c=>c/(p*p)));
  }
  const coords=[];
  for(let i=0;i<6;i++) {
    let t=zero;for(let j=0;j<6;j++) t=add(t,mul(pow(zeta,-i*j),values[j]));
    t=mul(fraction(t,6),pow(d,-i));
    if(t[1]%p) throw Error("descent");
    coords.push(t[0]%p);
  }
  let r=0;while(mod(r**3-37,p)) r++;
  const frob=Array(6).fill(0);
  for(let i=0;i<6;i++) {
    const v=Number((BigInt(-r)*BigInt(invInt(37,p)))**BigInt(i)*37n**BigInt(Math.floor(5*i/6))%BigInt(p));
    frob[5*i%6]=mod(v*coords[i],p);
  }
  return {p,kappa,d:d.map(c=>c%p),coordinates:coords,frobenius:frob};
}
const result=main();
const exact=JSON.stringify(result);
if(exact!==JSON.stringify({p:227,kappa:856650,d:[31,62],coordinates:[78,193,32,101,167,35],frobenius:[78,11,6,126,134,222]})) throw Error("marked coefficient vector changed");
for(let j=0;j<6;j++) {
  const d=mul(result.d,pow(scale(pow(omega,2),-1),j));
  const v=pow(evalPoly(result.coordinates,d),p);
  const w=evalPoly(result.frobenius,d);
  if(sub(v,w).some(a=>a%p)) throw Error("evaluation of full arithmetic Frobenius");
}
if(mod(7**3,p)===1) throw Error("unwanted cubic rotation");
console.log(exact);
console.log("FULL NATIVE 227 FROBENIUS CERTIFIED");
