# Comparing the two true northern phase densities on the material cylinder

Fix the R609 lock at the explicit R607 meridian. Write \(X=3\theta\), \(n=\sqrt{-k}\), \(c=(-M+n\sqrt W/w)/C\); reflection gives the other leg. Let \(\widehat g=X+U\) be the stored degree-256 northern characteristic of the R497 reference and \(H_0\) the original normalized 76-term northern label. For every shared physical negative time and real angle,
\[
 .966<
 \frac{(H'_{N,e}(g_e)\,\partial_Xg_e)^2}
      {(H'_0(\widehat g)\,\partial_X\widehat g)^2}
 <1.034 .
\]
Both derivatives of labels here use \(X\). The same ratio multiplies the phase-mean rows expressed in physical \(\theta\). The material coefficients paired against this density, its original discretization, and the scaled amplitude component of the phase covector require separate bounds.

**Derivative of the reference chart.** The signed cubic trial in [the chart certificate](2026-12-08-e68bc6c3-R596-two-physical-characteristic-charts.md) has residual \(R_b=\widehat g_\tau+3c_b\widehat g_X\), with \(\int\|R_b\|_{\infty,\mathbb R}<1.800271\,10^{-6}\). Use all the stored dyadic cubic controls, including their interior Bezier values. Evaluating their angular first derivatives by directed unnormalized 4096-point butterflies, and extending from an angular extremum by its second derivative, gives \(.542227<\widehat g_X<5.254634,\ |\widehat g_{XX}|<35.591\) throughout every chart element. The calculated integral of the positive Fourier-amplitude bounds for \(\widehat g_\tau\) and \(165\widehat g_X\), including a factor 47 for frequencies up to 256, is below 21991. [Directional calculation](r508_physical_material_integral/material_terminal_phase_chart_derivative.py) · [Run 48080092868, job 147525479925](https://github.com/Rogerhu12/math-research-public/actions/runs/48080092868)

On the original normalized strip .07158, \(|c_b|<510\) follows from the [R567/R575 strip enclosures](2026-12-08-e68bc6c3-R596-central-fourier-band.md), using \(-\Re C_b>.0312,\ |M_b|<2.816,\ |W_b|<8.67\). Consequently \(\int\|R_b\|_{.07158}<21991\cdot 10^9\). For \(N=726\), use Bernstein on the true degree-\(N\) partial sum. With \(t=\exp(-.07158)\), the value and derivative tails contribute at most
\[
 2\,t^N\left(2N+1+\frac{1}{1-t}\right)
   \frac{\int\|R_b\|_{.07158}}{1-t}.
\]
This bounds \(\int\|R_{b,X}\|\) after adding \(N\int\|R_b\|_{\mathbb R}\), without reciprocating a Fourier truncation of the curvature. Upon division by .542227 the bound is below .00246.

**Change of physical speed.** Extend each speed by zero onto the two nonshared turning slivers, and freeze its chart there. Each sliver has width below \(5\,10^{-12}\) by the [actual amplitude clock](2026-12-08-e68bc6c3-R607-explicit-control-and-turn-densities.md) and the original root tubes. Work at normalized angular width \(r=.007\), inside the original .002352 physical width. The scalar change is \(q=t-s+\xi d A_3\); the positive corrections vanish here. The quintic bounds on \((t,t_\tau,t_\theta,t_{\tau\theta},t_{\theta\theta})\) are taken directly from the preceding control-tangent certificate. For \(s\), using \(\|s\|_{H^1}<1.346\,10^{-13}\), the time integral of each first-jet supremum on this strip costs
\[
 [1.561(1+2\sum_{j=1}^{354}\cosh^2(jr))]^{1/2}\|s\|_{H^1};
\]
its two additional angular derivatives of first jets each cost at most 1062 times that quantity. The compact profile contributes with its own support length below .0142 and \(|d|,|d'|\le(7/2048)^2,7/2048\). For \(\gamma=\eta g+\xi d\) use \(|\eta|<8.449\,10^{-13},|\xi|<1.70\,10^{-7}\).

The exact increments of the mixed and angular physical Hessians are
\[
 \Delta M=(e^{-2\gamma}-1)M_b+
 \frac{e^{-2\gamma}}{w_b^2}(q_{\tau\theta}-u_bq_\theta-\gamma'(a_b+q_\theta)),\qquad
 \Delta C=(e^{-2\gamma}-1)(C_b+1)+
 \frac{e^{-2\gamma}}{w_b^2}(q_{\theta\theta}+u_bq_\tau+\gamma'(p_b+q_\tau)).
\]
Use \(\Delta W=2q-\Delta[(p^2+a^2)/w^2]\). The integrated increments in \(M,C,W\) are below \(1.67\,10^{-8},1.68\,10^{-8},3.68\,10^{-10}\). Both real-part floors \(-\Re C>.45\) hold on this strip from the R592 tube and the actual R609 comparison; the original R497 field also satisfies the same floor by its R608 change of less than .000010. On common negative time,
\(\int|\Delta n|\le2|\eta|45.458+2|\xi|.076398\) by the two directed original inverse-root integrals. Use \(|c|\le55\) on the nonshared intervals. Telescoping the two actual speeds yields \(\int\|\Delta c\|_r<1.29\,10^{-6}\).

The log-Jacobian satisfies
\[
  (\partial_\tau+3c_e\partial_X)\log(\widehat g_X/g_{e,X})
    =R_{b,X}/\widehat g_X+3\Delta c_X+
      3\Delta c\,\widehat g_{XX}/\widehat g_X .
\]
Its terminal value vanishes. Cauchy bounds \(|\Delta c_X|\) by its strip price over \(r\). The resulting log-ratio is below .00327 in absolute value. The position difference is at most \(1.800271\,10^{-6}+3(5.254634)\int\|\Delta c\|_r<2.22\,10^{-5}\).

**Actual output labels.** The [R596 common-anchor inclusions](2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md) certify the R592 real derivative interval \((.9926651,1.0073413)\) for \(h_{592}\) in \(H_{N,A}=h_{592}\circ H_0\). The affine readout at R607 has relative derivative within .000021 of one. For the subsequent northern endpoint transport the physical displacement on width .002352 is below \(1.392\,10^{-8}\). Applying Cauchy to its displacement gives a derivative cost below .000007 for the inverse transport. Add \(4.2\,10^{-8}\) to the position comparison in \(X\). Finally the exact new \(h_{609}\) has real derivative between .994111 and 1.005902. The original fixed coefficients give \(H'_0>.86290,\ |H''_0|<.184295\). Apply the log derivative bound to the shifted argument of \(H'_0\) and square after multiplying the chart and label factors. [R609 characteristic labels](../results/R609-analytic-characteristic-labels-at-the-explicit-physical-rotation-lock.md) · [Exact positive scalar reduction](r508_physical_material_integral/material_terminal_true_phase_density.py)
