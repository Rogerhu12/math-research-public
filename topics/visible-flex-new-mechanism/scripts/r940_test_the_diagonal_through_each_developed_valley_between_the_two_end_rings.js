'use strict';

// All lengths are in the U units of the accompanying proof.
const pi = 3.141592653589793, b = 1.01, p = .017;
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


function expSeries(x) {
  let term = 1, sum = 1;
  for (let j = 1; j <= 24; ++j) { term *= x/j; sum += term; }
  return sum;
}
function test(symmetric) {
  const B = symmetric ? 2.34 : 2.04, L = symmetric ? 2.12 : 2.16;
  const u = .018, S = B+L+2*p, v = S-u, z = 2.08;
  const K = pi/(v-u);
  const w0 = -.67820 * expSeries(-.59*(z-u));
  const n = 256;
  function w(s) {
    if (symmetric) {
      const a = .528*(s-S/2);
      return (.246/.528)*(expSeries(a)-expSeries(-a))/2;
    }
    return s <= z ? -.67820*expSeries(-.59*(s-u)) : w0+.492*(s-z);
  }
  let cost = 2*u-b*(u-p)/B;
  function segment(x, y, curvature, side) {
    for (let i = 0; i < n; ++i) {
      const x0 = x+(y-x)*i/n, x1 = x+(y-x)*(i+1)/n;
      const error = symmetric ? 1e-8 : .00003;
      const f = w(x0)-error, g = w(x1)+error;
      const wMin = Math.max(0,f,-g), wMax = Math.max(-f,g);
      const minRate = symmetric ? root(.246**2+.528**2*wMin*wMin)
                              : side === 0 ? -.59*g : .49199;
      const eta = root(1-wMax*wMax);
      const hi = root(1-wMin*wMin);
      const cosMax = cos(K*(v-x1));
      const sinMin = Math.min(sin(K*(v-x0)),sin(K*(v-x1)));
      const first = (1-b*minRate*sinMin)/eta + b*curvature*Math.max(eta*cosMax,hi*cosMax);
      const second = b*Math.max(Math.abs(K+curvature*f), Math.abs(K+curvature*g));
      if (!(eta > .52 && first > .005 && minRate >= 0)) throw Error("interval");
      cost += (y-x)/n * root(first*first+second*second);
    }
  }
  segment(u,B+p,1/B,0);
  if (symmetric) segment(B+p,v,0,0);
  else { segment(B+p,z,0,0); segment(z,v,0,1); }
  const X = p+L+(B+b)*sin(1)+p*cos(1);
  const Z = B-b-(B+b)*cos(1)+p*sin(1);
  return [Math.ceil(1e5*cost),Math.floor(1e5*root(X*X+Z*Z))];
}
console.log(JSON.stringify({symmetric:test(true),asymmetric:test(false)}));