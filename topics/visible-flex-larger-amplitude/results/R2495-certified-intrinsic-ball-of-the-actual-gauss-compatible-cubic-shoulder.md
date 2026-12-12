# R2495. A certified intrinsic ball meeting the metric target on the physical cubic shoulder

At the R2471 shoulder label $x=1.3541385696887518,\ q=.5131268000863328$, use the actual R2151 initial sphere and the original clock $t=.015225383132953851$. With the Gauss-compatible Cartesian cubic evaluated from the exact first three native position derivatives, the corrected metric differs from the original initial metric by less than **.008509080 ppb** throughout a material rectangle containing the entire initial-metric ball of radius **.00444263146**. The rectangle meets three original radial cells. Radii are in the original position units. The statement concerns this one clock and the unit core of the physical position patch.

| Inscribed intrinsic radius, lower | Relative operator norm, upper (ppb) |
|---:|---:|
|.00149365312|.000456866|
|.00248234402|.001661738|
|.00346534455|.004369618|
|.00444263146|.008509080|
|.00589779974|.017340751|
|.00781782263|.035958142|

**Proof and recovery.** The input decimals specifying the clock and material label use their IEEE binary64 values as exact dyadics. At 320 bits, differentiate the native piecewise quintic, global degree-59 radial correction, and trigonometric polynomial analytically. Solve R2471’s polar, normal determinant, and constant $9\times8$ third-jet systems in Arb. Add these actual Cartesian polynomial derivatives to the original immersion. Throughout every tested rectangle the quadratic tangent-plane radius stays below .030, where the spatial cutoff equals one.

Let $Wg^0(c)W^T=I$ and form $H=W(g_{\rm corrected}-g^0)W^T,\ D=Wg^0W^T-I$. For any Euclidean unit vector its quadratic evaluation in either matrix is a polynomial of degree at most 118 in radius on each native cell. At the 321 radial cosine extrema, bound the angular analytic tail past degree 32 on the normalized ellipse of parameter 8. Finite angular mode 57 contributes the factor $\exp(57|\Im q|)$. The sum of bounds for the finite coefficients and the added cubic gives an absolute matrix-entry bound $M$ on that ellipse. The scalar Rayleigh tail is at most $\tau=4M\,8^{-32}/7$. With $e$ the largest directed sample norm at the $321\times81$ tensor extrema, the continuous bound is
$$
 \sec(118\pi/640)\{\sec(32\pi/160)(e+\tau)+\tau\}.
$$
This uses the cosine norming inequality on each radial cell and on the truncated angular polynomial. The certified ratio is $\|H\|/(1-\|D\|)$. In the fourth row $M<630.528,\ \tau<4.55\,10^{-27},\ \|D\|<.025335$. For half-widths $h_i$ the first exit from the rectangle costs at least $\sqrt{1-\|D\|}\min_i h_i/\sqrt{(g^0(c)^{-1})_{ii}}$, by comparison with the constant center metric up to that exit. This proves the claimed intrinsic-ball inclusion on the sphere. Taper costs and coverage at other times remain open.

[Immutable verifier and input recovery](https://github.com/Rogerhu12/math-research-public/blob/f41cc9d43094fc6a6d1f103083eb3dddb81c6bb9/.github/workflows/larger-6b811939-certified-positive-radius-of-the-true-gauss-compatible-cubic-metric-patch.yml) · [Both public jobs](https://github.com/Rogerhu12/math-research-public/actions/runs/48945099779). SHA-256 of the two output JSON files in shard order is `1a958d5552f5ea12a01fb2b97b5615f0f9a72a54c3cc173bb44a0e10b38e5a70`, `d329f1cae5b65cb9de181f08f18ce7e09dd69ba25d6d07ec19bfb0b05af3fb6e`.
