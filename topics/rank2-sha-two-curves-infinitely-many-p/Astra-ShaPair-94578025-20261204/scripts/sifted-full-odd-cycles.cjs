"use strict";

function mod(x, n) { return ((x % n) + n) % n; }
function gcd(a, b) { while (b) [a, b] = [b, a % b]; return a; }
function isPrime(n) {
  for (let i = 2; i * i <= n; i++) if (n % i === 0) return false;
  return n >= 2;
}
function power(a, exponent, modulus) {
  let v = 1;
  while (exponent > 0) {
    if (exponent % 2) v = v * a % modulus;
    a = a * a % modulus;
    exponent = Math.floor(exponent / 2);
  }
  return v;
}
function symbol(a, p) {
  const v = power(mod(a, p), (p - 1) / 2, p);
  return v === p - 1 ? -1 : v;
}
const level = 32, A = 30003, dimension = 48;
const inverse = new Int32Array(32);
for (let i = 1; i < 32; i += 2) {
  for (let j = 1; j < 32; j += 2) if (i * j % 32 === 1) inverse[i] = j;
}
function index(c, d) {
  c &= 31; d &= 31;
  return d % 2 ? (c * inverse[d]) % 32 : 32 + ((d * inverse[c]) % 32) / 2;
}
const relations = [];
for (let k = 0; k < dimension; k++) {
  const c = k < 32 ? k : 1, d = k < 32 ? 1 : 2 * (k - 32);
  const s = Array(dimension).fill(0), u = Array(dimension).fill(0);
  s[k]++; s[index(d, -c)]++;
  u[k]++; u[index(d, -c-d)]++; u[index(-c-d, c)]++;
  relations.push(s, u);
}
const pivots = [];
for (let col = 0; col < dimension; col++) {
  const r = pivots.length;
  let i = r;
  while (i < relations.length && Math.abs(relations[i][col]) !== 1) i++;
  if (i === relations.length) {
    if (relations.slice(r).some(a => a[col] !== 0)) throw Error("nonunit pivot");
    continue;
  }
  [relations[r], relations[i]] = [relations[i], relations[r]];
  const sign = relations[r][col];
  for (let j = col; j < dimension; j++) relations[r][j] *= sign;
  for (let i = 0; i < relations.length; i++) {
    if (i === r) continue;
    const c = relations[i][col];
    for (let j = col; j < dimension; j++) relations[i][j] -= c * relations[r][j];
  }
  pivots.push(col);
}
const free = Array.from({length:dimension}, (_,i)=>i).filter(i=>!pivots.includes(i));
if (free.join() !== "32,36,40,41,42,44,45,46,47") throw Error("Manin rank");
function reduce(vec, n) {
  vec = Array.from(vec, v=>mod(v,n));
  for (let i = 0; i < pivots.length; i++) {
    const t = vec[pivots[i]];
    for (let j = pivots[i]; j < dimension; j++) vec[j]=mod(vec[j]-t*relations[i][j],n);
  }
  return free.map(i=>vec[i]);
}

function logTable(q) {
  const n=(q-1)/2;
  for (let g=2; g<q; g++) {
    const logs=new Int32Array(q).fill(-1);
    let a=1, j=0;
    for (; j<n && logs[a]<0; j++) { logs[a]=logs[q-a]=j; a=a*g%q; }
    if (j===n) return {g,logs};
  }
  throw Error("no generator");
}
function periods(q, logs, oldLevel, colors) {
  const den=q*oldLevel, n=(q-1)/2;
  if (den*n*(3+Math.log(den)/Math.log(1.5)) >= Number.MAX_SAFE_INTEGER) throw Error("range");
  const eta=colors.map(d=>Int8Array.from({length:oldLevel},(_,i)=>{
    if (gcd(i,oldLevel)!==1) return 0;
    return d===137 ? symbol(i,137) : symbol(i,3)*symbol(i,73);
  }));
  const v=colors.map(()=>Array.from({length:2},()=>new Float64Array(dimension)));
  const edges=new Int8Array(80);
  for (let a=1; a<den; a++) {
    const j=logs[a%q], residue=a%oldLevel;
    if (j<0 || eta[0][residue]===0) continue;
    const w=(j*(j-1)/2)%n;
    let r=a,s=den,s1=0,s2=1,sgn=-1,count=0;
    while (s) {
      const k=Math.floor(r/s), ss=(k*s1+s2)&31;
      edges[count++]=index(ss,sgn*s1);
      const next=r-k*s; r=s; s=next; s2=s1; s1=ss; sgn=-sgn;
    }
    if (count>=edges.length) throw Error("edge budget");
    for (let c=0; c<colors.length; c++) {
      const e=eta[c][residue], w2=e*w, v0=v[c][0],v2=v[c][1];
      for (let i=0; i<count; i++) { v0[edges[i]]+=e; v2[edges[i]]+=w2; }
    }
  }
  return v.map(pair=>pair.map(vec=>reduce(vec,n)));
}
function reconstruct(q, logs, color, pair) {
  const n=(q-1)/2;
  const old=color===137 ? [[3,0],[73,-6]] : [[137,-22]];
  let [zero,two]=pair;
  for (const [l,trace] of old) {
    const eta=color===137 ? symbol(l,137) : symbol(l,3)*symbol(l,73);
    const k=logs[l%q], scale=trace-2*eta;
    two=two.map((a,i)=>mod(scale*a-eta*k*k*zero[i],n));
    zero=zero.map(a=>mod(scale*a,n));
  }
  return [zero,two];
}
function test(q, direct=false) {
  if (!isPrime(q)||q%8!==3||gcd(q,A)!==1) throw Error("bad q");
  const n=(q-1)/2, {g,logs}=logTable(q), colors=[137,219];
  let pair=colors.map(d=>reconstruct(q,logs,d,periods(q,logs,d,[d])[0]));
  if (direct) {
    const check=periods(q,logs,A,colors);
    if (JSON.stringify(pair)!==JSON.stringify(check)) throw Error("Euler check failed at "+q);
  }
  if (pair.some(([zero])=>zero.some(a=>a!==0))) throw Error("nonzero augmentation");
  const [plus,minus]=pair.map(a=>a[1]);
  const e=plus[3],o=minus[3];
  if (plus.join()!==[0,0,0,e,0,0,0,0,mod(-e,n)].join()||
      minus.join()!==[0,0,0,o,0,0,mod(-2*o,n),0,o].join()) throw Error("sign lines");
  const xy=[];
  for (let x=1;x*x<q-1;x+=2) {
    const y=Math.sqrt(q-1-x*x);
    if (y>=x&&Number.isInteger(y)&&gcd(x,y)===1) xy.push([x,y]);
  }
  if (!xy.length) throw Error("not a primitive norm");
  return {q,n,g,xy,plus:e,minus:o,order:n/gcd(n,gcd(e,o)),direct};
}

const qs=process.argv.slice(2);
if (qs.length) {
  for (const argument of qs) {
    const direct=argument.endsWith(":direct");
    const q=Number(argument.split(":")[0]);
    console.log(JSON.stringify(test(q,direct)));
  }
} else {
  for (const q of [59,131,251,443,9803]) console.log(JSON.stringify(test(q,q!==9803)));
}
