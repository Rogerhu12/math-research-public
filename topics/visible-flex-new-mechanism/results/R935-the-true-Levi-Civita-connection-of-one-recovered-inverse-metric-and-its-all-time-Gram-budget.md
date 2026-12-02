# The Levi-Civita connection of the recovered inverse metric and its all-time position error

Fix an oriented smooth sphere with background metric $g_0$. Let $G$ be one smooth positive **contravariant** symmetric field, and set $g=G^{-1}$. Keep $G$ fixed throughout the time interval. Let $\nabla$ be a torsion-free trial connection. Assume $\det_{g_0} b_t=h$ for the spatially smooth symmetric forms $b_t$ and all times. For the asserted $C^2$-continuity of the positions, assume $t\mapsto b_t$ is continuous in the spatial $C^3$ norm on the compact time interval. The elliptic recovery of $G$ may have nonzero residual.

## Exact correction on the same material

Write $E_i=\nabla_iG$ and $S_i=\nabla_i g=-gE_i g$. Define
$$
 K^k{}_{ij}=\tfrac12G^{k\ell}[(S_i)_{j\ell}+(S_j)_{i\ell}-(S_\ell)_{ij}].
$$
The first two lower indices are symmetric. Direct cancellation gives $g_{km}K^m{}_{ij}+g_{jm}K^m{}_{ik}=(S_i)_{jk}$. Thus $\widehat\nabla=\nabla+K$ is torsion free and $\widehat\nabla g=0$. It is the unique Levi-Civita connection of $g$. The two factors of $g$ in $S_i$ are necessary because the recovered field is the inverse metric.

Use a positive $g_0$-orthonormal frame $e_1,e_2$ and $\epsilon=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$. Put $K_i v=K(e_i,v)$, $b_i=b_t(e_i,\cdot)$ as a column, $c_t=(d^\nabla b_t)(e_1,e_2,\cdot)$ and $R=R^\nabla(e_1,e_2)$. The transformed quantities are
$$
 \widehat c_t=c_t+K_2^Tb_1-K_1^Tb_2,\qquad
 \widehat R=R+(\nabla_1K)_2-(\nabla_2K)_1+[K_1,K_2].
$$
The terms acting on the alternating slots of $b$ cancel by symmetry of $K$. Expanding the connection commutator and subtracting the Lie-bracket derivative gives the second identity. Covariant differentiation in $\nabla K$ acts on every tensor slot. In particular a bound on $E$ alone cannot estimate the corrected Gauss residual. One may equally compute the difference from $\nabla^0=\mathrm{LC}(g_0)$ by these formulas, using $R^0=h\epsilon$ when $g_0,b_0$ are the first and second forms of the reference immersion.

Put $P=-\widehat R\epsilon$. In dimension two the curvature identity for the genuine $g$ gives $P=K_gG/\det G$. Thus $K_g=\tfrac12\det G\,\operatorname{tr}(gP)$. The determinants of these arrays use the $g_0$ frame. Put $J_0=dA_{g_0}/dA_{\rm rd}$ for the auxiliary unit round sphere. The operator norm of the curvature of the Gauss-Weingarten connection of $(g,b_t)$ on a positive round unit pair equals
$$
 f(p,t)=J_0\sqrt{(K_g-h\det G)^2/\det G+\widehat c_t^TG\widehat c_t}.
$$
Indeed the tangential skew coefficient on a positive $g$-orthonormal pair is $K_g-\det_g b_t=K_g-h\det G$. The normal-tangential skew block on that pair has length $\sqrt{\det G}\,|G^{1/2}\widehat c_t|$, since the $g$-unit pair has $g_0$-area $\sqrt{\det G}$. The round unit pair has $g$-area $J_0/\sqrt{\det G}$. Finally the operator norm of a skew $3\times3$ matrix equals the Euclidean norm of its three axial entries. This proves the equality also at $h=0$, where exact flatness requires $K_g=0$.

In the determinant-preserving chart $b_t=P_b(t)/D(t)^2$ with temporal degrees at most $4d,2d$ for $P_b,D$. Multiplying the Codazzi transformation by $D^3$ adds $D(K_2^TP_b e_1-K_1^TP_b e_2)$ to its old numerator. Thus an entire time interval requires degree at most $6d$, a strictly positive denominator bound, and one time-independent Gaussian residual. The old and the corrected connections can be tested on precisely the same $G,b_t$.

## The three physical Gram entries

Let $m,M$ bound the singular values of a $g$-isometric solder relative to the round metric and set $r=M/m$. An existing global immersion $X_r$ of the background sphere provides a global isometric trivialization of $(T\Sigma\oplus\mathbb R,g+ds^2)$ by $(v,a)\mapsto dX_r((g_r^{-1}g)^{1/2}v)+a n_r$, where $g_r$ is its induced metric. This uses no prior immersion of $g$. In this frame the new connection has a skew matrix one-form $A$. Its solder $\beta$ satisfies $d\beta+A\wedge\beta=0$ by torsion-freeness and symmetry of $b_t$.

For a uniform directed upper $f_*<1/4$ on the displayed curvature, the polar-gauge estimate for the skew form gives $\|dQ-QA\|\le15f_*$ in round norm. The gauge construction depends only on the globally defined skew form and its curvature. Therefore $d(Q\beta)=(dQ-QA)\wedge\beta$ has round norm at most $30M f_*$. The round Green-gradient kernel has integral norm $\pi/2$ and the sphere has no harmonic one-forms. The actual Hodge position $Y_t$ with fixed mean satisfies $\|dY_t-Q\beta\|\le15\pi M f_*$. The smoothness and parameter assumptions yield $C^2$-continuous positions by the polar development and Hodge regularity. [Polar gauge estimate](R935-two-polar-rotation-gauges-and-a-whole-sphere-Gram-bound-from-the-curvature-defect.md) · [Bundle trivialization and time regularity](R935-actual-sphere-positions-before-exact-metricity-of-the-common-connection.md)

Write $q=15\pi r f_*$. For $q<1$ the positions are immersions and $(1-q)^2g\le g_t^Y\le(1+q)^2g$. The relative spectral Gram error against the single $g$ is at most $2q+q^2$. Comparing instead with the actual starting material $g_0^Y=dY_0^TdY_0$, divide the two positive form inequalities. The relative eigenvalues lie between $((1-q)/(1+q))^2$ and $((1+q)/(1-q))^2$. All three Gram entries therefore have relative error at most $4q/(1-q)^2$, with the mixed error normalized by the two reference lengths. A sufficient budget for $\varepsilon=10^{-6}$ is
$$
 q\le\frac{\sqrt{1+\varepsilon}-1}{\sqrt{1+\varepsilon}+1}
 =\frac{\varepsilon}{(1+\sqrt{1+\varepsilon})^2}.
$$

A truncated cylinder, nodal positivity, or a finite least-squares energy by itself supplies none of the required whole-sphere enclosures. Any polar extension of $G$ defines the candidate metric and must remain fixed during fixed-metric refinement. A positive replacement for an indefinite $G$ is a different material design. The starting diameter comes from $Y_0$. Embedding, material amplitude, independent unmarked image variation and whole reach require separate estimates.

During refinement the field $G$ itself remains fixed. The supplementary comparison with $g_0^Y$ does not authorize a new material at each level. In particular the proposed J4/J8 elliptic recovery levels design candidates; they are not yet a fixed-metric convergence sequence.
