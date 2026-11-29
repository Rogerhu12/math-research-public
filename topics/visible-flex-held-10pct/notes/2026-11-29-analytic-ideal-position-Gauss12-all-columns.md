# Actual all-column ideal nested position-quadrature budgets

## Scope and actual return

The independent source `../scripts/resume_20261128/analytic/ideal_position_gauss12_parameter_budget.py` (SHA256 `5003dcd9bc557728e65bad6dcd408c2b91a6a3f972f81df0895c4d3c28f00f3a`) actually returned exit 0 in tool chunk `aa87d9`. The exact rational calculation took 0.33147510300113936 seconds; the actual process maximum was 15552 KiB. The complete report is outside Git, SHA256 `b935e73677369418c0a4e667832f9255155a5d9844bff863c6cd1034911cc254`, 1550966 bytes. It contains all 25 and 33 columns for the two actual source inputs, including every independent physical support coefficient and the geometric column.

This calculation consumes the two already executed [R102](../results/R102-true-material-core-finite-Fourier-tail.md) reports and the actual all-column weighted-integral report (`39d222d785a0aff82e0e4d1a2bef60ddd7766db6b22d2b0b1689096f90a6ee13`). It does not rerun their recurrences, the ideal Peano-kernel computation, an original core or quadrature generator, a field, a Jacobian, or a BVP. The actual window is the original degree-nine/r4 window. No r6 or r8 material input is selected.

The comparison is between the exact real material core and an explicitly defined ideal nested quadrature: true period $T=2\pi/3$, 64 exact equal outer panels with the original four window joins and sector midpoint inserted, the same ideal Gauss12 rule on each resulting panel, and the previously bounded ideal 24-panel inner weighted approximation. This is not yet an error certificate for the actual binary64 core. The separate binary-rule, affine-node, inverse-angle, elementary-function, summation, cumsum and centre-normalization terms in [R106](../results/R106-material-core-Gauss12-measure-remainder.md) remain unpaid here.

## Input roles and coordinates

The first input is the actually accepted $\lambda=0.128$, $M=24$ field. The second is the actually returned $\lambda=0.256$, $M=32$ field whose original BVP/RMS/BC gates passed but whose metric gate failed; it remains unaccepted. Exact binary64 parameter values, full original coefficients and source hashes are inherited from the paid reports. The settings are the same literal $S=\operatorname{float}(0.675)$, $b=\operatorname{float}(0.3)$ and $k=1/2$.

All derivatives below use the material arclength coordinate $u$. The independent physical columns are $a_j$, $1\leq j\leq M$, with $a_1=q$ and normal-angle support frequencies $3j$. These are not computational-$\psi$ Fourier indices. Neither a solver `pscale` transformation, a logarithmic-$q$ transformation nor a different fixed-support parameterization is silently applied.

Write the exact material phase as $\phi$, curvature as $\kappa=\phi'$, and physical phase derivatives as $Q_j=\partial_{a_j}\phi$. The original complex position integrands are $i e^{i\phi}$ and $-e^{i\phi}Q_j$. Constant unit complex factors do not change the following norm bounds. One complex column represents its complete two-component real Cartesian column; therefore the Frobenius bound is the square root of the sum of squared complex-column bounds, without an extra factor of $\sqrt 2$.

## Full sixth-derivative densities on the original pieces

For each of the protected, transition and complementary pieces, take the already paid r4 bounds $K_0,\ldots,K_5$ for $|\kappa^{(r)}|$. The newly evaluated finite recurrence is

$$
B_0=1,\qquad
B_{r+1}=\sum_{\ell=0}^{r}\binom r\ell K_\ell B_{r-\ell},
\qquad 0\leq r\leq5.
$$

It bounds $|(e^{i\phi})^{(r)}|$ through order six. The geometric density is $B_6$.

For a physical column, use the complete paid unwindowed material phase bounds $P_{j,0},\ldots,P_{j,6}$ and the original scaled window bounds $C_0,\ldots,C_5$. The endpoint-normalized material phase variation vanishes at the half-sector endpoints. Integration by parts in the original definition of $\beta$ thus gives

$$
|\beta_j|\leq\frac{P_{j,0}}{D_-},
\qquad D_- = \frac{333}{318}-S-\frac b2>0.
$$

This is the same true denominator contract as the paid inner report. It does not replace the finite computed denominator by an exact one without accounting for the difference.

The protected-piece bounds are $(1-\lambda)P_{j,r}$. On the other pieces the exact positive-mass representation of $Q_j$ gives

$$
|Q_j|\leq(1+\lambda)P_{j,0}.
$$

On a transition piece, for $1\leq r\leq6$,

$$
|Q_j^{(r)}|
\leq P_{j,r}
+\lambda\sum_{\ell=1}^{r-1}
\binom{r-1}{\ell}C_\ell P_{j,r-\ell}
+\lambda\frac{P_{j,0}}{D_-}C_{r-1}.
$$

Indeed, the exact first derivative is
$Q_j'=(1-\lambda+\lambda W)P_j'+\lambda\beta_jW$.
The undifferentiated coefficient lies in $[0,1]$; each remaining derivative is included in the displayed Leibniz sum. On the complement, $|Q_j'|\leq P_{j,1}+\lambda P_{j,0}/D_-$ and $|Q_j^{(r)}|\leq P_{j,r}$ for $r\geq2$.

If these piecewise bounds are denoted by $Q_{j,r}^{\rm bd}$, the complete physical density is

$$
G_{j,6}=\sum_{\ell=0}^{6}\binom6\ell
B_\ell Q_{j,6-\ell}^{\rm bd}.
$$

No physical coefficient is dropped, including the first $q$ column or the highest $j=M$ column.

The r4 window is $C^4$, so $\kappa$ and every $\kappa_j$ are $C^4$ at all twelve true joins. Consequently $\phi,Q_j$ and the position integrands are $C^5$. Their sixth distributional derivatives have the piecewise densities above and **no fifth-derivative jump atoms**. This uses the original complete piece partition rather than treating the r4 window as analytic. It does not discard the fifth-derivative jumps of the different weighted integrands already handled by R106.

## Outer panels, inner errors and the centre

Let

$$
T_+=\frac{44}{21},\quad h_+=\frac{T_+}{64},\quad
L_{\rm protected}=2S,\quad L_{\rm transition}=2b,\quad
L_{\rm complement}=T_+-2(S+b).
$$

The exact original inserted joins can only shorten the 64 equal reference panels. The complex Peano measure estimate of R106, with the already paid absolute kernel bound $C_K=137736/10^{15}$, gives for each complete column

$$
\epsilon^{\rm outer}_j
\leq C_K h_+^6\sum_{\text{three pieces}}L_{\rm piece}G_{j,6}^{\rm piece},
$$

where $G_{0,6}=B_6$. This also bounds every partial cumulative integral to a query point: the last partial panel is shorter and all preceding panels remain in the same complete partition.

Let $\epsilon_\phi$ and $\epsilon_{Q_j}$ be the paid uniform ideal inner phase errors. Their error is exactly zero on the protected material portion. Since ideal Gauss weights are positive and sum to the exact interval length, no regularity claim for the inner error function is needed. The extra outer-sum error is bounded by

$$
\epsilon^{\rm inner}_0
\leq(T_+-2S)\epsilon_\phi,
\qquad
\epsilon^{\rm inner}_j
\leq(T_+-2S)
\bigl(\epsilon_{Q_j}+Q_{j,\max}^{\rm bd}\epsilon_\phi\bigr).
$$

The exact sector-centre operation in the source is the real part of the full-sector integral divided by $e^{iT}-1$. Its norm is at most $1/\sqrt3<3/5$. Exact sector rotations have norm one. Therefore, with $E_j=\epsilon^{\rm outer}_j+\epsilon^{\rm inner}_j$,

$$
|\Delta\Gamma_j|\leq\frac85E_j.
$$

This compares centres normalized with the same exact $T$. It does not pay for the original binary `expm1`, binary period or finite cumsum.

## Supplied material jets

The report separately propagates the already paid ideal inner errors to the supplied first and second jets. It does not assert that supplied jets are automatically derivatives of a finite sampled position evaluator. With $\epsilon_\kappa=\lambda\epsilon_\beta$ and $\epsilon_{\kappa_j}=\lambda\epsilon_{\beta_j}$,

$$
|\Delta\Gamma_u|\leq\epsilon_\phi,\qquad
|\Delta\Gamma_{uu}|\leq\epsilon_\kappa+K_{\max}\epsilon_\phi.
$$

For a physical column,

$$
|\Delta\Gamma_{u,j}|
\leq\epsilon_{Q_j}+Q_{j,\max}\epsilon_\phi,
$$

$$
\begin{aligned}
|\Delta\Gamma_{uu,j}|
\leq{}&\epsilon_{\kappa_j}
+\epsilon_\kappa(Q_{j,\max}+\epsilon_{Q_j})
+K_{\max}\epsilon_{Q_j}\\
&+(K_{j,\max}+K_{\max}Q_{j,\max})\epsilon_\phi.
\end{aligned}
$$

The mixed product term is retained. These formulas follow directly by comparing $e^{i\phi}(i\kappa_j-\kappa Q_j)$ in the exact and ideal-inner cases.

## Actual exact-arithmetic scalar results

The displayed decimals are outward rational endpoints stored exactly in the complete report. The Frobenius column includes the geometric column and every physical column.

| Actual source | Geometric position error | Physical $q$ position column | Highest physical position column | Complete position Frobenius bound |
|---|---:|---:|---:|---:|
| $\lambda=.128$, $M=24$ | $8.592116348\cdot10^{-11}$ | $3.889064943\cdot10^{-8}$ | $2.093043405\cdot10^{-4}$ | $3.414557636\cdot10^{-4}$ |
| $\lambda=.256$, $M=32$ | $2.445443770\cdot10^{-8}$ | $2.771988703\cdot10^{-5}$ | $4.822516138\cdot10^{-2}$ | $9.621813618\cdot10^{-2}$ |

The geometric supplied first/second-jet bounds are respectively $1.197613126\cdot10^{-12}$ and $4.776862015\cdot10^{-12}$ for the first source, and $1.519022910\cdot10^{-9}$ and $7.365857721\cdot10^{-9}$ for the second. The full physical-jet arrays and their complete norms remain in scratch.

The higher physical-column estimates are wide. Their size is reported without selecting away those columns or applying an unverified solver scaling. Neither these numbers nor the small geometric-column estimates establish that the actual finite core satisfies a requested error tolerance. No M40 or $\lambda=1$ input, new accepted BVP, final physical-height field, or continuous closed-map certificate is inferred.
