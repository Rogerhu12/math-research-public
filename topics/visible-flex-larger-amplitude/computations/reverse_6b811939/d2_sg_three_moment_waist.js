'use strict';

// Width is a physical input. Freeze it along with the complete metric in each
// closed solve; changing it is a new waist in the exact common belt family.
function createFamily(width = 1 / 20) {
  if (!Number.isFinite(width) || width < .05 || width > .09) {
    throw new RangeError('width must belong to [.05,.09]');
  }

// phi is the positive turning angle. Planar coordinates are (y,z).
const PI = Math.PI;
const R0 = 11 / 4;
const C = 8 / 25;
const ANGLE = 3 * PI / 8;
const WIDTH = width;
const SHIFT = .19;
const CENTERS = [.24, .43, .62, .81];
const COEFF = [-1, 1 + 2 * Math.cos(SHIFT), -1 - 2 * Math.cos(SHIFT), 1];
const BUMP_WIDTH = .06;

function cutoff(x) {
  if (x <= -1) return 0;
  if (x >= 1) return 1;
  const odds = Math.exp(-Math.abs(2 * x / (1 - x * x)));
  return x >= 0 ? 1 / (1 + odds) : odds / (1 + odds);
}

function bump(x) {
  if (Math.abs(x) >= 1) return 0;
  return Math.exp(-x * x / (1 - x * x));
}

// A sample of the three-moment kernel. The theorem allows any compact bump,
// translated identically to all four centers, with absolute value <= 1.
function density(phi, amplitude = 0) {
  if (Math.abs(amplitude) > .02 || !Number.isFinite(amplitude)) {
    throw new RangeError('amplitude must belong to [-.02,.02]');
  }
  let correction = 0;
  CENTERS.forEach((x, j) => {
    correction += COEFF[j] * bump((phi - x) / BUMP_WIDTH);
  });
  return 1 + 7 * cutoff((phi - ANGLE) / WIDTH) + amplitude * correction / 3;
}

function integrate(fn, a, b, tolerance = 2e-14) {
  if (a === b) return 0;
  const stations = [a, b, ANGLE - WIDTH, ANGLE, ANGLE + WIDTH];
  for (const x of CENTERS) stations.push(x - BUMP_WIDTH, x, x + BUMP_WIDTH);
  const knots = [...new Set(stations.filter(x => x >= a && x <= b))].sort((x,y) => x-y);
  function section(l, r, fl, fm, fr, old, budget, depth) {
    const m = (l+r)/2, f1 = fn((l+m)/2), f3 = fn((m+r)/2);
    const left = (m-l)*(fl+4*f1+fm)/6, right = (r-m)*(fm+4*f3+fr)/6;
    const change = left + right - old;
    if (Math.abs(change) <= 15 * budget || depth === 0) return left+right+change/15;
    return section(l,m,fl,f1,fm,left,budget/2,depth-1) +
           section(m,r,fm,f3,fr,right,budget/2,depth-1);
  }
  let total = 0;
  for (let i=1; i<knots.length; ++i) {
    const l = knots[i-1], r = knots[i], fl = fn(l), fm = fn((l+r)/2), fr = fn(r);
    total += section(l,r,fl,fm,fr,(r-l)*(fl+4*fm+fr)/6,
                     tolerance*(r-l)/(b-a),20);
  }
  return total;
}

function quadrant(phi, amplitude = 0) {
  if (!(phi >= 0 && phi <= PI/2)) throw new RangeError('require 0 <= phi <= pi/2');
  const rho = t => density(t,amplitude);
  const coverage = integrate(rho,0,phi);
  const u = integrate(t => Math.hypot(1,C*rho(t)),0,phi);
  return {
    phi, q: coverage / R0, sigma: coverage, u, rho:rho(phi),
    omega:2*Math.atan(1/(C*rho(phi))),
    X:[0,-integrate(t=>rho(t)*Math.cos(t),0,phi),
         integrate(t=>rho(t)*Math.sin(t),phi,PI/2)],
    T:[0,-Math.cos(phi),-Math.sin(phi)],
    inward:[0,Math.sin(phi),-Math.cos(phi)]
  };
}

function waist(q,amplitude=0) {
  const phase = ((q % (2*PI)) + 2*PI) % (2*PI);
  const quadrantIndex = Math.min(3,Math.floor(phase/(PI/2)));
  const local = phase - quadrantIndex * PI/2;
  const reflected = quadrantIndex % 2 === 1;
  const target = reflected ? PI/2-local : local;
  let l=0,r=PI/2;
  if (target === 0) r=0;
  else if (target === PI/2) l=PI/2;
  else for(let i=0;i<49;++i) {
    const m=(l+r)/2;
    if(integrate(t=>density(t,amplitude),0,m)<R0*target) l=m;
    else r=m;
  }
  const base=quadrant((l+r)/2,amplitude);
  const su = Math.sign(quadrantIndex < 2 ? 1 : -1);
  const sv = quadrantIndex === 0 || quadrantIndex === 3 ? 1 : -1;
  const dq = reflected ? -1 : 1;
  const change = (vec, factor=1) => [vec[0]*factor,su*vec[1]*factor,sv*vec[2]*factor];
  const uQuarter=integrate(t=>Math.hypot(1,C*density(t,amplitude)),0,PI/2);
  return { q:phase, u:quadrantIndex*uQuarter+(reflected?uQuarter-base.u:base.u),
    rho:base.rho, kappa:1/base.rho, omega:base.omega, X:change(base.X),
    T:change(base.T,dq), inward:change(base.inward), meridian:[1,0,0] };
}

function report(amplitude=0) {
  const top=quadrant(0,amplitude), side=quadrant(PI/2,amplitude);
  const a=top.X[2], b=-side.X[1], gap=a-b, properHalfWidth=.42;
  return {amplitude,width:WIDTH,r0:R0,c:C,a,b,gap,curvatureAtLongLabel:1,
    computedQuarterLength:side.sigma,exactQuarterLength:PI*R0/2,
    shortAxisCircleRadius:8,shortAxisCenterY:8-b,
    windowWidth:8/R0*(PI/4-2*WIDTH),properHalfWidth,
    rAtHalfWidth:R0*Math.cosh(C*properHalfWidth),
    pAtHalfWidth:R0*C*Math.sinh(C*properHalfWidth),
    curvatureBound:1/.98,coldRows:[waist(0,amplitude),waist(PI/4,amplitude),waist(PI/2,amplitude)]};
}

return {density,quadrant,waist,report,C,R0,width:WIDTH};
}

const family = createFamily();
if (typeof module !== 'undefined') {
  module.exports = {...family, createFamily};
  if (typeof require !== 'undefined' && require.main === module) {
    const selected = createFamily(Number(process.argv[3] || .05));
    console.log(JSON.stringify(selected.report(Number(process.argv[2] || 0))));
  }
}
