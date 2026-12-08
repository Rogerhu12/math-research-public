import {I, U, add, sub, mul, div, sqrt, exp} from './2026-12-06-e68bc6c3-R487-directed-time-algebra.mjs';
import {schur, originalEdges, enumerateDyadic} from './2026-12-08-e68bc6c3-R617-effective-matching.mjs';

const sum = (...args) => args.map(I).reduce(add);
const product = (...args) => args.map(I).reduce(mul);
const ratio = (a, b) => div(I(a), I(b));
const square = a => product(a, a);
const lowerCost = (a, b) => a[1] < b[1] ? a : b;
const X = product('1.21582', '1.21582', 2150);
const Y = product('1.21582', 8827);
const south = product('1.21582', 1902);
const north = sub(Y, south);
const weightedPair = sum(square(south), product('.658', south, north), product('.104', square(north)));

function bandCuts(j, k) {
  if (typeof j !== 'number') return originalEdges(j, k);
  function leakage(n) {
    const exponent = sub(product('.000749447', n), product('.000299227', j));
    const step = exp(ratio(exponent, 8));
    let cost = I('5.13e20');
    for (let i = 0; i < 8; i++) cost = mul(cost, step);
    return product(cost, sqrt(lowerCost(U, product('.0015', n))));
  }
  const gain = n => lowerCost(I('19.349'), sum('6.922', ratio(54000, n)));
  const edges = [1, 4, 16, 64, 256, 1024, 2048].filter(n => n < k);
  for (let n = 3072; n < k; n += 1024) edges.push(n);
  edges.push(k);

  let free = leakage(1);
  let green = product('96.086', free);
  for (let i = 1; i < edges.length; i++) {
    const a = edges[i-1], shell = leakage(edges[i]);
    free = sum(free, ratio(shell, 3*a));
    green = sum(green, product(shell, lowerCost(I('96.086'), ratio(gain(a), a))));
  }
  return [
    sum(ratio(square(X), 6*k), product(X, free)),
    sum(ratio(X, 3*k), free),
    sum(product(Y, green), ratio(product(gain(k), weightedPair), 2*k))
  ];
}

export const actionEdges = bandCuts;
if (typeof process !== 'undefined' && process.argv[1]?.endsWith('R617-signed-action-shells.mjs')) {
  const table = [];
  for (const [j,k,T] of [[170000,11200,668],[172000,11200,605],[175000,12200,548],
                           [175000,12200,600],[180000,14200,495],[200000,21400,423]]) {
    const row = schur(j, k, T, 48, bandCuts, X);
    let m = BigInt(j), n = 262144n, extra = 0;
    while (m < 2n**48n) {
      extra += enumerateDyadic(m, n, T);
      m = n;
      n *= 2n;
    }
    table.push([...row, extra, j+extra]);
  }
  console.log(JSON.stringify(table));
}
