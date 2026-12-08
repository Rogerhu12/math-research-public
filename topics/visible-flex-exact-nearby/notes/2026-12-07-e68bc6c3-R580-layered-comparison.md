# A weighted comparison for the full P24 matching compression

At the [R580 physical meridian](../results/R580-the-prescribed-physical-rotation-at-a-twenty-five-mode-meridional-zero.md) the complete two-ended compression has inverse norm **below 4.999977**, leaving **37,190 absolute angular frequencies** in its finite Schur problem. This counts zero once and retains both signs. The operator uses the actual characteristic coordinates, northern adjoint, type-fixed derivative and halfweights of [R584](../results/R584-an-effective-mixed-frequency-inverse-at-the-twenty-five-mode-rotation-root.md). The open finite problem includes the return through the eliminated space.

| Ordinary group | Sub-band starts | Thresholds |
|---|---|---|
| 1 | 18432, 32768 | 2648, 2509 |
| 2 | 49152, 65536 | 1835, 1806 |
| 3 | 131072, 262144 | 1160, 1142 |
| 4 | 524288, 1048576 | 1253, 1240 |
| 5 | 2097152, 8388608 | 238, 238 |
| 6 | 67108864, 536870912 | 95, 79 |

The exceptional projection starts at \(H=2^{42}\). The ordinary diagonal lower bound in a sub-band starting at \(a\) with threshold \(T\) is \(d=\lfloor6.28318T(1-(3.14160T/a)^2/6)\rfloor\) by the [true sine estimate](2026-12-07-e68bc6c3-R580-six-matching-bands.md). With \(w=d^{-1/2}\) on each sub-band, write
\[
 W_i=\sum_{a\in i}(w_a-w_{\rm prev})P_{i,\ge a}.
\]
Start each coarse group at previous weight zero. The differences are nonnegative. The true diagonal weight \(|D|^{-1/2}=XW_i\) on each group has a diagonal contraction \(X\); the polar factor of \(D\) is diagonal unitary. Thus the weights above bound both sides of every rectangle. Finite sequences give the graph estimate by density.

**Repeated propagation and caps.** The five-term ordered Green bound uses [separate interpolated density estimates](2026-12-07-e68bc6c3-R580-reflected-feet.md) with prefactors \(1.705\,10^{11}\) and \(8.522\,10^{18}\). A floating calculation selects two integer offsets and the checker bounds all five terms at those integers with directed arithmetic. It also uses the earlier five-insertion option when the lower cutoff reaches 262144. All intermediate angular orders remain in the retarded Green kernel. The R585–R587 whole and mixed caps apply to the two outer projections, using a lower certified cutoff where needed. The two-cap products and the fractional normalization sum over all six full coarse groups and the exceptional group. In the separation test the lower side ends at the **upper end of its whole coarse group**; increasing the lower cutoff inside that group does not replace its upper bound. Denote the resulting oriented remainder by \(C_{ab}\), excluding the explicitly retained first residual.

**The first variation.** Form four disjoint unions of whole ordinary groups starting at \(18432,2^{19},2^{21},2^{26}\). On the square of a union starting at \(J\), the first residual \(F\) has the smaller of 1920 and the [signed first-wave price](2026-12-07-e68bc6c3-R580-material-variation-prices.md) with its same-foot Fourier-sum allowance. This allowance is 30 while \(2J\le10^6\) and \(10^{-9}\) above. The absolute real form of this one square is bounded by
\[
 \|P_{\ge J}FP_{\ge J}\|\sum_{i\ {\rm in\ union}}w_{i,\max}^2\|x_i\|^2.
\]
The polar unitary on the left and both exterior contractions preserve the bound. Between distinct unions keep every oriented rectangle. For a higher start \(A\ge 2^{21}\), split the opposite side at \(A/4\). Below that split the complete and first waves have their remote estimates since \((.00155-.0052/4)A>500\); the directional subtractions there cost at most 30. Above the split use the signed price at \(A/4\), or the smaller directly available whole-rectangle estimate. On the ordinary space the entire mean-zero directional head is also one operator, contributing at most \(6.517w_{i,\max}^2\) on each diagonal of the form comparison. The exceptional square and mixed first prices remain .136356 and .279943. For the million-mode head meeting the exceptional space, the ordinary diagonal exceeds \(d_*=4[(H-10^6).09615/10^6-79-2]\). Use the true weight for this term, charging \(6.517/\sqrt{d_*}\) in each oriented coarse coupling. Its exceptional square vanishes.

**Inverse bound.** For the ordinary block let \(M\) be the identity minus the symmetric real-form majorant on component norms. Each nested rectangle contributes \(\Delta w_a\,\Delta w_b(C_{ab}+C_{ba})/2\) and the remaining first terms use the preceding square or rectangle estimates. All six directed Gaussian pivots exceed .41466. The symmetric \(M\) is positive definite, its off-diagonals are nonpositive and its inverse is entrywise nonnegative. The same real coercivity bound applies to the normalized ordinary operator \(L\) and its adjoint, giving invertibility. For vectors \(g^\#,f^\#\) of the component norms,
\[
 |\langle L^{-1}g,f\rangle|\le
 \sqrt{[(g^\#)^TM^{-1}g^\#][(f^\#)^TM^{-1}f^\#]} .
\]
Indeed if \(y=L^{-1}g\), its component energy \((y^\#)^TMy^\#\) is at most \(\Re\langle y,g\rangle\). Apply Cauchy–Schwarz first against \(g^\#\), then against \(f^\#\), in the finite positive form.

With \(l,r\) the two oriented exceptional coupling vectors, the complete feedback costs \(\sqrt{(l^TM^{-1}l)(r^TM^{-1}r)}\). The exceptional margin after that cost exceeds **.23456282**. Put \(p_i=w_{i,\max}\) and \(o=p^TM^{-1}p\). Reconstruction costs at most \(o+(1+\sqrt{o\,l^TM^{-1}l})(1+\sqrt{o\,r^TM^{-1}r})/\text{margin}\). On \(b\in(.69235791178,.70735567359)\) the exact integer sieve, split at all the listed cutoffs and all intervening dyads, counts 18,758 possible exceptional magnitudes between 18,432 and \(H\). The [directed checker](2026-12-07-e68bc6c3-R580-six-matching-bands.mjs) runs with <code>--layers</code> and calls the [form and reconstruction calculation](2026-12-07-e68bc6c3-R580-layered-comparison.mjs). Its output gives margin .23456282783617613 and inverse upper bound 4.999976812213794. The finite inverse and the nonlinear image radius on this same physical solution remain open.
