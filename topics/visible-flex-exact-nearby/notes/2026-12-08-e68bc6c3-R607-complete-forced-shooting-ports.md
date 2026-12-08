# Both forced positive wings and the complete shooting jump

Use the actual [R607 field](../results/R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md), its two complete caps and R609 labels. Given three weak material source slots with orders \(|j|\le354\) on the entire annulus and independent arbitrary \(H^{-1/2}\) loads at the two original polar cuts, impose zero initial turning height. Solve the full forced positive problem at the initial end. Use its entire conormal as the initial datum for the forced negative band. At the terminal turn subtract the complete positive Poisson conormal for the arrived height and the terminal wing's own loads. The northern output starts from the south; the southern output starts from the north. The projection is made only after applying the standard Frobenius multiplier of the terminal matching row.

| Terminal cut \(J\) | Whole \(L^2\) Riesz triple S | Whole \(L^2\) Riesz triple N | Two polar loads S | Two polar loads N |
|---:|---:|---:|---:|---:|
| 81920 | .234829 | .024831 | \(1.606\,10^{-5}\) | \(2.200\,10^{-6}\) |
| 98304 | \(2.212\,10^{-7}\) | \(2.727\,10^{-8}\) | \(1.512\,10^{-11}\) | \(2.416\,10^{-12}\) |
| 114688 | \(2.057\,10^{-13}\) | \(2.953\,10^{-14}\) | \(1.407\,10^{-17}\) | \(2.616\,10^{-18}\) |
| 131072 | \(1.896\,10^{-19}\) | \(3.166\,10^{-20}\) | \(1.301\,10^{-23}\) | \(2.983\,10^{-24}\) |

Both cut loads include the mean and use the Euclidean sum of their squared norms. The true reanchored type-fixed material differential applied to arbitrary \(P_{354}h\), with unit full material \(H^1\) norm and both complete natural polar differential rows, has exterior outputs below \(6.242\,10^{-6}/7.860\,10^{-7}\) at 98304, \(5.806\,10^{-12}/8.512\,10^{-13}\) at 114688, and \(5.351\,10^{-18}/9.127\,10^{-19}\) at 131072. Variable coefficients are multiplied by the finite field before propagation, with no truncation of these products. By the transposed Green identity these estimates also test the full high solution against the corresponding volume and polar data. Independent gauges and a free initial turning height are separate shooting rows and inputs.

At \(J=114688\) the entire unprojected actual \(w^2FW^{-3/2}\) costs less than \(1.256\,10^{-20}/8.545\,10^{-21}\), in southern/northern order. For normalized unit metric \(16\dot\eta\) the prices are \(8.316\,10^{-13}/1.056\,10^{-13}\), including the northern cut homothety. For the complete frozen \(\dot\kappa\) they are \(2.064\,10^{-15}/3.504\,10^{-16}\). The held compact \(\dot\xi\) has no positive-wing terms and costs \(9.137\,10^{-25}/1.395\,10^{-23}\). At \(J=131072\) the full Gauss prices are \(1.158\,10^{-26}/9.162\,10^{-27}\). These are estimates of shooting jumps at a given threshold; the residual at lower orders and the terminal Schur inverse are distinct quantities.

## An incident conormal on each curvature circle

Take the curvature angle \(x_\theta=Q/q_e\) at the initial turn, with period \(2\pi/3\). On the initial positive wing use this angle itself as boundary chart (\(\psi'=1\)) and extend it along the true real drift. Use the deformation in the [whole positive graph](2026-12-08-e68bc6c3-R607-whole-positive-poisson-ports.md), \(x\mapsto x\pm i\,s[1-(t/l)^{3/2}]\) on \(0\le t\le l\), real outside. Here \(t\) is positive distance to the moving turn. South takes \(s=.00096,\ l=.005999\); north takes \(s=.00090,\ l=.014999\). These are curvature-angle widths before entering the negative problem.

For the longer northern collar enclose the actual turn in \([6.23092033107525,6.23092033108071]\), the same [uniform clock](2026-12-08-e68bc6c3-R607-positive-form-weights.md) with \(\eta_b\pm1.336\,10^{-10}\). The shell is absent. Evaluate the original two exact normalized-time metric models at the endpoints of the amplitude interval, enclosing each time box and all metric chart subdivisions. The metric jet \(u\) is affine in that amplitude, and \(k=-u'\). On \([.006,.009],[.009,.012],[.012,.015]\) the new enclosures give, in order,
\[
 k/t>4.32466998,\ 3.41663847,\ 2.50466140,\qquad
 k/t<5.312532,\ 4.374905,\ 3.447144 .
\]
Together with the old .006 prefix this gives \(k/t>2.167,\ k/t<60,\ k<.04142,\ |u|<.38956\) on the full new interval. Integrating the last bound from the R612 radius in \((1.5927925183,1.5927925184)\) yields \(1.58<w<1.61\). In the real drift \(D_c\log W=-2p(k/w^2+F/W)/C\). Use \(|p|/w<1.513,\ -C>.4723,\ W>1.1245,\ |F|<.000159047\). Then \(|D_c\log W|<.172\) and \(W_{\max}\le1.739e^{.172l}\) on the northern collar. The actual field is \(C^2\) across every narrow junction; this derivation uses no acceleration derivative. The far original cut and both whole positive ground forms remain in the calculation.

The right-half-plane comparison relative to the reference on width .02386 and the current .005 coefficient errors are the same as in the [full-label contour price](2026-12-08-e68bc6c3-R607-four-head-conjugacy-and-positive-ports.md). In its physical Jacobian integral put \(m_\psi=M_\psi=1,\ d_\psi=0\). The positive matrix, full potential, ground-slope correction, and permitted \(10^{-8}\) complete cut perturbation now give coercivity greater than .265904860 south and .139308528 north. At the north the angular displacement is below .002111, inside the original physical .005 coefficient domain. Use the same two original whole-wing value norms \(C_y\) and both cut trace inequalities.

Let \(p_{\rm in}\) be the conormal density of the forced, *zero-turn-height* solution. For a Fourier test with coefficients \(h_n\), \(n=3j\), use per-mode tents of length \(l_n=\min(l,(6/(k_t n^2))^{1/3})\) with \(l_0=l\). Before applying the two full deformed forms, their orthogonal sum has squared collar norm bounded by
\[
 \sum_n K_n|h_n|^2,\qquad K_n=l_n^{-1}+l_n/3+k_t l_n^2n^2/12 .
\]
The radial tent is \(1-t/l_n\) on its support. The angular term uses \(k(t)\le k_t t\) and \(\int_0^{l_n}t(1-t/l_n)^2dt=l_n^2/12\). Each tent vanishes at its other endpoint; their sum satisfies \(\|z\|_2\le l\|z_t\|_2\). Denote the far and translated three-slot bounds by \(B_f,D(l)\) as in the [weak-test calculation](2026-12-08-e68bc6c3-R596-positive-material-weak-crossing.md). The \(L^2\) volume row on the signed contour has cost \(D(l)+\beta\sqrt{K_0}\sqrt{B_f^2+K_0D(l)^2}/c_{\rm pos}\) times the tent norm. For an independent cut use \(\beta\sqrt{K_0(U_e+8.108405)}/c_{\rm pos}\). For known Gauss use the actual far \(\sqrt L\,C_y \sup_{\rm real}|w^2FW^{-3/2}|\); the nearby translated value row costs \(l^{3/2}J_b(.79)\). For the two true global parameter directions use all three analytic body slots and the separate actual northern polar term from [R608](2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md).

If \(B\) is any such bound, duality on the two contour signs yields
\(\sum_n e^{2s|n|}|\widehat p_{{\rm in},n}|^2/K_n\le2B^2\). This estimate includes its full low projection. On \(r=.000759\) its supremum is consequently at most
\[
 B\sqrt{2\sum_n K_n e^{-2(s-r)|n|}} .
\]
Put \(y=e^{-6(s-r)}\). Here \(K_n\le 1.5/l+l/3+1.5(k_t/6)^{1/3}|n|^{2/3}\), and Hölder gives \(\sum_{j\ge1}j^{2/3}y^j\le y/(1-y)^{5/3}\). Thus the southern and northern analytic incident-pressure bounds of a unit material volume load are below \(6.513\,10^{10},3.156\,10^{12}\), and those of a unit free original cut load are below \(5.770\,10^6,2.158\,10^8\). The treatment of the far wing needs only real weak radial data. The intermediate positive solution retains all angular orders.

## Actual multiplier rows and composition

On either whole positive wing allow analytic coefficient rows \(d_t,d_\theta,d_0\) multiplying three independent \(P_{354}\) material slots before integration. Below each \(d\) denotes its Euclidean upper norm. Take \(N=1062,\ R=.005\), \(c_r,c'_r,c_c,c'_c\) the same real and complex drift costs as in the whole-wing test. In the far real portion the source norm is bounded by
\[
 C_y[d_0+(N+1/R)(d_\theta+c_r d_t)+(g_f+c'_r)d_t]
       +d_tW_m^{3/4}/\sqrt{b_{\min}}.
\]
On the translated collar the corresponding direct functional costs
\[
 g_a J_b\sqrt{\{d_t+a[d_0+(N+1/(R-d_\theta^{\rm shift}))
                  (d_\theta+c_c d_t)+c'_c d_t]\}^2+(\nu d_t)^2}.
\]
Here \(a=l\) for the zero-trace correction and the incident tents, and \(a=l_{3J}\) for the terminal high test. Both estimates differentiate the analytic coefficients as well as the finite material inputs. The actual physical differential uses \(D=12.252J_0,\ S=1.477J_0,\ G=8.218J_0+.79/(.898^2\,.242),\ V=29.30J_0+3(.79)/.612,\ J_0=.612^{-3/2}\). These bound \((-CJ,MJ,-(X-\chi F/C)J)\) and the full value coefficient using the complete \(|w^2FJ|<.79\). The denominator term is confined to the support of \(\chi\). The corresponding norms are \(d_t=\sqrt{D^2+S^2},\ d_\theta=\sqrt{S^2+G^2},\ d_0=V\).

Use the [complete negative propagation](2026-12-08-e68bc6c3-R607-forced-negative-material-to-exterior.md) from zero height and unit analytic conormal at the *opposite* turn. Linear multiplication by the actual initial-wing estimate above supplies that wing's contribution. Then add the full negative Riesz row and the terminal wing's own forced row. In the latter use its actual R609 label, its full positive variational problem and the proper signed canonical multiplier. For arbitrary material or cut data the disjoint input regions combine in the Euclidean sum of squares. For each *single common* parameter and the actual full Gauss use the sum of the magnitudes of its contributions instead. The compact control is supported strictly inside the negative band.

For the genuine scalar material differential also include the two natural polar rows. Their full \(H^{1/2}\to H^{-1/2}\) prices are below .226 south and .144 north, by the [matched-cap comparison](2026-12-08-e68bc6c3-R606-explicit-polar-family.md), including the allowed perturbation. The two height traces together cost \(\sqrt{\coth 1}<1.146\) from material \(H^1\) on the disjoint unit annular end intervals: each angular component has exact endpoint energy \(\sqrt{1+n^2}\tanh(\sqrt{1+n^2})\). Add this coupled cut cost to the body cost for the same \(h\). These estimates give the corresponding transposed weak pairings; they do not assert a solution for an arbitrary high terminal load.

The [directed consumer](2026-12-08-e68bc6c3-R607-complete-forced-shooting-ports.mjs) checks the new northern clock rows, uses the same physical join and frozen amplitude window, and reconstructs the two variational contour estimates from the pinned full positive-form source. Its non-dyadic numeric rows are directed Q160 enclosures; the exponential scaling of the incident kernel is applied to its integer mantissa before rounding.