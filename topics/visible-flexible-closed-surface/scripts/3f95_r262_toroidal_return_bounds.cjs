'use strict';
// Exact scalar claims in the R351 toroidal return proof. Decimal arguments are rational.
function q(s) {
  s=String(s); const neg=s.startsWith('-'); if(neg)s=s.slice(1);
  const [a,b='']=s.split('.'); return [(neg?-1n:1n)*BigInt((a||'0')+b),10n**BigInt(b.length)];
}
const add=(a,b)=>[a[0]*b[1]+b[0]*a[1],a[1]*b[1]];
const sub=(a,b)=>add(a,[-b[0],b[1]]);
const mul=(a,b)=>[a[0]*b[0],a[1]*b[1]];
const div=(a,b)=>{if(b[0]<=0n)throw Error('nonpositive denominator');return [a[0]*b[1],a[1]*b[0]]};
const sq=a=>mul(a,a), gt=(a,b)=>a[0]*b[1]>b[0]*a[1];
const checks=[];function check(k,v){if(!v)throw Error(k);checks.push(k)}
const A=q('.90295047326479'),B=q('1.10340656690'),dx=q('.020985'),tilt=q('.25'),slope=q('.404');
const r=q('.115'),one=q('1'),rho=sub(A,dx),flat=q('.020164'),arm=sub(A,flat);
const support=sub(sub(A,mul(q('2'),dx)),mul(B,tilt));
check('R351 center rho>.881965',gt(rho,q('.881965')));
check('R351 original transverse support>.54252',gt(sq(support),mul(sq(q('.54252')),add(one,sq(slope)))));
check('all complete arm radii>.88278647',gt(arm,q('.88278647')));
check('low return rho<=.65 has arm distance>2r',gt(sub(arm,q('.65')),mul(q('2'),r)));
const t=q('.4');
for(const [tag,b,R,central] of [['narrow',q('.375'),q('.5'),q('.23495')],['wide',q('.45'),q('.6'),q('.17344')]]){
  const w=sub(R,b),hi=add(b,mul(q('2'),mul(t,sq(t)))),D=mul(support,sub(one,div(R,rho)));
  check(tag+' central W above printed lower',gt(D,q('0'))&&gt(sq(D),mul(sq(central),add(one,sq(slope)))));
  check(tag+' offsets stay in rho>R/2',gt(sub(b,r),div(R,q('2'))));
  check(tag+' inner W>r',gt(w,r));
  // Numerator minus w*(1+18t^4)=t^2(1.26+4t-18w*t^2).
  check(tag+' complete return W>=R-b',gt(q('1.26'),mul(q('18'),mul(w,sq(t)))));
  check(tag+' meridian curvature<=4.8<1/r',gt(one,mul(r,q('4.8'))));
  check(tag+' parallel curvature<=1/b<1/r',gt(b,r));
  check(tag+' all physical return norm<1.515',gt(sq(q('1.515')),add(sq(hi),sq(q('1.4')))));
  check(tag+' actual mixed size<3.218',gt(sq(q('3.218')),add(sq(add(q('2.194'),hi)),sq(q('1.633')))));
  // Optional true noncircular vertical sleeve. alpha=u+.005*sin(3u); P/sqrt(3)<1.21.
  const eps=q('.005'),disp=mul(q('1.21'),mul(b,eps)),rot=add(eps,mul(q('2'),div(disp,b)));
  const cos=sub(one,div(sq(rot),q('2'))),wmin=mul(sub(w,disp),cos);
  check(tag+' noncircular inner W>.122',gt(wmin,q('.122')));
  check(tag+' noncircular rho clears axis-offset budget',gt(sub(sub(b,disp),r),div(R,q('2'))));
  check(tag+' noncircular curvature<1/r',gt(b,mul(r,add(one,mul(q('3'),eps)))));
}
console.log(JSON.stringify({passed:checks.length,all:checks}));
