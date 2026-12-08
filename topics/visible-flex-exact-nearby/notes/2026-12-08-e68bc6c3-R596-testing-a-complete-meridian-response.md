# Testing a reconstructed meridian response against the matched operator

Let \(u\) be one of the three dyadic degree-six meridian fields obtained from the signed reference equations, let \(a=(16\delta\eta,\delta\kappa)\) be its two computed parameters, and let \(g\) denote its encoded output load. All 355 physical cosine orders enter. At each cut the height is the actual endpoint value of this trial. The following estimates evaluate \(g-J_{596}(u,a)\) with the material domain and range norms of R604. They also give a check on replacing \(u\) by its reconstructed \(C^2\) polynomial.

## Retained equations

On a cell of width \(h\) use the centered shapes \(1,P_1,(P_k-P_{k-2})/(2k-1)\), \(2\leq k\leq6\). The exact dyadic endpoint data give the coefficients of the first two shapes by half-sum and half-difference. In the signed reference equation write its four multipliers as \(D,S,X,V\), using the original sine/cosine differentiated angular matrices. With angular matrix \(T\) assembled from \(X,V\), the two fluxes sampled before any elimination are
\[
 P=f_{\tau}a-Du_\tau-Su,\qquad Q=f_0a-S^*u_\tau-Tu .
\]
Apply all seven weak tests as \(\int(P\phi_\tau+Q\phi)\). Change the first two covectors back to the two endpoint heights, subtract their original encoded cell loads, sum at shared nodes and add both original cut loads and model cap matrices. The residuals of the two physical gauge equations are separate. The [uncondensed action](r508_physical_material_integral/material_terminal_reference_action.py) retains the interior test residuals and a rounding allowance for adding the endpoints.

Write \(m_0=1,m_{j>0}=1/2\). Bound the squared retained dual norm by summing the squared covectors divided by the weights
\[
 (h_L+h_R)m_j(1+9j^2)/56,\qquad 4m_j/[h(2k-1)] .
\]
These weights together are bounded by the material \(H^1\) square. The first uses the exact degree-six endpoint value Gram, the others the derivative Gram. The extended-precision uncondensed action uses at most 355 angular products per dot, seven time shapes and thirteen positive quadrature weights. For entrywise absolute vector products the angular Wiener bounds from the directed arithmetic note apply after reflection of frequency indices. The absolute time-basis gains are \(16.007\) on values and \(\sqrt6\) on derivatives. Even \(2200\,2^{-64}\,(16.007)^2(3.531)<1.1\,10^{-13}\) covers the additional product and accumulation error in the material form. The parameter rows with their \(1/16\) scaling, interval length below 12 and their recorded angular Wiener bounds fit within \(10^{-12}\) per coupling for this additional application. The calculation reserves \(3\,10^{-11}(\|u\|_{H^1}+|a_1|+|a_2|)\) for the quadrature, signed symbol, gauge, cap and application arithmetic together. The certified input cubics and their physical uncertainty enter separately below. [Reference assembly estimates](2026-12-08-e68bc6c3-R581-directed-continuous-arithmetic.md)

## Coefficient change and complementary functions

On each original element let \(p,t,v\) denote the directed \(L^2\) norms of \(u_\tau,u_\theta,u\). If \(d,s,k,b\) bound the four absolute operator changes from the cubic bank to the matched field, the three row norms are bounded by
\[
 L_t=dp+st,\qquad L_a=sp+kt,\qquad L_v=bv .
\]
Take the ordinary sum of their squares for the unweighted dual and divide them separately by the actual element weights \(W=.05K+(10^{-10},10^{-10},10^{-9})\) for the weighted dual. The upper and lower comparisons each use their own coefficient tape and their own \(W\). The field part of the cut error has ordinary dual at most
\[
 1.000001\big(.000090\|u_S\|_{H^{1/2}}+
 .000017\|u_N\|_{H^{1/2}}\big).
\]
On a radial interval of length \(L>10\), the squared norm of a single normalized \(H^{1/2}\) trace on mode \(j\) equals \(\coth(L\sqrt{1+9j^2})\). Apply this bound also to the complete north metric error \(8\,10^{-6}|a_1|\). The separate reference normalization of the metric costs \(1.6\,10^{-7}|a_1|\). The regular parameter rows cost at most \(\sqrt{.002062864}|a_1|+\sqrt{1.463023\,10^{-7}}|a_2|\) in the retained weighted dual. These are upper bounds from the two actual matched parameter comparisons. [Both polar maps and parameter budgets](2026-12-08-e68bc6c3-R596-matched-radial-and-polar-schur-prices.md)

Let \(G\) denote the actual positive zero-end block and \(B\) the retained-to-zero-end form. For the retained trial the [matched radial majorant](r508_physical_material_integral/material_terminal_matched_radial_majorant.py) bounds \(\|G^{-1/2}Bu\|^2\) by \(\sum_{i,k,j}m_j(H_{ik0}+9j^2H_{ik2}+81j^4H_{ik4})|u_{ikj}|^2\) in the centered basis. Call this number \(M\). At shifts \(|\sigma|<10^{-9}\) the extra adverse derivative square is at most \(2|\sigma|(1.533)^2\), while the unshifted coercivity exceeds .09989084. The ratio of the shifted inverse to the original is below 1.001. The encoded forcing has zero complementary coordinate. Its full complementary residual in the shifted inverse-energy norm is therefore bounded by
\[
 e_Z=\sqrt{1.001M}+
 [\sqrt{.000048153}|a_1|+\sqrt{2.354\,10^{-11}}|a_2|]/\sqrt{.0998}.
\]
The actual measurement error of a continuous source can be added to this expression using \(1.533/\sqrt{.0998}\) times its ordinary complementary dual. This estimate keeps the coupling to arbitrary radial zero-end tests.

## Source bound under a verified shift

Let \(e_W\) be the larger of the two retained weighted errors, including regular parameter rows, and \(e_N\) the ordinary retained error including the two cut maps, independent metric normalization and the directly tested reference equations. If the two source comparisons certify a shift \(\sigma_s>0\) after reserving an ordinary retained square \(\mu_s>0\), the extra source diagonal for the encoded defect is bounded by
\[
 34 e_W^2+e_N^2/\mu_s+306 e_Z^2 .
\]
Indeed split the retained weighted load and the complementary inverse-energy load between the two existing parameter rows and the candidate defect with the \(17/16,17\) Young inequality. The complementary bound first uses the field factor \(9/8\). The two scalar comparisons have the normalizations in the signed-source proof. A zero encoded remainder center contributes no further terminal cross entries. Thus the square root of this diagonal divided by \(\sqrt{\sigma_s}\) bounds the distance from the actual inverse image to \((u,a)\). For the reconstructed \(C^2\) trial also add the measured \(H^1\) norm of its quintic correction. For a measured reference forcing add its three source-error prices in the corresponding norms before forming the three squares. The difference between that continuous reference forcing and the nonlinear Gauss source at R596 has its own physical Taylor terms. [Matched trial evaluator](r508_physical_material_integral/material_terminal_c2_field_change.py) · [Source Schur normalization](2026-12-08-e68bc6c3-R604-signed-source-schur-on-the-material-meridian.md)
