# A convex half-space normal chart gives the actual physical plane foot and a direct positional error bound

Use the fixed finite-center entropy support and radius tensor already established in the [473295 definition](../notes/2026-12-04-47329575513-the-direct-analytic-convex-world-controls-curvature-but-misses-the-hard-joins-and-material-metric.md). Its new center set, radius and temperature are allowed to differ. All claims below concern this single smooth convex support, before the physical collar corrections. No variable list of detected support branches is used.

Let its homogeneous support be h, its position X(n) at a unit normal n, and its spherical radius tensor A(n) on n-perp. Suppose A is at least rho times the identity, with rho>0. Take a fixed orthonormal plane basis E_1,E_2 and n_0=E_1 cross E_2. For a target with plane coordinates b_i, put
\[
 v(t)=n_0+t_1E_1+t_2E_2,\qquad n(t)=v(t)/\sqrt{1+|t|^2},
 \qquad \Phi(t)=h(v(t))-b\cdot t .
\]
The exact first and second derivatives are
\[
 \nabla\Phi=E X(n(t))-b,\qquad
 D^2\Phi=\frac{E A(n(t))E^\top}{\sqrt{1+|t|^2}}
 \succeq \frac{\rho}{(1+|t|^2)^{3/2}} I.
\]
In the middle expression A is extended to annihilate n. The final inequality uses
\[
 |(I-nn^\top)E^\top w|^2
 =|w|^2-\frac{(t\cdot w)^2}{1+|t|^2}
 \ge\frac{|w|^2}{1+|t|^2}.
\]
Thus the stationary point, if it exists, is unique and is exactly the foot on the actual support, with the prescribed projection onto the physical plane.

## A finite existence disk

Write e=|E X(n_0)-b|. If e<rho, every
\[
 T>\frac{e}{\sqrt{\rho^2-e^2}}
\]
is an admissible search radius. For a unit w, integrate the directional Hessian along the ray:
\[
 w\cdot\nabla\Phi(Tw)
 \ge-e+\int_0^T\frac{\rho}{(1+s^2)^{3/2}}\,ds
 =-e+\frac{\rho T}{\sqrt{1+T^2}}>0 .
\]
The continuous convex function therefore minimizes strictly inside the disk. The positive Hessian gives uniqueness. This uses the actual plane mismatch e, not a Gauss-parameter distance or an assumed small Newton step. A bounded Newton search may be used to find this already guaranteed root.

## The residual controls the actual position without a large radius-tensor constant

Let t_* denote the root, and let |t|,|t_*|<=T. Put Delta p=E(X(n(t))-X(n(t_*))) and Delta h=n_0 dot (X(n(t))-X(n(t_*))). The two supporting-plane inequalities of the same convex body give
\[
 -t\cdot\Delta p\le\Delta h\le-t_*\cdot\Delta p.
\]
Consequently
\[
 |X(n(t))-X(n(t_*))|
 \le\sqrt{1+T^2}\,|\Delta p|
 =\sqrt{1+T^2}\,|\nabla\Phi(t)|.
\]
The bound does not require dividing by a possibly small curvature or multiplying by the largest support radius. It applies to a numerical root after including the arithmetic error of its support evaluations in the residual.

## The same physical two-jet

For the current small donor chart, the raw normal uses
\[
 \theta(a,\phi)=\theta_0(\phi)+a(\theta_1(\phi)-\theta_0(\phi)).
\]
After finding n, choose the same unwrapped longitude phi, and set
a=(atan2(n_z,|n_{xy}|)-theta_0(phi))/(theta_1(phi)-theta_0(phi)).
On the registered regular strip this recovers the same normal and the same support position. At that root the previously registered two implicit plane equations determine the first and second physical derivatives, including the derivatives of the moving rim frame and target. This is a change of root coordinates only. It does not replace the original donor jets by fitted values.

The implementation is scripts/r938_fixed_small_entropy_support_and_convex_physical_plane_coordinates.py, git blob 80bb03dcad898cdd901d5ebd6d9649e25d9e5d0e. It reuses the centered entropy moments from ad1cba8d9e78df098c06f3f2ac011fb0678488d5 and 11fd20c791f4a051262812dea236e7d00169b53a. The plane-root formulas and the return to the elevation-linear raw chart were independently checked by the cap branch before the new numerical result was read. The sampled new roots and actual collar curvature still require their own returned receipts. This local convex result supplies neither a full common rotational metric nor a normal-tube certificate for the later nonconvex collar corrections.
