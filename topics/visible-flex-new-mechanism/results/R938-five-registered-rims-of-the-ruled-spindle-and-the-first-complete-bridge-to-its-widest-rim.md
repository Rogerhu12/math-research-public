# R938. Five registered rims of the ruled spindle and the first complete bridge to its widest rim

**Actual computation, 3 December 2026.** The finite $h=.94$ spindle was continued across the prescribed positive-to-flat transition of physical length $2^{-38}$ and developed to $p=.75$. At the widest rim the upward short-axis meridian needs horizontal displacement .3859124. Its endpoint tangents and height change allow at most .1018084 at curvature 4, or .1215946 at curvature $5/1.218$. This excludes the upward planar mirror-meridian subclass for that finite labelled pair of endpoints. At $p=.55$ both mirror axes pass both travel tests. Passing the travel tests leaves the rest of the surface equations and the normal-ball constraints to be solved. These endpoint values are floating-point reads; no directed comparison from these finite traces to the exact Cauchy surfaces was performed in this job.

## One spatial receiver in the original labels

The unchanged negative endpoint was the final stored ring of the 32,768-angle, 181-station shoulder in run 47219506625, job 144657706542. Its field `shoulder-32768-restorable-field.npz` had 200,211,732 bytes and SHA-256 `c1b66f1666114cf1fc118cfdf03653d1e7f45a03058dfea81edf98ac049ad098`. The source reconstructed the positive disk from its analytic formula at $S=.35$, $P=.21$, $h=.94$, $H=1.218$. On 128 and 256 angular nodes it integrated only the new transition, in 32 and 72 normalized steps respectively with 8 and 12 stored subintervals. Each outgoing circle was evaluated in 512 common original material labels by inverting the ruled angular map. Its two radial and two angular derivatives, including all mixed derivatives through bidegree $(2,2)$, came from that same spatial position.

The fine transition terminated at $p=.2100000000029104$ and $p'=.7999999999968818$. The maximum sampled $|m/\ell|$ was .078380024 and its angular derivative had maximum magnitude .21337315. The maximum difference of the initial analytic formula checks was $3.11\times10^{-15}$. The two finite developments agreed to at most $1.74\times10^{-18}$ across the nine sampled traces at the five reported rims. Tiny differences reflect the scaled transition and shared leading analytic data. They furnish an agreement check at those labels. A continuous error bound for either finite development requires additional analysis.

Both seams of the single finite map were checked. At the inner seam all six position, tangent and Hessian discrepancies had Euclidean magnitude below $2.39\times10^{-15}$, and the outer seam below $1.25\times10^{-16}$. The largest recorded uncorrected acceleration mismatch including angular derivatives was $1.03\times10^{-11}$. At $p=.75$ the fine angular inverse had residual $1.00\times10^{-14}$, minimum sampled forward derivative .8079641, relative Gram error $1.34\times10^{-15}$, and sampled principal curvature at most 1.087281. Across the upper cap samples the lower of the two normal-offset heights of radius .25 was .52336789. The independent analytic receiver theorem applies to its exact Cauchy development.

## The two mirror meridians

The table uses the system's same spatial registration at every rim. Positive displacement points away from the corresponding vertical mirror axis. The last columns give the outcome on both mirrors at curvature 4 and at $5/H$.

| $p$ | Long-axis horizontal change | Long-axis height gain | Short-axis horizontal change | Short-axis height gain | $B=4$ | $B=5/H$ |
|---:|---:|---:|---:|---:|---|---|
| 0.36 | -0.75740126 | 0.78531449 | -0.01665279 | 0.81132227 | pass | pass |
| 0.45 | -0.67024892 | 0.71417575 | 0.07624688 | 0.74787227 | pass | pass |
| 0.55 | -0.57341299 | 0.63513271 | 0.17946873 | 0.67737227 | pass | pass |
| 0.65 | -0.47657706 | 0.55608967 | 0.28269058 | 0.60687227 | short axis fails | pass |
| 0.75 | -0.37974113 | 0.47704663 | 0.38591242 | 0.53637227 | short axis fails | short axis fails |

On an upward unit-speed mirror curve put $w=dx/ds$ with $dz/ds>0$. The curvature bound gives $|dw/dz|\le B$. Integrating $w/\sqrt{1-w^2}$ at the largest possible Lipschitz envelope gives the recorded upper travel. At $p=.65$ the measured short-axis displacement exceeds the $B=4$ upper limit .27285285 by .00983773. At $p=.75$ the endpoint radial speeds were .35645625 and $-.82577479$. The measured widest-rim tip distances were .6097350 and .6607750, the latter also the longest measured same-label chord. These geometric tests use the registered finite shoulder and the newly constructed receiver. A meridian that reverses its vertical direction lies outside the upward test.

## The complete bridge at $p=.75$

Six new closed trial positions used the actual wide-rim traces. The two complete selection grids gave the following scores.

| Physical construction | Radial span | Joint score | Gram error, grids 1 / 2 | Curvature magnitude, grids 1 / 2 |
|---|---:|---:|---|---|
| localized | 0.65 | 2.843570 | 0.790254 / 0.789904 | 20.69626 / 20.62930 |
| localized | 0.85 | 4.165758 | 0.984949 / 0.987241 | 31.67632 / 32.65457 |
| localized | 1.05 | 12.651668 | 1.137380 / 1.139706 | 112.95696 / 127.22498 |
| spherical | 0.65 | 4.285538 | 1.177878 / 1.179163 | 30.94934 / 28.77616 |
| spherical | 0.85 | 4.158804 | 1.343053 / 1.349214 | 25.35124 / 26.14615 |
| spherical | 1.05 | 6.325878 | 1.491043 / 1.499285 | 42.26206 / 42.01159 |

The localized span .65 won. Three new cutting-plane linear programs generated one direction. All three linear programs reported optimality. On the last full proposal the two finite upper quartic margins were $-2.729015$ and $-2.846994$, and the lower margins were $-.080149$ and $-.101280$. Six new physical fractions of the resulting direction were tested on two grids. The accepted fraction was $1/32$.

| Independent quantity | First read | Second read |
|---|---:|---:|
| Relative Gram error | .767799543 | .767735353 |
| Largest sampled principal curvature magnitude | 20.156793 | 20.209074 |
| Attained diameter lower bound | 2.436 | 2.436 |
| Product of attained curvature and diameter | 49.101949 | 49.229305 |
| Inward normal-ball clearance, radius .25 | −.20890745 | −.20921468 |
| Chord of the inward witness | .26121953 | .26225532 |
| Full sampled closed cloud | 222498 | 236034 |

The outward nearest distances came from pairs within $3.7\times10^{-12}$ of the same spatial point. They give no positive clearance certificate. The finite middle fails both the metric and the thickness requirements. The wider exact receiver and the smaller available $p=.55$ trace remain usable as endpoints of a different middle.

## Scientific record

Official [run 47224463106, job 144674968415](https://github.com/Rogerhu12/math-research-public/actions/runs/47224463106/job/144674968415) returned zero at head `5651f170f1a264b2302dadc6c0ac985338367fb4`. Outer wall time was 254534484322 ns including 253798841940 ns for the scientific program. The job performed two new transition evolutions, complete inverse-angle spatial reads, six new seeds, three new linear programs, six physical trials, and two independent final reads. It reused the negative shoulder and analytic positive disk. Configuration SHA-256 was `162d0ed96fddddb8a6edea453989fc73389ddda456bb4bd2b42b7d3097f83a02`. The taper, ruled inversion, entry, configuration, and workflow Git blobs were `f8f2acfb3cd9efdf417c59b3c022aa07c214fd90`, `6a4da3358feeab26d5b07c9dbd3a709a3efbea11`, `8bb4039dbffa36db9b10469bff8c203538adad1c`, `9e044f291df753465e73298094ff9f7fa48e4e1f`, and `5be5f427ac928c0a0dba41b1203b432af3c2d8c7`.

[Artifact 15783447518](https://github.com/Rogerhu12/math-research-public/actions/runs/47224463106/artifacts/15783447518) totals 5,161,803 bytes, ZIP SHA-256 `014f6384e95d457038ef83cc338587b2ad2eefae04f33a34d685a0b43b27500d`.

| Member | Bytes | SHA-256 |
|---|---:|---|
| complete-wide-bridge-held-0.npz | 982956 | `ad99f3a26d702b3222d5559f21b6075d5f2776e526a90254a9b5fc8ee0f37eda` |
| complete-wide-bridge-held-1.npz | 1865421 | `3346c4ec40c3e9c8b892515422c4dc7b51934dbd8d499922bc305496fd9590a8` |
| one-wide-static-bridge.npz | 5472 | `aa71f6ee75d9e3a9de2dc204ca8685a854c93b450082f2f812611b0fbae12500` |
| summary.json | 75217 | `19c8c81454dc4fb5620855c9f152128b1bcd0a4f0223273ad4ae471dcac9744d` |
| wide-direction-1.npz | 789 | `3dfb008c26439b623235a8adb95ecf73109397dff119f6d78a0bfe5f2c873d74` |
| wide-physical-spindle-128.npz | 920032 | `2b24d90518017150e24002f5dc37b1c8baabaf3726fefe048aa3b6dae5e9a241` |
| wide-physical-spindle-256.npz | 1481403 | `a10f6b84db2237ced21ecb075d021717e626a3274bed848cc482321c41bda5f9` |
