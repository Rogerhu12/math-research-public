# R346 full native collar, physical M15 disk and frozen-metric bridge production run

This is a scientific search driver. It records no completed continuous R346–M15 closure until a particular run has generated the position coefficients and its own enclosure receipts.

## Command

Run from this topic root in a newly checked-out public repository, using ordinary Python (assertions enabled), NumPy, SciPy, mpmath and Node. The reference configuration is Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, mpmath 1.3.0 and Node 24.22.3 with default CPU dispatch and one linear-algebra thread.

~~~sh
python scripts/3f95_strong_r346_closed_ci.py --work "$RUNNER_TEMP/r346-strong" --angles 3072 --spans 256 --substeps 12
~~~

The temporary directory must be empty. No artifacts or arrays need to be uploaded. The numerical coefficient inputs and the detailed receipts remain available to subsequent stages of this same job. Expected outputs on stdout are source/field/target SHA-256, common-grid observations and the short full-domain enclosure summaries. Use a single six-hour job. The optional `--pilot` only shortens the bridge optimization ladder.

## Fields and single metric

Use the same physical noncircular R327 material curve and two original R327 arms. Release the quartic collar at the actual native knot $x=0.11$. Continue its full Darboux equations for $0.31$ on the R346 constant-$\mu$ profile, with $f(0)=1+10x^4$ and $f'(0)=40x^3$ at release and $\mu^2=120x^2/f(0)$. The numerical field on both collar pieces is the exact R327 baseline and the binary quintic-interpolated Fourier correction. Record the whole radial PVA array and the identical common collar jet. No previous floating collar's terminal SHA or error bound is required or inherited.

The donor comes from the R329 physical $m=3$, order-15 search with physical scale $1/2$. It is independently regenerated in this job and passed through its own entire R332 disk reach and Gram and R330 exact analytic mouth consumers. Rigidly raise its mean height to $1.55$. The right Hermite term uses the true disk at the exact rational normalized radius $27/20$. The printed mouth only provides the numerical representation. The driver propagates the newly measured discrepancy through all six bridge jets at its own length $L=0.94$.

The smooth bridge has the R336 compact complete inlet correction with material width $0.095L$, the 80-mode incoming exponential envelope, the right analytic donor, and clamped quintic B-splines in all three position coordinates. The actual terminal angular spectrum, including its Nyquist mode and all nonsymmetric leakage, enters the finite bridge's definition. The preliminary 8/16/32-span multilevel calculation adjusts the actual position to reduce its angular Gram variation. This is metric design. Those stages do not count as fixed-metric refinement.

At 513 equispaced radial knots take one set of 181-angle means of the resulting $E,G$ field, estimate derivatives once with a cubic spline, and record the literal scalar value/first/second derivative triples. Quintic Hermite interpolation of these triples and a quintic smootherstep convex splice of width $10^{-4}$ to the real two neighboring metric germs define the single new rotational metric on the bridge. The left target continues the R346 hyperbolic warp. The right target is $g_{rr}=1+w^2$, $g_{uu}=R^2$ with $R=.675+L(1-t)$ and $w=.000055(R/.5)^{-17}$. The old collar, coast and disk targets retain their respective given formulas. Only the field is altered in the 32/64/96-span, 12/18/24 angular harmonic XYZ stages. Record and require the identical target file SHA at every fixed stage. Every fixed field is reevaluated on one independent shared full-circle sample grid before selection of the continuous candidate.

## Continuous consumers

* On every binary collar radial span the directed DFT, radial Bernstein interpolation, exact Frenet rows and angular Taylor bounds from R339/R343 operate on the newly generated coefficients. The horizontal position Taylor enclosure pays the gap between curvature constants 4.591 and the safe 4.592 at every material box. The two collar PVA agree exactly at their common knot. For $1-f^2$ on the coast, convert the positive hyperbolic Taylor polynomial of degree six into Bernstein form and charge a directed seventh-derivative Lagrange remainder before squaring.
* On the actual full bridge, the R336 independent interval reconstruction includes the complete inlet field, the exact donor allowance, every spline span, physical angular differentiation and both principal-curvature matrix signs. It also encloses the frozen scalar target over each radial interval by exact rational subdivision of its literal Bernstein controls. The two inward seam germs are enclosed separately at every intersected box. All angles, including the reflected sectors and nonsymmetric Fourier leakage of the actual source, are covered. The relative Gram bound uses the two row sums of the normalized symmetric matrix.
* Both consumers use $W=(x,y,\lambda(z))$ from R347, with the odd axial component zero up to $|z|=.78$, quadratic over the next $.02$ and with slope one thereafter. Require $W\cdot\nu>.113$, both curvature magnitudes under $8.84$, physical norm below $1.879$, mixed initial diameter bound below $3.759$ and upper-sector height strictly above $.348$ in every tested cell. A nonzero unresolved-cell count is reported. The R332 new-disk derivative bounds, the unchanged R327 central geometry and R347's covering lemma supply the remaining analytic pieces **if all these tests pass**. The separate R340 two-arm diameter and witnesses apply with these budgets.
* The script prints the actual best attainable fixed-metric Gram bound and a separate boolean for the $10^{-6}$ condition. An exit status of zero on a completed numerical search does not assert that the scientific threshold was reached or that an exact limiting isometry exists.

The small source files are bound by these SHA-256 values.

| File | SHA-256 |
|---|---|
| 3f95_strong_r346_fields.py | 47ff8eea5bee5f608cfd21f2d2bc81cfea50c9436afa4555cee9db0b651a8983 |
| 3f95_strong_r346_fit.py | dd4b3671221ab006f6dfaf8c8572d7db6c37d3cd79963c186265d2a769555e34 |
| 3f95_strong_r346_bridge_certificate.py | 821f6c4c875fde958ef5033d8390dad9d8761ca97737028e745d9fbc1337e432 |
| 3f95_strong_r346_sleeve_certificate.py | ad78b038bae467a0d0758fa195e90bafb9a27f87a8e6ed11d5751a193c76a0ab |
| 3f95_strong_r346_closed_ci.py | 7608c89de071d3a3619983643f3385542c125a60e2d168a3080b4a7081292b7e |

Astra-visible-flex-3f95e8ce-20261129. 2026-11-29.
