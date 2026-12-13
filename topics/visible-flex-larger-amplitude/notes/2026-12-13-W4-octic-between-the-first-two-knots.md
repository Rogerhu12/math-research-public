# Native interpolation between the first two W4 knots

Keep R3002's initial surface and the actual fitted endpoints at $1/3,17/48$. Write $P$ for the original background and $u$ for the affine coordinate. Take $P(t)$ plus the secant of the two full endpoint displacements from $P$, then add the stored third-level B correction from interval 20 of R2838. This last addition uses the nine cosine nodes, with both exterior rows exactly zero. At the seven interior nodes fit independent extra $(434,284,83)$ position fields and interpolate them by the same degree-eight cardinal rule. Use the moving metric relative to the actual updated initial position.

[Run 49064483878](https://github.com/Rogerhu12/math-research-public/actions/runs/49064483878), [Run 49064483878 source](https://github.com/Rogerhu12/math-research-public/commit/c56885050eaaedd07b1ebd5600ff515458e77d92), section 0, uses the ten steps of `fit` on the $p=7$ training grid. Projection onto the fixed-waist subspace was disabled. In particular the fitted coefficient functional $b^Tz$ is $-2.42915\,10^{-6}$ at node 4 and $-5.42963\,10^{-6}$ at node 3. The cross-check uses the seventeen cosine nodes. The two rows below give ordinary floating-point held-out relative spectral peaks in ppb, before and after adding the fitted fields.

Grid | $u=.5$ | $u=(1-\cos(7\pi/16))/2$
---|---:|---:
$3,.317$ | $86.6593\to .105405$ | $83.2518\to699.609$
$6,.863$ | $87.4667\to .105701$ | $84.0233\to699.614$

Thus the problem is already visible inside the first span at $t=.3417178091456653$. The fixed initial data and high-order spatial fit at individual clocks did not control the intermediate strain. No new continuous bound is inferred from these samples.

Artifact 16660505044. SHA-256 for `coupled-report.json` is `06d767343160e96f4d5969fb566c31147fbfe0c6b9b1ceefdaa0c2931ec64cd6`, and for `coupled-state.npz` is `3eff493245581a998df90b10cf83d5ab866fd6b662ac9cfeac2498d73ebb1246`.
