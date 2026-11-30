# Elliptic height constraints and continuous choices of physical positions

The target in this note is the original R407 metric $g$. The gradient, Hessian and Gaussian curvature in the first part are intrinsic to that fixed metric. They can be computed numerically from the 48 native six-jets by forming the first fundamental form of their scaled direct sum in $\mathbb R^{144}$, projecting its three second derivatives into its tangent plane, and applying the Gauss equation to the normal remainders. This requires no finite differences of $g$.

## A signed two-dimensional condition for an exact height

For a $C^2$ isometry $X$ into $\mathbb R^3$, let $Z$ be its vertical coordinate and choose the upward unit normal. Then
$$
 \nabla_g^2Z=n_z II,\qquad n_z=\sqrt{1-|dZ|_{g^{-1}}^2}.
$$
On a connected region with $K_g>0$, the two principal curvatures have one sign $\sigma$. Under $|\kappa|\le k_0$ their absolute values are at least $K_g/k_0$. Consequently
$$
 \sigma\nabla_g^2Z\succeq (n_z K_g/k_0)g .
$$
The single transverse entry does not determine this matrix inequality. For an iterate with $p_0=dZ_0$ and $n_0=\sqrt{1-|p_0|_{g^{-1}}^2}>0$, the Cauchy inequality on the upper unit hemisphere yields
$$
 \sqrt{1-|p|_{g^{-1}}^2}\le (1-\langle p_0,p\rangle_{g^{-1}})/n_0 .
$$
For a fixed material ray, substitution of the right hand side gives an affine sufficient local model, with equality in the supporting estimate when $p=p_0$. One may also use a separately established uniform lower bound on $n_z$ to obtain a weaker affine necessary condition. Both constructions concern compatibility with an exact isometry. A small $C^0$ metric defect alone does not imply the agreement of the Christoffel symbols needed for this identity on a finite approximate position.

As a numerical comparison, take the actual ring-rotated R416 position at commit `712dbd08`, not the unrotated R416 position. Use 12 longitudinal points, 128 material latitudes and five phases, the native R407 angular primitive with degree four in squared amplitude and five quadrature points, and $k_0=9.033$. At each material site the sign comes from the initial transverse covariant Hessian. Of 2,280 observations with $K_g>.001$, all passed the transverse lower bound, whereas 1,524 missed the minimum-eigenvalue bound. At $x=.3$, $y=.009665371$, $t=\pi/4$ the sampled $K_g$ was .00179575818 and the covariant Hessian entries were $(-.00198817,-.21562410,.00558812)$. Its smaller signed generalized eigenvalue was $-.21385747$. The required numerical lower value was .000198758. The separate original-metric solver uses the unrotated R416 analytic position and computes the original 48-phase reference independently with 12 quadrature points. Its checks, spectral rows and physical coframe derivatives are given by [the physical height solver](../scripts/3f95_short_r416_elliptic_height_positions.py).

## A unique physical update at each phase

Let $X(t)$ and a genuine spatial displacement $Y(t)$ vary continuously in time in the spatial $C^2$ norm. On a fixed spatial observation set write the target-normalized relative Gram of $X+sY$ as $A_0+sJ+s^2Q$, with $Q\succeq0$. At each site
$$
 u(s)=\max\{\lambda_{\max}(A_0+sJ+s^2Q),\lambda_{\max}(-A_0-sJ)\}
$$
is convex, equals the actual signed peak at zero, and bounds the true error from above along the entire line. For multiple fixed observation sets, divide each maximum by its parent maximum with a small positive floor and take their maximum. Adding $\gamma s^2$, $\gamma>0$, yields a strictly convex scalar price.

Here is a sufficient curvature interval with sharper first-order information than an absolute variation bound. Use a material orthonormal frame for the *actual parent metric*. Write $I_s=I+sJ_I+s^2Q_I$. Let $H=\nabla_{I}^{2}Y$, $B_1=n\cdot H$, $h_1=\|dY\|_{\rm op}$ and $h_2$ bound $\sup_{|v|=1}|H(v,v)|$. For $s h_1\le.2$, the perturbed tangent map has smallest singular value $\ge .8$; consequently $\sin\angle(n_s,n)\le sh_1/.8$ on the initial normal branch. Subtracting the parent connection before taking the dot product with $n_s$ gives
$$
 II_s=(n_s\cdot n)II_0+s n_s\cdot H,\qquad
 \|II_s-II_0-sB_1\|\le s^2 R,\qquad
 R=\|II_0\|h_1^2/.8^2+\sqrt2 h_1h_2/.8 .
$$
For each sign the matrix inequality
$$
 k_0(I+sJ_I)\mp(II_0+sB_1)-s^2 R I\succeq0
$$
is sufficient for the true curvature bound on this site. It defines an interval containing zero when the parent is feasible. With a strict initial margin the upper endpoint of the combined finite-site interval varies continuously with $t$; a factor .98 keeps a strict margin at the new site. The upper endpoint is also capped by one and by $.2/h_1$. Minimize the regularized spectral price on the resulting interval. Its unique minimizer depends continuously on $t$ and zero is an admissible comparator. Thus the new complete positions form a continuous family with a nonincreasing normalized maximum on these chosen sites. This definition evaluates the update at every phase, including phases between stored sample positions. Estimating the full continuous spatial supremum and the global normal tube of an accepted physical field requires its own additional proof. See [the scalar position update](../scripts/3f95_short_continuous_phase_position_step.py).
