# A first-order meridional weak formula at two free polar cuts

Use the positive material shooting sign \(+w^2FJ\) of R590 and R596. Put \(r=\sqrt{2v}\), \(p=v_\tau\), \(a=v_\theta\), \(u=w_\tau/w\), \(W=r^2-(p^2+a^2)/w^2>0\), \(J=W^{-3/2}\), and \(Q=w^2r^2-a^2=w^2W+p^2\). The two cuts are ordered from south to north. All angular integrals use \(d\theta/(2\pi)\); brackets denote the north trace minus the south trace. Define
\[
 P=\frac{p(w^2-a_\theta)/Q-u}{\sqrt W},\qquad
 A=\frac{p(p_\theta-ua)}{Q\sqrt W}+\frac{w^2a\sqrt W}{r^2Q},\qquad
 V=\frac{w^2\sqrt W}{r^4}-\frac{pP+aA}{r^2}.
\]
For every material \(H^1\) test \(\varphi\) the exact bulk identity is
\[
 \int w^2FJ\,\varphi=\int(P\varphi_\tau+A\varphi_\theta+V\varphi)
             -\left[\int P\varphi\,\frac{d\theta}{2\pi}\right].
\]
Moreover \(\partial_pP=-CJ\), where \(C=(a_\theta+up)/w^2-1\). Adding the two original signed polar primitive rows therefore replaces \(P(p)\) in the displayed boundary bracket by \(P(p_{\rm cap})\). Here \(p_{\rm cap}\) is the actual polar response for the given Dirichlet trace, expressed in the increasing material \(\tau\) orientation. This equality includes the constant angular mode. A metric variation at the northern cut also varies its response. The original frozen exterior column and two scalar gauges retain their given actions.

To prove the identity use the metric \(\gamma=(w^2(d\tau^2+d\theta^2)-dr^2)/r^2\). Its coframe is \(e^1=f\,d\tau,\ e^2=b\,d\theta+c\,d\tau\), with
\[
 f=\frac{w^2\sqrt W}{r\sqrt Q},\quad b=\frac{\sqrt Q}{r^2},
 \quad c=-\frac{pa}{r^2\sqrt Q}.
\]
For the orientation \(d\tau\wedge d\theta\) the connection equations \(de^1=-\Omega\wedge e^2,\ de^2=\Omega\wedge e^1\) give
\(\Omega_\theta=(c_\theta-b_\tau)/f,\ \Omega_\tau=(f_\theta+c\Omega_\theta)/b\). Differentiating the coframe expressions with \(a_\tau=p_\theta\) gives \(\Omega_\theta=rP,\ \Omega_\tau=-rA\); the terms multiplying \(a_\theta\) in \(A\) cancel by \(Q=w^2W+p^2\). The curvature equation is \(d\Omega=K_\gamma fb\,d\tau\wedge d\theta\). Insert the original Gauss identity \(r w^2FJ=(1-K_\gamma)fb\) and integrate \(d\Omega\) against \(\varphi/r\). The derivative of \(1/r\) supplies the second term of \(V\). The only radial boundary flux is the displayed bracket. For piecewise smooth inputs with continuous \(p,a,a_\theta\) the interior traces of \(P\) agree. Approximation in \(H^1\) extends the test class to continuous, elementwise polynomial waves even when their radial derivative has jumps.

In particular there is an exact reverse Taylor formula along any admissible segment of scalars and radial log metrics with \(r,W>0\) whose end traces stay in the complete nonlinear polar graph domain. Differentiate the three displayed coefficients and the two response-dependent boundary brackets twice along the segment, and integrate with the reverse Taylor weight. The interior coefficients depend affinely on \(v_{\tau\theta},v_{\theta\theta}\); their other arguments are only \(v,p,a,w,u\). No second radial derivative of either the scalar or the log metric occurs. For a degree-138 low displacement \(y\) one has \(\|y_{\tau\theta}\|_2\le138\|y_\tau\|_2\) and \(\|y_{\theta\theta}\|_2\le138\|y_\theta\|_2\). With a bounded test and bounded first derivatives these estimates permit products of two first variations to be integrated by Cauchy–Schwarz. The two original response-dependent trace variations must still be included. A numerical enclosure of these directional Taylor integrals is a separate step.


## Measured reverse Taylor remainder of the unknown low displacement

At the R596 root use the known quintics \(t=h_0+\xi h_1+c(\xi)\) and the same actual high cut extension at the two ends of the comparison. Keep \(\xi\) fixed. The joint material norm of \(y=z-t\) and its two parameter differences is \(Y<3.265\,10^{-12}\), by the [signed posterior](2026-12-08-e68bc6c3-R596-centered-meridian-posterior.md). Expand the positive physical functional at the true state, backwards to the state with \(t\), including its scale direction. For unnormalized tests 1 and 3 the absolute remainders are

| Physical test | Test 1 | Test 3 |
|---|---:|---:|
| All 355 modes | \(4.739287\,10^{-17}\) | \(4.664159\,10^{-17}\) |
| Modes \(47..354\) | \(4.731085\,10^{-17}\) | \(4.633528\,10^{-17}\) |

The signed expansion of the known state from R497 and the original linear source remain separate. An inverse applied to the full reverse expansion restores \(y\) in the full low field and its parameter coordinates.

Write \(R=2v,\ p_1=p/w,\ a_1=a/w,\ C_1=a_\theta/w^2,\ D_1=p_\theta/w^2,\ S=R-a_1^2,\ W=S-p_1^2\). The expressions implemented are
\[
P=W^{-1/2}(wp_1(1-C_1)/S-u),\quad
A=W^{-1/2}p_1(wD_1-ua_1)/S+wa_1\sqrt W/(RS),
\quad V=w^2\sqrt W/R^2-w(p_1P+a_1A)/R.
\]
For a coefficient \(B\) record \((\sup|B|,\|\dot B\|_2/Y,\|\ddot B/2\|_1/Y^2)\) along the scalar/log-metric segment. Multiplication is bounded by convolution of these three rows through degree two. For a twice differentiable scalar function use the bounds on its first derivative and half its second derivative. For example, the first variation of \(a_\theta/w^2\) has \(L^2/Y\) bound \(138/w_{\min}^2+2\sup|C_1|(1.235/16)\sqrt L\); the last row has bound \(2(1.235/16)\sqrt L\,138/w_{\min}^2+2\sup|C_1|(1.235/16)^2L\). Here \(L\) is interval length, \(\dot{\log w}=g\,\delta\eta,\ |\delta\eta|\le Y/16\); \(|g|\le1.235,\ |g'|\le24.2\).

On the compact interval \([4.29,7.11]\) the [R539 groups](2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json), including the R590 enlargement on group 56, give \(1/w<1.112,\ |u|<.82\). Use \(W>.628,\ |p_1|<1.514,\ |a_1|<.515,\ |C_1|<10.1,\ |D_1|<2\). The last two follow by adding the connection terms \(up_1/w,ua_1/w\) to the actual orthonormal Hessian bounds. On the entire interval take \(1/w<103,\ w<1.726,\ W>.567,\ R<10.1\). The crude \(|u|<362\) follows by integrating \(u'=-K w^2\) from a cut with \(|u|\le1.001\), using \(|K|<10\) on length \(<11.971\); this gives \(|C_1|<59000,\ |D_1|<20000\) there. The [common input boxes](2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md) include the actual field. For the other endpoint of the segment use the explicit six-jet bounds on \(h_0+\xi h_1\) in R590. The additional quintics \(c\) satisfy \(\|c\|_{H^1}<7.704\,10^{-16}\). For each of their degree-four radial derivatives the Legendre endpoint inequality gives \(\|c_\tau\|_\infty\le5\sqrt{93}\|c\|_{H^1}/\sqrt{h_{\min}}\) and its first angular derivative costs at most another factor 138. The actual smallest radial cell exceeds .00038439546; already \(h_{\min}>10^{-12}\) leaves room in the displayed coefficients. The value and two angular derivatives are bounded by the angular finite sums and radial point trace. These same bounds hold on the intervening scalar/log-metric segment with the original small exponential factors.

At each cut, \(\|y(\tau_e)\|_{H^{1/2}}\le1.000008Y\). Thus the pointwise \(y,y_\theta,y_{\theta\theta}\) bounds are \(6.451\,10^{-12},2.630\,10^{-10},2.594\,10^{-8}\). The normalized nonconstant shape costs at most
\[
 (1.000008Y)\left(2\sum_{j=1}^{46}
 \frac{(3j)^4\,1.01^{2j}}{\sqrt{1+9j^2}}\right)^{1/2}/(w^2r_*|d_0|).
\]
Together with the mean direction it is below \(e=.0000541,.000302\). The actual scale variation is \(<2.53\,10^{-13}\). In the R597 scale identity the transported shape change is bounded by \(e^{2|\delta\gamma|}e+(e^{2|\delta\gamma|}-1)T<.0005\), and the transported mean satisfies the same chart limit. This checks the fixed chart even on the northern anisotropic direction. In the R597 expansion the linear normalized slope is bounded by \(2|\delta\gamma|\,1.76+.529(e+2|\delta\gamma|T)+1.005(e+2|\delta\gamma|M)<6.1e\), where \(T<.001182,M<.501\). The scale remainder is below \(46e^2\): use the fixed-chart \(8.01\) with those two transported increments, the linear coefficients .529 and 1.005 and \(e^{2|\delta\gamma|}-1-2|\delta\gamma|\le2.001|\delta\gamma|^2\). Both slope prices are in units \(w^2r_*|d_0|\). In the cut flux use the linearized cap slope, then restore its remainder using the exact partial derivative \(-CJ\). The cap data give \(W>4.01,\ |C|<2.3,\ |p_1|<.10,\ |a_1|<.002,\ |C_1|<16\) on that short segment (the perturbation of \(C\) is below .01). This puts \(|CJ|<1\). The combined cut contributions for the two complete tests are \(<1.332\,10^{-20},2.798\,10^{-21}\).

The [test observer](r508_physical_material_integral/r596_reverse_taylor_tests.py) converts the 4119 exact degree-six pieces to Bernstein coefficients, bounds both first derivatives and keeps the physical endpoint values. Full and projected tests are evaluated separately. Run 48020252356, artifact 16148339273 stores the cell bounds, SHA-256 <code>f67d2a3e6cb801c711f255aabfc5f17cb76dcb28b9d027e54ab23ca872c33f34</code>. The [rational majorant](r508_physical_material_integral/r596_first_jet_taylor.py) contracts the three volume coefficients with the corresponding measured test suprema and adds both free endpoints. Run 48022191876, job 147325772832 checks the actual 19601-cell clock, the two test projections and all four totals.
