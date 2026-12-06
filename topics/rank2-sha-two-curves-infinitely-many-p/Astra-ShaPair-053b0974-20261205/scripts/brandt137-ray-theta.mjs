// node scripts/brandt137-ray-theta.mjs [Q ...]
// BRANDT137_SOURCE may name the certificate in a separate checkout.
import { readFileSync } from "node:fs";
import assert from "node:assert/strict";

const equal=(x,y,label)=>assert.equal(x===0?0:x,y===0?0:y,label);
const path = process.env.BRANDT137_SOURCE || new URL("./brandt137-certificate.mjs", import.meta.url);
const original = readFileSync(path, "utf8");
const cut = original.indexOf("const requested=");
assert.ok(cut > 0);
const api = Function("console", original.slice(0,cut) + "\nreturn {residue,power,legendre,conjugate,canonicalDyadic,dyadicIndex,dyadicIdentity,action,evaluateState,pairsByNorm,evaluatePrime};")({log(){}});
const {residue:mod,power,legendre,conjugate,canonicalDyadic,dyadicIndex,dyadicIdentity,action,evaluateState,pairsByNorm,evaluatePrime}=api;
const table17 = [-2,-3,-1,0,1,2,0,-1,4,2,1,2,0,-3,0,-1,-1];
const imaginary17 = [0,2,-4,0,0,-2,-2,0,0,0,0,2,2,0,4,0,-2];
const log = new Array(137);
let entry=1;
for(let k=0;k<136;k++){equal(log[entry],undefined);log[entry]=k;entry=3*entry%137;}
equal(entry,1);
const sourceValue = (d,x,component=0) => evaluateState(138*d+x)[component];
const dyadic = new Map();
const chi8=x=>x%2===0?0:[1,7].includes(mod(x,8))?1:-1;
const mod137=([a,b])=>mod(a-37*b,137);
for(let a=0;a<4;a++) for(let b=0;b<4;b++) for(let c=0;c<4;c++) for(let d=0;d<4;d++){
  const m=a*a+b*b,n=c*c+d*d;
  if((m+n)%8!==1) continue;
  const state=dyadicIndex.get(canonicalDyadic(conjugate([2*a,2*b,2*c,2*d])));
  const key=[m%8,n%8].join(",");
  if(dyadic.has(key)) equal(dyadic.get(key),state);
  dyadic.set(key,state);
  const sign=chi8(m%2?m:n);
  for(let r=0;r<=137;r++) for(let component=0;component<2;component++)
    equal(sourceValue(state,r,component),sign*sourceValue(0,r,component));
}
equal(dyadic.size,4);
for(const [component,v] of [table17,imaginary17].entries()){
  equal(sourceValue(0,0,component),0);equal(sourceValue(0,137,component),0);
  for(let r=1;r<137;r++){
    const j=log[r],actual=sourceValue(0,r,component);
    equal(2*actual,v[j%17]+legendre(r)*v[mod(-j,17)]);
    equal(actual,legendre(r)*sourceValue(0,power(r,135,137),component));
  }
  equal(v.reduce((s,a)=>s+a,0),0);
}

// All vectors sum to zero. The entries at k=0,1 give the coordinates of a
// possible image. Clear the denominator two in the second coordinate.
const stabilizers=[];
for(let u=1;u<17;u++){
  const invariant=[table17,imaginary17].every(v=>{
    const first=-v[0]/2,secondTwice=v[u]+3*first;
    return v.every((_,k)=>2*v[u*k%17]===2*first*table17[k]+secondTwice*imaginary17[k]);
  });
  if(invariant)stabilizers.push(u);
}
assert.deepEqual(stabilizers,[1]);

// Every theta coefficient is calculated in Z[C_17] before imposing Phi_17.
const sturm=2208, byNorm=pairsByNorm(sturm);
const idealClasses=byNorm.map(reps=>{
  const mult=new Map();
  for(const pair of reps){const x=mod137(pair);if(!x)continue;const k=log[x]%34;mult.set(k,(mult.get(k)||0)+1);}
  return [...mult].map(([k,count])=>{equal(count%4,0);return[k,count/4];});
});
const thetaCoeff=n=>{
  const pol=Array(17).fill(0);
  for(let j=1;4*j<n;j++){
    const k=n-4*j, ch=chi8(k);
    if(!ch)continue;
    for(const [a,ca] of idealClasses[k]) for(const [b,cb] of idealClasses[j]){
      const ev=(b+log[2])%34;
      pol[mod(ev-a,17)] += ch*ca*cb*(a%2?-1:1);
      pol[mod(a-ev,17)] += ch*ca*cb*(ev%2?-1:1);
    }
  }
  return pol;
};
const rankPrime=65537, pivots=[], independent=[];
for(let n=1;n<=sturm;n++){
  const pol=thetaCoeff(n);
  for(const v of [table17,imaginary17])equal(pol.reduce((s,c,k)=>s+c*v[k],0),0,"Sturm "+n);
  let row=Array.from({length:16},(_,k)=>mod(pol[k]-pol[16],rankPrime));
  for(let j=0;j<16;j++) if(row[j]){
    if(!pivots[j]){
      const inv=power(row[j],rankPrime-2,rankPrime);
      pivots[j]=row.map(x=>mod(x*inv,rankPrime));independent.push(n);break;
    }
    const factor=row[j];row=row.map((x,k)=>mod(x-factor*pivots[j][k],rankPrime));
  }
}
assert.deepEqual(independent,[5,9,13,17,21,25,29,33,37,41,49,61,69,77]);
assert.deepEqual(thetaCoeff(5),Array.from({length:17},(_,i)=>i===7||i===10?1:0));
console.log(JSON.stringify({dyadic:Object.fromEntries(dyadic),oddLogGenerator:3,table17,imaginary17,independent,stabilizers,sturm,lastVerified:sturm,firstNonzeroUntraced:5}));

function gaussianValuation([a,b],[u,v]){
  const l=u*u+v*v;let w=0;
  while((a*u+b*v)%l===0 && (b*u-a*v)%l===0) {
    [a,b]=[(a*u+b*v)/l,(b*u-a*v)/l];w++;
  }
  return w;
}
function splitFactors(Q){
  const factors=[];
  for(let l=5;l<Q;l+=4){
    let prime=true;for(let t=3;t*t<=l;t+=2)if(l%t===0){prime=false;break;}
    if(!prime)continue;
    for(let v=2;v*v<l;v+=2){let u=Math.sqrt(l-v*v);if(!Number.isInteger(u))continue;
      if(mod(u+v,4)!==1)u=-u;factors.push([u,v]);break;}
  }
  return factors;
}
function witness(Q,component){
  const tableValue=[table17,imaginary17][component];
  if(Q===137 || Q%8!==1 || Q>50000) throw Error("expected a good prime 1 mod 8 below 50000");
  for(let n=2;n*n<=Q;n++)assert.notEqual(Q%n,0);
  const tab=pairsByNorm(Q), native=evaluatePrime(Q,tab), factors=splitFactors(Q);
  let i=1;while(i*i%Q!==Q-1)i++;
  let directProduct=1;const eight=Array(factors.length).fill(0),thirtyTwo=Array(factors.length).fill(0);
  const ray=new Map(),physical=new Map(),seenLines=new Set();
  const exactQuarticClass=x=>Math.min(x,Q-x,x*i%Q,Q-(x*i%Q));
  const records=new Map();
  for(let n=1;n<Q;n++) for(const point of tab[n]){
    const a=mod137(point),[r,s]=point;
    const z=mod(r+i*s,Q),zb=mod(r-i*s,Q);
    assert.ok(z&&zb);
    const nzFactors=[];
    // Only primes dividing the integer norm can contribute.
    for(let j=0;j<factors.length;j++){const [u,v]=factors[j];if(n%(u*u+v*v)!==0)continue;
      const e=gaussianValuation(point,[u,v])-gaussianValuation(point,[u,-v]); if(e)nzFactors.push([j,e]);}
    records.set(point,{a,z,zb,ratio:z*power(zb,Q-2,Q)%Q,nzFactors});
  }
  for(let n=1;n<Q;n++) for(const A of tab[n]) for(const B of tab[Q-n]){
    const a=records.get(A),b=records.get(B),h=[...A,...B].map(x=>2*x);
    const [k,e]=action(conjugate(h),dyadicIdentity,0);const w=e*evaluateState(k)[component];
    const odd=n%2?n:Q-n, sym=chi8(odd);
    const theta=a.a&&b.a?sym*legendre(a.a)*tableValue[mod(log[b.a]-log[a.a],17)]:0;
    const transpose=a.a&&b.a?sym*legendre(b.a)*tableValue[mod(log[a.a]-log[b.a],17)]:0;
    equal(2*w,theta+transpose);
    const y=a.ratio*b.ratio%Q,rayBin=exactQuarticClass(y);
    const x=mod(-i*a.z*power(b.zb,Q-2,Q),Q);equal(x*x%Q,y);
    ray.set(rayBin,(ray.get(rayBin)||0)+theta);
    if(!seenLines.has(x)){
      seenLines.add(x);
      physical.set(rayBin,(physical.get(rayBin)||0)+w);
      directProduct=directProduct*power(y,mod(w,Q-1),Q)%Q;
    }
    for(const {nzFactors} of [a,b]) for(const [j,e] of nzFactors){eight[j]+=w*e;thirtyTwo[j]+=theta*e;}
  }
  equal(seenLines.size,Q-1);
  for(const [y,w] of physical) equal(ray.get(y),8*w);
  let eulerProduct=1;const support=[];
  for(let j=0;j<factors.length;j++){
    equal(eight[j],thirtyTwo[j]);equal(eight[j]%32||0,0);
    const M=eight[j]/32;if(!M)continue;
    const [u,v]=factors[j];const unit=mod(u+i*v,Q)*power(mod(u-i*v,Q),Q-2,Q)%Q;
    eulerProduct=eulerProduct*power(unit,mod(4*M,Q-1),Q)%Q;support.push([u*u+v*v,M]);
  }
  equal(directProduct,eulerProduct);equal(eulerProduct,power(native.product[component],4,Q));
  return {Q,component,character:legendre(Q),B:native.product[component],B4:eulerProduct,nonzeroSplitValuations:support};
}
const inputs=process.argv.length>2?process.argv.slice(2).map(Number):[41,73,89,97,233,577,617];
for(const Q of inputs)for(const component of [0,1])console.log(JSON.stringify(witness(Q,component)));
