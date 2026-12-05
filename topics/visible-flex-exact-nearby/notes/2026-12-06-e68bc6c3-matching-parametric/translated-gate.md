# A translated annular comparison on a continuous R422 parameter strip

For the true R422 positive metric at \(t=0,\ 0\le s\le1/16\), write \(z=y-.005s\). On the whole closed interval
\[
 .6032064861910349\le z\le .6284977435660741
\]
there are R403 trial fields whose two true signed numerators exceed \(1.00124\,10^{-9}\) at every angle and whose \(A-W>.13693924\). The endpoints designate the binary64 numbers named by their shortest decimal representations. This covers the full trailing transition of the delayed bump. A common piecewise affine correction \(d(z)\) to the weight magnitude vanishes at the right and costs \(1.06496243374763293071119\,10^{-7}\) at the left. Root and polar overlaps still require separate estimates.

## Actual metric and selected trial

Fix \(e\in[-1.3\,10^{-7},1.3\,10^{-7}]\). Integrate the exact R395 rim with amplitude \(P_0(s)+e\), where \(P_0\) is the low-frequency cubic in the companion low-face-amplitude proof. Every enclosure holds at every constant \(e\) in the interval. Substitution \(e=A_0(s)-P_0(s)\) for each \(s\) yields the actual regular metric without differentiating its unknown amplitude error.

Select the three R431 inner trials at \(s=-1/8,0,1/8\). At the physical coordinate \(y=z+.005s\), resample the Fourier data by quintic Hermite interpolation of \(U,U_y,U_{yy}\) and cubic Hermite interpolation of the mean. Use 72 common material nodes and the union of 1066 shifted knots of the continuous piecewise affine weights. Preserve their original slopes between knots. Interpolate all trial fields quadratically in \(s\). These selected binary64 data define the comparison fields. Subsequent certification uses the exact R403 binary64 decoding and polynomial interval algebra.

For actual geometry let \(v=a_y,\ c=v_y\) and let subscript \(k\) denote a fixed-\(y\) normalized parameter derivative divided by \(k!\). The fixed-\(e\) metric-jet equations of the cubic enclosure apply. The moving normalized third derivative of the circumference is
\[
 a^\sharp_3=a_3+.005v_2+\tfrac{.005^2}2c_1+\tfrac{.005^3}6c_{y,0}.
\]
The formula for \(v_3^\sharp\) replaces \(v_2,c_1,c_{y,0}\) by \(c_2,c_{y,1},c_{yy,0}\). Throughout this strip \(y>.603\), the leading pulse has ended and the floor equals .025. Thus \(K=.025+(P_0(s)+e)J(5.3(z-.0196))\), with third normalized derivative bounded by \(|P_{0,3}|\). The \(K_y\) bound is \(5.31|P_{0,3}|\) since \(|J'|\le1\). On each closed radial cell the first-exit and radial Taylor bounds enclose all four quantities. Three R395 metric tables at \(s=0,1/32,1/16\) cover the full interval of \(e\).

## Continuous residual and common correction

Put \(D=K+B^2,\ Z_\sigma=A+\sigma W\), with \(\sigma=\pm1\). At fixed \(s\), \(\partial_y=\partial_z\). The two R403 signed numerators are
\[
 N_\sigma=\sigma[Z_\sigma(vD+aD_y)-aD(A_y+\sigma W_y)-Z_\sigma^2(B_\theta+vZ_\sigma)].
\]
In \(\zeta=32s-1\) every true metric field is the quadratic through the three parameter nodes plus error at most 1.25 times the largest nodal remainder plus \(.385(1/32)^3\) times its normalized third derivative bound. The Lebesgue function is at most 1.25 and \(\max|\zeta^3-\zeta|=2/(3\sqrt3)\). Keep the coefficient norms of every factor separately by parameter degree and use convolution for products. Propagate the nodal and Taylor remainder errors by the full product inequality. At fixed angular and radial coordinates, the quadratic through the three numerator polynomials is bounded below by the smallest of their Bernstein controls \(f_-,\,2f_0-(f_-+f_+)/2,\,f_+\). R403 bounds the entire angular/radial polynomials on the closed leaf. To control the portion of the polynomial of degree at least three, multiply the norm of its cubic coefficient by .385, its quartic coefficient by .25, and higher coefficient norms by one. Indeed the interpolant of an odd monomial is \(\zeta\) and of an even positive-degree monomial is \(\zeta^2\). This gives the common lower bound \(L\) for both true signed residuals and an analogous bound for \(A-W\).

Direct expansion with \(W_{\rm new}=W+d\) gives
\[
 N_{\sigma,\rm new}-N_\sigma
 =-aD d'+(vD+aD_y-2Z_\sigma B_\theta-3vZ_\sigma^2)d
 -\sigma(B_\theta+3vZ_\sigma)d^2-vd^3 .
\]
For upper bounds \(B_1,B_2,B_3\) on the three coefficient magnitudes let \(B=B_1+.01B_2+.0001B_3\). The separately certified positive factors give \(\alpha=\underline a\,\underline K\le aD\). Working backwards through a leaf of width \(h\), choose the left value of \(d\) above
\[
 [\alpha d_r+h\max(0,10^{-9}-L)]/[\alpha-hB].
\]
The verifier checks positive denominator and \(0\le d_r\le d_l<.01\), then checks the actual lower bound \(L+\alpha(d_l-d_r)/h-Bd_l>0\). This last step uses decimal outward fixed-point arithmetic, \(10^{-13}\) pads on converted bounds, and \(10^{-15}\) upward endpoint rounding. All 996 leaves match exactly at their endpoints with both one-sided slope inequalities.

## Reproduction

Use Node v24.22.3. In a work directory WORK, generate the R431 inner trials by running its select.mjs with arguments inner WORK 0 0, inner WORK/raw-m 0 -.125, and inner WORK/raw-p 0 .125. In this note's directory run the following with WORK set to that directory.

~~~sh
node translated-annulus-trial.mjs "$WORK" "$WORK/translated-annulus.json.gz"
node annulus-geometry.mjs .03125 .03125 "$WORK/trans-geometry.json" translated
node run-gate.mjs "$WORK"
node gate-geometry-guard.mjs "$WORK" "$WORK/trans-geometry.json"
node gate-budget.mjs "$WORK" 93 922 "$WORK/translated-gate-weights.json"
~~~

Generating intervals 93 through 921 are consecutive. Of the 829 intervals, 167 split once, giving 996 certified leaves. The independent factor guard verifies \(a>1.01355,\ K>.02499999989\) on every leaf. The companion JSON records the inputs, serially concatenated shard digest (numeric generating-index order), final fixed-point endpoints and weight digest. Other JavaScript runtimes can select different trials.
