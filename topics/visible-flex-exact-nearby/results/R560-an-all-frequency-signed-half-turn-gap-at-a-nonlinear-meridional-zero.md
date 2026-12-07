# An all-frequency signed half-turn gap at a nonlinear meridional zero

There exists a threefold physical field for which the continuous meridional Gauss equations in \(E_3=\operatorname{span}\{1,\cos3\theta,\cos6\theta,\cos9\theta\}\), both genuine projected cap matches, both gauges and the prescribed physical rotation hold simultaneously. On that same field the complete signed finite-part coefficient satisfies
\[
 \rho=\alpha={-1114+3\sqrt3\over1693},\qquad
 .62474060<b<.77497298 .
\]
For every integer \(j\ge1\) its signed diagonal return satisfies
\[
 j\left|1+\exp\!\left(2\pi i\big(j\alpha+b/j\big)\right)\right|>.1464809701 .
\]
The two decreasing Airy reflections give the half-turn sign in the physical orientation of R515. The estimate concerns the signed diagonal model. The full coupled angular return and the unprojected Gauss equations still require control of the other harmonics.

## The finite part on the actual solution

Take the R556 solution on the face interval \(|x|<3.25\,10^{-6}\), \(y=0\), and denote by \(b_0(x,0)\) the signed coefficient of its own explicit scalar and metric before the nonlinear shooting correction. The correction is bounded throughout the enclosing homotopy tube by \(3.593\,10^{-9}\) in the product norm of R556. Its amplitude component is below \(2.246\,10^{-10}\). Use \(2.24\) times the original six-jet bounds in the 96 middle groups. The supports of the compact metric and height pulses avoid the two turning circles. The signed physical amplitude derivatives \(|\partial_\eta k|<2.221,4.467\) and the local root derivative bounds \(20,2.25\) give respective root movements below \(2.5\,10^{-11},4.5\,10^{-10}\).

The R552 subtraction is made separately in each moving inward time. Write the integrand there as \(t^{-5/2}(A(t)+t B(t))\). Subtract \(A(0)\) and \(t(A'(0)+B(0))\) before integrating. On the first \(2\,10^{-5}\), the differentiated true projected equation gives \(\|z_{\tau\tau\tau}\|_\infty<.00694139,.01577986\) on the two respective collars. The complete compressed scalar masses have lower bounds .76653 and .33606. On the rest of each collar the first derivative bound for the difference of \(A\) and the value bound for the difference of \(B\) suffice. Both angular means use 512 closed Möbius cells with the physical Jacobian. Include the segment between the shifted outer edge and the common material cut. The two collars have inward length .0009.

On the common middle interval the actual and reference scalar fields are compared at identical material times. With \(|x|\le6.25\,10^{-6}\) the two-point determinant bound on the R556 physical band gives \(|F|<.00060\). We use .001. The complete negative-band estimates give \(|B_{11}|<8.17,\ |B_{12}|<1.16,\ .386<-B_{22}<7.56,\ .629<W<7.03\). These follow from the original signed field boxes and the frame change below .000029 in R556. Since \(|u|<.40\), the mean-density transport rate \(|uB_{11}/B_{22}+v_\tau F/(WB_{22})|\) is below 8.60. The root means along this comparison are bounded above by 1.008 and .921. The original mean bounds are 1.007005 and .919531, and applying the same frame, support and small radius changes preserves the displayed upper bounds. The complete sum on 24772 closed panels includes the changes in the \(\eta\)-metric, the determinant potential and the angular derivative of \(\log W\).

| Contribution to \(|b-b_0(x,0)|\) | Upper bound |
|---|---:|
| Southern aligned collar | .000067783 |
| Fixed common material interval | .000447595 |
| Northern aligned collar | .000787506 |
| Sum using unrounded terms | .001302883 |

The complete meridian calculation uses the original R497 physical scalar, the R536 \(q_3\) and the actual nonlinear equation on its full meridional tube. All directed root prices and the six separate middle integrals are in the receipt. At zero pulse, \(|b_0(0,0)-b_*|<.00014134\), where the R515 locked reference has \(.69887212277<b_*<.70084146260\). The independently enclosed smooth pulse slope satisfies \(0<\partial_x b_0<22365.32\) throughout \(|x|\le6\,10^{-6}\). Combining these intervals at the R556 root gives the stated interval for \(b\).

[Physical rotation and nonlinear zero](R556-the-prescribed-physical-rotation-at-a-nonlinear-four-mode-radial-zero.md) · [Complete finite-part normalization and the two moving-root subtractions](R552-the-signed-phase-of-the-nonlinear-projected-meridian-and-its-finite-diagonal-gaps.md) · [Signed pulse derivative](../notes/2026-12-07-e68bc6c3-R549-expanded-smooth-x-column.md)

## The positive half-turn on every angular order

For odd \(t\) put \(h=-j(j\alpha-t/2)\). The integer
\[
 N=1693t^2+4456jt+2932j^2=4\sqrt{108}\,h+4(1693)h^2/j^2
\]
is \(1\bmod4\), and \(N\equiv(t+5j)^2\bmod9\). Consequently every integer \(N\) satisfies either \(N\le25\) or \(N\ge37\) when restricted to this represented set. If \(|h-b|<.1\), then \(|h|<.9\). For \(j\ge128\) the first alternative gives \(h\le25/(4\sqrt{108})\); the second gives \(h\ge37/(4\sqrt{108})-1693(.9)^2/(\sqrt{108}\,128^2)\). Thus \(|h-b|>.0233340695\) for every such \(j,t\). For \(1\le j<128\) direct integer interval evaluation of the nearest odd translates gives \(|h-b|>.0329576518\). The tightest finite pair is \(j=7,t=-9\).

Set \(d=\operatorname{dist}(j\alpha+b/j,\mathbb Z+1/2)\). The preceding rational bounds give \(jd\ge\gamma\), using the unrounded directed \(\gamma\) in the checker. Since \(0\le d\le1/2\),
\(2j\sin(\pi d)\ge2j\sin(\pi\gamma/j)\ge2(\pi\gamma-(\pi\gamma)^3/6)\).
This proves the uniform chord bound. The arithmetic uses a 160-bit integer square root and rational endpoints throughout.

[Physical enclosure source](../notes/r508_physical_material_integral/expanded_projected_phase.py) · [Integer gap checker](../notes/2026-12-07-e68bc6c3-nonlinear-meridian-halfturn-gap.py) · [Physical and arithmetic receipt](../notes/2026-12-07-e68bc6c3-nonlinear-meridian-halfturn-receipt.json)
