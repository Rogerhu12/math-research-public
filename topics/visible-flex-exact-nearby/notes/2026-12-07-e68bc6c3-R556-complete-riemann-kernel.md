# The full Riemann function of the nonlinear four-mode meridian

Let \(G\) be the retarded kernel, with respect to ordinary optical \(ds\,dx\), for the complete R556 wave in its R561 coordinates. At every pair of interior material points, including the one-sided wavefront traces,
\[
 \sqrt{z(s,x)z(t,y)}\,|G(s,x;t,y)|<62,\qquad z=\sqrt{-k}.
\]
This estimate includes the zero, positive and negative intermediate angular modes. It estimates an optical point impulse and does not take a physical conormal trace at a root.

Use the three signed densities \(T_+,T_-,T_0\) in the [full impulse identity](2026-12-07-e68bc6c3-R540-complete-riemann-kernel.md). The column sum in \(L^1\), beyond \(|(\log z)'|/2\), is bounded by the maximum of zero and
\[
 (|g|+z|l|)/2+2.74e^{.015657}z,\qquad
 g/2+e^{.385036}[2z+3w^2|F|/(Wz)]/(2.74 B),
\]
where \(B=-C,\ g=-u+2p(z^2-w^2F/W)/(w^2B)\), \(p=v_\tau,\ l=2(v_\theta-Mp/B)/(w\sqrt W)\). Indeed the R561 true signed \(QJ\) costs .006055 and .256965 bound the corresponding exponential rates, including the common drift since \(\partial_\theta(Qc_\pm)=\partial_\theta(Qc_0)\). The two larger exponents displayed here allow the original closed angular boxes to be reused.

On the fixed trimmed material interval the old 2952-cell calculation covers the unperturbed reference, including the zero increments in each of its interval hulls. Its integrated columns total less than \(1.882200054+.765534753\). Compare the actual R556 fields at the same material time. The full angular field-difference bounds in the [directional calculation](2026-12-07-e68bc6c3-R556-real-directional-sparse-budget.md), including the shell when present, give \(|\Delta g|<.0011\). For the two pieces of the \(l\) difference use \(|l|<23,\ |\Delta l|<.00024\): insert \(|\Delta p|<6.23\,10^{-7},|\Delta v_\theta|<3.72\,10^{-8},|\Delta B|<1.3\,10^{-6},|\Delta M|<5.81\,10^{-6},|\Delta W|<3.43\,10^{-6},|\Delta\log w|<8\,10^{-10}\) into the displayed quotient, with \(B>.385,W>.627,w>.992\). The fixed-time radial change satisfies \(|\Delta k|<3.281\,10^{-6}\), since the amplitude change is below \(3\,10^{-8}\) and \(|x d''|\le3.25\,10^{-6}\). Thus \(\int|\Delta z|<3.281\,10^{-6}(5.156)\), using the true two half integrals of \(1/z\) from R556. The actual residual has \(|F|<.00061\) everywhere as in the R556 projected impulse enclosure. Charge its *entire* \(1/z\) term in the second column. The integrated changes of the first and second columns are below .001288 and .063306 respectively. Use their sum as an upper bound on the change of their positive maximum. The extra actual root portions have length below .000102 on each side. There \(z<.05,\ |g|<13.2\) by the aligned root metric and scalar bounds. Their regular contribution is below .001521; their integrable residual term has already been charged. In total the regular exponent is below 2.715.

It remains to bound the singular variation for every subinterval. In inward orientation let \(V_e=\int[-(\log z)']_+\). The original physical [critical-impulse receipt](2026-12-07-e68bc6c3-R547-critical-l2-propagation-receipt.json) integrates the negative part of \((\log(-k))'\) and gives 1.867241 and .695801. Its monotone-cell logarithmic differences use the unperturbed actual metric. Both true current roots are monotone throughout their shifted germ neighborhoods. On the remainder the [actual log-curvature comparison](2026-12-07-e68bc6c3-R556-critical-log-curvature-receipt.json) costs at most .000080 and .004401. Thus \(V_S<.933661,\ V_N<.3501011\), with the factor \(1/2\) for \(z=\sqrt{-k}\). The two switch cuts in these estimates are the same material latitude. On a same-side interval,
\[
 \sqrt{z(t)z(s)}\exp\left({1\over2}\int_t^s|(\log z)'|\right)
 \le z_{\max}e^{V_e}.
\]
Across the switch it is at most \(z_{\rm switch}e^{V_S+V_N}\) by applying the identity separately in the two inward coordinates. The actual .92 curvature bound gives \(z_{\max}<.96\), and the current switch receipt gives \(z_{\rm switch}<.396\). Their maximum is below 2.442052.

The initial momentum impulse for \(Y=\sqrt{z/(wW)}\,y\) gives total three-density mass 2. The physical displacement on a material slice is bounded by half its total variation on the cover. The amplitude ratio on the same slice is below \(\sqrt{7.04/.627}\); the material \(z,w\) are constant on that slice. The characteristic cone has width smaller than the period, so only one lift contributes. Combining these facts as in the full impulse identity gives the kernel bound \(\tfrac12(2.442052)\sqrt{7.04/.627}\exp(2.715)<62\). It may be used between arbitrary angular multipliers in the full retarded identity. A frequency cutoff additionally needs estimates for those multipliers.

[Current complete energy arrows](2026-12-07-e68bc6c3-R556-complete-arrow.md) · [Actual physical impulse data](2026-12-07-e68bc6c3-R556-critical-momentum.md) · [Calculator](2026-12-07-e68bc6c3-R556-complete-riemann-kernel.mjs)
