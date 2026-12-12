# R2615. The original closed sphere has a global positive spatial gain for full-time averaging

For the original R2151 embedding, every native clock slab and every persistent asymptotic material ray now meet the nonparabolic witness hypothesis of R2571. This closes all **82,944 of 82,944** original material-cell and time-slab pairs. In the notation of R2523, on the entire material sphere there exists $\gamma>0$ such that for every $s>1/2$
$$
 \|z\|_{H^{-s}_t H_X^\gamma}
 \le C_s\big(\|p_t(X,D)z\|_{L^2_{t,X}}+\|z\|_{L^2_{t,X}}\big),
 \qquad p_t(X,\xi)=B_t(X)(J\xi,J\xi)/|\xi|.
$$
Use the native piecewise operator and finite atlas of R2555/R2571. The witness concerns the original physical motion, including both poles, its joins, all real clocks and all material covectors. The estimate controls a weak temporal norm. A bounded unprojected nonlinear position inverse and a whole-surface metric refinement remain additional requirements.

**Proof of the geometric hypothesis.** R2539 and R2551 give finiteness of persistent material labels; R2547 checks both Cartesian poles and R2583 supplies the finite spatial distance exponent at the remaining algebraic candidates. R2567, R2579 and R2607 closed 82,935 original pairs. For each of the 190 remaining dyadic boxes in the last nine pairs, take the same five true second forms at the equally spaced clocks of its own slab as in R2607. Write $F(X)\in\mathbb R^{45}$ for the determinants of pairs among their ten rows. A nonzero component, or a nonzero linear combination, rules out a common kernel there. If a ray $v$ is scalar-characteristic for the entire slab, $B_t(v,v)=0$ throughout. An invertible row pair implies $B_tv\ne0$ at one of the chosen clocks. At that clock the real symmetric form must have negative determinant. Uniformly nonzero curvature at every clock was never needed.

**The last interval test.** On each normalized radial and rational half-angle box use the center $X_c=(r_c,2\arctan u_c)$ and coordinate radii $h_r,h_q$. Evaluate $F(X_c)$, $\partial_rF$ and $\partial_qF$ with directed bounds, differentiating the exact radial Fourier coefficients before interval evaluation. The angular radius uses the derivative upper bound $2$ for $2\arctan u$. For any proposed binary64 vector $w$, the two-dimensional mean-value formula certifies $w^TF(X)\ne0$ throughout the box whenever
$$
 \operatorname{dist}(0,w^TF(X_c))>
 h_r\,\sup|w^T\partial_rF| + h_q\,\sup|w^T\partial_qF|.
$$
Try the raw minors, then individual mean-value bounds, then project the center residual off the two midpoint derivative columns under three diagonal scalings. Only the directed inequality, evaluated after saving the proposed coefficients, decides validity. Numerical rank assumptions do not enter it. Subdivide an undecided box and check total dyadic area at every input leaf.

The 190 recorded inputs were replaced by **240 strictly certified leaves in 290 tests**. Three leaves used an actual combined minor. The other 237 were accepted by individual tests. Shards 0–3 respectively processed 132, 3, 55 and 0 inputs, with 180, 3, 57 and 0 accepted leaves. No unresolved input or descendant remains. Apply the near/far averaging argument of R2571 and its finite-cover conclusion. This proves existence of a positive exponent. The $1/1632$ exponent available locally on some nonexceptional patches is not asserted globally here.

[Immutable verifier](https://github.com/Rogerhu12/math-research-public/blob/6aa1547da5b4220bf17130aa5eeab451232d0fed/.github/workflows/larger-6b811939-spatial-derivative-separation-for-persistent-null-vectors.yml) · [Four public archives and execution logs](https://github.com/Rogerhu12/math-research-public/actions/runs/48961259960) · [Source boxes](https://github.com/Rogerhu12/math-research-public/actions/runs/48957520823). Each output contains the identified originals, dyadic addresses, strict margins and any witness coefficient vectors. SHA-256 values in shard order:

```
a829095fdce0ba08492f4612b533545b2f0fd149a0cdde9864e4e9a33b3da0d0
839d031bd45d2d42930d068d26524890b1ce6d924247c8e0950a49130ff7350b
8091f5ace39b29dcec34ea44e280e54bc5ad0354317a7a9ae3d1da710fcaa02e
87c3403923a3e233432e7d49446bce5717865da3869344dc278354f31907b426
```
