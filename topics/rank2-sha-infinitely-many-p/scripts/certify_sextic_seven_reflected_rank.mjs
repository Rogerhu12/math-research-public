// Exact interval check for y^2=x^3-28*17^5 at level 714^2.
const unit = 10n ** 12n, limit = 6000;
function floorRatio(a, b) {
  if (b <= 0n) throw Error("Denominator must be positive");
  return a >= 0n ? a / b : -((-a + b - 1n) / b);
}
const ceilRatio = (a, b) => -floorRatio(-a, b);
function rational(a, b = 1) {
  return [floorRatio(BigInt(a) * unit, BigInt(b)), ceilRatio(BigInt(a) * unit, BigInt(b))];
}
const zero = rational(0), one = rational(1);
const add = (a, b) => [a[0] + b[0], a[1] + b[1]];
const negate = a => [-a[1], -a[0]];
const subtract = (a, b) => add(a, negate(b));
function multiply(a, b) {
  const products = [a[0]*b[0], a[0]*b[1], a[1]*b[0], a[1]*b[1]];
  const lo = products.reduce((x, y) => x < y ? x : y);
  const hi = products.reduce((x, y) => x > y ? x : y);
  return [floorRatio(lo, unit), ceilRatio(hi, unit)];
}
function divide(a, b) {
  if (b[0] <= 0n) throw Error("Division by a nonpositive interval");
  return multiply(a, [floorRatio(unit*unit, b[1]), ceilRatio(unit*unit, b[0])]);
}
function scale(a, n) {
  return n < 0 ? negate(scale(a, -n)) : [a[0] * BigInt(n), a[1] * BigInt(n)];
}
function divideInt(a, n) {
  return [floorRatio(a[0], BigInt(n)), ceilRatio(a[1], BigInt(n))];
}
const pi = [3141592653589n, 3141592653590n];
function expNegative(x) {
  let sum = zero, term = one;
  for (let k = 0; k <= 14; k++) {
    sum = add(sum, k % 2 === 0 ? term : negate(term));
    term = divideInt(multiply(term, x), k + 1);
  }
  // 0 <= x < 1 and 1/15! < 10^-12.
  return [sum[0] - 1n, sum[1] + 1n];
}
function powers(x, max) {
  const result = [one];
  while (result.length <= max) result.push(multiply(result.at(-1), x));
  return result;
}



const curveCoefficient = -28 * 17**5;
const bad = new Set([2, 3, 7, 17]);
const a = Array(limit + 1).fill(0), spf = Array(limit + 1).fill(0);
for (let i = 2; i <= limit; i++) {
  if (spf[i]) continue;
  for (let n = i; n <= limit; n += i) if (!spf[n]) spf[n] = i;
}
a[1] = 1;
for (let n = 2; n <= limit; n++) {
  const p = spf[n];
  if (n !== p) {
    const m = n / p;
    a[n] = a[p] * a[m] - (m % p === 0 && !bad.has(p) ? p * a[m/p] : 0);
    continue;
  }
  if (bad.has(p) || p % 3 === 2) continue;
  const legendre = Array(p).fill(-1);
  legendre[0] = 0;
  for (let i = 1; 2*i <= p; i++) legendre[(i*i) % p] = 1;
  const b = ((curveCoefficient % p) + p) % p;
  for (let x = 0; x < p; x++) a[p] -= legendre[((x*x % p)*x+b) % p];
}

const mod=(x,m)=>(x%m+m)%m;
const cmMul=([x,y],[v,w])=>[x*v-y*w,x*w+y*v-y*w];
const cmConj=([x,y])=>[x-y,-y];
const cmNorm=([x,y])=>x*x-x*y+y*y;
const roots6=[[1,0],[1,1],[0,1],[-1,0],[-1,-1],[0,-1]];
function cmPow17(x,e){
  let y=[1,0];for(let k=0;k<e;k++)y=cmMul(y,x).map(t=>mod(t,17));return y;
}
const residue7=([x,y])=>mod(x+2*y,7);
const a7=Array(limit+1).fill(0);
for(let x=1;3*x*x<=4*limit;x++){
 for(let y=0;y<x;y++){
 const gen=[x,y], n=cmNorm(gen);if(n>limit||n%2===0||n%3===0||n%7===0||n%17===0)continue;
 const s3=(x+y)%3===1?1:-1;
 const d2=roots6[y%2===0?0:x%2===0?2:4];
 const v17=cmPow17(gen,48);
 const h17=roots6.find(([u,v])=>mod(u,17)===v17[0]&&mod(v,17)===v17[1]);
 const h7=roots6.find(u=>mod(residue7(u)*residue7(gen)-residue7(cmConj(gen)),7)===0);
 const [v,w]=cmMul(cmMul(cmMul(gen,d2),h17),h7);
 a7[n]+=s3*(v-w/2);
 }
}
for(let n=1;n<=limit;n++)if(a7[n]!==a[n])throw Error('Hecke coefficient '+n+' '+a7[n]+' != '+a[n]);

function generateRayGroup() {
 const powerIndex=(p,generator)=>{let map=new Map(),t=1;for(let k=0;!map.has(t);k++){map.set(t,k);t=t*generator%p;}return map;};
 const at7=powerIndex(7,3);let at17,primitive;
 for(let x=1;x<17&&!at17;x++)for(let y=1;y<17&&!at17;y++){
  const v=[x,y],map=new Map();let t=[1,0];
  for(let k=0;!map.has(t.join(','));k++){map.set(t.join(','),k);t=cmMul(t,v).map(i=>mod(i,17));}
  if(map.size===288){at17=map;primitive=v;}
 }
 const orders=[2,3,6,6,288],addV=(v,w)=>v.map((a,k)=>(a+w[k])%orders[k]);
 const encode=v=>v.reduce((z,x,k)=>z*orders[k]+x,0);
 function tag([x,y]){
  const t=[x,y];return [mod(x+y,3)===1?0:1,mod(y,2)===0?0:mod(x,2)===0?1:2,at7.get(residue7(t)),at7.get(residue7(cmConj(t))),at17.get([mod(x,17),mod(y,17)].join(','))];
 }
 let subgroup=new Map([[0,[0,0,0,0,0]]]);const generators=[];
 function include(a,b,label){const g=tag([a,b]);if(subgroup.has(encode(g)))return;
 const old=[...subgroup.values()];let v=g;while(!subgroup.has(encode(v))){for(const u of old){const w=addV(u,v);subgroup.set(encode(w),w);}v=addV(v,g);}generators.push([label,a,b,subgroup.size]);}
 include(1,1,"unit");for(let max=1;max<70&&subgroup.size<62208;max++)for(let y=0;y<max;y++){
 const n=cmNorm([max,y]);if(spf[n]===n&&n>3&&n!==7&&n!==17)include(max,y,n);
 }
 if(subgroup.size!==62208)throw Error("ray not generated "+subgroup.size);return [primitive,generators];
}
const rate=divideInt(scale(pi,2),714);
const qPower=powers(expNegative(rate),1000);
const slow=powers(expNegative(divideInt(rate,2)),limit), fast=powers(expNegative(scale(rate,2)),limit);
const step=rational(1,128), end=12*128, decay=powers(expNegative(step),end);
let small=zero,large=zero,central=zero;
for(let n=1;n<=limit;n++){
  if(!a[n])continue;
  small=add(small,scale(slow[n],a[n]));large=add(large,scale(fast[n],a[n]));
  if(n>1000)continue;
  const x=scale(rate,n);let interior=zero;
  for(let i=1;i<end;i++)interior=add(interior,divide(decay[i],add(x,rational(i,128))));
  const left=multiply(step,add(interior,divide(one,x)));
  const right=multiply(step,add(interior,divide(decay[end],add(x,rational(12)))));
  const tail=divide(decay[end],add(x,rational(12)));
  const e1=multiply(qPower[n],[right[0],add(left,tail)[1]]);
  central=add(central,divideInt(scale(e1,2*a[n]),n));
}
const R=10000n,q=9957n,l=BigInt(limit);
if(expNegative(divideInt(rate,2))[1]>=rational(q,R)[0])throw Error("slow majorant");
if(2000n*q**(l+1n)*((l+1n)*(R-q)+q)>=R**l*(R-q)**2n)throw Error("Fricke tail");
const v=9913n;
if(expNegative(rate)[1]>=rational(v,R)[0])throw Error("fast majorant");
if(40n*v**1001n>=R**1000n*(R-v))throw Error("E1 tail");
const enlarge=(interval,amount)=>[interval[0]-amount,interval[1]+amount];
const answer=[enlarge(small,unit/1000n),enlarge(large,unit/1000n),enlarge(central,unit/10n)]
  .map(([lo,hi])=>[Number(floorRatio(100n*lo,unit)),Number(ceilRatio(100n*hi,unit))]);
if(answer[0][1]>=0||answer[1][0]<=0||answer[2][0]<=0)throw Error("rank certificate");

for (const a of [[4,1],[4,3],[5,2],[6,1]]) {
  const traces = roots6.map(u => { const [x,y] = cmMul(u,a); return 2*x-y; });
  if (new Set(traces).size !== 6) throw Error('Ambiguous generator trace');
}
const ray = generateRayGroup();
console.log(JSON.stringify({primitiveModulo17:ray[0],rayGenerators:ray[1],endpointsInHundredths:answer}));
