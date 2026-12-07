# Higher finite-Sturm leakage for the same two complete caps

This improves the radial remainder in R557 at the **same R556 four-mode solution**. Both raw and designed graphs, both directions, the northern adjoint, all internal Sturm orders, and all other cap terms remain present. It does not transfer these numerical constants to the distinct R571 sixteen-mode point.

[Directed source](2026-12-07-e68bc6c3-R557-high-derivative-finite-leakage.mjs) uses the existing actual root and whole-form receipts. No new physical-field replay is needed. Its complete upper bounds are:

| Exterior cut J | South whole | North whole | South block to H=2^50 | North block to H=2^50 |
|---:|---:|---:|---:|---:|
| 65536 | 2.011519392 | 733.667097067 | .015324260263 | .505141544849 |
| 131072 | .951511501 | 68.855523529 | .010551850483 | .157115067141 |
| 262144 | .533650334 | 1.196102324 | .008161631961 | .019013219764 |
| 524288 | .339366275 | .668422048 | .006764801208 | .014895852901 |
| 1048576 | .234149708 | .463333848 | .005828189007 | .012899861201 |

The last two columns bound each orientation of the full unequal-frequency block. They are not geometric means of whole-cap norms. Only the factored radial summand uses the product of its two actual column bounds, as in the [unequal-cut proof](2026-12-07-e68bc6c3-R557-mixed-actual-cap-blocks.md).

## Actual complex inverse label

Write the true normalized label as chi=h composed with a, with a_N=H0 composed with Phi_N^{-1} and a_S=H0 composed with f_+ composed with Phi_S^{-1}; constant real shifts do not matter. R561 supplies |a'|<1.62 on the normalized curvature strip .073. Its real forward lower bounds .60375,.71284 and h'<1.0258 give a'>.58 on the real line. Since a' is real there, the even Taylor coefficients give, at d=.02,
\[
 \Re a'\ge a_*:=.58-
 \frac{1.62(d/.073)^2}{1-(d/.073)^2}>.448.
\]
Positive real derivative gives univalence on the convex lifted strip; integrating the imaginary part along each vertical segment shows its image contains the strip of width d a_*. Periodicity supplies the corresponding circle inverse. The [R561 schedule](2026-12-07-e68bc6c3-R556-analytic-labels-receipt.json) |h'-1|<.03886 on .005139 similarly gives an inverse on the strip of width .96114(.005139). As d a_*>.005139 and .96114(.005139)>.0049, the actual inverse psi=a^{-1} composed with h^{-1} is holomorphic on .0049, with
\[
 \|\psi'\|_{.0049}<1/(.96114a_*)<2.4,\qquad
 \|\psi^{(n+1)}\|_{\mathbb R}\le n!\,2.4/.0049^n .
\]
For its first three real derivatives retain the sharper previously proved inputs (m,M,B,C):
\[
 S=(.79296,1.56354,20.365,7224.063),\quad
 N=(.88214,1.16503,9.846,4010.974).
\]
All higher derivative bounds follow from this same analytic inverse.

## Actual angular potential

Use the angular Liouville operator H=-9 partial_x^2+V in normalized curvature angle x=3 phi. The old real estimates give |V|<=v, v_S=2.520,v_N=1.297, and |V_x|<9. The latter deliberately exceeds the certified physical curvature derivative bound as well.

Here is one coarse complex bound sufficient for every higher derivative. On the .05 curvature strip the R561 actual inverse-root charts have |dy/dx|<2.1: multiply 1.395037 or 2.257559 by the corresponding true Q mean, at most 1.008 or .921. For |Im x|<.001 this gives |Im y|<.0021. A physical theta disk of radius .0005 has normalized physical radius .0015. The Mobius derivative has modulus <2.6 on |Im y|<.008, by its explicit formula with warp .43. Thus the whole disk remains in |Im y|<.006<.008.

The [R573 actual coefficient bounds](../results/R573-exponential-frequency-separation-for-the-complete-two-ended-wave.md) on that material strip give |W|<52, |b|<114, |W|>.64, |b|>.45, where b=-C. Both roots have w>=1 and q0<=1.008. Cauchy in physical theta gives |W_theta|<104000, |W_thetatheta|<416000000, |b_theta|<228000. The exact R546 formula is
\[
 V=\frac{q_0^2}{2w^2b^2}
 \left(-W_{\theta\theta}+\frac{W_\theta^2}{W}
                    +\frac{b_\theta W_\theta}{b}\right).
\]
Its directed bound is below 175639415467, so |V|<2 times 10^11 on |Im x|<.001. Consequently for r>=2 set
\[
 V_r=r!\,(2\,10^{11})/.001^r,\quad V_0=v,\quad V_1=9 .
\]
The source checks the chart inclusions and the complex-potential inequality before using these constants.

## Full finite spectral columns

Let f=P_{<K}|R0(H)|^{1/2}h, ||h||_2<=1, where R0 is the actual complete radial-minus-Airy remainder. All old ten radial bands and the [wider-collar tail oracle](2026-12-07-e68bc6c3-R557-wider-complete-cap-prices.md) stay in force. Put g_k=(H/9)^k f and let D_{n,k} bound ||partial_x^n g_k||_2. Spectral minmax and the energy identity give
\[
 D_{0,k}^2\le\sup_{j<K}R_j(j^2+v/9)^{2k},\qquad
 D_{1,k}^2\le\sup_{j<K}R_j(j^2+v/9)^{2k}(j^2+2v/9).
\]
The identity g_k''=-g_{k+1}+(V/9)g_k gives the finite induction
\[
 D_{n+2,k}\le D_{n,k+1}
       +\frac19\sum_{r=0}^n {n\choose r}V_rD_{n-r,k}. \tag{1}
\]
It applies to the entire finite Sturm range. The source encloses the spectral suprema on 640 closed index intervals, through the largest K below; it takes maxima, not point sampling. On each interval the eigenvalue and radial spectral parameter bounds are the same minmax bounds as in the preceding radial certificate. Each prefix is retained separately.

For T f=(psi')^{5/6}f composed with psi, use the partial exponential Bell polynomials B_{n,l}. Write b=5/6 exactly, and include the L2 change of measure in amplitude bounds A_q:
\[
 A_0=M^{1/3},\qquad
 A_q\le\sum_{l=1}^q |(b)_l|\,m^{1/3-l}
       B_{q,l}(\|\psi''\|,\|\psi'''\|,\ldots).
\]
The product and composition rules yield
\[
 C_{n,0}=A_n,\qquad
 C_{n,l}=\sum_{k=l}^n {n\choose k} A_{n-k}
 B_{k,l}(\|\psi'\|,\|\psi''\|,\ldots),\quad l\ge1.
\]
Thus the whole exterior finite column has bound
\[
 \ell_n(J,K)=J^{1/6-n}\sum_{l=0}^n C_{n,l}D_{l,0}. \tag{2}
\]
For n=1,...,16 take the least of these proved bounds. In Q160 arithmetic evaluate (2) as
\(J^{1/6}\sum_l(C_{n,l}/J^{n-l})(D_{l,0}/J^l)\).
The integer powers are formed by multiplication. This order avoids a tiny prefactor rounding up before multiplication by a large derivative.

Use
\[
 K\in\{65536,81920,98304,114688,131072,163840,196608,
 229376,262144,393216,524288,1048576,2097152,4194304,16777216\}.
\]
For every K the original collar has lambda_K A>=2, explicitly checked. Hence its scaled radial tail is monotone and the complete infinite complement contributes, exactly as before,
\[
 Q_e\left[\ell_n^2+
 (L_{1/3}J^{-1/6})^2\,\beta^2 c_K
 \left(1+\frac{1+v/9}{K^2}\right)^{1/3}\right].
 \tag{3}
\]
Here Q_e=(q_max/3)^{2/3}/d, beta^2=(1+v/9)^{1/3}, and c_K is the wider-tail price multiplied by K^{2/3}. Formula (3) retains all Sturm orders above K.

The selected new north radial upper bounds at J=2^17,2^18,2^19,2^20 are 67.711500474,.676332746,.438977452,.346089546. The corresponding finite derivative orders are 5,8,8,8. South uses 9,8,8,8. At J=2^16 the previously proved sharper south bound .095163018346 and the unchanged north bound 731.529953421 remain selected.

## Assembly and receipt

The code takes the minimum with the previous complete radial price. It adds back every previously priced nonradial term. For the unequal block it changes only its factored radial term. To retain the old directed sums exactly, the source subtracts the old radial **upper integer from the old additive certificate's upper integer** and adds the new one. This is cancellation of an identical stored summand in a proved positive sum. Nonnegativity of the remaining integer is checked.

Run the linked module once. The SHA256 of the returned data as compact JSON plus one LF is
bbd3015eb12c423a89dbae0e7129a680298199551fded3852463e0e1464eb391.
The complete 8760-byte regenerable output is deliberately not stored. The proof, source, parameters, exact existing inputs and this hash determine every reported interval. The new columns may be used in the same-P3 complete matching complement; its unresolved finite coupling and the later full nonlinear equations are separate requirements.
