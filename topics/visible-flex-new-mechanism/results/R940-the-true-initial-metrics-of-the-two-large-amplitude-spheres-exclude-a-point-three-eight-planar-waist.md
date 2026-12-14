# The true initial metrics of the two large-amplitude spheres exclude a .38 planar waist

Use the genuine initial first fundamental forms of the native [R2118 sphere P](../../visible-flex-larger-amplitude/results/R2118-one-ppm-on-a-single-thick-closed-motion.md) and the different [R2530 three-layer sphere B](../../visible-flex-larger-amplitude/results/R2530-two-synchronous-radial-and-angular-refinements-of-the-complete-physical-spheres.md). In either initial material waist, mark the opposite ends of the positive first-axis radius. In any $C^2$ isometric realization with reach at least one tenth of that sphere's initial diameter, **if this same material geodesic remains planar**, its marked half-chord is greater than $.48116$ for P and $.49211$ for B. Its plane, the correspondence with any new coordinate planes, and the new angular parametrization are free. This rules out the proposed continuation to $.38$ as a witness from this pair. The conclusion is compatible with a space waist, a different chord, or material displacement that a single chord does not detect.

For P use $R=.33050$: [R3523](../../visible-flex-larger-amplitude/results/R3523-larger-image-displacement-and-how-early-the-motion-can-end.md) gives $D_0>3.305159$. For B use $R=.3300$. Its pointwise initial position is within $.00038$ of the R2151 redesign by [R2694](../../visible-flex-larger-amplitude/results/R2694-full-time-embedding-and-focal-reduction-for-three-time-grids-and-interior-polynomials.md), and that redesign is within $.000670495$ of the native P by [R2151](../../visible-flex-larger-amplitude/results/R2151-geometry-transfer-to-the-fixed-fine-sphere-using-its-position-and-actual-principal-curvatures.md). Thus the true B initial diameter is greater than $3.30$. The high-accuracy [R3530 sequence](../../visible-flex-larger-amplitude/results/R3530-fifteen-strict-decreases-on-the-original-b-metric.md) uses B. All its sixteen levels preserve their original endpoints and time interval.

## The planar comparison with free endpoint frames

Parameterize the original waist by arclength. It is a geodesic, as the fixed curve of the intrinsic waist reflection. The two marked points divide it into two arcs of length $2\ell$. From either end and on either of these arcs the ordered function $m(s)=R|K(s)|$ on $[0,2\ell]$ is the same, by the two original vertical mirrors. The computed curvature $K$ is strictly negative and bounded away from zero along the entire original waist.

In any planar realization the geodesic has zero mixed second fundamental form wherever its plane curvature $\kappa$ is nonzero. Indeed its principal normal there is the surface normal up to sign, and its other tangent direction is constant normal to the curve plane up to sign. The Gauss equation and the reach bound give $m\le |\kappa|\le 1/R$ at such points. Thus the set where $\kappa\ne0$ is closed as well as open on the whole curve; a closed regular plane curve cannot have identically zero curvature. It is embedded and strictly convex, by its constant signed curvature direction and the turning theorem. Orient its curvature positively.

One of the two arcs turns through $2a\le\pi$. Project its chord on the unit tangent at the midpoint of its turning-angle interval. The lengths on the two sides of this tangent station are $b_1,b_2$ with $b_1+b_2=2\ell$. From either corresponding marked end the cumulative turning $\gamma(u)$ increases from $0$ to $a$ and obeys
$$
  \gamma(u)\ge \max\{M(u),\ a-(b-u)/R\},\qquad M(u)=\int_0^u m(s)\,ds .
$$
The integrand of the projected displacement is $\cos(a-\gamma)$, increasing over this range. The envelope is feasible for each half in the scalar curvature problem: follow $M$ up to its intersection with the straight line, then turn at rate $1/R$. In our data $Rm<1$ everywhere. With $w-RM(w)=b-Ra$, the resulting minimum on this half equals
$$
 F(b,a)=R\sin a+\int_0^w(1-Rm(u))\cos(a-M(u))\,du .
$$
Its $b$ derivative is $\cos(a-M(w))$, hence it is convex in $b$. Its $a$ derivative at fixed $b$ is
$$
 R[\cos a-\cos(a-M(w))]-
 \int_0^w(1-Rm(u))\sin(a-M(u))\,du\le0 .
$$
The endpoints $b_i$ and their average lie in the same feasible length interval $Ra\le b\le M^{-1}(a)$, interpreting the upper condition as $M(b)\le a$. For our $\ell>R\pi/2$ one may increase $a$ to $\pi/2$ with $b=\ell$. Therefore the actual chord is at least $F(b_1,a)+F(b_2,a)\ge2F(\ell,\pi/2)$. In particular its half satisfies
$$
 \frac{|p-q|}{2}\ge \int_0^\ell
 \sin\left(\max\left\{M(s),\frac{\pi}{2}-\frac{\ell-s}{R}\right\}\right)\,ds .
$$
Reflection of the extremal quarter curve makes the scalar bound sharp for a plane section with these curvature and length constraints, with smoothing and a small adjustment to total turn giving the same infimum. Closed-surface realizability imposes further conditions.

## Directed prices on the actual fixed metrics

The [quadrature and native reader](../scripts/r940_price_native_waist_continuation_by_its_gauss_curvature.py) use the exact dyadic controls of P. For B the [three-layer restorer](../scripts/r940_restore_the_original_three_layer_B_waist.py) runs the original [R2710 initial curvature program](https://github.com/Rogerhu12/math-research-public/blob/3649719f4c36803f1ef34fab110687f62166576b/.github/workflows/larger-6b811939-true-curvature-on-the-entire-sphere-from-signed-regular-material-jets.yml) through its native, spectral and three physical initial spline contributions. It retains ball coefficients at the waist, including the true second radial jet. For $P(q)=(X(q),Y(q))$ on the waist, write $P_{rr}$ for the horizontal second radial jet, $Z_r$ for the vertical first radial jet, and $v=|P_q|$. The two mirrors at the waist give
$$
 ds=v\,dq,\quad \kappa=\det(P_q,P_{qq})/v^3,\quad
 K=\frac{\det(P_q,P_{qq})\det(P_q,P_{rr})}{v^4 Z_r^2}.
$$
Neither a rotational fit of the waist nor sampled estimates of its curvature are used. Full-angle Fourier ball evaluation on 8192 closed cells of a quadrant encloses the two weighted integrands $ds$ and $R|K|\,ds$. Prefix sums bound $M$. Suffix sums bound $\ell-s$. Monotonicity gives lower and upper bounds throughout every cell. Each conversion to binary64 widens both ends by $10^{-12}$; all participating magnitudes are below 100. There are fewer than 8200 additions per running sum, all such partial sums have magnitude below 2, and the final $10^{-7}$ enclosure covers accumulation, the trigonometric scalar evaluations and the divisions by $R>.3$.

| Native initial metric | Quarter length | Certified enclosing range of $K$ | Bounds on the evaluated half-chord floor |
| --- | --- | --- | --- |
| P | $[1.75901166,1.75955046]$ | $[-.941438,-.202040]$ | $[.48116153,.48528804]$ |
| B | $[1.75913593,1.75967850]$ | $[-.994362,-.163836]$ | $[.49211277,.49673015]$ |

The [P run](https://github.com/Rogerhu12/math-research-public/actions/runs/49200013592) and the [B run](https://github.com/Rogerhu12/math-research-public/actions/runs/49200013067) both verified the full original-archive inputs. B's positive first-axis initial radius is $1.37513238863260\ldots$, so the possible **contraction** of this particular half-chord is less than $.884$. The second source row reported by the P script uses P's last induced metric as a diagnostic; it does not enter either initial-metric assertion.
