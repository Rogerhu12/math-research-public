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


## Known center and the physical cut extension

For the known state compare \(v_b\) to \(v_b+t+\xi d_1A_3\), and use the genuine log metric increment \(\eta_tg+\xi d_1\), where \(16\eta_t\) is the corresponding signed parameter in \(t\). Subtract its actual first physical differential at R497, including both cap graphs. The three-coefficient representation of \(t\) and the same interval \(|\xi|\le1.84630601\,10^{-7}\) give the following rigorous quadratic allowances.

| Test | Complete physical orders | Physical orders \(47..354\) |
|---|---:|---:|
| Literal test 1 | \(4.834217\,10^{-16}\) | \(4.834178\,10^{-16}\) |
| Literal test 3 | \(4.755902\,10^{-16}\) | \(4.755690\,10^{-16}\) |

Run 48024404450, job 147333305369, recombined the five verified meridian coefficient files using their exact signed Bernstein weights. On each of the original quintic cells convert the two values, slopes and radial second derivatives to the six Bernstein controls, including the established slope-reconstruction error. Degree reduction by taking successive Bernstein differences gives bounds on the first radial derivative. With the physical cosine masses use the largest angular \(L^2\) norm over radial and control Bernstein indices for each of \(t,t_\tau,t_\theta,t_{\theta\theta},t_{\tau\theta}\). On the support of the known pulse add the separate derivatives using \(\|A_3\|_2<2.10,\|A_3'\|_2<.470,\|A_3''\|_2<1.490\). Outside this support its derivatives vanish. Split on both meshes, every R539 group and both edges of the enclosing pulse interval. Apply the three-component Taylor calculus at fixed time in angular \(L^2,L^1\) and integrate the corresponding measured test maxima. The middle groups retain their respective bounds on \(w,1/w,u\). On the two outer wings \(w<.209,\ |u|<2.4\) follows from the old polar upper radius, \(|u'|=|K|w^2\), and the fixed cut bounds; the certified lower exponential gives the local inverse radius. The two genuine chart increments are below \(5.591\,10^{-13},1.044\,10^{-12}\). Each free endpoint quadratic flux costs \(<3.42\,10^{-25}\) per unit height test.

All the scalar inputs have physical angular indices \(j\le 46\). Thus the first-variation \(L^\infty\) rows in the same positive product computation are bounded by \(\sqrt{93}\) times their angular \(L^2\) rows. The uniform bounds on the undifferentiated physical coefficients still apply. Using \(L^\infty\) on one differentiated factor and \(L^2\) on the other increases the positive quadratic \(L^1\) row by at most \(\sqrt{93}\) and bounds its \(L^2\) norm. The resulting complete bulk \(H^1\)-dual price is \(<2.440630\,10^{-15}\). Artifact 16149499903 contains 4119 triples of upper bounds on the time integrals of the squared angular \(L^2\) residuals, ordered as value, radial flux, angular flux; its SHA-256 is <code>314523224c6b86f698f433886bdd6fc6130f7946cf6e1d6f502d4d19b886cd41</code>. These triples can also be contracted with the positive local comparison form. [Known-center calculation](r508_physical_material_integral/r596_known_center_taylor.py)

The actual high extension \(H=\mathcal Lg_c\) has zero Dirichlet trace. From its R596 profile, for \(J\ge47\) one has the exact formula at either end
\[
 \|P_{\ge J}H\|_{H^1}^2
 = k\left(\frac4{63}+\frac{k^2}{495}\right)
   \sum_{j\ge J}\frac{|(g_c)_j|^2}{2\sqrt{1+9j^2}},\qquad k=1/64.
\]
Indeed the radial derivative has profile \(\phi'\) and the angular derivative and value have combined squared weight \(1+9j^2\). With \(\|g_c\|_{\mathcal A_{1.01}}\le c^2 A_e\), using 1 as an upper bound on the cosine mass, the two disjoint supports give \(\|H\|_{H^1}<4.245552\,10^{-17}\), and \(\|P_{\ge355}H\|_{H^1}<7.209267\,10^{-19}\).

For the change of the complete physical functional on adding \(H\) to the known center, integrate its scalar differential on the segment with fixed metric. The free-boundary radial flux cancels the variation of the original polar primitive, since \(H|_{\rm cut}=0\) and \(\partial_pP=-CJ\). The remaining volume differential has gradient matrix up to sign \(J\operatorname{cof}B\) and value coefficient up to sign \(w^2(2KJ+3FW^{-5/2})\). On the two supports \(W>4.35,\ |X|,|C|<3,\ |M|<1.18,\ w<.0184\). For the extra quintic \(c(\xi)\), its radial second derivative is bounded from its \(H^1\) norm by \(32/h_{\min}\) times the degree-four pointwise derivative estimate above (Markov on the actual intervals, \(h_{\min}>.00038439\)); the resulting normalized increment is \(<.0018\). Together with the two explicit R590 trials and the R596 high-lift slots this fits the stated root-to-cut inequalities on the supports. Using \(|K|<10\) and \(F=XC-M^2-KW\) in the value term, both coefficient norms are \(<.47\). The whole arbitrary physical \(H^1\)-dual change is therefore \(<1.995410\,10^{-17}\). Contracting separately the two support lengths \(<.000110816\) with their measured exterior test suprema gives complete test costs \(<8.304\,10^{-30},1.444\,10^{-30}\). For the high-projected versions they are \(<3.529\,10^{-42},4.248\,10^{-43}\). These variations concern the same fixed cut extension, with all intermediate angular indices retained.


## Value loading of the known quadratic remainder

For the same known state, the [strong determinant calculation](r508_physical_material_integral/r596_known_determinant_taylor.py) gives an alternative representation on all angular tests. Its body is a value load with \(L^2(d\tau\,d\theta/(2\pi))\) norm \(<1.207217\,10^{-14}\). The two original raw polar primitive remainder norms against an endpoint height test are \(<6.513855\,10^{-25},8.168473\,10^{-25}\). Thus on angular indices \(j\ge47,129,257\) respectively its full material \(H^1\)-dual norm is below \(8.561602\,10^{-17},3.119412\,10^{-17},1.565779\,10^{-17}\).

On each original quintic take two successive differences of all six Bernstein coefficients to obtain the true radial second derivative, with scale \(20/\Delta\tau^2\). Include both endpoint slope and curvature identification radii before forming the second differences. The supremum and angular \(L^2\) norms of each of the six actual material jets are integrated using the 96 original coefficient groups and both outer radius bounds. On the segment in the low field \(h=t+\xi d_1A_3\) and radial log metric \(\gamma\), propagate four bounds per factor: its sup norm, directional first derivative in sup and \(L^2\), and half its second derivative in \(L^2\). In a product charge the smaller of the two sup-times-\(L^2\) first-derivative products. Directly differentiate
\[
 w_b^2 e^{2s\gamma}(X_s C_s-M_s^2-K_s W_s)W_s^{-3/2}.
\]
For example \(X_s+1=e^{-2s\gamma}(X_b+1+s(\nabla^2_{g_b}h)_{ss}-s\gamma'(p_b+s h_\tau)/w_b^2)\), and \(K_s=e^{-2s\gamma}(K_b-s\gamma''/w_b^2)\). Bound the zero-order determinant by the small R497 residual plus the pathwise first variation. This preserves the affine dependence on \(h_{\tau\tau}\). The original caps have a primitive equal, up to orientation, to \(P(p_{\rm ann})-P(p_{\rm cap})\); price both terms with their own measured endpoint slopes, the full polar derivative and the scale. A value on the selected angular band costs \(1/\sqrt{1+9j^2}\); an endpoint load costs \(1.000008/(1+9j^2)^{1/4}\).

Artifact 16151654871, run 48029240220, job 147349666141, stores the 4119 upper integrals of squared body \(L^2_\theta\) values plus the two cut radii in known-strong-value.npz, SHA-256 <code>53604ccb3bad8235353e1230272129eb63e1d83cb64d7fca95741ca3be6a4716</code>. On a local comparison form the projected high band may use each integral divided by its corresponding value-plus-angular-energy weight. The known Cartan flux estimate above provides the separate low-test option. Both represent the same ordinary Taylor remainder; the backward remainder from \(y\) is independent. [Full computation](https://github.com/Rogerhu12/math-research-public/actions/runs/48029240220)
