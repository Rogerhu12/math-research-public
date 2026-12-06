// Exact finite certificate for the R133 absolute normalization. Run with Node in the scripts directory.
// The previous finite Brandt certificate is executed to check its one old entry.
import {readFileSync} from 'node:fs';
import {runInNewContext} from 'node:vm';

const previous = readFileSync(new URL('./brandt137-certificate.mjs', import.meta.url), 'utf8');
const old = runInNewContext(previous + '\nevaluateState(138*dyadicIdentity+13)', {
  process: {argv:['node','brandt137-certificate.mjs','89']}, console: {log(){}}
});
if (old[0] !== 1 || old[1] !== 0) throw Error('wrong primitive 137 test at the fixed old state');
const A137=[0n,1360n,674016n,-13021952n,-376694528n,3056311680n,-23350714880n,138904600320n,-262751276800n,-1148127940416n,-30276456064n,43372087139584n,-194297374089984n,393982140237440n,-457947003580416n,441169120601856n,-621715730332416n,912404036069344n,-925951475580352n,604144588148480n,-204163820877056n,-56701520568704n,123547636444672n,-80747411880704n,29315435836160n,-5132401747776n,-281575001216n,288750765824n,-24068899072n,-7759604352n,558281728n,4855040n,-1157376n,-20144n,-32n];
const rows=[[569,-13,0,12,16],[593,-9,-16,0,-16],[601,0,21,4,-12],[617,-5,4,0,-24],[641,-15,-12,4,16],[761,-24,13,0,-4],[769,17,-4,8,20],[809,0,3,4,28],[857,16,21,4,12],[881,-15,16,0,-20],[929,9,-28,0,-8],[937,-5,28,8,-8],[953,-5,0,12,28],[977,12,7,0,-28],[1009,17,12,0,-24],[1033,19,16,4,20],[1049,0,-29,8,12],[1097,-20,11,0,-24]];

function mod(x, p) {
  return ((x % p) + p) % p;
}
function power(x, k, p) {
  let product = 1;
  x = mod(x,p);
  while (k > 0) {
    if(k % 2) product = product*x % p;
    x = x*x % p;
    k = Math.floor(k/2);
  }
  return product;
}
function sign137(x) {
  const y = power(x,68,137);
  if (y === 0) throw Error('zero 137 diagonal');
  return y === 1 ? 1 : -1;
}
function inverse(x,q) {
  if (!mod(x,q)) throw Error('zero inverse');
  return power(x,q-2,q);
}
function torsionCoefficient(q,slope,iq) {
  const n = (q-1)/4;
  const zero = () => Array(n+1).fill(0);
  function dot(x,y,k) {
    let a=0;
    for(let j=0;j<=k;j++) a+=x[j]*y[k-j];
    return mod(a,q);
  }
  const mul=(x,y)=>x.map((_,k)=>dot(x,y,k));
  const R=zero(), V=zero(), U=zero();
  R[0]=1; U[0]=1;
  // R is z^-2/wp, V is z^-3 U'/U, in the variable z^4.
  for(let k=0;k<n;k++) {
    if(k) R[k]=mod(-6*dot(R,R,k-1)*inverse((4*k+1)*(4*k+2),q),q);
    V[k]=R[k]*inverse(4*k+3,q)%q;
    U[k+1]=dot(V,U,k)*inverse(4*k+4,q)%q;
  }
  const X=mul(R,R);
  X.pop(); X.unshift(0);
  let polynomial=zero();
  for(let k=A137.length-1;k>=0;k--) {
    polynomial=mul(polynomial,X);
    polynomial[0]=Number((A137[k]%BigInt(q)+BigInt(q))%BigInt(q));
  }
  let Upower=zero(), base=U;
  Upower[0]=1;
  for(let exponent=137;exponent;exponent=Math.floor(exponent/2)) {
    if(exponent%2) Upower=mul(Upower,base);
    base=mul(base,base);
  }
  const P=mul(Upower,polynomial);
  // b=bar(delta)_X r, where r is the physical first-column slope.
  const b4=power((11+4*iq)*slope,4,q);
  let coefficient=0;
  for(let k=n;k>=0;k--) coefficient=mod(coefficient*b4+P[n-k]*U[k],q);
  return coefficient;
}
let modulusNorm=1n;
for(const [q,a,b,c,d] of rows) {
  if(q%8!==1 || q<=548 || a*a+b*b+c*c+d*d!==q || c%4 || d%4 ||
     mod(c-37*d-13*(a-37*b),137)!==0) throw Error('invalid quaternion witness');
  for(let j=2;j*j<=q;j++) if(q%j===0) throw Error('nonprime');
  let iq=1; while(iq*iq%q!==q-1) ++iq;
  const A=mod(a+iq*b,q), B=mod(c+iq*d,q);
  const first=A || B, second=A ? -c+iq*d : a-iq*b;
  const r=mod(second*inverse(first,q),q);
  if(!r) throw Error('horizontal witness');
  // The primary root alpha whose residue at i=iq is zero generates bar(pi).
  let alpha;
  for(let x=-Math.floor(Math.sqrt(q));x*x<=q;x++) {
    const y0=Math.sqrt(q-x*x);
    if(!Number.isInteger(y0)) continue;
    for(const y of [y0,-y0])
      if(Math.abs(x)%2===1 && !(y%2) && mod(x+y,4)===1 && mod(x+iq*y,q)===0) alpha=[x,y];
  }
  if(!alpha) throw Error('missing primary root');
  const e=sign137(q), s=sign137(alpha[0]+37*alpha[1]);
  const phi=sign137(a-37*b);
  const value=mod(e*s*phi*torsionCoefficient(q,r,iq),q);
  if (value!==q-2) throw Error('failed absolute calibration at '+q);
  modulusNorm*=BigInt(q);
}
if(modulusNorm<=2n**162n) throw Error('insufficient modulus');
console.log(rows.length+' exact prime-ideal congruences verified; product '+modulusNorm.toString());
