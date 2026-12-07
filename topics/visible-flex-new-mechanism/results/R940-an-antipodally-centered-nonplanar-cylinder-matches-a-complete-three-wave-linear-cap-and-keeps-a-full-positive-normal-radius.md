# A nonplanar antipodally centered cylinder with congruent end data and a positive full normal radius

For this initial sphere the two caps have equal metrics. Central inversion carries the complete first cap, its mixed-curvature shoulder and the first cylinder edge to the second cap, shoulder and edge. The involution fixes no point of the middle circle. This allows the middle circle to leave its initial plane. On the actual nonlinear cylinder both ends and all their derivatives continue to satisfy the same fixed material involution, so only one complete cap boundary problem remains.

Use the [round cap and shoulder equations](R940-two-unequal-round-caps-match-a-two-wave-field-on-both-edges-of-a-finite-exact-developable-cylinder.md), now with $m=3$, $L=19/20$, $a=3/2$. Denote the end data of the upper shoulder by $p,U,W$. Measured from the upper seam, the central cylinder changes $W$ at the constant rate $3U/p^2$. Choose its entire length as $\ell=-2p^2 W/(3U)>0$. Its central circle then has $W_{\rm center}=0$. There the horizontal part of the material three-wave infinitesimal field vanishes and its vertical displacement is $-U\cos(3\theta)$. It obeys the antipodal material condition. Across the rest of the cylinder, mirror the upper shoulder and cap by $Y\mapsto-Y$ and shift its material angular coordinate by $\pi$. This produces a complete regular two-pole linearized isometry. The mixed derivatives at both cylinder seams follow from the same ODE; in particular the vanishing meridional curvature and its first derivative agree at the joins.

The fully outward-rounded reference data are
$$
.73592618\le p\le .73592868,\quad
-5.20526484\le U\le -5.20137955,\quad
.85405597\le W\le .86068110,\quad
.05924077\le\ell\le .05974533.
$$
The original diameter is between $3.83846562$ and $3.83897252$. Whole-reference support exceeds $.41210$ and $|\kappa_i|<2.20644$. The radial offset covering argument therefore gives initial reach at least $.41$. In particular $.385>.1D_0$.

## An actual all-time cylinder

Write $w=p\theta$, $h=H\cos(3\theta)$. Specify the material arclength tangent of its middle circle by
$$
\Gamma_w=\sqrt{1-h_w^2}\,e_\theta+h_w e_z .
$$
The derivative has unit norm, its integral over a period is zero, and it reverses after the half-period $\pi p$. Choose the integration constant so that $\Gamma(w+\pi p)=-\Gamma(w)$. Its height is exactly $h$. For its principal normal $n$, binormal $\mathcal B$, curvature $\kappa$ and $q=\tau/\kappa$ put
$$
u=w-vq(w),\qquad Y=\Gamma(w)-v[\mathcal B(w)+q(w)T(w)],
\qquad |v|\le\ell/2.
$$
The normal $n$ reverses at the half-period, $\mathcal B$ is periodic there, and $q$ reverses. It follows exactly that $Y(-v,u+\pi p)=-Y(v,u)$. The cylinder metric is $du^2+dv^2$ as long as $J=1-vq'>0$. Both complete edge six-jets transform by this rule, with the sign for each meridional differentiation. The derivative with respect to $H$ at zero agrees with the preceding whole-sphere infinitesimal isometry scaled by $-1/U$. For $H\ne0$ the central circle is nonplanar: its horizontal tangent traces the angle $\theta$ monotonically, and at $\theta=j\pi/3$ it has horizontal tangent along three distinct unoriented directions. Any plane containing it would be horizontal, which is ruled out by its nonconstant height.

For **all** $0\le H\le.028$ the directed boxes in angle and amplitude give $J>.90590$, $|q|<.94112$, $\sqrt{1-h_w^2}>.99342$ and the nonzero principal curvature is at most $2.57945$. The following two tests cover **every ordered pair on this cylinder**, including its edges.

* For shorter angular difference $|\theta_1-\theta_2|\ge1.65$, project the central chord onto the horizontal tangent of the angular midpoint. If $a_{\min}=\inf\sqrt{1-h_w^2}$, this gives $2pa_{\min}\sin(.825)$. The two ruling displacements cost at most $\ell\sqrt{1+\sup|q|^2}$. The net lower chord is $.99199>2(.385)$.
* For the remaining pairs, the material straight segment in $(u,v)$ stays within the strip. Its length is at most $L_c=\sqrt{(1.65p+\ell\sup|q|)^2+\ell^2}$. If $K_c$ is the upper curvature bound then $L_c K_c<3.281$. Since $K_c<2.58$ and $\cos(.11)>1-.11^2/2>2.58(.385)$, one has $\pi+2\arccos(.385K_c)>3.36$. The [ordered normal-ball comparison](R940-near-pair-normal-ball-certificates-on-one-sided-radial-minimal-annuli-only-use-curvature-up-to-the-actual-outer-cut.md) applies to the true geodesic segment. Its chord is nonzero because the integral of its unit tangent projected on its middle tangent is at least $2\sin(K_c L/2)/K_c>0$ for every positive length $L\le L_c$.

Thus the whole nonlinear cylinder is an embedding with a single ordinary normal strip for every $|t|<.385$ throughout this amplitude interval. A smooth nonlinear extension across its one inequivalent entire edge into a fixed-metric positive cap and shoulder, including all cross-collisions with that cap, remains open.

[Exact dyadic interval source](../scripts/r940_certify_the_complete_antipodally_centered_three_wave_cylinder_and_its_normal_strip.js)

## Fixed-metric polar projection

For an antipodal family with the specified three-wave first derivative, a degree $j$ horizontal field at the middle circle has antipodal sign $\left(-1\right)^{j+1}$, and its vertical component has sign $\left(-1\right)^j$. The quadratic degrees zero and six must therefore have zero vertical middle displacement, which is the condition $U_{\rm mid}=0$ there. Their tangential horizontal component is free. The six-wave homogeneous $U$ return is $-19.11403277$. Both actual quadratic returns were matched to within $1.4\,10^{-8}$ on the finest calculation. The remaining three-wave cubic return must have $W_{\rm mid}=0$. The squared angular strain source for a radial component at this odd order also vanishes at the middle: the first angular derivative is vertical there, and the second-order one is horizontal.

Propagating the admissible polar data through the entire positive cap, mixed shoulder, and half-cylinder gives the following numerical residuals in $W$, in the normalization of the unit hemisphere tangent:

| Cells per shoulder | Pole cutoff in radians | Forced cubic $W$ |
|---:|---:|---:|
| 256 | 0.004 | -7908.8138786 |
| 512 | 0.002 | -7908.8107228 |
| 1024 | 0.001 | -7908.8107356 |
| 1536 | 0.0006 | -7908.8107612 |

The computed homogeneous contribution is below $1.2\,10^{-16}$ in absolute value. On the finest grid the quadratic order join positions differ by less than $1.8\,10^{-14}$ and the largest checked quadratic strain coefficient is $1.41\,10^{-5}$. This supplies a numerical third-order obstruction for the specified $C^3$-in-time antipodal tangent and fixed initial metric. It does not exclude a less regular path or a new reference. The interval geometry and the exactly isometric central cylinder in the first two sections hold unchanged.

[Physical polar source](../scripts/r940_project_the_nonlinear_center_residual_on_the_antipodal_three_wave_sphere_without_a_midplane.py) · [Run 47734022858, job 146349731898, all four actual complete half-sphere coefficient fields](https://github.com/Rogerhu12/math-research-public/actions/runs/47734022858/artifacts/16022678483), 8,178,298 bytes, SHA-256 `4b60ed947081b43db5da6de618d36d62208352453b0846aa4b6d3c50ed0d090e`.
