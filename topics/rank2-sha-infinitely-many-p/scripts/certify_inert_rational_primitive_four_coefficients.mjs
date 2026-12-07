// Exact finite-field checks for changes of the parameter of an invariant differential.
// Run with node certify_inert_rational_primitive_four_coefficients.mjs.
function assert(statement, message) {
  if (!statement) throw new Error(message);
}

function check(p, killFirst) {
  const q = p * p;
  const M = q - 1;
  const bound = (2 * p + 1) * M;
  const red = x => (x % p + p) % p;
  function addTerm(poly, degree, c) {
    if (degree > bound) return;
    const coefficient = red((poly.get(degree) || 0) + c);
    if (coefficient) poly.set(degree, coefficient);
    else poly.delete(degree);
  }
  function multiply(a, b) {
    const out = new Map();
    for (const [i, x] of a)
      for (const [j, y] of b)
        if (i + j <= bound) addTerm(out, i + j, x * y);
    return out;
  }
  function power(a, n) {
    let b = new Map([[0, 1]]);
    while (n) {
      if (n % 2) b = multiply(b, a);
      n = Math.floor(n / 2);
      if (n) a = multiply(a, a);
    }
    return b;
  }
  const coeff = new Map([[1,killFirst ? 0 : 2],[2,3],[3,1],[p-1,2],[p,2],[p+1,4],[2*p,1]]);
  const R = new Map([[1,1]]);
  // Invert R=Y+sum_d a_d Y^(pd) by contraction using actual formal composition.
  let y = R;
  for (let error = p; error <= p * bound; error *= p) {
    const yp = new Map([...y].map(([i,c]) => [i*p,c]).filter(([i]) => i <= bound));
    const next = new Map(R);
    for (const [d,a] of coeff) {
      if (!a) continue;
      for (const [i,c] of power(yp,d)) addTerm(next,i,-a*c);
    }
    y = next;
  }
  const z = power(y,M);
  const h = Array.from({length:2*p+2}, (_,j) => red(3*j*j+2*j+3));
  h[1] = 0;
  h[p+1] = red(-h[2]);
  let series = new Map();
  for (let j=h.length-1; j>=0; --j) {
    series = multiply(series,z);
    addTerm(series,0,h[j]);
  }
  const H = j => series.get(j*M) || 0;
  const a = coeff.get(1), b = coeff.get(p);
  // All scalars here are in F_p, so a^p=a^q=a and b^p=b.
  assert(H(2) === h[2],"H2");
  assert(H(3) === red(h[3]+2*b*h[2]),"H3");
  assert(H(p+2) === red(h[p+2]+(b+a*a)*h[p+1]+(b-2*a*a)*h[2]),"H(p+2)");
  assert(H(2*p+1) === red(h[2*p+1]+(2*b-2*a*a)*h[p+1]),"H(2p+1)");
  const B = v => v(2*p+1)+2*v(p+2)+v(3)+2*v(2);
  assert(red(B(H)-B(j=>h[j])) === red(-4*a*a*h[2]),"rank-two correction");
  console.log("p",p,"[Y^p]R",a,"four coefficients and their correction PASS");
}
for (const p of [5,7,11]) for (const killFirst of [false,true]) check(p,killFirst);
