# Complete meridional and phase feedback on compact, high material probes

Use the physical R596 root, the compact type-fixed output and the material \(H^1\) norm. Let \(U_K\) consist of scalar \(H^1\) functions supported in \([4.29,7.11]\), with zero endpoint heights and physical \(|j|\ge K\), in \(X=3\theta\). Extend by zero into both full exterior domains. The induced change on \(U_K\times U_K\) from eliminating all 47 continuous meridional fields, both original cap graphs, the scaled metric parameter, frozen auxiliary parameter, their gauges and the prescribed rotation mean is bounded as follows.

| \(K\) | 355 | 400 | 512 | 709 | 1024 | 2048 | 3356 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Induced form norm | \(7.168\,10^{-6}\) | \(4.575\,10^{-8}\) | \(1.173\,10^{-11}\) | \(8.754\,10^{-18}\) | \(1.405\,10^{-27}\) | \(2.052\,10^{-59}\) | \(4.463\,10^{-100}\) |

This test class includes compact scalar probes with arbitrary radial profiles. The independent exterior traces, all intermediate material frequencies outside the eliminated meridional block, and the optical finite/infinite coupling still enter the full problem.

Let \(a=.07158,\ T(d)=\sqrt2 e^{-ad},\ K\ge355,\ B_K=\sqrt{7300^2+(32000/(3K))^2}\). An analytic bounded physical multiplier between signed low orders \(|j|\le k\) and high \(|j|\ge K\) gains \(T(K-k)\): on each high sign conjugate by the matching sign of \(aD_X\), then combine the disjoint high outputs in quadrature. Physical time and angular derivatives commute with the conjugations. Apply the same argument to the transposed scalar form. The [true analytic bounds](2026-12-08-e68bc6c3-R596-central-fourier-band.md) include the complete angular-gradient matrix and all potential terms at this very field. On a high test the value norm is at most its \(H^1\) norm divided by \(3K\). The low scalar crossing in either direction therefore costs \(s=B_KT(K-46)\). The two physical parameter columns to the high space cost jointly at most \(t=1260066\sqrt{2.82}T(K)/(3K)\). No polar boundary form sees the high test, since it vanishes identically on open neighborhoods of both original cuts.

The south/north cut-mean gauge of the high input vanishes. At the interior amplitude gauge \(\tau_b=5.44979216741113\) a physical cosine of unit angular norm gives the Möbius first coefficient \(\sqrt2(1-r^2)j r^{j-1}\), \(r=.43\); this follows by differentiating the Möbius power series at the origin. Its radial point value costs at most the global \(H^1\) norm, by zero extension to the line and integration of the derivative of the squared norm. The full high gauge load is at most
\[
 z=1.71K r^{K-1},
\]
using \(\sum_{\ell\ge0}(1+\ell)^2r^{2\ell}=(1+r^2)/(1-r^2)^3\). Write \(l=\sqrt{s^2+z^2}\) for the high-to-low norm and \(u=\sqrt{s^2+t^2}\) for low-to-high.

For the direct control \(d_1,d_1 A_3\), the strong compact metric load costs 9967.51, the support length is below .014166 and the real scalar \(H^1\) norm of \(d_1A_3\) is below .000555. These bounds were obtained in the [harmonic border calculation](2026-12-08-e68bc6c3-R596-compact-harmonic-phase-borders.md); here the tests are arbitrary compact high fields. Thus its direct high column has norm
\[
 c\le9967.51\sqrt{.014166}\,T(K)/(3K)+.000555\,B_KT(K-3).
\]
Use the full matched type-fixed meridional inverse \(M=593852\). Its true unit-control response has norm \(h=.00014002\); its phase pivot exceeds \(p=.00304936\) [at this same root](2026-12-08-e68bc6c3-R596-complete-meridional-phase-column.md). The [complete scalar rotation mean](2026-12-08-e68bc6c3-R596-two-foot-mean-residual.md) has high norm \(v=6.261012\) for all \(K\ge355\). On the meridional product its norm is bounded by \(w=\sqrt{9.947721^2+4.446154^2}\). Block elimination, first of the meridional problem then of the remaining scalar rotation equation, gives the upper bound
\[
 M u l+(c+h u)(v+w M l)/p.
\]
This retains both oriented crossings and the phase response of the solved low column. The table rounds the positive expression upwards. The complement of the compact probe space has not been eliminated by these estimates.

## The same feedback on high nodes after full harmonic lifting

Take nodal traces \(x\) of angular orders at least \(K\) in the compact chain, with both exterior endpoint heights zero, in the affine-extension norm. Their actual harmonic lifts have all material orders through 20480. If \(y\) is any meridional low scalar, its difference from its affine nodal interpolant is a zero-node time bubble. The lifted test annihilates this difference exactly, since it is harmonic against all projected bubbles. The compact scalar crossing is therefore the corresponding submatrix of the full nodal form times low interpolation. The interpolant's radial derivative is an orthogonal projection; its additional value and angular-gradient cost is at most \(q\sqrt{1+138^2}<.00537\) times the original time derivative, with \(q=2^{-13}/3.14159\). Both orientations of the scalar crossing consequently cost \(s=1.00537(912.836)\sqrt2 e^{-.012(K-46)}\) by the [complete shifted nodal form](2026-12-08-e68bc6c3-R596-condensed-angular-spread.md).

Write \(t_K=\sqrt2 e^{-.012K}\). The two parameter columns into the higher nodal test cost \(t=1260066\sqrt{2.82}(1.009326)t_K\) using the shifted value norm of the full test. At the amplitude gauge the shifted norm of all coefficients is below 3: put \(r'=r e^{.012}\) in \(\sum_{j>0}j^2(r')^{2(j-1)}\) and include the factor \(\sqrt2(1-r^2)e^{.012}\). The shifted \(H^1\) harmonic lift is bounded by 623, so the high input gauge costs at most \(z=3(623)t_K\). Its compact support gives the same time point-evaluation inequality as above. Set \(l=\sqrt{s^2+z^2},u=\sqrt{s^2+t^2}\).

The [already solved physical column](2026-12-08-e68bc6c3-R596-compact-harmonic-phase-borders.md) into these nodes has norm at most \(4861.74\,t_K\). With \(v_K\) the corresponding already lifted phase row in the same reference, the full induced norm is at most
\[
 M u l+4861.74\, t_K(v_K+w M l)/p .
\]

| Nodal order \(K\) | 2048 | 3072 | 4096 | 8192 | 16384 | 20480 |
|---|---:|---:|---:|---:|---:|---:|
| Induced norm after full harmonic lifting | .000146250 | \(2.191\,10^{-10}\) | \(5.307\,10^{-16}\) | \(2.582\,10^{-38}\) | \(7.563\,10^{-83}\) | \(4.212\,10^{-105}\) |

The estimates include every intermediate angular mode allowed in the complete compact harmonic lift. They bound the change contributed by this eliminated meridional and prescribed-phase block. A gap estimate for the remaining finite matrix is still required.
