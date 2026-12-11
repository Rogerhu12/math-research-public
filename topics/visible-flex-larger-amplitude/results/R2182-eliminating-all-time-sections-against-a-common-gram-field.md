# R2182. Eliminate all time sections against a common Gram field

**Design calculation.** Use independent R2162 physical position fields at **all** times, including zero. Eliminate the fields against a common Gram variable. In contrast with the restricted initial spaces of [R2166](R2166-joint-initial-designs-with-the-full-rim-product.md), this gives the initial immersion exactly the moving radial and angular freedom. The comparison form for the final measurements is always the actual induced metric of the resulting initial immersion.

At a linearization write $r_i,J_i$ for the residual and derivative against the original orthonormal reference, both multiplied by a spatial weight common to all clocks. Minimize the quadratic
$$
 \sum_i w_i\left(\|r_i+J_i y_i-m\|^2+y_i^TD_i y_i\right)
$$
over the shared weighted Gram change $m$ and the separate corrections satisfying the R2170 waist condition. Give clock zero weight 3 and the other clocks weight 1, then normalize to sum one. The constrained inverse $R_i$ of $J_i^TJ_i+D_i$ gives $y_i=R_iJ_i^T(m-r_i)$. Put $P_i=I-J_iR_iJ_i^T$. The reduced equations are
$$
 \left(\sum_iw_iP_i\right)m=\sum_iw_iP_i r_i .
$$
The left side is positive definite since $\langle v,P_iv\rangle$ is the minimum of $\|J_i y-v\|^2+y^TD_i y$ on the marker kernel and $D_i$ is positive definite. No cross-time dense matrix is needed. Starting at $\sum w_i r_i$, truncate conjugate gradients after $k$ steps. Repeat for the pure quadratic residual of the obtained position increments, with $\max(4,\lfloor k/3\rfloor)$ steps. Line search uses the actual nonlinear weighted variance about the mean form. This variable is eliminated again after each step.

Use five relinearizations, moving diagonal factors $(6\cdot10^{-12},4\cdot10^{-13},5\cdot10^{-14},2\cdot10^{-14},4\cdot10^{-14})$. With $d$ the pointwise weighted variance and $\bar d$ its spatial mean, multiply residuals by $\min(500,(1+d/(\bar d+10^{-27}))^{p/4-1/2})$ using $p=2,2,2,2.6,3.2$. Use R2166's positive times and shifted independent audit. The last CG column gives the ratio of final to right-hand-side Euclidean norm for the reduced residual in the fifth first-order solve.

|Section|$n_x,n_y,L$|Positive times|$k$|CG ratio|Held peak, ppb|Worst time|Sampled max curvature modulus|
|---:|---|---:|---:|---:|---:|---:|---:|
|0|86,55,35|10|16|.03177|.949780|.811745|3.010124|
|1|112,72,43|14|25|.08304|.856957|.172570|3.010109|
|2|139,91,51|12|22|.02582|.839289|.116978|3.010145|
|3|154,100,55|14|20|.11353|.808680|.172570|3.010155|
|4|120,80,46|20|20|.06470|1.216964|.453866|3.010107|
|5|174,117,61|10|20|.03350|.670315|.188255|3.010136|

The unconverged reduced residual is measurable. Sections 0 and 5 actually end their last first-order iteration with ratios .03177 and .03350, respectively. Section 0 started that iteration at .03004. A smaller quadratic objective need not mean a smaller Euclidean residual of the reduced system. All worst times differ from the four original R2166 clocks. No row is a refinement of another because their **initial maps change**.

[mean.py](../scripts/r2182/mean.py) prints the full source. Use the R2162 environment and SECTION 0 through 5. [Run 48893136237](https://github.com/Rogerhu12/math-research-public/actions/runs/48893136237) returned these output ZIPs with SHA-256.

```
Mean 0 16578083851 30a036892a4d26ea0ebb243ea97aa8c998edc174aa94ae9c84b9263358c7e5bd
Mean 1 16579935474 3f6a502078f12f323d22d7c359ad8f8c6b80fc7590ab0c0ed43b127f463e2114
Mean 2 16579587942 408225022c6ff48fded72686a4622c2a5100b54c30790567dabfe00ff93d645b
Mean 3 16578524892 e73a692a0ead991667c4ec18147a618901cc2e9dce98fec00736961dc6747928
Mean 4 16577933824 6bac4667075eddfb6f5ff80eed1f2db84cc792969de667bb3c286b86de05f828
Mean 5 16578239567 15284e5aa6d21992938510d457955e9aeff585caae54054a79fb40fee9b50500
```
