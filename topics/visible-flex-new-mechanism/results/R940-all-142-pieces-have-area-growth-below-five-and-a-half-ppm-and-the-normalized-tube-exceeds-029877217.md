# All 142 pieces have area growth below five and a half ppm and the normalized tube exceeds 0.29877217

**Proved by interval arithmetic.** Let $A_t$ denote the true physical area on the original [142-piece movie](./R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md). On the full continuous time interval,
$$
 (1-13\cdot10^{-6})A_0<A_t<(1+5.5\cdot10^{-6})A_0.
$$
Consequently the already defined [exact-material-area movie](./R940-a-continuous-thick-sphere-with-exact-material-area-and-sub-ppm-integrated-half-trace.md) satisfies
$$
 \operatorname{reach}(Z_t)>.29877217>.10004305D_0
$$
at every time. It retains the same fixed metric, exact material area form, $D_0<2.986436$, integrated half-trace excess below $.562$ ppm, and simultaneous marked displacement $>.30018576D_0$ with positive unmarked displacement.

This improves the geometric margin of that particular family. It supplies no new uniform bound for the full metric tensor and does not resolve the frozen-parameter refinement requirement.

## The missing cubic pieces

The [affine area estimate](./R940-the-first-and-last-affine-pieces-change-area-by-less-than-five-ppm-upwards.md) already proves the first and last 43 pieces. Use exactly the same true middle metric $W=X^*e$ and the constant-cofactor functional
$$
 P_M(H)=\frac{\operatorname{adj}(M):H}{2\sqrt{\det M}}
$$
on each spatial subcell. Here $M$ is the positive definite midpoint matrix of the enclosure for $W$ on that subcell. The estimate proved there is
$$
 \left|\sqrt{\det(W+H)}-\sqrt{\det W}-P_M(H)\right|
 \le\epsilon S_M(W)+
           \frac{\epsilon^2\sqrt{\det W}}{2(1-\epsilon)}.       \tag{1}
$$
For the cubic pieces use their independently certified $\epsilon=96\cdot10^{-6}$.

The four workers cover 120 angular panels paired with their reflected partners, over all 70 radial spans of the actual cubic input. Each radial span has 16 equal subcells. Both reflected Gram differences are included before integration. The central reference is exchange invariant, so its area and the cofactor-remainder bound are doubled on each pair. The remaining meridian and coordinate reflections account for the entire closed material sphere.

There are 28 independent cubic pieces in the first half and their exchanged partners in the second half. The actual position has cubic degree in local time, so its Gram difference has degree six. Exact integration of its seven time Bernstein coefficients per piece gives 196 coefficients. Spatial integration uses the degree-ten Bernstein averages, the polar first moments and the signed angular Taylor integrals of the affine calculation. The outward arithmetic gives
$$
 \int S_M(W)<.335054483,\qquad L_{\rm cub}<.00003233.
$$
The latter bounds the integrated remainder in (1) uniformly over all real times in these pieces. If $q_j$ are the 196 integrated cofactor coefficients, the returned enclosures imply
$$
 -.000180386604<q_j<.000053947942.                         \tag{2}
$$
The computation uses every time Bernstein coefficient. No interpolation between sampled area values enters the result.

## Compare with the actual initial area

The first cubic control is the start of the cubic part, not the initial time of the whole movie. Therefore the cubic job's comparison against its own first coefficient is not used for $A_t/A_0$.

Instead use the independent initial coefficient and uniform error from the affine estimate,
$$
 -.000005133411<p_0<-.000005133410,\qquad
 L_{\rm aff}<.00003334.
$$
Both integrations compare against the same exact area $A_*=\operatorname{area}(X)$. Their spatial partitions need not coincide. Thus
$$
 |A_t-A_*-q(t)|<L_{\rm cub},\qquad
 |A_0-A_*-p_0|<L_{\rm aff}.
$$
The convex-hull property of the time Bernstein coefficients, (2), and the displayed bounds imply
$$
 -.000240923194<A_t-A_0<.000124751353
$$
on all cubic pieces. Since $A_0>22.7066$, the upper ratio is less than $5.494057\cdot10^{-6}$ and hence less than $5.5$ ppm. The lower ratio is greater than $-11$ ppm. Combining with the affine lower bound of $-13$ ppm and its upper bound of $5$ ppm proves the full-clock assertion.

## The same normalized physical family

The physical normalization is multiplication by $\sqrt{A_0/A_t}$, followed by the already fixed material transport. Transport leaves each physical image unchanged. The original global reach is at least $.298773$, so
$$
 \operatorname{reach}(Z_t)
 \ge \frac{.298773}{\sqrt{1.0000055}}
 >.29877217>.10004305(2.986436).
$$
The scale at the initial and terminal times is one. The earlier common-metric, area-form and simultaneous-displacement arguments apply to exactly the same maps as before.

## Reproduction

[The complete cubic interval integrator](https://github.com/Rogerhu12/math-research-public/blob/b1d741d94fb8f1ddc54870f0b5ab63fb9ecb380a/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/b1d741d94fb8f1ddc54870f0b5ab63fb9ecb380a/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49177055275. The parameter file records every physical input hash, degree six in time, 16 spatial subdivisions and the 96 ppm certified full-domain tolerance. The actual summed output has 8400 paired spatial panels and 196 time coefficients. Its `integrated.json` SHA-256 is `03b4c6001b820e2ed34aff821f59ea340379d742311150e10aab3f1fd3737871`. archive 16710102331 SHA-256 c29d88a4ca57d86270570fe3ce2231b06823ea8503ee38224cd291e67a6b1f2b.
