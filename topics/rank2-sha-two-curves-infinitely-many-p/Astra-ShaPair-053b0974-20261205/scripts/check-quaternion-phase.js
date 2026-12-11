"use strict";
function lemniscaticJets(p) {
  if (!Number.isSafeInteger(p) || p < 5 || p > 2 ** 25 || p % 4 !== 1)
    throw Error("expected split prime p at most 2^25");
  for (let j=2; j*j<=p; j++) if (p%j===0) throw Error("composite modulus");
  const n=(p-1)/4, red=a=>((a%p)+p)%p, mul=(a,b)=>(a*b)%p;
  const inv=Array(p).fill(0); inv[1]=1;
  for (let j=2;j<p;j++) inv[j]=red(-mul(Math.floor(p/j),inv[p%j]));
  const zero=()=>Array(n+1).fill(0);
  function product(a,b) {
    const c=zero();
    for (let i=0;i<=n;i++) if(a[i]) for(let j=0;i+j<=n;j++)
      c[i+j]=red(c[i+j]+mul(a[i],b[j]));
    return c;
  }
  const u=zero(), b=zero(), logE=zero(); u[0]=b[0]=1;
  for(let j=1;j<n;j++) {
    let cube=0;
    for(let a=0;a<j;a++) cube=red(cube+mul(u[a],b[j-1-a]));
    u[j]=mul(red(-2*cube),mul(inv[4*j],inv[4*j+1]));
    for(let a=0;a<=j;a++) b[j]=red(b[j]+mul(u[a],u[j-a]));
  }
  const w4=[0,...product(b,b).slice(0,n)];
  for(let j=1;j<=n;j++) logE[j]=mul(b[j-1],mul(inv[4*j],inv[4*j-1]));
  function theta(d,coeffs) {
    if(!Number.isSafeInteger(d)||d<0||coeffs.length>d+1)
      throw Error("expected d >= degree of P; list coefficients low to high");
    const df=Number((4n*BigInt(d))%BigInt(p)), e=zero(); e[0]=1;
    for(let j=1;j<=n;j++) {
      let sum=0;
      for(let a=1;a<=j;a++) sum=red(sum+mul(mul(a,logE[a]),e[j-a]));
      e[j]=mul(mul(df,inv[j]),sum);
    }
    let h=zero();
    for(let j=0;j<=d;j++) {
      h=product(h,w4);
      h[0]=red(Number(BigInt(coeffs[j]??0)%BigInt(p)));
    }
    return product(e,h);
  }
  function row(s,v,trace,scale) {
    const f=s.map((_,j)=>mul(red(scale),mul(s[n-j],v[j])));
    f[0]=red(f[0]+mul(red(scale),mul(red(trace),mul(s[0],v[0]))));
    return f;
  }
  function trim(a) {while(a.length&&a[a.length-1]===0)a.pop();return a;}
  function gcd(a,b) {
    a=trim(a.slice());b=trim(b.slice());
    while(b.length) {
      while(a.length>=b.length) {
        const shift=a.length-b.length,t=mul(a[a.length-1],inv[b[b.length-1]]);
        for(let j=0;j<b.length;j++) a[j+shift]=red(a[j+shift]-mul(t,b[j]));
        trim(a);
      }
      [a,b]=[b,a];
    }
    const c=inv[a[a.length-1]];return a.map(x=>mul(x,c));
  }
  function color(f,c) {
    const mu=zero(),g=f.slice();mu[0]=p-1;mu[n]=1;g[0]=red(g[0]-c);
    const a=gcd(mu,g);return {size:4*(a.length-1),product:a[0]};
  }
  return {n,red,mul,theta,row,color};
}
function selfCheck(p) {
  const A=lemniscaticJets(p);
  const sq=new Set(Array.from({length:p},(_,x)=>A.mul(x,x)));
  const leg=a=>a===0?0:(sq.has(a)?1:-1);
  let trace=0;
  for(let x=0;x<p;x++) trace-=leg(A.red(A.mul(A.mul(x,x),x)-x));
  const s=A.theta(1,[1,1]), h=A.theta(3,[1,-5,-5,1]);
  if(s[A.n]!==A.red(1-trace)||h[A.n]!==A.red(leg(3)-trace))
    throw Error("jet vs. point count failed at "+p);
  const f=A.row(s,h,trace,1), book=new Map();
  for(let t=1;t<p;t++) {
    const u=A.mul(A.mul(t,t),A.mul(t,t));let c=0;
    for(let j=A.n;j>=0;j--) c=A.red(A.mul(c,u)+f[j]);
    const x=book.get(c)||{size:0,product:1};
    x.size++;x.product=A.mul(x.product,t);book.set(c,x);
  }
  for(const [c,x] of book) {
    const y=A.color(f,c);
    if(x.size!==y.size||x.product!==y.product)throw Error("color gcd at "+p);
  }
  return [p,trace,s[A.n],h[A.n],book.size];
}

function phaseCheck(p) {
  const J=lemniscaticJets(p),sq=new Set();
  for(let t=0;t<p;t++)sq.add(J.mul(t,t));
  const chi=t=>t===0?0:(sq.has(t)?1:-1);
  let trace=0;
  for(let t=0;t<p;t++)trace-=chi(J.red(t*t*t-t));
  const A=trace/2,B=Math.sqrt(p-A*A);
  if(!Number.isInteger(A)||!Number.isInteger(B)||B%2)throw Error("Frobenius");
  const pow=(x,n)=>{let z=1;while(n){if(n%2)z=J.mul(z,x);x=J.mul(x,x);n=Math.floor(n/2)}return z};
  const I=J.mul(J.red(-A),pow(B,p-2));
  if(J.mul(I,I)!==p-1)throw Error("Gaussian embedding");
  const s=J.theta(1,[1,1]),f=J.row(s,s,trace,1),seen=new Set();
  const h=Math.floor(Math.sqrt(p)), output=[];
  for(let a=-h;a<=h;a++)if(((a%4)+4)%4===1)
  for(let b=-h;b<=h;b++)if(b%2===0)
  for(let c=-h;c<=h;c++)if(c%2===0) {
    const d0=Math.sqrt(p-a*a-b*b-c*c);
    if(!Number.isInteger(d0)||d0%2)continue;
    for(const d of d0===0?[0]:[d0,-d0]) {
      const u=J.red(a+I*b),ub=J.red(a-I*b),v=J.red(c+I*d);
      let t=v?J.mul(ub,pow(v,p-2)):(u?0:null),actual=1;
      const key=t===null?"infinity":String(t);
      if(seen.has(key))throw Error("repeated line at "+p);
      seen.add(key);
      if(t!==null) {
        const x=pow(t,4);actual=0;
        for(let k=f.length-1;k>=0;k--)actual=J.red(J.mul(actual,x)+f[k]);
      }
      const exponent=(c*c+d*d)/4,expected=exponent%2?p-1:1;
      const alternative=((b-B)/2)%2?p-1:1;
      if(actual!==expected||expected!==alternative)
        throw Error("phase at "+p+" "+[a,b,c,d,t,actual,expected]);
    }
  }
  if(seen.size!==p+1)throw Error("line count at "+p);
  return [p,trace,seen.size];
}
const primes=[5,13,17,29,37,41,53,61,73,89,97,101,109,113,137,
  157,173,181,193,197,229,233,241,257,269,277,281,293,313];
console.log(JSON.stringify(primes.map(phaseCheck)));
