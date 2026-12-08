# A positive-width nonplanar radial pole and its complete transition on the spectral sphere

The [accepted spectral-height sphere](R940-one-full-exponential-flow-graph-uses-the-registered-Green-metric-and-reduces-both-actual-scalar-prices-on-the-mirrored-sphere.md) left its small polar neighbourhood fixed, but its earlier tilted world-coordinate change had altered that neighbourhood. This replacement supplies a literal radial intrinsic metric on a physical open disk. The waist, moving-panel seat and the rest of this same closed sphere are retained.

## The actual replacement

Let $a=.12$, $C=a^2/3=.0048$, and let $P_e$ and $Y_e$ be the exact dyadic numbers given by the binary64 values $1.0017872710928923$ and $4.237450276796855$. In the original regular polar material coordinates $(x,z)$ set $(\xi,\zeta)=(x,P_e z)$ and
$$
 E(x,z)=\bigl(\xi-C(\xi^3-3\xi\zeta^2),\
 Y_e+a(\xi^2-\zeta^2),\
 \zeta+C(3\xi^2\zeta-\zeta^3)\bigr).
$$
Write $r=\sqrt{x^2+z^2}$, $t=\operatorname{clamp}((r-.012)/.034,0,1)$ and $\chi=1-t^3(10-15t+6t^2)$. The new chart is $F+\chi(E-F)$, where $F$ is the previous actual physical chart. The two-jets agree with the previous surface at $r=.046$, and with $E$ at $.012$. The other hemisphere is its spatial reflection. In the orientation-preserving coordinates $(\xi,\zeta)$ the metric on the true inner disk is exactly $(1+a^2(\xi^2+\zeta^2))^2(d\xi^2+d\zeta^2)$. The change of coordinate can be extended as the identity outside the transition by replacing $P_e z$ with $\exp(\chi\log P_e)z$: its vertical derivative is positive since $|\log P_e|\,r|\chi'|<.005$. In particular the original cylinder material registration is preserved. The core contains the full intrinsically registered circle of coordinate radius $.012$.

## A continuous check on the changed patch

The [exact-rational verifier](../scripts/r940_certify_the_whole_restored_Enneper_pole_and_its_true_graded_transition_by_rational_spline_speed_ranges.py) evaluates the registered spline knots and coefficients as dyadic rationals. It integrates their cubic speed functions by the B-spline primitive formula, bounds each derivative by the convex hull of all active derivative coefficients, and covers every material angle for each of 512 closed radial intervals through $.046$. The whole local old vertical speed is exactly one and the absolute second derivative of the tilted coordinate law is less than $.032090$. The old physical horizontal radius in the replaced patch is less than $.046107$, which lies inside the exact zero region of the preceding spectral-height cutoff.

For completeness, if $F=(H,Y)$ in horizontal and vertical components, a horizontal singular-value lower bound $s>0$ gives $|\nabla_HY|\le |DY|/s$ and
$$
 |\kappa_i|\le \bigl(\|D^2Y\|+|\nabla_HY|\,\|D^2H\|\bigr)/s^2 .
$$
The verifier applies this estimate to the actual interpolation, including both cross terms from $D\chi$ and the full radial and angular eigenvalues of $D^2\chi$. It bounds the residue of either scalar world law at its centre by $\sup|\Psi''|\,|\Delta|^2/2$ before differentiating the two-variable chart. This retains the cancellation of the common central height and tangent. On the entire replaced patch, $|\kappa_i|<.402968$, $|\nabla_HY|<.012135$, $2|F|<8.475960$, and
$$
 N\cdot\operatorname{diag}(1,.116,4)(F-r_0N)-.005>.37536,\qquad
 r_0=9.338218371512777/10
$$
with the archived diameter parameter interpreted as its exact binary64 value. These directed results certify the local focal, offset-support and point-radius conditions everywhere on the new poles and their transition. The complementary carrier still needs continuous coverage for the same radius.

## Whole physical and metric accounting

Of the 890287 material feet, 78368 lie in the replacement. Reconstructing the previous physical charts there agrees to $5.56\,10^{-16}$ relative and the two material tangent reconstructions agree to $2.67\,10^{-15}$. The full bank retains both positive trace margins and determinant margins of $1.95898\,10^{-5}$ and $1.92723\,10^{-5}$. The two newly solved curved Green systems give $.125230092643835$ and $.125184888556728$. Each differs from its previous value by about $6\,10^{-11}$, below any established continuous approximation error here. The radial pole and hard cylindrical seat leave an intervening soft annulus with the full common-metric equation outstanding.

[Whole material driver](../scripts/r940_restore_a_true_nonplanar_radial_Enneper_pole_on_the_latest_complete_spectral_height_sphere_and_reprice_both_registered_disks.py) blob b815534dde171478bee8c6296d992aafde33c111, rational verifier blob 8a42452c3fc3eb68e71246c906cac28b3ea19f19, [configuration](../computations/20261208-give-the-latest-spectral-Green-sphere-a-true-Enneper-core-and-a-certified-positive-width-transition.json) at 8688bb8435c23ba8ba4837a01bbdfed27a30f335. Native run 48074595357/J147506094863, 20.51 seconds, artifact 16173637426, 71884493 bytes, SHA256 9827f9eeb9fcdc8b3ec79e6e091abf8eeeae9d94256e5ddd232fa877d7497b18. The saved whole material geometry and both actual primal and adjoint fields are used to continue the soft annulus.
