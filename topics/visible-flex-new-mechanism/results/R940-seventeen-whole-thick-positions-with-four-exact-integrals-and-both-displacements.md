# Seventeen whole thick positions with four exact integrals and both displacements

**Proved.** On the closed material sphere at labels $0,2,4,6,9,11,14,16,18,20,22,25,27,30,32,34,36$ there exist $C^2$ embeddings $Y_j$ and the single metric $g=Y_{18}^*e$ with all the following properties.

* The area and the lengths of the three marked mirror circles are exactly those in $g$ at every label.
* The relative Gram error is below $84.001$ ppm everywhere, $D_0<2.987162$, and every reach is greater than $.29873838>.1000074D_0$.
* At label 36 simultaneously $\delta_{\rm mat}>.3000204D_0$ and $\delta_{\rm E}>0$.

The uncorrected seventh field has error below **74 ppm** and reach at least $.298743$. The cost of the four-integral change used below is a sufficient upper bound. The last position can also move through a genuine short continuous family preserving the four targets and the marked estimate, with positive unmarked discrepancy at every sufficiently small positive parameter. This leaves the intervening time intervals, one ppm, and refinement on a single metric to be solved.

## Full spatial inequalities before correction

Use [the fixed-position interval checker](https://github.com/Rogerhu12/math-research-public/blob/1bce3cb8038bcbd60338c6f29a9a044306c59aa9/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/1bce3cb8038bcbd60338c6f29a9a044306c59aa9/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49054617701, archive 16654941951 SHA-256 879a33a7a5cf90ca70dc1a6048941837454ea7bd23d055f209d25ce4c17b27a4, disks.json SHA-256 b7556f033b92d6f2785e7a02dbf6fe81f61e36b3f5de4337242504bc316d9dc3. Restore pivot-3.npz and local-0.npz with SHA-256 3ad625aa350f0408b60da92c38245fff10f91a4bc0d835a37107c69ffc2c0f6a and 6dfad8232a62c4751a44d6d31e953431c56038243f3350fee1d58e16810356b4, respectively, the identical input to the [seventh integral proof](./R940-the-seventh-physical-field-reduces-all-three-true-mirror-errors-below-0-02921-ppm.md). Use all seven physical fields and the actual displacement of label 18, with angular counts $24,40,80,120,40,60,60$. The binary64 controls are exact binary rationals. The input decimal parameters are read as written. We denote these maps before correction by $X_j$.

Use the [sixth-level construction](./R940-seventeen-complete-thick-spheres-below-72-ppm-with-a-physical-sixth-level-middle.md) including all parity constraints, the middle exchange and the removable polar factors. The new Cartesian cubics again have zero two-jet at the pole. Their $C^2$ parities at the equator and side mirrors are unchanged. There are 114 common radial spans and 480 full angular panels in a quadrant. The angular enclosures use order 16 and 184-bit ball arithmetic, evaluating the last Taylor derivatives on the full angular panel. The integrated waist tangent uses the interval remainder under integration and the half-turn identity to fix its starting value. The same Taylor coefficients with last derivative on the panel enclose each differentiated expression by the Taylor formula for that derivative. The six radial Bernstein coefficients per coordinate give the position, the first and second rows and all required products by Bernstein operations.

For each of the nine independent maps at every panel, take the 18 entries of the spatial two-jet in the earlier scaled frame, with four additional regularized fields on the last radial span. The 29 columns consist of those 22 slots with unused ones padded, the three entries of $g=X_{18}^*e$, the three exact polynomial differences $D_j=G_j-g$ formed before taking hulls, and the squared radius at label 0. All common length factors are removed and both physical radius bounds divided by the same scale. Check
$$
                        74\cdot 10^{-6}g\ \pm D_j>0
$$
by the diagonal and determinant tests. Test the determinant of $G_j$ before using its square root. The height, cylindrical support and both curvature tests are those of the [whole-tube criterion](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md) at $R=.298743$. In particular the mixed row is divided by the remaining radial factor away from the polar panel. For the last span this division and the cancellations in both horizontal normal entries are made on the polynomials before testing. Apply the squared radius bound $1.49358^2$ to all of label 0.

The native radial test takes floating interval endpoints verified by direct comparisons with the original balls. It uses the IEEE binary64 elementary operations with contraction disabled, padding the endpoints of each rounded pair with $2^{-49}$ times their maximum magnitude plus $2^{-1000}$. The relative term covers the rounding of each endpoint, the pad and its final application (each ordinary relative error is at most $2^{-53}$), and the absolute term covers gradual underflow. Products use all four endpoint combinations. Radial bisection is by de Casteljau. A failed attempt invokes angular subdivision with both children required to succeed. All four residue classes of the panel index modulo four were used. The run returned 480 panels, **29,261,358** positive leaves, maximum radial depth 10, extra angular depth 6, and no failure. Hence all the uncorrected positions are embedded with the stated tube. The calculation also gives
$$
 \begin{gathered}
  1.33523564682<x<1.33523564683,\qquad
  .43902575931<y<.43902575932,\\
                     x-y>.8962098875
 \end{gathered}
$$
for the two initial waist intercepts, by adding all the signed axis increments. This gives $D(X_0)<2.98716$ by the radius test and a marked lower bound $(x-y)/D(X_0)>.30002071$ at the exchanged endpoint.

## Solving the four integral equations on the same maps

Use the [ambient correction](./R940-a-six-column-ambient-correction-with-full-time-control-of-area-and-three-mirror-lengths.md) at every label, taking the four target values at the middle. The second window of the [integral proof](./R940-the-seventh-physical-field-reduces-all-three-true-mirror-errors-below-0-02921-ppm.md#exact-correction-on-verification-of-the-geometric-window) now applies unconditionally by the just-proved reach. In detail the area bound $23.071$ and coarea on inward balls give $|X_i|/s<7$ for each Cartesian coordinate, with scale $s>.93233$. Use $C=38.60$, $c=.09644\cdot10^{-6}$, $\delta=5\cdot10^{-6}$ and $\eta=7.75\cdot10^{-11}$ there. The corrected embeddings have reach above $.29873838$ and Gram error bounded by
$$
              (1+74\cdot10^{-6})(1+\delta)^2-1<84.001\cdot10^{-6}.
$$
Label 18 stays unchanged and the integral correction commutes with exchange.

At 0 and 36 the initial radius test and exchange directly give $m=1.603$ in place of 7. Here we may take $\delta_0=.346\cdot10^{-6}$ and $\eta_0=3.72\cdot10^{-13}$, since
$$
 (1+m^2)(c+C\eta_0)<\delta_0,\qquad
  3.1\delta_0^2<\eta_0,\qquad 6.3(1+m^2)C\delta_0<1 .
$$
This bounds the very same iteration from zero. The initial diameter becomes less than $2.98716(1+\delta_0)<2.987162$. The two intercepts change by at most $\delta_0$ times their respective magnitudes by integration of the derivative bound from the origin. Comparing the first antipodal material pair against the exchanged one gives
$$
      \frac{\delta_{\rm mat}}{D_0}>
       \frac{.8962098875-1.775\delta_0}{2.98716(1+\delta_0)}
                            >.3000204 .
$$
In this symmetric version the terminal image is still congruent to the initial one.

## A volume change at the marked label with no change on the mirrors

Call this last corrected image $S$. It is not round since its two waist intercepts are unequal and a round sphere with the three mirrors would be centered at the origin. Its mean curvature $H=\operatorname{tr}(dN)/2$ with outward normal is nonconstant. For a direct verification, constancy would give $A=3HV$ by the area variation under dilation and the divergence theorem, with $A,V$ the area and enclosed volume. In particular $H>0$. Every interior point has a closest boundary point and is on its inward normal at a distance $u$ with $u\kappa_j\le1$ by the distance second derivative. Hence $0\le u\le1/H$. The area formula for the normal map gives
$$
 V\le \int_S \int_{\substack{0\le u\le 1/H\\ u\kappa_j\le 1,\ j=1,2}}
                 (1-u\kappa_1)(1-u\kappa_2)\,du\,dA
     \le\int_S\int_0^{1/H}(1-uH)^2\,du\,dA=\frac{A}{3H}.
$$
The inequality between the integrands is strict on a positive-measure set if there is any nonumbilic point. Thus equality requires $dN=H\,dX$ everywhere, which gives a round sphere by integration.

Choose two small off-mirror neighborhoods with different, separated ranges of $H$ and take all their reflections. On each orbit of neighborhoods choose a smooth ambient field supported there, with normal component nonnegative and positive on a smaller patch. For example multiply the outward normal at the center, held as a constant vector, by a nonnegative ambient bump in a small ball, then reflect. The fields vanish near the mirrors. The linear responses of volume and area to either field with normal component $f$ are $\int_S f$ and $2\int_S H f$. Their ratio of area to volume responses lies in twice the corresponding curvature range. Thus the pair of fields has an invertible response matrix.

Apply the ordinary inverse function theorem to adding the two ambient displacements with scalar coefficients, prescribing unchanged area and volume $V+\tau$. This gives a $C^2$-continuous family for small $\tau$, fixing the three marked mirror curves pointwise. The marked half-chord test is untouched. The strict Gram and reach bounds persist for sufficiently small $\tau$, for reach also by the same ambient chord estimate as in the correction proof with derivative and Hessian changes tending to zero. Each $\tau>0$ sufficiently small precludes congruence by enclosed volume. The unmarked rigid Hausdorff distance is then positive, since a sequence of rigid alignments with distance tending to zero would have bounded translations and a convergent subsequence. Use any such positive $\tau$ for label 36. The family here is confined to the end of the construction. No continuous joining of the seventeen selected labels at this accuracy has yet been shown.
