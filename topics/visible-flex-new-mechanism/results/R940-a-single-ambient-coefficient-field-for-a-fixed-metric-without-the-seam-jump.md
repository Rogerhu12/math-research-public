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

## Computing curvature without third derivatives of the reference

A useful variant uses a $C^2$ ambient matrix field $M(p)$ specified in smooth material coordinates. A $C^2$ embedding gives a $C^2$ inverse in surface charts, so such a field admits local $C^2$ extension to ambient space by holding it constant in a transverse chart direction. Its induced metric also has continuous curvature. The following formulas are used by the numerical comparisons. They need only the second jets of $X$ and $M$.

Write $u=X_1$, $v=X_2$, $a=X_{11}$, $b=X_{12}$, $c=X_{22}$, and $\langle x,y\rangle_T=x^TTy$. Let $E,F,G$ be the three entries of $h=dX^T M dX$. For the first-kind Christoffel covectors one has
$$
 \Gamma_{ij,k}=\langle X_{ij},X_k\rangle_M+
 \tfrac12\left(\langle X_j,X_k\rangle_{M_i}
             +\langle X_i,X_k\rangle_{M_j}-\langle X_i,X_j\rangle_{M_k}\right).
$$
Put
$$
\begin{aligned}
 R={}&\langle a,c\rangle_M-\langle b,b\rangle_M\\
  &+\langle a,v\rangle_{M_2}+\langle u,c\rangle_{M_1}
   -\langle b,v\rangle_{M_1}-\langle u,b\rangle_{M_2}\\
  &+\langle u,v\rangle_{M_{12}}
   -(\langle u,u\rangle_{M_{22}}+\langle v,v\rangle_{M_{11}})/2 .
\end{aligned}
$$
Then
$$
 K_h=\frac{R+\langle\Gamma_{12},\Gamma_{12}\rangle_{h^{-1}}
             -\langle\Gamma_{11},\Gamma_{22}\rangle_{h^{-1}}}{EG-F^2}.
$$
Indeed $R=F_{12}-(E_{22}+G_{11})/2$ by expansion, first for smooth data and then in distributions by approximation. The third derivatives cancel. In particular the metric entries, the first-kind covectors and $R$ all add linearly when summing induced metrics with constant scalar weights. The inverse and the determinant in the last expression are computed **after** the sum.

### An exact comparison with the curvatures of individual poses

For $h=\sum w_iG_i$, $\sum w_i=1$ with constant nonnegative weights, let $B_i=\nabla^{G_i}-\nabla^h$, the difference of the Levi-Civita connections. In any $h$-orthonormal basis,
$$
 K_h=\sum_i w_i\left(
 K_i\det G_i+
 \langle B_i(1,1),B_i(2,2)\rangle_{G_i}
 -|B_i(1,2)|_{G_i}^2\right).
$$
To see this, apply the preceding formulas with $M=I$ to each term. Raising the third index of $\Gamma$ uses its own metric. In the averaged first-kind covector the contribution from the raised difference $B_i$ sums to zero after lowering each by $G_i$. The cross terms with $\nabla^h$ therefore vanish in the sum. The remaining squares give precisely the last two terms displayed above. The formula extends across the seams by continuity. Consequently if every $G_i$ has spectral error at most $e$ relative to $h$, then
$$
 \left|K_h-\sum_i w_iK_i\right|
 \le(2e+e^2)\sum_i w_i|K_i|+
       \tfrac12\sum_i w_i\sum_{j,k=1}^2|B_i(j,k)|_{G_i}^2.
$$
This uses the determinant interval $[(1-e)^2,(1+e)^2]$ and the elementary scalar-product bound. The second term cannot be inferred from a spectral error alone.
