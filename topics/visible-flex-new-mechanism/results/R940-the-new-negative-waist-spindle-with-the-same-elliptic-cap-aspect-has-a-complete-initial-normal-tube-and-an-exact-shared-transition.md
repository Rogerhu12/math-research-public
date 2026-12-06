# The new negative-waist spindle has a complete initial normal tube

**Proved for the initial sphere.** The parameter values are $\mu=-.08$, $\tau=1.851940238763785$, $\ell=.62$, $x=.4237197923624557$ and $\delta=.018$. The surface and its metric differ from the earlier reference with $\mu=0$. The enclosures below include the displayed decimal values and their nearest binary64 representatives.

Let $b=x-\delta$, $c=(1+\ell^2\tau^2)x$, $S=\tau\sqrt{1+(1+\ell^2\tau^2)x^2}$, $H=\ell S$ and $z_T=c+H$. The northern meridian of the complete surface of revolution has radius
\[
 R(z)=\tau\{\sqrt{1+z^2}+\mu z^2[1-(z/b)^2]^4\}\quad(0\le z\le b)
\]
on its waist. On $x+\delta\le z\le z_T$ it obeys $R^2=S^2-(z-c)^2/\ell^2$. Between these two pieces take the unique degree-at-most-five Hermite polynomial with the exact value, first derivative and second derivative of the stated pieces on their common rims. Reflect through the plane $z=0$. The waist profile is even at this reflection, the join has common two-jets by definition, and the pole is an ordinary ellipsoid pole. Positive $R$ on the open meridian gives an embedded $C^2$ initial sphere.

For $p=R'$ and $a=\sqrt{1+p^2}$ the magnitudes of the principal curvatures are $1/(Ra)$ and $|R''|/a^3$. The outward normal dotted with position is $(R-zp)/a$. Interval arithmetic on 1536 waist intervals and 768 Hermite intervals gives the bounds in the table below. Each of the three Bézier derivative nets on the joining piece comes from the same exact endpoint jets. The original calculation on the different $\mu=0$ surface supplies none of these interval conclusions.

In the positive cap the Euclidean distance from the origin satisfies
\[
 |X|^2=S^2-(z-c)^2/\ell^2+z^2\le S^2+c^2/(1-\ell^2).
\]
The largest principal curvature on the oblate ellipsoid is at most $S/H^2$. If $m=N_z$, its support relative to the origin is $\sqrt{S^2+(H^2-S^2)m^2}+cm$. This is concave in $m$, and $m$ increases from $-p/\sqrt{1+p^2}$ at the true seam to $1$ at the pole. Its minimum is bounded using only these two ends.

| Region | Upper absolute principal curvature | Lower outward radial support | Upper origin radius |
|---|---:|---:|---:|
| Complete waist | 1.856810 | 1.408129 | 2.039325 |
| Complete polynomial transition | .987639 | 1.386968 | 2.072103 |
| Entire closed surface | 1.856810 | 1.386968 | 2.534720 |

The resulting whole initial bounds are **diameter < 5.069438956778 and reach > .538558118182**. In particular .507 exceeds one tenth of the actual diameter and is a valid sufficient design target. The underlying directed calculation is run 47588199987, job 145888119692, with archive 15961412530, 7262607 bytes, SHA-256 `e74b60072d6191aa96d83bbbd7a1b7914706e2da92920378a7211a09bd2c00f2`; its initial certificate is `original-geometry.json`.

Here “support” means $X\cdot N$, which need not be a global support plane of the entire nonconvex closed surface. To justify the reach bound, fix any $r$ less than both the reciprocal of the complete curvature bound and the complete lower bound for $X\cdot N$. For each $|d|<r$, the signed parallel surface $X_d=X+dN$ is regular and $N\cdot X_d>0$. Its radial projection to the unit sphere is a local diffeomorphism. Compactness and the simply connected target make it a one-sheeted covering. Along every fixed radial ray the derivative of its radial distance with respect to $d$ is $|X_d|/(N\cdot X_d)>0$. Consequently all these parallels are mutually disjoint. Every point at distance less than $r$ from the surface has a closest point and lies on one of these signed normal segments. A second closest point would contradict injectivity of the family of parallels. Taking the limit gives the stated lower bound on reach. The diameter is at most twice the upper bound on the distance to the origin.

The associated nonlinear study changes the actual surface in time and must account separately for its induced metric, curvature, tube, and displacement.

[Directed verifier](../scripts/r940_certify_the_exact_original_tube_of_the_negative_waist_perturbation_before_its_finite_three_mirror_deformations.py) · [Parameters](../computations/finite-active-curvature-on-the-new-negative-waist-reference-20261206.json)
