// Exact comparison on the pair shell of the scale-one Enneper disk.
"use strict";

const unit = 1000n * (1n << 22n);
const shellLower = 37n * unit / 100n;
const shellUpper = 751n * unit / 1000n;
const unitFourth = unit ** 4n;

function lowerBounds(intervals) {
    const [[x0, x1], [y0, y1], [z0, z1]] = intervals;
    const sumLower = x0 + y0 + z0;
    const sumUpper = x1 + y1 + z1;
    if (sumLower > shellUpper || sumUpper < shellLower) {
        return null;
    }
    const clippedLower = sumLower < shellLower ? shellLower : sumLower;
    const clippedUpper = sumUpper > shellUpper ? shellUpper : sumUpper;
    const uLower = unit + x0 + y0;
    const uUpper = unit + x1 + y1;

    // P and Q are represented at scale unit^2. M is 625 times the
    // degree-four distance expression, still multiplied by unit^4.
    const pLower = (unit + clippedLower) ** 2n - 4n * x1 * z1;
    const qLower = (3n * uLower - z1) ** 2n + 12n * x0 * z0;
    const mLower = 625n * pLower * qLower - 6084n * unitFourth;
    const angularUpper = x1 * (uUpper - z0) ** 2n
        + y1 * (unit + clippedUpper) ** 2n;
    const squaredGap = mLower ** 2n
        - 2304n * 169n * 625n * z1 * angularUpper * unitFourth;
    return {pLower, mLower, squaredGap};
}

function prove() {
    const initialIntervals = [[0n, shellUpper], [0n, shellUpper], [0n, shellUpper]];
    const pending = [{intervals: initialIntervals, depth: 0}];
    let visited = 0;
    let certified = 0;
    let outside = 0;
    let maximumDepth = 0;
    let minimumGap = null;

    while (pending.length > 0) {
        const {intervals, depth} = pending.pop();
        visited += 1;
        const bound = lowerBounds(intervals);
        if (bound === null) {
            outside += 1;
            continue;
        }
        if (bound.pLower > 0n && bound.mLower > 0n && bound.squaredGap > 0n) {
            certified += 1;
            maximumDepth = Math.max(depth, maximumDepth);
            if (minimumGap === null || bound.squaredGap < minimumGap) {
                minimumGap = bound.squaredGap;
            }
            continue;
        }
        if (depth >= 60) {
            throw Error("Incomplete cover at the depth limit");
        }
        const widths = intervals.map(([left, right]) => right - left);
        let axis = 0;
        for (let i = 1; i < widths.length; i += 1) {
            if (widths[i] > widths[axis]) axis = i;
        }
        const [left, right] = intervals[axis];
        const middle = (left + right) / 2n;
        if (middle <= left || middle >= right) {
            throw Error("Integer grid exhausted before proving the inequality");
        }
        const low = intervals.slice();
        const high = intervals.slice();
        low[axis] = [left, middle];
        high[axis] = [middle, right];
        pending.push({intervals: low, depth: depth + 1}, {intervals: high, depth: depth + 1});
    }

    if (visited !== 2 * (certified + outside) - 1) {
        throw Error("The leaves do not form the complete binary tree");
    }
    return {
        visited, certified, outside, maximumDepth,
        minimumPositiveSquaredNumerator: String(minimumGap),
        polynomialScale: String(unit ** 8n),
        meanSquaredRadius: ["37/100", "751/1000"],
        simultaneousBallRadius: "13/25"
    };
}

console.log(JSON.stringify(prove(), null, 2));
