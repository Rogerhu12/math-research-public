# Exact analytic labels after a true phase reset

This is a quantitative recovery lemma for a new actual field in the [R605 common nonlinear domain](../results/R605-a-common-nonlinear-domain-and-full-joint-hessian-for-both-true-feet.md). It uses the original R596 analytic labels as fixed reference coordinates, the complete middle/root velocity estimates, and the uniform infinite-tail estimate already proved in [R561](../results/R561-analytic-characteristic-coordinates-at-the-nonlinear-meridional-rotation-root.md). No finite Fourier head or old characteristic computation is repeated.

Assume the true field, metric and moving roots satisfy the R603/R605 domain hypotheses, with the [seven acoustic jets](2026-12-08-e68bc6c3-R605-seven-acoustic-jets.md) used for velocity. Assume its complete weighted displacement below is at most \(10^{-5}\). After the [actual phase reset](2026-12-08-e68bc6c3-R605-explicit-phase-reset-budget.md), require the true return rotation to be exactly \(\alpha=(-1114+3\sqrt3)/1693\), and the true two-foot residual difference on the common reference southern label strip of width .00021 to be at most \(2\,10^{-13}\). Then both exact analytic labels can be recovered. The extra conjugacy \(h(0)=0\) has
\[
 \rho_h>.0000948,\qquad
 \|h'-1\|_{\rho_h}<.0011,\qquad
 \inf_{\mathbb R}h'>.9989,\qquad
 \|h-\operatorname{Id}\|_{\rho_h}<1.126\,10^{-7}.
\]
The actual directed radius is greater than .00009484570375. These are explicit input gates for an actual candidate. They do not assert that its Newton residual or its full inverse has already met those gates.

## Fixed reference label coordinate

Use normalized physical angle \(X=3\theta\). Write \(H_{N,A}=h_A\circ H_0\) for the original exact northern label of the common R596 anchor. The [R592 label bounds](../results/R592-analytic-characteristic-coordinates-at-the-forty-seven-mode-rotation-root.md), included at the same field by the common-anchor record, give
\[
 |h_A'|<1.042496\quad (|\Im u|<.00401975552),\qquad
 |H_0'|<1.138\quad (|\Im X|\le .034).
\]
Consequently \(M=1.042496(1.138)=1.186360448\) bounds \(|H_{N,A}'|\) on width .0035. Indeed \(1.138(.0035)=.003983<.00401975552\). Its real derivative is bounded below by
\[
 m_{\rm real}=\frac{.87443078(.739814705)}{.919527625130}
 >.703531608914 .
\]
Reality of the derivative makes the odd Taylor terms purely imaginary along a vertical segment. Cauchy's estimate therefore gives, for \(r=.00039,\ R_w=.0035\),
\[
 \Re H_{N,A}'(X)\ge m_{\rm real}
 -M\,\frac{(r/R_w)^2}{1-(r/R_w)^2}
 >.6886161753>.688=:m .
\]
A lift with positive real derivative is injective on this convex strip; its two horizontal boundaries have imaginary parts of absolute value at least \(mr\). Periodicity and degree one give its inverse on \(|\Im Z|<mr=.00026832\), with \(|(H_{N,A}^{-1})'|\le1/m\).

For each sign use the fixed anchor first integral
\[
 Z_\sigma(t,\theta)=H_{N,A}(F_{\sigma,A}(t,\theta)).
\]
Here \(F_{\sigma,A}\) is the actual anchor north foot, and all normalized-angle conversions are included. At the south, \(Z_\sigma=H_{S,A}+\sigma\pi\alpha\). At the north it is \(H_{N,A}\). The change between the two initial charts is exactly a real translation.

Take the common velocity strip \(R=.00026\). Its northern physical image has width at most \(R/m<.000377907\). The complete anchor trajectory stays in
\[
 |\Im X|\le2.633590007(2.57)R/m<.002557798<.0027.
\]
Thus the already proved middle and four root/shoulder velocity tables apply. In this coordinate the true velocity is
\[
 \Omega_\sigma=(Z_\sigma)_\theta(\beta_{\sigma,p}-\beta_{\sigma,A}).
\]
The middle weights already include \(H_{N,A}'\). Multiplying the two old bare-root weights by \(M\) gives values below 20.507741 and 8.020223, both less than the original chosen root weight 22. Hence the complete R605 first and second prices \(A_i,A_{ij}\) apply unchanged. The scalar slot uses the seven acoustic jets; the full Gauss strong norm retains its independent \(ss\) requirement.

## One common residual strip for both feet

Let \(\Phi_\sigma\) be the true \(\Omega_\sigma\) flow from south to north. On the complete time interval use its actual positive weighted displacement budget
\[
 D=\int\|\Omega_\sigma(t,\cdot)\|_R\,dt\le10^{-5}
\]
for either sign, or any common upper bound provided by the full local tables. The inverse flow has the same displacement budget.

Write the candidate northern label as
\[
 S_N\circ H_{N,A},\qquad S_N(u)=u+\kappa_N(u),
 \qquad \kappa_N=k_N\circ H_{N,A}^{-1}.
\]
The bound \(\|k_{N,X}'\|\le.01\) on the required physical strip gives \(\|\kappa_N'\|<.014535<.015\). Thus \(\Re S_N'>.985\) and \(|S_N'|<1.015\). Let the candidate southern label be \(S_S\circ H_{S,A}\), with \(S_S(\zeta)=\zeta+\kappa_S(\zeta)\). Both increments are functions on their fixed anchor charts, so they depend affinely on their label variables.

Use \(r_1=.00023,\ r_0=.00021\) and moving strips \(r_j+E(t)\), where the used budget plus the remaining budget is at most \(D\). The future-flow Cauchy reserve is \(R-D-r_1=.00002\), giving a future-flow derivative at most 1.5. Including \(S_N'\), the complete terminal derivative is less than 1.5225 and can be bounded by 1.53. The same transport differentiation used in R605 therefore gives
\[
 V_i\le K_i+1.53A_i,\qquad
 H_{ij}\le1.53A_{ij}
 +\frac{A_iV_j+A_jV_i}{.00002}.
\]
Here \(K_i\) is the northern terminal-label direction norm on the required larger chart. The affine southern label adds its first derivative and no second derivative. All field, root, metric, control and northern-label mixed terms remain in this formula.

On the *same* southern reference variable \(\zeta\), define
\[
 e_\sigma(\zeta)=
 S_N\bigl(\Phi_\sigma(\zeta+\sigma\pi\alpha)\bigr)
 -S_S(\zeta)-\sigma\pi\alpha.
\]
This common-strip definition is needed when subtracting the two residuals; two unrelated physical input estimates cannot simply be subtracted after an uncontrolled inverse.

The true return in the candidate northern label is
\[
 P=S_N\circ\Phi_+\circ R_{2\pi\alpha}
       \circ\Phi_-^{-1}\circ S_N^{-1}.
\]
For an input strip \(\rho=.00019\), the inverse image under \(S_N\), followed by the negative inverse flow, has ordinate at most
\[
 \rho/.985+D<.000202893402<r_0.
\]
If \(\zeta(u)=\Phi_-^{-1}(S_N^{-1}u)+\pi\alpha\), exact substitution yields
\[
 P(u)-u-2\pi\alpha
 =(e_+-e_-)(\zeta(u)).
\]
The southern label cancels identically. Hence the stipulated common-strip residual bound gives the full complex return error \(\epsilon=2\,10^{-13}\) on \(\rho\). This error is evaluated after the true control reset, with that control's scalar, metric and Gauss costs already charged.

## Starting the uniform Newton tail directly

Use the previously proved uniform bounds
\[
 \sqrt{S_0(\sigma)}\le c_0/\sigma,\quad
 \sqrt{S_1(\sigma)}\le C/\sigma^2,\qquad
 c_0=6.68,\ C=11.56 .
\]
At each step solve the complete circle cohomological equation. The value and derivative fees satisfy \(v\le c_0\epsilon/\sigma,\ d\le C\epsilon/\sigma^2\). The actual fixed rotation, rather than an openness assertion about a Diophantine set, gives \(|\bar a|\le d\epsilon\); the new error is at most \(2d\epsilon\). The analytic width cost is \(\sigma+v+\epsilon\).

Choose the first loss \(\sigma=\rho/4=.0000475\), then halve it. For
\[
 q=8C\epsilon/\sigma^2<.008197674
\]
the next scalar is at most \(q^2\). In particular \(q<.01\), and the inverse-lift requirements hold at the first and every subsequent step. Summing the entire infinite sequence gives
\[
 d_{\rm sum}\le\frac{q}{8(1-q)}<.001033179,\qquad
 M_h\le e^{d_{\rm sum}}<1.001033713 .
\]
The total width cost is bounded by
\[
 2\sigma+\frac{2\sigma^2q}{8C}
       +2\frac{c_0}{8C}q\sigma
 <.000095056253032.
\]
Dividing the remaining radius by \(M_h\) gives
\[
 \frac{\rho-\text{cost}}{M_h}>.00009484570375.
\]
The derivative product gives the stated lower real derivative; the complex difference from one is at most \(M_h-1\). Finally \(\sum v_j\le2(c_0/(8C))q\sigma\); normalization by one real translation doubles this value at most, yielding \(1.126\,10^{-7}\). Real derivative consequences include \(|h''|<11.604\) and \(|h'''|<244800\), by Cauchy on \(h'-1\).

The exact new labels are
\[
 H_N^{\rm new}=h\circ S_N\circ H_{N,A},\qquad
 H_S^{\rm new}=H_N^{\rm new}\circ f_+-\pi\alpha.
\]
The conjugacy equation for the full return gives the negative-foot equation exactly as well. The normalized conjugacy is unique by irrationality. In the original reflection class it has the corresponding odd symmetry.

The northern label is analytic on physical \(X\)-width .000079: the last conjugacy input has ordinate below .000094512476. The southern label is analytic on reference \(\zeta\)-width .00008, since \(1.015(.00008+D)=.00009135<.0000948\). The previous complete southern reference derivative bound gives physical \(X\)-width .000022 for it; the reference image width there is below .000078815634.

For iteration there must also be room in the label derivative ball. If the old physical northern increment satisfies \(\|k_N'\|\le.0085\), then
\[
 \|(H_N^{\rm new}-H_{N,A})'\|
 \le .0085+(M+.0085)(M_h-1)
 <.009735143<.01 .
\]
If only the original .01 bound is available, this last return-to-ball statement is not asserted. These derivative statements hold on the newly recovered domains. The original larger strip is not recovered, so an iteration must separately budget its accumulated strip losses. Likewise the proof supplies no new uniform full finite/high inverse; that remains an independent equation-level requirement.

[Q160 consumer](2026-12-08-e68bc6c3-R605-new-analytic-labels.mjs) · [Directed receipt](2026-12-08-e68bc6c3-R605-new-analytic-labels-receipt.json). The consumer pins its original inputs and executes only the new domain and infinite-tail arithmetic.
