# R3224. Penalizing the largest supported derivative contributions in a physical position fit

Consider the Cartesian spline positions of R3140. Work on the material shoulder, still matching the exact polar extensions across the seam. In the earlier fits the regularizer used first derivatives on a test grid. The curvature limit is set by the second derivatives on a complete native root. A penalty can be placed directly on those control differences that enter this second test. The fit below uses the complete linearized metric and these new penalties, then measures the quadratic response and verifies the geometry once more on the saved arrays.

## A single convex function bounding the extra curvature cost

Use nanounits for the coefficients of the added position $U$. At an original shoulder root $R$ of time slab zero let $\sigma_R,\Gamma_R$ be the R2253 stretch and connection bounds. Use the two positive numbers
$$
 d_R=\frac{\sqrt6}{.30}\left(\frac{\Gamma_R}{\sigma_R^2}+\frac{13}{\sigma_R}\right),
 \qquad
 h_R=\frac{\sqrt{12}}{.70\,\sigma_R^2}.
$$
Assign each scalar first derivative control the largest $d_R$ over roots meeting any tensor cell on which this control is active. Assign second derivative controls the corresponding maximum of $h_R$. Include the closure of each cell, enlarge the coordinate comparisons by $10^{-10}$ and use zero if the support misses the shoulder. For each derivative of orders $(i,j)$, a tensor cell of index $(a,b)$ uses the controls beginning at index $(a,b)$ and of size $(4-i)\times(4-j)$. Thus assignment uses a maximum over at most twelve adjacent cell weights. The additional five pole columns vanish here.

Let $A$ be the signed first and second control-difference map with these weights, divided by $10^6$. It is a fixed sparse linear operator. If $p=\|Av\|_\infty$ for the free vector $v$, the full flat first derivative has norm at most $\sqrt6\,10^6p/d_R$ on $R$, since each of its six components is a convex combination. For the flat Hessian use $\sqrt{12}\,10^6p/h_R$ counting the mixed entry twice. Consequently for $d,h$ the first and covariant second derivative bounds of R3140 in the moving $F$ metric, still in nanounits,
$$
 h+13d\le 10^6p.                                             \tag{1}
$$
The assertion is for the exact operator. The floating point implementation builds an approximation to that operator for finding proposals. The final certificate uses the original Arb differences and R3192, independent of the computed value of $p$.

The constant in (1) follows also from a bound on the full nonlinear curvature surcharge. Put $B=d/10^9$, $C=h/10^9$, $m=.99999999$ and $k\le3.02423$. If $B\le7.4\cdot10^{-6}$, then
$$
 \frac{k+(C+6.4B/(m-B))/m^2}{(1-B/m)^2}
 \le k+1.00004(C+13B).
$$
Indeed the coefficient of $C$ is $1/(m-B)^2<1.00004$. The coefficient of $B$ after subtracting $k$ is $6.4/(m-B)^3+k(2m-B)/(m-B)^2<13$. Thus, subject to the separate differential limit, (1) gives an additive curvature estimate of $1.00004\cdot10^{-3}p$ before the numerical margins. The formula applies to all convex combinations by convexity of the weighted maximum. It leaves the disk to the complete R3140 verification.

## Two different maximum norms in one fit

At knot 19 and on the two partitions of R3140 level two and R3200, respectively, use the objective
$$
 \max_i\|R_i+J_i v\|_{\rm op}+\mu\|Av\|_\infty ,
$$
where $R_i$ is the input Gram residual in ppb and $J_i$ is its linearization on the physical correction. Split the variables for the matrix residual and $.18Av$. The normal matrix uses the additional term $.18^2 A^TA$. The two proximal steps use R3200 spectral clipping with parameter $\rho$ and scalar clipping with parameter $\rho\mu/.18$. The scalar threshold uses the same sum-of-excesses equation as R3200 with the absolute entries of the vector. This follows immediately by minimizing at fixed maximum absolute value and differentiating in that value.

Use the full gradient square in candidate comparison and carry its damped value to the next right hand side. A first derivative ridge uses $2\cdot 10^{-10}$ in the R3200 trace. Keep the same factorization for $\mu=.012,.06,.25,.65$. Recompute both whole-surface geometry steps of R3192 with the R3200 additional differential limit and evaluate both steps and the raw full step at a separate set of material labels. This is a search over physical directions. No optimality of the splitting iteration is needed.

## One change in fitting yields a joint small-derivative library

[Run 49095859747](https://github.com/Rogerhu12/math-research-public/actions/runs/49095859747/job/151022554941) produced all eight arrays. The extra support operator has 176,070 rows and 50,059 columns on the original level-two partition, and 289,596 rows and 72,193 columns after the refinement of R3200. The first-order and Hessian columns below are the maxima of the R3192 certificates before scaling in nanounits, rounded up. The last two columns are held prices in ppb at knot 19 using three shifts at phase $.197$ on the corresponding partition. The input price is $1.492808$ ppb rounded up on both grids.

Partition | $\mu$ | Full differential | Covariant Hessian | R3192 step | At this step | At full step
---|---:|---:|---:|---:|---:|---:
R3140 | .012 | 387 | 72705 | .7982786893844604 | 1.376159 | 1.360661
R3140 | .06 | 310 | 54567 | 1 | 1.368910 | 1.368910
R3140 | .25 | 159 | 26773 | 1 | 1.391256 | 1.391256
R3140 | .65 | 115 | 15469 | 1 | 1.402070 | 1.402070
R3200 | .012 | 297 | 55157 | 1 | 1.370094 | 1.370094
R3200 | .06 | 243 | 43258 | 1 | 1.377109 | 1.377109
R3200 | .25 | 170 | 29275 | 1 | 1.395107 | 1.395107
R3200 | .65 | 111 | 13417 | 1 | 1.404962 | 1.404962

The R3192 and R3200 search ceilings give identical steps. In particular the second array already works unattenuated under the earlier tube test with uniform projected bound below $156.496$ ppb everywhere. Its held price is smaller than those of the accepted R3192 and R3200 knot-19 arrays on their respective grids. The increase of $\mu$ reduces the Hessian bounds on each mesh, with a cost in the raw held prices.

For the **joint library of all eight full arrays**, the common position and projected differential bounds are $2.657$ and $96.502$ nanounits respectively. The R3216 early comparison gives, for any convex combination including zero,
$$
 k_{\rm new}\le3.022825+1.00004\frac{72705+13\cdot387}{10^9}<3.022904
$$
on the active time band. The projected metric test gives the following whole-clock bound in ppb:
$$
 2.035+2.001\cdot1.00001\cdot96.502+(1.00001\cdot387)^2/10^9<196 .
$$
Use continuous coefficients supported on $[0,1/16]$, zero at zero. The same reach, displacement and regularity conclusions as in R3216 therefore hold for this entire library, including the first vector at full strength. For example an ordinary time hat on knots 18, 19, 20 preserves these bounds. The table compares the central knot only. The unchanged ends of that hat can dominate its maximum over time.

Artifact 16669866500 contains all eight arrays, each archive digest in the report, and `pressure-report.json` of SHA-256 `a88bb7a02993f79f8089a7be3ea66602816bfb7653599d586e1f54efb921f3d8`.
