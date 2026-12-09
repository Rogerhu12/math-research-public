// Exact positive-rational verification of R624's complete northern root gate.
// Inputs and their original physical sources are stated in R624's proof.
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
const qlo=Q('.91952739486138'),qhi=Q('.91952739743839');
const plo=Q('.9015611125'),phi=Q('1.139416560'),p2=Q('3.363889');
const mulo=Q('2.273511263'),muhi=Q('2.273511265');
const zlo=Q('110.09525'),zhi=Q('117.807162');
function coefficient(q,p,mu){return cube(div(prod('1.5',sq(sq(mul(q,p)))),sq(mu))).map(v=>mul(div(2,3),v));}
const tlo=coefficient(qlo,plo,muhi)[0],thi=coefficient(qhi,phi,mulo)[1];
const Clo=mul(tlo,zlo),Chi=mul(thi,zhi);
const Lhi=mul(thi,add(prod(div('3.890296','.48'),qhi,phi),prod(div(4,3),zhi,div(p2,plo))));
assert(cmp(Clo,'37.84')>0,'C floor');
assert(cmp(Chi,'55.34')<0,'C ceiling');
assert(cmp(Lhi,'279.26')<0,'angular derivative');
const s0=Q('.0000038249'),T=Q('.0003');
assert(cmp(sq(s0),prod(div(4,9),sq(Q('.7369748')),'2.2447636438',T,T,T))<0,'common optical collar');
assert(cmp(mul('4.59',s0),'.5')<0,'finite beta angle');
const J=Q(355),theta=R(351n,1024n);
const p=mul(div(10,77),sq(sub(1,theta)));
const ratio=mul(p,min(J,div(prod(5,sq(theta)),mul(432,s0))));
const q0=prod('1.5',p,min(cube(mul(J,s0))[0],cube(div(mul(5,theta),216))[0]));
const g=Q('.59058');
assert(cmp(g,prod('.386',div('4.59',3)))===0n,'finite beta constant');
const fee=prod(3,cube(s0)[1],g,div(1,cube(sq(J))[0]),add(2,div(g,J)),add('55.34',div('279.26',J)));
const gap=sub(mul(sub('37.84',div('279.26',ratio)),q0),fee);
assert(cmp(gap,'.1598')>0,'complete true-Jost northern gate');
const comm=mul(add(div(div(22,7),'1.73'),div('1.71',6)),div('1.71',6));
const fractional=prod('1.3',div(1,'1.44'),div(17,60));
assert(cmp(add(comm,fractional),'.86')<0,'complete signed-D Mellin remainder');
assert(cmp(sq(Q('1.73')),3)<0 && cmp(prod('1.71','1.71','1.71'),5)>0 && cmp(prod('1.44','1.44','1.44'),3)<0,'elementary root inequalities');
const result={C_lower:dec(Clo),C_upper:dec(Chi,true),Cprime_upper:dec(Lhi,true),s0:'.0000038249',J:355,theta:'351/1024',ratio_lower:dec(ratio),q_lower:dec(q0),finite_beta_error_upper:dec(fee,true),strict_negative_margin_lower:dec(gap),Mellin_remainder_upper:dec(add(comm,fractional),true),exact_gap_fraction:gap.map(String)};
console.log(JSON.stringify(result,null,2));
