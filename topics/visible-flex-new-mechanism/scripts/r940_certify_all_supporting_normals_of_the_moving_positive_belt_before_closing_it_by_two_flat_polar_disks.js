'use strict';

// Node 20+. The quarter profile and all parameter intervals are from commit
// 387d6ed8e0104c457d814a8b99dfd3260ccb8c7d, in the angular-speed proof.
// This certifies support by each prescribed normal of all inward centers.
// A worker may pass any half-open consecutive range of the 64 start sectors.

const PI = 3.141592653589793;
const HALF_PI = PI / 2;
const R = 1.05894;
const P_LOW = .06621;
const P_HIGH = .06627;
const BALL = .303;
const W_LOW = 1 / 3.25;
const W_HIGH = 1 / .15;
const WALL = 3.25;

function assert(condition) {
  if (!condition) throw Error('invalid directed bound');
}

function sqrt(x) {
  const y = Math.sqrt(x);
  assert(y > .5 && Math.abs(y * y - x) < 3e-15);
  return y;
}

// Only inputs between zero and pi occur. Taylor remainder below 2e-17.
function sincSmall(x) {
  const t = -x * x;
  let v = 1;
  for (let j = 10; j > 0; --j) v = 1 + t * v / ((2*j+1)*(2*j));
  return v;
}
function sin(x) {
  const u = x > HALF_PI ? PI - x : x;
  return u * sincSmall(u);
}
function sinc(x) {
  return (x < HALF_PI ? sincSmall(x) : sin(x) / x) - 5e-14;
}

// Boundaries are decimal representatives. The true breaks are within 2e-5:
// the initial endpoint W varies by <1.3e-5, its first duration by <8e-7;
// the high hold lies in (.35992,.35993); from the other end W varies by
// <.000125 and its last duration by <9e-6. These bound all intermediate
// breaks from the nearer of the two ends. All internal W levels are fixed.
const breaks = [0,.004187296253,.012221484287,.372145443015,.380179631049,
  .436846297716,.526132012002,.667041102911,.803883208174,.949716541507,
  1.117160484004,1.262993817337,1.399835922600,1.540745013509,HALF_PI];
const levels = [1/2.19601,.38,W_LOW,W_LOW,.38,1.4,2.65,4.2,5.5,W_HIGH,
  W_HIGH,5.5,4.2,2.65,1/.448575];
const speeds = [-18,-9,0,9,18,14,11,9.5,8,0,-8,-9.5,-11,-14];
const arcs = [];
for (let quarter = -3; quarter < 6; ++quarter) {
  for (let j = 0; j < speeds.length; ++j) {
    const base = quarter * HALF_PI;
    if (quarter % 2 === 0) {
      arcs.push([base+breaks[j],base+breaks[j+1],levels[j],speeds[j]]);
    } else {
      arcs.push([base+HALF_PI-breaks[j+1],base+HALF_PI-breaks[j],
                 levels[j+1],-speeds[j]]);
    }
  }
}
arcs.sort((a,b) => a[0]-b[0]);

function firstArc(x) {
  let lo = 0, hi = arcs.length;
  while (lo+1 < hi) {
    const m = (lo+hi) >> 1;
    if (arcs[m][0] <= x) lo = m;
    else hi = m;
  }
  return lo;
}

function profile(lo, hi) {
  lo -= .000020001;
  hi += .000020001;
  let low = 10, high = 0, slopeLow = 20, slopeHigh = -20;
  for (let i = firstArc(lo); i < arcs.length && arcs[i][0] <= hi; ++i) {
    const [a,b,w,s] = arcs[i];
    const u = w+s*(Math.max(lo,a)-a);
    const v = w+s*(Math.min(hi,b)-a);
    low = Math.min(low,u,v);
    high = Math.max(high,u,v);
    slopeLow = Math.min(slopeLow,s);
    slopeHigh = Math.max(slopeHigh,s);
  }
  // Covers the actual W at either variable endpoint as well as rounding.
  return [Math.max(W_LOW-1e-12,low-.00018),
          Math.min(W_HIGH+1e-12,high+.00018),slopeLow-1e-8,slopeHigh+1e-8];
}

function rates(w, t, T) {
  const a = 1/w[1]-1, b = 1/w[0]-1;
  return [1+Math.min(t*a,T*a)-1e-9,1+Math.max(t*b,T*b)+1e-9];
}

// Primitives of piecewise constant lower/upper envelopes for Q*. Arguments
// of every evaluated primitive are internal to this grid. Fewer than 295000
// binary64 additions of nonnegative terms, total below 47, cost <1.7e-9.
// The enlarged subtraction allowance is 1.1e-8 at each definite integral.
const cells = 32768;
const step = HALF_PI/cells, offset = -3*HALF_PI, count = 9*cells;
const values = [new Float64Array(count),new Float64Array(count)];
const sums = [new Float64Array(count+1),new Float64Array(count+1)];
for (let i = 0; i < count; ++i) {
  const w = profile(offset+i*step,offset+(i+1)*step);
  values[0][i] = 1/w[1]-1e-9;
  values[1][i] = 1/w[0]+1e-9;
  for (let side = 0; side <= 1; ++side) {
    sums[side][i+1] = sums[side][i]+step*values[side][i];
  }
}
function primitive(x,side) {
  const i = Math.floor((x-offset)/step);
  return sums[side][i]+(x-(offset+i*step))*values[side][i];
}

function sineIntegral(a,b,l,u,t,T,sg,n) {
  const meanStart = (a+b)/2, meanLength = (l+u)/2, w0 = profile(a,b);
  const startQ = [1/w0[1],1/w0[0]];
  let integral = 0, endChord = 0;
  for (let j = 1; j <= n; ++j) {
    const v = j/n, length = meanLength*v, end = meanStart+sg*length;
    const left = Math.min(meanStart,end), right = Math.max(meanStart,end);
    const low = primitive(right,0)-primitive(left,0)-1.1e-8;
    const high = primitive(right,1)-primitive(left,1)+1.1e-8;
    const phiLow = length+Math.min(t*(low-length),T*(low-length));
    const phiHigh = length+Math.max(t*(high-length),T*(high-length));
    const a1 = sg*l*v, a2 = sg*u*v;
    const we = profile(a+Math.min(a1,a2),b+Math.max(a1,a2));
    const endQ = [1/we[1],1/we[0]];
    const startError = T*Math.max(Math.abs(endQ[1]-startQ[0]),
                                  Math.abs(endQ[0]-startQ[1]))*(b-a)/2;
    const lengthError = v*(1+Math.max(t*(endQ[1]-1),T*(endQ[1]-1)))*(u-l)/2;
    const error = startError+lengthError+1e-9;
    const L = Math.max(0,phiLow-error), U = Math.min(PI,phiHigh+error);
    integral += (j === n ? .5 : 1)*Math.min(sin(L),sin(U));
    if (j === n) endChord = 2*sin(U/2)/l+1e-9;
  }
  // The integral of the absolute second derivative of sin(phi(v))/length
  // is at most Var(Q_t)+integral Q_t^2. A half period has Var(Q*)<12.5,
  // and integral Q_t^2 <= 3.251*pi. Use 24 for their sum.
  return [integral/(n*u)-24/(8*n*n)-1e-9,endChord];
}

function certify(a,b,l,u,t,T,sg,n) {
  const start = profile(a,b), d1 = sg*l, d2 = sg*u;
  const end = profile(a+Math.min(d1,d2),b+Math.max(d1,d2));
  const whole = profile(a+Math.min(0,d2),b+Math.max(0,d2));
  const x = rates(start,t,T), y = rates(end,t,T), g = rates(whole,t,T);
  const c0 = P_LOW/x[1], c1 = P_HIGH/x[0], e0 = P_LOW/y[1], e1 = P_HIGH/y[0];
  const w0 = sqrt(1-c1*c1), w1 = sqrt(1-c0*c0);
  const v0 = sqrt(1-e1*e1), v1 = sqrt(1-e0*e0);

  // The support gap of the original plane oval is at least
  // .324(1-cos Delta). Separate changes in azimuth and in latitude.
  const maxC = Math.max(c1,e1), minC = Math.min(c0,e0);
  const latitudeGap = 1-maxC*minC-sqrt(1-maxC*maxC)*sqrt(1-minC*minC);
  if (2*w0*(.324-BALL*v1)*sin(l*g[0]/2)**2 >
      BALL*latitudeGap+1e-10) return 1;

  // Absolute normalized difference of the two vertical normal components.
  const slopeFactor = w => Math.max(1/(t+(1-t)*w),1/(T+(1-T)*w));
  let difference = P_HIGH*T*slopeFactor(start[0])*slopeFactor(end[0])*
                   Math.max(Math.abs(whole[2]),Math.abs(whole[3]))+1e-6;
  if (l > 0) {
    difference = Math.min(difference,(Math.max(c1-e0,e1-c0)+2e-10)/l);
  }
  let low = 0, high = 0, support = 0;
  for (let j = 0; j < n; ++j) {
    const A = sg*l*j/n, B = sg*u*(j+1)/n;
    const w = n === 1 ? whole : profile(a+Math.min(A,B),b+Math.max(A,B));
    const q = n === 1 ? g : rates(w,t,T);
    const next = high+q[1]/n;
    support += (low+.5*q[0]/n)/n*sinc(Math.min(PI,u*next));
    low += q[0]/n;
    high = next;
  }
  let chord = high*sinc(Math.min(PI,l*low)/2)+1e-9;
  if (l >= .025 && n > 1) {
    const z = sineIntegral(a,b,l,u,t,T,sg,n < 20 ? 12 : n < 100 ? 30 : 96);
    support = Math.max(support,z[0]);
    chord = Math.min(chord,z[1]);
  }
  const tangential = w1*v1*chord*chord;
  const latitudinal = difference*difference*(1+((c1+e1)/(w0+v0))**2);
  if (2*R*w0*support > BALL*(tangential+latitudinal+1e-8)+1e-9) return 2;
  if (2*w0*support >
      BALL*WALL*g[1]*sqrt(1-(P_LOW/g[1])**2)+1e-9) return 3;
  return 0;
}

function main(first,stop,maxDepth=25) {
  const lengths=[0,.00004,.0003,.001,.003,.007,.014,.025,.04,.065,.1,.15,
                 .21,.29,.39,.51,.67,.86,1.08,1.34,1.64,1.96,2.30,2.65,PI+2e-15];
  const counts=[0,0,0,0];
  let visits=0, deepest=0;
  function box(a,b,l,u,t,T,sg,d) {
    ++visits;
    deepest=Math.max(deepest,d);
    let good=certify(a,b,l,u,t,T,sg,1);
    if (!good) good=certify(a,b,l,u,t,T,sg,12);
    if (!good && d>1) good=certify(a,b,l,u,t,T,sg,48);
    if (!good && u>.02 && d>6) good=certify(a,b,l,u,t,T,sg,144);
    if (good) { ++counts[good]; return; }
    if (d === maxDepth) { ++counts[0]; return; }
    const U=profile(a,b),V=profile(a+Math.min(sg*l,sg*u),b+Math.max(sg*l,sg*u));
    const sa0=Math.max(1,Math.abs(U[2]),Math.abs(U[3]))/(U[0]*U[0]);
    const sa1=Math.max(1,Math.abs(V[2]),Math.abs(V[3]))/(V[0]*V[0]);
    const scale=3.5/(.005+l),height=Math.max(Math.abs(1/U[0]-1),Math.abs(1/V[0]-1),.1);
    const as=(b-a)*(2+Math.min(scale,T*Math.max(sa0,sa1)));
    const ls=(u-l)*(2+Math.min(scale,T*sa1)+1/(.006+l));
    const ts=(T-t)*(2+height*(1+T));
    if (as >= ls && as >= ts) {
      const m=(a+b)/2;
      box(a,m,l,u,t,T,sg,d+1); box(m,b,l,u,t,T,sg,d+1);
    } else if (ls >= ts) {
      const m=(l+u)/2;
      box(a,b,l,m,t,T,sg,d+1); box(a,b,m,u,t,T,sg,d+1);
    } else {
      const m=(t+T)/2;
      box(a,b,l,u,t,m,sg,d+1); box(a,b,l,u,m,T,sg,d+1);
    }
  }
  for (let i=first;i<stop;++i) for (let j=0;j+1<lengths.length;++j) {
    for (let k=0;k<8;++k) for (const sign of [-1,1]) {
      box(PI*i/128,(PI+2e-15)*(i+1)/128,lengths[j],lengths[j+1],k/8,(k+1)/8,sign,0);
    }
  }
  return {first,stop,visits,counts,deepest};
}
if (require.main === module) {
  const result=main(Number(process.argv[2] || 0),Number(process.argv[3] || 64));
  console.log(JSON.stringify(result));
  if (result.counts[0]) process.exitCode=1;
}
module.exports={main,profile,sin};
