# The quadratic part of the signed meridional source

Fix the R497 base density in material coordinates. Use the positive shooting density \(w^2 F W^{-3/2}\). Write \(sh\) for the scalar increment, including the compact shape, and \(sg\) for the change in log-metric. Denote the coefficients of \(s,s^2\) in \(A(s)\) by \(A_1,A_2\).

The signed quadratic density is
\[
 w^2 J\left[F_2+F_1\left(2g-\frac{3W_1}{2W}\right)
 +F\left(2g^2-\frac{3gW_1}{W}-\frac{3W_2}{2W}
                    +\frac{15W_1^2}{8W^2}\right)\right].
\]
Compute \(F_i\) from \(XC-M^2-KW\), including the changes in curvature, connection, both gradients and all Hessian components. The frozen exterior column is affine. The two cut primitives have separate Taylor bounds.

Write \(B\) for the polarization of this density and \(t_0,t_1,t_2\) for the quadratic Bernstein controls of the five-quintic field and log-metric. The degree-four coefficients are
\[
 B(t_0,t_0),\quad B(t_0,t_1),\quad
 [B(t_0,t_2)+2 B(t_1,t_1)]/3,\quad B(t_1,t_2),\quad B(t_2,t_2).
\]
If \(|W(s)-W(0)|< W(0)\) on \(|s|\le R\), \(R>1\), and the complete density on that circle has modulus at most \(M\), Cauchy's formula bounds the sum of the cubic and higher terms at \(s=1\) by \(M/[R^2(R-1)]\). This includes the metric exponential and the full inverse power of \(W\).

The common subdivision uses the R497 balanced Hermite cells, the five signed meridian quintics, the metric and control clocks, the P6 mesh and the smooth shell transitions. The coefficient of the quadratic density uses the exact signed meridian, its two angular derivatives, its first two time derivatives and its mixed derivative. In every model keep the scaled radial metric \(g,g',g''\), including both the fixed northern amplitude and the compact shell. The interval on \(g''\) for the amplitude uses \(2499.092w_b^2|\delta\eta|\). The five controls at the same physical time form the polarization of three degree-two Bernstein controls of the joint field and metric. This returns the signed value before applying any positive norm.

The validated time models have cubic centers. After taking their polynomial products the quadratic density has degree at most 39, or 45 when multiplied by a P6 test. A 26-node Gauss rule is exact through 51. The implementation brackets its Legendre roots by rational sign changes on disjoint intervals. Markov's bound for the second derivative and the positive Gauss weight formula enclose the weights. For each model residual, carry a magnitude and the difference from its nominal polynomial. The product difference is bounded by the first difference times the second magnitude plus the first magnitude times the second difference. The arithmetic of the integrated center and the continuous model variation are retained separately.

Use 1024 points on the whole physical circle. On \(|\Im(3\theta)|=.07158\) the R567 base has \(\Re W>.37684\), \(|X|<8.355, |M|<2.815, |C|<36.019\). Multiply the real absolute Fourier sum of each meridian input by \(27>\exp(46\cdot .07158)\). Apply the signed quadratic formula with absolute products to bound each polarized control by \(M\) on this contour. For each retained order the total alias error is \(<8\,10^{-31}M\). The sum in the angular \(L^2\) norm costs at most \(\sqrt{93}\) times the individual alias. Real sample model errors use the discrete Parseval norm. Sampled sums against a single cosine give a second, order-specific error.

The 17853 selected common subintervals of run 48045497802 give the following uniform angular-time \(L^2\) bounds on the model errors in the first 47 modes. In Bernstein order they are \( (1.123,1.874,1.366,2.283,1.545) 10^{-18}\). On their union the full terms of order three and higher cost below \(3.701092\,10^{-22}\). On the remaining entire P6 elements, the existing pure value certificate on the actual parameter interval bounds the whole nonlinear remainder after the constant and linear terms by \(4.996295\,10^{-19}\). The omitted-element cost and the selected-element cost have disjoint time supports. Neither construction generates an interface flux. The two polar remainder rows stay separate.

The eight signed arrays use axes element, P6 test function, material cosine order, Bernstein coefficient. The angular cosine masses are included. Each array is accompanied by its arithmetic radius, model-error integrals of squares, high-order integrals and omitted-cell integrals. For the continuous complement orthogonal to the first six derivative moments, multiply each full value-density bound by its own \(h_i/11\).


## Transfer of the two full test functions

Use the literal tests \(q_1,q_3\) at all 355 material orders. For their R497 low adjoints denote the finite nodal dual bounds including arithmetic by \(a_i\) and the zero-node derivative-dual bounds by \(b_i\). On the 19601-element mesh, subtract the nodal interpolant \(I y\). Its time derivative is the element mean of \(y_\tau\). The time derivatives of \(I y\) and \(y-Iy\) are orthogonal. The weighted value difference costs at most \(s\|(y-Iy)_\tau\|\), \(s<.03034\), by the element Poincaré inequality. Hence the two dual contributions together cost at most \(\sqrt{a_i^2+(b_i+s a_i)^2}\|y\|_{H^1}\). This bound is below .000358374 and .001126358 respectively.

For the transfer to R596 take the six published 582-row suprema. The symmetric gradient-matrix norm is bounded by \(7.911277\,10^{-6}\). Its physical gradient pairing and the additional value pairing cost at most the Euclidean norm of \(7.911277\,10^{-6}\|q_i\|_{H^1}\) and \(4.664401\,10^{-5}\|q_i\|_2\), per unit scalar correction. The complete cap prices against the two literal endpoint traces use \((.000090+.000035919,.000017+.000004100)\). The two tests have \(L^2\) norms below .012425354 and .013579726. For the scaled amplitude use \(\sqrt L<3.461\) on the two coefficient errors \(3.238203\,10^{-8},6.237830\,10^{-5}\), its original \(1.6\,10^{-7}\) normalization, and \(8.8\,10^{-6}\) times the north trace. The frozen column keeps its original measured error. Incorporating the measured R497 signed bank error gives complete type-fixed low-input dual norms below .000422015 and .001188373. With \(Y<1.267372\,10^{-12}\) and the linear-in-\(Y\) raw/type comparison on these same full tests, the two raw actions of \(y\) are below \(5.455707\,10^{-16},1.516715\,10^{-15}\).

Use the reverse Taylor identity at the matched point, keeping its fixed polar lift on the whole low-displacement segment. The previous two full-test Cartan estimates scale by \((Y/(3.265\,10^{-12}))^2\). The charge for adding the fixed high polar lift at the known endpoint remains \(8.304\,10^{-30},1.444\,10^{-30}\). Thus the actual raw source differs from the known source on the two full tests by less than \(5.527117\,10^{-16},1.523743\,10^{-15}\). The 47 solved rows make the full-test values equal to the high-test values at the R596 solution.


## Signed source on the complete tests

Use the three signed linear reference loads, both free-end rows and the frozen parameter columns. The tests have zero gauge coordinates. Add the signed corrections on orders 0 through 24 and 47 through 354, and the compact unit-column correction on its 17 elements. At the same physical parameter the degree-two controls \(l_0,l_1,l_2\) elevate to
\[
 l_0,\quad(l_0+l_1)/2,\quad(l_0+4l_1+l_2)/6,\quad(l_1+l_2)/2,\quad l_2.
\]
Add the five signed quadratic arrays on orders 0 through 46. For higher output orders charge the full elementwise density against each test's measured high-mode mass. Charge the omitted cells, arithmetic and physical model radii, the two polar nonlinear rows and the raw/reference difference separately. Each updated linear residual radius acts on its own cosine order using the test's integrated Legendre energy.

The two known-source absolute values are below \(6.415982\,10^{-17}\) and \(6.613599\,10^{-17}\). Adding the previous section gives \(6.168715\,10^{-16}\) and \(1.589879\,10^{-15}\) on the unnormalized complete tests. With the certified high-test norm lower bounds 8.03818554 and 7.82275949 the normalized actual sources are below **\(7.674263\,10^{-17}\) and \(2.032376\,10^{-16}\)**. The signed numerical centers lie inside the physical intervals. The 47 solved rows and all these bounds refer to the same matched R596 field.

Run 48047756584, job 147413234300, verified all eight input digests and assembled artifact 16162275733. Its 4119-by-7-by-47-by-5 signed array has SHA256 05520c5b2c243068c3cc45f9b282dc57a4c8fc51404131948496b47de00ad103. The full continuous zero-node charge for the five quadratic scalar loads is below \(9.596739\,10^{-19}\) per unit derivative norm. The coefficient and assembly sources are r596_signed_trial_quadratic.py and r596_signed_quadratic_wave_loads.py in r508_physical_material_integral.


## The continuous sextic meridional adjoint

On each of the 4119 wave elements assemble the two actual ports and the full weak coefficients \(p,v\) of the two complete tests against all 47 input modes. Use each signed cubic material cell separately. On its intersection with a wave element the two degrees are at most nine. Transform both polynomials with the verified ten-node Gauss rule. For the parent element \([l,r]\) set
\[
 K(\tau)=p(\tau)-\int_l^\tau v(s)\,ds .
\]
The complete functional on this element is \(\int_l^r K y'+y(r)\int_l^r v\). Propagate the primitive across all inner coefficient knots. Express each parent Legendre polynomial through degree five in local Legendre coefficients by exact-degree quadrature. This supplies all seven signed P6 loads, including the two traces. For a complementary test subtract any parent polynomial of degree at most five from \(K\). Choose the center of its projected coefficients, then integrate the squared interval residual exactly by local Legendre orthogonality. This sharpens the earlier measurement, which removed one constant per linear element.

Solve the positive physical P6 Riesz systems separately at each input order. Bound each numerical residual against the endpoint trace norm and the five orthogonal derivative coordinates, retaining the cosine masses. The two P6 dual bounds are below \(2.332301\,10^{-6}\) and \(6.683593\,10^{-5}\). The continuous complementary costs per unit derivative norm are below \(9.318295\,10^{-10}\) and \(2.796618\,10^{-9}\). For the endpoint-preserving P6 interpolant with orthogonally projected derivative the weighted value leakage is bounded by \(\sqrt{1+138^2}\max h/11<.150298\). The same orthogonal argument as above now yields complete nominal field dual norms below \(2.358635\,10^{-6}\) and \(6.758702\,10^{-5}\). Run 48051221793, job 147425131857, artifact 16163808459 stores all nodal and internal loads, radii and modewise complementary prices. Its uncompressed NPZ has SHA256 dcc527d96a11ea84f5b54cb1b0874cc4700d171567fd81587d2ce0728ff818b1.

For the known source one may also replace its explicitly added old convention allowance \(2.516927\,10^{-18}\|q_i\|_{H^1}\). The exact meridional value conversion costs \(1.699061\,10^{-20}\|q_i\|_2\). The original slope differential adds at most \((1.1821\,10^{-10}\cdot2.056\,10^{-11}+10^{-27})\|q_i\|_{H^1}\), with the signed cap/principal approximation carried in the other retained rows. The original computed positive sum includes the full numerical allowance even with downward rounding. Subtracting \(2.5169269\,10^{-18}\) times the respective fixed test factors and adding the two new terms bounds the known source by \(4.394640\,10^{-17},4.643420\,10^{-17}\). [Raw convention and two cuts](2026-12-08-e68bc6c3-R596-raw-signed-meridian-radii.md)

Use the new complete P6 adjoints in the earlier 582-cell physical transfer, both scalar columns, the polar maps and the full-test reverse Taylor identity. The material scalar-field transfer costs \(6.360012\,10^{-5},6.199105\,10^{-5}\) in dual norm, before the nominal adjoint and signed-bank errors. The resulting actual typed actions of the low correction are below \(8.383814\,10^{-17},1.643660\,10^{-16}\). Including the raw/type difference, the matched high lift, the quadratic reverse term and the known source gives complete normalized R596 raw source pairings **below \(1.811931\,10^{-17}\) and \(2.920100\,10^{-17}\)**. The high and full tests agree on the exactly solved input rows in the sense stated above. [P6 and continuous primitive calculation](r508_physical_material_integral/r596_p6_low_adjoint_primitives.py)


## Material comparison on the actual wave energies

On each material element let \(T,A,V\) be the measured \(L^2\) norms of a complete test's time derivative, angular derivative and value. Let \(d,m,g,v\) be the four physical coefficient differences from the R596 posterior table, taking the maximum over every closed interval meeting the interior of this element. Sum the squares of \(dT+mA,\ mT+gA,\ vV\) over elements. Their total square roots are below \(3.409275\,10^{-6},3.313455\,10^{-6}\). For the unit scaled metric column sum \(\sqrt h[f(T+A)+bV]\), using its two local coefficient errors \(f,b\). This gives \(3.116478\,10^{-7},3.317910\,10^{-7}\) before the original amplitude normalization and the north endpoint. The independent analytic signed-bank errors are included as above. Run 48053370167, job 147432502425 used the complete physical 582-row table with SHA256 fcca04d56dea6bef5cc1e339709f36c147fc336091e7616230bdd19dbf64b0ff and the MEREN001 wave norms from run 48001598866.

Combining these positive prices gives full scalar-input dual norms below \(5.780836\,10^{-6},7.091387\,10^{-5}\) and scaled-amplitude costs below \(1.597881\,10^{-6},1.585470\,10^{-6}\). The two actual physical source pairings, including the frozen column, both polar boundaries and the reverse Taylor correction, are below \(6.940939\,10^{-17},1.539632\,10^{-16}\) before normalization, and **\(8.634957\,10^{-18},1.968145\,10^{-17}\)** after normalization. [Directional material transfer](r508_physical_material_integral/r596_two_wave_material_transfer.py)


The signed low Riesz representatives (run 48057339051, job 147446149192, artifact 16166340918) peak on cell 2032, \([5.24488850256,5.24576293752]\). The largest retained material norms occur in modes 46,45,43 for test 1 and 39,40,38 for test 3. The directed retained norms are below \(2.332301\,10^{-6},6.683593\,10^{-5}\). Run 48054257776, job 147435538152, tests both original gauge directions. Their optimal coefficients have magnitude below \(3.292\,10^{-14}\); the known gauge charges are below \(5.166\,10^{-39},3.582\,10^{-39}\). Neither complete signed-source upper bound improves at its reported precision.
