// Mixed-radix extension for the original periodic-development metric audit.
// The existing radix-2 transform performs each of the three length-128 transforms.
const twiddleCache = new Map();

function twiddles(n, inverse) {
  const key = inverse ? -n : n;
  if (twiddleCache.has(key)) return twiddleCache.get(key);
  const re = new Float64Array(n), im = new Float64Array(n);
  for (let k = 0; k < n; k++) {
    const theta = (inverse ? 2 : -2) * Math.PI * k / n;
    re[k] = Math.cos(theta);
    im[k] = Math.sin(theta);
  }
  const result = {re, im};
  twiddleCache.set(key, result);
  return result;
}

export function metricFFT(re, im, inverse, radix2) {
  const n = re.length;
  if (n !== im.length || n < 1) throw Error('Invalid audit FFT shape');
  if ((n & (n - 1)) === 0) return radix2(re, im, inverse);
  const m = n / 3;
  if (!Number.isInteger(m) || (m & (m - 1)) !== 0)
    throw Error('Metric audit FFT requires a power of two or three times a power of two');
  const rr = [], ii = [];
  for (let j = 0; j < 3; j++) {
    const r = new Float64Array(m), i = new Float64Array(m);
    for (let k = 0; k < m; k++) {
      r[k] = re[3*k+j];
      i[k] = im[3*k+j];
    }
    radix2(r, i, inverse);
    rr.push(r);
    ii.push(i);
  }
  const w = twiddles(n, inverse), scale = inverse ? 1/3 : 1;
  for (let k = 0; k < n; k++) {
    const h = k % m, t = (2*k) % n;
    re[k] = scale*(rr[0][h] + rr[1][h]*w.re[k] - ii[1][h]*w.im[k]
                  + rr[2][h]*w.re[t] - ii[2][h]*w.im[t]);
    im[k] = scale*(ii[0][h] + rr[1][h]*w.im[k] + ii[1][h]*w.re[k]
                  + rr[2][h]*w.im[t] + ii[2][h]*w.re[t]);
  }
}
