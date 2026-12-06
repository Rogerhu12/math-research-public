# Narrow complete physical means at both genuine turning circles

On the exact final field of state SHA256 27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203 and time SHA256 86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8, the two actual turning-circle means satisfy
\[
 \boxed{1.0070042426722345<q_S<1.0070042426723733,}
\]
\[
 \boxed{.9195273961498135<q_N<.9195273961499470.}
\]
These refer to the same physical quantity used in R498,
\[
 q_0=\frac1{2\pi}\int_0^{2\pi}
       \frac{w(-B_{\theta\theta})}{\sqrt W}\,d\theta,\qquad
 W=2v-\frac{v_\tau^2+v_\theta^2}{w^2},
 \qquad -B_{\theta\theta}=1-\frac{v_{\theta\theta}+uv_\tau}{w^2}.
                                                               \tag{1}
\]
The integrand is threefold. Its mean over a full period of \(\phi=3\theta\) equals (1). The numerical calculation is on this **physical** \(\phi\) circle, before the separate curvature-angle change. No unweighted rational-angle average is substituted.

The [completed receipt](2026-12-07-e68bc6c3-R498-narrow-physical-turning-means-receipt.json) belongs to run 47693083627, source head 3606848340b4e073556e3f86de60afd514e1703d. It checks the raw cache SHA256 089fa830ef42879b586536363984511fa62add8085d2d076d5bc77e562953cfb and both mathematical input hashes. The 207.432-second computation is a new narrower mean price. It does not rerun the previous successful residual, Green or cap spectral certificates.

## The actual root radii

Use the genuine Q160 turning roots and their exact \(u\) intervals from the [root receipt](2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json). Each root is put inside a verified dyadic window of width below \(9\times10^{-15}\). Insert those windows into the physical time partition, and evaluate the unchanged balanced C4 scalar with the same exact bidirectional Bernstein representation.

The metric calculation uses the directed primitive of \(u=(\log w)_\tau\), starting at the exact cut value \(\log w=-4\), with primitive tolerance \(10^{-18}\). This is the same mathematical metric used by R506. It avoids the earlier broader enclosure furnished by the older radius oracle. On each root-containing cell, the accumulated center logarithm plus
\[
 \pm h\big(\sup_{\rm cell}|u|+\hbox{flat remainder}\big)
\]
encloses the logarithm at the actual root. Exponentiate with Q160 directed arithmetic. The result is

| Quantity | South | North |
|---|---:|---:|
| \(w\), lower | 1.0019709582258167 | 1.5927925183504474 |
| \(w\), upper | 1.0019709582258176 | 1.5927925183504532 |
| \(u\), lower | .04466829380807395 | .3895506599545688 |
| \(u\), upper | .04466829380807397 | .3895506599545689 |

The receipt's field named physicalW denotes this radius \(w\), not the support quantity \(W\) in (1). The primitive covers 11908 pieces; its total final logarithmic interval width is below \(3.132\times10^{-18}\).

## Complete physical angular integration

At the selected true root, take the interval hull of each Bernstein coefficient of \(v\) and \(p=v_\tau\), retaining every rational angular mode. Differentiate those coefficients with the exact physical angular operator
\[
 \partial_\theta=
 \frac{3(1+a^2+2a\cos y)}{1-a^2}\,\partial_y,\qquad a=.43,
\]
so the same coefficient representation gives \(v_\theta\) and \(v_{\theta\theta}\). All coefficient intervals and all operations in this observation are Q160; no new binary64 trigonometric approximation is used.

The 4096 physical roots of unity are enclosed algebraically by repeated half-angle square roots and exact complex multiplication. For each physical root \(\zeta=e^{i\phi}\), the exact Möbius transform
\[
 e^{iy}=\frac{\zeta-a}{1-a\zeta}
\]
provides the rational angular powers. Evaluate (1) using those powers, the actual \(u\) interval, and the narrow true radius interval above, then average the 4096 interval samples.

To certify the unsampled mean, use the already proved whole-field strip \(|\Im\phi|\le.017\), which maps into \(|\Im y|\le.045\), and the existing \(\Re W>.56890833\). For the complete rational coefficients of the root circle define
\[
 B_*=
 1+w^{-2}\left(
   \sum_j |(v_{\theta\theta})_j|e^{.045j}
   +|u|\sum_j |p_j|e^{.045j}\right),\qquad
 M=\frac{wB_*}{\sqrt{.56890833}}.
\]
Directed bounds give \(M<3.949908430208\) south and \(M<3.577524884654\) north. The full analytic trapezoidal alias error, including every missing frequency, is bounded by
\[
 \frac{2M e^{-.017\cdot4096}}{1-e^{-.017\cdot4096}}.
\]
It is less than \(4.538\times10^{-30}\) south and \(4.110\times10^{-30}\) north. The displayed final widths therefore arise from actual field/radius enclosures, rather than an extrapolation from sampled Fourier decay.

The [source](2026-12-07-e68bc6c3-R498-narrow-physical-turning-means.mjs) and [cache-bound driver](2026-12-07-e68bc6c3-R498-narrow-physical-turning-means-run.mjs) specify the entire calculation. The new physical-mean interface was independently checked on the exact constant field \(v=2,p=0,w=1\), for which (1) is exactly \(1/2\); its internal directed enclosure had width below \(3.047\times10^{-30}\). That normalization check is separate from the actual-field result.

These narrower values may replace the previous \(q_0\) intervals in subsequent applications of the true angular Sturm spectrum or physical characteristic normalization, because the field, roots and definition are identical. They are not a phase lock, an angular eigenvalue by themselves, or a closed return inverse.
