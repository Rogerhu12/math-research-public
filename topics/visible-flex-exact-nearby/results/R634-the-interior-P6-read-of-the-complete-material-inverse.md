# The true-root P6 entry of the complete continuous material inverse

**Proved at R607 (R634).** In [R611](R611-material-weyl-reads-at-the-two-physical-turning-circles.md) keep the actual [continuous $J$](R608-the-complete-355-mode-meridional-inverse-at-the-explicit-cauchy-matched-rotation-lock.md), its two full polar caps, both gauge and parameter slots, and the original 355 orthonormal material cosines. Write $\Pi$ for the local meridional interpolant matching both endpoints with derivative the $L^2$ projection onto polynomials of degree at most five. It acts separately in each of the original cells and each angular order. Change only the field traces in $T,B^*$ to $\operatorname{tr}_{S,N}\Pi$ at the **true** two crossings. With these new maps write $C_6=T_6J^{-1}B_6$. Then
$$
 \sigma_{\min}(C_6)>.00167464,\qquad \|C_6^{-1}\|<597.144 .
$$
This is an entry of the continuous inverse with specified continuous load and observation functionals. The intervening solution need not be a polynomial. The difference to the actual point load on the derivative-orthogonal complement is treated separately.

## Two cell replacements

Use [all 714 independent directions](R634-releasing-the-graph-on-both-physical-node-loads.md), changing precisely elements 1216 and 3159. In the centered variable $x$ on $[-1,1]$ the five interior functions are $(P_j-P_{j-2})/(2j-1)$ for $2\le j\le 6$, with $P_j$ the Legendre polynomials. The other two are $(1\mp x)/2$. These are exactly the seven coefficients for point evaluation on $\Pi$. The nonmean input normalization against a plain cosine is $1/\sqrt2$. Each new load is installed before the five interior pivots; the two original flanks and every other original element are retained.

Use the same enclosure for the two real roots as in [the pressure loads](../notes/2026-12-09-e68bc6c3-R623-ordered-material-inverse-on-the-two-turning-pressures.md), and its midpoint for each evaluation. Widths of the cells exceed .00043684 and .00087443; diameters of the root enclosures are below $2.10\,10^{-13}$ and $3.361\,10^{-12}$. On a cell of length $h$, the operator from $L^2$ to the point value of a degree-five projected derivative costs at most $6/\sqrt h$, by the six Legendre squares and $|P_j|\le1$. Thus the full trace changes by less than $3.42\,10^{-10}$ times the cell derivative norm, including on the north. The dyadic representatives in the code have errors below $2^{-52}$ per weak coefficient, including the half-split. Both endpoint coordinates have trace norm below 1.041; each bubble coefficient has norm at most $\sqrt{(2j-1)h/4}$ against the derivative. Include $\sqrt2$ for unnormalized input and add the seven charges within each order before taking the orthogonal angular sum.

For the dilation $H$ of R611 let $x=(r+s)/\sqrt2,\ y=(r-s)/\sqrt2$ be the two field components and multiply each corresponding pair of scalar variables by $\sqrt2$ from the numerical coordinates. Couple the passive data $(b,d)$ to the domain and range by $(-T_6^* b,B_6 d)/\sqrt2$. This gives the southern field load with coefficients $-1/2,-1/2$ on $(r,s)$ and northern $1/2,-1/2$, plus the two direct southern minus and northern plus scalar reads with no half. These are the code signs: the second form is subtracted and the corresponding passive sign is reversed.

The joint coupling error in the $r,s$ fields is less than $4\,10^{-10}$ in material norm units. Young's inequality charges at most $4.79154174\,10^{-10}$ to a field square and $10^{-9}$ to the passive square. Here the ordinary meridional norm can be applied on the projected part: on the two affected cells
$\|(\Pi f)'\|_2\le\|f'\|_2$ and the trace estimates above use just the derivative and true nodal values. The diagonal reserve is the original ordered field reserve, used once. In particular the $P_5$-orthogonal zero-end remainder has **exactly zero load**, so this step makes no implicit point-evaluation estimate there.

## Signed elimination and comparison

The lower and upper scalar counts are 50588 and 50585, the two field charges $<1.024\,10^{-12},6.066\,10^{-12}$. After the reserve and R608 movement the comparison still has positive room:
$$
 .49\{\min(1.3\,10^{-9}-3\,10^{-10}-1.024\,10^{-12},
 1.003\,10^{-7}-9\,10^{-8}-6.066\,10^{-12})
 -3\,10^{-11}-4.79154174\,10^{-10}\}
 -2.253431\,10^{-10}-4\,10^{-15}>0 .
$$
The physical block has one negative pivot and both witness diagonals and the determinant are positive even after subtracting $eI$ as in [the pre-elimination comparison](R634-before-eliminating-the-whole-witness-ball.md). Thus the active lower count remains $8773825+50588-50585+1-2=8773827$; all passive row arithmetic charges are separately subtracted.

For clarity, the ordered elimination bounds the **passive Schur form**, not an entrywise comparison of the two inverse matrices. After eliminating the two true complementary radial blocks as in R606, the lower assembled dilation with its witness correction is below the exact reduced form including the passive couplings. Along the ordered interpolation the active block stays nonsingular by the R606–608 fixed negative count. Equivalently its endpoint counts agree, since removing the positive and negative complementary blocks contributes the same relative index as in that calculation. For fixed passive input the derivative of the Schur value is the form derivative on the active stationary extension: all terms differentiating that extension vanish by stationarity. Thus the lower Schur bound survives all active eliminations even for this indefinite dilation. This is the same ordered inverse argument as R611 with the direct scalar and pressure couplings kept together.

The 714-dimensional lower and upper *numerical comparison* forms after varying the two-witness block are priced by the same integer verifier as for the independent node loads. For $W-eI$ the 358th eigenvalue in ascending order exceeds or equals
$$
 \frac{15083892876701-1178038}{2^{54}} > .00083732419 ;
$$
for $W+eI$ the 357th is at most $(-15791212262717+1148535)/2^{54}<-.00087658830$. Only the **first** of these bounds passes upward to the physical Schur form. After the extra $10^{-9}$ it still gives 357 eigenvalues above $.00083732$. The actual passive Schur form is exactly
$$
 \frac12\begin{pmatrix}0&C_6\\C_6^*&0\end{pmatrix}
$$
by the preceding signs and $H^{-1}$. Its positive eigenvalues are half the nonzero singular values. This proves the claim without imposing an a priori pairing between the two ends.

[Run 48585249448](https://github.com/Rogerhu12/math-research-public/actions/runs/48585249448), [workflow](../../../.github/workflows/exact-nearby-e68-r634-interior-meridian-pair.yml) with [two cell replacements](../notes/r508_physical_material_integral/r634_interior_meridian_pair.py), side −1, side +1, join. Original material input 16222497343 ZIP SHA-256 3e2adb1fb6dc9ab217b124b7f764e81cc9553de374a592db2ed7d3529b620183, other pieces as for the independent nodes. Output ZIPs 16422284428, 16422628889 and 16425025256 respectively: d001cfa556cc7095b0d9e931923037dc486d7a4966139811b2c18aca7ae44f7b, 5ace65c7a5e79b5790f91385546b0ba9e8469b11574ffa35f2e2199803a2b52d and 8427d37bdbf7454247a4778cdb035d919b3db028e31888b85f4aef0322728132.
