# R940B11. Prescribed material displacement at finitely many labels during a full spatial metric correction

Let $X$ be a physical initial configuration with a fixed induced metric and $Y$ another actual material configuration. Choose a single set of labels $p_i$ and weights $w_i>0$ of sum one. Put $x_i=X(p_i)-\bar X$, $y_i=Y(p_i)-\bar Y$, with the corresponding weighted centres. Choose an optimal $Q\in O(3)$ for the weighted least-squares alignment of these labels. In column convention, set $C=\sum_i w_i y_i x_i^T$, $G=\sum_i w_i x_i x_i^T$. An SVD of $C$ gives a choice of $Q$ such that $H=Q^T C$ is symmetric positive semidefinite, including in the rank-deficient case. This follows from maximization of $\operatorname{tr}(Q^TC)$ over the full orthogonal group.

At any real $\lambda$ prescribe the target positions
$$
Z(p_i)=\bar Y+Qx_i+\lambda(y_i-Qx_i).
$$
Their weighted centre is $\bar Y$. Their cross covariance, expressed in the $Q$ frame, is $H_\lambda=(1-\lambda)G+\lambda H$. Whenever $H_\lambda\succeq0$, the same $Q$ is again optimal over the whole orthogonal group. Consequently every position field taking these material values satisfies
$$
\inf_{O\in O(3),\,v\in\mathbb R^3}\ \sup_p |Z(p)-OX(p)-v|
\ \ge\
|\lambda|\,\Big(\sum_i w_i |y_i-Qx_i|^2\Big)^{1/2}.
$$
The condition includes $0\le\lambda\le1$ and can extend beyond one. If $G>0$ and the least eigenvalue $\mu$ of $G^{-1/2}HG^{-1/2}$ is below one, the positive extension ends at $\lambda=1/(1-\mu)$. For $\mu\ge1$ it contains all $\lambda\ge0$. A second SVD of the actual prescribed positions gives the correct weighted lower bound outside this interval too. If each prescribed position is met with an error $e_i$, subtract $(\sum_i w_i |e_i|^2)^{1/2}$ from the lower bound by the triangle inequality. The translation may be different at each time. Only a true upper bound on the complete initial diameter converts these certified lengths into a lower bound for the required ratio. Floating evaluations are reported at their numerical precision.

For example, let $Z=X+\sum_j B_j v_j$ for global $C^2$ scalar functions $B_j$. Prescribing three Cartesian components at each selected label gives three systems with the same coefficient matrix. The choice $\lambda=1$ is attained for any parent field already in this spatial span. For other $\lambda$, the affine constraints must themselves be checked. On the null space of this matrix one can change the entire position while maintaining the anchor bound, using the actual target metric and all three Gram entries. In particular, freezing a local proper polar isometry of the tangent frame gives a least-squares target for the two tangent vectors; it does not grant equalities after projecting them to derivatives of one position.

To concatenate physical spatial nodes, set $Z(s)=(1-s)Z_0+sZ_1$ on each segment and take $s$ to be the quintic increasing clock with zero first and second time derivatives at its endpoints. The entire curve is $C^2$ in time with values in $C^2$ in space and inherits the original material label correspondence. At every material point its Gram satisfies
$$
h_{Z(s)}=(1-s)h_{Z_0}+s h_{Z_1}-s(1-s)\,(dZ_1-dZ_0)^T(dZ_1-dZ_0).
$$
This identity bounds the intermediate compression on each segment and provides a Bernstein polynomial test for the whole time interval at any fixed spatial sample. At a node the material displacement lower bound uses its actual prescribed or measured anchors. Embeddedness, full reach, rigid-registration shape distance and the spatially uniform metric bound still require their respective checks. An updated goal or larger prescribed displacement supplies a new candidate, with all arithmetic charged to that candidate.
