# A complete geometric path through the two 7.5 ppm spheres with the full waist and polar metrics fixed

> **Corrected certificate.** The [order-19 primitive and affected-panel retest](./R940-correct-half-turn-enclosures-for-the-end-disks-and-the-full-thick-paths.md) completes the interval proof below. Use its angular constants and retested panels in place of the original even-order half-turn step.

**Proved.** There is a single continuous $C^2$ path of closed embedded spheres with initial diameter below $2.989$, reach at least $.299$ at every time, and at its actual last time $\delta_{\rm mat}>.901894879$ for either alignment sign and $\delta_{\rm E}>0$. One fixed comparison $g=(G_0+G_1)/2$, has relative error below $7.5\cdot10^{-6}$ everywhere at both ends and **zero** on the entire waist and both poles for every time. The full interior estimate throughout the motion is open. In particular this does not give a 1 ppm solution.

## The physical curves and the whole tube

Use exactly the two fields $Y_0(v,\theta),Y_1(v,\theta)$ in the [second arclength pair](./R940-two-higher-frequency-material-spheres-have-a-common-complete-gram-tensor-within-seven-and-a-half-ppm.md). Both physical fields here take the **same body angle**, before putting material labels on the surfaces. On the common disk first set
$$
 Z_t=(1-t)Y_0+tY_1,\qquad 0\le t\le1.
$$
Reflect across $z=0$ to close. The waist has zero vertical position, vertical radial derivative $L e_z$, and horizontal radial second derivative on both disks. The polar tangent plane has the same leading term $L(1-v)(\cos\theta,\sin\theta)$ on both disks, with a quadratic vertical Taylor term. Thus the interpolation has the required regularity in the original seam and polar charts. The pole heights exceed $.299$ by convexity.

Use [the whole-time verifier](https://github.com/Rogerhu12/math-research-public/blob/3b36953035f6214be605c2a5f179cb26a58ddfb3/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/3b36953035f6214be605c2a5f179cb26a58ddfb3/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 48850369854. The inherited input is the second arclength pair's **pair-1.npz**, archive 16554000457 SHA-256 ef8d6e1cbb6f8d371f8b03587f112f7229304c1b840d94e747c4de518089376f, member SHA-256 bb83622c6c4da25f8b43f4084983b01cb5c1fa36fb1ded679b4c5f9674c45dd7. The report **tube-2048.json** has SHA-256 7d92323aa2dbf7a14b80c8a14699be6968dbdec90c22339f125143e2c7ca38de in archive 16557529027 SHA-256 8777bbe65ed0cfd2cf49f49d4078d2cc7d23ff6cb7bc27ae769842910abc64cd.

The verification uses the same radial Bernstein and angular Taylor enclosure as in the [full two-disk proof](./R940-two-actual-arclength-end-spheres-have-a-complete-tube-and-a-common-full-tensor-below-135-ppm.md#whole-domain-verifier), with the following changes.

* Both angular expansions have offset zero. The half-turn symmetry reduces the check to 2,048 angular panels of width $\pi/2048$. The Taylor remainder of order 12 uses the whole panel. The precision is 154 bits. Only the physical input controls are treated as binary64. The prescribed constants and knots in the verifier have their displayed decimal values.
* Position, all scaled first and corrected second derivatives, and the divided polar fields in the first proof are linear functions of the actual physical map, with the same auxiliary frame in both disks. In particular every one of their radial controls on a fixed panel is affine in $t$. It suffices to take the interval hull of the radial controls at the two ends of a time interval. Bisecting in time uses their componentwise means, and bisecting in radius uses de Casteljau separately at those two ends. One must take these hulls **before** forming the nonlinear predicates.
* At every accepted leaf the scaled area is positive, vertical velocity is positive away from the pole with positive divided limit, both focal sign matrices are positive definite at radius $.299$, and $|T|X_{\rm hor}\cdot T_{\rm hor}>.299|T_{\rm hor}|^2$ away from the pole, with the divided limiting inequality on the last span. Here $T=V\times U$ uses the scaled angular and radial derivatives in that order. The previous initial-radius proof is unchanged. No intermediate radius bound or intermediate metric hypothesis is used.

There were **3,073,265** accepted leaves, maximum combined depth 12, and no failed or truncated cells. The [cylindrical criterion](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md) gives an embedding and reach at least $.299$ for each $Z_t$.

## Exact arclength and radial repair without tube loss

Write $C=1.0477$. Let $\ell_t$ be the physical length of the waist of $Z_t$. By the triangle inequality $\ell_t\le 2\pi C$. Regularity gives $\ell_t>0$. Set
$$
 a_t=2\pi C/\ell_t,\qquad
 H_t(\theta)=\frac{a_t}C\int_0^\theta|\partial_\theta Z_t(0,u)|\,du .
$$
This is a strictly increasing lift of a circle diffeomorphism with $H_t(\theta+\pi)=H_t(\theta)+\pi$. Both $H_0,H_1$ are the identity and $a_0=a_1=1$. Choose $\chi(v)$ equal to 1 up to $1/4$ and 0 from $3/4$ onward, using $1-10s^3+15s^4-6s^5$, $s=2v-1/2$, in between. Define
$$
 \rho_t(v)=v+\frac{a_t^{-1}-1}{2\pi}\sin(2\pi v),\quad
 u=\phi+\tfrac\pi2t,\quad
 \Theta_t(v,\phi)=u+\chi(v)(H_t^{-1}(u)-u),
 \qquad F_t(v,\phi)=a_t Z_t(\rho_t(v),\Theta_t(v,\phi)).
$$
Use this on both halves with the same mirrored convention. The radial derivative of $\rho_t$ is at least $a_t^{-1}>0$. The angular derivative of $\Theta_t$ is positive by convex combination. The radial function fixes 0 and 1 and is odd about each end in the corresponding centered coordinate. The angular correction is constant in radius near the seam and vanishes near the poles. Hence the joint change of coordinates and its inverse are $C^2$ on the double, also in Cartesian polar charts. The waist derivative never vanishes, so the inverse angles and all required spatial derivatives are continuous in time. The family is continuous in $C^2$.

Reach is multiplied by $a_t\ge1$. At the waist $\partial_v F_t=L e_z$ on the upper disk and the horizontal arclength speed is $C$ by the inverse function rule, hence the full Gram matrix is $\operatorname{diag}(L^2,C^2)$. At each pole the tangent map is $L$ times a rotation since $\rho_t'(1)=a_t^{-1}$, so the full polar tensor is $L^2 I$ there. At times zero and one the physical maps and their labels are precisely the already certified pair, including the quarter-turn of the terminal material angle. This proves the two displacement claims at one time, the two whole-disk metric bounds, and the all-time waist and polar equalities. The construction also allows replacing $\pi t/2$ by any continuous phase with the same endpoint values.

## Interior diagnostic

**Numerical evidence only.** The check printed before the enclosure refers to the raw path $Z_t(v,\phi+\pi t/2)$, before the arclength repair. The largest sampled relative error against the endpoint mean is $1.76062124$ near $(v,\phi,t)=(.53404,.563031,1/8)$ on 25 clocks, while the sampled endpoint error is about $.000006767$. The repaired path above is specified by the explicit integrals and the unique increasing inverse. This raw diagnostic is not an estimate for the corrected path. The next test must include its interior Jacobian.