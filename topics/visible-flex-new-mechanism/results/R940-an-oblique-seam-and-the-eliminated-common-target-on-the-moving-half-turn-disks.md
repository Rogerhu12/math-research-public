# An oblique seam with a common target eliminated on the entire moving polar disk

Keep the [smooth width $w$](./R940-a-fixed-smooth-graph-for-both-full-boundaries-and-the-two-polar-jets-on-the-even-roll.md), the period 21 and the [decaying lift](./R940-a-regular-polar-lift-with-modewise-decay-of-the-real-seam-and-free-physical-pole-data.md). This changes how the lift feeds the free disk. A vertical direction can be almost tangent near a steeply falling edge. There is a fixed gauge in which the whole seam is regular with an explicit margin. The corresponding interior solve can eliminate a general common tensor exactly for a quadratic loss.

## Position and seam

On $0\le u\le 10.5$ set
$$
 h(u)=u+.42(w(0)-w(u)),\qquad
 \alpha=\pi h(u)/h(10.5),\qquad
 z(u)=.52 S((u-.7)/2.4) S((6.6-u)/2.2).
$$
Extend $h$ and $z$ oddly with the natural circle identification for $\alpha$ and period 21 for $z$. Here $S$ is the clamped quintic step. The functions defining the angle are $C^2$ and the inverse is $C^2$ since $h'\ge1$ and the map is linear near the two ends of the half interval. In a collar use inward $r$ and material coordinates
$$
 (u+r a(u),w(u)+r b(u)),\qquad
 (a,b)=3.55(\sin z,\cos z).
$$
At $r=0$ the Jacobian from $\alpha,r$ to material coordinates is
$$
 \frac{3.55h(10.5)}{\pi}\,
 \frac{\cos z-w'\sin z}{1+.42|w'|}.
$$
This is positive. More precisely $w'$ can be nonzero only where $3.19<|u|<4.05$, so on that set $|z|=.52$ and the numerator is $\cos(.52)+|w'|\sin(.52)$. Since $\sin(.52)>.42\cos(.52)$ the fraction is at least $\cos(.52)$ everywhere. A fixed open collar works by compactness and local invertibility along the simple boundary. The formula here uses the material coordinate chart from the annulus side at the seam, irrespective of the disk interior.

In the notation of the rolling frame $T,V,N,k,q$, the lift data in this gauge are
$$
 X=F(u,w(u)),\qquad D=aT+bV,\qquad E=-k(a+qb)^2 N .
$$
These follow from differentiating along a straight line in the flat material plane. On the moving gaps $k=0$. At each join, including every join at which a ruling angle has only one-sided derivatives, the required two jets agree as in the fixed-graph calculation. All three coefficients have the Sobolev orders required in the lift, because the new angle and its inverse are piecewise smooth with bounded one-sided third derivatives for this fixed width. Thus the exact lift still glues in $C^2$ with free pole data. The two independent length normalizers of a computational chart can be chosen without changing the target question.

## Eliminating the full tensor for a finite weighted fit

Fix a regular polar frame away from the pole, e.g. columns $\rho^{-1}F_\alpha/L_1,F_r/L_2$ with $L_i>0$ and $\rho=1-r$. At each site let $G_i$ be the matrix of inner products of the columns at phase $i$, and let $w_i>0$ be weights of sum one. For a free common positive matrix $g$ the minimum of
$$
 \sum_i w_i\|G_i-g\|_F^2
$$
is attained uniquely at $\bar G=\sum_i w_iG_i$. It remains positive if the columns have full rank in at least one phase. This follows by the exact expansion into the loss at $\bar G$ plus $\|\bar G-g\|_F^2$. In particular the phase-wise perturbations use the full three-dimensional space of symmetric matrices including the mixed entry. With independent position parameters $y_i$ and Jacobian $J_i$ of $(G_{11},\sqrt2 G_{12},G_{22})$ in the order of the two columns, the block normal matrix of the reduced residuals is
$$
 (w_i\,\mathbf1_{i=j}-w_iw_j)\,J_i^T J_j.
$$
Indeed centering is the orthogonal projection away from constant vectors in the weighted phase inner product. This supplies the off-diagonal terms even when position coefficients are independent between phases. The fit still has to pass the relative spectral norm test. A new interpolated phase must be checked against the already formed $\bar G$, not added to the fit before measuring its discrepancy.

For the curvature residual take any direction with first and second position derivatives $T_*,C_*$. Subtraction from $C_*$ of a prescribed Christoffel combination of the two first derivatives is permitted here. Denote those columns by $A,B$. Let the tangential projection of $C_*$ be $sA+hB$, found by inverting the Gram matrix, and take either continuous unit normal $N$. Then
$$
 d(N\cdot C_*)=N\cdot(dC_*-s\,dA-h\,dB).
$$
This follows by differentiating $N\cdot A=N\cdot B=0$ and $|N|^2=1$. The hinge residual $(R|N\cdot C_*|-\gamma |T_*|^2)_+$ is differentiated inside its positive set by this formula together with the derivative of the squared length. Only an all-directions check controls the shape operator. For the polar frame before the constant length normalizers, the second columns
$$
 \rho^{-2}F_{\alpha\alpha}-\rho^{-1}F_r,\qquad
 \rho^{-1}F_{\alpha r}+\rho^{-2}F_\alpha,\qquad F_{rr}
$$
are the Cartesian Hessian of the disk map on the circular and inward unit vectors in its **parameter plane**. They therefore avoid the coordinate singular terms in the limit at the pole for a $C^2$ lift.

This is a position method and a finite loss identity. It confers no general reduction of a maximum relative error to a quadratic error, and no uniform reach estimate from finitely many curvature directions. An independent material metric must be held fixed during a convergence test.
