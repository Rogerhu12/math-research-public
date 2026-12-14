# A single ambient coefficient field for a fixed metric without the seam jump

**Proved.** Let $F_t$ be a continuous motion of a compact material surface in the $C^2$ topology. Fix an embedded reference $X=F_{t_*}$ and write $G_t=dF_t^T dF_t$. Fix $0<e<1$. If at each point a positive form $h_p$ gives strict inequalities
$$
              (1-e)h_p\prec G_t(p)\prec(1+e)h_p\qquad\text{for every }t,
$$
then one common metric with the same strict inequalities can be chosen as
$$
              h=dX^T A(X)dX .
$$
Here $A$ is a $C^2$ ambient matrix field with finitely many nonconstant cubic spline coefficients. Every coefficient $A_j$ may be taken to satisfy
$$
               (1+e)^{-1} I\prec A_j\prec (1-e)^{-1} I.           \tag{1}
$$
In particular $h$ has continuous Gauss curvature even if $X$ is only $C^2$. When the motion and the comparison problem have a finite symmetry group, one may average the result over the group. For an equivariant reference, with ambient symmetries given by signed permutations, the field itself may be equivariant on the same centered cubic grid.

### From a single label to a whole motion

At one label write $D=dX$ in any material basis and $P=D(D^T D)^{-1}D^T$. Define
$$
 A_p=I-P+D(D^T D)^{-1}h_p(D^T D)^{-1}D^T.
$$
The restriction to the normal direction is the identity, and $D^TA_pD=h_p$. The inequalities at $t_*$ imply (1). Interpreting $A_p$ as a **constant ambient matrix**, it still satisfies the full strict inequalities on a neighborhood of that label. This follows by continuity and compactness of the time interval. No regularity of the selection $p\mapsto h_p$ is assumed.

Take a finite subcover by these neighborhoods and use their images to cover the compact embedded reference. Let $b$ be the nonnegative centered cardinal cubic B-spline supported on $[-2,2]$. For a spacing $\ell>0$ put
$$
 B_j(y)=\prod_{a=1}^3 b(y_a/\ell-j_a),\qquad j\in\mathbb Z^3.
$$
These functions sum to one and are $C^2$. A support has diameter at most $4\sqrt3\,\ell$. For sufficiently small spacing each nonempty intersection of such a support with the image lies within one member of the cover. Use its constant matrix for $A_j$, and $I$ for supports missing the image. Only finitely many changes to $I$ are needed. At every material point
$$
 A(y)=\sum_j B_j(y)A_j
$$
therefore gives the required inequalities by convexity and (1). Signed permutations preserve the centered lattice. Averaging the conjugate matrices at the transformed indices gives the equivariant version whenever the pose forms are permuted by those material symmetries.

The target is the induced metric of $X$ in the ambient metric $A$. Its intrinsic Gauss curvature agrees, in the weak curvature formula, with the ambient sectional curvature on the tangent plane plus the determinant of the second fundamental form divided by the determinant of $h$. Continuity follows because the ambient metric is $C^2$ and the immersion is $C^2$. One can verify the low-regularity identity by approximating $A,X$ locally in $C^2$ by smooth fields. The induced metrics converge in $C^1$, so in the first-kind curvature formula the terms linear in second derivatives converge distributionally and the remaining terms converge uniformly. The smooth Gauss equations thus identify the resulting continuous representative. The same reasoning applies to a group average with different references, by using the product of the ambient spaces and the list of the immersions as one map into the product, with each ambient metric multiplied by the reciprocal group order. This addresses the [curvature jump defect](./R940-the-intrinsic-curvature-of-the-fixed-quarter-clock-comparison-jumps-at-three-material-seams.md) without asserting that a $C^2$ isometry into flat three-space exists.

### A finite choice of coefficients independent of the spatial audit

Suppose each position link is polynomial in time. Then one can impose the strict matrix inequalities on each time Bernstein coefficient of the Gram after a sufficiently fine **fixed** uniform subdivision. Indeed the preceding proof supplies a uniform positive gap by compactness. All Gram control tensors tend uniformly to the actual tensors at the corresponding left subinterval endpoints as the mesh tends to zero. This follows by scaling the time polynomial to each subinterval and using the fixed change of basis from powers to Bernstein coordinates. Every nonconstant power coefficient tends uniformly to zero. Thus one subdivision works simultaneously for all labels. Conversely strict inequalities on the controls suffice at all intervening times by convexity. At fixed grid and subdivision these inequalities are affine in the finitely many unknown matrices $A_j$. Spatial coverage still requires a whole-domain check. The coefficients are then frozen before refinement of the positions.

In particular the [eleven-change motion](./R940-disjoint-actual-quartic-controls-and-one-spectral-comparison-over-the-entire-motion.md#the-motion-with-eleven-disjoint-changes) admits such a comparison at $74.75$ ppm with $\|A_j-I\|_{\rm op}<74.756\cdot10^{-6}$. For any candidate reference motion the unknowns can also be restricted to dyadic rational coefficients by perturbing finitely many matrices within the strict uniform margins. Neither this existence argument nor the earlier 74.75 ppm verification specifies an effective spacing that reaches one ppm for a corrected physical motion.
