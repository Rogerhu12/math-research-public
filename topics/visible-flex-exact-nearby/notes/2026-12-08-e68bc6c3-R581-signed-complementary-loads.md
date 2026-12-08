# Four signed continuous source rows in the discarded radial space

The R580 full dilation uses, independently on each of its 4119 radial cells, \(z'\perp{\cal P}_5\) and zero endpoint values. Integrating by parts also gives \(z\perp{\cal P}_4\). One may therefore subtract an arbitrary angular-vector cubic from each physical flux and value load before pricing it on the discarded fields. This changes the border allowance and leaves both complete field extrema and their factors intact.

For each metric flux and value, and each of the two frozen angular bands, take four equally spaced times in the closed cell. Freeze the cubic Bernstein coefficients obtained from the corresponding center values as binary64 dyadics. On every common subinterval the metric flux and value are signed products of the stored angular cubics with their own clock quadratics. The frozen subbands are cubics on two independent clocks. The angular norm squared of a center minus its chosen cubic is therefore a polynomial of degree at most ten. Six-point Gaussian quadrature integrates it exactly, including every radial subinterval and every angular moment through 354. The source encloses the positive Legendre-six roots in disjoint rational intervals of width \(10^{-18}\), checks the endpoint signs, uses symmetry and the derivative formula for the weights, and evaluates each polynomial on interval nodes. The high frozen band's first index is 97 and receives the nonconstant Fourier weight two. Cauchy–Schwarz and \(\|z\|\le h\|z'\|/11\) then give the squared zero-test prices. The existing pointwise errors for the actual material operator and the independent physical normalization allowance are retained.

The 4119-cell field matrices are unchanged by this computation. Four disjoint radial ranges determine the two scalar budget entries for the metric and exterior columns. The same result applies to the two dilation endpoints. The small sample for the metric source on the first eighth of graded panel 2333 reduces its squared zero-test price from \(6.641\,10^{-7}\) to below \(7.158\,10^{-17}\); the complete meridian uses all four ranges.

[Continuous dilation](2026-12-08-e68bc6c3-R581-continuous-material-dilation.md) · [Signed source projection](r508_physical_material_integral/material_terminal_projected_loads.py)


## Complete annular integration

The four disjoint half-open index ranges in run 47956932661 cover all 4,119 cells. The mesh endpoints, the three polynomial subtractions and both angular tapes are those specified above. Summing the four upward-rounded local answers gives
\[
 \rho_\eta<2.116580\,10^{-12},\qquad \rho_\kappa<1.152867\,10^{-20}.
\]
The corresponding constant-subtraction sums were below \(4.814855\,10^{-5}\) and \(2.353897\,10^{-11}\). The direct squared source costs before the independent physical normalization and north cut allowances are below \(3.196377\,10^{-5}\) and \(1.745397\,10^{-7}\). The extra physical metric normalization still enters as \((\sqrt{\rho_\eta}+1.2\,10^{-6}J)^2\), with the mesh factor \(J\) from the full dilation.

The earlier 2,795-cell reference diagnostic (run 47953136112) used only the local four field-coefficient bounds. Its lower and upper scalar matrices returned respectively 50,586 and 50,585 negative pivots. After both gauge tests and both source columns, the four-coordinate Schur matrices both had two negative eigenvalues. Thus even this diagnostic gives an excess of one negative direction at the lower endpoint and a deficit of one at the upper. The full 4,119-cell continuous comparison additionally includes the cap, source and radial-complement charges.
