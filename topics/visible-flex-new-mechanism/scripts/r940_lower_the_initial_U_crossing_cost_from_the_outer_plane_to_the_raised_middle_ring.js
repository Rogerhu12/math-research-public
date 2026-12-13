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


const F = 3.28, H = 1.21, A = .62, ell = A+F/2, W = 2*H+pi*b;
const n = 1024, delta = W/n, R = B+b, J = R*pi/2;
const r = Array.from({length:n+1}, (_,k) => radius(k*delta,H));
const scales = [.97,.89,.8,.72,1,.62,.5,.36,.2,.1,.55,.59,.64,.67,.70,.75,.78,.81,.84,.87,.91,.93,.95,.99,.995,.999];
const tables = new Map(), lines = new Map();
function primitive(k, j) {
  const key = 32*k+j;
  if (tables.has(key)) return tables.get(key);
  const lambda = r[k]*scales[j], G = new Float64Array(k+1);
  for (let i = k; i > 0; --i) {
    const x = lambda/r[i];
    G[i-1] = G[i] + delta*root(Math.max(0,1-x*x));
  }
  const value = [lambda,G];
  tables.set(key,value);
  return value;
}
function leg(i) {
  if (!lines.has(i))
    lines.set(i, Float64Array.from(r, (_,j) => hypot(ell*i/n,delta*j)));
  return lines.get(i);
}
function chord(m, v) {
  const c = Math.min(m,F/2);
  const beta = Math.min(pi/2,(m-c)/R);
  const x = c+R*sin(beta);
  const z = R*(1-cos(beta))+Math.max(0,m-F/2-J);
  return hypot(x,z+radius(v,H)-R,height(v,H));
}
let count = 0, leaves = 0, minimum = 100;
function box(part,i,v,q,d) {
  const k = q+d;
  if (v > k || k*delta < H+1.30*b-1e-8) return;
  ++count;
  const span = part ? pi/2 : pi*i/(2*n);
  const m0 = part ? J+ell*i/n : J*i/n;
  const m1 = part ? J+ell*(i+d)/n : J*(i+d)/n;
  const goal = chord((m0+m1)/2,(v+d/2)*delta)+(m1-m0+delta*d)/2;
  const total = (part ? ell*i/n : 0)+r[k]*span;
  let lower = hypot(total,Math.max(0,2*q-v-d)*delta);
  for (let j = 0; j < scales.length && lower-goal <= .022; ++j) {
    const [lambda,G] = primitive(k,j);
    let first = G[0];
    if (part) {
      const D = leg(i);
      first = 100;
      for (let a = 0; a <= k; ++a) first = Math.min(first,D[a]+G[a]);
      first -= delta;
    }
    lower = Math.max(lower,first+G[Math.min(k,v+d)]-2*G[q]+lambda*span);
  }
  if (lower-goal > .022) {
    ++leaves;
    minimum = Math.min(minimum,lower-goal);
    return;
  }
  if (d === 1) throw Error('unpaid box '+[part,i,v,q]);
  for (const t of [0,d/2]) for (const y of [0,d/2]) for (const z of [0,d/2])
    box(part,i+t,v+y,q+z,d/2);
}
box(0,0,0,0,n);
box(1,0,0,0,n);
console.log(JSON.stringify({n,count,leaves,primitiveTables:tables.size,legTables:lines.size,minimum100000:Math.floor(minimum*1e5)}));
