# R2254. Elimination of finite stresses on star-shaped elliptic caps with transverse parabolic boundaries

**Theorem.** Let $P$ be a smooth immersion of a sphere, with a choice of unit normal and origin such that $P\cdot n>0$. Let $D$ be a smooth closed material disk with $K>0$ in its interior. On its boundary suppose $K=0$, $dK\ne0$, and the unique null direction of the second form is transverse to the boundary. A finite symmetric contravariant tensor measure $\sigma$ supported on $D$ satisfying
$$
 \int dP^T dV:\sigma=0\quad\text{for every smooth vector field }V
$$
is zero. There is **no single graph requirement**, convex projection hypothesis or restriction on the spherical area of the Gauss image. Boundary stresses are allowed from the start.

Thus if the complement of $K<0$ is a finite union of disjoint such disks, physical first variations $J_P(V)$ plus arbitrary signed smooth tensors compactly supported in $K<0$ are uniformly dense in all continuous symmetric metric variations. Indeed a separating measure is supported on the disks. Localize to each using a cutoff identically one near that disk and zero near the others. Apply the theorem and then Hahn–Banach. For a compact movie satisfying these conditions at each time the same time partition as in [R2353](R2353-uniform-density-of-physical-variations-and-signed-waves-across-weakly-elliptic-graph-disks.md) works.

### A stress potential and the boundary estimate

In positive local coordinates write $S^{ij}$ for the components of the measure including coordinate density. Put $T^j=\sum_i P_i S^{ij}$. Equilibrium is $\partial_j T^j=0$. On the sphere there is an ambient vector potential $Y$ with
$$
 Y_x=-T^2,\qquad Y_y=T^1
$$
as distributions in every positive chart. Indeed these right sides form a closed vector-valued one-form. Local primitives follow by convolution on smaller disks and integration, subtracting the mean and using the $L^1$ Poincaré inequality to pass to distributions. On overlaps they differ by constants, and continuation along paths is single valued by simple connectivity. Choose the constant so $Y=0$ outside $D$. Locally $Y$ has measure derivatives and belongs to $L^2$, by the planar compact support inequality of R2353 applied to localized smoothings. Testing $V=\phi n$ gives $B:S=0$ as a measure.

Use local planar graph coordinates with height $z$ near any point of the disk. As in R2353, on a smaller simply connected neighborhood the two horizontal equations give a scalar Airy potential $w$ with $D^2w=\operatorname{cof} S$. Its gradient is locally $L^2$ by the same measure derivative estimate. At a boundary point we can subtract an affine function so $w=0$ on the exterior side. The vertical equation gives
$$
 \operatorname{div}((\operatorname{cof}D^2 z)\nabla w)=0 .
$$
This holds across the boundary. In the interior, smooth ellipticity up to sign gives smoothness.

Flatten the boundary with $x$ an inward defining coordinate and $y$ along the boundary, taking $\partial_x$ on the boundary along the null direction. Choose these coordinates in a collar by extending a smooth inward null vector along the boundary to a transverse field and using its flow. In such coordinates $B_{yy}$ stays nonzero, $B_{xy}=O(x)$ and $B_{xx}=O(x)$. The transformed divergence-form coefficient $A$ for $w$, up to sign, is a smooth positive scalar times $\operatorname{cof} B$ in these coordinates. This follows from the graph relation $B=\pm D^2 z/\sqrt{1+|\nabla z|^2}$ before the coordinate change and the transformation law for the cofactor. On the inside, after shrinking the collar,
$$
 c(\xi_x^2+x\xi_y^2)\le \xi^TA\xi\le C(\xi_x^2+x\xi_y^2),
 \qquad
 A_{11}=O(1),\quad A_{12},A_{22}=O(x).
$$
The determinant has a simple zero, giving the lower bound. The entrywise upper orders hold also after a $y$ derivative.

Here is the needed boundary regularity argument. Take tangential difference quotients $v_h=(w(x,y+h)-w(x,y))/h$. They are locally $H^1$, zero on $x<0$, and locally bounded in $L^2$ uniformly in $h$. With $A_h$ the translate, their weak equation is
$$
 \operatorname{div}(A_h\nabla v_h)=-\operatorname{div}\big(((A_h-A)/h)\nabla w\big).
$$
Test on the full chart by $\eta^2 v_h$ with a compact smooth cutoff. Only $x>0$ contributes. For $|u|_x^2=u_1^2+xu_2^2$ the bilinear forms of $A_h$ and of its difference quotient are bounded by $C|u|_x|v|_x$. Absorb half of the coercive integral by Cauchy's inequality. This bounds $\int_{x>0}\eta^2|\nabla v_h|_x^2$ by a constant times the integral of $|\nabla w|^2+|v_h|^2$ on a slightly larger chart. Weak compactness yields $w_{xy}\in L^2$ across the boundary and $\sqrt x\, w_{yy}\in L^2$ inside. The tangential derivative $w_{yy}$ has no boundary measure, by testing against cutoffs depending only on $x$ in its first-derivative representation. Indeed all Hessian entries are locally measures by smooth coordinate change. The equation solved for $w_{xx}$ now gives $w_{xx}\in L^2$ across the boundary, since $A_{11}$ stays nonzero and $A_{22}=O(x)$.

Under a change of coordinates the stress is a smooth nonzero scalar times the cofactor of the transformed flat covariant Hessian of $w$, with the connection of the graph projection coordinates. The difference from the coordinate Hessian uses only smooth factors times $\nabla w$. Consequently there is no boundary mass, and in the interior collar
$$
 \sqrt x\,S^{11},\ S^{12}\in L^2,\qquad S^{22}/\sqrt x\in L^2.
$$
For the last bound use $B:S=0$ and the indicated orders of $B_{xx},B_{xy},B_{yy}$.

### The signed determinant integral

It follows that $Y_x\in L^2$ across the collar. For a strip $0<x<2r$ write $\|\cdot\|_r$ for its $L^2$ norm, using finitely many collar charts. Integration from the zero exterior trace gives $\|Y\|_r\le 2r\|Y_x\|_r=o(r)$. Let $\Pi$ denote orthogonal projection perpendicular to $P_x$. Because $\Pi Y_x=-S^{22}\Pi P_y$,
$$
 \|\Pi Y\|_r\le 2r(C\|S^{22}\|_r+C\|Y\|_r)=o(r^{3/2}).
$$
This last gain controls the potentially singular component of $Y_y$.

In the open disk consider the one-form $\omega=P\cdot(Y\times dY)$. The mixed terms in its derivative cancel since $P_x\times Y_y-P_y\times Y_x=0$ by symmetry of $S$. Hence
$$
 d\omega=2P\cdot(Y_x\times Y_y)\,dx\wedge dy
        =2(P\cdot n)\,|P_x\times P_y|\,\det S\,dx\wedge dy .
$$
The density is integrable by the weighted bounds. Cut off the form at $x=r$, using a function of $x$ equal to one for $x\ge2r$, with derivative bounded by $C/r$. The Stokes error is bounded by
$$
 \frac C r\bigl(\|\Pi Y\|_r\, r^{-1/2}\|\sqrt{x} S^{11}\|_r+
                   \|Y\|_r\,\|S^{12}\|_r\bigr)=o(1).
$$
Indeed $Y_y=P_x S^{11}+P_y S^{12}$ and only the part of $Y$ perpendicular to $P_x$ contributes to the first product in the cross product. Thus the integral of the displayed density over the disk is zero. In the interior $B$ is definite and $B:S=0$, so $\det S\le0$ with equality only for $S=0$, by conjugating by the square root of either $B$ or $-B$. Positive support forces vanishing throughout the interior. There is no boundary mass, proving the theorem.

The assumptions here must be checked on any proposed physical input. In particular, allowing large Gauss image does not remove the boundary transversality and simple-zero requirements. This is an exact uniform-density test, with no quantitative inverse estimate.
