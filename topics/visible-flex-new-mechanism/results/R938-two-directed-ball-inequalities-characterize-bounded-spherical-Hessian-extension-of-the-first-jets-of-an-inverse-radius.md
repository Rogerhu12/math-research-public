# Two directed ball inequalities characterize the spherical first jets of an inverse radius with bounded signed Hessian

Let $S^2$ have its unit round metric $g_0$. Prescribe a nonempty compact family of spherical directions $\omega_i$ and finite Euclidean vectors $a_i$ (the pairs form a compact set). For the scalar $k$, prescribe $k_i=a_i\cdot\omega_i$ and $\nabla k_i=a_i-k_i\omega_i$. Write $A_k=\nabla^2k+k g_0$. For $B>0$ there exists a global $C^{1,1}$ scalar with all these first jets and
$$
 -B g_0\le A_k\le B g_0
$$
almost everywhere if and only if for every ordered pair
$$
 |B(\omega_i+\omega_j)+a_i-a_j|\le 2B. \tag{1}
$$
The result includes both directions at a pair, accumulating directions and coincident directions. Coincident directions force $a_i=a_j$ by summing the squared inequalities in both orders.

## Derivation

For a function $h$ on the sphere, its positively homogeneous extension $|x|h(x/|x|)$ is convex exactly when $\nabla^2h+h g_0\ge0$ distributionally. For smooth functions this follows from its Euclidean Hessian on planes perpendicular to the radius and zero radial curvature. Equivalently the restriction to each great circle has $h''+h\ge0$. Positive smoothing by rotation and passage to the limit give the distributional statement. A finite homogeneous convex function is the support function of a compact convex body. Thus $B+k$ and $B-k$ are the support functions of bodies $K,K'$ with $K+K'=2B\overline{\mathbb B}$. Their support points at prescribed normals are $p_i=B\omega_i+a_i$ and $q_i=B\omega_i-a_i$. The inclusion $p_i+q_j\in 2B\overline{\mathbb B}$ proves (1).

Conversely let $K=\bigcap_j\overline{\mathbb B}(-q_j,2B)$. Each $p_i$ lies in $K$ and touches its own defining ball at outward unit normal $\omega_i$. Any intersection of equal-radius balls with two distinct points contains an open ball about their midpoint. Indeed the parallelogram identity gives a uniform strict interior margin for the midpoint. Every support point is consequently unique. If $K$ is a singleton, its support function is linear on rays and its complement below has the asserted support function directly.

For the case with interior, at a support point $p$ every outward unit normal $n$ is a nonnegative combination of active ball normals $n_j=(p+q_j)/(2B)$. To see closedness of this cone, an interior point $p_*$ has $(p-p_*)\cdot n_j$ uniformly positive at all active constraints. Separation of a normal from that cone would give a feasible inward direction with strictly positive dot product against the separating normal, after a small admixture of $p_*-p$. Compactness of the constraints makes the perturbed direction feasible for a small step. This proves the cone assertion. For any $z\in K$, each active constraint gives
$$
 (z-p)\cdot n_j\le-|z-p|^2/(4B).
$$
The weights in a positive combination equal to a unit vector have sum at least one. Hence $K\subset\overline{\mathbb B}(p-2Bn,2B)$. In $K'=\bigcap_{z\in K}\overline{\mathbb B}(-z,2B)$ the point $2Bn-p$ attains the upper bound $2B-h_K(n)$ on support in direction $n$. Consequently $h_{K'}=2B-h_K$. Both supports are convex on rays, so $0\le A_{h_K}\le2B g_0$ distributionally. The ordinary Hessian in each smooth chart is locally bounded in distributions, accounting for bounded first derivatives of a support function. This gives $h_K\in C^{1,1}$. The field $k=h_K-B$ has the required tensor and jets.

For a pair with $\omega_i\ne\omega_j$, set $d=|\omega_i-\omega_j|$, $v=a_i-a_j$ and $c=(\omega_i+\omega_j)\cdot v$. Its two tests are equivalent to
$$
 B\ge (|c|+\sqrt{c^2+d^2|v|^2})/d^2 .
$$
On a differentiable boundary curve the local necessary test $|a'|\le B|\omega'|$ follows independently from $D_va=A_kv$ for the Euclidean field $a=k\omega+\nabla k$. It can be evaluated directly from physical data using $\omega=X/|X|$, $h=X\cdot N$ and $a=N/h$.

## A radial shell and its centered support

Fix $0<k_-\le k_+<B$. The same interpolation, with the additional global condition $k_-\le k\le k_+$, holds precisely when (1) and the two collections
$$
 |p_i|\le B+k_+,\qquad |q_i|\le B-k_-
 \tag{2}
$$
hold. Indeed a solution has $(B+k_-)\overline{\mathbb B}\subset K\subset(B+k_+)\overline{\mathbb B}$, with the complementary inclusions for $K'$. Conversely include every $q$ in $(B-k_+)\overline{\mathbb B}$ among the centers $-q$ of the defining balls. Their common intersection alone is $(B+k_+)\overline{\mathbb B}$. All the new balls contain every $p_i$ and the complete intersection contains $(B+k_-)\overline{\mathbb B}$ by (2). At every direction $p=B\omega+a$, $q=B\omega-a$ obey the same norm bounds, whence
$$
 |a|^2\le\min\{2B(k-k_-)+k_-^2,\ 2B(k_+-k)+k_+^2\}
 \le B(k_+-k_-)+(k_+^2+k_-^2)/2. \tag{3}
$$

For the star-shaped surface $X(\omega)=\omega/k(\omega)$, its outward normal is $N=a/|a|$, its centered support is $1/|a|$, and its two forms in the positive $dN$ convention are
$$
 I=k^{-2}g_0+k^{-4}dk\otimes dk,\qquad
 \mathrm{II}=A_k/(k|a|).
$$
It follows that $|\kappa|\le Bk/|a|\le B$. The diameter is at most $2/k_-$. Thus (1)–(3) provide an explicit sufficient test for a curvature and centered support budget on the completed radial graph. The unweighted scalar tensor bound is a sufficient condition for the physical curvature bound. Its failure can rule out this interpolation class. A separate metric constraint is still needed for a rotational material metric on the actual surface.

## Smooth agreement on prescribed open collars

Prescribe all first jets of a $C^2$ hard function on a closed collar, with the part to be retained strictly inside its relative interior. Agreement of the first jets on an open set makes the extension identical to that hard function there. Average over small rotations with a positive smooth approximate identity. Each averaged scalar has the same global tensor and shell bounds, and converges in $C^2$ on compact subsets of the open hard set. Use a cutoff there to restore the exact original function on a smaller collar. The $C^2$ cost on the transition tends to zero. With strict slack in the required final bounds this yields a $C^2$ completion preserving the collars. Equivariance under a finite group of orthogonal symmetries follows by using all its prescribed data and averaging the cutoff and smoothing kernel. On unused interior parts of already provided hard pieces their own physical estimates may be used after the join.

If the completed sphere has $|\kappa|<1/r$ and $X\cdot N>r$, then every signed offset $X+dN$, $|d|\le r$, has positive centered support with the original normal. Its radial projection is a local diffeomorphism of $S^2$ and therefore a one-sheeted covering. For each fixed direction $\omega$, its radial distance increases with $d$ at rate $1/(N\cdot\omega)>0$. Distinct signed offsets are disjoint, proving injectivity of the full two-sided normal map. This proposition concerns a scalar and the resulting spatial surface. For the current larger-waist hard pieces the pair tests for the signed tensor, and the corresponding metric, require their own evaluations.