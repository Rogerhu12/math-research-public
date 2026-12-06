/* Fourier quadrature for the exact identity in R461. The input q,p arrays
   are uniformly spaced in physical material angle over a single quadrant. */
import {readFileSync} from 'node:fs';
import {pathToFileURL} from 'node:url';

export function phaseAction(q, p, u, k) {
  const n = q.length;
  if (p.length !== n || n < 4 || Math.min(...q) <= 0) {
    throw Error('Expected two equal-length arrays with positive Q.');
  }
  const mean = a => a.reduce((x, y) => x + y, 0) / n;
  const qbar = mean(q);
  let C = 0, primitiveVariance = 0;
  // The endpoint grid omits the duplicate angle. Reflection makes Q even
  // and P odd, so the Nyquist sine coefficient contributes zero.
  for (let j = 1; j <= Math.floor((n - 1) / 2); j++) {
    let qj = 0, pj = 0;
    for (let i = 0; i < n; i++) {
      const phase = 2 * Math.PI * i * j / n;
      qj += 2 * q[i] * Math.cos(phase) / n;
      pj += 2 * p[i] * Math.sin(phase) / n;
    }
    C += pj * qj / (8 * j);
    primitiveVariance += pj * pj / (32 * j * j);
  }
  const A = qbar * mean(p.map((v, i) => v * v / q[i]));
  const B = qbar * mean(q.map(v => 1 / v)) - 1;
  return {
    qbar, C, primitiveVariance, J: C + u * primitiveVariance / 2, A, B,
    derivativeOverW: A + k * B - (u * u + k) * primitiveVariance / 2,
    pointwiseTest: (u * u + k) * Math.max(...q) / qbar
  };
}

if (process.argv[1] && import.meta.url === pathToFileURL(process.argv[1]).href) {
  const input = JSON.parse(readFileSync(process.argv[2], 'utf8'));
  const d = input.port || input;
  const result = phaseAction(d.q, d.p, d.u0, d.k0);
  console.log(JSON.stringify(result, null, 2));
}
