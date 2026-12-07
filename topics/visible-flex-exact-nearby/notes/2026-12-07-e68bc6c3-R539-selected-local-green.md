# Source-dependent radial Green norms on the original finite material design

Use the same 19602 radial nodes, both raw polar-boundary design blocks, the center and anchor, and the physical and auxiliary columns as the R512 selection. This calculation measures what a bound for the weak radial equation would need to preserve when estimating geometric derivatives. It uses floating point at the 27cdd physical state. The rigorous infinite-radial inverse remains the one in R512; the continuous nonlinear node problem is separate.

For a local row vector $L$ define the squared response norm at the finite design matrix $J$ by $LJ^{-1}R J^{-T}L^T$. Here $R$ is either the actual nodal material Riesz matrix, including both scalar coordinates, or a body mass matrix. For the latter, use the positive arithmetic mean of the two nodal $w^4$ on each segment times its exact linear-element $L^2$ matrix, with the angular mass $1,1/2,\ldots,1/2$. This is the finite-grid discretization for forcing $w^2 f$ with $f$ bounded in material $L^2$; its continuum transfer is pending.

The bottom right block of the inverse of
$$\begin{pmatrix}R&J\\J^T&0\end{pmatrix}$$
is exactly $-J^{-1}R J^{-T}$. Group each node's two fields together and keep the two copies of the two border rows last. After forward block elimination write $D_i$ for the pivot and $X_i=D_i^{-1}C_i$, $Y_i=D_i^{-1}U_i$ for its connections to the next node and the final border. In the reverse sweep the diagonal block is $D_i^{-1}+[X_i,Y_i]K[X_i,Y_i]^T$, where $K$ is the known next-node and border submatrix of the inverse, and the two off-diagonal blocks are $-[X_i,Y_i]K$. Thus the diagonal and immediate adjacent blocks, including the correlations needed for a slope difference, cost linear time in the radial count at fixed angular cutoff. Eight independently solved transposed systems check the covariance scale for each mass and cutoff. The largest observed relative discrepancy was $.000369$.

On $w<.1$ the design costs for the area-weighted $L^2$ body input are

| $m$ | $\|p/w^2\|_\infty$ | $\|\partial_\theta p/w^2\|_\infty$ | $\|\partial^2_\theta v/w^2\|_\infty$ |
|---:|---:|---:|---:|
| 3 | 21.34 | 39.53 | 39.66 |
| 7 | 21.29 | 119.67 | 120.25 |

Here $v$ in the table is the local nodal response and $p$ its neighboring difference divided by the true node spacing. Summing the norms of individual material modes gives the displayed angular design bounds. On the same cells the material weak-dual input instead gives $1.47\,10^7$ and $3.05\,10^7$ for $p/w^2$. Independent caps, gauge data and control columns are present in $J$. The second input mass has support only on the body. In particular those smaller numbers do not price forcing on the polar rows. The calculation motivates estimating the actual locally normalized volume forcing and treating each polar trace separately.

[Block implementation](2026-12-07-e68bc6c3-R539-selected-local-green.py) · [Exact design assembly](2026-12-07-e68bc6c3-R539-selected-local-green.mjs) · [Numerical receipt](2026-12-07-e68bc6c3-R539-selected-local-green-receipt.json)
