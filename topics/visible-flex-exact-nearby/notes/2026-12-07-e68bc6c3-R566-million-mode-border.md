# Cancellation on the complex characteristic strip and the next two bands

This extends the [two-band proof](2026-12-07-e68bc6c3-R566-two-lower-angular-bands.md) at the same four-mode nonlinear solution and the same prescribed rotation. Let \(J=2^{60}\), and call \(j\) exceptional at \(T\) when \(j\,\mathrm{dist}(j\alpha+b/j,\mathbb Z+1/2)<T\), using the **actual** \(b\). Take all exceptional frequencies above \(J\) at \(T=256\), all nonexceptional frequencies above \(2^{21}\) at \(T=256\), and all nonexceptional frequencies in \([2^{20},2^{21})\) at \(T=3072\). Their joint operator has inverse norm **below 55** in the R566 two-sided half-weight row. Both Hardy signs, the raw northern adjoint and every intermediate angular order in the wave and cap maps are included.

## Complex cancellation on the true moving root collars

Use the true foot \(u=3(x+s)\) and \(g_\tau(u)=3(x-s)\). The [R564 proof](2026-12-07-e68bc6c3-R556-complete-riemann-kernel.md) supplies the derivative of the uncorrected two-leg map \(g^0\) and the uncorrected density \(b_-\) on width .038. The real lower bounds are .4179 and .6170, the complex upper bounds 2.883 and 2.168. On width .00170 put \(v=.00170/(.96114\cdot.038)\). The two corrected arguments stay on width .005139 since \(2.883(.038v)<.005139\). For either real analytic function of norm \(M\), the change of its real part from the point on the real axis is at most \(Mv^2/(1-v^2)\) and its imaginary part costs \(Mv/(1-v^2)\). This is its Taylor series with real coefficients. Multiplying the first function by the ratio of the two correcting derivatives costs a relative disk of radius \(2(.03886)/.96114\). Multiplying the second by its own correcting derivative costs .03886. For the real lower bound of each product minimize \(a-e\sqrt{a^2+b^2}\) using the lower real part and the upper absolute imaginary part. Thus
\[
 \Re g'>.376,\quad |g'|<3.12,\quad \Re r_->.528,\quad |\Im r_-|<.1854,
 \quad |r_-|<2.253,\quad .16<|r_+|<10
\]
using \(r_+=r_-/g'\). In particular the imaginary part of the optical time is at most .352 times the smaller real distance to the endpoints. The complex cosecant value row after removing \(\exp(|n\Im s|)\) costs \(<1.23\) by vertical Sonin propagation. The R564 Hilbert–Schmidt contour estimate on width .00155 therefore has prefactor below 30000 and exponent at most \(-.00155\min(.376j-k,j-3.12k)\). This applies in both directions.

The material strip reached has \(|\Im y|<3.426294(.038v)/.86<.008\). The inverse Möbius map has \(|\partial_y\theta|<1\) there. The original background derivative majorants increase by at most \(e^{100(.008)}<2.3\) and the degree-nine correction by at most \(e^{9(.008)}<1.08\). Using R561's \(|W|>.64,\ |C|>.45\), the option **--broad-complex** in [the jet source](2026-12-07-e68bc6c3-R566-counterpropagating-prices.mjs) gives
\[
 |B|<2.48\,10^{10},\quad |H|<31000,\quad |(\partial_\tau+c_\pm\partial_\theta)H|<2.61\,10^{10}.
\]
Here \(B,H\) are exactly the numerator and density rate in R566. The derivative bound includes the full complex drift \(M/C\).

Let \(t\) point inward, \(d=3\,10^{-7}\), \(q=\mu t=-k\), \(a=s_e/t^{3/2}\), \(\mathcal L=z r_- U\). On either collar
\[
 t^{5/2}\mathcal L={1\over r_+}\left[
 {5q'^2\over16\mu^{5/2}}-{t(q''+Hq')\over4\mu^{3/2}}+
 {t^2B\over\sqrt\mu}\right]
 -r_-\sqrt\mu\left[{5\over36a^2}+t^3\left(V_0(s)-{5\over36s_e^2}\right)\right].
\]
The primes here are material time derivatives in the original R566 potential, and \(s_e\) is distance from that endpoint. In the integral for \(a\), \(t\) always points inward. Its real part exceeds .49 since \(\Re r_->.528\) and \(\mu>2\). On \(t\le d\) the regular cosecant difference has modulus \(<100\), by the sine series at \(|\omega s_e|<.01\).

Enclose each factor as \(f_0+f_1t+f_{3/2}t^{3/2}+O(Rt^2)\) by the four respective absolute bounds. Along fixed \(u\) either density obeys \(r_t=-h r+\sqrt t A\), with signed \(h=\pm H\); for the density transported along this characteristic \(A=0\), and for the other \(A=\pm6\sqrt\mu\, r_{\rm own}r_u\). This follows from the difference of the two physical foot speeds, \(2z/Q\). Successive Cauchy shrinks from .00170 to .00165 to .00160 give \(|r_u|<200000\), \(|A|<7.2\,10^7\), \(|r_t|<350000\), and \(|(r_t)_u|\le7\,10^9\). Thus \(|A_t|<5.1\,10^{12}\), using \(|(\sqrt\mu)'|<50\). Integration gives the tuple \((10,310000,5\,10^7,2\,10^{11})\) for each density on width .00155. The remainder includes \((2/5)\sqrt d\,\sup |A_t|\). The aligned metric gives tuples \((6,50,0,2000)\) for \(\sqrt\mu\) and \((22,36000,0,19)\) for \(q'\), with \(|q'''|<38\). The tuple for \(a\) is the tuple product of \(\sqrt\mu\) and \(r_-\) times the entrywise factors \((2/3,2/5,1/3,2/7)\), by integration against \(y^{1/2}\) on \(0<y<1\).

For reproducibility the [positive arithmetic](2026-12-07-e68bc6c3-R566-complex-collar-prices.mjs) gives \(R<1.90\,10^{15}\) for the displayed \(t^{5/2}\mathcal L\). Its constant, linear and \(3/2\) coefficients vanish for real \(u\) by R564's actual pointwise \(5000t^{-1/2}\) estimate. They are holomorphic in \(u\) by the expansions above, so they vanish throughout width .00155. In particular the bound \(1.90\,10^{15}t^{-1/2}\) holds uniformly through both moving endpoints. For \(d<t<.0008\), direct substitution of \(q\ge2t\), \(|q'|<22\), \(|q''|<36000\), \(|H|<31000\), \(z<6\sqrt t\) and \(\min(\Re s,S-\Re s)>.49t^{3/2}\) gives \(70700t^{-5/2}\). Outside the collars use \(q>.00175,\ z<1\) and the accumulated optical distance \(>.49(.00079999)^{3/2}\), giving \(4.5\,10^{12}\). The resulting integral on width .00155 is below \(6\,10^{14}\). Thus an edge from \(j\) below \(\lfloor.32j\rfloor-45000\), or the transpose, costs \(<1.1\,10^{-11}\), for the whole time integral.

## Joint elimination

Use the ordered formula of the linked two-band proof at \(k(j)=\lfloor.32j\rfloor-45000\). The higher-frequency end supplies the extra retained edge for an unequal pair. With endpoints constrained at powers \((20,20),(21,20),(21,21)\), the raw row sums of **all** orders two onward are below \(834,125.106,24.602\), respectively. The corresponding nonplane first-variation prices at the two cuts are \(70.786,41.921\); the different-foot planes cost \(1298.605\). The unrestricted two-component perturbation on this projection costs \(<11000\), including the reference change and the first variation. The one-end \(2^{60}\) higher-order charge is \(<2.1\,10^{-11}\) as before.

Write \(H,G_1,G_2\) for the three sets in the first paragraph, with \(G_1\) beginning at \(2^{21}\). [R557's two-derivative prices](2026-12-07-e68bc6c3-R557-second-derivative-finite-leakage.md) give sums \(<1.12491,.550691\) at the two cuts. At \(2^{30}\) use .059741. In R566's matching formula the cap-wave mixed products and the pure cap product cost \(<.010\); fractional normalization contributes \(<.0214\), using \(L=2^{20}\), the complete raw nondirectional cost \(<2205\), directional bound 7.8, \(\pi b<2.435\). The direct \(H,H\) error is \(<.117894\). The two off-diagonal charges between \(H\) and \(G_i\), apart from the 75318-mode directional head, are \(<.862,1.5245\). They include .194 for a near first wave and the far analytic tail, both linear raw cap terms, higher terms and normalization. The three global perturbation bounds on \(G_1,G_2\), including the directional term, are \(1374,1504,2213\) in the \(11,12/21,22\) blocks.

Write \(d_j\) for the absolute diagonal. After multiplying by its phase adjoint, Young's inequality on the two cross terms leaves the positive weights \(d_j-1374-1504^2/15400\) and \(d_j-2213-15400\) on \(G_1,G_2\). Their infima are \(>87.59,1688.67\), by the two sine gaps. The conjugated full complementary inverse therefore costs at most one. The norm in each cross direction relative to these weights is at most
\[
 t_*={7.800015\over\sqrt{8.18\,10^{-5}J-17613}}
 +\sqrt{.862^2/87.59+1.5245^2/1688.67}<.09930.
\]
Thus the reconstructed inverse costs at most \((1+t_*/\sqrt{87.59})^2/(.1464809701-.117894-t_*^2)<55\). This scheme accounts for the off-diagonal blocks in both directions without assuming the raw matrix is self-adjoint.

The common finite border consists of \(0\le j<2^{20}\) and 18,091 possible absolute frequencies up to \(2^{60}\). The exact R566 sieve with the respective thresholds gives 4,257 in the first new dyad and 13,834 above it. The increasing comma-separated list has SHA256 \(\mathtt{82ea1792fe969c694eb61f701ce6e64f5ac114009384768e9c5d18ff9330ef96}\). Its full Schur complement and the nonlinear correction radius remain open.
