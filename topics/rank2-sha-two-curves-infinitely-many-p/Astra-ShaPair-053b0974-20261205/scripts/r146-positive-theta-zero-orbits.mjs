import { readFileSync } from 'node:fs';
import { fileURLToPath } from 'node:url';
import assert from 'node:assert/strict';

const fallback = fileURLToPath(new URL('../results/R43-supplement-fixed-polynomial-sources-and-the-complete-common-divisor.md', import.meta.url));
const source = readFileSync(process.argv[2] || fallback, 'utf8');
const old = d => {
  const match = source.match(new RegExp('^A' + d + '=\\[([^\\]]+)\\]$', 'm'));
  assert(match);
  return match[1].split(',').map(t => BigInt(t.trim()));
};
const trim = a => { while (a.length && a[a.length-1] === 0) a.pop(); return a; };
function divideByMonic(input, divisor) {
  assert.equal(divisor.at(-1), 1n);
  const a = [...input], q = Array(a.length - divisor.length + 1).fill(0n);
  for (let k=q.length-1; k>=0; --k) {
    const c=a[k+divisor.length-1];
    q[k]=c;
    for (let j=0;j<divisor.length;++j) a[k+j]-=c*divisor[j];
  }
  assert(a.every(x => x === 0n));
  return q;
}
function sourceBlock(d) {
  let a=old(d);
  const normalizer=d===137 ? -16n : -64n;
  assert(a.every(x=>x%normalizer===0n));
  a=a.map(x=>x/normalizer);
  for(const b of [[0n,1n],[5n,-2n,1n]]) a=divideByMonic(a,b);
  if(d===219) for(const b of [[1n,1n],[-3n,6n,1n]]) a=divideByMonic(a,b);
  assert.equal(a.at(-1),2n);
  return a;
}
function finiteArithmetic(p) {
  const m=a=>(a%p+p)%p;
  function pow(a,n) {let r=1;for(;n;n=Math.floor(n/2),a=m(a*a)) if(n%2)r=m(r*a);return r;}
  function rem(a,g) {
    const r=trim([...a]), inv=pow(g.at(-1),p-2);
    while(r.length>=g.length) {
      const i=r.length-g.length, c=m(r.at(-1)*inv);
      for(let j=0;j<g.length;++j)r[i+j]=m(r[i+j]-c*g[j]);
      trim(r);
    }
    return r;
  }
  function gcd(a,b) {while(b.length) [a,b]=[b,rem(a,b)];return a;}
  function mul(a,b,f) {
    const c=Array(Math.max(0,a.length+b.length-1)).fill(0);
    for(let i=0;i<a.length;++i)for(let j=0;j<b.length;++j)c[i+j]=m(c[i+j]+a[i]*b[j]);
    return rem(c,f);
  }
  function ppow(a,n,f) {let r=[1];for(;n;n=Math.floor(n/2),a=mul(a,a,f))if(n%2)r=mul(r,a,f);return r;}
  const evalAt=(f,t)=>f.reduceRight((r,c)=>m(r*t+c),0);
  return {m,pow,gcd,ppow,evalAt};
}
function check(d,p,expected,expectedPhases=[]) {
  assert(p>=2 && !Array.from({length:Math.max(0,Math.floor(Math.sqrt(p))-1)},(_,i)=>i+2).some(q=>p%q===0));
  const {m,pow,gcd,ppow,evalAt}=finiteArithmetic(p);
  const f=sourceBlock(d).map(x=>Number((x%BigInt(p)+BigInt(p))%BigInt(p)));
  const n=f.length-1, df=trim(f.slice(1).map((c,i)=>m((i+1)*c)));
  assert.equal(gcd(f,df).length,1);
  let xp=[0,1];
  const counts=Array(n+1).fill(0), degrees=[];
  for(let k=1;k<=n;++k) {
    xp=ppow(xp,p,f);
    const h=[...xp];h[1]=m((h[1]||0)-1);
    let exact=gcd(f,trim(h)).length-1;
    for(let j=1;j<k;++j) if(k%j===0)exact-=j*counts[j];
    assert(exact>=0 && exact%k===0);
    counts[k]=exact/k;
    for(let j=0;j<counts[k];++j)degrees.push(k);
  }
  assert.deepEqual(degrees,expected);
  const phases=[];
  if(expectedPhases.length) {
    const g=(a,b)=>b?g(b,a%b):a;
    const L=degrees.reduce((l,k)=>l/g(l,k)*k,1);
    for(let t=0;t<p;++t) if(evalAt(f,t)===0) {
      assert(t!==0 && t!==1);
      const c=m((1-t)**2*pow(t,p-2));
      phases.push([t,pow(c,(p-1)*L/4)]);
    }
    assert.deepEqual(phases,expectedPhases);
  }
  console.log(d,p,degrees.join(','),JSON.stringify(phases));
}
check(137,229,[31]);
check(137,193,[2,29]);
check(137,61,[1,1,1,2,2,3,6,15],[[9,1],[30,60],[31,60]]);
check(219,5,[48]);
check(219,197,[5,6,6,31]);
check(219,337,[1,2,45]);
check(219,149,[1,1,2,3,6,35],[[91,148],[145,1]]);
for(const d of [137,219]) {
 const g=sourceBlock(d);
 const values=[g[0],g.reduce((a,b)=>a+b,0n),g.at(-1)];
 const n=g.length-1;
 assert.deepEqual(values,d===137?[-17n,2n**30n,2n]:[-1n,-(2n**47n),2n]);
 const numerator=4n**BigInt(4*n)*values[1]**2n, denominator=values[2]*values[0];
 if(d===137) assert.equal(17n*numerator,-(2n**307n)*denominator);
 else assert.equal(numerator,-(2n**477n)*denominator);
 console.log(d,'g(0), g(1), leading',values.map(String).join(','));
}
