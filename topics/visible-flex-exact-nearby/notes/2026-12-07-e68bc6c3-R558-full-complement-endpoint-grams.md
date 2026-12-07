# Endpoint Wronskians and height norms for the complete seventeen-column reference

At each physical turn combine the original columns 10 and 13 of R558 with the fifteen complementary polynomial trials of the full seventeen-column recording. The incoming complementary height and momentum numerator at its own turn are exactly the compact R547 polynomial data. At the opposite turn evaluate the recorded cubic at the true root. The bounds below apply to these identifiable endpoint recordings. A separately validated body field requires an identity check or a bound for its own endpoint difference.

Put \(P=\{10,13\}\) and \(Q=\{8,\ldots,24\}\setminus P\). S and N denote the evaluation turn. The height columns there arrive from the opposite turn. The output norm is material \(L^2(d\theta/2\pi)\), with Euclidean input coefficients.

| Upper bound | S | N |
| --- | ---: | ---: |
| Height restricted to P | .190847441 | .483151677 |
| Height restricted to Q | .251198137 | .811632190 |
| All heights | .251700351 | .811975046 |
| Trial Wronskian minus reference, PQ Frobenius norm | 1.722e-8 | 1.728e-8 |
| Corresponding QP norm | 1.479e-8 | 1.497e-8 |
| Corresponding QQ norm | 4.376e-8 | 4.504e-8 |

For cosine coefficients in the warped angle the exact physical height Gram kernel is \([a^{|i-j|}+a^{i+j}]/2\), with \(a=-.43\). The checker evaluates the complete degree-268 polynomials. It tests the computed Ritz basis by interval multiplication against the identity and bounds the transformed symmetric Gram matrix by absolute row sums. For the Wronskian it bounds the analytic quadrature remainder using the root density and the bound in the R558 four-column formula. The reference entries are signed integers divided by \(10^8\) in the R558 finite material reference.

R547 gives true raw conormal discrepancy norms on the P/Q input, respectively .00446312/.02130435 south and .00279872/.01572107 north. Their products with the opposite interval height estimates bound the static terms linear in the conormal discrepancies. The propagated body errors, their quadratic interaction and the term with both conormal discrepancies are separate terms in the complete Wronskian.

The interval observer is r508_physical_material_integral/complete_material_turning_traces.py at f6c41527a6fffc43edaa620b744eb3a3d2051c69. Both physical ends passed in run 47792202077, jobs 146540964872 and 146540964834. The cap basis digests in cap_corrected_material_traces.py and the complete recording digests in those jobs identify the two incoming bases. These endpoint estimates supply 285 reference entries outside the four entries treated in R558. Inversion of the coupled block additionally requires the propagated errors.
