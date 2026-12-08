# A complete fixed metric with the known negative shoulder through the weak circular wavefront

The material metric agrees with the previously constructed nonrotational annulus throughout the width $0.43$ on both sides of its actual plane cylinder. Only the two remaining caps were fitted to the twenty-seventh full physical sphere. The fit changes the target and the physical sphere still has a measurable strain.

## Intrinsic assembly and the physical annulus

Retain the cylinder of half-width $1.08$, with $s$ the actual waist arclength modulo $P=2\pi R$. At each end take $d(l)=0.12l$, $J''=d^2J$, $J(0)=1$, $J'(0)=0$, $0\le l\le0.43$. The [complete physical annulus](R940-two-long-periodic-common-metric-saddle-shoulders-have-reach-0944-and-a-sharp-necessary-diameter-test-for-the-closed-carrier.md) realizes $dl^2+J^2ds^2$ on both sides and has its own proved tube. The [circular Cauchy sector](R940-a-circular-arc-on-a-flat-waist-forces-the-actual-negative-curvature-development-even-for-a-C2-embedding.md) with $A=300$ has cumulative characteristic range at least $300\int_0^{0.43}0.12l\,dl=3.3282$. Thus its guaranteed circular subarc no longer reaches the new seam from the center of the radius-300 seat of half-length $3.10$. The full periodic shoulder remains available there by the independent existence result. No part of the unknown soft cap is being inferred from the disappearance of that circular sector.

Set $w_b=\int_0^{0.43}J^{-1}\,dl$ and $s_c=\exp(-2w_b/R)$. In the disk chart $t=|q|^2$ put $u=t/s_c$ on the new cap. Its metric in $q'=q/\sqrt{s_c}$ is $R^2 e^{A(u)}|dq'|^2$ with
$$
 A=\log b+2\log(1+0.0144R^2bu)+C(u),\qquad b=5s_c .
$$
The 21 independent controls of the cubic spline $C$ are chosen once; it vanishes for $u\le2^{-20}$. At $u=1$, putting subscripts $b$ on actual shoulder-end values, force
$$
 A=2\log J_b,\quad A'=-1-RJ'_b,\quad A''=-K_bR^2J_b^2/2-A'.
$$
These follow from $J=\sqrt u\,e^{A/2}$, $J_l=-(1+uA')/R$, and $K=-2e^{-A}(A'+uA'')/R^2$. They make the intrinsic splice $C^2$. Rescaling $b$ keeps the original polar metric in the original $q$ chart. To reconstruct the exact boundary controls use the differential equation for $J$ and the displayed $s_c$; the serialized double controls include rounded copies for evaluation.

The radius-comparison condition is $A\ge\log s_c+2\log(2/(1+s_cu))$. It compares to the same original round hemisphere. On the shoulder itself $J\ge1$, whereas the round circumference at the same conformal distance from the waist is at most one. Past the seam this gives the lower meridian-length estimate $0.43+2R(\arctan\sqrt{s_c}-\arctan\sqrt{s_cu})$. Using this estimate, the full signed-curvature upper bound, and the length-6.44 sufficient envelope for arbitrary waist arcs yields the positive-curvature Codazzi inequalities pointwise. The waist must satisfy the half-period, lower curvature and weak-region assumptions of the [all-arc proof](R940-a-circular-arc-on-a-flat-waist-forces-the-actual-negative-curvature-development-even-for-a-C2-embedding.md).

## Directed calculation and unchanged physical input

The regular solution for $J$ is $\sum_{j\ge0}a_j l^{4j}$ with $a_0=1$ and $a_j=0.0144 a_{j-1}/[(4j)(4j-1)]$. The calculation bounds the positive series and its derivative by their exact rational partial sums and geometric tails. Integrating a rational polynomial for $J^{-1}$ and bounding its product residual with $J$ encloses $w_b$. This gives $0.7511228030708644\le s_c\le0.7511228030708647$. Every cap radius was covered by 8,213 directed boxes. They give $|K|<0.295895$, the additional bound $|K|<0.00335$ immediately beyond the seam for $0.945\le u\le1$, both sufficient flux reserves above $0.00638644$, and the intrinsic half-area in $[104.28089442,104.35300292]$.

On the retained twenty-seventh physical sphere the two quadrature half-areas are $104.69324904$ and $104.71947624$. Using its same stored Green solution the new four density norms are $0.11085324,0.27839781,0.10552694,0.22447966$. The represented target areas are $104.33539841$ and $104.31698011$. These are finite-grid evaluations on a physical candidate. The long annular construction provides an exact realization of the initial portion of the metric; achieving both entire cap metrics with the same closed physical sphere, and proving its continuous global tube, remain open.

The target source is `60dd012b15b521c9958f6561b73ac6ce8bb742e2`, with intrinsic assembly in `32fbbcfe527d8c47848f92f977043cdf7671c155`. Trigger `5a481be1cb8d2c42f4081e5a8cf697d83dd660bc`, run `48108050203`, job `147625105982`, artifact `16190220222` (2,491 bytes, SHA-256 `07c1cd986d34ed25eba5a5dedda689771ff2c49d4573da0e9d5b2e3da883c27f`), member `one-physical-saddle-shoulder-and-regular-cap-metric.npz`. The recovered physical input is artifact `16187763462` from run `48103792264`. A different physical sphere requires its own area and density evaluation.

## All angular fluxes starting at the realized shoulder exit

Let $I$ be any angular interval of material length $L$, and write $A_I(l)=J(l)\int_I k(s,l)\,ds$. In the inward convention the distributional Codazzi equation gives $A_I'=[m]_{\partial I}+J'\int_I n\,ds$. On the actual initial shoulder $k>0$, $J'\ge0$, $n\le0$ and $|m|\le d=.12l$. The original waist supplies $k(s,0)=\kappa_\Gamma(s)$. Thus at $b=.43$,
$$
 0<A_I(b)\le \int_I\kappa_\Gamma(s)\,ds+2\int_0^b .12l\,dl
             =\int_I\kappa_\Gamma(s)\,ds+.022188 .
$$
For the complete circle the mixed endpoint terms cancel and $A_{S^1}(b)\le2\pi$. The $C^2$ uniqueness of the negative-curvature development fixes these data for any exact realization extending this waist.

At a later positive-curvature latitude, $k$ has one sign on the circle. Under $|\lambda_i|\le 1/r$, $|k|\ge rK$, $|n|\le1/r$ and $|m|\le(1-r^2K)/(2r)$. Integration from the shoulder exit therefore requires
$$
 r^2J(l)K(l)\le r\,\operatorname{avg}_I\kappa_\Gamma+
 \frac{.022188r+\int_b^l(1-r^2K)\,dt}{L}
 +\operatorname{Var}_{[b,l]}J .
$$
For the complete circle the middle fraction vanishes and the waist average is $1/R$. These are necessary for every exact realization with this waist and radius. They also apply to positive weighted angular tests by the interval decomposition described in the linked all-arc proof. No sign has been assigned to $k$ at the later latitude.

For this specific target, $r=.96$, 32,790 outward-rounded boxes cover all soft radii. For the underlying waist with the cited 6.44 arclength envelope, the least certified lower bounds on the two sufficient margins are $0.19159409$ for the complete circle and $0.04366763$ for arbitrary intervals. The cumulative integral starts at the actual shoulder exit. Source blob `5e30e5383497c7f79baf03132b88413215468b2e`, trigger `8e2079c405916a426a5c2f4d83e94593945dd0f6`, run `48110871858`, job `147635213087`. The certificate is `true-end-of-shoulder-angular-Codazzi-bounds.json` in artifact `16188509825` (854 bytes, SHA-256 `10b5ddbf66835c198493258fdd73c27fe0b92e74c1d482361d2b3354423fb663`). The subsequent Fourier transport in that same job lost positive $p$ on its first trial step at outer log radius $.00045$. It produced no continued two-jet field. The signed angular certificate was saved before the transport began.
