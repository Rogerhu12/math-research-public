// The single arithmetic cross-check for the supersingular four-coefficient formula.
// Run with node. The output uses the chosen primitive conductor point, so absolute
// values before taking fourth powers depend on a fourth root of unity.
const p = 7;
const d = 12;
const Q = 49;

function residue(a, m) {
  return (a % m + m) % m;
}

function assert(test, message) {
  if (!test) throw new Error(message);
}

// F_49 = F_7[i]. The integer a+7b represents a+bi for 0<=a,b<7.
const add = Array.from({length: Q}, (_, x) => Array.from({length: Q}, (_, y) =>
  (x % p + y % p) % p + p * ((Math.floor(x / p) + Math.floor(y / p)) % p)));
const mul = Array.from({length: Q}, (_, x) => Array.from({length: Q}, (_, y) => {
  const a = x % p, b = Math.floor(x / p);
  const c = y % p, e = Math.floor(y / p);
  return residue(a*c-b*e, p) + p*residue(a*e+b*c, p);
}));
const neg = add.map(row => row.indexOf(0));

function smallPower(x, n) {
  let result = 1;
  for (let k = 0; k < n; k++) result = mul[result][x];
  return result;
}

// F_(7^24) = F_49[z]/(z^12-(2+i)). A root has order 576, and
// 49 has order 12 mod 576, so the polynomial is irreducible.
const nonresidue = 9;
assert(smallPower(nonresidue,24) !== 1 && smallPower(nonresidue,16) !== 1,
       "2+i must generate F_49^*");
const zero = Array(d).fill(0);
const one = zero.map((_, i) => i ? 0 : 1);
const fieldSize = 49n ** 12n;

function plus(x,y) { return x.map((a,i) => add[a][y[i]]); }
function minus(x,y) { return x.map((a,i) => add[a][neg[y[i]]]); }
function scale(x,s) { return x.map(a => mul[a][s]); }
function equal(x,y) { return x.every((a,i) => a === y[i]); }

function times(x,y) {
  const v = Array(2*d-1).fill(0);
  for (let i=0; i<d; i++) {
    if (!x[i]) continue;
    for (let j=0; j<d; j++) {
      if (y[j]) v[i+j] = add[v[i+j]][mul[x[i]][y[j]]];
    }
  }
  for (let i=d; i<v.length; i++) v[i-d] = add[v[i-d]][mul[v[i]][nonresidue]];
  return v.slice(0,d);
}

function power(x,e) {
  let result = one;
  for (e=BigInt(e); e; e >>= 1n) {
    if (e & 1n) result = times(result,x);
    x = times(x,x);
  }
  return result;
}

function inverse(x) {
  assert(!equal(x,zero), "inverse of zero");
  return power(x,fieldSize-2n);
}

const z = zero.slice();
z[1] = 1;
assert(!equal(power(z,(fieldSize-1n)/2n),one), "z must be a non-square");

function squareRoot(x) {
  if (equal(x,zero)) return zero;
  if (!equal(power(x,(fieldSize-1n)/2n),one)) return null;
  let odd = fieldSize-1n, n = 0;
  while (!(odd & 1n)) { odd >>= 1n; n++; }
  let t = power(x,odd), r = power(x,(odd+1n)/2n), c = power(z,odd);
  while (!equal(t,one)) {
    let i=1, s=times(t,t);
    while (i<n && !equal(s,one)) { s=times(s,s); i++; }
    assert(i<n, "Tonelli-Shanks");
    const b = power(c,1n << BigInt(n-i-1));
    n=i; c=times(b,b); t=times(t,c); r=times(r,b);
  }
  return r;
}

// Jacobian coordinates on y^2=x^3+39x, with 39=4 and 8=1 in F_7.
const origin = [zero,one,zero];

function double(P) {
  const [x,y,z] = P;
  if (equal(z,zero) || equal(y,zero)) return origin;
  const xx=times(x,x), yy=times(y,y), zz=times(z,z);
  const s=scale(times(x,yy),4), m=plus(scale(xx,3),scale(times(zz,zz),4));
  const X=minus(times(m,m),scale(s,2));
  return [X,minus(times(m,minus(s,X)),times(yy,yy)),scale(times(y,z),2)];
}

function plusPoints(P,R) {
  const [x,y,z]=P, [a,b,c]=R;
  if (equal(z,zero)) return R;
  if (equal(c,zero)) return P;
  const zz=times(z,z), cc=times(c,c);
  const u=times(x,cc), v=times(a,zz);
  const s1=times(y,times(c,cc)), s2=times(b,times(z,zz));
  const h=minus(v,u), r=minus(s2,s1);
  if (equal(h,zero)) return equal(r,zero) ? double(P) : origin;
  const hh=times(h,h), hhh=times(h,hh), uh=times(u,hh);
  const X=minus(minus(times(r,r),hhh),scale(uh,2));
  return [X,minus(times(r,minus(uh,X)),times(s1,hhh)),times(h,times(z,c))];
}

function multiply(P,k) {
  k=BigInt(k);
  if (k<0n) return multiply([P[0],scale(P[1],6),P[2]],-k);
  let R=origin;
  while(k) {
    if (k & 1n) R=plusPoints(R,P);
    P=double(P); k >>= 1n;
  }
  return R;
}

function cmI(P) { return [scale(P[0],6),scale(P[1],7),P[2]]; }

function gaussMultiple(P,a,b) {
  return plusPoints(multiply(P,a),multiply(cmI(P),b));
}

function hasExactConductor(P) {
  // f=(-2+2i)39. Check f and f/l for every Gaussian prime l|f.
  const quotients=[[0,78],[-26,26],[-6,30],[-30,6]];
  return equal(gaussMultiple(P,-78,78)[2],zero) &&
    quotients.every(([a,b]) => !equal(gaussMultiple(P,a,b)[2],zero));
}

function chooseConductorPoint() {
  let seed=3703;
  function next() {
    seed = seed*48271 % 2147483647;
    return seed % Q;
  }
  const k=(7n**12n-1n)/156n;
  for(let n=0;n<100;n++) {
    const x=zero.map(next);
    const y=squareRoot(plus(times(x,times(x,x)),scale(x,4)));
    if (!y) continue;
    const P=[x,y,one];
    const T=multiply(plusPoints(P,cmI(P)),k);
    if (hasExactConductor(T)) return T;
  }
  throw new Error("conductor point missing");
}

function quartic(a,b) {
  // For primary a+bi the weight is ((a+bi)/(-39))_4. At 3, the residue
  // field is F_9. At 3+-2i, the two images of i modulo 13 are 5 and 8.
  const re=residue(a*a-b*b,3), im=residue(2*a*b,3);
  let k=[[1,0],[0,1],[2,0],[0,2]].findIndex(v => v[0]===re && v[1]===im);
  if (k<0) return -1;
  for(const root of [5,8]) {
    const u=residue(a+root*b,13);
    if (!u) return -1;
    const index=[1,root,12,13-root].indexOf(residue(u**3,13));
    assert(index>=0,"quartic residue");
    k+=index;
  }
  return k%4;
}

function accumulateMoments() {
  const T=chooseConductorPoint(), iT=cmI(T), A=[origin], B=[origin];
  for(let a=1;a<156;a++) A.push(plusPoints(A.at(-1),T));
  for(let b=1;b<78;b++) B.push(plusPoints(B.at(-1),iT));
  const orbit=[];
  for(let b=0;b<78;b++) {
    for(let a=0;a<156;a++) {
      // A unique primary representative of each unit orbit.
      if (residue(a+b-1,4) || b%2) continue;
      const k=quartic(a,b);
      if (k>=0) orbit.push([plusPoints(A[a],B[b]),k]);
    }
  }
  assert(orbit.length===1152, "conductor orbit count");
  // Batch inversion converts all projective points to affine coordinates.
  const prefix=[one], yPrefix=[one];
  for(const [P] of orbit) {
    prefix.push(times(prefix.at(-1),P[2]));
    yPrefix.push(times(yPrefix.at(-1),P[1]));
  }
  let back=inverse(prefix.at(-1)), backY=inverse(yPrefix.at(-1));
  let fixedFaber=zero;
  const trialFaber=[zero,zero,zero,zero];
  const g=Array.from({length:181},()=>zero);
  for(let j=orbit.length-1;j>=0;j--) {
    const [P,k]=orbit[j], iz=times(back,prefix[j]);
    back=times(back,P[2]);
    const z2=times(iz,iz), x=times(P[0],z2), y=times(P[1],times(z2,iz));
    const jacobianYInverse=times(backY,yPrefix[j]);
    backY=times(backY,P[1]);
    const iy=times(jacobianYInverse,times(P[2],times(P[2],P[2])));
    const X=times(x,x), x4=times(X,X), x6=times(x4,X), x8=times(x4,x4), x10=times(x8,X);
    // At p=7, C_p=1, R=(6x^10+6x^8+4x^6+x^4)/y^7 and S=R+(-x^2/y)^7.
    const R=times(plus(plus(scale(x10,6),scale(x8,6)),plus(scale(x6,4),x4)),power(iy,7));
    const W=scale(times(X,iy),6), S=plus(R,power(W,7)), weight=mul[4][smallPower(7,k)];
    fixedFaber=plus(fixedFaber,scale(times(times(S,S),power(y,49)),neg[weight]));
    [15,9,3,2].forEach((l,h)=>{
      trialFaber[h]=plus(trialFaber[h],scale(times(power(R,l-1),power(S,7*l)),weight));
    });
    let coeff=scale(times(y,x),mul[3][smallPower(7,k)]); // -4=3
    for(let n=1;n<=180;n++) {
      g[n]=plus(g[n],coeff);
      coeff=times(coeff,X);
    }
  }
  assert(g.every(a=>a[0]<7 && a.slice(1).every(x=>x===0)), "descent to F_7");
  assert(equal(fixedFaber,scale(one,5)),"nonzero fixed term of the original Faber kernel");
  assert(trialFaber.every((t,k)=>equal(t,scale(one,[5,4,3,4][k]))),"four candidate kernels");
  console.log("fixed quadratic Faber summand",fixedFaber[0],"and four candidate kernels",trialFaber.map(t=>t[0]));
  return g.map(a=>a[0]);
}

// Value [a,v,t] means a*7^v modulo 7^t. Absolute precision is tracked at every
// multiplication and every rational division in the formal coordinate change.
const prime=7n, precision=150, powers=[1n];
function primePower(n) {
  while(powers.length<=n) powers.push(powers.at(-1)*prime);
  return powers[n];
}
function positive(x,m) { return (x%m+m)%m; }

function normalize(x,v,t) {
  if(t<=v) return [0n,t,t];
  x=positive(x,primePower(t-v));
  if(!x) return [0n,t,t];
  while(x%prime===0n) { v++; x/=prime; }
  return [x,v,t];
}
function integer(a) { return normalize(BigInt(a),0,precision); }
const z7=integer(0), o7=integer(1);

function add7(a,b) {
  const v=Math.min(a[1],b[1]), t=Math.min(a[2],b[2]);
  return normalize(a[0]*primePower(a[1]-v)+b[0]*primePower(b[1]-v),v,t);
}
function mul7(a,b) {
  return normalize(a[0]*b[0],a[1]+b[1],Math.min(a[2]+b[1],b[2]+a[1],precision));
}
function scalar7(a,n) { return mul7(a,integer(n)); }
const inverses=new Map();

function unitInverse(n,t) {
  const key=String(n)+"/"+t;
  if(inverses.has(key)) return inverses.get(key);
  const m=primePower(t);
  let a=n,b=m,r=1n,s=0n;
  while(b) {
    const q=a/b;
    [a,b]=[b,a-q*b];
    [r,s]=[s,r-q*s];
  }
  const value=positive(r,m);
  assert(positive(value*n,m)===1n,"unit inverse");
  inverses.set(key,value);
  return value;
}
function divide7(a,n) {
  n=BigInt(n);
  assert(n!==0n,"zero denominator");
  if(n<0n) { n=-n; a=[-a[0],a[1],a[2]]; }
  let v=0;
  while(n%prime===0n) { v++; n/=prime; }
  if(!a[0]) return [0n,a[1]-v,a[2]-v];
  return normalize(a[0]*unitInverse(n,a[2]-a[1]),a[1]-v,a[2]-v);
}

function binomial(n,k) {
  let c=1n;
  for(let j=1;j<=k;j++) c=c*BigInt(n-j+1)/BigInt(j);
  return c;
}

function powerSeries(B,n,degree) {
  // Coefficients of C=B^n from B C'=n B' C, with B[0]=1.
  const C=[o7];
  for(let j=1;j<=degree;j++) {
    let c=z7;
    for(let k=1;k<=j;k++) {
      c=add7(c,scalar7(mul7(B[k],C[j-k]),(n+1)*k-j));
    }
    C[j]=divide7(c,j);
  }
  return C;
}

function transfer(g) {
  // x=u^-2, y=-u^-3 sqrt(1+39u^4). The additive logarithm is
  // z=u B(u^4)=integral_0^u (1+39v^4)^(-1/2) dv.
  const B=[o7];
  let term=o7;
  for(let j=1;j<=180;j++) {
    term=divide7(scalar7(term,-39*(2*j-1)),2*j);
    B[j]=divide7(term,4*j+1);
  }
  const H=[z7];
  for(let k=1;k<=15;k++) {
    const n=48*k, j=12*k, C=powerSeries(B,-n,j-1);
    // Lagrange inversion: [z^(4j)] u(z)^(4m)=(m/j)[t^(j-m)]B(t)^(-4j).
    H[k]=z7;
    for(let m=1;m<=j;m++) H[k]=add7(H[k],divide7(scalar7(C[j-m],m*g[m]),j));
  }

  // ell(Y)=Y sum_j L_j Y^(48j), ell(-7Y+Y^49)=-7 ell(Y).
  const L=[o7];
  for(let j=1;j<=15;j++) {
    const n=1+48*j;
    let c=z7;
    for(let i=0;i<j;i++) {
      const m=1+48*i, k=j-i;
      if(k<=m) c=add7(c,scalar7(L[i],binomial(m,k)*(-prime)**BigInt(m-k)));
    }
    L[j]=divide7(c,-prime-(-prime)**BigInt(n));
  }
  const out=[];
  for(const k of [1,2,3,8,9,15]) {
    let c=z7;
    for(let j=1;j<=k;j++) {
      const n=48*j, C=powerSeries(L,n,k-j);
      c=add7(c,mul7(H[j],C[k-j]));
    }
    assert(c[1]>=0 && c[2]>0,"integral output with certified precision");
    out.push(c[1]===0 ? Number(c[0]%prime) : 0);
  }
  return out;
}

const raw=accumulateMoments();
const jets=transfer(raw);
assert(JSON.stringify(jets)==="[0,0,5,0,3,5]","native coefficients");
const [g0,g1,g2,g7,g8,g14]=jets;
assert(g0===0 && (g1+g7)%7===0,"two lower orders");
const signed=(g14+2*g8+g2+2*g1)%7;
assert(signed===2,"signed quadratic residue");
console.log("E39 at p=7: 1152 marked orbits, six coefficients",jets);
console.log("four-coefficient sum", signed, "and two lower vanishing relations PASS");
