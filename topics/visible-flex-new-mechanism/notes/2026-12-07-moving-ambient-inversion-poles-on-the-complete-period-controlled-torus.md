# Moving ambient inversion poles on the period-controlled torus

The input is the complete physical torus with two flat cylinders and the retained nine marked harmonic charts. The positional question is whether a different ambient conformal transformation at each phase can repair the remaining density discrepancy while retaining the two displacement and thickness bounds. The [one-ppm phase estimate](../results/R940-a-one-dimensional-divergence-free-current-bounds-the-actual-harmonic-area-mode-and-excludes-a-large-symmetric-phase-at-one-ppm.md) constrains the original symmetric family. A transformed physical family must be tested on its own positions and metrics.

## Physical transformation

Write $D_b(x)=1-2b\cdot x+|b|^2|x|^2$ and $Y=\lambda(x-|x|^2b)/D_b(x)$, with positive scale $\lambda$. Away from its pole the linear scale is $\lambda/D_b$. Thus the induced metric is multiplied by $(\lambda/D_b)^2$, and the area element has the same multiplier. Let $g_D=2(|b|^2x-b)$. The two tangent balls with centers $x\pm rN$ have transformed radii $\lambda r/(D_b\pm r g_D\cdot N)$ when both denominators are positive. This follows by taking the two images of the spheres, including the correction $-|b|^2r^2$ in the denominator at the original center. Differentiating the same quotient twice gives all six actual surface traces. The program tests both the derivatives and one transformed physical sphere.

The pole vector is a quadratic Bézier path in the $xz$ plane. Both ends are free. There are six pole controls. At each sampled phase one scalar similarity restores the comparison area by quadrature. The optimizer varied the material phase as indicated in the saved results. Recovering the old harmonic fields introduces no new finite-element solution.

## Finite measurements

On the finer retained layout the untransformed zero-registration endpoint gives a weighted rigid-quotient RMS of $.0347769050$. The largest residual after its exhibited rigid motion is $.09462376524$ on that layout. Its largest sampled half-chord change is $.09360567318$. The two extremal relative metric eigenvalues are $.36204034$ and $2.67201855$, and the terminal sampled diameter is $10.06995089$. The rigid upper comparison here concerns precisely the retained stations.

Twenty SLSQP trials used both constraint settings at ten seeds, with maximum 38 iterations each. Every solver return reports its iteration limit. One actual candidate chose registration $-.1875$, with ordered pole controls
$
(.000002959071261,.000778786600095),\quad
(.000059499172665,-.000967716655096),\quad
(-.000036204706674,-.000613620631886).
$
The corresponding fine terminal area is $271.17669188$. The sampled initial and terminal diameters are $9.89627910$ and $10.07474923$. Its all-orthogonal-motion RMS displacement lower witness is $3.34454703$ and one half-chord-change witness is $3.09813131$. The largest sampled absolute principal curvature is $.99273985$. At working radius $.98962791$ the two ordinary sampled ball margins are $+.000074186$ and $+.000507382$, and the opposite-sign margin is $+.000073494$.

On this very same candidate the relative metric eigenvalues range from $.0770544$ to $15.1805133$. The $(0,1)$ and $(0,2)$ normalized area-mode differences are $.61872672$ and $.60848051$. The candidate fails the common-metric test by a wide margin. The independent finite reciprocal-density linear tests gave residual lower bounds between $.00269$ and $.00597$ on their individual discrete phase choices. The computations establish no optimum over all physical pole paths or registrations. Geometry figures reported above are sampled. The original symmetric torus retains the different phase restriction proved in the linked paper.

## Reproduction

Native run 47924658512, job 146996618966, artifact 16104744727, 12072182 bytes, SHA-256 `a283a293f229cdde437e81221a7ef2f01ab6ee3402c675a5c63c03fc1e72baa9`. Workflow commit `2ccd4632a2fbf2eae901b94916bd7ab7f1cfa8fc`. The actual quotient, six traces and sphere transforms are in [the physical map](../scripts/r940_transform_the_whole_spatial_two_jet_the_principal_curvatures_and_both_real_rolling_balls_under_a_moving_ambient_Mobius_map.py). [The chart restorer](../scripts/r940_restore_the_retained_nine_complete_harmonic_torus_charts_in_their_true_spatial_reflection_gauges.py) uses the two original periodic potentials. [The driver](../scripts/r940_optimize_a_continuously_moving_spatial_inversion_pole_and_price_the_symmetry_compatible_zero_phase_on_the_whole_torus.py) saves the actual independent positions and metrics.