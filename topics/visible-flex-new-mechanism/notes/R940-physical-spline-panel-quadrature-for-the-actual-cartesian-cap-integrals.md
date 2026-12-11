# Physical spline panels for the global cap integrals

**Numerical evidence.** The [panel integration script](../scripts/r940_integrate_the_actual_cartesian_curvature_on_each_spline_panel.py) continues the actual physical fields of [the Cartesian global correction](R940-the-actual-cartesian-global-invariants-and-the-resolved-curvature-direction-test.md). Its [parameters](../computations/20261211-physical-knot-panel-area-and-mean-curvature-refinement.json) retain the same target area and total mean curvature.

The first panel computation is run 48730950923. Its code and input parameters are available at that run's head commit. Each angular interval of the physical quintic spline is integrated separately by composite Boole quadrature. The radial integration includes every physical knot and the literal waist cutoff as an interval boundary. Three quadratures use radial Gauss orders and angular subdivisions per spline interval
$$
 (12,4),\quad(24,8),\quad(32,16).
$$

The Fourier discretization is refined from 8192 to 12288 nodes so that the angular panel nodes lie on its exact sampling grid. The coefficient fields themselves are retained. At shared physical sample points on times 0, $1/2$ and 1, the largest position change is below $2.2\cdot10^{-15}$, the largest first-derivative change is below $3.2\cdot10^{-12}$, and the largest second-derivative change is below $1.3\cdot10^{-8}$. These are measured comparisons of the two Fourier evaluations.

The actual nine-time physical corrections are recomputed with the first panel quadrature. The minimum sampled singular value of the two-equation root derivative is 0.8876910233161351. Comparing the first two quadratures gives maximum area difference $1.131\cdot10^{-7}$ and total-mean-curvature difference $2.281\cdot10^{-5}$. Comparing the second and third gives maximum area difference $9.96\cdot10^{-10}$ and total-mean-curvature difference $1.626\cdot10^{-7}$.

The second comparison is materially smaller than the earlier uniform-angular integration discrepancy. It is a convergence measurement. A rigorous bound on the quadrature remainder and the continuous-time root has not yet been established.

Run 48730950923 produced artifact 16494253824. Its archive SHA-256 is

`2629372eba0f5f2f8ce022b98a8291af57ad80ca1afe3c0a7d9fb9b1662bf5f6`.

The output `cartesian-panel-fields.npz` has SHA-256

`9724b97a0b804346e565375792d8da97e9fbc975a27d30744c10a68122f656af`.

It contains the actual corrected physical fields, the shared targets and the same distributed correction matrix. The continuation reads this output and separates radial and angular integration changes using $(12,8)$, $(24,8)$, $(24,16)$ and $(32,32)$. It repeats no physical optimization step.

## The diameter constraint used in continuation

The defining reference is $D=\operatorname{diam}F_0(M)$. The geometric penalties previously also encouraged every later cap to remain within the initial enclosing-radius target. That extra restriction has been removed from the Cartesian and horizontal-support implementations. The initial enclosing-radius condition, the initial support-width tests, all-time curvature bounds, and the required contact or normal-height tests are retained.

This change affects the objective used for subsequent accepted continuations. It does not alter any previously saved physical field or certify a later shape. In particular, the all-time reach bound continues to use the same initial diameter.
