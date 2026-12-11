# R1962. Coupling the Gram at twice the time degree of the entire closed position field

**Exact finite-time reduction for the polynomial residual and numerical failure of three films.** Use [R1950](R1950-one-free-initial-metric-and-the-time-interpolation-defect.md) with $n+1$ positions at the extrema $t_j=(1-\cos(j\pi/n))/2$. At every spatial point and in either chart, a normalized first-form discrepancy against a positive time-independent metric is a polynomial in $t$ of degree at most $2n$ when the denominators depend only on that metric. Thus it vanishes identically if and only if it vanishes at the $2n+1$ extrema for degree $2n$. The exact zero case for a real polynomial film forces its derivatives in space to be independent of time by taking the highest even degree in the squared length of each derivative. The purpose at finite order is quantitative approximation over the entire time interval. A nontrivial exact limit would require increasing time degree or a different time representation.

A useful error extension also follows directly. Set $d=2n$, and for $t=(1-\cos\theta)/2$ write one normalized discrepancy as $\sum_{j=0}^{d}a_j\cos(j\theta)$. Compute the coefficients by the degree-$d$ cosine interpolant, which is exact in exact arithmetic by the polynomial identity. On any mesh of $M+1$ equally spaced angles including both ends,
$$
 \sup_{0\le t\le1}|e(t)|
 \le\max_{0\le k\le M}|e((1-\cos(k\pi/M))/2)|
       +\frac{\pi^2}{8M^2}\sum_{j=1}^d j^2|a_j|.
$$
Indeed a maximizing angle can be taken stationary for the signed polynomial, including at the endpoints by the cosine representation. Taylor's inequality to the nearest node gives the displayed bound. This estimate is local in the spatial point. A finite spatial grid is still insufficient to obtain a continuum result in both variables.

## Joint differentiation

Let $C$ be the matrix of position coefficients, one row per time node, and $w$ the weights of interpolation at a residual time. The correction there has coefficients $w^TC$. For a local derivative block $A$ and an initial derivative block $B$ (including its sign) the contribution to the normal matrix in blocks $i,j$ is
$$
 w_iw_j A^TA+w_i\delta_{j0} A^TB+
 \delta_{i0}w_j B^TA+\delta_{i0}\delta_{j0} B^TB .
$$
Apply this per residual group. The initial block is present for the Gram differences. Each other residual requires only the local term. Assemble the small products before summing them into the time blocks. This pays the actual cross terms even outside the position nodes. Every penalty and unit is as in R1950. In particular the half-chord target is still linear in time.

## Complete computations

Run 48770354305, WORD=0, PART=waist, SECTION 0–2. Use `python scripts/r1962/source.py > coupled.py` in the topic with [the edit](../scripts/r1962/source.py) to the R1950 source and the same dependencies. All sections start at its returned section 2 after 72 accepted updates. Interpolate its full position polynomial at the new nodes. For section 2 here, first recover the unconditioned shoulder and disk coefficients by harmonic, pad the two coefficient vectors separately, and solve for the new null-space coordinates. The maximum coefficient reconstruction discrepancy had to be below $5\cdot10^{-10}$. No previously paid iterations are repeated.

| Section | $D,M_{\rm angular},k$ | Shoulder, disk, half-circle | $n$ | Unknowns | Accepted steps |
|---|---|---|---|---|---|
| 0 | 14,11,5 | 31,17,39 | 6 | 3801 | 36 |
| 1 | 14,11,5 | 31,17,39 | 9 | 5430 | 40 |
| 2 | 17,14,6 | 37,19,45 | 6 | 5999 | 36 |

All three completed the prescribed budgets. The final scaled directional errors at difference step $10^{-8}$ were below $5\cdot10^{-9}$ for both gradient and quadratic form. Independent validation uses 103 shoulder radii, 56 disk radii and 236 angles on the full circle at $4n+1$ equally spaced times. The entries below are **individual measured errors** in units of the new initial metric. They already witness failure. They need no inference about which point attains the continuous maximum.

| Section | Sampled initial $2\max\Vert P\Vert$ | Time | Radial error there | Last time maximum across Gram entries | Last time curvature sample maximum |
|---|---|---|---|---|---|
| 0 | 3.30703 | 11/24 | .00075483 | .00061427 | 2.92056 |
| 1 | 3.30810 | 4/9 | .00075280 | .00063481 | 2.91546 |
| 2 | 3.30680 | 15/24 | .00046554 | .00047339 | 3.00183 |

The last time half-chords are $.66649753,.66650434,.66649739$, respectively. In section 2 the initial value is $1.33349301$. Fitting the entire degree of the time residual removes the old interpolation discrepancy as a separate missing equation. Increasing only the time degree on the lower spatial space still leaves radial errors of order $.00075$. The third section changes the initial metric too. The comparison is not a fixed-metric refinement and does not prove a lower bound for other spaces. The table is sampled and does not use the extension inequality for a certificate.

Uncommitted archives by section with SHA256

- 16517345589  8cd080bd988c116826ffd1f061d43f468723e27c1c8559bff70b33718a4fc146
- 16517516408  ab92348ec9b6ff8a5283caaa07f8acdc0c5cc1b052b2e8e602e857fe4ea5e23d
- 16516982302  4e70904f057d9b12af4001efb6e7353a60c2277fa7197984f1b381d7bc2cae5e
