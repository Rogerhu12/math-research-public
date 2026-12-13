# Bounded degree chord tests and one remote partner per material site

**Proved.** The [finite graph criterion](./R940-one-finite-rational-graph-per-scale-for-the-whole-frozen-time-problem.md) can use only $O(N)$ inequalities to define each spatial configuration on $N$ labels. Every label participates in a bounded number of those tests. The variables can be **positions only**. The bounds below concern generation of a configuration and omit the two macroscopic comparison tests at the selected observations. They do not bound the length of a chain.

Keep the same $H,g,R$, base point and exchange. Take rational, exchange-invariant $h$-nets on the unit material sphere with bounded density, $h\downarrow0$. Thus each fixed multiple of $h$ contains a bounded number of sites. For example use the two rational stereographic square grids of level spacing $h/8$ on $[-1,1]^2$ and include the exchange copies and the base point. Each chart is bi-Lipschitz on its square. Use euclidean chords on the unit material sphere when specifying the lattice. Write $D_{ij}=|H_i-H_j|$ and $d_{ij}=|X_i-X_j|$. Impose only the following local comparisons:
$$
     |d_{ij}^2-D_{ij}^2|\le C_0 h^4\qquad\text{if } |p_i-p_j|\le 50h.    \tag{1}
$$
Here $C_0$ is any sufficiently large constant depending on $H,R$. At each $i$ choose two neighbors within $10h$ spanning a well-conditioned triangle there. For example aim at round geodesic displacements $7h$ in two orthogonal directions and use nearest samples. The matrix of the two reference increments has both singular values between $c h$ and $C h$ for small $h$. Write $n_i$ for a unit normal to the **image triangle**.

There exists a permutation $\pi$ of the labels such that the pairs $(p_i,p_{\pi(i)})$ form a $C\sqrt h$-net of the product of spheres. Use just the following remote tests, with $j=\pi(i)$:
$$
 2R|n_i\cdot (X_j-X_i)|\le d_{ij}^2+C_1 h d_{ij}+C_1 h^2,
             \qquad d_{ij}\ge c_1 |p_i-p_j|-C_1 h^2 .                 \tag{2}
$$
Take $C_1$ sufficiently large and $c_1>0$ sufficiently small depending on $H,R$ and the conditioning. To construct the permutation, take Voronoi cells of a maximal $r$-separated set at $r=A\sqrt h$ in the material sphere. There are at most $C/r^2$ cells; each contains at least $c r^2/h^2$ fine labels by covering its central $r/4$-ball. Fix $A$ large so every cell contains at least as many labels as there are cells. For each ordered pair of cells assign one distinct outgoing index in the first and one distinct incoming index in the second. Complete the matching arbitrarily. This gives the required net, using at most one outgoing and one incoming test per index. A near pair among these is allowed.

Use the graph of rounded positions as before, with coordinate spacing $h^6$ and adjacency at matched distance $h^2$, plus the exact sampled middle. For rational $h$ all test choices can use rational constants and algebraic comparisons. Use the macroscopic comparisons with allowances tending to zero, for example $h^{1/2}$ when testing the existence of the exact component. Then success for arbitrarily fine nets is equivalent to the exact two-pose component test. We prove this with a local interpolation argument which also recovers the metric to $O(h^2)$ before enforcing sharp reach.

## Local near congruence

For each $i$ write $A_i,B_i$ for the $3\times2$ reference and image increment matrices of its triangle. Set
$$
   U_i=B_i(A_i^t A_i)^{-1}A_i^t,\qquad
   L_i(p)=X_i+U_i(H(p)-H_i),\qquad
   P_i=\operatorname{proj}_{\operatorname{range} B_i}.
$$
The rank two map $U_i$ has norm $1+O(h^2)$ and preserves inner products on the reference triangle plane up to operator error $O(h^2)$ by (1) and polarization. The reference triangle normal is within $O(h)$ up to sign of the normal to $H$ throughout a $20h$ neighborhood.

For any sample $k$ within $20h$ of $i$, $a=H_k-H_i$ has component perpendicular to the reference triangle of size $O(h^2)$, by Taylor expansion and the normal estimate. The projection of $X_k-X_i$ onto the image triangle differs from $U_i a$ by $O(h^3)$: their inner products with both columns of $B_i$ differ by $O(h^4)$, again by polarization and the Gram estimate. The squared length left in the normal direction is $O(h^4)$ by (1). Thus
$$
         |L_i(p_k)-X_k|\le Ch^2,\qquad
                   |P_i(L_i(p_k)-X_k)|\le Ch^3.                        \tag{3}
$$

If $|p_i-p_j|\le4h$, applying (3) to the three samples of the $i$ triangle with $j$ as center shows $|P_i-P_j|\le Ch$ by conditioning. For $V=L_j-L_i$ we obtain the bounds $O(h^2),O(h^3)$ on $V,P_i V$ at these same three sites. In fact
$$
         |U_j-U_i|=O(h),\qquad
       |P_i(U_j-U_i)|_{\operatorname{range} A_i}=O(h^2).                \tag{4}
$$
The estimates on the reference plane follow by subtracting values on the two edges and dividing by the least singular value. On its normal the first estimate follows from $U_i=0$ there and the angle between reference planes. On the common $2h$ neighborhoods the derivative of $H$ has only $O(h)$ projection onto that normal, so (4) gives $|DV|\le Ch$ and $|P_i DV|\le Ch^2$. Integrating from $p_i$ also gives $|V|\le Ch^2$, $|P_iV|\le Ch^3$ there.

Take a nonnegative partition $\chi_i$ on the unit sphere supported within $2h$ of the labels with derivatives through order two bounded by $C_j h^{-j}$. Normalize translated radial bumps positive on the closed $h$-balls. Then
$$
                            Y=\sum_i \chi_i L_i
$$
has uniformly bounded second derivatives, by writing it near any contributing $i$ as $L_i+\sum_j\chi_j(L_j-L_i)$. At the point in question its derivative differs from $DL_i$ by $O(h)$ with projection onto the image triangle only $O(h^2)$. As $DL_i$ takes values in that plane and has squared-speed error $O(h^2)$, this gives $E_g(Y)=O(h^2)$. Also $Y(p_i)-X_i=O(h^2)$ by (3), and the normal of $Y$ there agrees with $\pm n_i$ to $O(h)$. All these statements use only (1). The lift is linear on positions.

## Necessity and sufficiency

For exact poses, (1) follows from the exact two-sided chord comparisons of the static test and smoothness of $H$. The common $C^{1,1}$ bounds in that test give the triangle normal estimate at the exact surface. The normal ball criterion gives the first comparison of (2) with room in $C_1$. The reverse chord inequality gives the second with room in $c_1$, since $H$ has a positive lower chord bound relative to the round sphere by compactness and immersion. Rounding to $h^6$ leaves the chosen margins, including the triangle normal error of order $h^5$ due to rounding. This proves necessity by the small chain argument in the finite graph theorem.

For sufficiency use the linear $Y$ above at the nodes and interpolate along the graph edges. At adjacent nodes $Y$ changes by $O(h^2)$ in uniform norm and $O(h)$ in first derivative, directly from the formula. The squared-speed convex interpolation identity gives $O(h^2)$ error throughout every edge, with uniform $C^2$ bound. We may retain $H$ itself at the special vertex, since the same zeroth and first derivative bounds relative to $H$ there follow from the formula or (4) and the reference plane estimate. Recenter. The union of the two chains from the middle to the two observations now consists of connected compact sets in a common precompact $C^1$ family. Take a Hausdorff limit there along with limits of both observations. Each limit member can be approached by **nodes**, by the vanishing edge size. Its metric is $g$. Given any two material points, take matching pairs from (2) tending to them on that subsequence. Equation (3) and the triangle normal estimate let both inequalities pass to the limit. They give global injectivity and the normal ball criterion at every pair. Thus every limit member lies in $\mathcal T_R$, giving the required component. Sampling losses in the observations vanish by the interpolant estimate and the bounded derivatives. Apply the rational recovery theorem to that component.

In this argument no global reach assertion was made on the raw fine interpolant $Y$. The next smoothing can also be done directly on $Y$ if desired. The finite tests are far fewer than all pairs, although the feasibility and connectivity problem for the actual middle is still substantial.
