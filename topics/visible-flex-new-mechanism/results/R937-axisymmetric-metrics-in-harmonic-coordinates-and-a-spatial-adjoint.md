# R937. Axisymmetric metrics in harmonic coordinates and a spatial adjoint

This criterion distinguishes a change of material foliation from a change of the intrinsic metric of the actual spatial surface. It uses the same constant-boundary harmonic function already available in the massless boundary-response calculation. An exact criterion is proved below; sampled finite-element values are only numerical diagnostics.

## 1. The global harmonic coordinates

Let $(A,h)$ be a smooth compact metric annulus with labeled boundary components $\Gamma_0,\Gamma_1$. Let $u$ solve the harmonic Dirichlet problem with values zero and one. It has no critical points, including the nonzero boundary derivatives supplied by Hopf's lemma. We use the classical result and regularity assumptions cited in [the hard-collar foliation construction, §1](R937-global-material-foliations-fixing-both-hard-open-collars.md).

Choose orientation so that the closed form $d\chi=*du$ has positive period
$$
 P=\int_{\{u=t\}}*du
   =\int_A |du|_h^2\,dA_h>0 .
$$
The second identity follows by integration by parts, since only the boundary where $u=1$ contributes. The circle-valued $\chi$ is defined modulo $P$. The Jacobian
$$
 du\wedge d\chi=|du|_h^2\,dA_h
$$
never vanishes. The proper map $(u,\chi):A\to[0,1]\times(\mathbb R/P\mathbb Z)$ is therefore a covering. Its degree is one, because its boundary period is exactly $P$. It is a global diffeomorphism.

Write $V=|du|_h^2$ and $\theta=2\pi\chi/P$. The dual orthogonality and equal lengths of $du,d\chi$ give the exact metric
$$
 h=V^{-1}\left(du^2+\left(\frac{P}{2\pi}\right)^2d\theta^2\right).
$$

**Criterion.** There is an isometry to an axisymmetric annular metric, taking each boundary to the corresponding radial boundary, if and only if $V$ is constant on every $u$ level circle.

For sufficiency, when $V=F(u)>0$ the displayed formula itself is an axisymmetric metric. For necessity, write any such target, including a radial twist, as
$$
 g=m(r)^2dr^2+D(r)^2(dp+c(r)dr)^2.
$$
Put
$$
 C_g=\left(\int_{r_0}^{r_1}\frac{m}{D}\,dr\right)^{-1},\qquad
 u_g(r)=C_g\int_{r_0}^{r}\frac{m}{D}\,dv .
$$
The unique harmonic measure of $g$ is $u_g$, and
$$
 *du_g=C_g(dp+c\,dr),\qquad
 P_g=2\pi C_g,\qquad
 |du_g|_g^2=C_g^2/D(r)^2 .
$$
An isometry preserves the Dirichlet problem, so it identifies $u$ with $u_g$. The required constancy follows. These are complete-domain statements and do not depend on the old material latitude foliation.

For a **specified frozen** $g$, more is required than some radial function $F$. It is necessary and sufficient to match
$$
 P=P_g,\qquad V(u,\chi)=C_g^2/D(r_g(u))^2
$$
and the prescribed boundary marking, where $r_g$ inverts $u_g$. The resulting candidate coordinate map is
$$
 r=r_g(u),\qquad
 p=\frac{2\pi\chi}{P}-\int_{r_0}^{r}c(v)\,dv-\alpha .
$$
It must be the identity on the prescribed hard collars. The constant $\alpha$ is a single common angular choice, not two independently adjustable constants. The metric identities prove sufficiency directly by substitution.

## 2. The hard open collars and the allowed relative twist

Suppose the actual metric on each protected open collar is the stated axisymmetric hard metric. If $V$ is constant on every harmonic level, then at either true boundary its conormal derivative is constant, with the appropriate sign. On a hard collar use the untwisted angle and the conformal radial coordinate $s=\int m/D\,dr$. The harmonic equation is the flat cylinder Laplace equation. Both the boundary value of $u$ and its derivative in $s$ are constant. Each nonzero angular Fourier coefficient satisfies a homogeneous second-order ordinary differential equation with zero value and derivative there. It vanishes throughout that whole collar. Hence $u$ is radial and $\chi$ is its fixed linear angular coordinate plus a constant on each entire protected collar.

When designing a **new** radial target, a positive radial coordinate change can agree with the old $r$ on both collars and interpolate monotonically between them. A radial angular twist can agree with the two actual collar constants and interpolate in the free band. The construction in the earlier foliation paper supplies the corresponding hard-collar restoration. The resulting complete metric is a newly specified target.

For the **existing fixed** target, those interpolations are not free target controls. The radial clock, capacity, radial speed profile and the relative angular constant must agree with that target's existing $m,D,c$. A different integer lift also changes the relative twist component unless it is accounted for explicitly.

The zero-mass Dirichlet energy cannot alone detect $F$: in two dimensions $h\mapsto\lambda^2h$ leaves $\sqrt{\det h}\,h^{-1}$ unchanged. In contrast it changes $V$ by $\lambda^{-2}$. This is why the present field complements the zero-mass response. Quantitative near-isometry bounds from positive-mass energies are already available in [R894](../notes/2026-11-29-r894-positive-mass-two-rim-energy-and-relative-Gram-tolerance.md) and are not reproved here.

## 3. The harmonic variation uses the actual spatial metric

Use fixed material coordinates on the annulus. For a true spatial variation $X_\epsilon$, let
$$
 \dot h_{ij}=X_i\cdot\dot X_j+\dot X_i\cdot X_j,\qquad
 A=\sqrt{\det h}\,h^{-1}.
$$
The actual coefficient variation is
$$
 \dot A=\sqrt{\det h}\left[
 \tfrac12\operatorname{tr}(h^{-1}\dot h)\,h^{-1}
       -h^{-1}\dot h\,h^{-1}\right].
$$
Since the two boundary values of $u$ remain zero and one, $\dot u$ has zero boundary trace and obeys, for every zero-trace test $v$,
$$
 \int_A dv^tA\,d\dot u
       =-\int_A dv^t\dot A\,du .
$$
In the current conforming piecewise-linear space, the constant-boundary mode has a linear radial lift belonging to that space. With the same quadrature, its complete nodal vector therefore satisfies
$$
 K_{ff}\dot U_f=-(\dot K\,U_{\rm total})_f.
$$
The term from the fixed lift on the right is retained. An already factored current $K_{ff}$ can be reused. A saved harmonic solution from a different spatial metric is not a solution for the new metric.

At fixed material labels put $z=h^{-1}du$. Then
$$
 \dot V=2z\cdot d\dot u-z^t\dot h\,z.
$$
No third spatial jet is needed to evaluate this variation. If values are transported to the same *harmonic level*, one may use the transverse displacement $-\dot u\,\nabla u/V$; this would additionally contribute $-\dot u\,\langle\nabla V,\nabla u\rangle/V$. Fixing the conjugate angle needs its own coordinate transport. Neither extra transport is hidden in the fixed-label formula.

## 4. One adjoint for an intrinsic spatial objective

There is a way to avoid tracing discrete level curves. For a fixed smooth one-variable profile $f$, set
$$
 r=\log V-f(u),\qquad
 J(h)=\tfrac12\int_A r^2\,dA_h.
$$
For the fixed target one uses
$$
 f(u)=\log\!\big(C_g^2/D(r_g(u))^2\big),\qquad
 f'(u)=-\frac{2D'(r_g(u))}{C_gm(r_g(u))}.
$$
Alternatively, during diagnosis or material design, $f$ can be the minimizing radial spline in a stated finite space. At its stationary least-squares solution the coefficient derivative drops out by the envelope identity. That fitted radial profile is not silently installed as the target metric.

Let $p$ be the zero-boundary solution of
$$
 \int_A dv^tA\,dp
 =\int_A r\left(\frac{2z\cdot dv}{V}-f'(u)v\right)dA_h
$$
for every zero-trace test $v$, and put $t=h^{-1}dp$. This uses the same stiffness operator as $u$. Differentiating $J$, including the variation of the area measure, and eliminating $\dot u$ by the two weak equations gives
$$
 \dot J=\int_A\left[
 -\frac rV\,zz^t+\frac14r^2h^{-1}
 +\operatorname{sym}(tz^t)-\frac12(dp\cdot z)h^{-1}
 \right]:\dot h\,dA_h.
$$
Here $\operatorname{sym}(tz^t)=(tz^t+zt^t)/2$. To check the sign, the adjoint term before expansion is $-\int dp^t\dot A\,du$. Expanding it gives exactly the last two terms. The second term is the area variation and must not be omitted.

An optional fixed-capacity penalty
$$
 \frac{\omega}{2}(\log P-\log P_g)^2
$$
has additional metric gradient density
$$
 \frac{\omega(\log P-\log P_g)}{P}
 \left(\tfrac12 Vh^{-1}-zz^t\right),
$$
because the stationarity of $u$ gives $\dot P=\int du^t\dot A\,du$.

The continuous $J$ and $P$ are invariant under a diffeomorphism which maps each boundary to itself: $u,V$ are pulled back and the whole area integral changes variables. Thus this objective measures the spatial intrinsic metric, not merely a relabeling. A finite quadrature does not inherit an exact coordinate-invariance theorem automatically.

## 5. Finite assembly and scope

A finite implementation retains or reconstructs the actual triangle indices, local basis gradients and values, quadrature weights, tangent metric, harmonic correction and current factorization. It forms the adjoint right side by accumulating the displayed linear functional against those same basis functions. The solve is one new adjoint; contracting the displayed $2\times2$ metric gradient with the existing true Cartesian Gram Jacobian gives a spatial coefficient direction.

Reconstructing a working stiffness matrix from a saved state is a new recorded computation when its temporary factorization was not retained. It is not described as a free operation or a new accepted spatial shape. The saved primal can be used only for its actual spatial and quadrature identity. After a true spatial change the new harmonic equation is solved. Piecewise-linear gradients are evaluated on the declared triangle quadrature, not treated as a smooth derivative across edges.

Exact $J=0$, together with the other exact identities, gives the criterion above. A positive sampled $J$, a fitted variation of $V$, or a discrete level scatter does **not** supply a numerical lower bound on the allowed relative Gram error under all possible registrations. No new shape, complete reach bound, or fixed-target convergence is claimed here.
