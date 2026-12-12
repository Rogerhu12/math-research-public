'use strict';

// The open screw and all its signed elementary interval routines are fixed by this blob.
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const source = path.join(__dirname, 'r940_replace_the_screw_meridian_and_certify_the_initial_inward_center_hull_and_macroscopic_marks.js');
const original = fs.readFileSync(source);
const header = Buffer.from('blob ' + original.length + '\0');
const blob = crypto.createHash('sha1').update(header).update(original).digest('hex');
if (blob !== 'db36b813364ddd3025bcb01e7d66762c57003c11') throw Error('Use the physical source at c2b9b74c579dfcc6658c535cb4bcf8773f690c1e');
const {certifyChangedMeridian} = require(source);

function certifyFourFootObstruction(base, N = 98304) {
  if (N % 48) throw Error('the four stations must fall on actual integration endpoints');
  const {analytic: {evaluate, profile, logFirst}, g, terminalPeak, omega, H} = base;
  const {I, Q, one, zero, pi, add, sub, neg, mul, div, sq, scale, root, trig} = g;
  const R = Q(22,25), width = Q(9,100), h2 = sq(H), step = div(scale(pi,4),I(N));
  if (!base.defined || logFirst(evaluate(I(-.5)),h2)[0] <= 0 ||
      logFirst(evaluate(I(.25)),h2)[1] >= 0) throw Error('unqualified terminal maximum');
  function normalCenter(p,n,sign) {
    return p.map((v,k)=>add(v,mul(sign>0?R:neg(R),n[k])));
  }
  function dist2(x,y) {
    return x.reduce((sum,z,k)=>add(sum,sq(sub(z,y[k]))),zero);
  }
  function initial(n,d,s,sign) {
    const w = mul(scale(pi,4),Q(n,d)), f = evaluate(w), a = add(f.L,s), k = root(f.K);
    const cs = trig(a,true), sn = trig(a,false), nr = div(f.z,k), nz = neg(div(f.jp,k));
    return normalCenter([mul(f.j,cs),mul(f.j,sn),f.Z],[mul(nr,cs),mul(nr,sn),nz],sign);
  }
  const initialCenterDistances = [-1,1].map(sign =>
    root(dist2(initial(2,3,neg(width),sign),initial(1,8,width,sign))));
  function terminalSlope(d,w) {
    const gap = sub(sq(d.j),h2);
    const def = mul(d.K,sub(one,div(profile(d,h2),sq(omega))));
    const rad = mul(div(sq(d.j),gap),def);
    if (rad[1]<0) throw Error('inconsistent signed root');
    const v = root([Math.max(0,rad[0]),rad[1]]);
    const sg = trig(scale(sub(w,terminalPeak),.5),false);
    return sg[0]>0?v:sg[1]<0?neg(v):[-v[1],v[1]];
  }
  const stations = new Map([
    [N/16, [['minusFour',width,-1]]],
    [N/12, [['plusTwelve',width,1]]],
    [2*N/3, [['plusLate',width,1],['minusLate',neg(width),-1]]]
  ]);
  const centers = {};
  let Z=zero, U=zero;
  for (let i=0;i<=2*N/3;i++) {
    const a=scale(step,i);
    if (stations.has(i)) {
      const d=evaluate(a), gap=root(sub(sq(d.j),h2)), r=div(gap,omega),
            rp=div(mul(d.j,d.jp),mul(omega,gap)), zp=terminalSlope(d,a),
            det=mul(d.j,root(d.K)), nr=div(mul(gap,zp),det),
            nt=div(mul(H,rp),det), nz=neg(div(mul(gap,rp),det));
      for (const [key,s,sign] of stations.get(i)) {
        const theta=add(add(s,d.L),U), angle=mul(omega,theta),
              cs=trig(angle,true), sn=trig(angle,false);
        const xyz=[mul(r,cs),mul(r,sn),add(Z,mul(H,theta))];
        const normal=[sub(mul(nr,cs),mul(nt,sn)),add(mul(nr,sn),mul(nt,cs)),nz];
        centers[key]=normalCenter(xyz,normal,sign);
      }
    }
    if (i===2*N/3) break;
    const b=scale(step,i+1), w=[a[0],b[1]], d=evaluate(w), v=terminalSlope(d,w);
    Z=add(Z,mul(step,v));
    U=sub(U,mul(step,div(mul(H,v),sq(d.j))));
  }
  function weightedPair(x,y) {
    const mean=x.map((v,k)=>scale(add(v,y[k]),.5));
    const variance=scale(dist2(x,y),.25);
    const b=root(sub(scale(sq(R),4),variance));
    return {mean,variance,b};
  }
  const positive=weightedPair(centers.plusLate,centers.plusTwelve);
  const negative=weightedPair(centers.minusLate,centers.minusFour);
  const meanDistance=root(dist2(positive.mean,negative.mean));
  const violation=sub(sub(add(positive.b,negative.b),scale(R,2)),meanDistance);
  if (Math.min(...initialCenterDistances.map(v=>v[0]))<=scale(R,8)[1] ||
      violation[0]<=0) throw Error('the two closed-tube tests do not yet separate');
  return {N,radius:R,initialCenterDistances,eightR:scale(R,8),positive,negative,meanDistance,violation};
}

if (require.main===module) {
  console.log(JSON.stringify(certifyFourFootObstruction(certifyChangedMeridian(1024,128)),null,2));
}
module.exports={certifyFourFootObstruction};
