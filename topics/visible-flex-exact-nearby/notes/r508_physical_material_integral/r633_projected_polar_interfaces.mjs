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
function gates(side, values, bounds) {
  if (values.length !== bounds.length) throw Error("incomplete list");
  for(let i=0;i<values.length;i++) if(!values[i].lt(bounds[i])) throw Error(side+" gate "+i);
  console.log(side, JSON.stringify(bounds));
}
function cut(side,U,mean,g,qlo,qhi,D,w,c,eight,jumps) {
  [U,mean,g,qlo,qhi,D,w,c]=[U,mean,g,qlo,qhi,D,w,c].map(q);
  const eps=q(".003041408"), gap=oneMinus(eps), eD=q(".0000012");
  const a=q(".003039"), B=q(".0030945"), dhi=q("2.12"), dlo=q("2.09");
  const C=qhi.mul(dhi), K=qhi.sq().mul(c);
  const jM=B.div(oneMinus(eD).sq());
  const jX=add(B.sq(),c).div(mul(oneMinus(a),oneMinus(eD).sq()));
  const j0=q(1).div(mul(qlo,dlo,oneMinus(eD).sq(),oneMinus(eD)));
  const RX=add(B.sq(),mul(c,add(mul(2,a),a.sq()))).div(oneMinus(a).sq());
  const p=add(mul(".529",U),mul("1.002",mean),mul("4.53",g));
  const rem=add(mul(".0431",U),mul(".00027",mean),mul(".024533",g));
  const tail=rem.div(1065);
  const comm=mul(112,eps,tail).div(gap.sq());
  const t=add(mul("1.5",U),rem,comm);
  const h=add(mul(dhi.sq(),mean),mul(D,U).div(6));
  const half=U.div(2);
  const hs=mul(C,D,add(mul("1.7571",p),mul(".00296745",half).div(2)));
  const st=mul(C,add(t,half)), tt=mul(C,add(mul("1.5",U),p));
  const gm=mul(2,g,add(jX,"1.003042",mul(2,K,j0,
    add(mul(dhi.sq(),".502"),mul(D,".00296745").div(6)))));
  const frozen=mul(27,"4.0001",dhi.sq(),"1.209013e-14").div(qlo);
  const ss=add(mul(2,jM,st),mul(jX,tt),mul(2,K,j0,add(hs,h)),gm,frozen).div(gap);
  gates(side,[h,mul(D,p).div(w),mul(D,half).div(w),ss,st,tt,mul(C,p),mul(C,half)],eight);

  const dp=tail.div(gap), dt=add(rem.div(gap),comm);
  const conormal=mul(qhi,add(1,eps),D,dp).div(dlo.sq());
  const stCap=mul(C,add(mul(2,U),rem));
  const qSS=add(mul(2,jM,stCap).div(gap),mul(c,C,tail),mul(RX,tt),
                add(mul(2,K,j0,add(h,hs)),gm).div(gap));
  const jumpSS=add(qSS,mul(2,jM,C,dt),mul(jX,C,dp),
                  mul(2,K,j0,C,D,"1.7571",dp),mul(2,gm),frozen).div(gap);
  gates(side+" interface",[mul(C,dp),mul(C,dt),jumpSS,conormal],jumps);
}
if(!q(709).lt(27*27)) throw Error("invalid frozen-mode majorant");
cut("south",".000035937466","1.098486e-12",0,".99798",".99801",".000712",".0183156",1,
    ["4.270e-9","7.391e-7","6.986e-7",".000156238",".000155350",".000154277",".000040223",".000038018"],
    ["3.087e-9","3.289e-6","1.996e-6","2.381e-13"]);
cut("north",".000184206648","6.153486e-12","8.461e-14",".63428",".63471",".000128",".0097332","1.000022",
    ["3.958e-9","1.282e-6","1.212e-6",".000509174",".000506419",".000502921",".000131122",".000123934"],
    ["1.007e-8","1.0720e-5","6.355e-6","1.396e-13"]);
