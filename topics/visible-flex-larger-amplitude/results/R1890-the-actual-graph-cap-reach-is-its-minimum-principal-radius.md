# R1890. The reach of a developed elliptic cap is exactly its minimum curvature radius

For each actual R1878 disk and all sufficiently close R1886 traces, let $C$ be the maximum absolute principal curvature of the **developed** surface. Then
$$
                     \operatorname{reach}(M)=1/C .
$$
This is reach in Euclidean space of the entire closed disk including its rim, with all one-sided conormals allowed. In particular there is no additional nonlocal self-contact test for any one of these graph disks. Computing $C$ and checking contacts with a different piece remain separate problems. Neither the diameter nor the curvature of a formal interpolated second form substitutes for $C$.

## A general graph lemma

Let $M$ be a compact $C^2$ regular graph over a convex planar domain with $C^2$ boundary, with height a concave function. Assume the boundary geodesic curvature towards the graph interior is strictly positive everywhere. The metric is assumed $C^2$ in regular material charts, as for the present graphs. Put $R=1/C$ for $C>0$.

First there is no off-diagonal local minimum of the ambient chord length on $M\times M$. Of two distinct points choose the one of smaller height, say $P=(p,f(p))$, and write $Q=(q,f(q))$, $d=q-p$, $a=f(q)-f(p)\ge0$. Move the first point along the actual graph above $p+sd$, $s\ge0$. Convexity of the plane domain allows this even from the rim. Concavity gives $df_p(d)\ge a$. The right derivative at zero of half the squared distance to $Q$ is
$$
                      -|d|^2-a\,df_p(d)\le-|d|^2-a^2<0 .
$$
This argument also covers the case of two boundary points without any assumption on the signs of their outward conormals.

Each shortest intrinsic path on the disk is a geodesic in the ordinary smooth-surface sense, including its one-sided tangents at its ends. Indeed extend the metric locally across the smooth boundary. A defining function positive on the inside, taken to be signed distance in a small collar, has negative covariant Hessian in tangential directions at the boundary by the sign of the geodesic curvature. This sign persists on the nearby level curves. A short ambient-manifold geodesic in a convex normal neighborhood connecting points of the disk cannot cross to the other side, since an exterior negative minimum would have zero first derivative and strictly negative second derivative of signed distance. The same excludes interior tangencies of such a geodesic to the boundary. Local replacement gives the assertion for each minimizing path. Compactness supplies the minimizers and continuity of the intrinsic distance.

For a minimizing arc of length $\ell\le\pi R$, its ambient curvature is at most $1/R$. Projection onto its midpoint tangent yields
$$
                 |P-Q|\ge 2R\sin(\ell/(2R)).
$$
Consider the compact set of pairs with intrinsic distance at least $\pi R$. If nonempty, its shortest ambient chord must be attained on the level $\ell=\pi R$, since strict inequality would give the forbidden off-diagonal local minimum. Thus its shortest chord is at least $2R$. It follows for every chord shorter than $2R$ that
$$
 d_M(P,Q)\le2R\arcsin(|P-Q|/(2R)).
$$
The closed-set reach criterion, Theorem 1 of J.-D. Boissonnat, A. Lieutier and M. Wintraecken, [The reach, metric distortion, geodesic convexity and the variation of tangent spaces](https://doi.org/10.1007/s41468-019-00029-8), now gives reach at least $R$. Conversely at any interior point both tangent normal balls of radius below the reach miss the graph. Expansion along a principal direction bounds the absolute principal curvature by the reciprocal of that radius. Interior approximation of rim points proves the same bound on the closed disk. Taking the supremum gives the reverse inequality. Reflection proves the identical statement for convex height functions.

## Application and an intrinsic interior test

In [R1878](R1878-true-complete-graph-caps-from-the-balanced-latitude-through-the-pole.md) the full cap projects diffeomorphically onto a strictly convex domain. Its upward graph height is strictly concave. Its intrinsic boundary has inward geodesic curvature greater than $.33959$, independent of time. Each property persists for the indicated [R1886](R1886-one-scalar-conormal-condition-for-a-complete-elliptic-cap-and-its-shoulder.md) graph neighborhood. The lemma therefore applies to the actual balanced metric. In its notation $C$ is the maximum eigenvalue of $B_y=\nabla^2y/\sqrt{1-|dy|^2}$ measured in $g$. There is also a way of reducing the interior maximum calculation using only $g$.

Suppose $\Lambda>0$ and everywhere $K<\Lambda^2$. If
$$
                 \nabla^2K+K(\Lambda^2-K)g>0                     \tag{1}
$$
in the disk interior and the actual maximal principal curvature at the rim is below $\Lambda$, then $C<\Lambda$. Indeed if $C\ge\Lambda$ is attained at an interior point, the eigenvalues there are $\lambda=C>\mu=K/\lambda$. Work in a normal orthonormal frame principal at that point with indices $1,2$. The larger eigenvalue is smooth locally. Its first derivatives there are $\nabla_i B_{11}=0$ and
$$
 \nabla_{ii}\lambda=\nabla_{ii}B_{11}
              +2(\nabla_iB_{12})^2/(\lambda-\mu).
$$
Codazzi gives $\nabla_1B_{12}=0$. Differentiating the determinant twice in direction one yields
$K_{;11}=\mu\nabla_{11}B_{11}+\lambda\nabla_{11}B_{22}$.
The commuted Codazzi identity used in R1878 gives $\nabla_{22}B_{11}=\nabla_{11}B_{22}+K(\lambda-\mu)$. Consequently at this maximum
$$
 0\ge\mu\lambda_{;11}+\lambda\lambda_{;22}
 =K_{;11}+K(\lambda^2-K)
     +\frac{2\lambda}{\lambda-\mu}(\nabla_2B_{12})^2 .
$$
This contradicts (1). The regularity through the pole follows from the R1878 coefficient bounds and elliptic bootstrap. The maximum argument applies to any smaller compact subdisk with its own boundary data as well.

For a target disk reach $.33134$ it suffices to bound the actual $C$ by $1/.33134$. Condition (1) is sufficient, and has not been assumed as an established inequality for this metric. Failure of that particular intrinsic test would leave the graph reach identity intact.
