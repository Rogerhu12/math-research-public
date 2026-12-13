'use strict';

// All lengths are in the U units of the accompanying proof.
const pi = 3.141592653589793, b = .55, B = 1.10;
function root(x) {
  if (!(x >= 0 && x < 4096)) throw Error('radicand');
  let a = 0, b = 64;
  for (let i = 0; i < 34; ++i) {
    const c = (a + b) / 2;
    if (c * c <= x) a = c;
    else b = c;
  }
  return a;
}
function trig(x, m) {
  if (!(x >= -1e-9 && x <= pi + 1e-9)) throw Error('angle');
  let term = m ? x : 1, y = term;
  for (let i = 2 + m; i <= 24 + m; i += 2) {
    term *= -x * x / (i * (i - 1));
    y += term;
  }
  return y;
}
const sin = x => trig(x, 1), cos = x => trig(x, 0);


function hypot(x, y, z = 0) { return root(x*x + y*y + z*z); }
function clip(t) { return Math.max(0, Math.min(pi, t)); }
function radius(w, H) { return B + b * cos(clip((w - H) / b)); }
function height(w, H) {
  return Math.min(w, H, 2 * H + pi*b - w) + b * sin(clip((w - H) / b));
}

function shortRoutes() {
  const F = 3.225, A0 = .045, H1 = .96, A1 = .62;
  const c0 = F/2+B+b;
  const mid0 = hypot(c0, B+A0+b*cos(2.7), b*sin(2.7));
  const half0 = hypot(A0 + F/2, 2.7*b) + pi/2*(B+b*cos(2.7));
  if (!(half0 < 3.173 && mid0 > 3.33 && 2*c0 > 6.52)) throw Error('first route');
  const w = [1.292,1.725,1.955,2.086,2.165,2.212,2.234,2.235,2.215];
  const s = 1.556, t = (s - A1)/(B+b);
  const mid1 = hypot(F/2+(B+b)*cos(t), B-(B+b)*sin(t)+radius(w[8],H1)-B, height(w[8],H1));
  let upper = hypot(A1+F/2-s,w[0]);
  for (let i = 0; i < 8; ++i) for (let j = 0; j < 16; ++j) {
    const d = (w[i+1]-w[i])/16, a = w[i]+d*j;
    upper += hypot(d, pi/256*radius(Math.min(a,a+d),H1));
  }
  if (!(upper < 3.279 && mid1 > 3.307)) throw Error('second route');
  return [Math.ceil(half0*1e5), Math.floor(mid0*1e5), Math.ceil(upper*1e5), Math.floor(mid1*1e5)];
}

const old = shortRoutes();
const A = .62, H = 1.21, F = 3.28, ell = A + F/2, n = 1024;
const W = 2*H + pi*b, mesh = W/n;
const R = Array.from({length: 2*n+1}, (_, i) => radius(i*mesh/2, H));
const Y = R.map((_, i) => height(i*mesh/2, H));
const multipliers = [1,.92,.70,.50], tables = new Map();
function primitive(k, j) {
  const key = 4*k+j;
  if (tables.has(key)) return tables.get(key);
  const lambda = R[2*k]*multipliers[j];
  const G = new Float64Array(k+1);
  for (let r = k-1; r >= 0; --r) {
    const x = lambda/R[2*r+2];
    G[r] = G[r+1] + mesh*root(Math.max(0,1-x*x));
  }
  const value = [lambda,G];
  tables.set(key,value);
  return value;
}
const straight = Array.from({length:n+1}, (_, i) => hypot(ell,i*mesh));
let boxes = 0, leaves = 0, least = 100;
function visit(u, v, q, d) {
  if (v > q+d) return;
  ++boxes;
  const i = 2*u+d, j = 2*v+d;
  const goal = hypot(F/2+R[i], A+R[j], Y[i]-Y[j]) + d*mesh;
  let lower = hypot(ell+pi/2*R[2*(q+d)],mesh*Math.max(0,2*q-u-v-2*d,u-v-d));
  for (let m = 0; m < 4 && lower-goal <= .0205; ++m) {
    const [lambda,G] = primitive(q+d,m);
    let leg = 100;
    for (let k = 0; k <= q+d; ++k) leg = Math.min(leg, straight[Math.max(0,u-k,k-u-d)]+G[k]);
    lower = Math.max(lower, leg-mesh+G[Math.min(v+d,q+d)]-2*G[q]+lambda*pi/2);
  }
  if (lower-goal > .0205) {
    ++leaves;
    least = Math.min(least,lower-goal);
    return;
  }
  if (d === 1) throw Error('unpaid box '+[u,v,q]);
  for (const a of [0,d/2]) for (const b of [0,d/2]) for (const c of [0,d/2]) visit(u+a,v+b,q+c,d/2);
}
visit(0,0,0,n);
let opposite = 100;
for (let i = 0; i <= n; i += 8) for (let j = 0; j <= n; j += 8) {
  const chord = hypot(F/2+R[2*i], A+R[2*j], Y[2*i]+Y[2*j]);
  opposite = Math.min(opposite, hypot(ell+pi*b/2,(2*n-i-j)*mesh)-chord);
  for (let r = Math.max(i,j); r <= n; r += 8) {
    const val = hypot(ell+pi*R[2*r]/2,(2*r-Math.abs(i-j))*mesh);
    opposite = Math.min(opposite,val-chord);
  }
}
if (!(opposite > .26)) throw Error('opposite sides');
console.log(JSON.stringify({
  old,n,boxes,leaves,tables:tables.size,minimum100000:Math.floor(1e5*least),
  oppositeGrid100000:Math.floor(1e5*opposite)
}));