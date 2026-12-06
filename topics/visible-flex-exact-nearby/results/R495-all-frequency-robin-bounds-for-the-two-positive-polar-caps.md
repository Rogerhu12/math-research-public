# All-frequency Robin bounds on the two positive polar caps

**Statement.** Use the 1923-node, degree-46 balanced acceleration scalar, its binary64 nodal jets and its continuous radial definition (degree seven on the two positive pieces, with degree up to nine on the central balancing interval) in [the replay](../notes/2026-12-06-e68bc6c3-R487-sixth-order-replay.mjs). Its metric has $\eta=2.490905887275272\,10^{-6}$ and zero independent log-radius control. On each side place the genuine R484 regular polar cap at the physical Dirichlet trace of the trial. Between its small cut and the adjacent simple turn use the fixed-type self-adjoint linearization of R476 on the explicit trial. The cutoff takes values in $[0,1]$. It equals zero next to each polar cut and one at conformal distance at least $.5$ from each cut. Interpret this operator by its weak form with common trace and oriented conormal at the small cut.

Cut each positive region a conformal distance $.24$ from its turning circle toward its pole. The entire remaining polar region has a Dirichlet-to-Neumann map bounded below by a real multiplication operator. With $d\theta$ as boundary measure the map obeys
$$
 \Lambda_{\rm south}\succeq-6.7 I,\qquad
 \Lambda_{\rm north}\succeq-2.7 I .
$$
These inequalities cover the constant, low and arbitrarily high angular modes and require no separate bound on the trial residual. Each truncated region admits a positive weak supersolution, normalized to one at the small cap interface. It is greater than $.24$ in the south and $.14$ in the north.

There is a second, conditional conclusion for the same scalar. If $|F|\le1/600$ on both positive pieces of the explicit trial, these supersolutions can be chosen on the whole positive caps up to their turning circles with $f>.28$ and $f>.08$, respectively. After division by $f$ and subtraction of its boundary conormal, the true turning-boundary operator is sandwiched between the free- and fixed-far-boundary operators of the positive collar of length $.24$. This is a statement on quadratic forms before Fourier projection. The numerical angular interaction of this collar with the negative band remains a separate question.

## The scalar comparison equation

Write $g=w^2(d\tau^2+d\theta^2)$, $u=w_\tau/w$, $k=w^2K$, $B=\nabla_g^2 v-g$, $W=2v-|dv|_g^2$ and $F=\det_g B-KW$. Subscripts $ss,tt,st$ on $B$ denote the orthonormal meridian, parallel and mixed entries. Set $p=v_\tau$ and $V_3=2K+3F/W$. The fixed-type correction changes only the angular part of the divergence form. For any radial function $y$ its contribution vanishes exactly, and
$$
 w^2W^{3/2}\widetilde L y=
 B_{tt}y_{\tau\tau}+
 [u(B_{ss}-B_{tt})+pV_3]y_\tau-w^2V_3y .
$$
Indeed the Hessian entries are $(y_{\tau\tau}-uy_\tau)/w^2$ and $uy_\tau/w^2$. Take conformal time $t$ increasing toward the turn, with $\sigma=dt/d\tau=1$ on the south and $-1$ on the north. Put
$$
 A=-w^2 V_3/B_{tt},\qquad C=\sigma[u(B_{ss}-B_{tt})+pV_3]/B_{tt}.
$$
Where $B_{tt}<0$, a continuous piecewise affine nonnegative $z$ with $z'\ge z^2-Cz+A$ gives a supersolution $f=\exp(-\int z\,dt)$. The coefficient $A$ in this display is a scalar.

For the unconditional computation use the identity $V_3=3\det_g B/W-K$. For the separate conditional computation use $V_3\in2K+[-.005,.005]/W$. Both computations retain the signed coefficients on each closed angular cell. No differentiation of $F$ is used.

## The genuine inner caps and the interface

The complete physical angular traces have means in $(2.21187,2.21188)$ and weighted mean-free norms below $8.317\,10^{-7}$ and $1.764\,10^{-8}$. The weights are $(3j)(3j-.9997)1.01^j$. These are outputs of the full rational Möbius recurrence, including the angular tail. The chart and mean monotonicity in [the polar input proof](../notes/2026-12-06-e68bc6c3-R487-low-port-charts.md) now apply. The R487 full metric window bounds the northern radius scale below by $1.4$ using the certified north mass and logarithmic perturbation. The southern radius is $e^{-4}$. Thus $H_0=\sqrt{K(\mathrm{pole})}<1$ on each cap, the outward material slope is $>.9997$ and the cut radius $w_c<.01832$. The corresponding signed center satisfies $2.09<|d_0|<2.12$. These constants can be substituted into [the true cap energy proof](../notes/2026-12-06-e68bc6c3-R487-low-port-energy.md). Throughout either cap $2.087<|d|<2.123$ for $d=(X-O)\cdot N<0$, the two curvatures lie between $.9803H_0$ and $1.02H_0$, and $K\le H_0^2$. Also $|X-O|<2.2$ by the true boundary tangential estimate and the meridian length $<.01833$.

Let $s$ be outward meridian arclength from the regular pole. On the genuine cap take $f_0=1-1.2s^2$. It is smooth at a regular pole. After division by $w^2 B_{tt}$ the radial operator on this function is
$$
 f_{0,ss}+\frac{\sigma(uB_{ss}+2Kp)}{w B_{tt}} f_{0,s}
       -\frac{2K}{B_{tt}}f_0.
$$
The first derivative coefficient is positive since $B=d\,\mathrm{II}$, $\sigma u>.9997$, $|p|\le2.2w$ and $w<.01832$. The positive zeroth-order coefficient is less than $2/(2.087\cdot .9803)<1$. This proves strict supersolution on the inner cap. Rescale $f_0$ to one at the cut. As $s_c\le w_c/.9997$, its outward logarithmic decay there is less than $2.41w_c^2$. Its positive principal normal coefficient is at most $1.02/(2.087)^2<.235$.

On the explicit trial the same normal coefficient is $d_a=-B_{tt}W^{-3/2}>.06$ at either interface. The checker starts the outer logarithmic decay $z$ at $16$ times the upper bound of $w^2$ on the adjoining panel. Since $16(.06)>2.41(.235)$, the outward derivative of $f$ weighted by the positive principal coefficient decreases at the interface. Consequently its negative divergence has a nonnegative interface measure. The comparison works with the two actual coefficients on the two sides of the cut.

## Closed boxes and the quadratic-form sandwich

Use the [coefficient kernel](../notes/2026-12-06-e68bc6c3-R487-positive-tail-supersolution.mjs), the [input wrapper](../notes/2026-12-06-e68bc6c3-R487-positive-cap-comparison-check.mjs) and the [1923-node receipt](../notes/2026-12-06-e68bc6c3-R495-polar-cap-1923-receipt.json). The first kernel uses the full integrated Bernstein controls of the scalar, the R487 metric with its actual $\eta$, and 256 closed angular cells on the reflected half-period in the Möbius angle. The second angular derivative supplies the linear interpolation error on every cell. The 128-bit arithmetic rounds each endpoint outwards. The 21-bit angular transform checks the exact integer accumulator range before using binary64 integer arithmetic. In either positive piece the independent log-radius control has zero support. Parts of a bounding material panel beyond the guaranteed turning bracket may be enclosed. The supersolution is restricted to the actual positive region.

For a closed time panel and nonnegative proposed value $x$, let $J(x)$ be the maximum of $x^2-\underline C_i x+\overline A_i$ over its closed angular cells. This is convex. On each subinterval the checker chooses the endpoint value and an affine slope at least $\max(J(x_0),J(x_1))$ with a positive margin. The duration of a substep is rounded upwards in computing its endpoint. The exact affine slope joining the resulting dyadic endpoints is at least the trial slope. This proves the pointwise differential inequality everywhere within each open substep. The upper trapezoidal sum for $\int z$ gives the lower bound on $f$. On the pieces where the fixed-type cutoff can differ from one, the kernel verifies $\det_g B>0$ and $B_{tt}<0$ directly. Elsewhere R487 gives positive determinant in the open cap. The simple turn itself is allowed as limiting boundary.

For the positive principal tensor $a$ in the density of the self-adjoint form $\mathcal E[y]=\int a\nabla y\cdot\nabla y+q y^2$, integration by parts gives
$$
 \mathcal E[fZ]=\int f^2 a\nabla Z\cdot\nabla Z+
       \int f(\widetilde Lf)Z^2+
       \int_{\partial}f(a\nabla f\cdot n)Z^2 .
$$
Here $\widetilde Lf$ includes the integration density. Therefore the Dirichlet-to-Neumann operator on the truncated cap is bounded below by $(a\nabla f\cdot n)/f=-d_a z$. Dirichlet coercivity follows from the transformed positive form on the compact cap. In the conditional comparison, removing the boundary multiplier leaves a nonnegative far-boundary operator for the entire polar remainder. Minimizing the collar form with a free far trace gives a lower bound. Fixing that trace to zero gives an upper bound. This reasoning passes by density to the turning boundary, whose simple degeneracy has weights comparable in drift coordinates to $|Z_t|^2+t|Z_\phi|^2$. The trace space there is $H^{1/3}$ by scaling each Fourier mode on $t\sim |n|^{-2/3}$.

## A geometric identity for the unmodified linearization

For any scalar with $v>0$ and $W>0$, set $r=\sqrt{2v}$ and $\bar g=(g-dr\otimes dr)/r^2$. For every smooth $h$ the exact identity on this scalar is
$
 D(W^{-3/2}F)[rh]
 = r W^{-3/2}\operatorname{cof}_g B:(\nabla_{\bar g}^2h+h\bar g)
 -F W^{-5/2}[rh-\langle\nabla_gv,\nabla_g(rh)\rangle_g] .
$
View the given metric as the graph $r=r(x)$ inside the cone $dr^2+r^2\bar g$. The ambient Hessian of $r^2/2$ equals the cone metric. Thus $B=\mathrm{II}\,\nu(v)$ and $\nu(v)^2=W$. The ambient Hessian of $rh$ has zero radial slots and horizontal restriction $r(\nabla_{\bar g}^2h+h\bar g)$. Also $\nu(v)\nu(rh)=rh-\langle\nabla_gv,\nabla_g(rh)\rangle_g$. Contracting the tangential Hessian with the material cofactor uses $\operatorname{cof}B:B=2(KW+F)$, and the linearized zeroth-order term supplies the remaining $-F$. The Gauss equation in the cone gives $K_{\bar g}=1-(2v/W)^2F$. At an exact solution, the three spherical linear functions on the developed unit sphere yield the translation Jacobi fields. These identities do not require the radial estimate above.

This result supplies positive cap comparisons for the specified linearization. The infinite angular interaction with the negative band, the full mixed-type inverse, its nonlinear correction and the completed surface continue to require proof.
