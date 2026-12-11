# R2034. A convex test on spatial two-jets for a moving normal tube

**Proved.** This test uses a convex enclosure of the position and its first and second derivatives **together**. It supplies curvature and signed support throughout one patch, including between times. At its central jet the curvature test is exact with a quadratic loss nearby. It applies to the finite rational quintic motions of [R2030](R2030-the-full-operator-on-two-finite-quintic-closed-motions.md).

## Test at the vertices

Write a spatial jet as $(P,A,B)$ with $P\in\mathbb R^3$, a $3\times2$ column matrix $A$, and a vector of three symmetric $2\times2$ forms $B$. One may use the flat connection in a rotating polar frame since adding tangent-valued terms does not change the normal curvature. Suppose all tuples in the patch belong to the convex hull of a list indexed by $i$. The list need not consist of actual jets of a surface.

Choose a rank-two matrix $C$, a unit normal $n_*$ to it, and a pair $\Gamma$ of symmetric $2\times2$ forms. Use the same choices over this list. Put
$$
 L_i=C^TA_i+A_i^TC-C^TC,\qquad R_i=B_i-A_i\Gamma.
$$
For $k>0$ impose
$$
 L_i>0,\qquad k^2 L_i-\sum_{j=1}^3 R_{ij}L_i^{-1}R_{ij}>0 .                 \tag{1}
$$
For support take one positive definite spatial matrix $W$ and tube radius $\rho>0$, with $\rho k\le1$. Choose $a\in\mathbb R^2$, a real $\gamma$ and $0\le\delta<1$. Put
$$
 d^2=2(1-\sqrt{1-\delta^2}),\qquad
 Z_i=WP_i-A_i a,\qquad Y_i= Z_i-2\rho Wn_*-\gamma n_*.
$$
Impose
$$
 (A_i^T n_*)^T L_i^{-1}(A_i^T n_*)\le\delta^2,\qquad
 n_*\cdot(Z_i-\rho Wn_*)>
        d\|Y_i\|+d^2\max(0,\rho\|W\|+\gamma/2).                 \tag{2}
$$

Then the entire hull consists of regular jets with principal curvatures of absolute value less than $k$. There is a unique choice of unit normal $n$ with $n\cdot WP > \rho\, n\cdot W n$.

## Proof

Write $L,R$ for the same affine functions at a convex combination. We have $A^TA-L=(A-C)^T(A-C)\ge0$. The second inequality in (1) is the Schur complement of the block matrix with leading block $k^2L$, the three $R_j$ across the rest of the first row and $\operatorname{diag}(L,L,L)$ below. This is positive on the whole hull by affinity. Thus for any nonzero $v$,
$$
 |R(v,v)|^2\le(v^TLv)\sum_j v^T R_j L^{-1} R_j v
 < k^2(v^T L v)^2\le k^2|Av|^4 .
$$
The first inequality follows from Cauchy–Schwarz on each component. For either normal the contraction of $A\Gamma$ vanishes, proving the curvature assertion.

The first condition in (2) is another affine block positivity condition by adjoining the scalar $\delta^2$ to $L$. The second holds on convex combinations by the triangle inequality. The squared length of the tangent projection of $n_*$ is
$$
 (A^T n_*)^T(A^TA)^{-1}(A^T n_*)\le\delta^2 .
$$
Choose $n$ so $n\cdot n_*>0$ and put $e=n-n_*$. Then $|e|\le d$ and $e\cdot n_*=-|e|^2/2$. Expanding and using $n\cdot Aa=0$,
$$
 n\cdot(WP-\rho Wn)
 = n_*\cdot(Z-\rho W n_*) + e\cdot Y-\gamma |e|^2/2-\rho e^T W e>0 .
$$
The other sign cannot pass. This fixes the normal without having to propagate signs between patches.

## Choosing the fixed tensors

At the central jet $(P_*,C,B_*)$ write $C^+=(C^TC)^{-1}C^T$. Use
$$
 \Gamma=C^+B_*,\qquad
 a=C^+ W(P_*-2\rho n_*),\qquad
 \gamma=n_*^T W(P_*-2\rho n_*) .
$$
Then $Y_*=0$ and $R_*=n_*(n_*\cdot B_*)$. With these choices the second test in (1) at the central jet says exactly that both absolute principal curvatures are below $k$. The central support condition with $\delta=0$ is also exact.

For jets within distance $h$ of this regular jet, $L=A^TA+O(h^2)$. In a fixed ambient orthonormal basis with last vector $n_*$ the first two residual forms are $O(h)$ and only enter the sum in (1) quadratically. The last residual form differs from the actual signed second form by $O(h^2)$ since $n-n_*=O(h)$, $(n-n_*)\cdot n_*=O(h^2)$ and $n\cdot R=n\cdot B$. Thus the squared self-adjoint curvature test differs in operator norm by $O(h^2)$ after normalization. In (2) one can use $\delta=O(h)$ and $Y=O(h)$, again making the losses second order. In particular any compact family satisfying the strict pointwise inequalities with margins admits these tests on sufficiently small patches with shrinking jet hulls.

## Global and finite use

For a strongly spatially $C^2$ sphere movie checked patchwise in this way, the strict weighted support fixes a continuous normal at each time. Every offset $P+s n$, $|s|\le\rho$, is an immersion with positive support along the linear flow $\exp(uW)$. Every nonzero orbit meets the unit sphere once, by strict increase of squared norm and its limits at infinity in either direction. Projection of each offset onto this section is a local diffeomorphism, hence a one-sheeted cover by compactness, connectedness and simple connectivity. On each orbit the offset parameter has flow coordinate derivative $1/(n\cdot W(P+s n))>0$ by normal projection. The levels are disjoint, giving global embedding and reach at least $\rho$ by the nearest-point condition. This is the support argument of R1365 with the patchwise sign choice justified here.

For R2030 the time numerator has degree eight. Use a tangent half-angle parameter on two overlapping circular charts. Angular frequency at most 14 has common denominator $(1+u^2)^{14}$ and numerator degree at most 28 there, including after material angular differentiation of the trigonometric fields. In the first polar cell divide the regular expressions before conversion. In other polar cells a common factor $r^2$ clears the denominators of the two derivatives, giving radial degree at most seven. A homogeneous tensor Bernstein net with strictly positive scalar weights gives a jet hull by dividing its vector controls by the corresponding scalar controls. Indeed the original Bernstein weights times the scalar controls renormalize to a convex combination. Subdivision may be done on the homogeneous net before dividing. These nets shrink under refinement since each rescaled polynomial numerator and denominator tends uniformly in its fixed-degree coefficients to a constant and the exact denominator stays positive. A separate norm test on the initial position controls can supply the diameter bound. Numerical discrimination of the required strict inequalities on the particular films is a separate calculation.
