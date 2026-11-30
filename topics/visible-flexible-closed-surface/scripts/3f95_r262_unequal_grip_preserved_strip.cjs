"use strict";
// Same original 48-mean metric and original held first angle on the whole flat-x eight-packet strip.
function gcd(a,b){while(b){const r=a%b;a=b;b=r;}return a<0n?-a:a}
class Rat {
  constructor(n,d=1n){if(!d)throw Error("zero denominator");const g=gcd(n,d)*(d<0n?-1n:1n);this.n=n/g;this.d=d/g}
  plus(x){return new Rat(this.n*x.d+x.n*this.d,this.d*x.d)}
  minus(x){return new Rat(this.n*x.d-x.n*this.d,this.d*x.d)}
  times(x){return new Rat(this.n*x.n,this.d*x.d)}
  over(x){return new Rat(this.n*x.d,this.d*x.n)}
  less(x){return this.n*x.d<x.n*this.d}
  number(){return Number(this.n)/Number(this.d)}
}
const q=(n,d=1)=>new Rat(BigInt(n),BigInt(d));
function proof(){
  const one=q(1),T=q(203,5000),R=q(673,1000),W=q(97,10000),rise=q(119,250),soft=q(3,200),eps=q(1,4000);
  const T2=T.times(T),S2=one.plus(R.times(R)).over(q(4)),cosLower=one.minus(T2.over(q(2)));
  // On both intervals 1/4 <= normalized rising coordinate v <= 3/4, p in [6/25,19/25].
  const pQuarter=q(1,4).minus(soft.over(q(2))).over(one.minus(soft));
  if(pQuarter.less(q(6,25))||q(1,4).less(soft))throw Error("pulse subinterval");
  const Bmin=rise.times(q(4)).times(q(6,25)).times(q(19,25));
  const d=T2.times(S2).over(q(2).times(cosLower)),b0=d.over(Bmin);
  const eta=T2.times(T2).times(S2).over(q(24));
  // |closure(1)| <= mismatch * M2, since q_y averaged across the four packets has mean B.
  const mismatch=eta.times(one.plus(d)).over(cosLower);
  const amin=one.minus(eps),amax=one.plus(eps),maxAngle=T.times(amax);
  const sincLower=one.minus(maxAngle.times(maxAngle).over(q(6)));
  const slope=amin.times(T2).times(R.times(R)).times(sincLower).over(q(4));
  const K=maxAngle.over(rise.times(one.minus(soft)).times(W));
  const curvatureAtEnd=T.times(amin).times(R).times(q(1,20).minus(q(1,48000)))
    .over(rise.times(one.minus(soft)).times(W).times(one.plus(b0)));
  // q(1,48000) = (1/20)^3 / 6.
  const spread=mismatch.over(Bmin);
  const drift=(phaseSlip)=>q(9,2).times(W).times(spread.plus(one.plus(b0).times(T).times(eps.plus(R.times(phaseSlip)))));
  if(!(q(1,3).less(Bmin)&&b0.less(q(1,1000))&&mismatch.less(eps.times(slope))&&K.less(q(894,100))&&q(299,1000).less(curvatureAtEnd)&&drift(q(1,20)).less(q(61,1000000))))throw Error("uniform gates");
  return Object.fromEntries(Object.entries({Bmin,b0,mismatch,slope,radius_K:K,third_packet_final_K_lower:curvatureAtEnd,initial_grip_drift:drift(q(0)),terminal_grip_drift:drift(q(1,20))}).map(([k,v])=>[k,v.number()]));
}
const T=.0406,R=.673,W=.0097,rise=.476,soft=.015;
const knots=[0,rise*soft,rise*(1-soft),rise,1-rise,1-rise*(1-soft),1-rise*soft,1];
function pulse(u){
  const v=Math.min(Math.min(u,1-u)/rise,1),z=v/soft,h=(1-v)/soft;
  return v<soft?soft*z**3*(1-z/2)/(1-soft):v>1-soft?(1-soft-soft*h**3*(1-h/2))/(1-soft):(v-soft/2)/(1-soft);
}
function quadrature(n) {
  if(!Number.isInteger(n)||n<2||n%2)throw Error("positive even Simpson count required");
  const a=[];for(let k=1;k<knots.length;k++){
    const lo=knots[k-1],h=(knots[k]-lo)/n;
    for(let j=0;j<=n;j++){const p=pulse(lo+h*j);a.push([p,4*p*(1-p),h*(j===0||j===n?1:j%2?4:2)/3]);}
  }return a;
}
function cosines(t,delta){return [Math.cos(t),Math.sin(t),-R*Math.sin(t+delta),-R*Math.cos(t+delta)];}
function nativeB(v,c){
  let n=0,d=0;for(const [p,q,w] of v)for(const a of c){n+=w*2*Math.sin(T*a*p/2)**2;d+=w*q*Math.cos(T*a*p)}return n/d;
}
function profile(n) {
  const v=quadrature(n),b=Array.from({length:48},(_,j)=>nativeB(v,cosines(j*Math.PI/48,0)));
  const b1=b.reduce((a,x)=>a+x,0)/48,b2=b.reduce((a,x)=>a+x*x,0)/48;
  const f=q=>Math.sqrt(1+2*b1*q+b2*q*q);
  function solve(t){
    const slip=(1-Math.cos(t))/40,c=cosines(t,slip);
    function gap(beta){let s=0;for(const [p,q,w] of v)for(let j=0;j<4;j++){
      const h=T*c[j]*p*(j?beta:1);
      // Rationalized f-1 and 1-cos prevent cancellation.
      s+=w*((2*b1*q+b2*q*q)/(f(q)+1)-f(q)*2*Math.sin(h/2)**2)/4;
    }return s;}
    let l=.99975,r=1.00025;if(gap(l)<0||gap(r)>0)throw Error("numerical bracket");
    for(let j=0;j<48;j++){const m=(l+r)/2;if(gap(m)>0)l=m;else r=m;}
    const beta=(l+r)/2;return {beta,c,gap:gap(beta)};
  }
  function jets(t,x,y){
    if(Math.abs(x)>.111||Math.abs(y)>4*W)throw Error("outside central strip");
    const {beta,c}=solve(t),sg=Math.sign(y),u=Math.min(Math.abs(y)/W,4),j=Math.min(Math.floor(u),3),s=u-j,p=pulse(s);
    const a=T*c[j]*(j?beta:1),phi=sg*a*p,ff=f(4*p*(1-p));
    function partial(j,upto){
      let yy=0,zz=0;
      for(let k=1;k<knots.length;k++){
        const lo=knots[k-1],hi=Math.min(knots[k],upto);if(hi<=lo)continue;
        const h=(hi-lo)/n,aj=T*c[j]*(j?beta:1);
        for(let i=0;i<=n;i++){const z=pulse(lo+i*h),fac=h*(i===0||i===n?1:i%2?4:2)*f(4*z*(1-z))/3;yy+=fac*Math.cos(aj*z);zz+=fac*Math.sin(aj*z);}
      }return [W*yy,W*zz];
    }
    let Y=0,Z=0;for(let k=0;k<4;k++){const r=partial(k,1);Z-=r[1]}
    for(let k=0;k<=j;k++){const r=partial(k,k===j?s:1);Y+=r[0];Z+=r[1];}
    return {P:[x,sg*Y,Z],V:[1,0,0],U:[0,ff*Math.cos(phi),ff*Math.sin(phi)],f:ff};
  }
  return {solve,jets};
}
function observe(n=32){
  const m=profile(n),p=Array.from({length:41},(_,j)=>m.solve(j*Math.PI/40));
  const f=m.jets(0,.1,2.25*W),g=m.jets(Math.PI,.1,2.25*W);
  return {subpanels:n,beta:[Math.min(...p.map(v=>v.beta)),Math.max(...p.map(v=>v.beta))],max_closure_residual:Math.max(...p.map(v=>Math.abs(v.gap))),third_packet_initial_and_terminal_tangents:[f.U,g.U],rim:m.jets(Math.PI,.1,4*W).P};
}
if(typeof module!=="undefined")module.exports={proof,profile,observe};
if(typeof require!=="undefined"&&require.main===module)console.log(JSON.stringify({exact_rational_checks:proof(),numerical_observations:[observe(16),observe(32)]}));
