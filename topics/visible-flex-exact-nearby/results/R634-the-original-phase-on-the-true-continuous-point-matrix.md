# Pricing the original phase row and pulse on the true continuous point matrix

**R634, proved at R607.** Adjoin to the [two full launch maps](R634-two-physical-launches-and-the-free-reaction.md) the original compact pulse $g$ and rotation row $(\ell,d)$ of [R618](R618-the-complete-original-control-meridional-phase-system-at-the-explicit-rotation-lock.md). Adjoin identity reads for the added parameter and observation. For the resulting 358-square point response $C_5$,
$$
 \|C_5^{-1}\|<190510,\qquad \sigma_{\min}(C_5)>5.249\,10^{-6}.
$$
The fields between the two cuts have **all radial modes** on the 355 material cosines, with both cap maps, $16\delta\eta,\delta\kappa,\delta\xi$, both gauges and the phase in cycles. The estimate concerns the material restriction before shooting.

## Source estimate with a free opposite reaction

Use $H,V,L,i,j,X_S,Y_N,G_0$ from the launch theorem. Take $r$ in the first active factor and $s$ in the second, with zero scalar components for now. Write $\Gamma_f$ for an upper bound on
$$
 N_f^2+306Z_f^2/.0998 ,
$$
where $N_f$ bounds the retained dual norm with the [R618 common weights](../notes/2026-12-08-e68bc6c3-R618-common-weights-and-polar-source.md) at $\mu=4.79154174\,10^{-10}$ and $Z_f$ bounds the complementary derivative-dual norm, using the same decomposition as in R618. Put $m=.00003722$. We show
$$
 \|X_S^*r\|\le\sqrt{\Gamma_r/(2m)},\qquad
 \|Y_N^*s\|\le\sqrt{\Gamma_s/(2m)},\qquad
 |r^*G_0s|\le\sqrt{\Gamma_r\Gamma_s}.
 \tag{1}
$$

Use the ordered comparison again, with zero encoded center for the two additional loads. In each scalar field reserve the common $W_d/34+\mu I$ as in the [R608 source proof](../notes/2026-12-08-e68bc6c3-R608-actual-source-resolvent.md). The remaining internal shift after the $5\,10^{-12}$ active price of the launch proof is positive:
$$
 .49(1.3\,10^{-9}-3\,10^{-10}-1.024\,10^{-12}-3\,10^{-11}
          -5\,10^{-12}-\mu)-2.253431\,10^{-10}-4\,10^{-15}>10^{-11}.
$$
The two rotated loads $(ar\pm bs)/\sqrt2$ cost together at most $a^2 N_r^2+b^2 N_s^2$ by the parallelogram identity in that dual metric. Keep $17/16$ times the original parameter prices on retained fields; the multiplier 8 of the [continuous point calculation](R634-the-actual-physical-point-matrix-at-both-turns.md) may thus be replaced by 8.5. Indeed
$$
 8.5(.002063)+.0324+2\,10^{-8}<.05,\qquad
 8.5(1.464\,10^{-7})+.0000027+2\,10^{-8}<.000004.
$$

In the adverse zero-end square use $.0324,.0000027,.0008$ for the two parameters and joint passive coordinate. The extra rotated source has squared norm at most $a^2Z_r^2+b^2Z_s^2$. Thus the weighted Cauchy coefficient, with **all four** loads in the same square, is at most
$$
 \frac9{.0998}\left(\frac{2(.000048152)}{.0324}
 +\frac{2(2.354\,10^{-11})}{.0000027}+\frac{.0000246}{4(.0008)}\right)
 +\frac9{306}<.99230 .
$$
The point error still costs $10^{-7}$ on the passive square. All these estimates are homogeneous, including when one of the loads is zero. The unused positive gap on the fixed 357-plane is greater than $.00083732419-.0008-10^{-7}>m$.

For clarity, let $z=i(ar,bs)+jh$ and adjoin a single passive variable with coupling $z$ and diagonal
$u=a^2\Gamma_r+b^2\Gamma_s+\|h\|^2/m$.
Eliminate $H$. By the ordered comparison on active variables the reduced form on the fixed plane times the new line is nonnegative: the source prices just proved cancel the active errors, and
$m\|v\|^2+2t\langle v,h\rangle+t^2\|h\|^2/m\ge0$
covers the remaining cross term. This comparison uses no assumption on $h$ outside the plane. Its old 714-square block has exactly 357 negative directions, so after eliminating that block the last scalar cannot be negative. In other words
$$
 z^*L^{-1}z\le u.
$$
Set $b=0$ and use only the first passive factor for $h$. The left side is $-2\sqrt2\,a\,r^* X_S h_S$ since both diagonal actions vanish. Optimize the two amplitudes to obtain the first estimate. Using only the second factor gives the second estimate with a plus sign. With $h=0$ the cross term is $2ab\,r^*G_0 s$, proving the third.

## Adding the phase and its own control

Use the [original calibrated trials](../notes/2026-12-08-e68bc6c3-R618-resolved-real-phase-and-locked-response.md) in the [larger gap notation](../notes/2026-12-09-e68bc6c3-R633-a-larger-gap-for-the-original-complete-meridian-operator.md):
$$
 g=Jp+s+s_c,\qquad \ell^*=J^* q+r+r_c.
$$
Here $s_c,r_c$ denote the remaining pure scalar loads, and
$$
 \|p\|<.00001236317,\ \|q\|<22.30641,\quad
 \sqrt{\Gamma_s}<3.479143\,10^{-6},\quad \sqrt{\Gamma_r}<345.951078,
 \quad \|s_c\|<3.074358\,10^{-18},\ \|r_c\|<1.012397\,10^{-7}.
$$

With $u=TJ^{-1}g,\ v^*=\ell J^{-1}B,\ S=d-\ell J^{-1}g\ne0$, invert the [actual rank-one update](../notes/2026-12-10-e68bc6c3-R634-the-actual-material-trace-correction-in-the-finite-weak-row.md) to get
$$
 C_5^{-1}=
 \begin{pmatrix}C^{-1}&C^{-1}u\\v^* C^{-1}&S+v^* C^{-1}u\end{pmatrix}
 =
 \begin{pmatrix}C^{-1}&Y_N^*g\\\ell X_S&d-\ell G_0g\end{pmatrix}.
$$
The [R611 trace price](R611-material-weyl-reads-at-the-two-physical-turning-circles.md) is 1.041. Thus (1) gives
$$
 \|Y_N^*g\|\le6467(1.041)\|p\|+\sqrt{\Gamma_s/(2m)}
 +5195000\|s_c\|<.08364.
$$
The same expression with $q,r,r_c$ bounds $\|\ell X_S\|<190268$. By R618, $|S|<.00982$, and $\|J^{-1}g\|<.034803794$ by the larger gap. Thus the bottom right entry has magnitude below $.00982+190268(1.041)(.034803794)<6894$. The scalar Frobenius bound of the four prices gives the stated result. Neither mixed arm nor the high response of the full angular shooting equation is omitted from the remaining problem.
