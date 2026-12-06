'use strict';
// All endpoints and Taylor inequalities in this calculation are rational.
function gcd(a,b){if(a<0n)a=-a;if(b<0n)b=-b;while(b){[a,b]=[b,a%b]}return a;}
class Q{
  constructor(n,d=1n){const k=gcd(n,d);this.n=n/k;this.d=d/k;if(this.d<0n){this.n=-this.n;this.d=-this.d}}
  add(b){return new Q(this.n*b.d+b.n*this.d,this.d*b.d)}
  sub(b){return new Q(this.n*b.d-b.n*this.d,this.d*b.d)}
  mul(b){return new Q(this.n*b.n,this.d*b.d)}
  div(b){return new Q(this.n*b.d,this.d*b.n)}
  lt(b){return this.n*b.d<b.n*this.d}
  num(){return Number(this.n*1000000000000n/this.d)/1e12}
}
function q(s){const [a,b]=String(s).split('.');const d=10n**BigInt((b||'').length);return new Q(BigInt(a+(b||'')),d)}
const r=q('.946345'),xi=q('.999998999999'),a=q('.30'),Umin=q('1.04'),Uz=q('1.175'),Ux=q('1.04023');
const one=q('1'),two=q('2'),alpha=q('.2445');
function series(x,start,alternating){
  if(x.lt(q('0'))||q('2').lt(x))throw Error('argument outside the proved interval');
  let term=start===1?x:one,lo=q('0'),sgn=1;
  for(let j=0;j<18;j++){
    lo=sgn===1?lo.add(term):lo.sub(term);
    const k=start+2*j;
    term=term.mul(x).mul(x).div(q((k+1)*(k+2)));
    if(alternating)sgn=-sgn;
  }
  // The next alternating term is positive; for the hyperbolic functions
  // the remaining ratios are below 4/(37*38)<1/2.
  return [lo,lo.add(alternating?term:two.mul(term))];
}
const sin=x=>series(x,1,true),cos=x=>series(x,0,true),sinh=x=>series(x,1,false);
const bmax=Uz.div(xi),gap=a.add(bmax).sub(xi.mul(a.add(Uz)));
const anglePrice=gap.mul(sinh(a.add(bmax).div(r))[1]).div(two.mul(r).mul(sinh(a.div(r))[0]).mul(sinh(xi.mul(Umin).div(r))[0]));
if(!anglePrice.lt(sin(q('.003'))[0].mul(sin(q('.003'))[0])))throw Error('angle gate');
function transverse(u){return r.mul(cos(alpha)[1].sub(cos(alpha.add(u.div(xi).div(r)))[0]))}
function spread(u){return u.div(xi).sub(r.mul(sin(alpha.add(xi.mul(u).div(r)))[0].sub(sin(alpha)[1])))}
const minus=q('8.332').sub(two.mul(transverse(Uz)));
const hx=q('3.139').add(two.mul(transverse(Ux))),hy=spread(Ux);
const squared=hx.mul(hx).add(hy.mul(hy));
if(!q('6.655').lt(minus)||!squared.lt(q('4.563').mul(q('4.563'))))throw Error('chord gate');
if(!alpha.add(Uz.div(xi).div(r)).lt(q('1.57')))throw Error('vertical angle ceases to be acute');
const a2=q('.10');
const capAngle=a2.add(bmax).sub(xi.mul(a2.add(Uz))).mul(sinh(a2.add(bmax).div(r))[1]).div(two.mul(r).mul(sinh(a2.div(r))[0]).mul(sinh(xi.mul(Umin).div(r))[0]));
if(!capAngle.lt(sin(q('.0041'))[0].mul(sin(q('.0041'))[0])))throw Error('cap direction gate');
if(!q('6.65567').lt(minus))throw Error('lower Z print bound');
console.log(JSON.stringify({sinHalfAngleSquaredUpper:anglePrice.num(),horizontalZPerPath:transverse(Uz).num(),horizontalXPerPath:transverse(Ux).num(),verticalPairSpread:hy.num(),lowerZ:minus.num(),upperXSquared:squared.num()}));
