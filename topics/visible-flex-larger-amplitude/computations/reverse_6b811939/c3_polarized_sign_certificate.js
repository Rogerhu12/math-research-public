'use strict';

// An interval of the second shoulder, common material q=0 for both endpoints.
function run() {
  const I = require('./threefold_interval_v2');
  const T = require('./c3_polarized_transfer_certificate');
  const V = T.verified(I);
  const {add, sub, mul, div, sqrt, frac, neg, out} = I;
  const n = V.num;
  const square = x => mul(x,x);
  const scalar = (v,k) => mul(v,frac(k));
  const theta = [n('1.34903842')[0], n('1.34903858')[1]];
  const scale = [n('3.10438')[0], n('3.10440')[1]];
  let cell;
  const steps = 140;
  const sol = T.verified(I, (band,i,count,y,kappa) => {
    if (band === 4 && i === 70 && count === steps) cell = {y,kappa};
  }).shoot(theta,scale,steps);
  if (!cell) throw Error('missing shoulder cell');
  const mu = div(V.north.B,sol.exactState[4]);
  const beta = mul(n('.20299755139146575'),mu);
  const {y:[p,w,r,,B,Tv],kappa} = cell;
  const Bs = mul(w,Tv), fs = scalar(mul(p,Tv),3);
  const f = div(add(mul(r,Tv),scalar(div(mul(p,B),w),8)),frac(3));
  const Bss = div(add(add(scalar(mul(kappa,mul(w,B)),8),scalar(mul(p,Bs),-9)),
                      add(scalar(mul(kappa,mul(p,f)),3),scalar(mul(w,fs),3))),r);
  const fss = sub(div(scalar(mul(p,Bss),3),w),div(scalar(mul(kappa,Bs),3),square(w)));
  function form(z) {
    const a = scalar(beta,z);
    const radial = sub(p,scalar(mul(a,Bs),3)), vertical = add(w,mul(a,fs));
    const E = add(square(radial),square(vertical)), G = square(r);
    const l = add(mul(neg(vertical),sub(neg(mul(w,kappa)),scalar(mul(a,Bss),3))),mul(radial,add(mul(p,kappa),mul(a,fss))));
    const N = add(mul(neg(vertical),add(neg(r),scalar(mul(a,B),24))),mul(radial,scalar(mul(a,f),-9)));
    const K = div(mul(l,N),mul(square(E),G));
    const H = div(add(mul(G,l),mul(E,N)),scalar(mul(mul(E,G),sqrt(E)),2));
    return {K,H};
  }
  const plus = form(1), minus = form(-1);
  if (!(plus.K[0]>0n && minus.K[0]>0n && plus.H[1]<0n && minus.H[0]>0n)) throw Error('sign certificate');
  const limits = s => ({K:out(s.K),H:out(s.H)});
  return {bits:112,steps,band:4,cell:70,materialQ:0,localNormal:'meridian cross angle',plus:limits(plus),minus:limits(minus)};
}
module.exports={run};
if(require.main===module) console.log(JSON.stringify(run()));
