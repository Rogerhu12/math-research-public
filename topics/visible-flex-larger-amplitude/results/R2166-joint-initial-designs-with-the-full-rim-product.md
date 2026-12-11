# R2166. Evaluate six shared initial designs with the full rim product

**Numerical design experiment.** For the physical predictor of [R2162](R2162-two-physical-sections-with-all-rim-couplings.md) simultaneously fit one initial position and independent positions at a set of positive times. Rows in the table are different designs. Each row uses one and the same induced reference for all its checks. None of the six rows is an additional level of the R2142 refinement sequence.

## Equations

The initial increment uses a Chebyshev–Jacobi position space $(D,M,K)$ of R2138 with the marker condition. Apply the complete eight-block radial operator $(n_x,n_y,L)$ of R2162 at each positive time $t_i$, again with that marker. Write $J_i$ for the moving and $V$ for the initial derivative of the Gram three-vector in the orthonormal frame of the old reference. If $r_i$ is the moving Gram minus the **current** initial Gram, the linearized mismatch is
$$
 r_i+J_i y_i-Vv.
$$
Let $R_i$ be the constrained inverse of $J_i^TJ_i+D_i$ from R2158 and $Y_i=R_iJ_i^TV$. Elimination gives
$$
 H=D_0+\sum_i\left[(V-J_iY_i)^T(V-J_iY_i)+Y_i^TD_iY_i\right],\qquad
 b=\sum_i(V-J_iY_i)^T r_i .
$$
This follows by the exact positive identity of [R2158](R2158-rim-support-in-the-radial-normal-operator.md). Solve $Hv=b$ on the initial marker kernel and $y_i=-R_iJ_i^Tr_i+Y_iv$. Repeat the same solve with right hand sides from the quadratic Gram parts of $y_i$ minus that of $v$. Try adding the first and second answers scaled by $h$ and $h^2$. The sum of squared residuals decreases with $h=1$ in all 24 accepted steps. The four moving diagonal factors are $(5\cdot10^{-11},10^{-11},2\cdot10^{-12},10^{-12})$ applied to $\max(10^{-6},\operatorname{diag}J_i^TJ_i)$. The initial ones are $(2\cdot10^{-9},7\cdot10^{-11},2\cdot10^{-12},2\cdot10^{-13})$ applied to $n\max(10^{-5},\operatorname{diag}V^TV)$ where $n$ is the number of positive times. The largest measured relative difference between the blocked and direct LAPACK moving solves on the first right hand side over all 200 factorizations was below $1.95\cdot10^{-10}$. At each factorization the positive identity is also checked on the first column at scale $10^{-5}\|V_1\|^2$.

## Independent physical grids

The four common times are $.015225383132953851,5/256,.51953125,1$. Add $(1-\cos(j\pi/(n-3)))/2$ for $1\le j\le n-4$. Use the R2162 training grid. For the final check take six shifted probes per radial cell at $(j+.271)/6$ and $4L+9$ angular probes with the same fractional shift in the quadrant, retaining the boundary lines. Reconstruct the frozen initial basis with the R2151 six-jet repair, form the **new** initial Gram and measure the relative spectral peak against it. RMS here is the surface-grid root mean square of the Frobenius norm at the time of the largest spectral reading. Both metric columns have units $10^{-12}$.

|Section|Moving|Initial|$n$|Initial variables|Moving slots per time|Peak|Time|RMS|Sampled max $\lvert\kappa\rvert$|
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|
|0|82,51,34|10,9,6|4|190|14280|1156.752|.01953125|89.60|3.010190|
|1|126,80,48|13,11,7|4|300|30672|435.739|1|45.02|3.009769|
|2|170,114,60|16,15,9|4|520|52380|450.537|1|27.70|3.014867|
|3|101,67,42|15,13,8|10|413|22050|1076.840|.81174490|90.64|3.013611|
|4|122,84,48|19,17,10|14|693|30672|817.041|.07937323|55.74|3.011724|
|5|149,96,55|14,13,8|14|392|41580|978.848|.82743037|61.67|3.014357|

In section 2 the largest training-grid reading after the fourth step is $2.984\cdot10^{-10}$ to four significant figures. The independent maximum is on the disk at normalized radius .99752558 and longitude $\pi/2$. In sections 3 through 5 the largest readings all occur at times absent from the first three designs. This motivates freezing designs 2 and 4 and solving afresh on unseen times before any attempt at whole-interval refinement. A small residual of the projected linear system alone cannot stand in for the physical spectral test.

[joint.py](../scripts/r2166/joint.py) prints the complete program. Use the R2162 environment, SECTION 0 through 5. [Run 48886320111](https://github.com/Rogerhu12/math-research-public/actions/runs/48886320111) stores the frozen binary matrices, reference vector and moving fields in coupled-state.npz. Section, output artifact and ZIP SHA-256 follow.

```
Pivots 0 16574851964 1ca4cccdc781db7060fd8ca2783ff22c1cb8480937ecc9c508bd00a86c86b4bb
Pivots 1 16575400136 e03588b1c52e67df6cc6b78a943a3dd26a3db2848a12fccbcdf6ef4ef93f70ae
Pivots 2 16573603678 8e2fc45c19daabed6fc067da2dac77f56812129f83918a9dacd2bd95cce45921
Pivots 3 16575201148 5dfce921d293992ce93752ef342d76e118743d66d6dd00e12f09d69c2f6c93a0
Pivots 4 16575263050 bdeb05c6000c54934f3439da948af9c846114cfc59063acb9cbeb8cf56d755cc
Pivots 5 16575720859 e464f59dc73fdfa2f7ca4c6ec2b070d1fab1749b58112ce8b67625cae4089d89
```
