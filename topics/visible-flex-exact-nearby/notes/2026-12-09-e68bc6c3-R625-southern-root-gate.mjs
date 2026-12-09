// Exact positive-rational verification of R625's complete southern root gate.
// Inputs and their original physical sources are stated in R625's proof.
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

function pow(x,n){let v=Q(1);for(let k=0;k<n;k++)v=mul(v,x);return v;}
let fact=1n,elo=Q(1);
for(let k=1n;k<=10n;k++){fact*=k;elo=add(elo,R(1n,fact));}
const ehi=add(elo,R(12n,11n*11n*fact));
assert(cmp(elo,'2.71828')>0 && cmp(ehi,'2.71829')<0,'exponential series enclosure');
for(const [n,lo,hi] of [[1,'.3678','.3680'],[2,'.1353','.1354'],[3,'.0497','.0498'],[4,'.0183','.0184']]){
  assert(cmp(div(1,pow(ehi,n)),lo)>0 && cmp(div(1,pow(elo,n)),hi)<0,'exponential inverse interval '+n);
}
assert(cmp(mul(2,pow('.79',3)),1)<0 && cmp(mul(3,pow('.69',3)),1)<0 && cmp(mul(4,pow('.62',3)),1)<0,'gamma interval weights');
const zero=sub(add(sub(div(3,2),div(3,5)),div(3,16)),div(1,22));
const gammaLower=add(add(add(zero,mul('.79',sub('.3678','.1354'))),mul('.69',sub('.1353','.0498'))),mul('.62',sub('.0497','.0184')));
assert(cmp(gammaLower,'1.3')>0,'Gamma(2/3) lower bound');
assert(cmp(pow('2.29',3),12)>0,'cube root of twelve');
const c=Q('1.0766934'),C=Q('8.452729'),L=Q('158.603689');
const J=Q(16384),s0=Q('.0000115'),T=Q('.0003'),g=Q('.59058');
assert(cmp(sq(s0),prod(div(4,9),sq(Q('.7369748')),'20.35',T,T,T))<0,'original common southern optical collar');
const CH=add(C,div(L,J)),xlo=cube(mul(J,s0))[0];
const principal=prod(div(21,mul(22,'2.29')),sq(Q('1.3')),c);
const tail1=prod(div(77,15552),CH,div(1,pow(xlo,5)));
const tail2=prod(div(5,144),div(L,J),div(1,sq(xlo)));
const beta=prod(3,cube(s0)[1],g,div(1,cube(sq(J))[0]),add(2,div(g,J)),CH);
const mellin=prod('.86',div(L,J));
const gap=sub(sub(sub(sub(principal,tail1),tail2),beta),mellin);
assert(cmp(gap,'.0714')>0,'complete southern true-Jost core margin');
const result={inputs:{c:'1.0766934',C:'8.452729',L:'158.603689',J:16384,s0:'.0000115'},gamma_lower:dec(gammaLower),principal_lower:dec(principal),finite_cut_tail_upper:dec(add(tail1,tail2),true),true_beta_error_upper:dec(beta,true),Mellin_remainder_upper:dec(mellin,true),strict_negative_margin_lower:dec(gap),exact_margin_lower:gap.map(String)};
console.log(JSON.stringify(result,null,2));
