# R619. A phase-bordered material inverse coupled to the canonical optical exterior

Use the explicit [R607 physical rotation lock](R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md), its complete two regular polar graphs and both R609 labels. Let \(U\) be the R618 meridians of physical angular orders \(0,\ldots,354\), with their full radial \(H^1\) norm and the three Euclidean coordinates \(16\delta\eta,\delta\kappa,\delta\xi\). Its tests contain the scalar field, the two original gauges and the true phase mean in cycles. At each turn use the indicated R617 mask \(P\) with both Fourier signs, \(Q=I-P\).

| R617 mask \((L,t)\) | mixed Schur feedback | exterior inverse after eliminating all of \(U\) | inverse for the entire indicated mixed block |
|---|---:|---:|---:|
| \((229376,1150)\) | \(9.344\,10^{-22}\) | 4.486065 | \(5.035\,10^{10}\) |
| \((170000,668)\) | \(9.863\,10^{-13}\) | 8.760919 | \(5.035\,10^{10}\) |

The exterior uses R518 \(\ell^2(P)\), the true compressed graphs and the northern adjoint. In the last column multiply that norm by \(10^{26}\) on input and output. All entries are upper bounds. In row two the R618 initial Gauss/gauge source produces an exterior trace \(<2.69\,10^{-43}\) and a meridional feedback \(<9.52\,10^{-19}\).

Here \(d_j=|j|\operatorname{dist}(j\alpha+b/j,\mathbb Z+1/2)\) with the full R612 interval for \(b\). The mask takes the ordinary \(|j|\ge L,d_j>t\) and exceptional \(|j|\ge2^{48},d_j\le t\) in [R617 effective matching](../notes/2026-12-08-e68bc6c3-R617-effective-matching.md) and the [signed shell refinement](../notes/2026-12-08-e68bc6c3-R617-signed-action-and-shells.md). Row two leaves 198378 complementary absolute magnitudes. Their slow and fast equations and the [inhomogeneous material comparison](R615-complete-trace-coordinates-and-the-inhomogeneous-material-comparison.md) still enter a full solve.

## Both trace components at both turns

Cut at the two actual turns. Write \(D_j=\max(1,|j|)\), with the same bounds for \(1+|j|\). With the notation of [R530 (8), (16)](R530-the-complete-physical-cap-graphs-in-the-locked-frobenius-variables.md) put \(a_0=q/(wW)\), \(\beta=(|k'|/q^2)^{1/3}\), \(m=(\psi')^{1/6}\sqrt{a_0\beta}\), and \(\sigma=(3A_1+2D_1)/10+\kappa_2/(5\kappa_1)\). In Wronskian standard coordinates a physical endpoint pair (height \(Y\), inward conormal density \(p_\psi\) in the locked label) has components
\[
 c_1=(2/3)^{1/3}R_*^{1/2}mY,\qquad
 c_2=(3/2)^{1/3}R_*^{-1/2}m^{-1}
           (p_\psi-\psi'a_0\sigma Y).
\]
The true positive Dirichlet graph gives \(c_2=(I+E_e)c_1\). Holding the other traces as independent ports gives \(v=P(I+E_e)Pu\). Launch the high trial from the south with that pair, propagate on the complete angular space, and solve both unrestricted positive equations at the retained incident heights. Use the transposed construction from the north for the high test. Both complementary mismatches remain.

Introduce a finite multiplier for each canonical slow \(Q\)-jump and its transposed test. On smooth broken fields, change each adjacent flux to its canonical shifted flux. This subtracts, with the oriented signs of the two pieces, the interface product \(\int a_0\sigma h z\,dx\) from their Green forms. The difference vanishes on matching continuous heights. For a continuous meridional trial \(h\) paired with a broken exterior test \(z\) it is exactly the pairing of \(a_0\sigma h\) with the jump of \(z\). In canonical coordinates this is one of the finite multiplier rows, using the dual of the inverse slow-trace change in the displayed formula. Lift the meridional trial multiplier by the negative of that finite coefficient. Apply the transpose to meridional tests. Both diagonal blocks survive these triangular changes. The coefficients are bounded by finite dimensionality, smooth coordinate changes and the meridional trace theorem. Thus the two mixed entries may be computed by the ordinary distributed weak forms on the three pieces with both original cuts. Upon imposing the jump equations the transformed full formulation has the original weak form.

Green's formula on the above exterior trial and test cancels the southern retained conormal against \(P(I+E_S)P\) and tests the arriving pair at the north against \(P(I+E_N^*)P\). This gives precisely the R617 matrix \(M_P\). In particular the intermediate complement in cap-wave products is treated as an independent boundary port; terms \(Q E_S P\), \(P E_N Q\) and their opposite-end counterparts have not been discarded from the augmented problem. This distinction is needed even though the estimates below decay rapidly with \(L\).

## Directed source comparison

The [Q160 source](../notes/2026-12-08-e68bc6c3-R619-projected-canonical-mixed.mjs) pins the [complete forced optical read](../notes/2026-12-08-e68bc6c3-R607-complete-forced-shooting-ports.md), its [negative Hamiltonian](../notes/2026-12-08-e68bc6c3-R607-forced-negative-material-to-exterior.md) and the full translated positive forms. It changes the terminal read to the two canonical components above. With radial test norm one, the Hamiltonian includes the shifted conormal for a derivative-slot source. In material variables its angular impulse components are \(-a\ell_t\) and \(\ell_0+\partial_\theta(c\ell_t-\ell_\theta)\), with the angle Jacobian in the curvature coordinate as in the pinned source. Approximation by smooth densities and the one-sided \(L^2_t\) estimates avoid taking a turn trace of the radial source.

At the receiving turn let \(Y_*,p_*\) bound the height and density on the displaced locked label. There \(|\psi'|<1.8,\ |a_0|<2,\ |m|<3\); the pinned root-price function gives \(|1/m|\le m_e\). A uniform conservative \(|\sigma|<10000\) follows from the R612/R616 root formulas: the directed prefix bounds on \((t k'-k)/t^2\) cost at most 9348; even converting a normalized curvature to \(w^2K\) costs at most \(1.61^2\) times this plus \(2(.391)(20.573)\). Here \(\kappa_1>2.19\). At \(k=0\), \(D_cW=-2pF/C\); the actual complex root boxes with \(W>.53\) in real part, \(-\Re C>.404\), \(|H|<35\) and \(|F|<.14\) bound the \(A_1,D_1\) contribution by 30 using \(A_1=H-u-D_c\log W,\ D_1=-H-u-D_c\log W\) with the side orientation. 

The Wronskian with a high trace has three contributions bounded by
\(\|P D^{1/2}c_2\|+\|P D^{1/2}c_1\|+19\|P D^{-1/2}c_1\|\).
Use the R616 two-halfweight cap price 19, \(D^{1/2}R_*^{-1/2}\le1.05(3|j|)^{1/6}\) and \((2/3)^{1/3}D^{-1/2}R_*^{1/2}<2\) on this exterior. Moving both Fourier contours by the certified physical optical ordinate \(s\) gives the upper bound
\[
 \sqrt2 e^{-3Js}\left[(3/2)^{1/3}1.05(3J)^{1/6}m_e
  (p_*+2|\psi'|10000Y_*)+
  (4(1+J)+38)3Y_*\right].
\]
Each polynomial times its exponential decreases above the indicated cutoff. The full meridional Riesz coefficients multiply three signed physical slots with degree at most 1062 before the all-angle propagation. Use \(s=.000284,.000281\) at the respective ends, with the original curvature input width .000759. The first gauge reads the two actual polar means, using the two separate original-cut loads (each bounded by 3). The other is a pure conormal impulse at the amplitude section. Its cosine weights \((1-.43^2)m(.43)^{m-1}\) have two-sided analytic supremum below 6 on the material strip in use. The \(\eta/16\) column includes its full northern homothety. The frozen auxiliary and compact shell are separate columns; the latter vanishes on both positive wings.

For the positive wing at the launch, use its genuine Poisson estimate against the specified high height. On the remote wing use the same estimate in its own label and project the resulting pure fast source onto \(P\). Its transmission through the complete middle equation to the launching retained graph costs less than 20 in the two requisite halfweights. Indeed the unweighted central reference has norm \(\le3\), the sandwiched remainder costs \(V\), and after both high projections its unsandwiched price is \(V/L\). The opposite retained height/conormal test has norm at most \(\sqrt2+19/L\). The scalar reference normalizations cost at most \(2/\sqrt{2\sqrt3}\) each and the northern fractional factor at most \((1-17.1/L)^{-1}\). Both \(V=6000+3R_{LL}<16783\) for the first row and \(V<11274\) for the second give the stated 20. Both normalizations cost at most 2.

## The true phase of an exterior trial

Write \(n=\sqrt{-k}\), \(t=n\sqrt W/w\), \(c_\pm=(-M\pm t)/C\), and \(G_\pm=H_N\circ f_{\tau N,\pm}\) for the actual northern foot. Differentiate the physical transport and subtract the characteristic derivative of \(-h_\theta/(w^2 C)\), including the velocity derivative times this displacement. At the true lock the two endpoint contributions to the mean cancel by the conjugacy. This uses the negative-side traces for both legs. The interior density is
\[
 {1\over6\pi}\sum_{\sigma=\pm}\sigma G_{\sigma,\theta}^2
 \left[
 {\sigma t\over WC}h+
 {-uc_\sigma-\sigma t p/W\over w^2 C}h_\tau+
 {-u X/C-\sigma t c_\sigma p/W\over w^2 C}h_\theta
 \right].
\]
For the last identity use \(C_\tau-M_\theta=u(X-C)+u'p/w^2\), \(W_\theta=-2pM-2v_\theta C\), and \(u'=-k\). This derivative measures cycles in the same norm as [R618](R618-the-complete-original-control-meridional-phase-system-at-the-explicit-rotation-lock.md). The exterior direction has zero metric increment; all moving-root and direct-control terms of the meridional block stay in R618.

The wider R607 locked label has analytic normalized width .000865. On \(|\Im Z|\le.000805\) the pinned logarithmic and original-label derivative estimates give \(\Re\psi_N'>.7981161361\) and a curvature image of normalized width \(>.00064248348\). Every physical curvature path starting at \(|\Im x|\le.00015\) stays in this image since \(3(.00015)e^{.267335669}<.00064248348\). The exponent bounds arbitrary subsegments of the actual transport using the two signed R592 sums and both R609 density perturbations. The foot derivative is bounded by \(3(5.225/.911511)(1.000230)e^{.267335669}/.7981161361\). Move the three densities to curvature width .000145. A single Cauchy derivative across .000005 applies to each product including \(G_\theta^2\). In the order height source, pressure source, derivative of height source, the bounds are \(1.105\,10^6,3.984\,10^{10},2.210\,10^{11}\). The two short layers and middle energy leave curvature width \(>.00003827646\). The preceding independent canonical read at the smaller label ordinates .00002485 and .00003328 therefore applies. At \(L=170000\), before the outer normalization, the southern and northern prices are \(4.313988\,10^{21}\) and \(5.793006\,10^{19}\). They suffice also at the larger cutoff.

## Inversion and the initial source

Write \(A\) for the R618 meridional derivative, \(B\) for all low reads of a high trial and \(C\) for the high reads of all meridional columns. At \(L=170000\) the directed computation including both original cuts, both gauges and all parameter columns gives
\[
 \|C\|<3.183\,10^{-38},\quad
 \|B_{\rm field,gauges}\|<3.183\,10^{-38},\quad
 \|B_{\rm phase}\|<8.629\,10^{21}.
\]
For an input in the phase coordinate alone the R618 inverse norm is \(<410\), by \(\|B_{\rm mer}^{-1}g\|<.436576\) and the true phase pivot \(>.00266650449\) in absolute value. Thus \(T=\|A^{-1}B\|\) is bounded by \(5.034\,10^{10}\|B_{\rm field,gauges}\|+410\|B_{\rm phase}\|\). With \(H\) the R617 high inverse, the Schur inverse costs \(H_m=H/(1-H\|C\|T)\). In the stated product norm the full inverse costs at most \(5.034\,10^{10}+(1+T/10^{26})H_m(1+10^{26}\|C\|5.034\,10^{10})\).

Use the distributed raw Gauss density, zero cut loads, both affine gauge residuals and zero phase. In broken coordinates take the auxiliary finite conormals to be the common base conormals with their canonical shift. Its direct exterior norm is \(<3.011\,10^{-47}\) at either cutoff. For the [actual R618 material response](../notes/2026-12-08-e68bc6c3-R618-the-actual-augmented-gauss-source-response.md) \(\|A^{-1}f\|<9.63\,10^{-7}\) the high drive is this price plus \(\|C\|\|A^{-1}f\|\). The low feedback is at most \(T\) times the computed high response. If a separate affine auxiliary load is present, use its own full column: the direct price per unit is \(<6.585\,10^{-44}\) at 170000. 
