# Swept material reflections force a radial comparison and the endpoint swap tests every common tensor

**Finite relative error and exact limit.** On the fixed meridian-angle domain let $g_t$ denote the physical pullback. The two poles are included using the regular polar charts. Assume each $g_t$ has at least one material reflection symmetry of the form
\[
 R_\alpha(s,\phi)=(s,2\alpha-\phi),
\]
and that the union of these reflection symmetries over the family contains every such $R_\alpha$ modulo $\pi$. The meridional coordinate $s$ is the same on the material domain at all clocks. These assumptions are on the actual registered maps, independent of the comparison tensor.

They hold for the reflected horizontal-support construction with even support and area fields, odd angle correction, and quarter-period shift $\phi\mapsto\phi+\pi t/2$. Indeed reflection of the physical normal angle about $0$ and $\pi/2$ preserves the support and area fields. It induces the corresponding angle reflections on $\Theta$ by oddness and periodicity. In material coordinates their axes are $-\pi t/2$ and $\pi/2-\pi t/2$, covering the full range modulo $\pi$. The regular polar extension commutes with reflection.

## An arbitrary successful tensor implies a radial one with controlled loss

Suppose
\[
 (1-\epsilon)g\le g_t\le(1+\epsilon)g,\qquad 0\le\epsilon<1,
\]
and define $K=(1+\epsilon)/(1-\epsilon)$. Any two physical tensors are within factors $K^{-1},K$. For a reflection $R$, choose a clock $s$ for which $R^*g_s=g_s$. Pulling the common comparison at that clock back by $R$ gives
\[
 \frac{1-\epsilon}{K} R^*g
 \ \le g_t\le\
 K(1+\epsilon) R^*g
\]
at every clock $t$. Now fix $t$ and a reflection $S$ preserving $g_t$. Pull the displayed inequality back by $S$. Since $R\circ S$ ranges over all material rotations, the same inequality holds for every group element in $O(2)$. Averaging over normalized Haar measure gives the invariant metric
\[
 \bar g=\int_{O(2)}T^*g\,dT,\qquad
 \frac{(1-\epsilon)^2}{1+\epsilon}\bar g\le g_t
 \le\frac{(1+\epsilon)^2}{1-\epsilon}\bar g .
\]
The centered relative error is at most $(3\epsilon+\epsilon^2)/(1-\epsilon)$. For $\epsilon=10^{-6}$ this is below $3.000005\cdot10^{-6}$. The averaging uses the actual smooth domain action, so it also defines a positive tensor at the poles. In a punctured chart rotations remove angular dependence and a reflection removes the mixed term. Where the coordinates have the needed regularity one can reparametrize the meridional variable by arclength and then by area to obtain the common radial form.

At exact equality the original metric $g$ is already invariant under all reflections, hence under their products. The same conclusion holds if a fixed $g$ is approximated with errors tending to zero by families with the same swept action. This last conclusion follows directly by passing to the limit in the inequality for each reflection, even when its realizing clock or family varies along the approximating sequence.

This reduction is specific to the stated material mirrors. It does not apply to general non-reflection-symmetric caps or to arbitrary time-dependent register changes which do not preserve those mirrors. It also does not identify an intrinsic rotation with a rigid motion of the image.

## Stronger endpoint test without an averaging loss

For any rectifiable material arc $c$, the comparison inequality gives lengths in the interval
\[
 \sqrt{1-\epsilon}\,L_g(c)\le L_{g_t}(c)\le
 \sqrt{1+\epsilon}\,L_g(c).
\]
Hence two clocks with lengths $a,b$ on this same arc require
\[
 \boxed{\epsilon\ge |a^2-b^2|/(a^2+b^2).}
\]
The conclusion uses neither interior clocks nor a prescribed radial comparison. It permits completely different speed distributions along the common arc.

In the actual quarter-turn construction, the material arc $\phi=0$ runs along the long physical mirror at time zero and the short physical mirror at time one. The arc $\phi=\pi/2$ runs along the short physical mirror at time zero and the long physical mirror at time one. Thus the two pairs to test are
\[
 (L_p(0),L_q(1)),\qquad (L_q(0),L_p(1)).
\]
This paired test only requires these endpoint images of the fixed material arcs, even when the intermediate clocks break both reflection symmetries. In particular an arbitrary choice of common tensor and longitudinal speed cannot remove a mismatch of the paired lengths.

The [physical length formulas and their four-variable correction](./R940-two-actual-mirror-meridians-force-outward-travel-and-a-negative-tilt-on-the-short-axis.md) give the measured integrals and new coefficients. The older coefficients and the corrected coefficients define distinct physical inputs and must be tested separately.

## Directed endpoint exclusion and 34 newly corrected actual meridians

**Proved for the literal stored fields.** Run 48747650639 used the complete arrays in the [four-integral calculation](./R940-two-actual-mirror-meridians-force-outward-travel-and-a-negative-tilt-on-the-short-axis.md). Each stored floating-point support coefficient is taken as its exact binary rational. The stated decimal spline knots and prescribed decimal geometric constants are taken as exact rationals. The trigonometric axis values are exact. The prescribed waist variation leaves both the support and curvature radius unchanged on these axes.

On each radial knot span the clamped quintic splines were converted by the exact rational recurrence to polynomials in $1-u$ and then to the local span variable. The derivative of the support consists of a polynomial and an exponential times a polynomial. Its first four further derivatives are evaluated on each subinterval with directed real balls at 192 bits. The same procedure uses analytic derivatives of $z'$.

To specify the integration error, put $V=(h_u,z')$ and $w=|V|$ on a mirror. Let subscripts denote divided derivatives. At any point of a complete subinterval,
\[
 w_0=\sqrt{V_0\cdot V_0},\qquad
 w_j=\frac{\sum_{i=0}^j V_i\cdot V_{j-i}-
                  \sum_{i=1}^{j-1}w_iw_{j-i}}{2w_0}.
\]
The computation requires a strictly positive speed interval before using the recurrence. With physical parameter interval width $d$, the Simpson panel error is at most $d^5\sup|w_4|/120$, since $w^{(4)}=24w_4$. Each knot is a panel boundary, so the one-sided derivatives suffice. The complete calculation used 82,688 panels with no unexamined part.

The two older physical endpoint fields have the following intervals. The numbers after the plus-minus signs are outward error bounds.

| Time | Long axis | Short axis |
| --- | --- | --- |
| 0 | $2.28496293391\pm6.75\cdot10^{-12}$ | $2.24862680456\pm3.98\cdot10^{-12}$ |
| 1 | $2.28566610376\pm7.18\cdot10^{-12}$ | $2.24832239352\pm7.45\cdot10^{-12}$ |

The paired endpoint ratios are respectively $0.01616405951\pm5.64\cdot10^{-12}$ and $0.01633631906\pm7.21\cdot10^{-12}$. Therefore **every common comparison tensor with these two actual endpoint images of the material meridians requires $\epsilon>0.01633631905$**. The conclusion allows arbitrary longitudinal reparametrization on the swapped arcs. It does not apply when their endpoint images change.

For the new four-integral fields the same program encloses both actual mirror lengths at each of the 17 dyadic sixteenths. Every one of the 34 lengths lies within $6.064\cdot10^{-12}$ of the initial corrected long meridian. The two lengths at any single retained clock differ by less than $6.058\cdot10^{-12}$. This eliminates the old paired-length discrepancy on these inputs. It does not certify the full metric.

The [directed source](https://github.com/Rogerhu12/math-research-public/blob/cdcc96f0157c7e1e7f7916f9c78847a7c9d31b7c/topics/visible-flex-new-mechanism/scripts/r940_enclose_complete_mirror_lengths_of_the_literal_cap_fields_and_test_every_common_tensor.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/cdcc96f0157c7e1e7f7916f9c78847a7c9d31b7c/topics/visible-flex-new-mechanism/computations/20261211-directed-mirror-lengths-of-the-real-endpoint-fields.json) produce artifact 16500774385 with archive SHA-256

`227dc7a97279ae222866d5a52d3290d1be1dda2db1556a480c4737decfa8a58e`.

Its complete directed output `directed-mirrors.json` has SHA-256 `851fbca4928fc3ba1eacb0b690629fd8cce4dfc88503f94518b810aa2e17b9c5`.

## Whole-time length enclosure for a new explicit physical interpolation

Use the literal corrected support fields on the 17 clocks, joined by affine interpolation of their support coefficients on each of the 16 closed time slabs. The prescribed waist is itself affine. This defines an explicit physical family which need not coincide with a different nonlinear implicit-root family between the knots. The statements here refer to this interpolation.

On one time slab use the local clock $b\in[0,1]$. The two axis support baselines are independent of time. Put $U=h_u$, $V=\Delta h_u$ on one axis, where $\Delta$ is the endpoint difference. With $z'=D\cos(\pi u/2)$ one has
\[
 0\le\frac{d^2}{db^2}\int_0^1\sqrt{z'^2+U^2}\,du
    =\int_0^1\frac{z'^2V^2}{(z'^2+U^2)^{3/2}}\,du
    \le\frac1D\int_0^1\frac{V^2}{1-u}\,du.
\]
Here $U$ is evaluated at the local clock, $D=1.424\pi/2>2.23681$, and the sine chord inequality applies. The varying support has zero jets through order two at the pole, so $V=O((1-u)^2)$. The integrable majorant justifies the differentiation. For a function with $0\le L''\le B$ on $[0,1]$, the chord lies between $L$ and $L+B/8$, by comparison with the quadratic $Bb(1-b)/2$.

Run 48748108814 computed the final bound in exact rational arithmetic on each of the 32 mirror/slab pairs. More precisely, on spans other than the last one it replaces $1-u$ in the denominator by its minimum and integrates the exact square of the velocity-difference polynomial. On the last span it divides the square by $1-u$ exactly before integrating. The maximum loss relative to the chord is below $1.224727\cdot10^{-7}$.

Write $L_0$ for the corrected long physical length at time zero. Including the previous directed endpoint comparison yields for every clock and both mirrors
\[
 |L_i(t)-L_0|<1.224787\cdot10^{-7},\qquad
 |(L_i(t)/L_0)^2-1|<1.085646\cdot10^{-7}.
\]
The 17 previously certified values are used directly. The [continuous calculation](https://github.com/Rogerhu12/math-research-public/blob/5563d268bd3e5ba082c7f0cadadae10c8603d824/topics/visible-flex-new-mechanism/scripts/r940_enclose_complete_mirror_lengths_of_the_literal_cap_fields_and_test_every_common_tensor.py) with [its parameters](https://github.com/Rogerhu12/math-research-public/blob/5563d268bd3e5ba082c7f0cadadae10c8603d824/topics/visible-flex-new-mechanism/computations/20261211-directed-mirror-lengths-of-the-real-endpoint-fields.json) produced artifact 16500859804 with archive SHA-256

`17e53608a279c7881c252855419fbf84adbf0b40e439c06ad176db885753333c`.

The output `continuous-actual-meridians.json` has SHA-256 `6b09c0ebea7df09468b485519ae4fee53ab680322150cb0d8be5a3a669b07339`.

## Closed embedded physical family on the complete sixteen slabs

For this particular interpolation the horizontal radius $h+h_{aa}$ is strictly positive throughout $u<1$. This is an all-angle, all-height and all-time enclosure, not a check at the mirror points alone.

Write $r=1-u$ and $\ell=\pi/2$. With $e_0(u)=10r^3-15r^4+6r^5$, $e_2(u)=u^2r^3/2$, $p_1(r)=r-6r^3+8r^4-3r^5$, and the stored support spline $b$, the radius is
\[
 \rho_t(a)e_0(u)+P\ell p_1(r)+b+b_{aa}
 -K_0(H\ell)^2 e^{-18u} e_2(u)(\rho_t+(\rho_t)_{aa}).
\]
Here $P=1.08$, $H=1.424$ and $K_0=-1/4$. All angular polynomials are evaluated in $x=\cos(2a)$ by the exact Chebyshev recurrence. On the last knot span both the polynomial part and the coefficient of the exponential are divided by $r$ exactly, including the endpoint limit. On each knot span the two polynomials are transformed to tensor-product Bernstein form on the entire radial and angular domain. The conversion is rational except for the directed factors $\pi/2$ and $(\pi/2)^2$. De Casteljau subdivision and directed interval evaluation of the exponential certify a positive lower bound on every box.

Run 48748462105 covered all 289 physical field and span pairs with 3,397 visited boxes, maximum subdivision depth four and zero unverified boxes. The minimum certified lower bound in the just specified scaling exceeds $0.00020553$. The radius depends affinely on the physical interpolation clock, so the complete slabs inherit positivity.

This proves that every section before the pole is a regular strictly convex simple oval. Strict increase in height separates the sections. At the pole the horizontal position equals $P\ell r n(a)+O_2(r^3)$, and the height equals $H-H\ell^2r^2/2+O(r^4)$. Thus the pole is an embedded $C^2$ graph with a common limiting tangent plane. Reflection at $u=0$ is $C^2$ by the waist jets. These are connected closed embedded spheres, continuous in spatial $C^2$ over the full interval. The waist has $K=K_0<0$ exactly, so the [saddle-sign image criterion](./R940-the-saddle-sign-recovers-the-moving-oval-from-any-closed-mirrored-image-without-a-common-metric.md) gives a genuine unmarked difference between the endpoint images.

The [convexity source](https://github.com/Rogerhu12/math-research-public/blob/c330e361156a59db4d95967674b24c0ce5c388d2/topics/visible-flex-new-mechanism/scripts/r940_certify_horizontal_convexity_and_measure_the_real_geometry_of_the_sixteen_corrected_cap_segments.py) and [parameters](https://github.com/Rogerhu12/math-research-public/blob/c330e361156a59db4d95967674b24c0ce5c388d2/topics/visible-flex-new-mechanism/computations/20261211-actual-horizontal-convexity-of-all-corrected-axis-fields.json) produce artifact 16501587431 with archive SHA-256

`83608d519ca02b2769658bc7ef791d35a0f2968a232e1b662cb4ef76f45b8445`.

The complete cover record `actual-horizontal-convexity.json` has SHA-256 `150a3321783ce4b07b8bae92d8bcfef47eac25f5044fac40c704368821d2e235`.
