# Four enclosed points give a reach upper bound

Let $P,P_1,P_2,P_3$ lie on a compact $C^2$ embedded surface in Euclidean three-space. Set $D_i=P_i-P$ and assume the matrix $A$ with rows $D_i^\mathsf{T}$ is invertible. Then

$$
\operatorname{reach}(S)\ \leq\ 
R_4=\frac12\max_{s\in\{-1,1\}^3}
  \left|A^{-1}\operatorname{diag}(|D_1|^2,|D_2|^2,|D_3|^2)s\right|.
$$

This uses four spatial positions. Material coordinates and a computed normal are only needed to find good candidates in a numerical search.

**Proof.** For each $0<r<\operatorname{reach}(S)$ the two open balls of radius $r$ tangent at $P$ have interiors disjoint from the surface. Any unit normal $n$ of the surface at $P$ therefore satisfies $|D_i\cdot rn|\leq|D_i|^2/2$ for all $i$. The parallelepiped cut out by these inequalities contains $rn$. Its farthest point from the origin is one of its eight vertices by convexity of the squared norm. Letting $r$ increase proves the bound. Reversing all signs gives the same norm, so four signed linear solves suffice.

Each vertex also has a geometric interpretation. It is the circumcenter, relative to $P$, of the tetrahedron with vertices $P,P+s_1D_1,P+s_2D_2,P+s_3D_3$. All eight choices enter the reach bound.

## True positions enclosed around nominal vertices

Suppose $|\widetilde P_j-P_j|\leq e_j$ in Euclidean norm, including $j=0$ with $P_0=P$. Write $d_i=\widetilde P_i-\widetilde P_0$, $\delta_i=e_i+e_0$, and form $\widetilde A$ using the nominal $d_i$. At a specified test radius $r$ define

$$
 b_i=\frac{(|d_i|+\delta_i)^2}{2r}+\delta_i .
$$

If $\widetilde A$ is invertible and $\max_s|\widetilde A^{-1}\operatorname{diag}(b)s|^2<1$, the true surface has reach strictly below $r$. Indeed reach at least $r$ would imply $|d_i\cdot n|\leq b_i$ for a unit $n$. For equality at the reach, obtain the same inequalities by the limit from smaller radii. Thus $n$ would belong to a polytope contained in the open unit ball, a contradiction. This proof also absorbs all direction errors in the rows, including those amplified by ill conditioning. An outward upper bound for $|d_i|$ may be used in $b_i$.

For dyadic nominal vertices and rational $r,e_j$, cross products and the determinant give the three columns of the inverse as rational numbers. An upper rational square root can be obtained by integer square-root rounding. The resulting four rational comparisons give an explicit positional accuracy requirement for an actual surface. A file containing ordinary floating-point samples supplies the nominal vertices; a separate enclosure is needed to establish the specified $e_j$ for the mathematical surface.

## Why opposed points near a physical curvature peak are informative

Suppose the two chords at parameters $\pm h$ on one regular curve through $P$ have expansions $D_\pm=\pm hT+h^2C/2+o(h^2)$, where $|T|=1$ and $\kappa_n=\langle C,n\rangle\ne0$. Take the third chord on a transverse curve with $D_3=hU+o(h)$ and $U$ unit tangent orthogonal to $T$. The rows $(D_+-D_-)/(2h),D_3/h,(D_++D_-)/h^2$ converge to the independent vectors $T,U,C$. Consequently the signed circumcenters are bounded. Their tangent components tend to zero and their normal components tend to $(s_++s_-)/(2\kappa_n)$. It follows that $R_4\to1/|\kappa_n|$. In particular, when a true principal curvature strictly exceeds $1/r$ in absolute value, four sufficiently close actual positions can witness failure of reach $r$.

## Finite numerical spindle positions

Run 47618088763, job 145982735719, screened 24 distinct center candidates on each of five retained point sets. Four exact rational comparisons at each selected stencil give the following bounds. The radius column uses the best nominal-position stencil. The last column uses the most robust retained stencil, which may be different. The test radius is $1779/5000$, strictly below the proven necessary lower radius for this initial diameter.

| Numerical point set | Nominal $R_4$ upper bound | Sufficient Euclidean error bound for each one of four positions |
|---|---:|---:|
| Anchor 3, before local clearance repair | .31263182 | $4.1552\,10^{-6}$ |
| Anchor 8, before the small contact tilt | .30453902 | $4.8959\,10^{-6}$ |
| Anchor 8, after the small contact tilt | .30430680 | $4.8955\,10^{-6}$ |
| Anchor 3, after two clearance repairs | .33048760 | $1.4446\,10^{-6}$ |
| Anchor 8, after five clearance repairs | .31539398 | $3.5040\,10^{-6}$ |

For the last row the three chord lengths are approximately $.008107,.008324,.008140$. The four world positions, material addresses, normal-free rational comparisons and point-error thresholds are retained in artifact 15974931222, 15517 bytes, SHA-256 `351c7173174a04458d71d92da8b4e6a2c53e5d0c73bf69b1adc19a16ef89dbaa`. These results apply exactly to the stored dyadic point clouds. To transfer the resulting upper radius to a mathematical candidate, the four actual surface positions must be enclosed inside the stated errors. The two subsequent source-line averages define different shapes.
