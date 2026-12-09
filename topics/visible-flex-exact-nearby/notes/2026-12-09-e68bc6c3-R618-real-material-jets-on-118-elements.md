# The complete real material jets on 118 open elements

At the R607 lock the R618 Gauss response with zero phase datum meets the R600 real .001 threshold on every point of elements 1988–2031 and 3094–3167 (zero-based). These groups contain 44 and 74 elements. Element 3159 contains the northern turn. The response includes both caps, both gauges, the metric and frozen-profile coordinates and the original phase control.

| Physical real quantity | 1988–2031 | 3094–3167 |
|---|---:|---:|
| \(|h|\) | \(1.929847\,10^{-10}\) | \(2.631276\,10^{-10}\) |
| \(|h_\tau|/w\) | \(4.809138\,10^{-7}\) | \(5.164208\,10^{-7}\) |
| \(|h_\theta|/w\) | \(4.473226\,10^{-8}\) | \(8.236623\,10^{-8}\) |
| \(|H_{ss}|\) | .000391930 | .000332378 |
| \(|H_{s\theta}|\) | .000447658 | .000262905 |
| \(|H_{\theta\theta}|\) | .000025189 | .000035357 |
| \(|h_\tau|/w^2\) | \(4.386071\,10^{-7}\) | \(3.282806\,10^{-7}\) |
| \(|h_\theta|/w^2\) | \(4.079710\,10^{-8}\) | \(5.235893\,10^{-8}\) |

On elements 0–1 and 4116–4118, the radial Hessian bounds reach .105417 and .088300. Both cut traces separately meet the .0002 polar and .001 radial/angle thresholds. The complex angular strip and integrated phase conditions remain open. [Both original cuts](2026-12-09-e68bc6c3-R618-two-physical-cut-energy-budgets.md).

## A local continuous radial complement

Write \(y=\Pi y+z\), where the original per-element projector preserves the two heights and projects the material derivative onto \(P_5\). Then \(z(\partial I)=0,\ z'\perp P_5,\ z\perp P_4\). The last property follows by integrating a polynomial primitive against \(z'\). Angular derivatives have the same properties. On an interval of length \(h\), \(\|z\|_2\le h\|z'\|_2/11\). With \(N=1062,\ q=Nh/11\), it follows that \(\|z_\theta\|_2\le q\|z'\|_2\). Arbitrary zero-end extensions of \(z\) and \(-\partial_\theta^2 z\) are legal field tests on the full annulus. Both natural cap evaluations are exactly zero on these tests.

At each of seven samples condition both Schur graphs on all six ports. For derivative order \(d\) and strip \(b\), the angular mean of the covariance uses diagonal weights \(m_j(3j)^{2d}\cosh(6jb)\). Contract the six rows of \(Y^*P^{-1}Y\), allowing \(2.1\,10^{-13}|Y|^t|P^{-1}|\,|Y|\mathbf1\) and both stored grid/FFT radii. Sum the two oriented means before taking the square root. The common-weight residual and scalar-port prices give twelve simultaneous \(L^2_\theta\) bounds per sample. Invert the seven-point Legendre evaluation matrix over the rationals and use \(P_\ell'=\sum_{k<\ell,\ \ell-k\ {\rm odd}}(2k+1)P_k\) for the reference derivative.

Freeze the original comparison multipliers at the signed Fourier/time center on the element and write their true norm changes as \(e_A,e_E,e_D\). For a retained polynomial \(v\), put \(p=\|v'\|,\ a=\|v_\theta\|\). In the radial slot of \(B(v,z)\), the frozen \(Av'\) cancels completely. The remaining bound multiplying \(\|z'\|\) is
\[
 R=e_Ap+e_Ea+\|E_c\|\|P_6^{\rm only}v_\theta\|.
\]
In the angular slot, only time degree five of \(v'\) and degrees five and six of \(v_\theta\) survive from the frozen terms, at cost
\[
 Q=e_Ep+\|E_c\|\|P_5^{\rm only} v'\|+e_Da+\|D_c\|\|P_{5:6}v_\theta\|.
\]
Here all norms include the physical cosine or sine mass. The signed value term on \(z\) reduces the principal coercivity by at most \(V_+(h/11)^2\). When the full principal matrix has a positive lower bound \(\lambda\), use \(R+\min(1,q)Q\) in the \(\|\nabla z\|\) estimate. Independently the radial lower bound \(a_{\min}-2E_+q-D_+q^2-V_+(h/11)^2\), when positive, uses \(R+qQ\) in the \(\|z'\|\) estimate. This alternative applies also on eligible negative-curvature cells.

For \(z_\theta\), commute the projected operator with \(\partial_\theta\). Apply the two preceding cancellation formulas to \(\Pi y\) and the derivative of each frozen multiplier. The derivative of the remaining compressed difference has norm at most \(2N\) times its original norm. The action on \(z\) costs the measured full principal commutator times the newly enclosed \(\|\nabla z\|\). In both degrees the original source contributes its derivative-complement cost \(Z(e_f-\delta\xi e_g)N^d\), and the true metric and frozen-profile sources contribute their local \(L^2\) bounds. The seven-point interpolation then uses the true complementary point norm \(\sqrt{hR(s)}\) and the smaller of the applicable derivative estimates. The calibrated trial and supported physical polar lift are counted independently. Each upper bound retains its own reference source and operator.

For the residual in the original-control system use the separate continuous source components. The five-source residual \(e_f\) costs \(8.84\,10^{-16}\) in the derivative dual. In the signed original phase gate the complementary field errors on the uncalibrated pulse and the two mean corrections, read from job 147615478791, are respectively \(<3.350931\,10^{-12},6.272164\,10^{-6},2.031431\,10^{-5}\). The mean multipliers are \(<3.358096\,10^{-11},1.002192\,10^{-11}\). Add the original pulse source uncertainty \(1.533(1.531\,10^{-9}+3.64\,10^{-10}+3.3\,10^{-11}+1.47\,10^{-14})\). These are the positive terms in the derivative-dual variable \(s_z\) of the original gate. Their sum is \(<2.959001\,10^{-9}\). Hence \(Z(e_f-\delta\xi e_g)<9.23939\,10^{-16}\), using \(|\delta\xi|<1.349704\,10^{-8}\). On an unrestricted material test the additional retained cost is \(2.533(1.644\,10^{-17})\), so the ordinary field-test dual is \(<9.65584\,10^{-16}\). [Continuous five-source residual](2026-12-08-e68bc6c3-R618-complete-continuous-source-complement.md) · [Physical control, both mean corrections and continuous gate](r508_physical_material_integral/material_terminal_original_phase_gate.py).

For each open cell the executable uses 256 time intervals and simultaneous convex combinations of the twelve angular observations. It transports the flux and its angular derivative and applies the projected radial equation. Element 2032 was priced separately. [Angle means](r508_physical_material_integral/material_terminal_complete_angular_sweep.py) · [Element residuals and physical jets](r508_physical_material_integral/material_terminal_paired_cell_complement.py).

| Interval | Artifact | ZIP SHA256 |
|---|---:|---|
| 0–1 | 16239747355 | 096f94e2885ef82d72e80f6655bd47f19d6556eed5e646eb4af67efbe2d5f2a8 |
| 1988–2031 | 16240375142 | c354a8506df916f40c6bb520a6aec62f3f72b1ea2d3c6e6b3b69e8d9df9633d8 |
| 3094–3167 | 16239747408 | 4b4930be21b8b6a7a5e931557391a075f7e2b7ade7795eb6c1a0aba2224284c1 |
| 4116–4118 | 16239573274 | 70cd79c761c9b8189bcad8d9f38a8cab774a358ed72300d426f0e4edb1a339a0 |

[Four independently verified intersections](https://github.com/Rogerhu12/math-research-public/actions/runs/48209071011).

## First measured layer of the full meridian

The two signed exterior graphs were both available on 53 additional intersections of the original 100-part common partition. The material calculation above gives continuous prices on 2,196 further elements. Together with the four original intersections, 2,319 distinct whole elements have measured values. The real eight-slot maximum is below .001 precisely on 400–2031, 2033–2242 and 3094–3167 among them, a total of 1,916 elements. This includes both true turns. Element 2032 has its separate earlier real certificate. On elements 0–399 and 4116–4118 at least one of these upper bounds exceeds .001. Both endpoint cuts retain their separate stronger trace results. The 1,799 other elements await their two graphs.

The partial cover includes all eight physical components at four imaginary angular offsets, with measured indices and the complete original time mesh. The .0009 seven-component and integrated-phase tests use their own criteria. The 14 new pricing jobs reuse all four earlier files and omit 2032 from new computations. The collector verified range, hashes, distinct coverage and finite entries. Its result is artifact 16241525975, SHA256 b1e21fe4ccbe3791c223d99d3e43600002c03305651c4d5356e1d1ad42578980. [Actual layer and collector](https://github.com/Rogerhu12/math-research-public/actions/runs/48211065667) · [Manifest and element reader](r508_physical_material_integral/material_terminal_layered_cell_cover.py).


## Second measured layer

The nineteen newly available pairs of signed graphs cover elements 2243 through 3008, inclusive. All 766 satisfy the .001 real eight-component bound on the entire closed element. The plan first verified the digests of the previous 57 intersections and retained their 2,319 elements. The collector checked each new interval, its member hashes, the entire 4,120-node mesh, finiteness and disjoint coverage. Element 2032 has its independent certificate.

Of the 3,085 measured elements, the original pressure bounds certify 2,682. The separate positive-wing comparisons certify a further 324, 69 and 5 of the same original 403. Thus 3,080 in the measured set pass and the independent element 2032 brings the total to **3,081 of 4,119**. Five measured elements still have a real bound over .001 (88, 398, 399, 4116, 4117). There are 1,033 elements with no joint graph measurement in this release. All counts refer to the same complete R618 material correction at the selected R607 field. [Positive-wing bounds](2026-12-09-e68bc6c3-R618-positive-dirichlet-pressure-on-324-elements.md).

On the physical angular strip \(|\Im\theta|\le .0009\) the collector also reads the seven R605 velocity inputs, omitting only the radial Hessian. Of the 1,944 mesh intervals intersecting the closed negative band, 1,858 have data; all 1,858 have seven-component maximum below .000660819. This count excludes the separately treated element 2032. The root-and-shoulder test selects elements 1215, 1216 and 3159 by intersection with the two \(\pm.000151\) pads around the true R612 roots. Their maxima are below .000292488, .000291532 and .000098921, respectively; their current bounds exceed the original physical threshold .000001982. The joined file contains the four separate real and complex angular widths and all eight components.

The collector artifact is 16247082714, ZIP SHA256 03031600ded7514eae4951a65140a9db8a6644b717aafdf9ab14062875f38590. Each of its 76 interval entries fixes its own source archive by SHA256. [Second layer, five pricing jobs and collector](https://github.com/Rogerhu12/math-research-public/actions/runs/48223184691).

| Job | Actual pull UTC (2026-12-09) | HEAD |
|---:|---|---|
| 148028260291 | 03:44:52.903205034Z | ac4bdf948c4a350d8867f16888cbd7254184244d |
| 148028449357 | 03:45:16.404732366Z | e65991393b1d7677815dd29e1d9f5093dbc8e7a6 |
| 148028449366 | 03:46:08.131904689Z | 46a320eca5607055bb8be7822d2fc86f7d054051 |
| 148028449401 | 03:45:15.984207595Z | e65991393b1d7677815dd29e1d9f5093dbc8e7a6 |
| 148028449481 | 03:45:18.160903238Z | f8432ab562bd6e951afe45fd4b5a4d21a11b890f |
| 148028449507 | 03:46:13.659454818Z | 46a320eca5607055bb8be7822d2fc86f7d054051 |
| 148029334072 | 03:47:28.644233495Z | e8937069ce5ad12074033e825f9185f35dede3a0 |


## The complete negative band and the two physical trajectories

At the selected R607 lock the finite R618 response with zero phase datum satisfies the scalar-state conditions of the [moving-angle estimate](2026-12-09-e68bc6c3-R618-moving-angular-foot-budget.md) on **every one of the 1,944 elements** meeting the negative band. In the third layer both graph faces became available on common intersections 74, 75 and 77. All 96 new elements pass the real eight-component bound .001; the previous 76 intersections retain their verified hashes. On 1,943 distinct elements the physical seven-component maximum for \(|\Im\theta|\le.0009\) is below .000660819. On the remaining element 2032 the independent eight-component maximum on that strip is below .000883068 and the real maximum is below .000755430. The measured intervals include both true roots. The closed .000151 root pads fit in cells 1215, 1216 and 3159 with seven-component maxima below .000292488, .000291532 and .000098921. [Independent matching element](2026-12-08-e68bc6c3-R618-continuous-radial-flux-observations.md).

Add the held scalar pulse \(\delta\xi\,d_1A_3\), with \(|\delta\xi|<1.349704\,10^{-8}\). Its seven-slot cost per unit is below .00513. Its support lies within cells 3142–3158 and misses both root pads. On that support the original four-case bound on the real radial Hessian of the field response is .000332378. For the pulse the real radial Hessian has bound \((1+4.42\cdot7/2048)2.32(1.124)^2<3\) per unit, using \(H_{ss}=(\partial_\tau^2-u\partial_\tau)/w^2\). Thus the field and pulse together meet the real .001 radial-Hessian input on the entire negative band. [Pulse and metric support](2026-12-08-e68bc6c3-R596-uniform-direct-phase-retraction.md).

Use the aligned seven scalar slots of the moving-angle proof. The already locked R607 field costs less than \(10^{-6}\) relative to R596, including the previous rotation reset. The seven-slot conversion factor is below 1.01 throughout the full permitted amplitude interval. In the middle the resulting bound is \(1.01(.000883068+10^{-6}+.00513\cdot1.349704\,10^{-8})<.000894\). On the pads it is \(1.01(.000292488+10^{-6})<.000297\). These lie inside the .001 and .00035 domains, respectively. The bounds hold along the segments. On the shoulders each actual alignment has amplitude below \(2\,10^{-12}\), so \(|J-1|<1.30\,10^{-7}\), \(|J_t|<.00690\). In the radial Hessian row the additive coefficient multiplies only \(h_\tau/w^2\), below .000293 on both shoulders. Even composing forward and inverse alignments adds less than .0000041 there; the .00101 real allowance used to extend the radial Hessian in the moving-angle calculation covers this cost. In the middle the alignment is the identity. [Physical jet conversion](2026-12-08-e68bc6c3-R605-state-dependent-root-jets.md). Both original roots move with the metric. At the lock \(|\eta|<10^{-13},|\xi|<1.699863\,10^{-7}\); even after the measured increments \(|\delta\eta|<1.85154\,10^{-12},|\delta\xi|<1.349704\,10^{-8}\), both parameters stay within \(10^{-7},2.171\,10^{-7}\). The frozen-profile coordinate remains in the Gauss equation. [Selected field and full parameter comparison](../results/R609-analytic-characteristic-labels-at-the-explicit-physical-rotation-lock.md) · [Four root and shoulder prices](2026-12-09-e68bc6c3-R618-enlarged-physical-root-prices.md).

On both actual legs every partial trajectory in the fixed northern coordinate moves by less than .0000755190. On the wider moving strip the terminal angular flow derivative is below 1.918. The .00005 Cauchy gap and both label variations in the cited transport inequality apply along this direction. The two final foot residuals, absolute untransformed speed integral and nonlinear iteration neighborhood require separate bounds.

The third cover is artifact 16248202563, ZIP SHA256 442568d1f4cd15e43be6bf9af71900bac3dcb0ad20823a07a3b17a7a7d004d77. [Plan, three new intersections and continuous collector](https://github.com/Rogerhu12/math-research-public/actions/runs/48226173609).

## Element 88 and the complete real count

For a real trigonometric coefficient with Fourier terms \(a_j\), projection of \(e^{ijX}f\) back onto the original band deletes at most \(|j|\) coefficients of a polynomial \(f\) supported there. Each deleted coefficient is bounded by \(\|f\|_\infty\). Hence the contribution of \(a_j\) costs at most \((1+|j|)|a_j|\|f\|_\infty\). Center each positive diagonal at its stored upper magnitude less its oscillation radius. Retain the excess in the upper magnitude, the first absolute Fourier moment, the finite operator uncertainty times \(\sqrt{709}\), and both actual parameter sources. Apply the same comparison to the odd mixed coefficient. Both true cap graphs remain in the pressure formula. [Projected coefficients and retained diagnostics](r508_physical_material_integral/material_terminal_projected_polar_products.py).

Element 88 now passes with real \((|H_{ss}|,|H_{s\theta}|,|H_{\theta\theta}|)<(.000825478,.000253836,.000239346)\). The other five components are below \(4.021\,10^{-7}\). On 398 and 399 the radial Hessian bounds remain .004036320 and .005511029. On 4116 and 4117 the mixed Hessian bounds remain .028832364 and .002894509. Of 3,181 elements measured in the common cover, 2,778 pass the initial real test. Successive positive-wing comparisons certify 324, 69, 5 and 1 additional distinct elements. With 2032 independently certified the complete real count is **3,178 of 4,119**, with four measured upper bounds over .001 and 937 elements awaiting graph coverage. The five-element price is in artifacts 16247403038 and 16248052496, ZIP SHA256 172c015902eb45b8372c2c672aefe3799197aea07c541f0b3457560cf31f3713 and b0d6e5dfb3988dc817c9b2e2cc29d7412be5330598a9384002e35e4c15de647c. [Two physical computations](https://github.com/Rogerhu12/math-research-public/actions/runs/48226172026).


## Fourth layer on the northern positive wing

The fourth set difference found four new common intervals, 78–81, containing 171 further whole elements. Every new element passes the real .001 test for all eight components. The collector pin for the 79 previous intersections contains 3,181 distinct indices. Together the 83 intervals contain 3,352 elements, of which 2,949 pass the original pressure test. The 399 additional positive-wing certificates and the independent result for element 2032 give **3,349 of 4,119**. Four measured cells have upper bounds over .001 and 766 still await graph coverage. The 1,944-element negative-band statement above already includes its two physical turns.

The complete cover is artifact 16248538476, ZIP SHA256 3fd750460b9d410af7d5a46e69ca98db5cf11d933487debfa0e377029045dd72. Its four new sources are artifacts 16248934945, 16249289001, 16250000663 and 16250205374, in interval order. [Verified plan, four positive intervals and collector](https://github.com/Rogerhu12/math-research-public/actions/runs/48229843623).

## Frequency-resolved positive comparisons

Write \(\widehat u_j=(2\pi)^{-1}\int u(X)e^{-ijX}\,dX\) and \(n_j=3j\). On each homogeneous positive interval fix diagonal medians \(a,d>0\). All the estimates below apply either to the entire actual field or to the field after subtracting the known scalar trial. In the latter case its exterior projection tail is returned to the radial, angular and value sources, its height is returned at the two boundaries, and the actual cap slope and radial Hessian are restored at the target. Reverse the material clock on the northern collar.

Use \(\widehat p_j=a\widehat u'_j-\widehat r_j\), with the actual coefficient differences and physical sources in \(r,s,f\) as in the positive Dirichlet proof. The equation reads \(a(-\partial_t^2+n_j^2d/a)\widehat u_j=-\partial_t\widehat r_j+\widehat f_j-in_j\widehat s_j\). Put \(G(t,s)\) equal to its normalized scalar Green kernel on the actual collar interval. The interior heights supply Dirichlet data; at the northern outer cut use the actual positive Robin amplitude and retain the complete cap error, including its constant row and northern homothety. After the exact delta cancellation in \(p\), the four operators taking volume input to height and pressure have kernels \(G,G_s,G_t,\operatorname{reg}G_{ts}\). Integrate their absolute upper bounds over each source cell in sixteen pieces, for each whole target time interval, at every \(0\le j\le354\). The \(j=0\) kernel and boundary source are included explicitly.

For a stored coefficient \(b\) and current constant \(b_*\) use the constant gap for order zero. For \(m\ne0\) use the smaller of its known amplitude and the stored absolute first angular moment divided by \(3|m|\). The full known \(m=-708,\ldots,708\) range suffices for products with input and output orders through 354. A remaining operator error of size \(\epsilon\) on this finite space adds \(\epsilon\|u\|_2\) to each complex coefficient estimate. Take the minimum with the complete \(L^2\) estimate and the established angular commutator estimate divided by \(|n_j|\) for nonzero \(j\). This procedure uses both signs of every nonconstant Fourier coefficient and reuses the true model error, the metric and frozen-profile columns.

Start on every cell with the independently certified angular \(L^2\) height, first and second angular derivatives, and the pressure recovery bounds for \(u'\) and \(\partial_\theta u'\). These supply modewise initial bounds at every time in the cell. Each convolution bounds the actual input \(r,s\) for those same functions. Each Green integral consequently bounds the actual field and pressure on every target cell. Intersect the old and new heights and slopes, then reuse these enclosures. Each finite iteration is valid by induction whether or not the iteration matrix has spectral radius below one. Finally sum the complex absolute values with multiplicity one at zero and two at every positive \(j\). Use the physical first/mixed/angular formulas, the true projected Codazzi equation and both physical boundaries to recover the eight real components.

The upper bounds for the two remaining southern elements are

| Element | Radial Hessian | Mixed Hessian | Angular Hessian | Largest of five other components |
|---:|---:|---:|---:|---:|
| 398 | .000110032 | .000443323 | .000014576 | .000000529 |
| 399 | .000160339 | .000849978 | .000015137 | .000000904 |

The northern radial Hessian bounds on 4116 and 4117 improve to .003632242 and .002585543. Their mixed bounds remain .028832364 and .002894509. With the two new southern passes the verified real count is **3,351 of 4,119**, with two measured upper bounds over .001 and 766 elements still awaiting the common graph. This accounting includes the separate 2032 certificate exactly once. The source and trial centering directly include the physical frozen-profile and metric columns on both collars. [Frequency-resolved consumer](r508_physical_material_integral/material_terminal_fourier_positive_cells.py).

The four material-element archives in element order 398, 399, 4116 and 4117 are 16249717670, 16250191083, 16249669488 and 16249757750. Parents and five physical outputs per window are retained in `fourier-polar-green.npz`. Each job read both instruction files without change. The first three pulls, in job order 148052931973, 148052932265 and 148052932288, were at 04:42:53.058707055, 04:42:52.960488566 and 04:42:56.989057837 UTC on 2026-12-09 at 814b5162ffe700c4c72cf35d4a363801ed85311c. Job 148052932392 pulled f55bf1a611a51ec2b6155821d57b7f378510e6d6 at 04:43:34.540628257 UTC. [Measured four-element ranges](https://github.com/Rogerhu12/math-research-public/actions/runs/48230534301).

## Fifth physical cover

Six newly complete intersections, numbered 82 through 87, contain 255 further elements on the northern positive wing. Each passes the strict real .001 bound for all eight components. The combined inventory now has 89 intersections and 3,607 elements. Of those elements, 3,204 pass the original two-graph estimate, and the successive positive-wing comparisons above certify 401 further distinct indices. With the independent result for element 2032 the real total is **3,606 of 4,119**. Elements 4116 and 4117 still have measured bounds above .001. The other 511 elements await both required graphs.

The collected cover is artifact 16250681404, ZIP SHA256 `6832f199f773735a8cbf27068986836689b9bf07371dd6257173ff8e3f3fab3d`. The six individually hashed prices in increasing interval order are 16250742547, 16251320160, 16251160169, 16250845888, 16251325179, 16250850727. The four jobs checked both original instruction files after pulling the current tree. The plan pulled 77ac3168a7c2b2f96f829ffae509fd5b006aa9a7 at 04:57:57.454484682 UTC, the two price jobs pulled c891c74dcf3d693a435a88cdacb542fea722b359 at 04:58:19.524299485 and 04:58:21.930955553, and collection pulled c067e57c841051e989057081faabdc77a17d756f at 04:59:09.929592426 on 2026-12-09. [Verified set difference, six prices and collection](https://github.com/Rogerhu12/math-research-public/actions/runs/48232380813).

Long collars ending at the physical northern cut reduce the respective real bounds for \((H_{ss},H_{s\theta},H_{\theta\theta})\) to (.001404256, .001443411, .001076969) on 4116 and (.000950764, .001111659, .000759243) on 4117. These bounds retain the original Robin error, the northern metric variation, all 355 Fourier modes and the true height at the interior end. The interior height term in the mixed pressure for the longest interval is below \(1.9\,10^{-12}\) at either target. The radial and angular coefficient terms still exceed it. The full eight bounds and five contributions on each interval are in archives 16250629087 and 16251095963. Jobs 148061667954 and 148061667691 both pulled 652fdf073bdc0fcc46bb0356ea384f86b26b9337 at 05:03:59.928243229 and 05:04:00.060648103 UTC, respectively, with both rule files unchanged. [Complete positive collar observations](https://github.com/Rogerhu12/math-research-public/actions/runs/48233142989).

## Long northern collars and varying real principal coefficients

Use the material coordinate \(x=\tau_N-\tau\) on the northern positive wing. For \(n=3j\) the diagonal comparison equation on each time block is
\[
 -(a u')'+d n^2u=-r'+f-in s,\qquad p=a u'-r .
\]
The model for the actual northern Robin row, its constant and nonconstant error, the metric column, and the finite trial subtraction enter at \(x=0\). The height at the other boundary is that of the actual R618 response, bounded by the measured traces and independently by the free \(H^1\) trace kernel. True flux, rather than a one-sided derivative divided by the local coefficient, is the continuous interior boundary variable. Grouping original elements takes the maximum of every original coefficient and source bound on the group. For each homogeneous comparison coefficient its group representative is a chosen positive dyadic number.

Let \(\phi(0)=1,\ a\phi'(0)=a_N n\), and \(\psi(L)=0,\ -a\psi'(L)=1\). Extend both positive solutions through every internal interface by matching their heights and fluxes. Their positive Wronskian is \(W=\phi(L)\). The Green kernel is
\[
 G(t,s)=\phi(\min(t,s))\psi(\max(t,s))/W .
\]
The four volume kernels for \(u,p\) are \(G,\partial_sG,a(t)\partial_tG\) and the ordinary part of \(a(t)\partial_t\partial_sG\). The delta in the last expression cancels the explicit \(-r(t)\). For \(j=0\), \(G(t,s)=\int_{\max(t,s)}^L a(x)^{-1}\,dx\). Its regular mixed derivative vanishes, both boundary variables and the direct source remain.

For a block of length \(h\), put \(k=n\sqrt{d/a}\), \(\lambda=n\sqrt{ad}\), and \(z=e^{-kh}\). Scale each positive transfer by \(z\). Its diagonal entries are \(C=(1+z^2)/2\), and the off-diagonal entries are \(S/\lambda,\lambda S\), with \(S=(1-z^2)/2\). The scaled integral and increment of a forward homogeneous height with initial data \(y,p\) are
\[
 k^{-1}\bigl(yS+p(1-z)^2/(2\lambda)\bigr),\qquad
 y(1-z)^2/2+pS/\lambda .
\]
The backward analogues use the right endpoint and \(-p\). Disjoint source and target blocks therefore use exact positive integrals and the maximum endpoint factor on the complete target block. Inside the same block both reflection coefficients are \((\lambda y-|p|)/(\lambda y+|p|)\) for the outgoing solution at the corresponding end. Their interval boxes give upper Green factors before the integral of \(e^{-k|t-s|}\) is estimated. All exponentials in this new transfer use the alternating series for \(1-e^{-u/2^{20}}\) through order eleven, enclosure of the next term and twenty applications of \(v\mapsto v(2-v)\) with outward floating guards. This avoids cancellation in the Wronskian and accounts for variation in both positive principal coefficients across interfaces.

The residual convolution retains the true three material coefficients and the ordinary sources. Thirty-two successive intersections with the prior full bounds propagate the actual field and its flux. No assertion of spectral contraction is needed for this finite monotone enclosure. The proof uses the same \(\eta,\kappa\), two original physical boundaries, trial and polar restoration, and Codazzi recovery as the four-element comparison.

The sixth graph receipt covers 3,777 original elements in addition to the independent element 2032. Its four new disjoint material intervals are 3605–3686, 3687–3689, 3690–3772 and 3773–3774. The real eight-component test passes on 3605–3676. The remaining 98 new elements have an upper bound above .001. This gives 3,276 passes by the original graph observations. The 401 previously certified distinct positive elements and the independent 2032 still apply. Archives 16253165236, 16252930534, 16252098885 and 16252601916 contain the four intervals. The complete inventory is archive 16253110260, ZIP SHA256 `17c87ebd9d3adf1f5ab0f9d3c6d9b73b195fb8977b542108155b1acf71ace3a2`. [Sixth graph observations](https://github.com/Rogerhu12/math-research-public/actions/runs/48236836334).

On the true northern Robin collars, each of two complementary sets of lengths certifies element 4117. Taking the smaller verified bound for each slot gives the following complete real-element upper bounds. The last two columns are the first derivatives divided by squared material scale.

| Element | Height | Radial first | Angular first | Radial Hessian | Mixed Hessian | Angular Hessian | Scaled radial first | Scaled angular first |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4116 | 1.222149e−11 | 4.578325e−7 | 2.711269e−8 | .001091602 | .001114960 | .000771080 | .000046495 | .000002754 |
| 4117 | 1.184715e−11 | 4.461340e−7 | 2.188820e−8 | .000706952 | .000857219 | .000516612 | .000045571 | .000002236 |

Each run retained the eight components across its entire domain. Among elements lacking a previous fifth-layer certificate, its newly passing set is exactly `[4117]` in both archives. These are 16251114645 and 16252721510, ZIP SHA256 `83e81aa9f8f8dba74ea40aeda99ea856b57380e3b5a5db6fa81067c7656f265c` and `2835faa6f63256f5aab09c3aafbd87c0d324d390a8f3f2c1ad72a1626a695ec1`. The resulting count is **3,679 of 4,119**. Among the original graph elements 99 upper bounds still exceed .001. Another 341 elements await the corresponding pair of graph sections. Element 4116 still exceeds the bound in its radial and mixed Hessians. [Varying-coefficient Robin observations](https://github.com/Rogerhu12/math-research-public/actions/runs/48236842401).

The sixth-layer plan, measurement and assembly pulls on 2026-12-09 occurred at 05:33:02.429104285 UTC on 9ad6351138a4256b2561abf7157c6acdf6cb9ac6, 05:33:28.504473516 on 573f4717fa66b4ee1e1bceeacf19c1e319767d57 and 05:34:20.531264192 on 89f4c5483c63f2127e120df4c4238e77c7f58166. The two Robin jobs 148073924433 and 148073924771 pulled 9ad6351138a4256b2561abf7157c6acdf6cb9ac6 at 05:33:01.724882176 and 05:32:59.963847015 UTC. All five compared both instruction blobs successfully.

## The physical coefficient spectrum on the northern collar

Write the three positive-domain principal coefficients as \(A,E,D\) in the radial flux \(A h_x+E h_\theta\) and the angular flux \(E h_x+D h_\theta\), using the same orientation as the positive form. On the northern collar the original signed material channels are \(CJ,-MJ,XJ\). The positive comparison uses the negatives of the first and third channels. Orientation of the middle one disappears only after the modulus is taken in its error product. The real mean of each diagonal channel is retained with its sign.

For each physical time cell intersect all actual bank leaves. In each nonempty intersection recenter each of the 709 complex Fourier coefficients of its time cubic at the interval midpoint. If the rescaled halfwidth is \(r\), its deviation from the recorded midpoint value is bounded by \(r(|p_1|+r(|p_2|+r|p_3|))\), with the roundoff of the recentering and its scaled endpoints included. The union across subintervals gives \(w_{s,m}\ge |c_{s,m}|\) and a signed mean range for each channel \(s\). The array stores all orders \(0,\ldots,708\), including the normalization of the nonconstant complex coefficients as half the cosine or sine amplitude. All 24 original `rows.bin` hashes and the continuous native time grid are checked before the output is used.

Choose the positive block constants \(a,d\) as midpoints of the hulls of the signed means. Subtract each from its own mean range and keep all nonconstant modes. For the measurement difference use the original per-leaf grid error multiplied by 8.63, the independently verified Fourier arithmetic guard, and the full physical R607 change on that cell. Let their sum be \(\epsilon_s\). The compressed product obeys
\[
 \big|(\Pi_{354}(c_s v))_j\big|
 \le \sum_{m=-708}^{708}w_{s,|m|}|v_{j-m}|+\epsilon_s\|v\|_2 .
\]
Here \(v_{k}=0\) outside \(|k|\le354\). The lower-order source, the original natural Robin error including its mean, both physical scalar columns and the far trace enter independently. When using the \(L^2\) commutator estimate, multiplication by the residual followed by projection costs at most \(1062\epsilon_s\) after one angular derivative. The bound \(2(1062)\epsilon_s\) in the derivative budget permits either ordering of the projection and multiplication. The retained angular harmonics cost \(2\sum_{m>0}3m w_{s,m}\), separately from multiplication by \(w_{s,0}+2\sum_{m>0}w_{s,m}\). Each intersection used for tightening applies to two complete bounds for the same product.

For the 98 additional real graph elements, store their native seven-shape end traces and cell energies from the sixth layer. The two physical comparisons on each symmetric window use the original field and the field after subtracting the known meridian perturbation. Both return the true radial derivative before estimating the covariant mixed and radial Hessians. Every unpriced or excessive local value retains the previously certified upper bound. The pressure kernel, local slope conversion, and diagonal Hessian comparison are those already proved for the original positive Dirichlet observations; the window sizes in cells are \(4,8,12,20,32,48,64\).

The full signed coefficient tape intersects 1,285 physical bank intervals with the 650 original elements 3469–4118. Both original signed principal transfers now give element 4116 below .001. The smaller proved bound at each component is as follows.

| Element | Height | Radial first | Angular first | Radial Hessian | Mixed Hessian | Angular Hessian | Scaled radial first | Scaled angular first |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4116 | 1.222149e−11 | 4.426821e−7 | 2.311832e−8 | .000919605 | .000904488 | .000604063 | .000044956 | .000002348 |
| 4117 | 1.184715e−11 | 4.325566e−7 | 1.917663e−8 | .000599750 | .000709321 | .000410720 | .000044184 | .000001959 |

The long-domain observation in archive 16253308835 certifies exactly 3677–3772, 4116 and 4117 among the elements auxiliary to the preceding fifth-layer certificate. The shorter-domain observation in 16253751045 certifies 3735–3772, 4116 and 4117. The independently centered Dirichlet calculation covers the 98 new indices 3677–3774. It certifies every one up to and including 3772. Its final two elements have a mixed upper bound as large as .001013376. The retained spectra are archive 16252914146, ZIP SHA256 `cafb7aed452fff13902e5e972f4dcf3ca798feae3a81686f8e88b840cba30196`. [Actual signed spectra and both pressure calculations](https://github.com/Rogerhu12/math-research-public/actions/runs/48238613823).

The seventh ordinary graph assembly adds 3775–3858 and 3859. Its 95 retained intersections include 3,862 elements and exclude the independently verified 2032. Its 3,276 unmodified real graph passes survive, while the two new pieces need the positive pressure refinement. The cumulative real set is exactly **0–3772 and 4116–4118**, hence **3,776 of 4,119**. The 87 measured original elements 3773–3859 still have a component upper bound above .001. The remaining original graph intervals are 3860–4115, comprising 256 elements. The six-slot and two auxiliary first-derivative observations retain the actual material scale at every point, including the two true outer boundaries. The nonlinear iteration and the full optical problem have separate remaining estimates. [Seventh graph assembly and full real inventory](https://github.com/Rogerhu12/math-research-public/actions/runs/48238616112).

The exact source and archive hashes and all ten actual rule pulls are listed in the [signed north receipt](2026-12-09-e68bc6c3-R618-signed-north-observations.json).


## Complete graph intersection and 159 further positive elements

All 100 common radial graph intervals are available at the R607 lock. Parts 94–98 add the last 256 original cells. The new assembly checks the same physical clock, the disjoint interval map, the source hashes and all earlier measurements. It contains the four angular widths and all eight jet slots on 4,118 whole elements. The separate proof covers 2032. The full graph archive is 16253873783, ZIP SHA256 `82abee8146ce980aeaf95214f714c3aa573257921d7efb14291ef346a7406113`. [Full graph inventory](https://github.com/Rogerhu12/math-research-public/actions/runs/48240711618).

Take the 343 remaining measured real elements, 3773 through 4115. For each prescribed nominal window, the two measured Dirichlet heights are available from the actual graph. The added intervals clip at a measured endpoint or move one of the two ends towards the target. Each complete window retains the physical coefficients, the source estimates, the known field restoration, and the measured or independently bounded traces used in the positive pressure proof. Independently bound the four observations of the true radial derivative and its first angular derivative, from the original and the centered representation. Recover the physical Hessians before taking the componentwise intersection. Existing passes enter the cumulative receipt unchanged.

Of these 343 elements, 159 pass the complete eight-component test. The resulting real certificate covers **3,935 of 4,119**, namely 0–3914, 4035–4051 and 4116–4118. The 184 remaining strict upper estimates include one or more components above .001 on 3915–4034 and 4052–4115. There are no missing physical graph intervals. All eight job outputs are checked against the original mesh and their read sets against these 343 indices, without duplicates. Archive 16254539214 contains the component array for the entire new set and the cumulative original indices, ZIP SHA256 `ac66c2caaa56d4be93e4b3de1fb0e8a213b49f5f8e9dd87d10657882bbcf63a5`. [Eight positive pressure jobs and complete collector](https://github.com/Rogerhu12/math-research-public/actions/runs/48240788941).
