'use strict';

// Run with Node. All a priori bounds below reduce to the displayed elementary
// expressions. Sample points on the circular meridian are only for inspection.
const a = 1.27, v = .45, eps = .003, slope = .46;
const start = 1.5, d = .01, reach = 1.03, maxTurn = .96, lip = .01;
const D = v / slope, T = D + 2*d, join = start + T;

function ramp(t) {
  if (t <= 0) return 0;
  if (t < 2*d) return slope*t*t/(4*d);
  if (t <= D) return slope*(t-d);
  if (t < T) return v-slope*(T-t)**2/(4*d);
  return v;
}

function primitive(t) {
  if (t <= 0) return 0;
  if (t < 2*d) return slope*t**3/(12*d);
  if (t <= D) return slope*((t-d)**2/2+d*d/6);
  if (t < T) return v*T/2-v*(T-t)+primitive(T-t);
  return v*(t-T/2);
}

function section(z) {
  const h = Math.abs(z), dir = Math.sign(z), t = h-start;
  const A = ramp(t), I = primitive(t);
  return {center: dir*(v*h-I), radius: a+eps*h*h/2+I,
          centerSpeed: v-A, radiusSpeed: dir*(eps*h+A)};
}

const end = section(join), alpha = Math.atan2(1,end.radiusSpeed);
const k0 = eps/(1+end.radiusSpeed**2)**1.5;
const hold = (alpha-d*(k0+maxTurn)/2-d*maxTurn/2)/maxTurn;
const angularLength = hold+2*d;
function turnAngle(l) {
  if (l <= d) return alpha-k0*l-(maxTurn-k0)*l*l/(2*d);
  if (l <= d+hold) return alpha-d*(k0+maxTurn)/2-maxTurn*(l-d);
  return maxTurn*Math.max(0,angularLength-l)**2/(2*d);
}

function charges() {
  const zFold = (v+2*slope*(start+d))/(2*slope+eps);
  const f = section(zFold), z0 = section(start);
  const G = (h,Ap) => {
    const s = section(h), eta = s.radiusSpeed/s.centerSpeed;
    const etaPrime = (eps+Ap+eta*Ap)/s.centerSpeed;
    return s.centerSpeed*(1-eta*eta)-s.radius*etaPrime;
  };
  const centralLower = z0.center-z0.radius*z0.radiusSpeed/z0.centerSpeed;
  const H = join+(1-Math.cos(alpha))/maxTurn+2*d;
  const X = end.center+end.radius+Math.sin(alpha)/maxTurn+2*d+lip;
  const reverseLowerH=H-2*d, reverseLowerX=X-2*d;
  return {
    radius: reach, join, end, zFold, lastFoldX: f.center-f.radius,
    rightCuspLower: centralLower, signAtStart: G(start,0),
    signAfterSoftStart: G(start+2*d,slope), offsetRegularMargin: 1-reach*(eps+2*slope),
    transverseMargin: a-reach*(1+v*v), maxSeatHeight: H,
    maxSeatHorizontalRadius: X, rawDiameterUpper: 2*Math.hypot(H,X),
    inwardBallHullUpper: 2*reach+2*Math.hypot(H-reach,X),
    oppositeInwardBallHullLower: 2*reach+2*Math.hypot(reverseLowerH+reach,reverseLowerX),
    hold
  };
}

if (require.main === module) {
  const p=charges();
  if (!(p.hold>0 && p.signAtStart>0 && p.signAfterSoftStart<0 &&
        p.lastFoldX>-.487 && p.lastFoldX<-.486 && p.rightCuspLower>.662 &&
        p.offsetRegularMargin>0 && p.transverseMargin>0 &&
        p.rawDiameterUpper<9.209863 && p.inwardBallHullUpper<10.016271 &&
        p.oppositeInwardBallHullLower>10*reach)) throw Error('geometry check failed');
  console.log(JSON.stringify(p,null,2));
}
module.exports = {ramp,primitive,section,turnAngle,charges};
