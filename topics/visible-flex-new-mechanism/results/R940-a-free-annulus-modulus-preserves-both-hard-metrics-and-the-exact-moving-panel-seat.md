# A free annulus modulus preserves both exact hard metrics and the rigid circular seat

**Status: proved parameterization lemma.** This does not assert a complete common-metric carrier.

The current complete sphere construction fixes the hard waist period $P$, its negative-shoulder function $J$, and the round positive-cap material metric of radius $R$. It does not have to fix the conformal separation between those two hard pieces. The nineteen internal controls of the previously used scalar density cannot change this separation: a scalar conformal factor does not change the conformal modulus of an annulus with prescribed boundary circles. This is an additional construction parameter, not a time-varying metric after a family has been selected.

Put $\eta=\operatorname{arctanh}|z|$, let $c_0$ be the retained cap scale and set
$$
c_\alpha=c_0e^\alpha,\qquad
\eta_1(\alpha)=\log(c_\alpha/\rho_*)=\eta_1(0)+\alpha,\qquad
\rho_*=.64.
$$
The lower hard boundary $\eta_0$, the waist clock and $P$ remain fixed. Choose a fixed $C^2$ cutoff $\chi(\eta)$, zero on the entire lower hard region and one on the entire upper hard region, with its first two derivatives zero at both transition endpoints. In each hemisphere use
$$
\eta\longmapsto\eta+\alpha\chi(\eta).
$$
For the quintic smooth step on the interval of length $L_0=\eta_1(0)-\eta_0$, this is strictly increasing whenever
$1-|\alpha|15/(8L_0)>0$. A smaller closed parameter interval gives a uniform positive differential.

## No singular polar formula

With $q=(q_x,z,q_z)$, $\epsilon=\operatorname{sign}(z)$, $b=\alpha\chi(\operatorname{arctanh}|z|)$, and
$D=\cosh b+|z|\sinh b$, the actual sphere map is
$$
T_\alpha(q)_\perp=q_\perp/D,\qquad
T_\alpha(q)_y=(z\cosh b+\epsilon\sinh b)/D.
$$
Near both poles $\chi=1$, so this expression is a smooth axial Möbius map in regular Cartesian pole charts. Near the equator it is exactly the identity. Thus the apparent absolute value and sign introduce no loss of regularity. The full physical six-jets follow by the ordinary first and second chain rules. The lower hard coordinate map and the exact circular seat are unchanged.

## The upper hard metric stays exactly the same

Use the hard density
$$
\lambda_c(z)=\frac{c^2}
 {\left[1+|z|+\frac{c^2}{4R^2}(1-|z|)\right]^2}.
$$
On the retained material cap, $\eta=\log(c/\rho)$. In the same fixed material polar coordinates,
$$
 \lambda_c q_c^*g_{\mathbb S^2}
 =\frac{d\rho^2+\rho^2d\theta^2}
        {(1+\rho^2/(4R^2))^2},
$$
independently of $c$. Every true isometric cap shape already used therefore retains its own exact material metric. This is a simultaneous change of the coordinate field and the target density, not a claim that a coordinate-only perturbation improves the physical metric.

## A moving cubic interval with exact two-jet endpoint locks

Let $L_\alpha=L_0+\alpha$, $t=L_\alpha/L_0$. Evaluate the original clamped cubic basis at
$\xi=\eta_0+(\eta-\eta_0)/t$. Keep the nineteen internal coefficients free, and recompute the first and last three controls so that value, first $\eta$-derivative and second $\eta$-derivative agree with the two unchanged physical hard metrics. Each lock is a fixed invertible three-by-three system in the original basis.

The lower desired jets are $h_0,h_{0,\eta},h_{0,\eta\eta}$. In the original basis variable their desired jets are
$h_0,t h_{0,\eta},t^2h_{0,\eta\eta}$. At the upper endpoint put
$$
 z_1=\tanh(\eta_1(0)+\alpha),\qquad
 B=\frac{1-\rho_*^2/(4R^2)}{1+\rho_*^2/(4R^2)}.
$$
There,
$$
 h_\eta=2(z_1-B),\qquad h_{\eta\eta}=2(B^2-z_1^2).
$$
Along the moving endpoint the exact total parameter derivatives are
$$
 \dot h=2z_1,\qquad
 \dot h_\eta=2(1-z_1^2),\qquad
 \dot h_{\eta\eta}=-4z_1(1-z_1^2).
$$
These formulas give the derivatives of both endpoint control triples by the same fixed linear systems; no parameter finite difference is needed.

If $C(\alpha,a)$ denotes the full coefficient vector and $B_j$ the original basis, the soft-interval derivative at fixed $\eta$ is
$$
 \partial_\alpha h
 =\sum_j B_j(\xi)\,\partial_\alpha C_j
 -h_\eta\frac{\eta-\eta_0}{L_\alpha}.
$$
On the lower hard region it is zero. On the upper hard region at fixed $z$,
$$
 \partial_\alpha h
 =2\,\frac{(1+|z|)-[c_\alpha^2/(4R^2)](1-|z|)}
          {(1+|z|)+[c_\alpha^2/(4R^2)](1-|z|)}.
$$
The endpoint two-jet locks ensure that the piecewise density is $C^2$ for every admissible parameter vector.

## The joint derivative has two independent contributions

The modulus column changes the actual sphere coordinate field $T_\alpha(Q)$ and the radial target at fixed sphere coordinate. Both contributions must be included in the full changing-target inverse-square-root and matrix-log differential. The transpose must likewise include the load through the coordinate map and the load through the radial density.

For implementation, write $T_\perp=u(z,\alpha)q_\perp$, $T_y=v(z,\alpha)$. Its spatial first and second jets use $u,u_z,u_{zz}$, and $v_z,v_{zz}$. The first parameter/material Jacobian additionally uses $u_\alpha,u_{z\alpha},v_\alpha,v_{z\alpha}$. This gives a finite regular formula at both poles. The old coordinate-normalization transpose can be applied only after the transpose of this actual axial map.

A hard-coordinate check must compare the underlying unwarped hard coordinates to the retained map, or compare the changed coordinates to this prescribed Möbius transformation. Requiring the changed positive-cap coordinates to equal the old coordinates would incorrectly forbid the new legitimate degree of freedom. The actual hard relative Gram check remains in force.

## What this supplies

The construction permits a different initial common metric while preserving both hard physical metrics, all material labels, and the exact weak circular seat used by the traveling rigid-panel construction. The selected modulus, all radial coefficients and the complete physical and coordinate fields must then be frozen. This parameterization proves neither convergence of the full physical solve nor a continuous changed-tube certificate. It does not repeat a native computation or claim the final problem is complete.
