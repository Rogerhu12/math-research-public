# Observing the two nonlinear Gauss remainders through the continuous meridian inverse

At the R607 rotation lock use the whole phase-controlled R628 direction and both original unnormalized material waves, with all five interior radial bubbles and both endpoint values. The absolute values of the two Gauss Taylor remainders beyond first order, divided by the respective wave norm lower bounds \(8.03818554,7.82275949\), satisfy
\[
 |{\cal R}(q_1)|/\|q_1\|<1.201819\,10^{-14},
 \qquad |{\cal R}(q_3)|/\|q_3\|<1.296590\,10^{-14}.
\]
All 4119 material cells, all 4118 interior derivative jumps, both free normals, both polar rows and the independent metric-coordinate variations are included. The earlier [two integrations by parts](2026-12-09-e68bc6c3-R628-two-complete-darboux-second-variations.md) supply the continuous Taylor identity. The additional zero-height Cauchy retraction has its separate weak price. The new estimates still exceed the original unit-test source bounds \(2.596036\,10^{-18}\) and \(2.607755\,10^{-18}\). They bound two actual test actions and do not supply a full Newton contraction.

| Contribution, before wave normalization | Wave 1 | Wave 3 |
|---|---:|---:|
| Scalar volume and all interior jumps | \(9.659966\,10^{-14}\) | \(1.014242\,10^{-13}\) |
| Metric and scalar variations together | \(4.604094\,10^{-18}\) | \(4.837100\,10^{-18}\) |
| Metric self variation | \(1.296478\,10^{-22}\) | \(1.386852\,10^{-22}\) |
| Both free normals, extra edge terms and polar maps | \(2.890504\,10^{-23}\) | \(6.314748\,10^{-24}\) |
| Complete action | \(9.660432\,10^{-14}\) | \(1.014291\,10^{-13}\) |

## A weighted observation of the actual solution

In each element let \(X(h)=(h,h_\tau,h_\theta)\). The [original physical density and jump calculation](r508_physical_material_integral/r628_darboux_null_test_pairings.py) gives a symmetric nonnegative-entry matrix \(M_i\) majorizing the scalar Hessian contribution against the complete physical wave. In this convention the common factor \(1/2\) from integration of the Taylor derivative is paid outside the sum. The jump at an interior node costs \(Jw^{-2}|[q_\tau]|\,\|h_\theta\|_{L^2}^2\). On each of the two adjacent elements use the endpoint cost \(1063+1/h_i\) in its \(H^1\) energy and allocate one half to each. Add the resulting nonnegative diagonal to \(M_i\). The complete integrals and jumps are now bounded by \(\sum_i\int |X(h)|^*M_i|X(h)|\), with the original angular mean normalization.

For any strictly positive vector \(v\), choose \(D_i=\operatorname{diag}((M_i v)_k/v_k)\). The difference \(D_i-M_i\) is positive semidefinite by summing \(M_{kl}v_kv_l(x_k/v_k-x_l/v_l)^2/2\). Numerical eigenvectors help select \(v\), but only positive row sums and outward quotients enter the certificate. Different elements and waves may use different positive vectors. Write \(\|h\|_D^2=\sum_i\int X(h)^*D_iX(h)\), and order the three entries of the genuine negative-ray weight \(W\) as value, radial and angular.

Define the physical scalar test \(y(v)=\sum_i\int X(h)^*D_iX(v)\); this is an admitted continuous \(H^1\) covector also when the coefficients differ at the knots. Its retained dual square on element \(i\) is bounded by \(\max_k(D_{ik}/W_{ik})\|h\|_{D,i}^2\). For a zero-node complementary test \(z\), orthogonality of \(\partial_\tau z\) to \(P_5\) gives
\[
 \|z\|\le p_i\|\partial_\tau z\|,\qquad
 \|z_\theta\|\le1062 p_i\|\partial_\tau z\|,\qquad
 p_i=.061151 h_i .
\]
Cauchy on the three slots gives the additional squared derivative-dual cost of this observation at most
\[
 [D_{i,\tau}+p_i^2(D_{i,0}+1062^2 D_{i,\theta})]\,\|h\|_{D,i}^2.
\]
The R633 allocation is \(\beta=18(1+1/.065)/.0998\). Add both coefficients on their *same* physical parent and take their maximum over \(i\), denoted \(T\). Thus the complete scalar price of \(y\) satisfies \(\sigma_y\le\sqrt T\,\|h\|_D\). This calculation uses arbitrary radial \(H^1\), the physical polar and gauge rows in the inverse, and the installed three-slot weights.

Write \(h=h_{\rm exp}+x\), where \(h_{\rm exp}\) collects the same comparison \(a\), the calibrated pulse and its held scalar. The remaining \(x\) is the scalar part of the complete ordered response to the corrected datum. The [two genuine gauge comparison](2026-12-09-e68bc6c3-R628-physical-constraint-covariance-and-controlled-source.md) gives
\[
 |y(x)|\le(\Gamma_r+A_\gamma c_r)\sqrt T\,\|h\|_D.
\]
Adding the explicit part of \(y(h)\) and dividing by \(\|h\|_D\) when positive yields
\[
 \|h\|_D\le \|h_{\rm exp}\|_D+
                (\Gamma_r+A_\gamma c_r)\sqrt T .
\]
The known comparison and pulse use their original product norms and the maximum active diagonal. The held term uses its support in the metric shell and the seventeen known elements. In the computation \(\Gamma_r+A_\gamma c_r<6.035908\,10^{-14}\). The largest \(T\) for waves 1 and 3 is below \(5.155210\,10^{13},5.416287\,10^{13}\), on elements 3080 and 3035, respectively. These identify the expensive observation coefficients, without locating the energy of the unknown exact field. Each explicit contribution to the observed norm is below \(6.172\,10^{-9}\); the implicit contributions are below \(4.333771\,10^{-7}\) and \(4.442155\,10^{-7}\). Squaring the sums and multiplying by \(1/2\) gives the first numerical row. An optional decomposition at lower \(T\) prices the leftover nonnegative diagonal with the true pointwise bounds. The winning threshold for both waves keeps every element.

## Metric and boundary terms

The full scaled metric coordinate is bounded by \(4.395\,10^{-17}+|\delta\xi|\,\|p_{\rm cal}\|+8.546210\,10^{-14}\), with the last term measured on the actual residual. Thus \(|\delta\eta|<6.506102\,10^{-15}\). Keep the positive coefficient envelopes along the complete original segment. Every mixed coefficient in the earlier metric differentiation is linear in a varying metric jet, multiplied by quantities already majorized on that segment; every metric self coefficient has two such factors. On a shell element multiply those bounds by the larger of the new/old bounds on \(|\delta\eta|,|\delta\xi|\), and by its square for the self term. Off the compact shell only the \(\eta\) factor remains. Pair the mixed coefficients with the full held scalar \(H^1\) bound \(2.538909\,10^{-9}\). The two original free normals and both derivative-transfer boundary terms use their previously evaluated full-cut bounds. The two polar terms retain the original signed-wave trace identities. These operations give the remaining rows of the table.

With the same \(2.538909\,10^{-9}\) whole \(H^1\) budget, direct scalar energy allocation before passing the test through the inverse would cost \(9.100\,10^{-13}\) and \(8.311\,10^{-13}\) before normalization, including interior jumps. This comparison keeps both material waves, all input uncertainties and the same orientation.

Run 48317587820, job 148351061863, pulled `f6c050a7102b3aab2d3306aa2f3ac62d08162e75` at 13:54:57.672465841 UTC on 9 December 2026 and checked both unchanged rule blobs. Six immutable source archives supply the original wave Hessians and signed jumps, the whole physical response and metric coefficients, the complete controlled-source budget, and the two installed weight tapes. Artifact 16292756124, ZIP SHA-256 `398d13a62618d0b3253cab3f31bc5e7beb772475f914de6b5caa01c19cdfa023`, records the complete price with its worst cell and the implicit and explicit portions for each wave. [Observation reader](r508_physical_material_integral/r628_ordered_gauss_observations.py) · [Actual run](https://github.com/Rogerhu12/math-research-public/actions/runs/48317587820).
