# A complete Codazzi interpolation retaining the exact moving waists and polar caps of the four realized pairs

**Status: proved within the stated scope.**

Fix any one of the four physical metrics of R1736. There is a strongly continuous family of symmetric forms $B_s$, $-1\le s\le1$, on the whole material sphere. Every $B_s$ satisfies both Codazzi equations for that single metric. At the endpoints these are exactly the two physical second forms. In an open fixed neighborhood of the equator and in open fixed disks about both poles, $B_s$ are the second forms of actual isometric moving patches throughout the time interval. Thus the whole Gauss defect can be confined to two intervening annuli while retaining the actual endpoints and all the prescribed local movements. The theorem leaves a scalar equation on those annuli and the geometry of any resulting global immersion.

## 1. Two genuinely moving polar caps

Use R1736's regular coordinates $\xi=(r\cos q,r\sin q)$ at the north pole. Let $z_\pm$ be the actual vertical components there and $z_*$ the common pole height. We have $g(0)=I$, $dz_\pm(0)=0$. The Hessians
$$
 A_\pm=-aI\pm b\operatorname{diag}(1,-1),\qquad
 a=L/B,\quad b=3eBk_\infty/L
$$
satisfy $a-b>.35$. Here $b>0$ since $h$ has a positive leading coefficient and $G=1/r$ has a positive growing coefficient. Both Hessians have determinant $K_*=a^2-b^2>0$. The data are at least $C^{2,\mu}$ for some $\mu>0$, with smooth coefficients on every annulus away from the pole. This follows by differentiating the convergent Frobenius expansions of R1732. In particular $g$ is at least $C^{2,\mu}$ and $K_g$ is Hölder at the pole. For example, $0<\mu<1/4$ suffices.

Let $w=(1+s)/2$ and $A^{\rm lin}_s=w A_++(1-w)A_-$. Choose
$$
 A_s=\sqrt{K_*/\det A^{\rm lin}_s}\,A^{\rm lin}_s .
$$
All $A_s$ are negative definite with eigenvalues uniformly separated from zero. They have the common positive determinant, take the actual endpoint values, and the quarter shift interchanges $s$ and $-s$. On a disk $|\xi|\le R$, write $\xi=Ry$ and seek height $z=z_*+R^2v(y)$. The Darboux equation in ordinary coordinates reads
$$
 \det\big(D_y^2 v-R\,\Gamma^k_{ij}(Ry)v_k\big)
 =K_g(Ry)\det g(Ry)\left(1-R^2g^{ij}(Ry)v_i v_j\right).
$$
At $R=0$ a solution on the unit disk is $v_s^0=y^T A_s y/2$. On its circle set the actual Dirichlet trace to $v_s^0$ plus
$$
 w\left(\frac{z_+(Ry)-z_*}{R^2}-\frac{y^TA_+y}{2}\right)
 +(1-w)\left(\frac{z_-(Ry)-z_*}{R^2}-\frac{y^TA_-y}{2}\right).
$$
This trace admits a $C^{2,\mu}$ extension using the same formula in the disk. Its correction tends to zero in that space uniformly in $s$ after taking a smaller Hölder exponent if needed. The coefficients of the equation converge in $C^{0,\mu}$ to those at the pole. The zero-boundary linearization at $R=0$ is $\operatorname{cof}(A_s):D^2$. Its Dirichlet inverse from $C^{0,\mu}$ to $C^{2,\mu}_0$ is bounded uniformly along the compact negative-definite path. The parameter-dependent implicit function theorem therefore gives a common fixed $R>0$ and solutions near the quadratics for all $s$. They depend smoothly on $s$ in $C^{2,\mu}$. At the endpoints uniqueness gives the original exact heights. The two axial mirrors preserve each problem. The material quarter-shift interchanges opposite parameters.

For sufficiently small $R$, $|dz|_g<1$ uniformly. The metric $g-dz^2$ is flat by the Darboux equation and develops on the simply connected disk into the horizontal plane. Choose the origin and horizontal differential at the pole to agree with the physical endpoint normalization, which is permitted since mirror symmetry gives $dz(0)=0$. This gives actual isometric immersed caps, with strong spatial $C^2$ continuity in $s$. One can justify flat development at the pole by first developing on sectors off the center, where the solution is smooth. The connection of the horizontal metric is continuous at the center, so the holonomy on circles of radius tending to zero tends to the identity. Curvature vanishes off the center and all those circles have conjugate rotational holonomy; the structure group is $SO(2)$, hence their common holonomy is exactly the identity. A parallel coframe extends across the center by its continuous connection, and its closed forms have zero periods on the disk. Its primitives give the horizontal position. On smaller disks these are graphs, with uniformly definite second form near the center. The endpoint normalization recovers the actual endpoint caps. Equatorial reflection gives the southern caps.

## 2. A localized Codazzi correction on the true intervening annuli

R1732 gives a fixed positive-width actual waist collar at all $s$. On its northern side take a circular subannulus compactly contained in this collar. Take a second circular subannulus compactly contained in the polar disk, away from the pole. They may be chosen disjoint, with a nonempty annulus between them. All coefficients and forms are smooth on both transition annuli. Denote the physical endpoint forms by $B_\pm$ and use $B^0_s=wB_++(1-w)B_-$ as an initial global Codazzi form. It has the exact endpoints and need not satisfy Gauss between them.

For a covariant symmetric tensor $B$ put $S=(\operatorname{tr}_g B)g-B$. This algebraic map is its own inverse in dimension two. The two Codazzi rows of $B$ are exactly the two equations $\operatorname{div}_g S=0$. On each transition annulus interpolate with a fixed latitude cutoff between the stress of the genuine moving patch and the stress of $B^0_s$. The resulting divergence source is supported strictly inside the annulus. It is invariant under the material mirror $q\mapsto-q$ since both adjacent forms and the cutoff have that property.

Every such source is orthogonal to all Killing fields on that annulus for this specific metric. To see this, average a test Killing field $V$ with its image under the mirror. An invariant field is tangent to the fixed meridian $q=0$. Along that meridian $K_g(x,0)$ is real analytic at every finite positive $x$. Its limit at the waist is strictly negative by R1732, while its polar limit is strictly positive by R1736. It cannot be constant on any open subinterval. On a nonempty subinterval of each transition annulus, $K_x(x,0)\ne0$. Since a Killing field preserves $K$, the invariant field vanishes on that subinterval. At an interior point a skew endomorphism in two dimensions that kills its nonzero tangent vector is zero. Thus the value and derivative of this Killing field both vanish at that point. The Jacobi equation along geodesics propagates this to the whole connected annulus. The averaged field is consequently zero. Pairing the invariant source with the original field gives zero as asserted.

Apply Delay's compact-support divergence theorem for unrestricted symmetric two-tensors to the negative of each source on the respective annulus. The formal adjoint is the Killing operator. The orthogonality just proved is precisely the solvability condition. Theorem 1.3 and Section 9.3 supply a smooth symmetric correction supported in that transition region. Choose a fixed weighted inverse on the orthogonal complement for each fixed annulus. Its weighted estimates and interior regularity apply to every time derivative of the sources, since the metric, weights, cutoff and domains are fixed. Extend the corrections by zero and average over the material axial mirror group. Reflection to the southern hemisphere gives both corrections there. The prescribed germs are untouched near the equator and poles. The sources vanish at $s=\pm1$, so the same linear choice gives zero endpoint corrections. One may additionally symmetrize under the combined quarter-turn and $s\mapsto-s$.

Inverting $S\mapsto B$ now gives the claimed global family. Its curvature equation $\det_g B_s=K_g$ holds exactly on the retained polar disks and waist collar. Every other symmetric solution of Codazzi with these same germs differs by a divergence-free stress after the same algebraic involution. A global solution of the remaining Gauss equation would determine relative placement of the disjoint patches by development. The present construction gives neither that solution nor its global radius of injectivity.

The compact-support result used here is Erwann Delay, *Smooth compactly supported solutions of some underdetermined elliptic PDE, with gluing applications*, Theorem 1.3 and Section 9.3, [arXiv:1003.0535](https://arxiv.org/abs/1003.0535). The application uses the full three-component symmetric tensor, whose divergence has two rows in dimension two.
