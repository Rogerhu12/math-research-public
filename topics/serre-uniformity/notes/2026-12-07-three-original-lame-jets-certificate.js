// Run in an ECMAScript 2022 runtime. All recurrence arithmetic is over Z.
function gcd(a, b) {
  while (b !== 0n) [a, b] = [b, a % b];
  return a < 0n ? -a : a;
}
function primaryJets() {
  let terms = new Map([['0,0,2,0', 1n]]);
  const result = new Map();
  function add(next, x, y, f, g, c) {
    const key = [x,y,f,g].join(',');
    next.set(key, (next.get(key) || 0n) + c);
  }
  for (let k=1; k<=27; ++k) {
    if ([3,9,27].includes(k)) {
      const a = Array(1+Math.floor((k-1)/3)).fill(0n);
      for (const [key, c] of terms) {
        const [x, y] = key.split(',').map(Number);
        a[y] += c * 12n ** BigInt(x);
      }
      while(a.length > 1 && a[a.length-1] === 0n) a.pop();
      const content = a.reduce(gcd, 0n);
      result.set(k, content === 0n ? a : a.map(c => c/content));
    }
    const next = new Map();
    for (const [key, c] of terms) {
      const [x,y,f,g] = key.split(',').map(Number);
      if (x) add(next,x-1,y+1,f+2,g,8n*BigInt(x)*c);
      if (y) add(next,x+2,y-1,f+2,g,12n*BigInt(y)*c);
      if (f) add(next,x,y,f+1,g+1,4n*BigInt(f)*c);
      if (g) add(next,x+1,y,f+3,g-1,-BigInt(g)*c);
    }
    terms = next;
  }
  return result;
}
function rem(a,b) {
  a = a.slice();
  const lc = b[b.length-1];
  let inv = 1;
  while (lc * inv % 101 !== 1) ++inv;
  while (a.length >= b.length) {
    const j = a.length - b.length, u = a[a.length-1] * inv % 101;
    for (let i=0; i<b.length; ++i) a[i+j] = (a[i+j] - b[i]*u%101 + 101)%101;
    while (a.length && a[a.length-1]===0) a.pop();
  }
  return a;
}
const jets = primaryJets();
const reduce = k => jets.get(k).map(c => Number((c % 101n + 101n) % 101n));
const p3 = reduce(3), p9 = reduce(9), p27 = reduce(27);
const r1 = rem(p27,p9), r2 = rem(p9,r1);
const output = [p3,p9,p27,r1,r2,rem(r1,r2)];
const expected = [[0],[87,14,72],[47,28,29,60,47,69,76,24,86],[89,8],[68],[]];
if (JSON.stringify(output) !== JSON.stringify(expected)) throw new Error('jet certificate mismatch');
console.log(JSON.stringify(output));
