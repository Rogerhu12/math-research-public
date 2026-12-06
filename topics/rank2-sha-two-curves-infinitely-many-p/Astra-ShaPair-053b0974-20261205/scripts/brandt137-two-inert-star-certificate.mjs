// Exact two-inert-star calibration. The initial finite Brandt reconstruction is the R108 certificate, retained verbatim through pairsByNorm.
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
function data(l) {
 let u=0,v=0; out:for(u=0;u<l;u++)for(v=0;v<l;v++)if((u*u+v*v+1)%l===0)break out;
 const inv=Array.from({length:l},(_,x)=>power(x,l-2,l));
 function line(A,C){return (A=residue(A,l))?residue(C,l)*inv[A]%l:l;}
 function move(r,k){return r===l?line(-k,1):line(1-k*r,k+r);}
 let logs,g;for(g=1;g<l;g++){let arr=Array(l+1).fill(-1),r=0,t=0;while(arr[r]===-1){arr[r]=t++;r=move(r,g);} if(t===l+1){logs=arr;break}}if(!logs)throw Error("no gen");
 function angle([a,b,c,d]){let A=a+c*u-d*v,B=-b+c*v+d*u,C=b+c*v+d*u,D=a-c*u+d*v;let r=(residue(A,l)||residue(C,l))?line(A,C):line(B,D);return logs[r];}
 const reps=neighbors(l);
 return {u,v,g,angle,reps};
}
function test(q,s,p) {
 let a=data(q),b=data(s),n=(q+1)*(s+1);
 let sm=[0,0],m01=[0,0],m10=[0,0],m11=[0,0],m11k=[0,0],cons=Array.from({length:(q+1)},()=>[0,0]),cons2=Array.from({length:(s+1)},()=>[0,0]);let seen=new Set();
 for(const h of a.reps){const x=a.angle(h);
 for(const t of b.reps){
 let h2=multiply(h,t),y=b.angle(h2),[st,z]=action(conjugate(h2),dyadicIdentity,0),old=evaluateState(st).map(val=>val*z);
 if(seen.has(x*(s+1)+y))throw Error("duplicate");seen.add(x*(s+1)+y);
 for(let i=0;i<2;i++){let v=old[i];sm[i]+=v;cons[x][i]+=v;cons2[y][i]+=v;m01[i]+=y*v;m10[i]+=x*v;m11[i]+=x*y*v;m11k[i]+=(x%p)*(y%p)*v;}
 }}if(seen.size!==n || cons.some(v=>v.some(Boolean))||cons2.some(v=>v.some(Boolean)))throw Error("marginal");
 return {q,s,p,leg:[legendre(q),legendre(s)],charts:[[a.u,a.v,a.g],[b.u,b.v,b.g]],sm,m01,m10,m11,m11k,H:m11.map(v=>residue(v*power(2,p-2,p),p))};
}function byNorm(q,s,p) {
 const a=data(q), b=data(s), n=q*s, pairs=pairsByNorm(n), nlines=(q+1)*(s+1);
 const seen=Array(nlines),counts=new Uint8Array(nlines);
 let m=[0,0],mr=[0,0];
 for(let j=0;j<=n;j++)for(const [A,B] of pairs[j])for(const [C,D] of pairs[n-j]){
 let h=[2*A,2*B,2*C,2*D],x=a.angle(h),y=b.angle(h),idx=x*(s+1)+y;
 let [st,z]=action(conjugate(h),dyadicIdentity,0), vv=evaluateState(st).map(v=>z*v); if(counts[idx]++===0){seen[idx]=vv;for(let i=0;i<2;i++){m[i]+=x*y*vv[i];mr[i]+=(x%p)*(y%p)*vv[i];}}else if(vv[0]!==seen[idx][0]||vv[1]!==seen[idx][1])throw Error("old sign mismatch");
 }
 if(counts.some(v=>v!==8))throw Error("eight global units");
 return {q,s,count:nlines,m,mr,H:mr.map(x=>residue(x*power(2,p-2,p),p))};
}
const ray=test(103,311,13), independent=byNorm(103,311,13);
if(ray.H.toString()!=="3,0" || ray.m11.toString()!=="-559280,903760"
   || independent.H.toString()!==ray.H.toString() || independent.m.toString()!==ray.m11.toString()
   || independent.mr.toString()!==ray.m11k.toString())throw Error("calibration mismatch");
console.log(JSON.stringify({ray,independent}));
