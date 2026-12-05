# A strict radial correction on the true root collar

Fix \(t=0,\ 0\le s\le1/16\) on the R422 regular branch and the corrected R427 rim primitive. The [uniform root collar](../2026-12-06-e68bc6c3-matching-parametric/root-strip.md) admits opposite radial corrections preserving its strict elliptic signs and its entire rim pressure profiles. The common gain in each overlap test between \(y_1=.04000773303589903\) and \(y_2=.0809975075090277\) exceeds \(4.0719024\,10^{-7}\).

Write \(\sigma=\pm1\) for the R405 pressure sign, \(P=P_{\mathrm{selected}}+\sigma(.000066-.0006y)\), \(q\) for its true Hamilton--Jacobi potential, and \(\tau=-\sigma\). Put \(B=q_\theta/a^2,\ D=K+B^2,\ A=q_y/a=aD/P,\ G=1-v^2,\ \rho=aK/G^{3/2}\). The true R405 signed residual \(\tau(P_y-B_\theta-vq_y/a)\) exceeds \(\mu=.00023199\). The R403 numerator exceeds \(\mu A^2\) by the quotient rule applied to \(P=aD/A\). Add \(\tau\int_0^y a\rho p\,dy\) to \(q\). For \(y\le.005044618025758611\) put \(p=0\); on the 340 later cells \(K>0\). Divide the [signed radial identity](inner-to-gate.md) by \(aD\rho\). Its baseline exceeds \(\mu G^{3/2}/P^2\) since \(D\ge K\); the derivative term is \(-p'\). Using \(B_y=2BB_\theta/P-DP_\theta/P^2-2vB/a\), the linear coefficient is
\[
 \frac{H}{aD}=\left(\frac{4B^2}{D}-2\right)\frac{B_\theta}{P}
 -\frac{2BP_\theta}{P^2}
 -\frac{B^2}{D}\left(\frac{4v}{a}+\frac{K_y}{K}\right)
 +3va\left(\frac{K}{G}-\frac{D}{P^2}\right).
\]
The first parenthesis has absolute value at most 2. The absolute quadratic and cubic coefficients are bounded by \(|B_\theta|/G^{3/2}+3|v|\rho/P\) and \(|v|aK/G^3\). These follow from \(|B_\theta+3vA|\rho/(aD)\) and \(|v|\rho^2/(aD)\).

Use four radial Bernstein controls of each exact Hermite coefficient and three parameter Bernstein controls over the stated strip. Sum the complete Fourier bounds to order 384. For the true first and second angular derivatives pay the earlier collar's increasing upper error majorants .000001291 and .000245. Add the appropriate radial halfwidth for \(P\). Evaluate \(K,K_y\) by the R427 smoothed profile including the floor, with amplitude in \([2.9939,2.9945]\) by the tight shooting bound. The actual \(a,v\) enclosures use the three narrow parameter anchors and the previously verified third derivative bounds at fixed physical radius.

On each cell take the lower baseline \(b_0\), absolute coefficient bounds \(b_1,b_2,b_3\), and a continuous piecewise affine \(p\) with cap \(c=.00003\). The checker verifies both endpoint values in \([0,c)\), positive \(A-\rho\max p\), and
\[
 b_0-p'-(b_1+cb_2+c^2b_3)\max p>0.
\]
The normalized residual is above .00000010000035, the physical added weight is below .000017461, and the lower admissibility bound is above .01156. At the finitely many knots the corrected primitive is continuously differentiable with one-sided strict inequalities, as in the R403 weight construction. On each of the 40 overlap cells multiply its length by the minimum endpoint \(p\), the lower \(a\), and the lower \(\rho\), and sum to obtain the stated gain. The adjustment vanishes in a neighborhood of the rim.

Prepare the selected root arrays as in the uniform root collar. The checker uses the same fixed-point outward decimal arithmetic at scale \(10^{30}\).

~~~sh
node root-geometry.mjs "$WORK/parameter-geometry.json" "$WORK/root-low-geometry.json"
node root-margin-fields.mjs "$WORK/param-root" "$WORK/root-margin-fields.json"
node root-margin.mjs "$WORK/root-margin-fields.json" "$WORK/root-low-geometry.json"
~~~

