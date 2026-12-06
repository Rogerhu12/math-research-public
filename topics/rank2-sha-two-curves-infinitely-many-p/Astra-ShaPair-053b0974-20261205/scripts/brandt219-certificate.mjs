// The 38-coordinate Hamilton table for d=219. Run with Node.js.
// All numbers in this certificate are integers or dyadic rationals in
// the exactly representable range of binary64.
"use strict";
function mod(x, p) { return ((x % p) + p) % p; }
function powMod(x, n, p) {
  let product = 1;
  for (x = mod(x, p); n; n = Math.floor(n / 2)) {
    if (n % 2) product = product * x % p;
    x = x * x % p;
  }
  return product;
}
function legendre(x, p) {
  const s = powMod(x, (p - 1) / 2, p);
  return s === p - 1 ? -1 : s;
}
function mul([a,b,c,d], [w,x,y,z]) {
  return [a*w-b*x-c*y-d*z, a*x+b*w+c*z-d*y,
          a*y-b*z+c*w+d*x, a*z+b*y-c*x+d*w];
}
function conj([a,b,c,d]) { return [a,-b,-c,-d]; }
function axis(index) {
  return Array.from({length: 4}, (_, k) => Number(index === k));
}
const units = [];
for (let j = 0; j < 4; j++) {
  units.push(axis(j), axis(j).map(x => -x));
}
for (let mask = 0; mask < 16; mask++) {
  units.push(Array.from({length: 4}, (_, k) => ((mask >> k) & 1) - 0.5));
}
// These are twice the six TYZ indices in the CM-i convention.
const twiceDelta = [[0,0,1,1], [0,0,1,-1], [0,1,0,1],
                    [0,1,0,-1], [0,1,1,0], [0,1,-1,0]];
function dyadicAction(g, denominator) {
  for (const h of units) {
    const y = mul(conj(h), g);
    y[0] -= denominator;
    const Y = y.map(x => 2*x);
    if (mod(Y[0], 2) || Y.some(x => mod(x - Y[0], 4))) continue;
    return twiceDelta.map(d => {
      const parity = -d.reduce((v, x, k) => v + x*Y[k], 0) / 4;
      if (!Number.isInteger(parity)) throw Error("dyadic parity");
      const rotated = mul(mul(h,d),conj(h));
      const id = twiceDelta.findIndex(line =>
        [1,-1].some(sign => line.every((x,k) => sign*x === rotated[k])));
      if (id < 0) throw Error("unknown index");
      return [id, mod(parity, 2) ? -1 : 1];
    });
  }
  throw Error("Hurwitz decomposition");
}
function level73Action(g, denominator) {
  // lambda = 3+8i is the second branch (i=27). The other has i=-27.
  const ii = -27;
  const [a,b,c,d] = g.map(x => mod(37*(2*x), 73));
  const inv = powMod(denominator, 71, 73);
  const [A,B,C,D] = [a+ii*b,c+ii*d,-c+ii*d,a-ii*b].map(x => mod(x*inv,73));
  const det = mod(A*D-B*C,73);
  if (!det) throw Error("noninvertible at 73");
  return Array.from({length:74}, (_, ell) => {
    const [x,y] = ell === 73 ? [1,0] : [ell,1];
    const X = mod(A*x+B*y,73), Y = mod(C*x+D*y,73);
    const image = Y ? X*powMod(Y,71,73)%73 : 73;
    // Legendre(det / scalar) = Legendre(det * scalar).
    return [image,legendre(det*(Y || X),73)];
  });
}
function action(g,n) {
  const d = dyadicAction(g,n), L = level73Action(g,n);
  return s => {
    const [i,a] = d[Math.floor(s/74)], [j,b] = L[s % 74];
    return [74*i+j,a*b];
  };
}
const orbit = [], sign = [], representatives = [];
const hurwitz = units.map(h => action(h,1));
for (let s=0; s<444; s++) {
  if (orbit[s] !== undefined) continue;
  const j = representatives.length;
  representatives.push(s);
  for (const act of hurwitz) {
    const [t,sgn] = act(s);
    if (orbit[t] !== undefined && (orbit[t] !== j || sign[t] !== sgn)) {
      throw Error("signed orbit inconsistency");
    }
    orbit[t] = j;
    sign[t] = sgn;
  }
}
const fixedValues = [[2,0],[-2,0],[0,-2],[1,2],[-1,0],[-1,0],[0,2],[1,-2],
  [1,2],[1,2],[0,0],[-1,0],[0,2],[0,0],[0,0],[3,0],[0,2],[-1,2],[-1,0],
  [0,-2],[1,0],[-1,2],[0,0],[0,-2],[1,2],[-1,0],[0,0],[-2,0],[0,0],
  [1,0],[1,-2],[-3,0],[0,2],[3,0],[-3,0],[-1,0],[0,-2],[2,0]];
function value(s) { return fixedValues[orbit[s]].map(x => sign[s]*x); }
if (representatives.length !== 38 ||
    representatives.some((s,i) => s !== (i === 37 ? 73 : i))) throw Error("orbit list");
for (const i of [0,2,4]) for (let ell=0; ell<74; ell++) {
  const a=value(74*i+ell), b=value(74*(i+1)+ell);
  if (a.some((x,j) => mod(x-b[j],2))) throw Error("half-integral vector");
}
function generators(ell) {
  const bound=Math.floor(Math.sqrt(ell)), out=[];
  for(let a=-bound; a<=bound; a++) for(let b=-bound; b<=bound; b++) {
    for(let c=-bound; c<=bound; c++) {
      const d=Math.sqrt(ell-a*a-b*b-c*c);
      if (!Number.isInteger(d)) continue;
      for (const w of d ? [d,-d] : [0]) {
        const g = [a,b,c,w];
        const keep = ell%4 === 1
          ? mod(a,4) === 1 && [b,c,w].every(x => x%2 === 0)
          : a%2 === 0 && g.find(x=>x!==0) > 0;
        if (keep) out.push(g);
      }
    }
  }
  if (out.length !== ell+1) throw Error("kernel representatives");
  return out;
}
function hecke(ell) {
  const rows = representatives.map(() => Array(38).fill(0));
  for (const beta of generators(ell)) {
    const act = action(beta,ell);
    representatives.forEach((s,j) => {
      const [u,epsilon] = act(s);
      rows[j][orbit[u]] += epsilon*sign[u];
    });
  }
  return rows;
}
function rankMod(matrix,p) {
  const a=matrix.map(row => row.map(x => mod(x,p)));
  let r=0;
  for (let col=0; col<a[0].length; col++) {
    const j=a.findIndex((row,i) => i>=r && row[col]!==0);
    if (j<0) continue;
    [a[r],a[j]]=[a[j],a[r]];
    const inv=powMod(a[r][col],p-2,p);
    for (let i=r+1;i<a.length;i++) {
      const f=a[i][col]*inv%p;
      for(let k=col;k<a[i].length;k++) a[i][k]=mod(a[i][k]-f*a[r][k],p);
    }
    r++;
  }
  return r;
}
const T3=hecke(3), T5=hecke(5);
for (const [matrix,imag] of [[T3,0],[T5,4]]) {
  matrix.forEach((row,i) => {
    const [x,y]=[0,1].map(k => row.reduce((v,c,j) => v+c*fixedValues[j][k],0));
    const [a,b]=fixedValues[i];
    if (x!==-imag*b || y!==imag*a) throw Error("Hecke eigenvector");
  });
}
const prime=1009, iiMod=469; // iiMod^2 = -1 mod 1009
const certificate=T3.concat(T5.map((row,i) => row.map((v,j) => v-Number(i===j)*4*iiMod)));
if (rankMod(certificate,prime)!==37) throw Error("eigenspace dimension");

function firstColumnAt3([a,b,c,d]) {
  // i=[0,1;-1,0], j=[1,1;1,-1].
  return [mod(a+c+d,3),mod(c-b-d,3)];
}
const oldNeighbors=generators(3);
function adjustAt3(g) {
  for(const h of oldNeighbors) {
    const product=mul(h,g);
    if(firstColumnAt3(product).every(x=>x===0)) return product;
  }
  throw Error("level-3 line");
}
function primitiveGenerator(p) {
  const divisors=[]; let n=p-1;
  for(let q=2;q*q<=n;q++) if(n%q===0) {
    divisors.push(q); while(n%q===0) n/=q;
  }
  if(n>1) divisors.push(n);
  for(let g=2;g<p;g++) if(divisors.every(q => powMod(g,(p-1)/q,p)!==1)) return g;
  throw Error("primitive generator");
}
function period(Q) {
  const iQ=Array.from({length:Q},(_,a)=>a).find(a=>a*a%Q===Q-1);
  const gen=primitiveGenerator(Q), N=(Q-1)/4, logs=[];
  for(let a=0,t=1;a<Q-1;a++,t=t*gen%Q) logs[t]=a%N;
  const H=Array.from({length:N},()=>[0,0]);
  for(const beta of generators(Q)) {
    const [x,y,z,w]=beta;
    if(z===0 && w===0) continue;
    const slope=mod(-(z+iQ*w)*powMod(x+iQ*y,Q-2,Q),Q);
    const act=action(adjustAt3(beta),3*Q);
    const [s,sgn]=act(73), [t,tsgn]=act(147);
    const a=value(s), b=value(t), chi3=Q%3===1?1:-1;
    for(let j=0;j<2;j++) H[logs[slope]][j]+=chi3*(sgn*a[j]-tsgn*b[j]);
  }
  const aug=[0,1].map(j=>H.reduce((a,v)=>a+v[j],0));
  if (aug.some(x=>x!==0)) throw Error("nonzero augmentation");
  const moment=[0,1].map(j=>mod(H.reduce((a,v,k)=>a+k*v[j],0),N));
  return {Q,gen,N,moment,H};
}
for (const Q of [17,41,89,113,137,193,313,1321]) {
  const {gen,N,moment,H}=period(Q);
  console.log(Q, gen, N, moment, Q===17 ? H : "");
}

function gaussianProduct([a,b],[c,d]) { return [a*c-b*d, a*d+b*c]; }
function primitivePair([a,b]) {
  let x = a<0n ? -a : a, y = b<0n ? -b : b;
  while(y){const r=x%y; x=y; y=r;}
  return [a/x,b/x];
}
function rawNormOne(Q) {
  let Z=[1n,0n];
  for(const beta of generators(Q)) {
    const [x,y,z,w]=beta;
    if(z===0 && w===0) continue;
    const act=action(adjustAt3(beta),3*Q);
    const [s,sgn]=act(73), [t,tsgn]=act(147);
    const k=legendre(Q,73)===-1 ? 0 : 1;
    const e=(k ? -1 : 1)*(Q%3===1 ? 1 : -1)
            *(sgn*value(s)[k]-tsgn*value(t)[k]);
    const A=gaussianProduct([BigInt(-z),BigInt(-w)],[BigInt(x),BigInt(-y)]);
    if(e<0) A[1]=-A[1];
    for(let j=0;j<Math.abs(e);j++) Z=primitivePair(gaussianProduct(Z,A));
  }
  return Z;
}
for(const Q of [17,41]) console.log(Q,rawNormOne(Q).map(String));
