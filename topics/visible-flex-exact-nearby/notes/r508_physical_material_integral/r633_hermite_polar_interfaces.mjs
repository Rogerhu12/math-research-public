// Exact outward gates for both one-sided annular cuts of the selected R633 response.
function gcd(a, b) {
  a = a < 0n ? -a : a;
  while (b) [a, b] = [b, a % b];
  return a;
}
class Rational {
  constructor(n, d = 1n) {
    if (d <= 0n) throw Error("positive denominator required");
    const g = gcd(n,d);
    this.n = n/g;
    this.d = d/g;
  }
  add(x) { x=q(x); return new Rational(this.n*x.d+x.n*this.d,this.d*x.d); }
  sub(x) { x=q(x); return new Rational(this.n*x.d-x.n*this.d,this.d*x.d); }
  mul(x) { x=q(x); return new Rational(this.n*x.n,this.d*x.d); }
  div(x) { x=q(x); if(x.n<=0n) throw Error("nonpositive divisor"); return new Rational(this.n*x.d,this.d*x.n); }
  sq() { return this.mul(this); }
  lt(x) { x=q(x); return this.n*x.d<x.n*this.d; }
}
function q(x) {
  if (x instanceof Rational) return x;
  const match=/^(\d*)(?:\.(\d+))?(?:e-(\d+))?$/.exec(String(x));
  if(!match || !(match[1] || match[2])) throw Error("invalid unsigned decimal");
  const digits=(match[1]||"0")+(match[2]||"");
  return new Rational(BigInt(digits),10n**BigInt((match[2]||"").length+Number(match[3]||0)));
}
const add=(...x)=>x.reduce((a,b)=>a.add(b),q(0));
const mul=(...x)=>x.reduce((a,b)=>a.mul(b),q(1));
const oneMinus=x=>q(1).sub(x);
// Real derivative losses for full width 1.01^j and half width 1.01^(j/2).
const tests=[[1,1,112],[2,1,50000],[1,2,224],[2,2,200000]];
for (const [k,den,bound] of tests) {
  let numW=1n, denW=1n;
  for(let j=0n;j<=2048n;j++) {
    if((3n*j)**BigInt(k*den)*denW>=BigInt(bound)**BigInt(den)*numW)
      throw Error("Fourier derivative loss");
    numW*=101n;denW*=100n;
  }
  if(100n*2049n**BigInt(k*den)>=101n*2048n**BigInt(k*den)) throw Error("nondecreasing tail");
}
if(101n**96n*1000n>=2626n*100n**96n || 101n**177n>=6n*100n**177n ||
   !q("1.000012").div(".381").lt("2.626") ||
   !q("290.0003").div("289.997").lt("1.000012")) throw Error("original high-to-weighted observation");
const e=q(".001"), frame=q("1.002005");
// For 0<=x<=.002, e^x <= 1/(1-x); no transcendental rounding.
if(!q(1).div(oneMinus(mul(2,e))).lt(frame) || !e.lt(q(".031623").sq())) throw Error("collar envelope");
function cap(name,d0,d1,ss,conormal,w,old,bounds) {
  [d0,d1,ss,conormal,w,old]=[d0,d1,ss,conormal,w,old].map(q);
  const a0=add(ss,d0);
  const slope=[d0,d1,mul(50000,"2.626",d0)];
  const accel=[a0,mul(224,6,a0),mul(200000,6,a0)];
  const f=slope.map((x,j)=>add(mul(".4",e,x),mul(".05",e.sq(),accel[j])));
  const t=slope.map((x,j)=>add(mul(2,x),mul(".25",e,accel[j])));
  const tt=add(mul(12,d0).div(e),mul(2,a0));
  const jets=[mul(w.sq(),f[0]),mul(w,frame,t[0]),mul(w,frame,f[1]),
    mul(frame,add(tt,t[0])),mul(frame,add(t[1],f[1])),mul(frame,add(f[2],t[0])),
    mul(frame,t[0]),mul(frame,f[1])];
  const grad=mul(".031623",w.sq(),add(t[0],f[1]));
  const value=mul(".031623",w.sq(),w,f[0]);
  const d=q("2.087"), curv=q("1.021");
  const volume=add(mul(curv,grad).div(d.sq()),mul(2,curv.sq(),value).div(mul(d.sq(),d)));
  const weak=add(volume,conormal.div(32));
  for(const f of jets) if(!add(old,f).lt(bounds[0])) throw Error(name+" strong");
  if(!volume.lt(bounds[1]) || !weak.lt(bounds[2])) throw Error(name+" weak");
  console.log(name, JSON.stringify(bounds));
  return weak;
}
if(!q(".000712").div(mul(".99798","2.09")).lt(q(".0185").sq()) ||
   !q(".000128").div(mul(".63428","2.09")).lt(q(".00985").sq()) ||
   !q(1024).lt(1065)) throw Error("cut scales");
const south=cap("south","3.087e-9","3.289e-6","1.996e-6","2.381e-13",".0185",".000172522375",
  [".000213654","2.062e-14","2.806e-14"]);
const north=cap("north","1.007e-8","1.0720e-5","6.355e-6","1.396e-13",".00985",".000560988651",
  [".000694849","1.903e-14","2.339e-14"]);
if(!add(south.sq(),north.sq()).lt(q("3.654e-14").sq())) throw Error("joint residual");
console.log("two-collar Hilbert dual <3.654e-14");
