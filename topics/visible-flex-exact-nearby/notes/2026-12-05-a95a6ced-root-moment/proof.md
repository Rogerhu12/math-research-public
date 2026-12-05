# Positive Dirichlet trial for the second circular-curvature moment at the frozen R407 root

This calculation uses the first 256 entries of the [published 384-term physical mixed input](../2026-12-05-a95a6ced-exact-384-mixed-cap-input.json), each with denominator $2^{52}$ in the material $\sin(2j\theta)$ convention. It keeps the R395 polar metric. The selected root primitive is $Q_{256}=a_*^2\sum_{j=1}^{256}b_{2j}\cos(2j\theta)/(2j)$. The whole true negative input, this selected polynomial, and the positive Dirichlet output are distinct objects.

The [generator](select.mjs) reads the pinned 384-term vector, sets all remaining coefficients to zero after mode 256, and solves the nonlinear positive potential problem as a numerical design. Its two-stage Gauss rule uses 320 even modes, 1,280 nonuniform optical intervals through length 5 and 36 relaxed sweeps. The FFT overresolves the nonlinear product. The endpoint $C$ and the integrated Codazzi moment are computed separately. On the 256-input trial, the normalized positive-minus-negative second moment is approximately $-.002390672638$ and the mean difference approximately $-.000170185385$. The same experiment on the full 384-term input, with 384 modes/1,050 radial intervals and again with 512 modes/1,630 intervals, gives the same two values within $2\cdot10^{-11}$. In the larger experiment the root and bulk second Fourier coefficients differ by less than $6\cdot10^{-13}$. These are estimates for selecting a sign test.

Run the following command in this directory.

```sh
node select.mjs /tmp/positive-trial
```

The program reproduces two data files. Their SHA256 digests are `d585f000581b03751713e801d7dda2c1633673fbb71db961d652f94de6ae41cd` for the root field and `d7c448a44e45186a8ecc1b99a09d57225d86ed51c00543cd6fde8e2650c89cf7` for the annular field. The three underlying programs, the physical negative input, the positive metric constructor and all selector parameters remain in the repository. No precision claim about the exact positive solution follows from convergence of these generators.

The separate comparison aims at $|a_*C[Q_{256}]-P(0,\cdot)|\le.002$ almost everywhere. The root Hamilton--Jacobi trial uses $P\mp(.002-.012y)$, with comparisons at $.02,.08$. The annular trial has 799 Hermite knots, 2,394 affine weight segments and an exact spherical polar continuation from the R403 construction, here with selected axis parameter $.8810236698305022$. A preliminary outward-rounded test of the two complete polar crossings gave surplus greater than $4.2258\cdot10^{-6}$ on the upper side and less than $-3.9946\cdot10^{-6}$ on the lower side. Ten selected annular segments passed continuous-angle sign tests, and the first two root-adjacent cells passed both Hamilton--Jacobi comparisons. The candidate sign still requires both full continuous verifications and the true negative second moment. A strictly negative value for this frozen metric would exclude this particular seam and supply one side of a continuation test in a varied metric. It would not yield a closed family.


## Signed root tests

For each $P_s=P+s(.002-.012y)$, $s=\pm1$, use the R405 Hamilton--Jacobi comparison and its two characteristic-jet error bounds. The comparison now starts from the exact coefficients of $Q_{256}$. The additive root constant is chosen as in R405. The first 256 coefficients of the initial nonconstant reference potential are exactly $a_*^2b_n/n$, and the remaining coefficients vanish. Growth allowances on a cell of width $h$ are $.04h$ and $.6h$, with $10^{-10}$ initial slack in each jet. Use the physical quadrature of $f-\bar q_y$ to compare the two circles $.02,.08$, including the differing cubic-root and quintic-interior nonconstant trial values and the exact radial means and weights. The current comparison charges $10^{-12}$ of slack on the initially exact boundary.

The validator forms the Hamilton--Jacobi defects *before* taking absolute interval bounds. Put $p=\bar q_\theta$, $w=p_\theta$, $N=a^4K+p^2$. For $f=N/(a^2P_s)$, the exact defect and its angular derivative obey
$$
 \begin{aligned}
 G&=a^2P_s^2p_y+N(P_s)_\theta-2p w P_s,\\
 R_0&=G/(a^2P_s^2),\qquad
 R_1=\partial_\theta R_0=(G_\theta P_s-2G(P_s)_\theta)/(a^2P_s^3).
 \end{aligned}
$$
Differentiating $R_0=p_y-f_\theta-f_pw$ gives exactly the Riccati defect used by R405. The nominal signed residual has numerator $a^3P_s(P_s)_y-aP_s w-a_yN$ over $a^3P_s$. The potential quadrature uses $(N-a^2P_s\bar q_y)/(a^2P_s)$. All four numerators retain their real Laurent coefficients and their centered radial powers. The operator on the coefficient of $z^j$, $z=e^{2i\theta}$, that multiplies by $2j$ represents $\partial_\theta/i$. Thus it turns the stored $iG$ into $G_\theta$; the stored $i(P_s)_\theta$ accounts for the sign in their product. The root code performs the remaining divisions only on strictly positive scalar denominator intervals. It applies the first-exit estimates to the full unknown functions.

The root has 132 closed radial cells including the two specified circles and 1,024 angular subintervals of the reflection quadrant. The 2,394 annular weight segments are split at all Hermite knots. A missing coefficient on the far side of a variable-degree knot is exactly zero together with its first two jets; this makes the quintic extension unambiguous. The angular series entering the root tests have degree at most 1,280 in $e^{2i\theta}$, and the annular signed test has degree at most 960. At most 60,000 coefficients enter any radial-tail norm. The R403 integer Laurent algebra applies unchanged, with its $2\cdot10^{-11}$ relative padding exceeding $\gamma_{60000}$ in binary64. Root trigonometric sums use $2\cdot10^{-10}$ times their displayed norm, derivative and mesh factors. The polar branch uses exactly the embedded spherical solution and strict min/max patch of R403.

The [root code](root-validate.cjs) tests both root signs and both crossings against the matching interior. The [annular code](annulus-validate.cjs) checks the polar join and every assigned annular cell. A completed positive proof requires all twelve annular residue classes in addition to the root and polar test, with both selector digests as displayed above.
