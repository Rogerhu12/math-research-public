# All-frequency Robin bounds on the two positive polar caps

**Statement.** Use the 1923-node, degree-46 balanced acceleration scalar, its binary64 nodal jets and its continuous radial definition (degree seven on the two positive pieces, with degree up to nine on the central balancing interval) in [the replay](../notes/2026-12-06-e68bc6c3-R487-sixth-order-replay.mjs). Its metric has $\eta=2.490905887275272\,10^{-6}$ and zero independent log-radius control. On each side place the genuine R484 regular polar cap at the physical Dirichlet trace of the trial. Between its small cut and the adjacent simple turn use the fixed-type self-adjoint linearization of R476 on the explicit trial. The cutoff takes values in $[0,1]$. It equals zero next to each polar cut and one at conformal distance at least $.5$ from each cut. Interpret this operator by its weak form with common trace and oriented conormal at the small cut.

Cut each positive region a conformal distance $.24$ from its turning circle toward its pole. The entire remaining polar region has a Dirichlet-to-Neumann map bounded below by a real multiplication operator. With $d\theta$ as boundary measure the map obeys
$$
 \Lambda_{\rm south}\succeq-6.7 I,\qquad
 \Lambda_{\rm north}\succeq-2.7 I .
$$
These inequalities cover the constant, low and arbitrarily high angular modes and require no separate bound on the trial residual. Each truncated region admits a positive weak supersolution, normalized to one at the small cap interface. It is greater than $.24$ in the south and $.14$ in the north.

There is a second, conditional conclusion for the same scalar. If $|F|\le1/600$ on both positive pieces of the explicit trial, these supersolutions can be chosen on the whole positive caps up to their turning circles with $f>.28$ and $f>.08$, respectively. After division by $f$ and subtraction of its boundary conormal, the true turning-boundary operator is sandwiched between the free- and fixed-far-boundary operators of the positive collar of length $.24$. This is a statement on quadratic forms before Fourier projection. The numerical angular interaction of this collar with the negative band remains a separate question.

## The phase-corrected 7232-node scalar

For the degree-96 scalar with state SHA-256 `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203`, the same whole-cap construction holds unconditionally. The two metric controls are $\eta=4.061398403453756\,10^{-6}$ and $\lambda_m=6.581255954053919\,10^{-7}$. The [joint interval receipt](../notes/2026-12-06-e68bc6c3-R487-continuous-physical-residual-receipt.json) identifies its physical clock hash, the Riccati proof on both caps, and an independent interval proof on all 11,906 closed radial cells and all angles that $|F|<1.885\,10^{-9}<1/600$. The cap wrapper used in that run passes the actual $\eta$ and takes the independent phase control to be zero inside its cap metric oracle. This gives exactly the stated cap metric: the added log-radius function and all its derivatives are supported in $.1332219172273146<T<1.5679708026278926$, strictly inside the negative band. Both complete positive-side comparison intervals, including the small overshoot of their terminal bounding panels, are disjoint from this support. Thus $w,u,k$ agree there pointwise with their values for $\lambda_m=0$; the integrated scalar jets used in the form are those of the final physical state. The residual checker in the same run uses the actual nonzero phase parameter on the whole annulus. The genuine R484 polar inputs at the two ends satisfy the complete angular norm bounds stated below. The following outward bounds apply up to the actual turning curves in the original material measure $d\theta$.

| Region | Lower bound on $f$ | Upper bound on $z=-d(\log f)/dt$ toward the turn | Upper bound on $d_a=-B_{tt}W^{-3/2}$ on the positive trial piece | Whole-cap lower bound on $\Lambda$ |
| --- | ---: | ---: | ---: | ---: |
| South | $.40214326728$ | $1.27551544394$ | $1.347590$ | $-1.720 I$ |
| North | $.23261053485$ | $3.04280989653$ | $.459476$ | $-1.399 I$ |

Here $f=1$ at the small polar cut. The caps satisfy the correct conormal interface inequality because the shell coefficient there exceeds $.06$, while the regular R484 side obeys the polar bounds below. The Riccati checks used 2,212 and 5,201 subintervals, respectively. In each case $-d_a z$ gives the displayed boundary multiplication lower bound. The full complementary and Cayley estimates below therefore apply to this final scalar with these actual supersolutions. The complete endpoint conormal of a solution and the conormal of a prescribed scalar trial are separate quantities.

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

## A full-cap error bound from a radial primitive

Let $t$ increase from the turn towards the pole. On $0<t<L$ transport the material angle by the drift which diagonalizes the positive form. Denote the transported angle by $\phi$ and write the form, with its integration density included, as
$
 E(z)=\int (a|z_t|^2+c|z_\phi|^2+q|z|^2)\,dt\,d\phi .
$
Here $a>0$ and $c>0$ for $t>0$, with $c$ vanishing linearly at the turn. Suppose a complete-cap positive radial supersolution $f$ is available, as in the conditional conclusion above. Normalize $f(0)=1$. For a smooth trace $h$ take any trial $z$ with $z(0)=h$ and $z(L)=0$, extended by zero across the rest of the cap. Define
$
 G(t)=a(t)z_t(t)+\int_t^L
       [q(s)z(s)-\partial_\phi(c(s)z_\phi(s))]\,ds .
$
For the true weak Dirichlet-to-Neumann form $\Lambda$ of the entire cap,
$
 0\le E(z)-\langle h,\Lambda h\rangle
 \le \int_0^L\!\!\int
 \frac1{a(t)}
 \left|G(t)+\int_t^L\frac{f'(s)}{f(t)}G(s)\,ds\right|^2d\phi\,dt. \tag{1}
$
The inequality allows $z_t(L)$ to be nonzero. Piecewise smooth radial trials follow by subdivision or density. A family of trial columns gives the matrix inequality by applying (1) to every linear combination. Neither the cap beyond $L$ nor the Fourier space of the actual minimizer is truncated.

To prove it, put $y=z/f$, $a_f=f^2a$, $c_f=f^2c$, and $d_f=f[-(af')_t+qf]\ge0$. The boundary multiplier from the ground-state identity is the same for the trial and the true minimizer at $t=0$. All remaining terms outside the collar, including regular pole and interface terms in the transformed full-cap form, are nonnegative. Define the three dual fields
$
 b=c_fy_\phi,\qquad e=d_fy,\qquad
 p(t)=\int_t^L(\partial_\phi b-e)\,ds .
$
They satisfy $p(L)=0$ and $p_t+\partial_\phi b=e$. For any transformed trace extension $Y$, integration by parts gives
$\operatorname{Re}\int (p\,\overline{Y_t}+b\,\overline{Y_\phi}+e\,\overline Y)
=-\operatorname{Re}\int p(0)\,\overline h$. Completing three squares yields a common lower bound for the energies of all extensions. At $y$ the excess above that lower bound is exactly $\int|a_f y_t-p|^2/a_f$ because $b=c_fy_\phi$ and $e=d_fy$. The dual terms at zeros of $c_f$ or $d_f$ are interpreted as zero wherever the corresponding flux vanishes. The trial energy is an upper bound for the minimizer. Integration by parts of $(af')_t$ gives
$
 a_fy_t-p=afz_t+\int_t^L
 [a f' z_s+q f z-\partial_\phi(c f z_\phi)]\,ds
 = f(t)G(t)+\int_t^L f'(s)G(s)\,ds .
$
The endpoint term at $L$ vanishes since $z(L)=0$. This proves (1). The formula for $G$ uses first radial derivatives of the trial and no radial derivatives of $a,c,q$.

The same field controls the complete conormal. Write $B_f=-a(0)f'(0)$ for the boundary multiplier and $\widehat\lambda(h)=-p(0)+B_f h$. If $\delta(h)^2$ denotes the right side of (1), then for every test trace $g$,
$
 |\langle g,\Lambda h-\widehat\lambda(h)\rangle|
 \le\delta(h)\,\langle g,(\Lambda-B_f)g\rangle^{1/2}. \tag{2}
$
Indeed let $Y_g$ be the exact transformed extension of $g$. Its weak equation allows the extension $z/f$ of $h$ in place of the true one when pairing with $Y_g$. Subtracting the dual identity leaves exactly $\int (a_fy_t-p)\overline{(Y_g)_t}$. The full-cap ground-state identity bounds the $a_f$-weighted norm of $(Y_g)_t$ by the right-hand energy of $g$. This argument puts no restriction on the angular spectrum of $g$. At the near boundary
$\widehat\lambda(h)=-a(0)z_t(0)+G(0)+\int_0^L f'(s)G(s)\,ds$.

Here is a bounded Hilbert-space port for (2). Take a strictly positive reference trace operator $T$ with form domain $H^{1/3}$, for example a positive multiple of $\langle D_\phi\rangle^{2/3}$. Transport its form and all conormals in the same boundary measure. Set $B=\Lambda-B_f\ge0$, $A=T^{-1/2}BT^{-1/2}$ and $\mathcal R=(A-iI)(A+iI)^{-1}$. This reflection is unitary on $L^2$ by self-adjointness. Write $\widehat B(h)=\widehat\lambda(h)-B_f h$, and form the complete trial input and output
$
 i_h=T^{-1/2}(\widehat B(h)+iTh),\qquad
 o_h=T^{-1/2}(\widehat B(h)-iTh).
$
Then
$
 \|o_h-\mathcal R i_h\|_2\le\sqrt2\,\delta(h),\qquad
 \|\mathcal R e-o_h\|_2\le\|e-i_h\|_2+\sqrt2\,\delta(h) . \tag{3}
$
To see this, (2) represents $T^{-1/2}(\widehat B(h)-Bh)$ as $A^{1/2}\xi$ in the form dual, with $\|\xi\|_2\le\delta(h)$. This is the Riesz representation on the closure of the range of $A^{1/2}$ and permits a kernel. The discrepancy in (3) is $(I-\mathcal R)A^{1/2}\xi$. The spectral bound is $\sup_{x\ge0}2\sqrt{x}/|x+i|=\sqrt2$. Thus an explicitly tested incoming mode can have an enclosure on its **entire** reflected angular output. Coupling this port to a physical negative-band flux must retain $B_f$ and the chosen $T$.

For a coarser bound, assume $|f'/f|\le S$ and $0<m\le a\le M$ on the chosen active collar. The right side of (1) is at most
$
 \left[1+\sqrt{M/m}\,(\exp(SL)-1)\right]^2
 \int_0^L\!\!\int |G(t)|^2/a(t)\,d\phi\,dt
$
by the one-dimensional convolution bound with kernel $S\exp(Ss)$ on $[0,L]$. The actual full-cap supersolutions from the 1923-node conditional receipt give $S<2.613$ on the south and $S<7.432$ on the north. For an active length $L\le .06$ the respective exponential increments are less than $.171$ and $.563$. The oscillatory cross-mode matrix and the positive coefficients of a chosen final scalar must still be evaluated on that same scalar.

## A geometric identity for the unmodified linearization

For any scalar with $v>0$ and $W>0$, set $r=\sqrt{2v}$ and $\bar g=(g-dr\otimes dr)/r^2$. For every smooth $h$ the exact identity on this scalar is
$
 D(W^{-3/2}F)[rh]
 = r W^{-3/2}\operatorname{cof}_g B:(\nabla_{\bar g}^2h+h\bar g)
 -F W^{-5/2}[rh-\langle\nabla_gv,\nabla_g(rh)\rangle_g] .
$
View the given metric as the graph $r=r(x)$ inside the cone $dr^2+r^2\bar g$. The ambient Hessian of $r^2/2$ equals the cone metric. Thus $B=\mathrm{II}\,\nu(v)$ and $\nu(v)^2=W$. The ambient Hessian of $rh$ has zero radial slots and horizontal restriction $r(\nabla_{\bar g}^2h+h\bar g)$. Also $\nu(v)\nu(rh)=rh-\langle\nabla_gv,\nabla_g(rh)\rangle_g$. Contracting the tangential Hessian with the material cofactor uses $\operatorname{cof}B:B=2(KW+F)$, and the linearized zeroth-order term supplies the remaining $-F$. The Gauss equation in the cone gives $K_{\bar g}=1-(2v/W)^2F$. At an exact solution, the three spherical linear functions on the developed unit sphere yield the translation Jacobi fields. These identities do not require the radial estimate above.

This result supplies positive cap comparisons for the specified linearization. The infinite angular interaction with the negative band, the full mixed-type inverse, its nonlinear correction and the completed surface continue to require proof.

## Equilibrating an arbitrary trial in the original material angle

The full-cap conormal test can be implemented without computing the transported angular coordinate or its derivatives. Let $t$ increase from the genuine turning circle into its positive collar of length $L$. In $(t,\theta)$ write the material principal form as
$$
 a|z_t+d z_\theta|^2+k e|z_\theta|^2,\qquad
 A=\begin{pmatrix}a&ad\\ad&ad^2+ke\end{pmatrix}.
$$
Here $a,e>0$ and $k$ has a simple zero at $0$. The sign of $d$ is taken in the indicated inward clock. Keep the positive complete polar supersolution $f(t)$, normalized by $f(0)=1$, and the original potential density $q$. For a smooth material trial $z(0,\theta)=h(\theta)$, $z(L,\theta)=0$, define its two material fluxes $s=(A\nabla z)_t$, $b=(A\nabla z)_\theta$ and
$$
 G(t)=s(t)+\int_t^L[qz-\partial_\theta b](r)\,dr,\qquad
 B(t)=f(t)G(t)+\int_t^L f'(r)G(r)\,dr .
$$
Fix $0<\ell\le L$. Put $\chi(t)=(1-t/\ell)(1-3t/\ell)$ on $[0,\ell]$ and zero thereafter, so $\Psi(t)=\int_t^L\chi(r)\,dr=-t(1-t/\ell)^2$ there and vanishes thereafter. With $d_0=d(0,\theta)$, set
$$
 P(t)=B(t)+\Psi(t)\partial_\theta(d_0B(0)),\qquad
 E_\perp(t)=\chi(t)d_0B(0)-d(t)P(t).
$$
Then the complete-cap energy and conormal estimates above hold with the **material** quantities
$$
 \delta^2=\int_0^L\!\int\left[\frac{|P|^2}{f^2a}
                  +\frac{|E_\perp|^2}{f^2ke}\right]d\theta\,dt,
 \qquad \widehat\lambda(h)=-s(0)+B(0). \tag{4}
$$
The angular measure is the one used for the original form. At $t=0$ the identity $E_\perp(0)=0$ holds for the whole angular function. With bounded first $t$ derivatives there, the second integrand is $O(t)$. At interior radial trial seams the formula requires the continuity needed for the integrated balance or the corresponding piecewise flux jumps. A smooth trial at the turning circle suffices for the stated integrability. No specification of the minimizer's far angular spectrum occurs in (4).

To prove this, use $y=z/f$, true transformed flux $\sigma=f^2A\nabla y$, and nonnegative transformed potential $d_f=f[-\operatorname{div}(A\nabla f)+qf]$. Its angular dual flux first equals $\sigma_\theta$. Set $p_0(t)=\int_t^L(\partial_\theta\sigma_\theta-d_fy)\,dr$. Substitution gives $\sigma_t-p_0=B$: the derivative $\partial_\theta(adf')$ cancels algebraically, and integration by parts in $(af')_t z$ uses $z(L)=0$. Define the final pair
$$
 p=p_0-\Psi\partial_\theta(d_0B(0)),\qquad
 b_*=\sigma_\theta-\chi d_0B(0).
$$
It satisfies $p(L)=0$, $\partial_t p+\partial_\theta b_*=d_fy$, and $p(0)=p_0(0)$. Completing the dual square gives exactly (4), since $\sigma_t-p=P$ and $\sigma_\theta-b_*-d(\sigma_t-p)=E_\perp$. The boundary multiplier $-af'h$ at the turn cancels in $-p(0)-af'h=-s(0)+B(0)$. Pairing against the true extension of an arbitrary trace now proves (2) and the unitary output estimate (3) in the original material measure. The integral of $\chi$ being zero is what permits matching the transverse error at the turning circle without disturbing either endpoint radial dual flux.

A material carrier $z=e^{in\Phi_0(\theta)}b_0(t,\theta)$ can be treated by using $\partial_\theta+in\Phi'_0$ on its amplitudes. Both radial integrals in (4) keep the same carrier. Thus interval calculations need resolve the actual complex amplitudes, all radial primitives, and their angular derivatives; they need not tile the physical circle on the carrier wavelength solely to bound its modulus. This estimate supplies the full outgoing error for such a trial once those quantities have been bounded on the chosen scalar.

### A direct strong-residual price on the actual two caps

For a material trial with $z(L)=z_t(L)=0$, define the inward-clock strong residual $\mathcal R=\operatorname{div}(A\nabla z)-qz$ and $R_*=\sup_{0<t<L}\|\mathcal R(t)/\sqrt{a_{\rm mat}(t)}\|_2$, with $a_{\rm mat}$ the material $tt$ coefficient. A piecewise trial with continuous full radial flux also qualifies. Take any positive trace normalization of form domain $H^{1/3}$ satisfying $T\ge T_0 a_{\rm mat}(0)$ in the material measure. Build the incoming and outgoing pair in (3) using the **material trial flux** $-s(0)$ in place of $\widehat\lambda(h)$, still subtracting $B_fh$ in that formula. Then
$$
 \|o_z-\mathcal R_{\rm cap} i_z\|_2
 \le M_L\left(\frac{2L}{\sqrt{T_0}}+\sqrt{\frac23}\,L^{3/2}\right)R_*,
 \quad
 M_L=\sup_{0\le t\le s\le L,\phi}
       \frac{f(s)}{f(t)}\sqrt{\frac{a(s,\phi)}{a(t,\phi)}} . \tag{5}
$$
Here $a$ under the supremum is the transported positive coefficient $a_{\rm mat}J$ in (1), and $\mathcal R_{\rm cap}$ is the unitary Cayley reflection. This estimate avoids both computing a numerical characteristic map and differentiating an equilibrated trial flux at the entrance.

Indeed, in the true diagonalizing angle the strong residual density transforms to $J\mathcal R$ and its weighted norm to $\|\mathcal R/\sqrt{a_{\rm mat}}\|_2$. The higher endpoint flux being zero, $G(t)=-\int_t^L J\mathcal R\,ds$, hence $B(t)=-\int_t^L f(s)J\mathcal R\,ds$ by interchanging the two integrals. Formula (1) gives $\delta\le M_L L^{3/2} R_*/\sqrt3$. At the entrance $\|B(0)/\sqrt{a(0)}\|_2\le M_L L R_*$, also in material measure when the flux density and coefficient are correctly converted. Omitting $B(0)$ changes the Cayley discrepancy by $(I-\mathcal R_{\rm cap})T^{-1/2}B(0)$; unitarity bounds its norm by $2M_L L R_*/\sqrt{T_0}$. This proves (5). A test with nonzero far flux requires its additional boundary term.

For the final phase-corrected scalar, $a_{\rm mat}=b/W^{3/2}$, $b=-B_{22}$, and the [true transported-coefficient bounds](../notes/2026-12-06-e68bc6c3-R498-whole-positive-cap-form-in-the-curvature-angle.md) give the following directed prices. The last two columns multiply the entire material residual $R_*$, including every angular mode. Here $T_0=256$; for example $T=a_{\rm mat}^{1/2}(256I+\langle D_\theta\rangle^{2/3})a_{\rm mat}^{1/2}$ qualifies.

| $L$ | $M_L$, south | $M_L$, north | Full south output error per $R_*$ | Full north output error per $R_*$ |
|---:|---:|---:|---:|---:|
| $.0125$ | $1.02813$ | $1.08777$ | $.002780$ | $.002941$ |
| $.025$ | $1.06985$ | $1.18356$ | $.006797$ | $.007519$ |
| $.04$ | $1.16260$ | $1.30917$ | $.013408$ | $.015098$ |
| $.0625$ | $1.32371$ | $1.52423$ | $.027229$ | $.031354$ |

To obtain these values use $|(\log f)'|\le1.276$ south, $3.043$ north. By (8) of R498 the oscillation of $\log a$ on a ray over any part of the indicated collar is bounded by
$$
 L u^*(1+8.152/b_*)+
 \frac{4.21}{w_* b_*}\int_0^L k(t)\,dt+
 L F_*\left[\frac{4.21(w^*)^2}{w_*b_*W_*}+
               \frac{2.105w^*}{W_* b_*}\right].
$$
The full positive-side coefficient bounds give $(u^*,b_*,W_*,w_*,w^*)=(.086,.5507,.6444,.997,1.003)$ in the south and $(.390,.4724,1.1246,1,1.722)$ in the north. The curvature integral is the signed endpoint difference of the *true* $u$ since $u_\tau=-k$ and $t$ increases poleward. The verifier evaluates these endpoints with the Q160 metric and both genuine turning brackets. This pays the multiplier in (5), while $R_*$ depends on the chosen complete material trial. [Directed source](../notes/2026-12-06-e68bc6c3-R495-strong-polar-residual-cost.mjs) · [Eight integer prices](../notes/2026-12-06-e68bc6c3-R495-strong-polar-residual-receipt.json)

### Paying an oscillatory source with the material angular flux

On the same two caps and with the normalization in (5), write $C_\delta=M_\delta(2\delta/\sqrt{T_0}+\sqrt{2/3}\,\delta^{3/2})$. Let $\mathcal R_0$ be the material source restricted to $0<t<\delta$. On $\delta<t<L$ choose any periodic function $\Pi$ and put $\mathcal R_1=\mathcal R-\partial_\theta\Pi$. With $a_{\rm mat}=a,\ e=1/(w^2 b\sqrt W)$ in the material coordinates of (4), the complete outgoing error is at most
$$
 C_\delta\sup_{t<\delta}\|\mathcal R_0/\sqrt a\|_2
 +C_L\sup_{\delta<t<L}\|\mathcal R_1/\sqrt a\|_2
 +\left(2\int_\delta^L\|\Pi/\sqrt e\|_2^2\,\frac{dt}{k(t)}\right)^{1/2}. \tag{6}
$$
The value of $\Pi$ at either end of its interval is unrestricted. The statement uses one trial $z$ with the same true outer conditions $z(L)=z_t(L)=0$ as in (5).

Indeed the transformed flux $\sigma=f^2 A\nabla(z/f)$ has excess divergence $f\mathcal R$ over its reaction term. For the angular component use the material flux correction $(0,f\Pi)\mathbf 1_{\{\delta<t<L\}}$. Its divergence is $f\partial_\theta\Pi$ there, with zero radial boundary or interface flux. Its squared dual energy is exactly $\int_\delta^L\|\Pi/\sqrt e\|_2^2\,dt/k$ by the inverse of the two-by-two matrix in (4). For each of the other two source components choose the radial primitive in the exact transported angle as in (5). For $\mathcal R_0$ that primitive is zero for $t\ge\delta$ and integrates only up to $\delta$; no condition on $z(\delta)$ is used. For $\mathcal R_1$ the primitive is taken over $[0,L]$ with the source zero on $[0,\delta]$. Subtract the sum of these three corrections from $\sigma$. This produces a balanced test flux including the far endpoint, and the normal correction at the turning circle comes only from the two radial primitives. The triangle inequality and (3) give (6).

For any $C^1$ increasing degree-one map $\theta=X(t,\phi)$ and a factored angular residual $\mathcal R(t,X)=e^{i\omega\phi}r(t,\phi)$, write $J=X_\phi$, $B=Jr$. One can make an entirely finite choice for the angular flux, using as many angular derivatives as exist:
$$
 \Pi(t,X(t,\phi))=e^{i\omega\phi}
       \sum_{m=0}^{p-1}\frac{(-1)^m\partial_\phi^mB(t,\phi)}{(i\omega)^{m+1}},\qquad
 \mathcal R_1(t,X(t,\phi))
 =\frac{(-1)^p e^{i\omega\phi}\partial_\phi^pB(t,\phi)}{J(i\omega)^p}.
$$
This follows by one differentiation in $\phi$, since $\partial_\theta=J^{-1}\partial_\phi$. The expression keeps the entire source mean and its angular tail inside the bound for $\mathcal R_1$. The map need not equal a characteristic flow. Alternatively the exact periodic primitive of $\mathcal R-\langle\mathcal R\rangle_\theta$ leaves exactly its material mean for the second term of (6).

For $\delta=.001,\ L=.04,\ T_0=256$, the final physical metric satisfies
$$
 \begin{array}{c|ccc}
 & C_\delta &\int_\delta^Ldt/k & (2\int_\delta^Ldt/k)^{1/2}\\
 \mathrm{south}&<.000151122&<2.309044&<2.14898\\
 \mathrm{north}&<.000151820&<1.439841&<1.69697.
 \end{array}
$$
The last column multiplies $\sup\|\Pi/\sqrt e\|_2$. With the southern cutoff moved to $.0125$ it drops below $.99259$, while $C_\delta<.002780$. The interval computation uses both true turning brackets, all collar cells in their material clock, and the same signed physical metric. It includes the small-curvature region from the repaired southern transition. The program enclosed $k$ on 37,614 southern and 1,526 northern cells and rounded each contribution to the upper sum separately. These prices are independent of the choice of the angular trial. [Directed calculation](../notes/2026-12-06-e68bc6c3-R495-angular-polar-residual-cost.mjs) · [Full set of prices](../notes/2026-12-06-e68bc6c3-R495-angular-polar-residual-receipt.json)

A narrow small-curvature interval can also be assigned separately to the radial flux. For source supported on $[a_1,b_1]\subset[0,L]$, with $d=b_1-a_1$, its contribution to the full outgoing discrepancy is bounded by
$$
 M_{b_1}d\left(2/\sqrt{T_0}+\sqrt{2(a_1+d/3)}\right)
 \sup_{a_1<t<b_1}\|\mathcal R/\sqrt{a_{\rm mat}}\|_2 .
$$
The length of its radial primitive is $d$ for $t<a_1$, $b_1-t$ on the interval, and zero after $b_1$. Its squared integral is $d^2(a_1+d/3)$. Complementary angular fluxes may start or stop at either interior face because they have zero radial component.
