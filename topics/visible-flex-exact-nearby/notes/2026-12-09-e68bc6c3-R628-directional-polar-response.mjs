// Exact positive budgets for the nonlinear R628 cut rows.
const gcd=(a,b)=>b===0n?a:gcd(b,a%b);
class F {
  constructor(n,d=1n){if(n<0n||d<=0n)throw Error('positive arithmetic');const k=gcd(n,d);this.n=n/k;this.d=d/k;}
  add(b){return new F(this.n*b.d+b.n*this.d,this.d*b.d);}
  mul(b){return new F(this.n*b.n,this.d*b.d);}
  div(b){return new F(this.n*b.d,this.d*b.n);}
  pow(k){return new F(this.n**BigInt(k),this.d**BigInt(k));}
  le(b){return this.n*b.d<=b.n*this.d;}
}
function f(x){
  if(x instanceof F)return x;
  const [a,b='']=String(x).split('.');
  return new F(BigInt(a+b),10n**BigInt(b.length));
}
const A=(...xs)=>xs.reduce((r,x)=>r.add(f(x)),f(0));
const M=(...xs)=>xs.reduce((r,x)=>r.mul(f(x)),f(1));
const Q=(a,b)=>f(a).div(f(b)), sq=a=>f(a).pow(2);
const hi=(a,b)=>f(a).le(f(b))?f(b):f(a);
function root(x,p=2){
  const den=10n**30n, test=x.n*den**BigInt(p);
  let lo=0n,u=1n;
  while(u**BigInt(p)*x.d<test)u*=2n;
  while(u-lo>1n){const m=(u+lo)>>1n;if(m**BigInt(p)*x.d>=test)u=m;else lo=m;}
  return new F(u,den);
}
function upper(x,digits=24){
  const k=10n**BigInt(digits),i=(x.n*k+x.d-1n)/x.d;
  const s=i.toString().padStart(digits+1,'0');
  return s.slice(0,-digits)+'.'+s.slice(-digits);
}
const inputs=[
  ['south','.000026409930','.0000008754305','.0000000000001027694',
    '.000000002234805','.00000006777445','.00001209820','.0000001235159',
    '.99801','.000712','.018316','0','12294.741'],
  ['north','.000145159660','.000004790494','.0000000000005640791',
    '.00000001320773','.0000003510294','.00006517239','.0000006576566',
    '.63471','.000128','.006179','.000000000002289','486367.293']
];
const L=(u,m)=>A(M('.529',u),M('1.002',m));
function measure(row,weighted){
  const [uw,p,m,H0,H1,H2,H1w,r,D,rho,g,trace]=row.slice(1).map(f);
  const u=weighted?uw:H2,ha=weighted?H1w:H1,haa=weighted?M('1.5',uw):H2;
  const h0=weighted?Q(uw,6):H0,E1=M(3,g),E2=M(3,sq(g)),E=A(1,E1);
  const T='.00125',mu='.500802', ut=A(M(E,u),M(E1,T)),mt=A(M(E,m),M(E1,mu));
  if(!hi(ut,mt).le(f('.0005')))throw Error('fixed-scale chart');
  const fixed=M(Q('1.002',f('.998').pow(4)),
    A(M('5.304',sq(ut)),M('1.109',ut,mt),M('1.516',sq(mt))));
  const rem=A(M(E2,'1.757'),M(E1,L(A(u,M(2,g,T)),A(m,M(2,g,mu)))),
    M(E,A(L(A(M(E2,T),M(E1,u)),A(M(E2,mu),M(E1,m))),fixed)));
  const pc=A(ha,M(A(Q('.0431',3),Q('.0141','.9997')),u),
    M(A(Q('.00027',3),Q('1.001','.9997')),m),M('4.53',g),rem);
  const k=hi(p,pc),dc=A(M(E1,'3.127'),M(E,r,'2.12',A(haa,k)));
  const ss=M(rho,'2.12'),dp=M(ss,k),da=M(ss,ha);
  const dw=A(M(2,A(M(sq('2.12'),m),M(D,h0))),M(E1,A(sq('.085'),sq('.000065'))),
    M(E,A(M(2,'.085',dp),sq(dp),M(2,'.000065',da),sq(da))));
  const x=Q(dw,'4.368');if(!x.le(f('.01')))throw Error('polar inverse');
  const dD=M('.110',A(M(dc,A(1,M(2,x))),M('2.127',2,x)));
  const primitive=M(D,A(M('.233',rem),M(dD,A(pc,p))));
  const oldInput=row[0]==='south'?'.000026409929':'.000145159659';
  if(!A(sq(p),sq(H1)).le(Q(sq(oldInput),800)))throw Error('bulk normal comparison');
  return {primitive,energy:M(root(trace),primitive)};
}
const prices=inputs.map(row=>[measure(row,false),measure(row,true)]);
const two=root(A(...prices.map(a=>sq(a[0].primitive))));
const polar=M('1.26',two);
const volume=root(A(sq('.00000000001403076'),sq('.000000000002053114')));
const complete=A(volume,M('.05','.00000000001136697'),polar);
for(const i of [0,1]){
  const [a,b]=prices[i];
  console.log(inputs[i][0],'plain',upper(a.primitive),'weighted',upper(b.primitive),'energy',upper(a.energy));
  for(const j of [1,24,47,97,355]){
    const w=Q(b.primitive,f('1.01').pow(j)), v=w.le(a.primitive)?w:a.primitive;
    const hs=root(Q(v.pow(4),1+9*j*j),4);
    console.log('frequencies >=',j,'HminusHalf',upper(hs),'energy',upper(M(root(f('8.108405')),hs)));
  }
}
console.log('polar dual',upper(polar),'complete Gauss',upper(complete));
for(const [s,n] of [['.00001606','.000002200'],['.00000000001512','.000000000002416'],
  ['.00000000000000001407','.000000000000000002616'],
  ['.00000000000000000000001301','.000000000000000000000002983']]){
  console.log('terminal polar response',upper(M(s,two),42),upper(M(n,two),42));
}
const wave=[['.00000000001478312','.000000000003451635'],['.00000000002009601','.000000000004157894']];
for(const i of [0,1]){
  console.log('two polar rows on original test',i===0?1:3,
    upper(A(M(prices[0][0].primitive,wave[0][i]),M(prices[1][0].primitive,wave[1][i])),36));
}
