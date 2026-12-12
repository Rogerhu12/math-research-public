'use strict';

function dot(a, b) {
    return a.reduce((sum, x, i) => sum + x * b[i], 0);
}

function solveThree(matrix, rhs) {
    const a = matrix.map((row, i) => [...row, rhs[i]]);
    for (let i = 0; i < 3; i++) {
        let pivot = i;
        for (let j = i + 1; j < 3; j++)
            if (Math.abs(a[j][i]) > Math.abs(a[pivot][i])) pivot = j;
        [a[pivot], a[i]] = [a[i], a[pivot]];
        const d = a[i][i];
        if (!(Math.abs(d) > 1.e-20)) throw Error('degenerate regularized normal Hessian');
        for (let k = i; k < 4; k++) a[i][k] /= d;
        for (let j = 0; j < 3; j++) {
            if (j === i) continue;
            const scale = a[j][i];
            for (let k = i; k < 4; k++) a[j][k] -= scale * a[i][k];
        }
    }
    return a.map(row => row[3]);
}

// Each input center is {id, xyz}. Opposite groups use the same original orientation.
function priceProbe(positive, negative, probe, radius, tolerance = .0001) {
    const sets = [positive, negative].map((centers, k) => {
        const sign = k ? -1 : 1;
        return centers.map(({id, xyz}) => {
            const u = xyz.map((x, i) => sign * (x - probe[i]));
            return {id, u, q: 4 * radius ** 2 - dot(u, u)};
        }).filter(p => p.q > 0);
    });
    if (sets.some(set => !set.length)) return {tested: false};

    function price(n, temperature, barrier, curvature) {
        const gap = 1 - dot(n, n);
        if (gap <= 0) return {value: Infinity};
        const gradient = [0, 0, 0];
        const hessian = Array.from({length: 3}, () => [0, 0, 0]);
        const support = [];
        let value = 0;
        let intercept = 0;
        for (const set of sets) {
            const rows = set.map(p => {
                const z = dot(n, p.u);
                const d = Math.sqrt(z*z + p.q);
                return {p, z, value: d-z, slope: 1-z/d, second: p.q/d**3};
            });
            const maximum = Math.max(...rows.map(row => row.value));
            const raw = rows.map(row => Math.exp((row.value-maximum)/temperature));
            const total = raw.reduce((a, b) => a+b, 0);
            value += maximum + temperature*Math.log(total);
            const direction = [0, 0, 0];
            const weights = [];
            for (let j = 0; j < rows.length; j++) {
                const {p, z, value: h, slope, second} = rows[j];
                const w = raw[j]/total;
                intercept += w*(h+slope*z);
                if (w > 1.e-9) weights.push({id: p.id, probability: w, slope});
                for (let a = 0; a < 3; a++) {
                    direction[a] -= w*slope*p.u[a];
                    if (curvature) for (let b = 0; b < 3; b++)
                        hessian[a][b] += w*(second+slope*slope/temperature)*p.u[a]*p.u[b];
                }
            }
            support.push(weights);
            for (let a = 0; a < 3; a++) {
                gradient[a] += direction[a];
                if (curvature) for (let b = 0; b < 3; b++)
                    hessian[a][b] -= direction[a]*direction[b]/temperature;
            }
        }
        const lower = intercept - Math.hypot(...gradient);
        value -= barrier*Math.log(gap);
        for (let a = 0; a < 3; a++) {
            gradient[a] += 2*barrier*n[a]/gap;
            for (let b = 0; b < 3; b++)
                hessian[a][b] += barrier*(2*(a===b)/gap+4*n[a]*n[b]/gap**2);
        }
        return {value, lower, support, gradient, hessian};
    }

    let n = [0, 0, 0];
    for (const t of [.1, .02, .004, .001, tolerance]) {
        for (let i = 0; i < 45; i++) {
            const old = price(n, t, t/5, true);
            const step = solveThree(old.hessian, old.gradient);
            const decrease = dot(old.gradient, step);
            if (decrease < 1.e-15) break;
            let accepted = false;
            for (let j = 0; j < 45; j++) {
                const scale = 2**(-j);
                const trial = n.map((x, k) => x-scale*step[k]);
                if (price(trial, t, t/5, false).value <= old.value-.05*scale*decrease) {
                    n = trial;
                    accepted = true;
                    break;
                }
            }
            if (!accepted) break;
        }
    }
    const result = price(n, tolerance, tolerance/5, true);
    // Lower is for the full floating point weights. After deleting/rounding any
    // weights, use the exact two-group mass normalization and recheck the dual.
    return {tested: true, normalRelaxation: n, lower: result.lower,
            excess: result.lower-2*radius, approximateSupport: result.support};
}

module.exports = {priceProbe};
