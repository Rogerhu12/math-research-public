"use strict";
// Exact arithmetic for both one-sided quadratic Gaussian twists.
function abs(a) { return a < 0n ? -a : a; }
function gcd(a,b) { a=abs(a); b=abs(b); while (b) [a,b]=[b,a%b]; return a; }
// Gaussian rationals with a single positive common denominator.
function v(a,b=0n,d=1n) {
  if (!d) throw Error("zero denominator");
  if (d<0n) return v(-a,-b,-d);
  const k=gcd(d,gcd(a,b));
  return [a/k,b/k,d/k];
}
function add([a,b,d],[r,s,t]) {
  const g=gcd(d,t);
  return v(a*(t/g)+r*(d/g), b*(t/g)+s*(d/g),d*(t/g));
}
function mul([a,b,d],[r,s,t]) { return v(a*r-b*s,a*s+b*r,d*t); }
function neg([a,b,d]) { return [-a,-b,d]; }
function conj([a,b,d]) { return [a,-b,d]; }
function inv([a,b,d]) { return v(a*d,-b*d,a*a+b*b); }
function pow(z,n) { let r=v(1n); while(n--) r=mul(r,z); return r; }
const R=10, J=5, one=v(1n), ii=v(0n,1n);
const G=Array.from({length:J},()=>v(0n));
for(let x=-R;x<=R;x++) for(let y=-R;y<=R;y++) if(x||y) {
  let t=pow(inv(v(BigInt(x),BigInt(y))),4), term=one;
  for(let j=0;j<J;j++) {term=mul(term,t);G[j]=add(G[j],term);}
}
function mod(a,n){return ((a%n)+n)%n;}
function check(b,A,B,ell,expectedCount,axis,low,high){
  const f=mul(v(-2n*BigInt(b),2n*BigInt(b)),v(BigInt(A),BigInt(B)));
  const NF=Number(f[0]*f[0]+f[1]*f[1]), bound=Number(abs(f[0])+abs(f[1]));
  const base=v(-2n,2n), ps=[one,ii,neg(one),neg(ii)];
  let root=0;while(mod(A+B*root,ell))root++;
  const squares=new Set(Array.from({length:ell-1},(_,k)=>mod((k+1)**2,ell)));
  let nall=0, coprime=0, reciprocal=v(0n), linear=v(0n);
  const moments=Array.from({length:J},()=>v(0n));
  for(let a=-bound;a<=bound;a++)for(let c=-bound;c<=bound;c++) {
    const z=v(BigInt(a),BigInt(c)), w=mul(z,inv(f));
    if([w[0],w[1]].some(t=>2n*t< -w[2] || 2n*t>=w[2])) continue;
    nall++;
    if(mod(a+c,2)===0)continue;
    const eps0=ps.find(t=>mul(add(mul(t,z),neg(one)),inv(base))[2]===1n);
    if(!eps0)throw Error("missing primary multiplier");
    const residue=mod(a+root*c,ell), N3=mod(a*a+c*c,3);
    if(!residue || (b===3 && !N3))continue;
    const ch=(squares.has(residue)?1:-1)*(b===3 && N3===2?-1:1);
    const eps=mul(v(BigInt(ch)),conj(eps0));
    coprime++;
    reciprocal=add(reciprocal,mul(eps,inv(w)));
    linear=add(linear,mul(eps,conj(w)));
    let t=mul(eps,pow(w,3));const w4=pow(w,4);
    for(let j=0;j<J;j++){moments[j]=add(moments[j],t);t=mul(t,w4);}
  }
  if(nall!==NF || coprime!==expectedCount)throw Error("bad residue count");
  let appr=add(reciprocal,neg(mul(v(22n,0n,7n),linear)));
  for(let j=0;j<J;j++)appr=add(appr,neg(mul(moments[j],G[j])));
  appr=mul(appr,inv(mul(v(4n),f)));
  if(!(1000n*appr[axis]>BigInt(low)*appr[2] &&
       1000n*appr[axis]<BigInt(high)*appr[2]))throw Error("interval failed");
  return {b,ell,NF,coprime,axis:axis===0?"real":"imaginary",
          interval:[low+"/1000",high+"/1000"]};
}
const results=[check(1,11,4,137,544,1,1500,1520),
               check(3,3,8,73,2304,0,1690,1720)];
if(typeof console!=="undefined") console.log(JSON.stringify(results));