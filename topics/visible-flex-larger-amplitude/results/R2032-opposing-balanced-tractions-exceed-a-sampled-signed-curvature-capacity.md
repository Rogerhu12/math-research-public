# R2032. Opposing cap and shoulder tractions exceed a sampled signed-curvature capacity

The incoming tensor at $x=27/16$ is the 768-angle R2016 Cauchy tensor. The outgoing tensor is the original R1878 finite cap height via the R2020 Hessian formulas on the **same** numerical metric. Test the curvature bound $c=3.014$. For these specific data there are midpoint material test fields whose numerical boundary flux exceeds the maximum consistent with Codazzi, Gauss, the elliptic orientation and that curvature bound. This supplies a quantitative reason to change the prescribed cap trace. No enclosure of the numerical traces or the integrals is asserted.

For a material test field write $\alpha\ge\beta$ for the eigenvalues of $\varepsilon(W)$ and $p=-\sqrt K$ if $K>0$, otherwise zero. R2028 identifies the centered boundary load $\ell={\cal B}(W)-\int p\,\operatorname{div}W$. The exact pointwise upper bound for a symmetric Newton tensor with the required spectrum is as follows. For $K<0$, maximize $\alpha v+\beta K/v$ for $|K|/c\le v\le c$. Its maximum is attained at an endpoint (an interior stationary point, when present, is a minimum). For $K>0$, maximize $-\alpha K/v-\beta v$ for $\sqrt K\le v\le c$, including any interior stationary maximum $v=\sqrt{\alpha K/\beta}$ when $\beta>0$. The $K=0$ limit is the larger of $\alpha c$ and $-\beta c$. Subtract $p(\alpha+\beta)$ from this support value to obtain the centered capacity. If $\ell<0$ use $-W$ instead. A realized bounded branch necessarily gives ratio at most one.

[Run 48874200698](https://github.com/Rogerhu12/math-research-public/actions/runs/48874200698) used the two coordinate directions times four radial Legendre functions and the real angular modes 0 through 6, a space of 104 fields. It selected a field from the R2028 quadratic Gram problem and then evaluated that particular field against the sharper exact spectral support. Optimizing the quadratic surrogate does not maximize the final signed ratio.

Material phase|Coarse selected field, 27 × 144|Same field, 49 × 288|Fine selected field, 49 × 288
-|-:|-:|-:
0|.482548|.482596|.482515
.5|1.039738|1.039143|1.039104
1|.482574|.482623|.482543

At half time the fine selected field gave centered load 1.1753880 versus integrated capacity 1.1311548. On the 65 sampled phases the largest fine selected ratio was 1.041125 at $t=.57336524$. The interval of consecutive tested phases with ratios above one ran from $t=.35485766$ through $.64514234$. The quadratic norm comparison alone gave only .52138 at half time. The sign-restricted pointwise comparison detects the excess. The numerical test does not cover alternate true boundary curvatures or rule out a filling satisfying a weaker curvature bound. To turn this into an obstruction for a specified exact waist/cap pair requires rigorous error control on its two tensor traces and a directed integral bound for at least one fixed test field.

Use .github/workflows/larger-6b811939-osc-frozen-metric.yml at b49a803fd33e5af5f5e5143e74fa5a0785ba48a1. The out-of-tree ZIP SHA256 values in time-section order are 1755bc8d8968b4d2454a5c70fe6920c3bd447891613b88d09df420cdc65dd4c8, 62b9adbf688851ee11729b1cc592f1a16d95a75aabdee1cd810f7d88651262ed, 6db037fde4d21a18ef6cc715b68bb564f21879d34e040293d8818f6c165d1205, and 41640011563349932efc17fa35daf35ba6fea3ea607301693f5229f45b8cb06c.
