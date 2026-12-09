// Exact checks of the adjoint recursion over three odd finite fields.
function checkRecursion(p) {
  const mod = x => (x % p + p) % p;
  function inv(x) {
    for (let y = 1; y < p; ++y) if (mod(x*y) === 1) return y;
    throw new Error('singular coefficient');
  }
  const eye = d => Array.from({length:d}, (_,i) =>
    Array.from({length:d}, (_,j) => Number(i === j)));
  const scale = (c,a) => a.map(row => row.map(x => mod(c*x)));
  const plus = (a,b) => a.map((row,i) => row.map((x,j) => mod(x+b[i][j])));
  const minus = (a,b) => plus(a,scale(-1,b));
  const mul = (a,b) => a.map(row => b[0].map((_,j) =>
    mod(row.reduce((s,x,k)=>s+x*b[k][j],0))));
  const trace = a => mod(a.reduce((s,row,i)=>s+row[i],0));
  const same = (a,b) => a.every((row,i)=>row.every((x,j)=>x === b[i][j]));
  const det = a => mod(a[0][0]*a[1][1]-a[0][1]*a[1][0]);
  const inverse = a => scale(inv(det(a)),[[a[1][1],-a[0][1]],[-a[1][0],a[0][0]]]);
  const basis = [[[1,0],[0,-1]],[[0,1],[0,0]],[[0,0],[1,0]]];
  function onTraceless(action) {
    const cols = basis.map(v => {
      const y = action(v);
      return [y[0][0],y[0][1],y[1][0]];
    });
    return eye(3).map((_,i)=>cols.map(col=>mod(col[i])));
  }
  const Ad = a => onTraceless(v=>mul(mul(a,v),inverse(a)));
  const ad = a => onTraceless(v=>minus(mul(a,v),mul(v,a)));
  const half = inv(2), eighth = inv(8);
  let combined = eye(2), scalar = 1, bracket = scale(0,eye(3)), checks = 0;
  for (let a=0; a<5; ++a) for (let b=0; b<5; ++b)
  for (let c=0; c<5; ++c) for (let d=0; d<5; ++d) {
    const g = [[a,b],[c,d]];
    if (!det(g)) continue;
    const r = Ad(g);
    const s = mod(half*(trace(r)-1));
    const t = minus(r,Ad(inverse(g)));
    const x = scale(inv(det(g)),mul(g,g));
    if (s !== mod(half*trace(x)) || !same(t,ad(x))) throw new Error('single square');
    const ss = mod(scalar*s+eighth*trace(mul(bracket,t)));
    const bb = plus(plus(scale(scalar,t),scale(s,bracket)),
                    scale(half,minus(mul(bracket,t),mul(t,bracket))));
    combined = mul(combined,x);
    if (ss !== mod(half*trace(combined)) || !same(bb,ad(combined)))
      throw new Error('product of squares');
    scalar = ss;
    bracket = bb;
    ++checks;
  }
  return {prime:p, checks, finalTrace:trace(combined)};
}
console.log(JSON.stringify([5,13,29].map(checkRecursion)));
