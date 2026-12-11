# Temporal interpolation of whole-sphere corrections on one fixed metric

The spatial corrections at separate times of the R2118 sphere reach sub-ppm three-component errors on their test grids. Ordinary cubic interpolation of their Cartesian coefficients gives a much larger error between those times. Both full-time tests finished with the original first form, pole and seam charts, and material labels held fixed.

| Spatial spline panels | Additional fitted times | Largest error on dense space at audited times (ppm) | Largest sampled error on the continuous-time test grid (ppm) | Time envelope on that grid (ppm) |
|---|---:|---:|---:|---:|
| 60, 38, 27 | 6 | 15.83463 | 15.78569 | 15.78628 |
| 84, 54, 37 | 12 | 18.14247 | 18.25967 | 18.26020 |

Both rows start with zero displacement at $t=0$ and use the saved controls at $t=13/32,1$ from run 48834995160. The first row adds $1/8,1/4,3/4,19/32,29/32,1/32$. The second also adds $1/2,3/16,5/16,7/8,11/16,31/32$. Each new time has four weighted Gauss–Newton steps against the two-dimensional initial Gram matrix. The Sobolev derivatives and nonlinear checks use components in an initial-metric orthonormal frame. Every coordinate uses the same natural cubic in time through its returned controls. The spatial spline basis enforces both seam jets, the waist reflection and the Cartesian polar two-jet.

On the denser spatial panels, at $t=13/32$ the independent-grid residual is 0.116645 ppm and at $t=1$ it is 0.049769 ppm. Between $1/32$ and $1/8$ the new fine motion reaches 18.25966 ppm close to $t=0.07736$, on the waist near $q=0.28170$. In the coarse motion, the interval $[3/4,29/32]$ reaches 15.78569 ppm on the shoulder close to the waist. The original R2118 metric and geometry certificate remains available for the original motion. These values concern the newly interpolated displacement fields.

## Time audit

Fix one sampled material point. On each interval split at all correction knots and the two original rational-time junctions, the frame numerator has degree at most 28 and the positive denominator has degree 25. Write the signed matrix residual as $P/d$ in ppm, where $P$ has degree at most 56 and $d$ is the squared denominator. Use the affine cosine coordinate on the interval. A 57-node cosine transform supplies coefficients $P_j,d_j$. Set $A=\sum j^2\|P_j\|_{\rm op}$ and $B=\sum j^2|d_j|$. On a cosine-angle subinterval of length $h$, use the two endpoint matrix norms after division to form their maximum $M$. Linear interpolation of $P$ and $d$ gives
$$
 \sup\|P/d\|_{\rm op}\ \leq\ M+\frac{h^2(A+MB)}{8d_{\min}} .
$$
A lower bound for $d_{\min}$ is the larger of the original slab minimum Bernstein weight squared and the smaller endpoint denominator minus $h^2B/8$. The final subdivision has 384 equal cosine-angle subintervals. The table evaluates this analytical inequality with floating-point coefficients at the declared angular and radial nodes. It does not supply interval-rounded coefficients, a spatial enclosure, or an improvement to the R2118 uniform bound. Independently, the denser spatial check evaluates the actual first and second spatial derivatives at 25 evenly spaced times and all fit times.

## Reproduction

Run 48837739053 used NumPy 2.2.6 and SciPy 1.15.3. The complete script is the literal file alltimes.py in the workflow at commit 14dc9ff46ecf0cd53fe52a02cc1ad0ee57db65c4, path .github/workflows/larger-6b811939-full-time-angular-spline-refinement-of-the-frozen-one-ppm-sphere.yml. Its input, polar-jet supplier, exact filenames, versions, and reproduction commands appear in that file. Original R2118 coupled-state.npz has SHA-256 99623fed03fa4cb0b78a59c644280d4961e297b03cecf613bbe167d6c8cd65e6. The two saved starting corrections come from sweep.npz with SHA-256 7f97a5c7c5bad89d0fd06203fe61cc4f12069d532a6df6e1a0854e8bd5d28e9f.

| Level and job | Actions archive, bytes, SHA-256 | alltime-controls.npz SHA-256 | report.json SHA-256 |
|---|---|---|---|
| 0, 150168963069 | 16551438414, 517576, fd81d59cd05cc9f6d107b77616ef7b374a320a74e509a36287f9eaf7cec74d45 | 30fb492b257c26aba97e85826ff5b0ac37f1fb0a6ccc3be6f046a32e126d6743 | fb621159c27657cae4a7df0d8e119c80cd4ed626ab148d27fe314990b8387c55 |
| 1, 150168963959 | 16552970649, 1709059, 1ccde94191247bb7213ba4f877ece0434d186edcabdc4ac6952a5c080992b8df | 25fb193ba05dfed3fe80fbe86baea3ee681eb107f00b5199a5bea0323566e527 | 031a995d4fc87cb655cfc6528605a69adeae2e2f373743b172d60baa9a03c650 |
