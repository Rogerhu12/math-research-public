# Seven angular bands at the four-mode physical rotation root

At the nonlinear point of R556, the complete mixed compression of R566 has inverse norm below **12**. Use the seven consecutive bands with lower endpoints \(J_i=2^{21},2^{20},2^{19},2^{18},2^{17},2^{16},2^{15}\), and thresholds on \(j\,\mathrm{dist}(j\alpha+b/j,\mathbb Z+1/2)\) of \(T_i=384,1250,1300,2200,3000,6000,6000\), respectively. The first band stops at \(2^{60}\), where the original exceptional and complementary subspaces start. The finite boundary retains \(0\le j<32768\) and at most **48142** further positive magnitudes. The argument below uses the retarded kernel of the full physical equation; its intermediate states have unrestricted angular frequency.

## Two physical half-intervals

Write \(M_t\) for multiplication by the graph density in the true optical variable, \(B_t\) for the two reference waves evaluated on the material graph, and \(H_t=\|M_t\|/\sqrt{z_t}\). The [six-band proof](2026-12-07-e68bc6c3-R566-six-current-angular-bands.md) gives \(\sup\|B_t\|<1.21582\) and \(\int H_tdt<9350\). At the physical energy split \(t_m=5.45176731631273\) we use
\[
 \int_{S}^{t_m}H_tdt<2878,\qquad \int_{t_m}^{N}H_tdt<6384.
\]
At the older split 5.45117 the southern four interior masses are bounded by 157.26642, 24.786253, 335.923091, 13.839406 and the collar by 8.473771. The corresponding northern entries are 1171.352359, 4.101002, 78.210935, .731171 and 11.031004. Charge the weight \(z^{-1/2}\) by 5 in the interiors and 10 in the end collars. For the small interval between splits, the directed amplitude model gives \(q=-k\in(.1557,.156)\), \(|q'|<.1411,\ |q''|<.0914\), including the actual \(|\delta\eta|<1.3351\,10^{-10}\); both shells vanish there. The radial numerator is bounded by
\[
 |q''|/(4q)+5|q'/q|^2/16+5q/(36A_e^2).
\]
Here \(A_e=\int z>.029\) on the overlap since its northern root distance exceeds .77 and \(z>.04\) from distance .0008 to .76. Multiplication by the interval length and \(1/(.80624\sqrt q)\) gives overlap radial mass below .10. For its three remaining terms take their whole northern masses and then multiply all four overlap costs by \(q^{-1/4}<1.60\). This gives the stated two bounds. The source encloses the extra overlap in a single metric cell.

## Full Green kernel and leakage from its two outer waves

Let \(P_J\) project onto the ordinary optical modes \(|j|\ge J\), of physical frequency \(3j\), and put \(K=\lfloor .701J\rfloor-13800\). In the centered contour of the six-band proof the two true face heights have the same sign and magnitude ratio at least .54. Their half-sum \(a=|\Im(3x)|\) exceeds \(.00377(.9744-.01739)>.00360\). Their half-difference satisfies \(a-|\Im(3s)|\ge 2(.54)a/(1+.54)>.701a\). Shift in the sign of the incident \(j\). A reference wave and a test Fourier mode \(m\) cost at most \(1.61\exp[-.00360(.701|j|-|m|)]\) times the contour density when \(|m|<K\). The Hilbert–Schmidt geometric factor, including both frequency signs, is bounded by
\[
 {2(1.61)\over\sqrt{(1-e^{-2(.00360)(.701)})(1-e^{-2(.00360)})}}<540.
\]
The Sonin estimate applies to the normalized two-component wave row. On the central region \(t_e\ge d=10^{-9}\) the established contour mass is at most \(2\,10^{16}\); the new weight \(q^{-1/4}\) there costs at most \((2d)^{-1/4}<150\). The root slope lower bounds give \(q\ge2t_e\) in both short collars, and the remaining central lower curvature bound is .00175. On \(0<t_e<d\) the graph density in the null angle is at most \(2\,10^{18}t_e^{-1/2}\); its change to the centered contour costs at most 1.55. Indeed the finite face derivative with respect to the midpoint is bounded by \(2/(1+.498)\), and the true correction derivative costs at most 1.045. Thus the two additional weighted integrals together are at most \(2(1.55)8\,10^{18}d^{1/4}/2^{1/4}\). The total weighted complex mass is below \(3.3\,10^{18}\). We obtain
\[
 \int {\|P_{|m|<K}M_tB_tP_J\|\over\sqrt{z_t}}\,dt
 <2\,10^{21}\exp[-.00360(13800)]<.531227=\epsilon .
\]
The constant mode is included. Taking adjoints gives the corresponding bound for the left outer factor.

The exact joint contribution of order two and above is the ordered integral of \(B_t^*M_t\mathcal G(t,s)M_sB_s\), with the usual signs and endpoint test directions. This identity follows by the two resolvent identities on either side of the unrestricted true retarded Green operator \(\mathcal G\). Use the [one-sided optical impulse estimate](2026-12-07-e68bc6c3-R574-full-optical-graph-impulse.md). Write \(g(K)=C_{SS}(K)/K\) for its upper southern coefficient; either mixed coefficient costs at most \(.329g(K)\) and the northern one \(.104g(K)\). Interchanging source and test uses the adjoint impulse propagated from the opposite side to the same material midpoint. Let \(Y_S=1.21582(2878),Y_N=1.21582(6384),Y=11368\).

On the outer side with larger \(K\), project to frequencies \(\ge K\), leaving the other side unrestricted. Ordered integration on each same-side triangle costs half its squared mass. On the rejected low component, project the other outer side to its own high frequencies, then charge the remaining low-low interaction by the unrestricted graph norm after multiplication by \(\sqrt{z_sz_t}\), namely \(124(.669)/.80624<103\). The real repeated bound is consequently
\[
 R_{ij}\le {2\over3}(1.000003)\left[
 g(\max K)\left(Y_S^2/2+.329Y_SY_N+.104Y_N^2/2\right)
 +g(\min K)\epsilon Y+103\epsilon^2\right].
\]
The factor \(2/3\) is the R518 physical Wronskian normalization, and \(1.000003\) is the directed exterior normalization. In the first six bands take the smaller of this estimate and their established complete repeated bound. At \(J=32768\) the resulting diagonal is below 13713.895.

## Directed comparison and finite boundary

For the distinct pairs of dyadic exponents \((21,18),(21,17),(21,16),(21,15),(20,16),(20,15),(19,15)\) and their reversals, R573 bounds the complete wave matrix by \(10^{-10}\). Indeed for \(H=2^{p}\) and upper low endpoint \(U=2^{q+1}\), \(.00155H-.0052U\ge450\). The full Hilbert–Schmidt prefactor in that proof is below \(\exp[230+3\log(2^{21}+1)+3\log(2^{19}+1)+8]\); this also bounds the geometric denominators. The unperturbed reference is diagonal between these disjoint bands. On other pairs retain \(8900+2.01R_{ij}\) for the wave, and \(R_{ij}+819+20.001+\nu_{ij}\) for the cap-free matching error. The nonplane bound at \(2^{15}\) is below \(4(829)\), by the positive \(J^{-2}\) and truncated inverse-\(J\) terms of the six-band calculation. Insert both [complete polar forms](2026-12-07-e68bc6c3-R557-weighted-langer-continuation.md) with the true northern adjoint, and their unequal-cutoff bounds. Both cap factors sum over all seven retained intermediate bands.

With comparison weights \(50,70,90,120,200,450,1000\), the seven strict real-part pivots exceed \(1479,6308,6085,11874,15744,29167,1766\). The [Q160 calculation](2026-12-07-e68bc6c3-R566-seven-current-angular-bands.mjs) gives the entire majorant matrix, the two directional cap products, and the exceptional square \(<.052361\). The sum of squared exceptional cross bounds divided by the seven weights is below .005286. Incorporating the retained directional head gives the reconstructed inverse estimate
\[
 {1\over50}+
 { [1+(.0001+\sqrt{.00530})/\sqrt{50}]^2
 \over .1464809701-.0526-(.0001+\sqrt{.00530})^2}<12.
\]
From lowest to highest range the [exhaustive integer sieve of R560](2026-12-07-e68bc6c3-R556-finite-angular-resonance-sieve.mjs) retains \(8339,8313,4158,3049,1800,1735,20748\) possible positive magnitudes. Run its exported \(\mathrm{finiteCandidates}(2^{p+1},4T)\), retain \(j\ge2^p\), and take upper exponent 60 for the last range. The SHA256 of the sorted comma-separated decimal magnitudes is **f2c7fc87c0b6c22c9344788d8ea92da67be3065c3f780fee669d299d41e123d6**. There remain up to 80,910 finite angular magnitudes, counting the whole interval below the first cut. Their coupled Schur complement and a full nonlinear solution remain open.

## Nonuniform lower cutoffs and the finite border

At the same R556 field we can place the lowest band at any of the four cutoffs below. Its upper endpoint is always 65536. The other six lower endpoints in descending order are \(2^{21},\ldots,2^{16}\). All four projected inverses have norm **below 12** including the full retarded propagation and both actual cap graphs. Each row gives one independent compression. The last column counts the entire complementary list of possible unsigned angular magnitudes including zero, over the full R560 interval for \(b\).

| Lower cutoff | Distance thresholds from highest to lowest band | Finite magnitudes |
|---:|---|---:|
| 24576 | 210, 1630, 1990, 3930, 4190, 4650, 10560 | 79351 |
| 26624 | 200, 1610, 1960, 2330, 2550, 2880, 5790 | 63540 |
| 28672 | 200, 1610, 1960, 2080, 2300, 2610, 4930 | 62225 |
| 32768 | 200, 1600, 1950, 1780, 1990, 2280, 3880 | 62229 |

Above \(2^{60}\) keep the previous partition into \(E_{384}\) and its full complement. The top threshold in this table applies below \(2^{60}\). This preserves the exceptional square and the large-diagonal estimate for its finite directional head. The larger complementary diagonal above \(2^{60}\) exceeds the new top lower bound.

**Weighted full mass.** In the [R556 radial oracle](2026-12-07-e68bc6c3-R556-radial-optical-potential.mjs) use \(\texttt{--graph-weight}\). Integrating the absolute radial numerator divided by \(z\), with the extra factor \(q^{-1/4}\) on each actual closed leaf, gives bounds \(156.434544,2823.354881\) on 41068 and 60102 leaves. Multiply each by the true footprint density \(1.38518\). For the three other interior masses in the seven-band proof use \(q^{-1/4}<2.801,4.890\) respectively. In the root layer let \(d=.0008,\ q\ge\mu t\), with \(\mu=20.35,2.1964\). The two pointwise powers with unweighted integrals \(C_{-},C_{+}\) cost at most \((\mu d)^{-1/4}(2C_-+6C_+/5)\) after weighting. Add the same southern midpoint-overlap charge as above. This proves \(\int_S H<1434,\ \int_N H<4427\). Put \(Y_e=1.21582\int_e H,\ Y=7127>Y_S+Y_N\) and \(I=Y_S^2/2+.329Y_SY_N+.104Y_N^2/2\).

**Second projection on both exterior factors.** Write \(K(J,m)=\lfloor.701J\rfloor-m\) and \(e_m=\min(Y,2\,10^{21}e^{-.00360m})\). For \(J_i\ge J_j\), use \(k=K(J_i,m), l=K(J_j,p)\) and \(a=700\). The complete ordered interaction before the exterior normalization costs at most
\[
 g(k) I+g(l)e_mY+g(k-a)e_me_p
       +g(l-a)e_{m+a}e_p+103e_{m+a}e_{p+a}.
\]
First project the \(i\) factor to \(\ge k\); within its discarded part project the \(j\) factor to \(\ge l\). In the joint low remainder project first to \(k-a\le|n|<k\), then on the other side to \(l-a\le|n|<l\). These projections partition only the two external factors. Each projected-high term uses the full one-sided impulse bound at its smaller edge. The last term uses unrestricted propagation. Multiply by \((2/3)1.000003\) for the physical row. The calculator minimizes over a finite list of \(m,p\), using certified one-sided constants even for \(k<8192\). Very separated wave pairs use their actual upper low endpoint when applying R573.

**Rectangular polar prices and final inverse.** The [current cap decomposition](2026-12-07-e68bc6c3-R557-three-lines-complete-caps.md) gives the signed radial graph in factored form. Its cost between bands \(i,j\) is at most \(\sqrt{r_i r_j}\), using the bounds for the absolute radial diagonal on each exterior column. The other whole-form terms cost at most their combined price at the smaller cutoff by compression. Take the minimum with the earlier full estimate there. The northern adjoint has the same prices. This specific factorization is used only for the radial term. Both cap products still sum over all retained intermediate bands.

In the [comparison calculator](2026-12-07-e68bc6c3-R566-seven-current-angular-bands.mjs) use \(\texttt{--lower=24576}\), \(\texttt{26624}\), \(\texttt{28672}\) or \(\texttt{32768}\) with the same option name. The weights are \(50,70,90,120,200,450,950\); the minimum of the seven directed real-part pivots exceeds \(250,262,322,322\), respectively. In every case the exceptional square is below .0526 and the sum of squared exceptional cross bounds divided by those weights is below .0069. The above reconstruction formula with .0069 in place of .00530 gives less than 11.792. For the 28672 cut the exhaustive integer sieve retains, in ascending bands, \(8140,3616,3185,2884,2718,2233,10777\) possible positive magnitudes. The SHA256 of their increasing comma-separated decimal list is \(\texttt{770f06bd83cd9e2a809b9924fc136e61b61b39e2e0a692dd06b53082e1e7e58a}\). The coupled finite equations on the complementary list remain to be solved.
