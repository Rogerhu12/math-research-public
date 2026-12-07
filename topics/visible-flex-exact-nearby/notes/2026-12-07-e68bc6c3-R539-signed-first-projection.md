# A signed first singular projection of the actual quintic residual

The complete signed linear estimate in this note applies at the negative-quintic shooting center. The positive-quintic fixed trial requires the extra source in the correction. [Source sign and corrected shooting coordinates](2026-12-07-e68bc6c3-R549-physical-quintic-sign-and-shooting-coordinates.md)

Fix either pair of R540 moderate controls and its physical metric. Recompute the smooth field, both true cut primitives and their full radial derivative at $v_b-q_m+\Gamma a_m$. Let $L$ be the resulting derivative of the R539 raw slope-primitive weak system with $m=3$ or $7$. The full Newton correction for the actual remaining weak equation and both gauges satisfies
$$
 \|L^{-1}r_{\rm whole}\|_{H^1_{\rm mat}\oplus\mathbb R^2}<
 2.259053\,10^{-9}\quad (m=3),\qquad
 4.439324\,10^{-9}\quad (m=7).
$$
The two coordinates are $(16\delta\eta,\delta\kappa)$. This estimate restores these coordinates in a comparison trial for the linear equation. The assumed data are the control pair and the metric $w_b e^\Gamma$, with zero additional amplitude and auxiliary multiplier. The two phase values originally measured at the positive-quintic trial require separate evaluation after the sign change. The estimate here precedes any piecewise Dirichlet replacement. The four compact-column comparisons and their input rectangles are those of [the complete signed response proof](2026-12-07-e68bc6c3-R540-four-certified-material-responses.md).

## Pairing an actual residual with the first left singular space

Let $B$ be the R512 full material operator at $v_b$, and let $S$ be its exact finite nodal Schur operator after solving every zero-nodal radial degree of freedom. All scalar Riesz products are those of R512. The singular lower bounds $s$ for the first and $g$ for the second singular value of $S$ are $(.00036448590,.00261975141)$ and $(.00060676000,.00131039400)$. The first space is simple by the two certified disjoint intervals and the third-value bound.

Use the **first pair of actual dyadic frames of [the particular response receipt](2026-12-07-e68bc6c3-R487-specific-material-newton-receipt.json)**, with right and left vectors $u,\ell$, Ritz scalar $\sigma$, Gram deviations at most $\epsilon$, and directed defects $e_R\ge\|Su-\sigma\ell\|$, $e_L\ge\|S^*\ell-\sigma u\|$. In particular this uses the frames re-evaluated in run 47704121479. The contraction factors for eliminating the zero-nodal defect are bounded by $(.304343,.004130)$ and $(.366012,.004601)$ on the field and parameter rows. Apply the R512 reconstruction to the four freshly measured defects and include the $4.283\,10^{-8}$ normalization allowance. This gives $(e_R,e_L)<(.000077231,.000041492)$ and $(.000105484,.000102486)$.

Let $P_1$ project onto the true first left singular direction. Project the two defect equations onto the complements of the corresponding first right and left spaces. The singular lower bound $g$ on the complementary part gives
$$
 \|(I-P_1)\ell\|\le a=(g e_L+\sigma e_R)/(g^2-\sigma^2).
$$
The numerical bounds are $a<.021199,.172671$. Hence $\|P_1\ell\|\ge(1-\epsilon-a^2)^{1/2}$. For any reduced load $y$,
$$
 \|P_1y\|\le
 \frac{|\langle\ell,y\rangle|+a\|y\|}{\sqrt{1-\epsilon-a^2}} .
$$
This estimate requires just one dimension in the first singular subspace.

Take $y$ to be the reduced residual of the selected quintic **with both of its selected parameter coordinates** at the original R512 operator. Let $f$ be the original complete signed load and $q_N$ its trial's nodal trace with these coordinates. Pair the reduced load $f_N^{\rm eff}$ with the left vector. Equivalently pair $f$ with its unique adjoint homogeneous zero-nodal extension. The signed interval in the particular-response receipt is for precisely this quantity: its bulk/cap/gauge action is evaluated on the actual continuous quintic lift and its zero-nodal defect is charged by $s_0(7.608\,10^{-9})e_Z/a_Z$. Since $y=f_N^{\rm eff}-Sq_N$ up to a consistent overall sign,
$$
 |\langle\ell,y\rangle|
 \le |\langle\ell,f_N^{\rm eff}\rangle|+
 \big(\sigma\sqrt{1+\epsilon}+e_L\big)I_m\|q\|_{H^1_{\rm mat}\oplus\mathbb R^2}.
$$
Here $I_m\le1+\sqrt{1+9m^2}/(1449\cdot3.14)$ and the full trial norms are $<1.240\,10^{-10},1.127\,10^{-10}$. The resulting signed action costs $1.33280\,10^{-13},1.33541\,10^{-13}$.

The original weak residual has norm $<1.220455\,10^{-12},1.223650\,10^{-12}$. Its restriction to zero-nodal tests in their radial-derivative dual has norm $z_0<5.36\,10^{-13}$ in both cases. Indeed the cap and two evaluation rows vanish there; the reported volume prices are $5.292\,10^{-13},5.324\,10^{-13}$, with the additional true cap/parameter transfer $<2.56\,10^{-15}$ even if retained in full. The zero-nodal $H^1$ to derivative factor $H_Z=\sqrt{1+(1+9m^2)/(1449\cdot3.14)^2}$ is included. With the R512 mixed bound $\alpha_m$, elimination costs $\|y\|\le\|r\|+\alpha_m z_0$. The resulting estimates on the actual first projection are $1.62647\,10^{-13},3.84479\,10^{-13}$. With $s,g$ as above this implies
$$
 \|S^{-1}y\|\le\sqrt{\|P_1y\|^2/s^2+\|y\|^2/g^2}.
$$
The two nodal estimates are $6.91414\,10^{-10},1.255201\,10^{-9}$. The [complete radial reconstruction](../results/R512-two-finite-angular-material-borders-have-genuine-inverses-on-every-radial-mode.md) multiplies these by $1+H_Z\sqrt{\alpha_m^2+\beta_m^2}$ and adds $H_Zz_0/a_Z$. The resulting full R512 trial errors are **$9.07365\,10^{-10}$ and $1.720428\,10^{-9}$**. This use of the actual left projection improves the earlier estimate from the operator norm alone.

## Transfer of the particular error

Restore the two coordinates of the original selected quintic as a parameter-only comparison vector $e$ for the new Newton step, with the sign prescribed by the residual. Their magnitudes are bounded by $(1.336287\,10^{-11},1.483\,10^{-14})$ and $(1.212663\,10^{-11},1.483\,10^{-14})$ in product coordinates. Use the exact [R536 nonlinear volume calculation](2026-12-07-e68bc6c3-R536-locked-particular-prices.py) with shell extent zero. Summing the old-density, quadratic and normalization entries of its two regions now costs only $1.176\,10^{-16},1.110\,10^{-16}$. The two-cap nonlinear remainder costs $4\,10^{-16}$ and the old exterior multiplier to R539 primitive allowance is $10^{-15}$. This retains all positive errors in R536 and R539 without deleting unrelated terms from a residual norm.

For the original full residual $r_B$, the identity $L^{-1}r_B=(I-L^{-1}(L-B))B^{-1}r_B$ incorporates the signed estimate already proved. Let $M\ge\|L^{-1}\|$, $d\ge\|L-B\|$ be the previous smooth-state budgets $(8452.69,.000098)$ and $(7000.82,.000184)$. Add the certified actual compact-load solution $h_{\rm comp}$ at $L$. If $\delta$ is the above sum of true nonlinear and cap remainders, triangle addition gives
$$
 \|e\|+\|h_{\rm comp}\|+(1+Md)\|B^{-1}r_B\|+
 M(\delta+d\|e\|).
$$
This proves the asserted current smooth-state bounds. The [rational scalar evaluation](2026-12-07-e68bc6c3-R539-signed-first-projection.py) uses the earlier public frame receipt directly. The [short receipt](2026-12-07-e68bc6c3-R539-signed-first-projection-receipt.json) includes the intermediate reduced residual and signed prices. [Application to the true polar Hessians](2026-12-07-e68bc6c3-R539-outer-polar-strong-recovery.md)
