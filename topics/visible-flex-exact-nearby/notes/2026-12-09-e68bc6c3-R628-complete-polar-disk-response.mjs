// Rational bounds on the real R628 response throughout the two regular polar disks.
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
function upper(x,digits=24){
  const k=10n**BigInt(digits),i=(x.n*k+x.d-1n)/x.d;
  const s=i.toString().padStart(digits+1,'0');
  return s.slice(0,-digits)+'.'+s.slice(-digits);
}
const sub=(a,b)=>{a=f(a);b=f(b);return new F(a.n*b.d-b.n*a.d,a.d*b.d);};
const rows=[
  ['south','.00001209820','.0000000000001027694','.000000002234805','.00125','.000712','.01834','0'],
  ['north','.00006517239','.0000000000005640791','.00000001320773','.00021','.000128','.00975','.000000000002289']
];
const result={};
for(const [side,u,m,h0,t0,s,L,g] of rows){
  const scale=M(3,g), exp=A(1,scale);
  const U=A(M(exp,u),M(scale,t0)), mu=A(M(exp,m),M(scale,'.500802'));
  const dir=Q(A(Q(mu,sq('.998')),M('.000426',Q(U,'.998'))),'.99919716');
  const input=A(Q(U,M('.998','.989153')),M('.003000411',dir));
  const supportCut=M('1.002','2.12',A(M('1.0000012',dir),M('.000343201',input),M('.0000004128',dir)));
  const slopeA=Q(A('1.000022',sq('.007')),sq('.993'));
  const slopeB=A(1,Q('.014','.993'));
  const form=M('1.000025',hi(slopeA,slopeB),Q(2,'.909'),input);
  const H=Q(A(M('1.021',supportCut),M(A('2.145',M('3.17','1.021',sq(L))),form)),sub(1,sq(M('1.021',L))));
  const support=A(supportCut,M('1.021',sq(L),H),M('3.17',sq(L),form));
  const heightCut=A(M(sq('2.12'),mu),M(s,A(M(exp,h0),M(scale,Q(t0,6)))));
  const value=A(heightCut,M(sq(L),H)), grad=M(L,H), low=Q(H,'.9997');
  const scaled=y=>A(M(exp,y),M('3.3',scale));
  const slots=[value,grad,grad,H,H,H,low,low].map(scaled);
  if(!slots.every(x=>x.le(f('.001'))))throw Error('unclosed polar disk '+side);
  result[side]={center:upper(dir),angular:upper(input),supportCut:upper(supportCut),form:upper(form),support:upper(support),slots:slots.map(x=>upper(x,15))};
}
console.log(JSON.stringify(result));
