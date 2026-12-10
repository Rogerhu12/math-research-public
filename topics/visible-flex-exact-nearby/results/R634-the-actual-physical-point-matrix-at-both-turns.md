# A quantitative physical shooting inverse at the true meridian points

**R634, proved at the original R607 lock.** In the notation of [R611](R611-material-weyl-reads-at-the-two-physical-turning-circles.md), with the complete continuous meridional $J$ of [R608](R608-the-complete-355-mode-meridional-inverse-at-the-explicit-cauchy-matched-rotation-lock.md), use the actual $T(y,z)=(y_S,z)$ and $B(f,g)=((\operatorname{tr}_N)^*f,g)$, including the continuous loads on the two root cells. Then
$$
 C=TJ^{-1}B,\qquad \sigma_{\min}(C)>.00015464,\qquad
 \|C^{-1}\|<6467.
$$
All 355 physical cosines use their orthonormal normalization. The metric coordinate is $16\delta\eta$; the other one is $\delta\kappa$. Both gauges, including the centering difference, remain. This includes both natural cap maps. The independent phase border and the interaction with omitted angular orders are not part of this 357-square assertion.

## The exact cost of admitting both continuous point loads

Apply the [interior seven-shape calculation](R634-the-interior-P6-read-of-the-complete-material-inverse.md) with the same passive inputs $b,d$, still before any choice of a graph between them. Write $Z$ for the zero-end derivative-orthogonal complement on a cell $[l,r]$, $h=r-l$. Its squared evaluation norm for the derivative energy at $l+hx$, $0\le x\le1$, is $hP(x)$, where
$$
 P=x(1-x)-\sum_{i=1}^5\frac{(L_{i+1}-L_{i-1})^2}{4(2i+1)},\qquad L_i=P_i(2x-1).
$$
Indeed evaluate by integrating the derivative against the indicator of $[0,x]$ with its first six Legendre moments removed. This is the [continuous derivative trace](../notes/2026-12-09-e68bc6c3-R623-the-two-physical-turning-trace-norms.md) without using any center uncertainty. Uniformly $P<.0281$. The following finite rational check includes every interval endpoint. In it $c$ is the coefficient vector of $41580P$ in ascending powers, obtained using $[x^j]L_i=(-1)^{i-j}\binom ij\binom{i+j}j$. The tested values are all degree-12 Bernstein coefficients on the 128 equal closed subintervals.

```python
from math import comb as b
from fractions import Fraction as F
c=[0,41580,-1496880,26195400,-245945700,1379624400,-4934049120,
   11651713920,-18389170800,19192496400,-12713500800,4840909920,-806818320]
for r in range(128):
    a=[sum(F(c[k]*b(k,j)*r**(k-j),41580*128**k) for k in range(j,13))
       for j in range(13)]
    for i in range(13):
        assert sum(F(b(i,j),b(12,j))*a[j] for j in range(i+1)) < F(281,10000)
```

Both measured widths are below .00087444 (run 48585249448, side logs and [root reader](../notes/r508_physical_material_integral/r634_interior_meridian_pair.py)). Therefore $hP<.0000246$. In either signed sector the additional field load $l_*$ is a sum of a southern and a northern point functional with coefficients of modulus $1/2$ by the split in the preceding calculation. They are supported in **different** cells. Orthogonality in the derivative energy and angular Parseval give
$$
 \|l_*\|_{Z'}^2\le (.0000246/4)(|b|^2+|d|^2).
$$
The gauge loads on $Z$ vanish because the corresponding measurements are nodal. Direct scalar readings are unchanged.

## Joint allocation in the original radial elimination

Use the [two signed squares](../notes/2026-12-08-e68bc6c3-R581-omitted-radial-schur-form.md) and [continuous dilation](../notes/2026-12-08-e68bc6c3-R581-continuous-material-dilation.md) with the matched R606–608 inputs. Only **one** complementary square has the unfavorable sign for the lower form; the other is nonnegative and may be dropped even with these loads. The radial derivative coercivity used is $.0998$. The field-to-complement term in that square already has multiplier $9/8$ in the [signed majorant](../notes/2026-12-08-e68bc6c3-R581-two-critical-radial-schur-tests.md). Indeed
$\|v+w\|^2\le(9/8)\|v\|^2+9\|w\|^2$.
Here $v$ is the field coupling in the inverse complementary energy, and $w$ includes the **sum** of both parameter loads and the passive load $l_*$. Pool these three terms before applying Cauchy.

Here are the actual budgets so the numerical factors can be checked in the same coordinates as the comparison. In [physical_budgets](../notes/r508_physical_material_integral/material_terminal_matched_source_merge.py), after changing the two independent normalization allowances, the two direct squared prices on either face are bounded by $.002063,1.464\,10^{-7}$ (add $(1.6\,10^{-7})^2(1/\mu_{\rm new}-1/\mu_{\rm old})$ in the first position). Retain the full factor 8 on the direct prices: this includes both sectors and both parameter columns, in the numerical parameter coordinates. Take the complementary squared derivative-dual prices from that same calculation,
$$
 \rho_1<.000048152,\qquad \rho_2<2.354\,10^{-11}.
$$
These are on the original physical columns. A bound $2\rho_i$ suffices in a single sector: even before the division by $\sqrt2$ in the transformed load, the physical increment is $\sqrt2$ times the numerical coordinate. The stored passive-free physical debits are twice $.025,.000002$. Leave $.0334,.0000027$ out of those debits for the two complementary columns; indeed
$$
 8(.002063)+.0334+2\,10^{-8}<.05,\quad
 8(1.464\,10^{-7})+.0000027+2\,10^{-8}<.000004 .
$$
This reassigns the earlier parameter/source Young split, not the underlying field loss. In particular it does not multiply an already split parameter charge a second time. The two remaining physical debits and all arithmetic prices are unchanged.

Use weighted Cauchy with weights $.0334,.0000027,.00076$ on the numerical parameter coordinates and the joint passive input. The required coefficient is bounded by
$$
 \frac{9}{.0998}\left[
 \frac{2(.000048152)}{.0334}+
 \frac{2(2.354\,10^{-11})}{.0000027}+
 \frac{.0000246}{4(.00076)}
 \right]<.99135<1.
$$
Thus it suffices to debit **only $.00076 I$ more on the passive square**. This proof keeps the R608 ordinary perturbation on the original active variables and includes every continuous complement before making the ordered Schur comparison. In particular the complementary point loads have not been multiplied by the norm of the original full inverse.

## Recovery

The active comparison and count are unchanged. The fixed 357-dimensional positive space of the preceding proof therefore bounds the true passive Schur from below there by $(.00083732-.00076)I$. The exact Schur is now $\frac12\bigl(\begin{smallmatrix}0&C\\ C^*&0\end{smallmatrix}\bigr)$, with actual point evaluation throughout. Its 357 positive eigenvalues are half the singular values, proving the assertion. In the true projected meridian shooting representation this bounds the full map from southern data and two parameters to the northern reaction and two gauges. It is not a bound for the full nonprojected angular shooting operator or its three-control version.
