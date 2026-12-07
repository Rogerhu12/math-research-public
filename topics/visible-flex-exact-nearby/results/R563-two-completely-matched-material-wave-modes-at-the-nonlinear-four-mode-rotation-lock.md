# R563. Two fully matched material wave modes at the nonlinear four-mode rotation lock

At the R556 nonlinear \(P_3,\alpha_{1693}\) solution take the two R547 incident heights \(j=10,13\) evaluated at the frozen R497 turning times. Each is prescribed at the corresponding genuine moving turn. Use the complete R559 raw positive-cap graph at each end and every angular mode, including the mean, in the intervening negative-band evolution. For rows from the south and columns from the north the four values of minus the material Wronskian satisfy

| \(j_S\backslash j_N\) | 10 | 13 |
| --- | --- | --- |
| 10 | \([.271703244,.282726688]\) | \([-.000622714,.010363775]\) |
| 13 | \([-.001997863,.011749030]\) | \([.024376993,.043616825]\) |

Thus the determinant is greater than \(.00650154\) and the Euclidean inverse norm is at most \(44.0665\). This is the two-dimensional compression on the nonlinear projected field. The unprojected nonlinear equations and the Schur coupling to other incident channels remain open. The R556 estimate for the scalar correction uses \(v_b-q_3+xd_1A_3+\widetilde z\) with \(\|\widetilde z\|_{H^1}<2.135728\,10^{-9}\). All coefficient comparisons below are relative to \(v_b\). The frozen augmentation keeps its prescribed \(+q_3\) profile.

## Moving both input circles

Write \(R_*,R_b\) for a true and frozen turning time and use inward distance \(t\) from \(R_*\). Let \(L=2^{-16}\). Set \(\sigma(\tau)=\tau+(R_b-R_*)\chi(t)\), where \(\chi\) is one on \([0,L/2]\), linear to zero on \([L/2,L]\), and zero farther in. Use this independently at the two ends. It is increasing, Lipschitz, and fixes the common section \(m=5.45176731631273\). Composing a repaired R547 trial in its canonical position and momentum with \(\sigma\) preserves both endpoint data and gives the old source \(\sigma'b_0(\sigma)\) for the pulled-back Hamiltonian \(\sigma'K_b(\sigma)\). No derivative of \(\sigma'\) occurs.

Add the [localized clock price](../notes/r508_physical_material_integral/projected_wave_turn_alignment.py) to the [R556 weighted Hamiltonian differences](../notes/2026-12-07-e68bc6c3-R556-weighted-hamiltonian.md). For a coefficient \(g\), use \(\delta\sup |g'|\) on the clock support and \(\sup|g|\,|\sigma'-1|\) on its ramp, with \(\delta=2.501\,10^{-11},4.501\,10^{-10}\). The ramp has total variation \(\delta\). With weight \(1/\sqrt\kappa\), the two integrals use \(2\sqrt{L/\mu_{\min}}\) and \(\delta\sqrt{2/(L\mu_{\min})}\), where \(\kappa\ge\mu_{\min}t\) and \(\mu_{\min}=20.5006,2.2586\). For \(V\) differentiate the curvature term and bound the remaining old \(F\) term twice using \(|F_b|<1.885\,10^{-9}\). R525, the true root jets and the aligned R556 collar bounds give \(|k_b'|<21,2.30\) on these two small supports, including the interval between the two roots. The checker evaluates the entire physical angular circle and the remaining interval up to the start of the exterior curvature comparison. It yields
\[
 \sqrt{\kappa_b(\sigma)/\kappa_*}<1.012109,\quad1.011167
\]
on the respective complete halves, including the limiting endpoints. It encloses the unweighted and reciprocal-weighted changes of \(A,A_\theta,c,c_\theta,d,d_\theta,V\). Clock data, root movement and the true coefficient integrals are independently priced.

## Strong and primitive propagation

Use the exact sheared momentum \(\widetilde\pi=\pi+\beta h\) of R556 with lower integration limit \((v_b)_\tau\). Take the trial sheared momentum to be the frozen canonical momentum at \(\sigma(\tau)\). The raw source is \((\tilde s,\tilde r-\beta\tilde s)\). Denote \(H=|\delta c|\|h_\theta\|+|\delta A|\|\pi\|+|A\beta|\|h\|\) and use the differentiated product rule for \(H_\theta\). For the primitive, write the extra raw momentum source as a divergence plus a zeroth-order term. Their physical \(L^2\) bounds are
\[
 U=|\delta c|\|\pi\|+|\delta d|\|h_\theta\|+|c\beta|\|h\|,\qquad
 Z=|A\beta|\|\pi\|+|\delta V_{\rm weak}|\|h\|+|c\beta|\|h_\theta\|+|\beta|H .
\]
These formulas use the complete sheared weak potential, including \(A\beta^2\). The strong momentum source uses the ordinary differentiated divergence and the complete strong potential. All old trial geometry and signed source integrals are the authenticated four R547 columns with their linear endpoint repairs. The old momentum numerator satisfies \(\|\pi\|\le2.05\|P\|\), \(\|\pi_\theta\|\le2.05(\|P_\theta\|+57\|P\|)\).

Use \(E_4^2=\langle D h_\theta^2+A\pi^2/\kappa+4 h^2/A\rangle\) and \(E_w^2=\langle h^2/A+|\partial_\theta^{-1}(\pi-\bar\pi)|^2/(\kappa D)\rangle+\bar\pi^2/\kappa\). The genuine inward propagation gains for \(E_4,E_w\) are bounded by \(6.08886,6.64697\) south and \(1.92399,2.18020\) north. For the weak norm the new source costs \(3.91H+(6.94U+2.32Z)/\sqrt\kappa\). Indeed the physical nonconstant frequencies start at three, and the constant is retained orthogonally. Use \(D^{-1/2}<6.94,\ A^{-1/2}<3.91,\ A^{1/2}<4.94,\ D^{1/2}<1.83\). The old source in this norm costs \(4.9B_0+9.2B_0/\sqrt\kappa\). The strong weighted estimate uses \(1.83H_\theta+7.84H+4.94\|\delta r\|/\sqrt\kappa\). In the old source cost the ratios of the old and new \(A,D\) on matched times change their square-root factors by less than \(1.001\): use \(|\delta C|<.000032\), \(|\delta W|<6\,10^{-6}\), the metric log bound and the extra root displacements from the clock calculation. The checker uses \(1.003\) to include the \(\beta s_0\) term. The time substitution is made before applying the original reciprocal integrals.

For the two inward errors let \(L_w,L_4\) and \(R_w,R_4\) denote the complete partial-interval bounds at the common section. The [two-endpoint Wronskian identity](../notes/2026-12-07-e68bc6c3-R558-matched-compression.md) bounds its quadratic remainder by
\[
 .3951\min(L_wR_4,L_4R_w)+1.20\left(L_w\int_S^m B_R+R_w\int_m^N B_L\right).
\]
This follows by physical angular integration by parts in the primitive variable, including the momentum mean. It uses the true \(\kappa_m<.156073,\ A_m<3.099\) and \(\kappa<.92\). The first-order term uses the cheaper of the two full signed old-source tests, plus the genuine bilinear coefficient action. Besides \(\delta A,\delta c,\delta d,\delta V_{\rm weak}\), that action contains the mixed momentum-height coefficient \(A\beta\) and the mixed angle-height coefficient \(c\beta\).

## Genuine conormals and output

The [localized raw graph estimates](../notes/2026-12-07-e68bc6c3-R556-localized-raw-conormals.md) use a fixed positive trial on each cap. Their all-root Dirichlet-tail maximum includes the frozen incoming height used here. Hence its original trace repair, volume and seam bounds apply to that fixed height throughout the actual turn interval. Only the direct endpoint conormal requires changing the evaluation of its prescribed trial numerator. The [two endpoint checks](../notes/r508_physical_material_integral/projected_incident_momentum_shift.py) bound the change in this numerator by \(3.53\,10^{-9}\) south and \(2.12\,10^{-8}\) north. Multiply by \(2.05\) for conversion to physical momentum. Also add \(0.000011\|P\|+.00005\|h\|\) for changing \(1/(w^2W^{3/2})\) and for shearing. The multiplier estimate uses the genuine same-latitude \(|\delta W|<2\,10^{-6}\) at the root, \(|\partial_\tau W_b|<65\), \(|u|<1.01\), and the actual two root shifts. Thus all four port charges concern the same fixed heights and momenta as the pulled-back wave trials.

Use the actual R556 distributed-impulse tests \((9.31717,5.66)\), \((7.18630,4.80)\) for the mixed terms and its full two-root \(T_{12}\) bound \(111.477129\) for the double conormal discrepancy. The trial arrived heights have the complete physical Gram bounds \(.190847441,.483151677\). This gives each interval in the table after enclosing either endpoint's signed Wronskian and adding the full errors. The four entries are enclosed independently. Integer interval multiplication gives the determinant lower numerator \(6501543773677042\) over \(10^{18}\). The adjugate Frobenius norm gives the stated inverse bound.

The [directed Q210 calculator](../notes/2026-12-07-e68bc6c3-R563-complete-physical-block.mjs) and [short receipt](../notes/2026-12-07-e68bc6c3-R563-complete-physical-block-receipt.json) retain all four body, static, mixed and double costs. The localized time and endpoint observers used runs 47804020613 and 47804509369. The complete polar graph estimates used run 47798850383.

## The one-sided closure row

The displayed interval matrix also encloses the actual northern matching discrepancy against the two specified northern heights. For this interpretation launch each northern test wave with the adjoint raw conormal \(\Lambda_N^*h_j\), using the same outward convention as for \(\Lambda_Nh_j\). The negative-band material Hamiltonian preserves its Wronskian. At the northern turn the pairing then gives \(\langle p_{\rm arr}-\Lambda_N h_{\rm arr},h_j\rangle\), with the single common sign determined by the table convention.

To check the cost, the positive-annulus volume form is self-adjoint. Its only nonsymmetric term is the raw boundary perturbation at the old polar cut. Its transpose has the same complete two-sided R559 relative form bound \(\delta\). The [whole-cap Poisson argument](../notes/2026-12-07-e68bc6c3-R547-material-polar-poisson.md) compares either realization to the same natural extension \(z\) through \(\|d\|_0\le\delta\|\chi z\|_0/(1-\delta)\). The latitude refinement only changes the evaluation norm of this very same \(d\). The compact positive trial, and the lift repairing its turning trace, vanish on an open collar of the old cut. Therefore their strong volume error, every seam flux and the directly tested conormal are identical in the adjoint realization. Integration against the appropriate opposite Poisson extension gives the identical full \(L^2\) error about the same trial numerator. The shear at the turn is real multiplication and is unchanged upon transposition. All mixed and double error estimates above use only those \(L^2\) bounds. This proves the same four intervals and determinant bound for the north-adjoint test, without a symmetry assumption on the raw graph.

The [complete optical Fourier tail estimate](../notes/2026-12-07-e68bc6c3-R563-finite-heights-in-optical-coordinates.md) is available for all seventeen incoming height coordinates at each end.

## Fifteen incident material heights

The [fifteen-column extension](../notes/2026-12-07-e68bc6c3-R563-correlated-material-compression.md) proves that the complete one-sided closure matrix on indices 8 through 24 with 19 and 23 omitted has Euclidean inverse norm below **114.251** on this same nonlinear P3 rotation lock. The true positive raw and adjoint raw graphs and the entire negative angular propagation act before these finite input and output tests. The sixteen core-corner comparisons all contract with one signed physical Gram estimate and common weights at radius below **.910553**.
