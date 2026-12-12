# R2590. Exact tangency and finite enrichment for one common initial metric

**One initial surface across all selected positive positions.** Fix the R2530 B initial frame, a common linear space for changing its actual Cartesian position, and the positive-time spaces from R2530 and R2566. A lower model for a simultaneous update can be computed separately at each clock. It reproduces the full penalized residual at the current input, including its first variation in every common initial direction. It also gives the exact cost along any common direction after adding one more test for that direction.

Let $n$ count spatial sample sites at one clock. Encode symmetric tensors as $(E,\sqrt2 F,G)$ in the fixed orthonormal frame. Let $J_0,J$ be the initial and current position-to-Gram Jacobians on this grid, $r$ the current signed Gram discrepancy, $\Lambda$ a positive diagonal matrix, and $c^Ty=0$ the waist condition on the physical update. For a common initial displacement $w$ write
$$
 d(w)=\min_{c^Ty=0}\frac{\|r-J_0w+Jy\|^2+y^T\Lambda y}{n}.
$$
This is a quadratic model of a finite-grid solve. The physical nonlinear residual and the effect of changing the whitening frame are evaluated separately. Positive regularization contributes to this model and cannot be included in a lower bound on a free, unregularized metric discrepancy.

For each tested tensor $u_i$, take $y_i$ minimizing the same expression with $u_i$ in place of $r-J_0 w$. Set $p_i=u_i+Jy_i$ and define
$$
 K_{ij}=(p_i^Tp_j+y_i^T\Lambda y_j)/n,\qquad a_i=p_i^Tr/n,\qquad G_i=p_i^T J_0/n.
$$
The residual columns $(p_i,\Lambda^{1/2}y_i)$ are precisely the orthogonal projections of $(u_i,0)$ onto the complement of the range of $(J,\Lambda^{1/2})$ on $\ker c^T$. Projecting once more onto the span of the residual columns proves
$$
 b(w)=(a-Gw)^T K^\dagger(a-Gw)\ \le\ d(w).
$$
If the tests contain a nonzero multiple of $r$, the twice-projected residual at zero equals the first projection. Consequently
$$
 0\le d(w)-b(w)\le \|J_0w\|^2/n,
 \qquad \nabla b(0)=\nabla d(0).
$$
The difference is the squared length of the omitted projection of $(J_0w,0)$ divided by $n$. In particular $u=J_0w$ as an extra test closes the gap on the whole line through $w$. For zero $r$ the statements at zero hold without adding a test.

**Adaptive use.** Minimize a maximum over the clock models, each with the same coercive common displacement penalty. At a trial minimizer query all exact $d_t$ and add the omitted initial tensors. This generates a nondecreasing sequence of lower optima bounded by the true optimum. If the trial upper value exceeds its lower value, at least one clock gains a linearly independent residual column. Indeed otherwise $d_t=b_t$ for every clock there. With finite spaces the process terminates after at most $\sum_t\operatorname{rank}J_{0,t}$ such strict increases in aggregate rank, even with rank-deficient tests. Exact subproblem minimization is assumed for this finite termination statement. Both the rank argument and the bounds refer to the linearized problem only.

**Implementation on physical positions.** In the first pass take the 13 higher and the other 25 lower positive positions of R2566 on B, with the same initial field at all times. Use the shared quintic basis $(46,33,27)$ graded with $.76$ and the complete eight-diagonal spatial normal equation for each positive clock, with $\Lambda_{ii}=4\cdot10^{-14}\max((J^TJ)_{ii},10^{-6})$. Scale discrepancies and all displacement variables by $10^{11}$. The eight tests consist of the residual, its products by the signed radius from the seam, $\cos2q,\cos4q$, masks near waist and seam, and the third and seventh spectral matrix powers normalized in the same tensor convention. The first test guarantees the tangency above in exact arithmetic. Numerical factorization and truncation are separate from the algebraic statement. Any resulting change to the initial surface defines a new metric requiring fresh physical verification.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/aaa35ffa69030b7267e3e535b99a6767a4203673/.github/workflows/larger-6b811939-projected-physical-stresses-across-thirty-eight-fixed-metric-clocks.yml) · [Public run 48954758389](https://github.com/Rogerhu12/math-research-public/actions/runs/48954758389). The program constructs the blocks directly from actual position derivatives. The initial-metric workflow in the same directory evaluates candidate common displacements on those blocks.
