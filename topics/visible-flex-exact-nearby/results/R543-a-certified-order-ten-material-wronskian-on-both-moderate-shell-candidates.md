# R543. A certified interior Wronskian at angular index ten on both moderate-shell candidates

Let $Z_L=(h_L,p_L)$ and $Z_R=(h_R,p_R)$ be the two material Cauchy traces specified below. Propagate $Z_L$ from the southern turning circle by the complete R518 central equation. At the northern turning circle pair this solution with $Z_R$ by
$$
\mathcal W(Z_L,Z_R)=\int(h_Lp_R-p_Lh_R)\,\frac{d\theta}{2\pi}.
$$
Use increasing physical $\tau$ for both momenta. On the final scalar of R497, uniformly for the R516 real locked constant in $|c|\le8.96\,10^{-11}$, one has
$$                            .609839<-\mathcal W<.614814. $$
On **each of the two physically locked R540 candidates**, and throughout their two certified parameter rectangles, the same material input and output test satisfy
$$                            .475668<-\mathcal W<.748985. $$
For the first assertion use the scalar at the chosen $c$. In transferring to R540 take $c=0$ in the original scalar and hold each physical trace fixed. The R540 scalar, warp, principal coefficients, and interior propagation are those of the chosen candidate.

The input and output are identified by the recorded cubics below. Their design used angular index ten. The estimate permits the evolution to generate arbitrary intermediate angular frequencies. This proves one nonzero matrix element. Other incident data, the conversion to the exact two polar boundary lines, and invertibility of a finite or full boundary block require their respective estimates.

## Reproducible endpoint data and radial coverage

The R497 state has SHA256 `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203`. Use the two exact simple turning times. In the finite trial generator take 1536 design angles, 268 retained warped cosine harmonics, the published six-subpanel physical clock and the design shift $-1.0058324694667465\,10^{-11}$. The two trial files have respective SHA256s

```text
461332b68a8f4a54e270d755a93f0ae21a27661353653348c5428dc9849ccc98
3f280ea1474ab1146ea7c5c1903acdc7a5abf0ab67be7d0899b84704bedc6f10
```

Read their binary64 coefficients as exact dyadics. Use cubic Hermite interpolation in the times stored with the coefficients and extend the adjoining cubics to the true endpoints. If $h,P$ are the two resulting polynomial rows, use $y=h$, $p=P/(J W^{3/2})$, $J=w^2$. Take the southern trace from the first file and the northern trace from the second. The same hashes appear in the separate complete wave-geometry certificate. [Design and endpoint formulas](../notes/2026-12-07-e68bc6c3-amplitude-material-dual-wronskian.md) · [Wave geometry](../notes/2026-12-07-e68bc6c3-amplitude-material-wave-geometry-receipt.json)

Each trial has 18,113 physical radial intervals. Intersect these with every break of the actual scalar and metric, both exact endpoint boxes, the energy switch and the two scalar bubble boundaries. This gives 18,695 closed subintervals per wave. In every subinterval the verifier bounds the three complete material numerators and their three rational integration weights. The angular degrees are at most $366,756,465$ in the warped angle. Squared numerators have exactly integrated means on the 2048-point grid. Holomorphic weight bounds on the wider strip price the complete remaining Fourier alias for each weighted integral. The radial Taylor boxes cover the intervals between nodes. The endpoint boxes use their directed one-sided metric germs. [Complete numerator and quadrature bounds](../notes/2026-12-07-e68bc6c3-amplitude-material-hamilton-numerators.md) · [Interval verifier](../notes/r508_physical_material_integral/verified_material_wave_panels.py) · [Radial coverage](../notes/r508_physical_material_integral/whole_material_wronskian.py)

## Signed estimate on the original field

For each wave let $s,r$ be the two material residuals in the signed R523 identity, $\kappa=-k$, and let
$$
 B^2=\|r/\sqrt A\|_2^2+\|\sqrt D\,s_\theta\|_2^2+.65\|s\|_2^2.
$$
Write $S,N$ for the southern and northern energy intervals. Direct summation gives upper bounds

| Integral | South-starting trial | North-starting trial |
|---|---:|---:|
| $\int B$ | $.000025336$ | $.000039401$ |
| $\int_S(1+\kappa^{-1/2})B$ | $.000052900$ | $.000082698$ |
| $\int_S(1+\sqrt\kappa)B$ | $.000031260$ | $.000049009$ |
| $\int_N(1+\sqrt\kappa)B$ | $.000007423$ | $.000011312$ |

A few intersections of nearly coincident dyadic boundaries have widths near $10^{-15}$. Large pointwise interval upper bounds on those particular cells are retained in these weighted sums. On an unresolved root cell of length $d$, use $\int\kappa^{-1/2}\le2\sqrt{d/\inf(\kappa/t)}$ with the actual inward distance $t$ and the certified simple-root quotient.

The directly enclosed signed trial value is $-\widetilde{\mathcal W}_N\in[.612259854640961,.612393205973183]$. The opposite-trial testing norm is $<87.088967$ including the tiny extrapolations at both endpoints. The signed integral of the first trial residual costs $<.002206451$. The southern and northern error energies in norm are $<.003080672,.169840572$. The complete two-error product costs $<.000214279$ by the R500 displacement estimate and the direct position-equation source. Adding the three terms in the signed Green identity proves the first assertion. [Signed identity](../notes/2026-12-07-e68bc6c3-amplitude-material-dual-wronskian.md) · [Integrated observations](../notes/2026-12-07-e68bc6c3-amplitude-order-ten-material-band-input.json)

## The changed physical propagation

Use the R540 energy transfer and measure the change in the two residuals with the original physical momentum held fixed. The coefficient increments in
$$
\Delta s=\Delta c_0 h_\theta-\Delta(A^{-1})p,\qquad
\Delta r=\partial_\theta\{\Delta c_0 p-\Delta(\kappa D)h_\theta\}+\Delta V h
$$
are bounded on the full southern part, the northern pulse union, and its complement. Integrate the angular divergence once in the signed first variation. For the strong product, keep the pulse bounds and the coefficients of $\kappa_b$ separate until after integration. The new energy constants are $G_S<58.237$, $G_N<141.472$. The old southern weights are unchanged. The northern square-root and reciprocal-square-root weights on the pulse change by a factor $<1.002$. [Coefficient and energy transfer](../notes/2026-12-07-e68bc6c3-amplitude-r540-arrow-transfer.md) · [Wave norm and perturbation prices](../notes/2026-12-07-e68bc6c3-amplitude-moderate-wave-test.md)

The trial sources on the changed medium give norm bounds $e_S<.097705$, $e_N<5.630340$. For the old portion of the right source on $N$, use $\|e_y\|\le27.45e_N+\int_N\|s_L\|$ and $\|e_p/\sqrt A\|\le e_N$ in the bilinear error term. Its cost is at most
$$ 3.89(1.000002)\int_N B_R\,\left\{28.691e_N+
   1.241\big[(1.000002)\int B_L+.780\,T_{\rm out}+.018\,T_{\rm pulse}\big]\right\}, $$
where $T_{\rm out},T_{\rm pulse}$ are the two added position-residual bounds of the south-starting wave. The whole observed $\int_N(1+\sqrt{\kappa_b})B_R$ also bounds $\int_N B_R$. This avoids a supremum price at the nearly coincident clock boundaries. For the added right sources, the instantaneous energy test uses $\sup\sqrt A<.945$ and $\int_{\rm pulse}\kappa^{-1/2}<.176$ on the pulse. Both estimates test the same left error so they can be added. The complete signed fee is $<.002402734$, and the two-source fee is $<.134188605$. The total $<.136591338$ gives the second asserted interval. [Instantaneous estimate](../notes/2026-12-07-e68bc6c3-amplitude-instantaneous-material-product.md) · [Final calculator](../notes/2026-12-07-e68bc6c3-amplitude-order-ten-material-band.mjs) · [Directed prices](../notes/2026-12-07-e68bc6c3-amplitude-order-ten-material-band-receipt.json)

The full-band run was 47743899240, job 146381192684, at checkout `ed75278d482607dc11fdbd5aeb82f75fd975fd7d`. All four partitions covered their full index intervals and exited successfully. The separate actual-wave geometry calculation used run 47745167645. The short input records both wave identities and the exact hand-off times. The small final calculator adds the endpoint extrapolation and uses the improved two-way northern test; its result above supersedes the first job's internal final rounding.

## Sharper transfer by angular integration of the opposite-trial error

For the same moderate-shell equations, the stronger interval
$$                           .601397<-\mathcal W<.623257 $$
holds. The original-field enclosure is unchanged. This refinement uses the same certified wave files, radial cover and geometric coefficients.

Let $e=(e_y,e_p)$ be the error of the south-starting trial on the new medium. In its paired test with the right trial, separate the old right residual and the changes $\Delta r_R,\Delta s_R$. Integrating the angular divergence in the latter against $e_y$ gives the bound at any interior time
$$
 \|(e_y)_\theta\|\,g_R + \|e_y\|\,v_R + \|e_p\|\,p_R^\circ,
$$
where
$$
 g_R=|\Delta c_0|_{\max}\|p_R\|+
     |\Delta(\kappa D)|_{\max}\|(h_R)_\theta\|,\qquad
 v_R=|\Delta V|_{\max}\|h_R\|,\qquad
 p_R^\circ=|\Delta c_0|_{\max}\|(h_R)_\theta\|
                 +|\Delta(A^{-1})|_{\max}\|p_R\|.
$$
The southern energy bounds the three error norms by $e_S\sup D^{-1/2}$, $e_S/\sqrt{.65}$ and $e_S\sqrt\kappa\sup\sqrt A$. The northern bounds are $e_N\sup D^{-1/2}/\sqrt\kappa$, $e_N/\sqrt{.65\kappa}$ and $e_N\sup\sqrt A$. The inverse-square-root weight is integrable at the northern turn. The formula therefore extends to the complete closed band by integration from the interior.

| Region | $g_R$ | $v_R$ | $p_R^\circ$ | $\sup D^{-1/2}$ |
|---|---:|---:|---:|---:|
| Complement | $.000000454083$ | $.000000675760$ | $.00000128349$ | $7.699$ |
| Pulse union | $.000138952$ | $.000719651$ | $.0000208256$ | $2.396$ |

Integrate these bounds using the hemispheric costs above. The unchanged right residual keeps its own integrated northern displacement test. The sum of both portions of the product costs $<.008460086$. Together with the signed cost $<.002402734$ this gives $<.010862819$ relative to the same trial endpoint. The implementation retains the previous strong test as a separate observable and takes the smaller certified price. [Refined receipt](../notes/2026-12-07-e68bc6c3-amplitude-order-ten-material-band-weak-test-receipt.json)

## Two distinct incident orders, with both directed cross entries

The two incoming southern traces and two northern test traces for material design orders $10,13$ define a real $2\times2$ matrix $M_{ij}=-\mathcal W(L_i,R_j)$. On the full rectangles for both R540 candidates,
$$
\begin{pmatrix}
 (.601397,.623257)&(.0009223,.014858)\\
 (-.010930,.026336)&(.2284848,.253770)
\end{pmatrix}
\ \ni\ M .
$$
Here membership in the displayed interval matrix is entrywise. In particular,
$$
 .1370188<\det M<.158326,\qquad
 \sigma_{\min}(M)>.203407,\qquad
 \sigma_{\min}\big((2\sqrt{ij}\,M_{ij})_{i,j=10,13}\big)>5.04584 .
$$
On the original locked-field rectangle the unnormalized determinant is $>.1429697$ and the last normalized singular value is $>5.35405$. For order thirteen alone its original interval is $(.2346954,.2475591)$. The off-diagonal entries are computed independently in their own orientations.

Use the same complete continuous calculation for the pair of order-thirteen material waveforms. Run 47747320000, job 146391997130, verifies both sides and prices the angle derivatives of those exact waves. For the two off-diagonal trial endpoints, the independent run 47748586574, job 146395958969, regenerated all four waveforms, checked their full hashes against the four full-band and geometry inputs during combination, and used only their two rows at the northern end for evaluation. Its intervals for the **trial** entries $(10,13)$ and $(13,10)$ are $(.00783086,.00794890)$ and $(.00768379,.00772188)$. The complete rational weight uses the same analytic tail and actual turning-time box as the diagonal test.

For entry $(i,j)$ use the left residual integrals and left trial geometry from $i$ and the right residual integrals, right geometry and weak testing bounds from $j$. The signed Green identity holds for arbitrary two trials, so the same two-test proof applies without symmetry or frequency diagonality. On each entry assemble both complete alternatives for the error, retaining the smaller bound. The original-field error for the $(13,13)$ case also benefits from its observed northern $(1+\kappa^{-1/2})B_R$ integral. Four-endpoint interval multiplication then encloses $M_{10,10}M_{13,13}-M_{10,13}M_{13,10}$. The determinant and the Euclidean and weighted Frobenius upper bounds use the exact binary interval endpoints on a 210-bit integer grid. In dimension two, dividing the absolute determinant lower bound by the Frobenius upper bound gives the stated minimum singular value lower bound. The normalization multiplies the determinant by $4\cdot10\cdot13$. All propagation between these prescribed traces remains unprojected. Inputs outside this two-dimensional boundary span and the positive-cap impedance corrections still require their own estimates.

[Order-thirteen integral and geometry certificate](../notes/2026-12-07-e68bc6c3-amplitude-order-thirteen-material-band-input.json) · [Independent cross traces](../notes/2026-12-07-e68bc6c3-amplitude-order-ten-thirteen-cross-traces.json) · [Two-order price](../notes/2026-12-07-e68bc6c3-amplitude-material-wave-pair.mjs) · [Final block receipt](../notes/2026-12-07-e68bc6c3-amplitude-material-wave-pair-receipt.json)
