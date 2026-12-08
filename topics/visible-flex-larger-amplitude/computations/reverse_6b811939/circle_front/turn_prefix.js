'use strict';
// Fixed continuous target: theta_s=h*velocity and R_s=h*omega*sin(theta).
// Simpson integrals and cubic interpolation below evaluate that ODE numerically.
// Returned p/K use the ODE identities, not exact derivatives of the finite cubic
// interpolant. Integration/jet error bounds and refinement remain necessary.
const Shape = require('./three_gram_shape');
const {material} = require('./material');
const {develop} = require('./hard_prefix');
const {gates} = require('./circle_order');

function switchJet(x) {
  if (x <= 0) return [0, 0];
  if (x >= 1) return [1, 0];
  const a = Math.exp(-1 / x), b = Math.exp(-1 / (1-x)), v = a / (a+b);
  return [v, v * (1-v) * (1/x**2 + 1/(1-x)**2)];
}

function integral(values, ds) {
  const out = new Float64Array(values.length);
  for (let i=0; i+2<values.length; i+=2) {
    const [a,b,c] = values.slice(i,i+3);
    out[i+1] = out[i]+ds*(5*a+8*b-c)/12;
    out[i+2] = out[i]+ds*(a+4*b+c)/3;
  }
  return out;
}

function createTurn(frozen, intervals=3200) {
  if (intervals < 2 || intervals%2) throw Error('an even integration budget is required');
  const end=.462, ds=end/intervals, omega=1.28/(.88*3.4), hi=s=>Math.sqrt(frozen(s)[0]);
  const velocity=s=>3.4*(1-1.5*switchJet((s-.28)/.17)[0]);
  const rows=Array.from({length:intervals+1},(_,i)=>{const s=i*ds,h=hi(s);return {s,h,thetaPrime:h*velocity(s)};});
  const theta=integral(rows.map(x=>x.thetaPrime),ds), proper=integral(rows.map(x=>x.h),ds);
  const radiusPrime=rows.map((x,i)=>x.h*omega*Math.sin(theta[i]));
  const radius=integral(radiusPrime,ds), conformalPrime=rows.map((x,i)=>x.h/(.88+radius[i]));
  const conformal=integral(conformalPrime,ds);
  function at(s) {
    if (!(s>=0 && s<=end)) throw Error('turn coordinate outside the prescribed collar');
    const u=s/ds, i=Math.min(intervals-1,Math.floor(u)), t=u-i;
    const val=(y,a,b)=>(1+2*t)*(1-t)**2*y[i]+t*t*(3-2*t)*y[i+1]+ds*t*(1-t)*((1-t)*a-t*b);
    const th=val(theta,rows[i].thetaPrime,rows[i+1].thetaPrime), r=.88+val(radius,radiusPrime[i],radiusPrime[i+1]), h=hi(s);
    const v=velocity(s), p=omega*Math.sin(th), k=-omega*Math.cos(th)*v/r;
    const vp=-5.1*switchJet((s-.28)/.17)[1]/.17;
    return {s,proper:val(proper,rows[i].h,rows[i+1].h),tau:val(conformal,conformalPrime[i],conformalPrime[i+1]),
      r,p,K:k,K_s:-omega*(Math.cos(th)*vp/h-Math.sin(th)*v*v)/r-k*p/r,h,lapse:h/r,theta:th,velocity:v};
  }
  let l=.28,b=.45;
  for(let i=0;i<55;i++){const s=(l+b)/2;if(velocity(s)>0)l=s;else b=s;}
  const root=(l+b)/2,cut=root+3e-5;
  return {at,root,cut,end,omega};
}

function cold() {
  const {word,settings:p,prior}=Shape.design(3);
  const data=Shape.init(p.alpha,p.J,p.rad,p.S,p.Q,null,prior);
  return Shape.freezeMetric(data,word.x);
}

function run(Q=1024,steps=1040,frozen=cold(),intervals=3200,extra=3e-5) {
  const g=createTurn(frozen,intervals), waist=material({alpha:1.28}), s=g.root+extra;
  const pre=develop(waist,g,s,Q,steps,24,{samples:Math.max(1,Math.floor(steps/43))});
  return {g,waist,pre,check:gates(pre,128)};
}

module.exports={createTurn,cold,run};
if(require.main===module){
  const {g,pre,check}=run(Number(process.argv[2]||1024),Number(process.argv[3]||1040));
  console.log(JSON.stringify({cut:g.cut,tip:pre.tip,G:pre.G,minN:pre.minN,meanN:pre.nf[0],check}));
}
