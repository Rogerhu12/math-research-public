# Exact finite radial epigraph reconstruction keeps the original feasibility threshold

**可信度：有限标量极小化的可行构造已证明；未来实际新输入上的下降须由真实张量复价决定。**

With the actual physical field and material chart fixed, let $\ell_{i,1}\le\ell_{i,2}$ be the two generalized log eigenvalues before applying the radial scalar density. If $h_i=b_i+B_i c$, the finite common-metric minimax constraints are exactly

$$
\ell_{i,2}-h_i\le u,\qquad
h_i-\ell_{i,1}\le u.
$$

For any coefficient vector inside its prescribed box, choosing

$$
u=\max_i\max\{|\ell_{i,1}-h_i|,\ |\ell_{i,2}-h_i|\}
$$

makes that vector and epigraph feasible. Thus an approximate LP output can supply coefficients for a **new** feasible proposal: first project the coefficient increment into the unchanged box, then recompute all actual two-eigenvalue residuals and raise the epigraph to their maximum. The whole original unscaled system and coefficient bounds are checked again. No optimizer status is changed and no feasibility tolerance is enlarged.

The implementation uses exact retained binary coefficient differences for the box, steps any rounded endpoint inward when necessary, and takes an outward next floating value for the new epigraph. Both the literal original linear rows and independently reconstructed actual log eigenvalues are checked against the unchanged raw tolerance. This is a finite floating computation, not a directed continuous metric certificate or an assertion of exact LP optimality.

The already completed material run 48035783889 had a second LP whose original residual was 7.0582196171e-8 against its 2e-8 gate. It remains recorded as rejected. Its raw coefficient vector was not exported, and this change does not rerun that old LP to invent a different historical result.

The revised kernel is for a genuinely new whole-bank radial subproblem after the active full physical continuation. An accepted material-only update must strictly improve the actual complete pulled-back tensor on the same retained bank. It changes no physical coefficient, waist parameter, diameter, material map or geometry counter. All actual physical conditions and the proven base-chart identity remain separately recorded.
