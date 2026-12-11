# R2108. The reach-compatible curvature ceiling and two waist tests

**Proved for the original balanced initial surface.** The two material points $(x,q)=(3.45,0)$ and $(-3.45,\pi)$ are more than $3.29174739$ apart. Consequently a movie on this initial surface with reach at least $D_0/10$ must satisfy $\lvert\kappa_i\rvert<3.037901$ everywhere. This uses the necessary focal bound $\operatorname{reach}\le1/\max\lvert\kappa_i\rvert$. A strict overload proved even at the weaker ceiling 3.05 would therefore exclude the required reach for the specified data.

The directed initial-endpoint ODE starts at $(G,G',I)=(1,0,0)$ with step $1/640$. At step 2208 it evaluates both actual transformed material positions using the full R1808 balancing bracket. The reflected state is $(G,-G',-I)$ at the negative latitude because the ODE potential is even, its initial meridian is even, and $I'=1/G^2$. The two angle evaluations use the same endpoint map at $q=0,\pi$. The lower bound on their Euclidean distance was $3.291747394949197769\ldots$, giving $10/D_0<3.0379001790$. A single pair supplies the diameter lower bound.

**Proved sensitivity of the waist load.** Let $J=\int |W|_g\,ds$. For any two incoming Newton traction vectors measured on this fixed material rim, their signed weak loads differ by at most $J$ times their uniform material norm difference. Alternatively, if their covariant angular and mixed shape components differ by at most $\epsilon_{qq},\epsilon_{xq}$ pointwise, the load error is at most $J_{qq}\epsilon_{qq}+J_{xq}\epsilon_{xq}$. The following are outward upper bounds at $x=27/16$.

| Clock | Field | $J$ | $J_{qq}$ | $J_{xq}$ |
| --- | --- | ---: | ---: | ---: |
| 30 | R2092 two-boundary | 2.377640 | 1.601586 | 1.727365 |
| 32 | R2092 two-boundary | 2.473950 | 1.850348 | 1.195095 |
| 30 | R2100 polar-zero | 3.315067 | 1.822778 | 4.313759 |
| 32 | R2100 polar-zero | 3.552747 | 1.945793 | 4.650188 |

For the metric coefficients $E,F,G$, put $A=\sqrt{EG-F^2}$ and $v=\sqrt G$. With orthonormal components $w_n,w_T$ as in R2076, the two coordinate weights per unit angle are $-v(w_n/G+Fw_T/(GA))$ and $vw_T/A$. Integrating their absolute values gives $J_{qq}$ and $J_{xq}$. The program encloses the actual endpoint differential, material test field and weights on 65,536 closed angular intervals. Both polar-zero fields are reconstructed exactly in the $P_j-1$ basis.

**Numerical evidence for the explicit R2016 waist trace.** For each fixed field invert the monotone R2032 support in the common curvature ceiling $c$. For a two-boundary field the two roots use the centre load minus and plus the sampled R2076 polar conormal allowance. The polar-zero field has zero allowance. The table shows the conservative root at all three independent quadratures and the second root on the finest one.

| Clock | Field | 49 × 288 | 65 × 512 | 89 × 768 | Finest upper root |
| --- | --- | ---: | ---: | ---: | ---: |
| 30 | two-boundary | 4.614188 | 4.604329 | 4.604434 | 4.754506 |
| 32 | two-boundary | 4.440079 | 4.427977 | 4.429109 | 4.550667 |
| 30 | polar-zero | 3.309639 | 3.303595 | 3.304240 | 3.304240 |
| 32 | polar-zero | 3.306276 | 3.299712 | 3.300317 | 3.300317 |

These are attained necessary thresholds from individual fields at the stated quadratures. A proof of overload at a specified $c$ also needs a directed integral at that $c$. Relating a result for the explicit R2016 768-point boundary to a hypothetical exact propagated shoulder requires a bound on their actual difference. The table of rigorous weights gives that bound's relevant physical units.

[Directed diameter and weights](https://github.com/Rogerhu12/math-research-public/actions/runs/48899792728) used [workflow 0eeb8c367fab2cf9d93b78078ef4c7f269d87f05](https://github.com/Rogerhu12/math-research-public/blob/0eeb8c367fab2cf9d93b78078ef4c7f269d87f05/.github/workflows/larger-6b811939-osc-frozen-metric.yml). [Numerical threshold inversion](https://github.com/Rogerhu12/math-research-public/actions/runs/48899419066) used [workflow be7a0f444b02990575bc684a4e0e925bc76d8dcb](https://github.com/Rogerhu12/math-research-public/blob/be7a0f444b02990575bc684a4e0e925bc76d8dcb/.github/workflows/larger-6b811939-osc-frozen-metric.yml).
