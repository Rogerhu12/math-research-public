# Exact thick components from finite chord and ball tests with no distances to integrate

**Proved.** This is a static component criterion at the [fixed rational middle](./R940-one-polynomial-middle-sphere-and-a-stress-alternative-for-global-best-errors.md). It also applies at any smooth embedding $H$ of a closed two-sphere with reach at least $R>0$. Keep $g=H^*e$. Fix a material base point $p_*$ and subtract the position there from every pose. Let $\mathcal T_R$ consist of the $C^{1,1}$ isometric embeddings for $g$ of reach at least $R$, so normalized. It is compact in $C^1$. Write $\mathcal C_R$ for the connected component of $H$ there.

Take nested finite sets $\Lambda_j$ containing $p_*$ with dense union in the sphere. At level $j$ use just positions $X_p\in\mathbb R^3$ at the listed labels, $X_{p_*}=0$. Put $d=|H_p-H_q|$ and $a=|X_p-X_q|$. Use the following **two-sided tests** for every pair:
$$
 \begin{aligned}
 a&\le d(1+d^2/R^2), & d&<R,\\
 d&\le a(1+a^2/R^2), & a&<R .
 \end{aligned}                                                        \tag{1}
$$
Also require at each $p$ the existence of a unit vector $n_p$ such that for all $q$
$$
             2R |n_p\cdot(X_q-X_p)|\le |X_q-X_p|^2.                   \tag{2}
$$
Use the space of **positions**, projecting away the auxiliary vectors. Take bounded positions, for example $|X_p|\le B$ with $B$ any constant larger than the intrinsic diameter of $H$. For a rational polynomial $H$ on the unit sphere a rational $B$ can be obtained directly from the sup bound of its derivative using the sum of absolute coefficients of its partial derivatives and the bound $\pi<4$. This is a compact semialgebraic test over rational data for rational labels, $R,B$ and such an $H$. At a strict antecedent the consequent is weak, giving closedness also across the threshold; (2) has compact witnesses. Let $C_j$ be the connected component of the sampled $H$ in this compact set.

Then **the inverse limit of the $C_j$ is exactly $\mathcal C_R$**, by restriction and unique extension. One may also relax both right sides of (1) and the right side of (2) by arbitrary nonnegative constants tending to zero with $j$, nonincreasing in $j$. There are no interpolation, mesh regularity, temporal modulus or unbounded-degree shape parameters in these finite component tests. The qualification about components is important: successful tests at disconnected static configurations do not imply this criterion.

## Exact individual configurations

The normal ball test (2) holds on any such exact image, by the [normal ball criterion](./R940-only-the-unmarked-Hausdorff-limit-family-needs-a-uniform-tube-margin.md). On a surface of reach $\ge R$, the intrinsic distance between points at chord $l<R$ is at most $2R\arcsin(l/(2R))$. Indeed, off the first point, the surface gradient of chord length has norm at least $\sqrt{1-l^2/(4R^2)}$ by (2) at the second point. Follow its negative divided by its squared norm so the chord decreases at unit speed. The vector field is locally Lipschitz away from zero on the $C^{1,1}$ surface, and compactness and the speed bound give continuation and convergence to the first point. Integration gives the estimate, which is at most $l(1+l^2/R^2)$ by bounding the integrand by $1+4x^2$ in the arcsine integral for $x\le 1/2$. Since the intrinsic lengths agree, (1) follows in both directions.

Conversely compatible positions on the dense union passing the limiting exact tests extend by (1) to a continuous injective map on the whole material sphere. Indeed the forward inequality gives uniform continuity and the reverse inequality at a zero chord gives injectivity. The conditions persist on the whole sphere by closure. For the normal witnesses first extract at each listed foot a convergent subsequence of unit vectors from expanding finite samples, and then take limits at arbitrary feet. No continuity of the chosen normals is assumed.

Write $\rho$ for the intrinsic $g$ distance. The estimate just proved on $H$ and (1) give, for every sufficiently close pair, uniformly,
$$
                \rho-C\rho^3\ \le\ a\ \le\ \rho+C\rho^3 .               \tag{3}
$$
On a sufficiently short unit speed material geodesic with points at parameters $-r,0,r$ let $v_-,v_+$ be the successive image increments. The parallelogram identity gives
$$
 |v_+-v_-|^2=2|v_-|^2+2|v_+|^2-|v_-+v_+|^2
       \le 4(r+Cr^3)^2-(2r-8Cr^3)^2=O(r^4).
$$
By the uniform Lipschitz estimate and the bounded Christoffel symbols this gives ordinary coordinate second differences $O(|u|^2)$, using the geodesic with the specified midpoint and coordinate velocity. Smooth by convolution in smaller charts. The same second differences, divided by $|u|^2$ and passed to the limit in the step, bound the Hessians uniformly on still smaller charts. Hence the map is $C^{1,1}$ with uniform bounds. Equation (3) gives the exact metric by differentiation. The unit vector in (2) must be normal by first differences. Thus reach is at least $R$ by the normal ball criterion. This also proves $C^1$ compactness of $\mathcal T_R$, since the uniform estimates apply to every one of its members and the closed tests pass to limits. On this set uniform and $C^1$ convergence are equivalent.

## Components and marked observations

Restriction sends $C_{j+1}$ into $C_j$ by connectedness; surjectivity need not hold. To see the inverse limit is connected, in the compact product of the $C_j$ impose compatibility through the first $k$ factors only. The result is a product of the $k$-th and later factors up to homeomorphism, hence compact connected and nonempty. Their decreasing intersection is connected: two disjoint open sets separating the intersection would cover a sufficiently late compact member, contradicting its connectedness. By the preceding extension and compactness the intersection is homeomorphic to a connected subset of $\mathcal T_R$ containing $H$. Conversely every restriction of $\mathcal C_R$ is connected and contains the sampled $H$. This proves the equality.

For example take the material and spatial axis exchange defining the reversed second half, and write $\mathcal J$ for its action on a pose, recentering as needed. Take the sample sets invariant under the material involution. Suppose that for arbitrarily large $j$ there are $A_j,B_j\in C_j$ with initial sampled diameter $\le D_*$, marked displacement of $A_j$ and $\mathcal J B_j$ at least $\kappa$ times that diameter, and rigid Hausdorff displacement at least $b>0$. One may weaken all three inequalities by additive errors tending to zero. Then there are $A,B\in\mathcal C_R$ satisfying the same tests on the **entire sphere**. Extract restrictions diagonally into the two inverse limits. The convergence is uniform on the expanding samples by (1) against a fixed finite fine subset, then refining the subset. Diameter and both displacements converge: for the marked comparison the supremum on labels is approximated uniformly over all orthogonal alignments and translations by the triangle inequality, and the unmarked assertion follows by Hausdorff approximation and the triangle inequality. Conversely a pair on the exact component passes the finite tests with vanishing allowances by restriction. For a specified rate one may use sufficiently fine nets with a known material covering radius, using the upper chord estimate. Neither the positions nor their connecting components at two consecutive levels need be chosen compatibly for the forward implication.

The constants $R=.298772$, $D_*=2.98768$, $\kappa=.300060$ give strict room relative to the topic ratios. We have not proved the required finite-component membership for arbitrarily fine samples of a single $H$. Passage from the exact component to smooth approximate movies is a separate implication.
