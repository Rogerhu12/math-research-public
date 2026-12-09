// Exact rational verification of R627's Wronskian envelope and conditional parent gate.
// The parent mass is an acceptance condition, not a measured R607 output.
const gcd=(a,b)=>{a=a<0n?-a:a;while(b){const c=a%b;a=b;b=c;}return a;};
function R(n,d=1n){if(d<0n){n=-n;d=-d;}const g=gcd(n,d);return [n/g,d/g];}
function Q(x){if(Array.isArray(x))return x;const s=String(x),neg=s.startsWith('-'),v=neg?s.slice(1):s,ab=v.split('.');return R(BigInt((ab[0]||'0')+(ab[1]||''))*(neg?-1n:1n),10n**BigInt((ab[1]||'').length));}
const add=(a,b)=>{a=Q(a);b=Q(b);return R(a[0]*b[1]+b[0]*a[1],a[1]*b[1]);};
const sub=(a,b)=>{b=Q(b);return add(a,[-b[0],b[1]]);};
const mul=(a,b)=>{a=Q(a);b=Q(b);return R(a[0]*b[0],a[1]*b[1]);};
const div=(a,b)=>{a=Q(a);b=Q(b);if(!b[0])throw Error('zero denominator');return R(a[0]*b[1],a[1]*b[0]);};
const cmp=(a,b)=>{a=Q(a);b=Q(b);return a[0]*b[1]-b[0]*a[1];};
const min=(a,b)=>cmp(a,b)<=0?Q(a):Q(b),sq=a=>mul(a,a);
const prod=(...a)=>a.reduce(mul,Q(1));
function cube(x){
  x=Q(x);if(x[0]<0n)throw Error('negative cube input');
  const d=10n**18n,n=x[0]*d*d*d;let lo=0n,hi=1n;
  while(hi*hi*hi*x[1]<=n)hi*=2n;
  while(hi-lo>1n){const m=(hi+lo)/2n;if(m*m*m*x[1]<=n)lo=m;else hi=m;}
  return [R(lo,d),R(lo*lo*lo*x[1]===n?lo:lo+1n,d)];
}
function assert(v,label){if(!v)throw Error(label);}
function dec(a,up=false){
  a=Q(a);assert(a[0]>=0n,'positive displayed bound');
  const S=10n**12n,z=a[0]*S,n=up?(z+a[1]-1n)/a[1]:z/a[1];
  const s=n.toString().padStart(13,'0');return s.slice(0,-12)+'.'+s.slice(-12);
}


const omega=Q('4.59'),jmin=Q(355);
const b=add(1,div(5,mul(36,add(1,div(mul(3,jmin),omega)))));
const wRatio=prod(2,sq(b),add(3,div(omega,mul(6,jmin))));
assert(cmp(wRatio,'6.012')<0,'actual Wronskian upper envelope at all j>=355');
const a=Q('.00028'),L=Q(10000),J=Q(80000),mass=Q(250000),d0=Q('.63');
assert(cmp(mul(2,mul(a,J)),1)>0,'weighted diagonal envelope is decreasing');
const decay=sub(mul(mul(2,a),add(sub(J,L),1)),div(mass,mul(6,L)));
assert(cmp(decay,0)>0,'positive exponential decay');
let term=Q(1),series=Q(1);
for(let k=1;k<=160;k++){term=div(mul(term,decay),k);series=add(series,term);}
const pref=div(prod('.5','6.012',J,sq(mass)),prod(d0,6,L));
const bound=div(pref,series);
assert(cmp(bound,'.000243')<0,'two-return conditional bound');
const gammaBound=mul(bound,'1.733');
assert(cmp(sq(Q('1.733')),3)>0,'sqrt(3) endpoint envelope');
assert(cmp(gammaBound,'.000420')<0,'original two Gamma factors conditional bound');
console.log(JSON.stringify({scope:'conditional on both full analytic parent L1 norms <=250000 at a=.00028; not a measured current gate',W_over_j_upper:dec(wRatio,true),a:'.00028',L:10000,J:80000,parent_mass:250000,decay_lower:dec(decay),two_halfweight_error_upper:dec(bound,true),with_both_Gamma_maps_upper:dec(gammaBound,true)},null,2));
