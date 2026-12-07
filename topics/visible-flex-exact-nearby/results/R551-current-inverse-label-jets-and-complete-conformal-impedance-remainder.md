# R551. Current inverse-label jets and the whole conformal impedance remainder

**已证明，范围如下。** On each of the two actual R540 locked fields, the inverse of the actual R545 curvature-to-label map has the following complete real bounds, in normalized period \(2\pi\):
\[
\begin{array}{c|rrrr}
 &\inf\psi'&\sup\psi'&\sup|\psi''|&\sup|\psi'''|\\\hline
 S&.79455&1.56033&330&1800000\\
 N&.88396&1.16257&110&390000 .
\end{array}
\]
They give an effective, all-frequency estimate for the **whole conformal principal-impedance kernel**, including its exact diagonal cancellation. The separate unchanged-metric radial Airy remainder is also extended to the same numerical range below.

These are the R540 fields \(v_b+q_m+\Gamma a_m\), \(m=3,7\). They are not the new nonlinear R549 solution graph. The latter changes the actual root coefficients and must be compared separately. The two numerical cutoffs below have different meanings: the conformal cutoff is in true-label Fourier modes, whereas the radial cutoff is in actual Sturm indices. They are not added as if these projections were equal.

[R550 current complete cap graphs](R550-complete-current-raw-cap-reflections-in-the-true-locked-labels.md) · [R545 actual labels](R545-analytic-characteristic-coordinates-on-both-moderate-doubly-locked-media.md) · [R516 old labels and their full jets](R516-two-analytic-angular-labels-and-the-differential-at-the-actual-physical-lock.md)

## 1. Third derivatives of the current inverse labels

Retain the exact R550 factorization, separately at each root:
\[
 \chi_m=C\circ\chi_o\circ R,\qquad R=\Phi_o\circ\Phi_m^{-1},
\]
\[
 C_N=A_m\circ A_o^{-1},\qquad
 C_S=B_m\circ(\operatorname{Id}+e)\circ B_o^{-1}.
\]
Here \(\Phi_o,\Phi_m\) are their own normalized curvature angles; \(\chi_o\) is the old true curvature label, not a finite polynomial substituted for it.

The old even defect is bounded by \(M_o=2.306\,10^{-10}\) on half-width \(r_o=.0027122\). Cauchy gives \(d_k\le k!M_o/r_o^k\). Thus
\[
 |B_o'''|\le79.78923(1+d_1)^3+
 3(.05403418)(1+d_1)d_2+1.00002714d_3<80 .
\]
The same calculation gives \(|B_o''|<.0542\). Both old corrections have first derivative \(>.9999727\), as used in R550. Their inverse derivatives are bounded by
\[
 i_1=m_o^{-1},\quad i_2=.0542m_o^{-3},\quad
 i_3=80m_o^{-4}+3(.0542)^2m_o^{-5},\qquad m_o=.9999727.
\]
The current odd-clock discrepancy satisfies
\[
 |e'|<.0001,\quad |e''|<.079712,\quad |e'''|<95.6544
\]
from the R545 complete complex bound \(2.491\,10^{-7}\) on half-width .00250. Apply the three chain rules first to \((\operatorname{Id}+e)\circ B_o^{-1}\), then to the current correction. The current correction bounds are \(1.023691,53.332,142792\). For either root the resulting common bounds are
\[
 |C'|<1.02383,\quad |C''|<54,\quad
 |C'''|<143047.834359<143100. \tag{1}
\]

The change \(R\) must also be differentiated in its actual variable. In normalized material angle \(x\), put
\[
 r(x)=R'(\Phi_m(x)).
\]
R550 established \(|r-1|<10^{-7}\) on \(|\Im x|<.003\), together with the real bound \(\Phi_m'>.18\). The width is .003, not .006: its inverse Möbius image has imaginary part at most \(2.55(.003)<.008\).

For the next derivative, the base \(C_b\) has degree at most **98** in the material Möbius angle. Using the R542 whole real bound \(|C_b|<7.525\), the same complex domain has
\[
 |\Phi_m'|
 \le \frac{1.723\,[7.525e^{98(.008)}+10^{-8}]}
             {\sqrt{.568}\,.9195}<42. \tag{2}
\]
The added \(10^{-8}\) bounds the entire current polynomial Hessian correction in this strip; its normalized physical degree is at most 7. The radius and mean lower bound hold at both roots. Hence \(|\Phi_m''|<42/.003\), by Cauchy applied to its first derivative. Differentiating \(r=R'\circ\Phi_m\) twice now gives
\[
 |R'''|
 \le \frac{2\,10^{-7}}{.003^2(.18)^2}
       +\frac{10^{-7}\sup|\Phi_m''|}{.003(.18)^3}<100 . \tag{3}
\]
The actual directed calculation uses the sharper expression in (2), not the rounded 42. Together with R550, \(|R'|<1.0000001\) and \(|R''|<.001\). No complex inverse-curvature strip is assumed.

The old true curvature labels have derivative triples
\[
 (1.22927531,2.097284,333.93424)_S,\qquad
 (1.10505216,.324526,164.11543)_N .
\]
Apply (1)–(3) to \(\chi_m=C\chi_oR\), using the current real lower derivatives .6408939 and .8601663 from R545. This gives
\[
\begin{array}{c|rrr}
 &|\chi_m''|&|\chi_m'''|&|(\chi_m^{-1})'''|\\\hline
 S&83.748899&266705.406115&1775440.294240\\
 N&66.274980&193442.049290&381347.001112 .
\end{array}
\]
The last column uses exactly
\[
 |(\chi^{-1})'''|\le|\chi'''|(\inf\chi')^{-4}
                         +3|\chi''|^2(\inf\chi')^{-5}.
\]
All nine strict gates are evaluated with directed Q160 integers.

[Jet calculation](../notes/2026-12-07-e68bc6c3-R551-current-inverse-third.mjs) · [Jet receipt](../notes/2026-12-07-e68bc6c3-R551-current-inverse-third-receipt.json)

## 2. The complete angular kernel

Set \(p=2/3,\ a=1/6,\ b=5/6\), and work in normalized circle measure. Let
\[
 P_p(j)=\frac{\Gamma(|j|+5/6)}{\Gamma(|j|+1/6)},\qquad
 T_\gamma u=(\psi')^\gamma u\circ\psi,\qquad
 K=T_bP_pT_a^{-1}-P_p .
\]
The exact R515 distributional argument gives the locally integrable kernel
\[
 K(x,y)=c_p\left[
 \left(\frac{\sqrt{\psi'(x)\psi'(y)}}
 {2|\sin((\psi(x)-\psi(y))/2)|}\right)^{5/3}
 -(2|\sin((x-y)/2)|)^{-5/3}\right],
 \quad |c_p|<1.564 . \tag{4}
\]
The two singular terms are subtracted before analytic continuation. In particular there is no omitted diagonal distribution or unpriced order-zero term.

Use the complete mixed-derivative proof in the linked R515 note, now with the **current** derivative quadruples above. For clarity, with \(m,M,B,C\) those four bounds, put
\[
 L=\frac C{12m}+\frac{B^2}{8m^2}+\frac{1+M^2}{12},\qquad
 H=\frac C{6m}+\frac{B^2}{4m^2}+\frac{1+M^2}{4}.
\]
The quotient of the two positive bases in (4), denoted \(T(x,y)\), satisfies
\[
 |\log T|\le Ld^2,\quad
 |\partial_x\log T|,|\partial_y\log T|\le Hd,\quad
 \partial_x\partial_y\log T=\frac{1-T^2}{4\sin^2(d/2)} .
\]
Only three derivatives of \(\psi\) are needed. The resulting near-kernel bounds are \(k_0d^{1/3},k_1d^{-2/3},k_2d^{-5/3}\), with the explicit positive constants in the source.

For the triangular dyadic annuli \(r=(\delta/2)2^{-i}\), the two independent prices are
\[
 A r,\qquad t_2r^{-2/3}J^{-5/3},
 \qquad A=t_0^{5/6}t_2^{1/6}.
\]
They bound the same two-sided \(D^{1/6}\)-sandwich, \(D=|D_x|\), using respectively interpolation and the two high projections. Sum their lesser for every annulus; after 64 terms the entire remaining geometric tail is included. The complementary region and all derivatives of its cutoff use the full mixed-derivative Schur integral. The three atoms of the triangular cutoff's second derivative are included, with masses 2, 3, 1.

For \(\Pi_J\) the actual label Fourier projection \(|j|\ge J\), this yields:

| \(J\) | \(\|\Pi_JD^{1/6}K_SD^{1/6}\Pi_J\|\) | Same, north |
|---:|---:|---:|
|262144|<48.734131|<6.036063|
|1048576|<9.764639|<1.338480|
|4194304|<2.100428|<.306100|
|16777216|<.457731|<.070492|
|33554432|<.213946|<.034172|
|67108864|<.102274|<.016748|
|134217728|<.049657|<.008268|

The ineffective smaller rows are retained. The high threshold is a consequence of the currently certified inverse-label jets; it is not silently replaced by the much smaller old R516 jets. Every output frequency in this high block is present. The separate finite-to-high rows and physical normalization are still required when this module is inserted into the complete matching operator.

[Whole-kernel proof](../notes/2026-12-07-e68bc6c3-R515-angular-conformal-impedance-change.md) · [Current directed calculation](../notes/2026-12-07-e68bc6c3-R551-current-conformal-prices.mjs) · [Current receipt](../notes/2026-12-07-e68bc6c3-R551-current-conformal-prices-receipt.json)

## 3. The separate actual radial remainder

The R540 controls vanish on each positive cap and at its curvature germ. R546's current \(q_0\) lies strictly in the original certified wide interval. Thus the actual metric-dependent R525 local Langer coefficients and the bound \(\nu_j^2\ge8j^2\) apply unchanged. No old local physical-field computation is repeated.

For each actual current Sturm index \(j\), let
\[
 \mathcal R_j=D_0(\nu_j^2)-
 r_A\kappa_1^{1/3}\nu_j^{2/3}-\frac{\kappa_2}{5\kappa_1}.
\]
R525's directed monotone Airy price is extended to the following thresholds:
\[
 \sup_{j\ge J}j\,|\mathcal R_j|/D_0(\nu_j^2)
 \quad\hbox{is below the entries}.
\]

| Sturm \(J\) | South | North |
|---:|---:|---:|
|262144|.003403457|.506097070|
|1048576|.002144043|.130482893|
|4194304|.001350663|.082199061|
|16777216|.000850865|.051782163|
|67108864|.000536011|.032620718|
|134217728|.000425433|.025891081|

The source retains all intermediate dyadic thresholds. Each row includes the real far boundary and the full positive solution, through the R525 coercive comparison. These are all-\(j\) tail inequalities, not samples at the displayed endpoints.

[Original full radial proof](R525-the-whole-radial-impedance-to-airy-comparison.md) · [Extended exact price source](../notes/2026-12-07-e68bc6c3-R551-current-radial-airy-prices.mjs) · [Extended receipt](../notes/2026-12-07-e68bc6c3-R551-current-radial-airy-prices-receipt.json)

## 4. What remains to assemble

The exact common-face identities of R530 still give, at the **current** field,
\[
 \beta=(\kappa_1/q_0^2)^{1/3},\quad
 \sigma=C_1+\kappa_2/(5\kappa_1),\quad
 B_c=\beta^{-1}\mathcal L(\Lambda_{\rm cap}-M_\sigma)\mathcal L^{-1},
\]
\[
 R_{\rm phys}=T_{5/6}(3/2)^{2/3}B_cT_{1/6}^{-1}.
\]
The two order-zero shifts cancel pointwise. The remaining quantitative assembly must still include the exact moment \(K_\Delta\), the bounded-potential correction \(H^{1/3}-|D_\phi|^{2/3}\), every physical prefactor, the exact cosecant gamma ratio, and the full weighted changes of variables. Current Sturm finite complements must be retained with their actual label Fourier leakage.

R550 supplies the complete current cap responses; the present result supplies one entire angular comparison and a separate radial tail, not an asserted numerical value for their assembled Frobenius graph. The current full central return, finite Schur complement, all-angle nonlinear zero and fixed-metric closed family are not concluded here.

The computations use directed integer arithmetic in the available V8 executor, without rebuilding the immutable large field. The earlier design note used degree 97 in one complex-density exponent; the actual source uses the required degree **98**, and all nine gates pass. The physical strip remains .003 as corrected in R550.

Latest root actual partial pull:
\(432c98ec4d70d2dc8ba8886fcfde84dbbde07ae6\),
2026-12-07 06:41:52.509924 UTC. Both READMEs were unchanged. Work continues on the actual common-field assembly.
