# R438. A continuous two-pulse strip from the moving annulus to the regular pole

For every R422 metric with \(t=0,\ 0\le s\le1/16\), upper and lower elliptic comparison trials extend from the physical circle \(y=.6032064861910349+.005s\) through the regular positive pole. The nonconstant-curvature portion uses the previously certified translated-gate trial. At its left circle an additional scalar R403 weight of at most .000174325 suffices. On the entire constant-curvature annular portion the corrected trial has signed Gauss numerators greater than \(1.00144\,10^{-10}\) and \(A-W>.13365\). This comparison starts inside the cap. Passing from the boundary of the full positive disk through the missing inner portion is a separate problem.

Use the actual sphere translation \(w=y-(L_s-L_0)\), the harmonic extension \(H\), and the new pole parameter from the companion pole-shift and harmonic-outer proofs. The interface \(w_b\) always lies above .62837. Let \(\kappa=.025\), \(v=a_y\), and put \(R=a/(1-v)\). On \([.62837,1.489060476292595]\) the true metric exactly equals the translated center metric, and R431 has already established strict signed numerators for its two center trials. We only need to pay for changing the potential by \(H\) and changing the scalar weight.

## Harmonic residual on the full annulus

Write \(Z=A+\sigma W_0\) with the original center weight \(W_0\), and use its original \(B\). The unsigned numerator is
\[
 F(Z,B)=Z[v(\kappa+B^2)+2aBB_y]-a(\kappa+B^2)Z_y-Z^2 B_\theta-vZ^3 .
\]
Let \(\eta=H_y/a,\ \beta=H_\theta/a^2\). Since \(H\) is harmonic, \(a\eta_y+\beta_\theta+2v\eta=0\). Expanding and using this identity gives exactly
\[
\begin{aligned}
 F(Z+\eta,B+\beta)-F(Z,B)
={}&3v(\kappa-Z^2)\eta+[\kappa-(Z+\eta)^2]\beta_\theta\\
 &+\eta(vB^2+2aBB_y)-aB^2\eta_y\\
 &+(Z+\eta)[vT+2a(B\beta_y+B_y\beta+\beta\beta_y)]\\
 &-aT(Z_y+\eta_y)-(2Z\eta+\eta^2)B_\theta-3vZ\eta^2-v\eta^3 ,
 \quad T=2B\beta+\beta^2 .
\end{aligned}
\]
The same absolute bound \(E\) on this difference applies to either signed numerator. On a whole leaf, use the bounds for the selected coefficients \(c_n\) from harmonic-boundary-receipt.json. Set \(b_n=n|c_n|(R/R_b)^n/a^2\), where \(R_b=a_b/(1-v_b)\). Then \(|\eta|,|\beta|\le\sum b_n\), \(|\beta_\theta|\le\sum n b_n\), and \(|\eta_y|,|\beta_y|\le\sum |n+2v|b_n/a\). These follow by differentiating \(R^n\) exactly. Enclose the center fields from their original quintic Hermite coefficients on each full radial leaf. In particular \(Z-\sqrt\kappa\) is enclosed before estimating either difference of squares in the displayed identity.

## Weight and strict inequalities

Let \(\rho=1/(\sqrt\kappa\,a^2)\), \(p=p(w)\ge0\), and add \(d=\rho p\) to the unsigned weight, so \(Z+\eta\) acquires the correction \(\sigma d\). Write \(z=Z+\eta,\ b=B+\beta,\ D=\kappa+b^2\). The resulting change to the signed numerator is
\[
 -aD\rho p'+\rho\,[2ab b_y-2z b_\theta+3v(D-z^2)]p
 -\sigma(b_\theta+3vz)\rho^2 p^2-v\rho^3p^3 .
\]
Here \(\rho'/\rho=-2v/a\). This cancellation prevents the round spherical background from acting as a forcing when \(p\) is constant. The source encloses the three coefficient magnitudes by \(B_1,B_2,B_3\), takes \(\alpha=\sqrt\kappa/a\le aD\rho\), and works backwards from \(p=0\) at the right endpoint. For a closed leaf of width \(h\) and right value \(p_r\), it chooses a local cap \(M\le .001\), sets \(B=B_1+B_2M+B_3M^2\), and rounds the proposed left endpoint above
\[
 \frac{\alpha_{\rm low} p_r+h(E+10^{-10})}{\alpha_{\rm low}-hB}.
\]
The program checks the positive denominator, raises the cap locally until \(0\le p_r\le p_l\le M\), and directly verifies \(\alpha_{\rm low}(p_l-p_r)/h-Bp_l-E>0\) and strict admissibility. All computations after the R403 metric polynomial bound use R395 outward decimal intervals. The scalar profile is continuous and affine between consecutive exact binary64 endpoints. Both one-sided inequalities hold wherever its slope changes.

The union of all actual center weight and Hermite knots gives 1209 leaves. The minimum corrected signed lower bound is greater than \(1.00144\,10^{-10}\), the minimum \(A-W\) exceeds .13365, and the maximum extra physical weight \(\rho p\) is below \(1.88149\,10^{-5}\). The companion small receipt gives exact fixed-point integers at scale \(10^{30}\).

## Both ends

The harmonic-outer proof gives strict comparison with the true polar solution on the two R431 polar circles even after the angular perturbation. The extra nonnegative weight only increases the signed gain between them. Thus the perturbed annular barriers extend to the genuine regular pole.

At the moving gate interface the angular traces agree after an additive scalar. Harmonic-boundary bounds the remaining signed normal jump, including the original weight difference, by \(7.28563\,10^{-7}\). Adding the annulus cost gives less than .000019544. Feed that common constant into the right-weight-transfer proof for the two true signed gate numerators. Since the gate transfer is bounded by \(1.064963\,10^{-7}+8.91415u\), the additional weight at its left endpoint is less than .000174325. The corner derivative has the correct weak sign in both comparisons. Together these facts give the entire asserted outer domain for the same parameter \(s\).

## Reproduction

Generate the R431 center trial and center metric table, and the translated-gate trial and geometry from their pinned sources. Run the companion boundary, polar, and gate checks. The single remaining scalar program verifies every exterior leaf.

~~~sh
node harmonic-annulus.mjs "$WORK/inner.json.gz" "$WORK/metric-table.json" harmonic-boundary-receipt.json "$WORK/harmonic-sphere-weights.json"
node gate-budget.mjs "$WORK" 93 922 "$WORK/gate-incoming-weights.json" .001
~~~

The expected center trial has uncompressed SHA256 2d1d84d9edb938d6bc166e63bcbbfdeee763eb04dd170ffc3b71c4273694a63d. The selected positive metric and the trial inputs are those of R431. No comparison numerator from an unchecked perturbed grid is used as an input.

The proof sources and exact small receipts are in [the parameter verification directory](../notes/2026-12-06-e68bc6c3-matching-parametric). The auxiliary bounds are proved in [translated-gate.md](../notes/2026-12-06-e68bc6c3-matching-parametric/translated-gate.md), [right-weight-transfer.md](../notes/2026-12-06-e68bc6c3-matching-parametric/right-weight-transfer.md), [polar-shift.md](../notes/2026-12-06-e68bc6c3-matching-parametric/polar-shift.md) and [harmonic-outer.md](../notes/2026-12-06-e68bc6c3-matching-parametric/harmonic-outer.md). The amplitude enclosure used by the gate is [the complete two-face cubic shooting bound](../notes/2026-12-06-e68bc6c3-matching-low-face-amplitude.md).
