'use strict';

// Directed lower bound for half the absolute complex boundary integral on
// the short U. No platform sine, cosine or square root is used for the test.
function trig(x, odd) {
  if (Math.abs(x) > 3.142) throw Error('angle outside Taylor interval');
  let term = odd ? x : 1;
  let sum = term;
  for (let j = odd ? 3 : 2; j <= 41; j += 2) {
    term *= -x*x/((j-1)*j);
    sum += term;
  }
  return sum;
}
function boundary(s, h) {
  const a=2.23, b=1.005, H=3.25, R=a+b, r=a-b, pi=Math.PI;
  const out=2*H+pi*R, inside=2*H+pi*r;
  let p=s, tag=0;
  if (p>=out) {
    p-=out;tag++;
    if (p>=pi*b) {
      p-=pi*b;tag++;
      if (p>=inside) {p-=inside;tag++;}
    }
  }
  if (tag===1 || tag===3) {
    const angle=p/b, c=trig(angle,false), d=trig(angle,true);
    return [(tag===1?a:-a)+b*c,(tag===1?2*H-h:h)+b*d,-d,c];
  }
  const outer=tag===0, m=outer?R:r, sign=outer?1:-1;
  const t=(outer?p:inside-p)-h;
  if (t<0) return [-m,-t,0,-sign];
  if (t>pi*m) return [m,t-pi*m,0,sign];
  const c=trig(t/m,false), d=trig(t/m,true);
  return [-m*c,-m*d,sign*d,-sign*c];
}
function verify() {
  const count=524288, P=13+2*Math.PI*3.235, delta=P/count;
  let real=0, imag=0;
  for(let i=0;i<count;i++){
    const s=(i+.5)*delta;
    const x=boundary(s,3.25), y=boundary(s,.04);
    real+=x[0]*y[2]+x[1]*y[3];
    imag+=x[0]*y[3]-x[1]*y[2];
  }
  real*=delta;imag*=delta;
  // The integrand is globally 10-Lipschitz, including across its finitely
  // many C1 joins. The midpoint-sum vector error is <=10P^2/(4 count).
  // The extra 1e-6 covers floating-point evaluation; see the proof.
  const error=10*P*P/(4*count)+1e-6;
  if (!(real*real+imag*imag > (2*30.78+error+1e-7)**2)) throw Error('mixed area bound');
  return {count,P,real,imag,error,rimLower:30.78};
}
if(typeof require!=='undefined'&&require.main===module) console.log(JSON.stringify(verify()));
if(typeof module!=='undefined') module.exports={verify};