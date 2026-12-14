# The first and last affine pieces change area by less than five ppm upwards

**Proved by interval arithmetic.** On the original [142-piece movie](./R940-the-entire-fixed-middle-motion-is-within-106-ppm-including-all-56-cubics-at-96-ppm.md), let $A_t$ be the true area and $A_0$ its initial area. Throughout the first 43 affine pieces and the exchanged last 43 pieces,
$$
 (1-13\cdot10^{-6})A_0<A_t<(1+5\cdot10^{-6})A_0.
$$
For the [exact-area normalized movie](./R940-a-continuous-thick-sphere-with-exact-material-area-and-sub-ppm-integrated-half-trace.md), these same 86 time pieces consequently have reach greater than $.29877225$. The initial diameter and the simultaneous displacement bounds of that result are unchanged. The remaining 56 cubic pieces need their own relative-area bound before this stronger tube estimate can be applied to the full interval.

## Integrate the actual polynomial difference

Use the actual reference middle $X$, with $W=X^*e$. All physical fields and the first link vector are the same as in the 106 ppm proof. On each of its 240 angular panels and 102 radial spans split the radial span into 16 equal pieces. At each such cell choose the positive definite midpoint matrix $M$ of an enclosure for the three entries of $W$. Define
$$
 P_M(H)=\frac{\operatorname{adj}(M):H}{2\sqrt{\det M}}.
$$
The Gram difference $H_t=F_t^*e-W$ is a degree-two polynomial in each affine time parameter. Its material radial degree is at most ten after the same polar cancellation as in the full-domain certificate.

Let $S_M(W)$ be one half of the eigenvalue spread of $M^{-1/2}WM^{-1/2}$, multiplied by $\sqrt{\det M}$. If the relative operator norm of $H_t$ against $W$ is at most $\epsilon$, then
$$
 \left|\sqrt{\det(W+H_t)}-\sqrt{\det W}-P_M(H_t)\right|
 \le \epsilon S_M(W)+\frac{\epsilon^2\sqrt{\det W}}{2(1-\epsilon)}.       \tag{1}
$$
Indeed the trace differential at $W$ has the second-order determinant remainder shown on the right. Conjugating the difference of the two trace functionals by $W^{1/2}$ gives two eigenvalues of opposite signs whose nuclear norm is exactly $S_M(W)$. Pairing against the normalized $H_t$ proves the first term. Here the full-domain certificate gives $\epsilon=106\cdot10^{-6}$ on every time of the 43 pieces.

Integrate the constant-cofactor functional exactly on the polynomial coefficients. Degree-ten Bernstein coefficients have integral $1/11$ and first moment $(i+1)/(11\cdot12)$. The latter supplies the actual factor $1-v$ on the polar span. Angular Taylor terms are integrated separately on the two half panels, preserving the sign of each monomial for the enclosed variable remainders. These are the integration rules of the [middle-area proof](./R940-the-actual-142-piece-sphere-has-exact-area-registration-and-integrated-half-trace-under-0562-ppm.md).

The four disjoint angular workers cover all 24480 original panels. There are three integrated time Bernstein coefficients per affine piece, hence 129 coefficients. The resulting integrated spread is strictly below $.312654933$. Formula (1), with the computed enclosure for the reference area, gives a uniform remainder strictly below
$$
                         L=.00003334 .
$$
Write $p_j$ for the 129 integrated coefficients. The initial coefficient and their extreme bounds satisfy
$$
 \begin{aligned}
  -.000005133411&<p_0<-.000005133410,\\
  -.000219167863&<p_j<.000036943871 .
 \end{aligned}
$$
Thus for every time on the stated pieces, by positivity of the time Bernstein weights,
$$
 -.000280714453<A_t-A_0<.000108757282.
$$
The previous full-domain estimate gives $A_0>22.7066$. Division proves the claimed relative bounds. The exchanged half has the same areas and its final area is $A_0$.

## Geometry and reproduction

Area normalization multiplies the physical image by $\sqrt{A_0/A_t}$. Its material transport has no effect on reach. The original reach is at least $.298773$, so the new lower bound on these pieces is
$$
       \frac{.298773}{\sqrt{1.000005}}>.29877225 .
$$
The scale at the initial and final time is one. This calculation changes the tube estimate for the already defined normalized physical family.

Use [the complete interval area integrator](https://github.com/Rogerhu12/math-research-public/blob/00db7b89519af344b20063c3d1bfbe65fe1081cc/topics/visible-flex-new-mechanism/scripts/r940_direct_material_cartesian_meridians_from_the_five_mode_waist_to_an_anisotropic_regular_pole.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/00db7b89519af344b20063c3d1bfbe65fe1081cc/topics/visible-flex-new-mechanism/computations/20261211-actual-cartesian-positions-from-the-five-harmonic-arclength-oval.json) in run 49177043116. The parameters specify 16 subdivisions and the original certified spectral tolerance, with all physical-source hashes. The returned integrated.json has SHA-256 0529466a13b47ebfe75c2e8153351e4ad183d13cbbec50f300b79d5f70e2b6cc. archive 16707768307 SHA-256 64876cd598183cf0da1fbff0a2c5610009e5e6b97326c3c025d11a81045c8b9c. The boolean tests for the five-ppm upper comparison against both the center and the initial area passed. The displayed constants above are outward roundings of the same interval results. No sampled-time estimate is used.
