# The first complete surface on the admitted spindle cut has high curvature next to both prescribed mirrors

**Numerical full-surface result, with a separate interval comparison on the true spindle rim.** The fixed circle metric and two mirror curves from [run 47269520437](2026-12-04-47269520437-the-moved-spindle-rim-passes-the-coupled-latitude-frame-tests-along-the-entire-meridian.md) were used to construct and vary one complete Cartesian position in its original material coordinates. Two independent grids found maximum relative metric errors of $0.891254$ and $0.890737$. The largest sampled absolute principal curvatures were $142.448$ and $108.051$. The pole separation is $2H=2.43996539219429$, so the two products with this actual diameter lower bound are $347.57$ and $263.64$. These positions miss the required curvature and metric budgets.

The material was held at $P=0.5455024611671766$, $L=0.9015276440355579$ and $H=1.219982696097145$. Each radial station evaluated the rational radius defining the preceding certified tests. The floating mirror evaluation differed by at most $5.56\times10^{-16}$ on the two final grids. The radial and angular controls were changes of an actual world position. Both first derivatives, the area, both forms and the two signed rolling-ball reads used that same position at the same material labels.

## What was computed

The native angular chart and two charts registered by solving the positive length equation for every quarter latitude were compared on two working layouts. The respective pairs of sampled curvature maxima before fitting were $127.55/81.99$, $108.42/60.95$ and $12.95/13.01$. The selected chart had width $0.029$ and vertical coefficient $-0.045$. Four new linear programs, each with 467 geometric rows and 150 position coefficients, generated 16 physical trials. Accepted step fractions were $1/2,0.22,1/2,0$. The frozen final control vector was then measured on both independent grids. The previous two-axis programs and the shoulder, disk and taper developments were reused in full.

| Quantity for the selected single position | 142 stations, 110 angles | 152 stations, 146 angles |
| --- | ---: | ---: |
| Maximum relative metric error | 0.8912538823 | 0.8907362649 |
| $\max |E-1|$ | 0.7446862 | 0.7475791 |
| $\max |F/p|$ | 0.5423415 | 0.5407303 |
| $\max |G/p^2-1|$ | 0.3896272 | 0.3945785 |
| Minimum normalized area | 0.6542727 | 0.6536867 |
| Largest sampled $|\kappa|$ | 142.44820 | 108.05054 |
| Position of that sample $(s,u)$ | $(0.71346763,0.00883202)$ | $(0.85443540,1.56557509)$ |
| Inward selected normal-ball distance minus radius | $-0.133852$ | $-0.146462$ |
| Outward selected normal-ball distance minus radius | $-0.031830$ | $-0.035616$ |

The normal-ball reader used $r=H/5$. All sampled retained and free positions lay in the centered ball of radius $H$, with equality at a pole. Each of the four reported negative clearances comes from a particular distinct sampled point relative to another point's signed normal-ball center. The curvature peaks are within angular distances $0.00884$ and $0.00523$ of different mirrors. The last three corrections to the six world derivatives made by the free position coefficients vanished on the mirrors and the two rims, as did the first three. The end seam discrepancy for the complete six derivatives was below $1.28\times10^{-12}$ on the two grids. The largest difference before adding back the raw full-rim rectangular derivative of order $(2,2)$ was $4.01\times10^{-9}$. The interpolation of the continuous mirror acceleration used 178 spans and returned a largest independent probe error of $0.000419$. The adjustment between the prescribed transverse mirror acceleration and raw end-rim data reached $4.30\times10^{-6}$ at one corner. The finite surface is recorded with that reconciliation.

## True right rim at the actual 512 material labels

Directed evaluation of the analytic spindle, the positive-to-flat taper and the inverse angular ruling gave the following upper bounds for the Euclidean differences from the actual saved cut. The two columns below compare the world derivatives directly and retain the same pole height and material angle.

| Derivative | Upper bound | Derivative | Upper bound |
| --- | ---: | --- | ---: |
| $X$ | $1.732\times10^{-11}$ | $X_{ss}$ | $1.601\times10^{-9}$ |
| $X_s$ | $3.253\times10^{-11}$ | $X_{su}$ | $1.601\times10^{-9}$ |
| $X_u$ | $1.949\times10^{-11}$ | $X_{uu}$ | $1.603\times10^{-9}$ |

The normalized-frame operator error is below $5.082\times10^{-11}$ at all these labels. The true incoming slope is enclosed by $-0.7999999999968817324511\,\pm 8.34\times10^{-23}$. The directed estimates apply to the measured right-hand labels. The left shoulder is the retained 32,768-angle numerical development. Whole-surface interval bounds and convergence to isometry on this reference remain open.

## Reproduction

[Run 47270735022, job 144832418421](https://github.com/Rogerhu12/math-research-public/actions/runs/47270735022/job/144832418421) completed with head `4f1a188f9fc321088426e13caa771079595b9710`, scientific entry blob `3f363eaa6fe71b2e872c9bc967a1be6fbf88e9e9`, config blob `629f78d22e601fc19eb2e09ccd9e9c79d735df6c`, config SHA-256 `10bb1e248b2e3f6892d562fa694c0e001ed7f6033e73ffab05d8fb907ffdf1ff`, and workflow blob `191566cec73860d3b7d5f92534bcec6bdcb0a491`. Outer time was 362,685,764,482 ns, including 361,855,279,322 ns inside the scientific driver. Artifact `15810209451` has 3,463,479 bytes and ZIP SHA-256 `b8ab24fd945e6466f70a31b4b73cd7d90bf4cf00a4834be8871e490d00790231`.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| `last-complete-world-controls.npz` | 1237 | `c06bedd1a13083382f90a33735e3c35a0ed460fd78c1ef6bea1108719974d49f` |
| `new-whole-registered-spindle-0.npz` | 1484576 | `248c041cb9dc42667e69fe4a65656555528f3328353c4de7c197c587924ac9dd` |
| `new-whole-registered-spindle-1.npz` | 2127150 | `854282ce43b357d6fc22c6d198ee48019298dfb9d7a6f6ab32610ede2e9a06ff` |
| `summary.json` | 78129 | `cde5f7fb0b8f5ebc05671ce6258ea1c8bfe4035fdfd95859effd8c1da66636ea` |
