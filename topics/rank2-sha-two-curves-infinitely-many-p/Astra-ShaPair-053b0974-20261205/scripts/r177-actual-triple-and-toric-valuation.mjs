// Recompute the moving-place factors for the two actual trilinear comparisons.
const q = 157n;
const p = 13n;
const mod = (x, d) => ((x % d) + d) % d;
function check(ok, label) { if (!ok) throw Error(label); }
function power(x, e, d) {
  let r = 1n;
  for (; e; e >>= 1n, x = mod(x*x,d)) if (e & 1n) r = mod(r*x,d);
  return r;
}
function val(x) {
  if (!x) throw Error("valuation of zero");
  let j = 0;
  while (x % p === 0n) { x /= p; j++; }
  return j;
}
function frac(a,b=1n) { return [a,b]; }
function mul(...xs) { return xs.reduce(([a,b],[c,d]) => [a*c,b*d], [1n,1n]); }
const inv = ([a,b]) => [b,a];
const sq = x => mul(x,x);
const vp = ([a,b]) => val(a) - val(b);
const eq = ([a,b],[c,d]) => a*d === b*c;
const c = frac(q,q+1n);
const cr = frac(q-1n,q+1n);
const cE = frac(q*q-1n,q*q+1n);
const tM = frac(q*(q-1n),q*q+1n);
const tS = frac(q*(q-1n),(q+1n)**2n);
const oneMinusInvQ = frac(q-1n,q);
const actualMixed = mul(inv(tM),sq(mul(cr,frac(q*q,q*q+1n))),cr,inv(sq(cr)),inv(cE));
const expectedMixed = frac(q**3n,(q+1n)*(q*q-1n));
check(eq(actualMixed,expectedMixed) && vp(actualMixed) === -1, "mixed orbit and split-torus factors");
const nLambdaMinusOne = (11n-1n)**2n + 6n**2n;
let splitVals = [];
for (const delta of [0n,1n]) {
  const ell2 = mul(sq(mul(c,c,c,frac(1n,q),oneMinusInvQ)),frac(1n,q**delta),frac(q,nLambdaMinusOne));
  splitVals.push(vp(mul(ell2,inv(tS))));
}
check(splitVals.every(x=>x===1),"both actual split-triple shell orientations");
const relL = mul(frac(q*q-1n,q*q),frac(q,q-1n),frac(q,q+1n));
check(eq(relL,frac(1n)),"four relative field multipliers");
let gen=2n;
while ([2n,3n,13n].some(l=>power(gen,(q-1n)/l,q)===1n)) gen++;
const logs = new Map();
for(let x=1n,i=0n;i<q-1n;i++,x=mod(x*gen,q)) logs.set(x,i);
const chi=x=>{const u=power(x,(q-1n)/2n,q);return u===q-1n?-1n:u;};
function jacobi(a,b,twist=false) {
  let value=0n, derivative=0n;
  for(let x=2n;x<q;x++) {
    const w=twist?chi(x):1n;
    value+=w;
    derivative+=w*(a*logs.get(x)+b*logs.get(mod(1n-x,q)));
  }
  return [value,mod(derivative,p)];
}
const [J0,Jp]=jacobi(0n,-2n,true);
const slope=mod(-Jp,p);
check(J0===-1n && slope===mod(-4n*logs.get(2n),p) && slope!==0n,"actual angular first coefficient");
const jacOuter=jacobi(2n,-4n)[0], jc=jacobi(-1n,2n)[0];
const jcf=jc+jacobi(-1n,2n,true)[0];
check(jacOuter%p!==0n && jc%p!==0n && jcf%p!==0n,"three nonzero angular numerators");
const roots=[mod(11n-6n*5n,p),mod(11n+6n*5n,p)];
let norms=roots.map(x=>mod(3n*(2n-(x+power(x,p-2n,p))*22n*power(mod(q+1n,p),p-2n,p)),p));
check(norms.every(x=>x!==0n),"actual ordinary form and its conjugate");
const nu=Number(p-1n)*val(q-1n);
const abs2=2+nu*vp(actualMixed)-nu*splitVals[0];
check(abs2===-22 && (q-1n)%p===0n && power(2n,(q-1n)/p,q)!==1n,"negative valuation and Kummer Frobenius test");
console.log(JSON.stringify({q:Number(q),p:Number(p),generator:Number(gen),tameSlope:Number(slope),ordinaryNorms:norms.map(Number),splitVals,mixedBaseVal:vp(actualMixed),twoFrobenius:Number(power(2n,(q-1n)/p,q)),nu,absoluteSquareValuation:abs2,projectedValuation:abs2/2}));
