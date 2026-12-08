# Both distant angular blocks of the 47-mode physical derivative

Use the actual R590 solution, fixed nonlinear output, two material endpoint graphs, and two scalar coordinates of the [complete adjacent-block calculation](2026-12-08-e68bc6c3-R590-polar-crossing.md). Put \(P=\Pi_{|j|\le46}\) and \(Q_m=\Pi_{|j|\ge m}\). The low product carries both scalar coordinates. The following numbers bound **both** \(Q_m\mathcal T'_A P\) and \(P\mathcal T'_A Q_m\) in the material \(H^1\) field / \(H^1\)-dual norms, with normalized physical circle measure and all radial dependence retained.

| First distant index \(m\) | Joint bound on either block |
|---:|---:|
| 256 | .000603133 |
| 355 | .000153675 |
| 512 | .00000658369 |
| 768 | \(9.4690\,10^{-8}\) |
| 1024 | \(1.38985\,10^{-9}\) |
| 1536 | \(3.30031\,10^{-13}\) |
| 2048 | \(3.02982\,10^{-16}\) |
| 4096 | \(1.433\,10^{-24}\) |

For a multiplication matrix with supremum norm \(L\) on the strip \(|\Im(3\theta)|\le s\), positive output frequencies at least \(m\) from \(P\) cost at most \(Le^{-(m-46)s}\). Shift the input and product to the lower contour, use Parseval there, then shift the projected output back. The upper contour handles negative frequencies. The joint bound costs \(\sqrt2\). For a scalar column the input has angular index zero and the exponential is \(e^{-ms}\). Differentiation of a material volume test costs no change of support. For the potential, a high test gains \(1/\omega_m\), \(\omega_m=\sqrt{1+9m^2}\).

**Raw volume and type-fixed correction.** The [R590 nine-strip enclosure](2026-12-07-e68bc6c3-R590-remaining-material-equations.md) on \(s=.07158\) gives \(\Re W>.37667\). For the absolute bounds on the changed field use
\[
 |p/w|<1.565,\quad |v_\theta/w|<1.326,\quad
 |X|<8.356,\quad |M|<2.815,\quad |C|<36.021,\quad |W|<8.662 .
\]
In detail the R567 reference row there has \(1.563591,1.324740,8.354040,2.813925,36.018678,8.660584\) respectively. The additional degree-46 scalar jets of the R590 global box, with the held \(d_1 A_3\) in its actual support, gain at most \(e^{46s}\) on this strip. Use the conformal factors \(e^{2|g|}\), \(|g|<5.1\,10^{-12}\), \(|\Delta u|/w_b\le14|\delta\eta|+(7/2048)|\xi_*|/1.58\), exactly as in the [exterior-profile comparison](2026-12-07-e68bc6c3-R590-complete-exterior-profile.md). The scalar itself is bounded by 6.44 using \(2v=W+(p/w)^2+(v_\theta/w)^2\). The metric curvature has \(|K|<5.000001\) with \(|\Delta K|<10^{-7}\).

The symmetric angular entry differs from the raw one by \(\chi JF/C\), \(J=W^{-3/2}\). Use its actual small numerator on the narrower strip \(r=.0165\), where \(-\Re C>.24320,\Re W>.5683\). The R497 numerator \(F_b\) costs \(1.885\,10^{-9}\) on the real circle and 353 on the wide strip by \(XC-M^2-KW\) with the preceding reference row. The strip maximum principle applied between the real and wide contours gives \(|F_b|<7.478\,10^{-7}\) at \(r\). The same raw jet continuation on the narrow strip gives \(|\Delta X|,|\Delta M|,|\Delta C|<.000055\), \(|\Delta W|<.0000102\) using the R496 narrow bounds \(8.152,1.141,7.525\) and reference scaled slopes \(1.511,.514\). Consequently \(|F_A|<.001040200\) and \(|JF_A/C|<.009983583\) on the narrow strip.

Apply the two-contour norm separately to the raw gradient/potential matrices and the type-fixed increment. The scalar amplitude row similarly splits as the wide raw column \(g'W^{-1/2},-g'J(pC-v_\theta M),g[-2w^2J(X+C+2Kv)+w^2FJ(1-6v/W)]\) and the \(JF/C\) increments of the [adjacent-block proof](2026-12-08-e68bc6c3-R590-polar-crossing.md). The latter add only value-test terms. Here \(\|g'\|_2<13.261(1.454)\), \(|g|\le1.235,\ w<1.725\), and the column divides by 16. The original fixed auxiliary costs 66 on the wide strip.

**Natural donor graphs and actual slope seams.** Both complete normalized curvature inputs on the radius \(R=1.04\) have size below .00223 by the R590 polar proof. Its R484 differential therefore acts in this same Wiener algebra. For a unit low \(H^{1/2}\) input \(h\), its angular derivative has Wiener norm at most \(R^{46}\sqrt{92}\sqrt{138}\), and its second angular derivative costs 138 times that. The principal \(|D_\theta|h^\circ\) costs just the first bound. The complete nonprincipal and mean output is bounded by one on the constant input plus \(2(.0141/.9997+.0431/3)\) times the two derivative bounds and the small constant-to-oscillatory term given in R484. These estimates give \(\|D(P)DP[h]+S(P)h_\theta\|_R<2450\). Indeed both physical multipliers are below .30 in this algebra by the curvature/support estimates \(A<.003,\,1+D>1-.0000012,\,|d_0|>2.1031\), with the mixed curvature bounded by \(1.0315\|A\|\). The complete high output of the symmetric natural graph costs \(2450R^{-m}/\sqrt{\omega_m}\).

The two unmatched primitive terms instead use weight 1.01. On the low differentiated trace \(\|h_\theta\|_{1.01}<180\); the coefficient of the angular seam is bounded by \(.11(9.401416\,10^{-11})\). Differentiating the output costs \(\sqrt{\omega_m}\) after its weak half-derivative. For \(m\ge256\) this factor times \(1.01^{-m}\) is decreasing. The zero-order seam, with coefficient \(3(3.860)(.027)w^2(9.401416\,10^{-11})\), fits in the same rounded envelope. Both seams together cost \(2.1\,10^{-9}\sqrt{\omega_m}\,1.01^{-m}\). Pay the pair of trace maps at 1.0000161, or the already proved total adjacent cap bound .0000883871, whichever is smaller. The northern amplitude column has the same weighted Wiener bound .000003566 from the homothety calculation, so its distant part gains \(1.01^{-m}/\sqrt{\omega_m}\). The reverse field has the same price by symmetry. Its only scalar output is the fixed Möbius amplitude row, now bounded by the tail of \(j(1-.43^2).43^{j-1}\) from \(m\) upwards. The table combines the field and parameter bounds in quadrature.

This controls direct transmission between the specified separated spaces. A correction through the intervening meridians \(47,\ldots,m-1\) requires their own equations and elimination in the same norm.

[Directed calculation](2026-12-08-e68bc6c3-R590-separated-material-bands.mjs) · [Physical solution](../results/R590-forty-seven-complete-material-meridians-at-the-physical-rotation-lock.md)
