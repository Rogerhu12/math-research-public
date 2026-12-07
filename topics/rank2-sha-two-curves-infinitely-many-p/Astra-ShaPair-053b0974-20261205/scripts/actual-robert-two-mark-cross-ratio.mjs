// Exact verification of the original two-mark cross ratio for both Gaussian choices of J.
import assert from 'node:assert/strict';

const ell = 599513, fieldI = 1095, curveD = 137;
const mod = n => ((n % ell) + ell) % ell;
function power(n, k) {
  let answer=1;
  for (n=mod(n); k; k=Math.floor(k/2), n=mod(n*n))
    if (k%2) answer=mod(answer*n);
  return answer;
}
function inverse(a) {
  assert.notEqual(mod(a),0);
  return power(a,ell-2);
}
for (let j=2;j*j<=ell;++j) assert.notEqual(ell % j,0);
assert.equal(ell,547**2+548**2);
assert.equal(mod(fieldI*fieldI),ell-1);
assert.equal(mod(-547+548*fieldI),0);
function onCurve(P) {
  return !P || mod(P[1]*P[1])===mod(mod(P[0]*P[0]-curveD**2)*P[0]);
}
function neg(P) {return P && [P[0],mod(-P[1])];}
function timesI(P) {return P && [mod(-P[0]),mod(fieldI*P[1])];}
function add(P,R) {
  if (!P) return R;
  if (!R) return P;
  const [x,y]=P, [z,t]=R;
  if (x===z && mod(y+t)===0) return null;
  const s=x===z ? mod(mod(3*x*x-curveD**2)*inverse(2*y)) : mod((t-y)*inverse(z-x));
  const xx=mod(s*s-x-z);
  return [xx,mod(s*(x-xx)-y)];
}
function mul(n,P) {
  if (n<0) return mul(-n,neg(P));
  let R=null;
  for (;n;n=Math.floor(n/2),P=add(P,P)) if(n%2) R=add(R,P);
  return R;
}
function cm(a,b,P) {return add(mul(a,P),mul(b,timesI(P)));}
const C=[305061,561178],D=[134205,459076];
assert(onCurve(C)&&onCurve(D));
assert.equal(cm(11,-4,C),null);
assert.equal(cm(11, 4,D),null);
assert.equal(mul(137,C),null);
assert.equal(mul(137,D),null);
const P=[mod(-3136*inverse(25)),mod(77112*inverse(125))];
const T=timesI([mod(-38025*inverse(289)),mod(2151240*inverse(4913))]);
assert(onCurve(P)&&onCurve(T));
assert.deepEqual(P,[527446,5413]); assert.deepEqual(T,[54067,100696]);
const marks=[add(P,T),T,add(P,neg(T)),neg(T)];
const dyadic=[236869,381939];
for (const w of dyadic) {
  const x=mod(mod(w*w)*inverse(2)), J=[x,mod(w*x)];
  assert(onCurve(J)); assert.deepEqual(mul(2,J),[0,0]);
}
assert.equal(dyadic[1],mod(fieldI*dyadic[0]));
const squares=new Set();
for(let a=1;a<137;++a) squares.add(a*a%137);
const top=dyadic.map(()=>marks.map(()=>1)), bot=dyadic.map(()=>marks.map(()=>1));
let ca=null;
for(let a=1;a<137;++a) {
  ca=add(ca,C);
  let db=null;
  for(let b=1;b<137;++b) {
    db=add(db,D);
    const shift=add(ca,db);
    const positive=(squares.has(a)===squares.has(b));
    marks.forEach((Z,j)=>{
      const V=add(Z,shift);
      if(!V || V[0]===0) return; // h_J is 1 at both poles of w.
      dyadic.forEach((w,k)=>{
        const off=mod(w*V[0]);
        let r=mod(V[1]+off), s=mod(V[1]-off);
        assert.notEqual(r*s,0);
        if(!positive) [r,s]=[s,r];
        top[k][j]=mod(top[k][j]*r); bot[k][j]=mod(bot[k][j]*s);
      });
    });
  }
}
const evaluations=top.map((row,k)=>row.map((v,j)=>mod(v*inverse(bot[k][j]))));
assert.deepEqual(evaluations,[[587892,76230,168915,508544],[25543,372631,177322,150704]]);
const ratios=evaluations.map(v=>mod(mod(v[0]*v[3])*inverse(mod(v[1]*v[2]))));
const fourth=ratios.map(z=>mod(z*z));
assert.deepEqual(ratios,[472564,572380]);assert.deepEqual(fourth,[539648,597238]);
console.log(JSON.stringify({ell,fieldI,dyadic,evaluations,ratios,fourth}));
