# Finite exact metric and curvature conditions at moving physical points

Let $F_t$ be a continuous family of $C^2$ immersions of a compact surface and prescribe a positive metric $H$ at a finite list of material points. At one such point let the rows of $T$ be the two material derivatives, let $G=TT^T$, let $n$ be the unit normal, and write $b=-T(dn)^T$. Set
$$
 U=G^{-1/2}T,\quad M=(G^{-1/2}HG^{-1/2})^{1/2},\quad
 L=U^TMU+\eta nn^T.
$$
For any $\eta>0$ the symmetric matrix $L$ is positive and $T L^2T^T=H$. An ambient transformation fixing $F_t(p)$ with first derivative $L$ and zero second derivative there preserves $n$ and changes $b$ to $\eta b$. Choosing $\eta=\min(1,(1-\nu)/(r\|H^{-1/2}bH^{-1/2}\|))$ gives both focal signs at the center with margin $\nu\in[0,1)$. Use $\eta=1$ at $b=0$. With $H=F_0^*e$, $\nu(0)=0$ and the initial focal bound, the initial transformation is the identity. The underlying finite-point world jet construction also permits a nonzero second ambient derivative. Here the zero choice realizes both curvature inequalities by one scalar.

**A compact, globally invertible realization for every positive $L$.** Write $y=x-c$, $A=\log L$ and use column vectors in the formula below. For $s=|y|>0$ put
$$
 w=\max(0.7,2.25\max(0,\lambda_{\max}(A))),\qquad
 v=\operatorname{clip}\!\left(\frac{\log(R/s)}{w},0,1\right),\quad
 \tau(s)=10v^3-15v^4+6v^5.
$$
The ambient map is $c+\exp(\tau(s)A)y$. It equals $c+Ly$ for $s\le Re^{-w}$ and the identity for $s\ge R$. Its derivative is $\exp(\tau A)(I+Ay\otimes d\tau)$. The nonconstant determinant factor is
$$
 1+\frac{\tau'(s)}s y^TAy\ \ge\ 1-\frac{15\max(0,\lambda_{\max}(A))}{8w}\ \ge\ \frac16 .
$$
The estimate uses the exact maximum $15/8$ of the derivative of the quintic step on $[0,1]$. The map is a proper local diffeomorphism of $\mathbb R^3$ of degree one and hence a global $C^2$ diffeomorphism. This argument allows any positive spectrum. Its displacement is at most $R\|L-I\|$ throughout the ball. The same bounds apply with $L^a$, $0\le a\le1$, using $a\log L$.

For distinct centers take radii below $0.48$ of their nearest mutual distances. The maps have disjoint support balls and preserve them, so each center sees only its own prescribed jet. For a continuous family of closed embeddings, fixed distinct material labels give a positive minimum distance by compactness in time. If a measured center collides, the actual implementation weakens its exponent by $\min(1,(R/R_*)^3)$ and omits a radius-zero field. For bounded $A$ the size of the first two derivatives of the displacement is then $O(R^3)$ and $O(R^2)$ respectively, so this alternative extends continuously in $C^2$. The exact center identity applies where the exponent equals one.

On the registered odd-support torus, the next shape controls use the previously observed upper metric, lower metric and focal sites as material labels. At the endpoint the support radii also lie below half their distances to the other signed witness positions; a coincident material label is fixed by its own centered map. Thus the exact finite signed witnesses survive. A separate radius bound uses the absolute unmarked margin $E$ to ensure $R\|L^a-I\|\le E/4$ for every terminal ball. Disjointness then gives an upper bound $E/4$ on the Hausdorff displacement of the full terminal image, so its unmarked motion is at least $3E/4$. The initial image and diameter remain fixed.

The transition annuli contain a second derivative of the cutoff and can create new curvature or metric peaks. The physical input to the evaluation is the returned registered torus from the [signed parallel construction](R940-a-registered-radius-eighth-and-a-continuous-parallel-profile-lower-the-metric-error-on-the-same-initially-induced-torus.md), together with its subsequent retained compact coefficients. This finite-point result supplies trial deformations. A tube or a bound on the common metric over the entire new surface requires its own checks. [Ambient map and its two derivatives](../scripts/r940_realize_the_exact_registered_metric_and_both_focal_signs_at_moving_torus_anchors_with_compact_positive_world_maps.py) · [Full-field evaluation](../scripts/r940_apply_exact_positive_tangent_stretches_at_the_moving_points_of_a_closed_torus_and_price_the_full_transition_regions.py).
