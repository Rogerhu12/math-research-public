// Miller comparison for the original signed 137 x 1 Brandt vector.
// Exact finite quaternion Brandt certificate for the 137 x 1 angular vector.
// node brandt137.mjs              checks the vector and the two calibrations
// node brandt137.mjs 89 97 233    also evaluates the indicated individual primes
// All arithmetic is exact integer arithmetic for prime inputs below 10^6.
const residue = (n, p) => ((n % p) + p) % p;

function power(base, exponent, p) {
  base = residue(base, p);
  let value = 1;
  while (exponent) {
    if (exponent % 2) value = value * base % p;
    base = base * base % p;
    exponent = Math.floor(exponent / 2);
  }
  return value;
}
function legendre(x) {
  const s = power(x, 68, 137);
  return s === 136 ? -1 : s;
}

// A quaternion is stored as twice its four coefficients in 1,i,j,ij.
function multiply([a,b,c,d], [e,f,g,h]) {
  return [(a*e-b*f-c*g-d*h)/2, (a*f+b*e+c*h-d*g)/2,
          (a*g-b*h+c*e+d*f)/2, (a*h+b*g-c*f+d*e)/2];
}
const conjugate = ([a,b,c,d]) => [a,-b,-c,-d];
const norm = x => x.reduce((s,v) => s+v*v, 0) / 4;

function normElements(n) {
  const limit = Math.floor(2*Math.sqrt(n));
  const elements = [];
  for (let a = -limit; a <= limit; ++a) {
    for (let b = -limit + residue(a+limit,2); b <= limit; b += 2) {
      for (let c = -limit + residue(a+limit,2); c <= limit; c += 2) {
        const d = Math.sqrt(4*n-a*a-b*b-c*c);
        if (!Number.isInteger(d) || (d-a)%2) continue;
        elements.push([a,b,c,d]);
        if (d) elements.push([a,b,c,-d]);
      }
    }
  }
  return elements;
}
const hurwitzUnits = normElements(1);
const gaussianUnitsMod4 = [];
for (let x = 0; x < 4; ++x)
  for (let y = 0; y < 4; ++y)
    if ((x+y)%2) gaussianUnitsMod4.push([2*x,2*y,0,0]);

function dyadicKey(x) {
  if (x.some(v => !Number.isInteger(v))) throw Error("invalid Hurwitz coordinates");
  let a = x.map(v => residue(v,8));
  if (a[0] >= 4) a = a.map(v => (v+4)%8);
  return a.reduce((s,v) => 8*s+v,0);
}
const canonicalDyadic = x => Math.min(...gaussianUnitsMod4.map(y => dyadicKey(multiply(x,y))));
const dyadicClasses = [];
for (let key = 0; key < 2048; ++key) {
  const a = [9,6,3,0].map(shift => (key >> shift)&7);
  if (a.every(v => (v-a[0])%2===0) && norm(a)%2 === 1 && canonicalDyadic(a) === key)
    dyadicClasses.push(a);
}
const dyadicIndex = new Map(dyadicClasses.map((a,i) => [dyadicKey(a),i]));
const dyadicIdentity = dyadicIndex.get(canonicalDyadic([2,0,0,0]));

// At 137, i maps to 37 on the FIRST diagonal. The old character eta is
// ramified on the second. The line index is y/x, with index 137 at infinity.
function oldLine([a,b,c,d], line) {
  const [A,B,C,D] = [a+37*b,c+37*d,-c+37*d,a-37*b].map(v => residue(69*v,137));
  const s = line === 137 ? B : residue(A+B*line,137);
  const t = line === 137 ? D : residue(C+D*line,137);
  return [s ? t*power(s,135,137)%137 : 137, legendre(s||t)];
}
const tau = [2,2,0,0];
function action(quaternion, dyadic, line, dyadicUniformizer = false) {
  const initial = dyadicClasses[dyadic];
  const newClass = dyadicUniformizer
    ? multiply(multiply(conjugate(tau),initial),tau).map(v => v/2)
    : multiply(quaternion,initial);
  const d = dyadicIndex.get(canonicalDyadic(newClass));
  const [r,sign] = oldLine(quaternion,line);
  return [138*d+r, sign];
}
const numberOfStates = 138*dyadicClasses.length;
const parent = Array.from({length:numberOfStates},(_,i) => i);
const signs = Array(numberOfStates).fill(1);
const impossible = Array(numberOfStates).fill(false);
function find(i) {
  if (parent[i] === i) return i;
  const previous = parent[i];
  parent[i] = find(previous);
  signs[i] *= signs[previous];
  return parent[i];
}
function link(i,j,sign) {
  const a = find(i), b = find(j), relative = sign*signs[i]*signs[j];
  if (a === b) {
    if (relative === -1) impossible[a] = true;
    return;
  }
  parent[a] = b;
  signs[a] = relative;
  impossible[b] ||= impossible[a];
}
for (let d = 0; d < dyadicClasses.length; ++d) {
  for (let r = 0; r < 138; ++r) {
    const state = 138*d+r;
    for (const unit of hurwitzUnits) link(state,...action(unit,d,r));
    link(state,...action(conjugate(tau),d,r,true));
  }
}
const roots = [];
for (let i = 0; i < numberOfStates; ++i)
  if (find(i) === i && !impossible[i]) roots.push(i);
const rootIndex = new Map(roots.map((r,i) => [r,i]));
const dimension = roots.length;

function neighbors(prime) {
  const seen = new Set(), representatives = [];
  for (const h of normElements(prime)) {
    if (seen.has(h.join(","))) continue;
    for (const unit of hurwitzUnits) seen.add(multiply(h,unit).join(","));
    representatives.push(h);
  }
  if (representatives.length !== prime+1) throw Error("wrong number of neighbors");
  return representatives;
}
function brandt(prime) {
  const matrix = roots.map(() => new Int32Array(dimension));
  const representatives = neighbors(prime);
  for (let i=0; i<dimension; ++i) {
    const state=roots[i], d=Math.floor(state/138), r=state%138;
    for (const h of representatives) {
      const [j,sign] = action(conjugate(h),d,r);
      const root = find(j);
      if (!impossible[root]) matrix[i][rootIndex.get(root)] += sign*signs[j];
    }
  }
  return matrix;
}
function eigenvalue(prime) {
  if (prime%4 === 3) return [0,0];
  for (let a=-Math.ceil(Math.sqrt(prime)); a<=Math.sqrt(prime); ++a)
    for (let b=0; b<=Math.sqrt(prime); b+=2) {
      if (a*a+b*b !== prime || residue(a,2)!==1 || residue(a+b,4)!==1) continue;
      const e=legendre(a+37*b), f=legendre(a-37*b);
      return [a*(e+f),b*(e-f)];
    }
  throw Error("no primary generator");
}

// Modulo 65537 the chosen i=256. Compute a rank certificate, recover the
// primitive Gaussian vector, and check the equations again over Z[i].
const modulus=65537, imaginaryUnit=256;
const pivotColumns=[], rowEchelon=[];
function addRow(row) {
  for (let k=0; k<pivotColumns.length; ++k) {
    const c=pivotColumns[k], t=row[c];
    if (t) for (let j=c; j<dimension; ++j) row[j]=residue(row[j]-t*rowEchelon[k][j],modulus);
  }
  const c=row.findIndex(x => x !== 0);
  if (c === -1) return;
  const inv=power(row[c],modulus-2,modulus);
  for (let j=c; j<dimension; ++j) row[j]=row[j]*inv%modulus;
  let k=pivotColumns.findIndex(x=>x>c);
  if(k===-1) k=pivotColumns.length;
  pivotColumns.splice(k,0,c); rowEchelon.splice(k,0,row);
}
const nullities=[];
for(const prime of [3,5]) {
  const matrix=brandt(prime), [a,b]=eigenvalue(prime);
  for (let i=0; i<dimension; ++i) {
    const row=Array.from(matrix[i],x=>residue(x,modulus));
    row[i]=residue(row[i]-a-b*imaginaryUnit,modulus);
    addRow(row);
  }
  nullities.push(dimension-pivotColumns.length);
}
if(dimension!==142 || nullities.join(",")!=="2,1") throw Error("rank certificate");
const vector=Array(dimension).fill(0);
vector[roots.findIndex((_,i)=>!pivotColumns.includes(i))]=1;
for(let k=pivotColumns.length-1; k>=0; --k) {
  const c=pivotColumns[k]; let s=0;
  for(let j=c+1;j<dimension;++j) s=residue(s+rowEchelon[k][j]*vector[j],modulus);
  vector[c]=residue(-s,modulus);
}
function smallGaussian(x) {
  for(let a=-3;a<=3;++a) for(let b=-3;b<=3;++b)
    if(residue(a+imaginaryUnit*b-x,modulus)===0) return [a,b];
  throw Error("no small lift");
}
const actual=vector.map(x=>smallGaussian(residue(-2*imaginaryUnit*x,modulus)));
for(const prime of [3,5,7,11,13,17,19,23,29,31,37,41,43]) {
  const matrix=brandt(prime), [a,b]=eigenvalue(prime);
  for(let i=0;i<dimension;++i) {
    const [c,d]=actual[i]; let u=-a*c+b*d,v=-a*d-b*c;
    for(let j=0;j<dimension;++j) {
      u+=matrix[i][j]*actual[j][0]; v+=matrix[i][j]*actual[j][1];
    }
    if(u||v) throw Error("nonzero exact residual at "+prime);
  }
}
const alphabet=[...new Set(actual.map(a=>a.join(",")))].sort();
console.log(JSON.stringify({dimension,nullities,alphabet,nonzero:actual.filter(v=>v[0]||v[1]).length}));

function evaluateState(state) {
  const k=find(state);
  return impossible[k] ? [0,0] : actual[rootIndex.get(k)].map(v=>v*signs[state]);
}
function pairsByNorm(max) {
  const out=Array.from({length:max+1},()=>[]), bound=Math.floor(Math.sqrt(max));
  for(let a=-bound; a<=bound; ++a)
    for(let b=-Math.floor(Math.sqrt(max-a*a)); a*a+b*b<=max; ++b)
      out[a*a+b*b].push([a,b]);
  return out;
}
function orderInAngularQuotient(x,Q) {
  let v=1;
  for(let k=1;k<=Q;++k) {
    v=v*x%Q;
    if(power(v,4,Q)===1) return k;
  }
  throw Error("no order");
}
function gcd(a,b) {return b? gcd(b,a%b):a;}
function evaluatePrime(Q,table) {
  let iQ=1; while(iQ*iQ%Q!==Q-1) ++iQ;
  const values=Array(Q+1);
  for(let n=0;n<=Q;++n) for(const [a,b] of table[n]) for(const [c,d] of table[Q-n]) {
    const [A,B,C,D]=[a+iQ*b,c+iQ*d,-c+iQ*d,a-iQ*b].map(x=>residue(x,Q));
    const line=A? C*power(A,Q-2,Q)%Q : B? D*power(B,Q-2,Q)%Q : Q;
    if(values[line]) continue;
    const [j,sign]=action(conjugate([2*a,2*b,2*c,2*d]),dyadicIdentity,0);
    values[line]=evaluateState(j).map(x=>x*sign);
  }
  if(values.filter(v=>v!==undefined).length!==Q+1) throw Error("missing slope");
  if([...values[0],...values[Q]].some(Boolean)) throw Error("nonzero toric axis");
  const seen=new Set(), total=[0,0], quadratic=[0,0], product=[1,1];
  for(let r=1;r<Q;++r) {
    if(seen.has(r)) continue;
    const value=values[r];
    let u=r;
    for(let j=0;j<4;++j) {
      if(!value.every((v,k)=>v===values[u][k])) throw Error("quartic phase");
      seen.add(u); u=u*iQ%Q;
    }
    // The j-fixed initial slope is iQ. Its factor is trivial modulo mu4.
    const angle=power(r,Q-2,Q), symbol=power(angle,(Q-1)/2,Q)===1? 1:-1;
    for(let j=0;j<2;++j) {
      const exponent=2*value[j]; total[j]+=exponent; quadratic[j]+=symbol*exponent;
      product[j]=product[j]*power(angle,residue(exponent,Q-1),Q)%Q;
    }
  }
  if(total.some(Boolean)) throw Error("nonzero augmentation");
  const [a,b]=product.map(x=>orderInAngularQuotient(x,Q));
  return {Q,quadratic,product,order:a*b/gcd(a,b)};
}

// A good prime at which an old point has a pole or two distinct marks coincide
// requires a different integral chart for the Miller function.
const excluded = new Set([17, 113, 137, 16433]);
function eligible(q) {
  if (q % 8 !== 1 || excluded.has(q)) return false;
  for (let k = 2; k * k <= q; ++k) if (q % k === 0) return false;
  return true;
}
function checkMiller(q, table) {
  const mod = x => residue(x, q);
  function divide(x, y) {
    if (mod(y) === 0) throw Error("zero denominator at " + q);
    return mod(x) * power(y, q - 2, q) % q;
  }
  let i = 2;
  while (i * i % q !== q - 1) ++i;
  const d = 137, c = mod(-d * d);
  const P = [divide(-3136, 25), divide(77112, 125)];
  const R = [divide(-38025, 289), divide(2151240, 4913)];
  const W = [mod(-R[0]), mod(i * R[1])];
  const negW = [W[0], mod(-W[1])];
  function lineLeadingCoefficients([x, y]) {
    const d1 = divide(3 * x * x + c, 2 * y);
    const d2 = divide(3 * x - d1 * d1, 2 * y);
    return [d1, d2, divide(1 - 2 * d1 * d2, 2 * y)];
  }
  const expansions = [W, negW].map(lineLeadingCoefficients);
  function step(A, B) {
    if (!A) return [B, 1];
    if (!B) return [A, 1];
    if (A[0] === B[0] && mod(A[1] + B[1]) === 0) return [null, 1];
    const slope = A[0] === B[0] ? divide(3 * A[0] * A[0] + c, 2 * A[1])
                                : divide(B[1] - A[1], B[0] - A[0]);
    const x = mod(slope * slope - A[0] - B[0]), y = mod(slope * (A[0] - x) - A[1]);
    const leading = [W, negW].map((L, j) => {
      const [d1, d2, d3] = expansions[j];
      const terms = [mod(L[1] - A[1] - slope * (L[0] - A[0])), mod(d1 - slope), d2, d3];
      return terms.find(t => t !== 0);
    });
    // Use x-x(W) at both evaluation points. Vertical lines cancel exactly.
    return [[x, y], divide(leading[0], leading[1])];
  }
  let N = 1;
  for (let x = 0; x < q; ++x) {
    const y2 = mod(x * mod(x * x + c));
    N += y2 === 0 ? 1 : power(y2,(q-1)/2,q) === 1 ? 2 : 0;
  }
  let D = null, miller = 1;
  for (const bit of N.toString(2)) {
    let [next, ratio] = step(D, D);
    miller = (miller * miller % q) * ratio % q;
    D = next;
    if (bit === "1") {
      [next, ratio] = step(D, P);
      D = next; miller = miller * ratio % q;
    }
  }
  if (D !== null) throw Error("point count failed at " + q);
  const C = divide(1073 - 840 * i, 1073 + 840 * i);
  const Z = miller * power(C, N, q) % q;
  const eps = legendre(q);
  const A = eps * (q + 1 - N) / 2;
  let b = Math.sqrt(q - A * A);
  if (!Number.isInteger(b)) throw Error("CM trace failed");
  if (mod(A + b * i)) b *= -1;
  if (mod(A + b * i)) throw Error("CM orientation failed");
  const xi = legendre(A + 37 * b);
  const B = evaluatePrime(q, table).product[eps === 1 ? 1 : 0];
  const exponent = eps === 1 ? xi : 2 * b * xi;
  const left = power(B, eps === 1 ? 4 : 4 * N, q);
  const right = power(Z, residue(exponent, q - 1), q);
  if (left !== right) throw Error("Miller comparison fails at " + q);
  return [q,i,N,A,b,xi,eps,B,miller,Z,left,right];
}

const inputs = process.argv.slice(2).map(Number);
if (inputs.length === 0) {
  for(let q=17;q<=8000;q+=8) if(eligible(q)) inputs.push(q);
  for(let n=8;n<=53;++n) {
    let q=n*1000+1; while(!eligible(q)) q+=8;
    inputs.push(q);
  }
}
if(!inputs.every(q=>Number.isInteger(q)&&q>2&&q<1e6&&eligible(q))) throw Error("inadmissible input");
const table = pairsByNorm(Math.max(...inputs));
for(const q of inputs) console.log(JSON.stringify(checkMiller(q,table)));
