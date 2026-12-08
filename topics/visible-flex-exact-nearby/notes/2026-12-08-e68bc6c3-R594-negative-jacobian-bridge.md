# Material tests and the actual high optical waves at R590

Use the R590 prescribed-rotation solution, the R592 two physical labels, one signed Fourier basis on \(X=3\theta\), and the slow and fast Frobenius columns of R530 with the exterior \(\sqrt{1+|j|}\) weight of R594. Write \(P_K^m\) for the material cutoff \(|k|\le K\) and \(P_J^o\) for the optical cutoff \(|j|\ge J\). Use normalized angular measure. The statements include both signs and both turning circles.

## A whole-volume weak forcing bound

Launch one or both optical components at a turning circle, and let \(\mathcal P_e\) be their complete homogeneous evolution across the actual negative band. On the entire meridional interval use the physical norm
\(\int (|y|^2+|y_\tau|^2+|y_\theta|^2)\,d\tau\,d\theta/(2\pi)\).
Then the following bounds apply to \(P_K^m\mathcal P_e P_J^o:\ell^2\longrightarrow H^1\). By transposition they apply to the full pairing of a material \(H^1\)-dual forcing supported in those angular modes with either incoming optical high wave. In particular the radial test and its weak first derivative may be arbitrary. The physical equation here is the same-zero type-fixed differential.

| \(J\) | \(K\) | Norm, either choice of incident end |
|---:|---:|---:|
| 229376 | 46 | \(3.99\,10^{-22}\) |
| 245760 | 354 | \(4.30\,10^{-27}\) |
| 262144 | 354 | \(1.86\,10^{-37}\) |
| 294912 | 4119 | \(2.54\,10^{-21}\) |

For the proof use the [complete R590 switched-path estimate](2026-12-08-e68bc6c3-R590-complete-negative-wave.md) with the [R573 regular end systems](../results/R573-exponential-frequency-separation-for-the-complete-two-ended-wave.md). Launch the incident contour at finite angle height .001525, with its high label height at least .0014683. Along every sequence of switches the Möbius material ordinate is below .008, including the trace disks. The map to normalized material angle has derivative at most 2.57 there, hence \(|\Im X|<.0206\). The lower Fourier test costs at most \(e^{.0206|k|}\) throughout, even at an intermediate real material time. No holomorphic time continuation is made.

Let \(d=10^{-19}\). At distances at least \(d\) from both roots use \(T_\pm=(p\pm f^2y_\theta)/f,\ T_0=2\ell Qe^{H_0^d}fy\). The intermediate relation \(p=f(T_++T_-)/2,\ y_\theta=(T_+-T_-)/(2f)\), and \(y_\tau=p/A-c_0y_\theta\) recovers every desired output. Here \(2\,10^{-6}<|f|<2,\ |1/A|<900,\ |c_0|<22,\ |Q|>.06\). The lower bound for \(|f|\) follows from \(z\ge\sqrt{2d}\) at these times, \(w<1.724,\ |W|<52\). Recovery of any of the three outputs costs below \(10^7\). The regular integral of the three-density column bound is below 118, and the singular exponential from an end cut to any such time is less than \(6\,10^9\). Each material-latitude test in the ordered integrals is paired at the initial contour, so the signed intermediate Jacobians telescope. Upper time integration limits can be shortened without enlarging any absolute integrals.

Inside the final layer of width \(d\), pull the Fourier test back to the interior cut by the regular material Cauchy system. Under the physical Wronskian, testing \(y_\theta\) amounts to testing \(y\) against a multiplier of modulus \(3|k|\). Testing \(y_\tau\) uses \(p/A-c_0y_\theta\): integrate the second term by parts in angle, giving coefficients \(a e^{-ikX}\), \(\partial_\theta(c_0e^{-ikX})\), where \(a=1/A\). Up to orientation, the adjoint test data are \(a e^{-ikX}\) in the height slot and the latter derivative in the momentum slot. Their triple \((y,p,y_\theta)\) on the root disks costs less than \(6\,10^{10}(1+|k|)^2e^{.0206|k|}\), since \(|a_\theta|,|c_{0,\theta}|<10^9\) on these disks. The R573 short-time ordered Cauchy series has norm below two for any length at most \(d\). If the test is in the initial layer, use just the regular incoming short evolution and the same material test. This includes the limiting sections. All constants for the additional test are bounded by the former second end's short-system envelope; for interior times its factor \(2(6\,10^{10})(3\,10^6)\) also covers recovery of all three outputs. Consequently the one-entry envelope of R573 holds with prefactor \(e^{230}(1+j)^3(1+k)^3\) and exponent \(-.0014683 j+.0206 k\).

Sum the square of this estimate over both frequency signs and both incoming components. Integrate over the whole negative interval of length below 1.56 and all three material norm slots. A common bound, leaving those multiplicities in the numerator, is
\[
 {32(1+J)^3(1+K)^3 e^{230-.0014683J+.0206K}\over
 \sqrt{(1-e^{-2(.0014683-3/(1+J))})(1-e^{-2(.0206)})}}.
\]
This propagates through every intervening angular order. It prices the negative-volume forcing on the displayed separated bands; the positive caps, augmented controls, and intervening material or optical frequencies have their own rows. A general weak forcing with additional frequencies first needs its high-angular tail bounded in the corresponding norm.

## The two Cauchy variables on a turning circle

Let \(T_e\) take the normalized optical coefficient pair to physical traces \((y,p)\) at that root, \(p=A D_0 y\). Use the physical pair norm \(H^{1/2}\oplus H^{-1/2}\), and the optical coefficient norm \(\ell^2\oplus\ell^2\). At \(J=20480\), the beginning of the retained ordinary space in [R594](../results/R594-the-infinite-matching-compression-at-the-forty-seven-mode-rotation-root.md), both oriented changes of variables satisfy

| \(K\) | \(\|P_K^m T_eP_J^o\|\) | \(\|P_J^o T_e^{-1}P_K^m\|\) |
|---:|---:|---:|
| 46 | \(6.0\,10^{-23}\) | \(8.7\,10^{-30}\) |
| 354 | \(2.75\,10^{-21}\) | \(5.23\,10^{-28}\) |
| 4119 | \(7.65\,10^{-6}\) | \(2.77\,10^{-12}\) |

Use \(\Theta=\Phi_e^{-1}\psi_e\) from optical angle to \(X\). On the strip \(|\Im x|\le.0038\), R592 gives \(|\Theta'|\le q_e\|1/Q\|\|\psi'\|<2.4\); \(\|\Im y\|<.0038(1.671)(1.007005)(2.25154)<.030\) for the actual Möbius variable. Write \(\mu=z^2/t,\ r=1/(q_e\psi'),\ b=(2/3)\sqrt\mu\,r\). The R592 inverse \(a^{-1}h^{-1}\) gives \(.55<|r|<3\), using \(|a'|<1.621,\ |h'|<1.042496\) on the corresponding strips. The real metric gives \(2<\mu<36,\ |\mu'|<18001\). R573 gives the exact root-trace matrix in the material variables, before the two diagonal reference factors,
\[
 \begin{pmatrix}u&0\\ \pm Au\sigma&\pm Av\end{pmatrix},\qquad
 u=b^{1/6}\sqrt{wW}\,\mu^{-1/4},\quad
 v=b^{5/6}\sqrt{wW}\,\mu^{-1/4},
\quad \sigma=\tfrac12D_0\log(wW)-\tfrac{\mu'}{4\mu}+\tfrac{l}{6}.
\]
Here \(l=(3/5)(\mu'/(2\mu)\pm H)\) in the inward coordinate; \(H\) in this last formula denotes the local continuity rate. All root powers are the analytic branches positive on the real axis. The [current material coefficients](2026-12-08-e68bc6c3-R590-centered-field.mjs) give \(.64<|W|<14,\ .45<|C|<42,\ |W_\tau|<72,\ |W_\theta|<184,\ |c_0|<12,\ |H|<2700\). Therefore \(.25<|u|<7.7,\ .15<|v|<45,\ |\sigma|<6000,\ |A|<83,\ |A^{-1}|<119\). The physical quadrature measure in the forward direction adds \(\Theta'\); the inverse change integrates in optical angle.

With \(N=1+j\), R530 (15)–(16) give columns \(m_s=\sqrt{3N/(2R_*)},\ m_f=\sqrt{3NR_*/2}\). For \(j\ge20480\), \(.3N^{2/3}<R_*<4N^{2/3}\) follows from \(x/(x+2/3)^{1/3}\le\Gamma(x+2/3)/\Gamma(x)\le x^{2/3}\), \(x=3j/\omega+1/6,\ 4<\omega<5,\ .6<r_A<1\). Thus \(m_s,m_f\) are bounded by \(3N^{1/6},3N^{5/6}\), and their inverses by \(3N^{-1/6},3N^{-5/6}\). Shift the optical Fourier integral to height .0038 directed by the high sign. The phase contributes \(e^{-.0038(j-2.4K)}\) in either orientation. For the forward norm the three nonzero matrix coefficients before the common square-sum are bounded together by \(2.4[(7.7\sqrt{1+3K}+4\,10^6)3N^{1/6}+4500(3N^{5/6})]\). The inverse uses \(3N^{-1/6}/.25+3N^{-5/6}(6000+119\sqrt{1+3K})/.15\). Sum the geometric square tail allowing \(1/N\) in the exponent for polynomial growth. The [directed calculation](2026-12-08-e68bc6c3-R594-material-optical-bridge.mjs) includes the zero material frequency, both signs and both Cauchy slots.

For a general \(H^1\) field the conormal at an interior turning circle must be defined by the PDE and a domain-side Green pairing with the specified forcing. There is no normal-derivative trace operator on arbitrary \(H^1\) fields. The preceding volume estimate supplies precisely such test pairings on the stated separated angular bands. To cover the finite Schur problem one still needs the adjacent frequency blocks, positive-domain forcing and the physical augmenting columns on this same field.

## The complete negative-volume bridge from the first retained cut

On the same P46 point sharpen the preceding material \(H^1\) operator and its \(H^1\)-dual transpose as follows. These prices include the entire time interval and start at the first R594 retained ordinary frequency.

| Optical \(J\) | Material \(K\) | Norm upper bound |
|---:|---:|---:|
| 20480 | 46 | \(3.00\,10^{-6}\) |
| 20480 | 354 | .01349 |
| 22528 | 354 | \(5.37\,10^{-6}\) |
| 24576 | 354 | \(2.13\,10^{-9}\) |
| 32768 | 354 | \(5.20\,10^{-23}\) |
| 65536 | 4119 | \(2.70\,10^{-10}\) |
| 73728 | 4119 | \(6.22\,10^{-24}\) |

**Incident contour.** Put \(\sigma=.00397,\ d=10^{-9}\) and let the angular Cauchy disk radius in physical \(\theta\) be \(\epsilon=10^{-6}\). Only the high incident datum is in the R592 final label. The low material test is a Fourier mode in \(X=3\theta\). On every ordered path the exact \(QJ\) identity holds for all switches, with the two complete R592 adverse rates on the .030 material strip. The material ordinate, including the endpoint disks and short cut motion, is below \(3.417419\sigma/.86+16\epsilon+.0001<.016\). Hence the material test phase exponent is at most \(.04112k\). At a root the derivative of its normalized physical angle with respect to the original normalized finite northern launch has modulus at most \(1.117978(1.418831)e^{.262029}/.86\). This follows from the same identity, allowing one backwards and one forwards passage over each latitude. The root adjacent to a final layer can be reached from the test by the common drift in time at most \(d\), moving physical \(\theta\) by at most \(12d\). The material test exponent on either short layer, including both angular disks and an additional .0001 reserve, is therefore below \(.0097k\). Both endpoints and all remaining paths stay within the .030 tube by this continuation argument.

On a root disk \(r=h'H_0'e^{\int H}/Q_N\) in either incident parametrization, with the corresponding signed integral. The R592 inequalities give \(.55<|r|<3\), using the zero-length leg at the northern root. The derivative of the finite launch with respect to physical \(\theta\) on the southern root, or its northern counterpart, is bounded by \(3(2.221)3/.9575<21\). On radius \(2\epsilon\), \(\sigma+42\epsilon+10^{-7}<.00401975552\). For the high phase integrate the four successive R592 derivative-error bounds for \(h'-1\) to \(\sigma\). Subtract also \(1.0425(42\epsilon)+1.5\,10^{-7}\) for the disks and short motion. The remaining phase height exceeds .00384. This controls the analytic branches on the disks directly by the finite foot, without imposing an output conjugacy on the low material mode.

**Integrated regular coefficient bound.** Let \(B=-C,\ p=v_\tau,\ F= B_{11}C-M^2-kW/w^2\), \(g=-u+2p(z^2-w^2F/W)/(w^2B)\), \(l=2(v_\theta-Mp/B)/(w\sqrt W)\). For every fixed material time these are analytic in the Möbius angle on width .07. The [centered-field arithmetic](2026-12-08-e68bc6c3-R590-centered-field.mjs) gives \(|F|<355,\ |p|<2.176,\ |v_\theta|<2.185,\ |M/B|<12\) there. In particular \(|l|/2<36\). On the real circle the [complete R590 material determinant](2026-12-08-e68bc6c3-R590-interior-graph-impulse.md) has modulus below .000108061; the first positive real column of the [three-density calculation](2026-12-07-e68bc6c3-R556-complete-riemann-kernel.md), with the R590 enclosures, gives \(\int z\|l\|_{\mathbb R}/2<2.715\). Three lines at width .016 followed by Hölder in the real material clock give, for \(a=.016/.07\),
\[
 F_c=(.000108061)^{1-a}355^a,\qquad
 \int z\|l\|_{.016}/2 \le 2.715^{1-a}(36\cdot.669)^a .
\]
There is no strip assumption across a time knot. In the formula for \(g\) the geometric \(z^2\) and the actual off-shell \(F\) are retained separately. Its integrated absolute half-price is at most
\[
 .55(1.56)+\frac{2.176(.96)(.669)}{.99^2(.45)}
       +\frac{2.176(1.56)F_c}{.45(.64)} .
\]
The remaining two regular column terms in the actual three-density system are bounded by the larger of \(2.74 e^{.006102}z\) and \(2e^{.255927}z/[2.74(.45)]\), plus \(3(1.724)^2 e^{.255927}F_c/[2.74(.45)(.64)z]\). The first of the two \(z\) coefficients is larger. Using \(\int z<.669,\int z^{-1}<5.156\) bounds the entire regular exponent by **10.7**. The singular multiplier on a propagated interval remains \(2.443/\sqrt{z_sz_t}\). The characteristic switching and the two travel orientations use the same bound.

**End layers and interior \(H^1\) recovery.** All regular Cauchy-system angular derivative row sums of principal coefficients are bounded here in the following sense: the coefficient of the differentiated triple has row norm at most 132 and the remaining matrix has row norm below \(10^5\). Indeed \(|c_0|<12,|a|<119,\ |bZ|=|z^2/(QwW)|<14\) on .07. On the displaced disks each \(\theta\)-derivative of these coefficients costs at most \(8/.05\) times the corresponding broad-strip bound by Cauchy in \(y\). The zeroth-order potential is covered by the same \(10^5\) using the full \(F_c\). Picard on time \(d\), spending \(\epsilon/q\) per factor in order \(q\), costs \(<2\), since \(ed(132/\epsilon+10^5)<1/2\). For \(N=1+j\) each incoming normalized trace triple on the smaller disk costs at most
\[
 I_j=2.4\,10^7 N^{1/6}+13500N^{5/6}
\]
times \(e^{-.00384j}\). In particular the derivative of the whole incoming slow height is bounded by \(3(7.7)N^{1/6}/\epsilon\) using the larger disk. The two coefficients of the physical momentum have the bounds from the preceding root matrix.

At the cut \(z_s>\sqrt{2d},\ z_s<\sqrt{36d}\). Conversion of the triple into the summed three-density norm costs below 1550; the inverse conversion to \((y,p)\) at the opposite cut also costs below 1550. These bounds follow from \(Q=wB/\sqrt W,\ f^2=z/(wW)\) and the signed R592 drift integrals. For the interior, recovery of \((y,y_\theta,y_\tau)\) from unit density mass costs at most \(120/\sqrt{z_t}\). For example \(y_\tau=p/A-c_0y_\theta\) costs at most \([119(.96)/(2\sqrt{.99(.64)})+12\sqrt{1.724(14)}/2]/\sqrt{z_t}\). At distances \(d\) to .0008 from the two physical roots, \(z_t^2\ge2t\) in inward time. On the remaining interval \(z_t^2>.00175\). Hence \(\int z_t^{-2}<1.56/.00175+\log(.0008/d)<31^2\). Including the singular propagation factor gives an interior \(L^2\)-in-time recovery cost \(2.443(120)(31)/(2d)^{1/4}<1.4\,10^6\), after injection and the regular exponential. In the final layer propagate each of the three low test triples backwards to the cut for time at most \(d\). The same Cauchy derivative bounds give a test triple norm at most \(20000+400k\) times its endpoint exponential. Its temporal norm gains \(\sqrt d\). On the initial short layer the incoming regular triple itself gives the three tested outputs with cost below \(140\) before angular measure and before the short-system factor two. The initial Jacobian \(|d\theta/du_0|<2\) by \(3Q_e r_e/h'\); both short-system factors, both short layers, all three outputs and signed modes are included in the upper constants below.

Set \(D(b)=\sqrt{(1-e^{-2(.00384-1/(1+J))})(1-e^{-2b})}\). Square summation, using at most \(1/(1+J)\) in the exponent for the growth of \(I_j\), bounds the full norm by
\[
 128(1550) I_J e^{10.7-.00384J}
 \left[
 \frac{1.4\,10^6 e^{.04112K}}{D(.04112)}+
 \frac{2(1550)(55000)\sqrt d\,(20000+400K)e^{.0097K}}{D(.0097)}
 \right].
\]
Inside the last term \(2.443/\sqrt{z_sz_t}<55000\) at the two cuts. The [directed strip and whole-volume calculation](2026-12-08-e68bc6c3-R594-sharp-material-volume.mjs) verifies all seven entries. These are genuine bounds on the negative-band weak-source map and on the projected physical waves. Multiplication by a material coefficient which changes Fourier order, positive-region volume terms, and the retained finite Schur rows remain to be paid when assembling the global system.


## The complete negative part of the material Jacobian

Let \(B_-\) be the actual type-fixed central material weak form, including its full angular cofactor and unprojected scalar potential. If \(z\) is *any* \(H^1\) scalar trial supported in material angular orders \(|k|\le46\), and \(Y\) is a normalized R594 homogeneous wave from either or both ends with retained incident orders, then
\[
 |\langle B_- z,Y\rangle|,\quad |\langle B_-Y,z\rangle|
 < 2.00\,10^{-10}\,\|z\|_{H^1(\mathrm{negative})}\,\|\mathrm{incident\ data}\| .
\]
The bound also admits the retained one-sided source-graph factors of both R593 caps at the incident ends. In this statement the trial is restricted in angle at *every* material time. No cut on the meridional derivative or the intermediate wave is used. This estimate is for the negative scalar body in the full Jacobian. The positive pieces and the two parameter columns are outside this pairing.

Indeed the exact divergence identity gives, with the appropriate outward signs,
\[
 \langle B_- z,Y\rangle =
 \langle z_N,p_Y(N)\rangle-\langle z_S,p_Y(S)\rangle,\qquad
 p_Y=A(\partial_\tau+c_0\partial_\theta)Y .
\]
The real central form is symmetric, so this controls the transpose as well. There is no norm of a bare pointwise derivative of \(z\). The two roots are separated by more than 1.55. On each material mode \(k\), minimization of \(\int(|z'|^2+\lambda_k^2|z|^2)\) with its two endpoint values prescribed, \(\lambda_k=\sqrt{1+9k^2}\), gives a smaller trace eigenvalue \(\lambda_k\tanh(\lambda_k L/2)\). Thus the combined material \(H^{1/2}\) trace norm is less than \(1.25\|z\|_{H^1}\).

At the incident end use the two-trace estimate above. At the opposite end the projected momentum of the completely propagated wave satisfies

| Optical \(J\) | Physical \(K\) | \(\ell^2_{\rm opt}\to H^{-1/2}_{\rm mat}\) bound |
|---:|---:|---:|
| 18432 | 46 | \(1.97\,10^{-7}\) |
| 20480 | 46 | \(7.85\,10^{-11}\) |
| 20480 | 354 | \(1.558\,10^{-9}\) |
| 24576 | 354 | \(2.46\,10^{-16}\) |
| 28672 | 4119 | \(2.80\,10^{-7}\) |
| 32768 | 4119 | \(4.35\,10^{-14}\) |

Use the same incidence contour and duration \(d=10^{-9}\) as in the whole-volume estimate. At the opposite root testing the momentum uses physical Cauchy data \((h,p)=(e^{-ikX},0)\) in the Wronskian. After removing the factor \(e^{.0097k}\) throughout the relevant disks the triple has norm at most \(2(1+3k)\) under the short evolution. This remains true when the center is followed along the common drift: \(12d\) fits within the disk reserve. Cauchy with half the \(10^{-6}\) radius retained for a further derivative gives \(|\partial_\theta h_\theta|\le4(1+3k)10^6\). To check the radii explicitly, the whole low-root test and its coefficients are under the .0097 phase gate on radius \(2\epsilon\), spend \(\epsilon\) on the short evolution to radius \(\epsilon\), and use up to \(\epsilon/2\) for the derivative and the displacement \(12d\). Along this last orbit,
\[
 |h|\le1+132d\cdot2(1+3k)<1.004,\qquad
 |p|\le d e^{1920d}
 \bigl[\|bZ\|4(1+3k)10^6+
       \|(bZ)_\theta\|2(1+3k)+\|V\|1.004\bigr].
\]
Here \(bZ=z^2/(QwW)\) in the material momentum equation, \(|bZ|<480d,\ |(bZ)_\theta|<.00008,\ |V|<.092\). These follow from the positive and analytic material boxes on the entire layer and the above \(|F|<.00334\); Cauchy for \((bZ)_\theta\) uses the .07 material strip, where the same bound \(480d\) holds. In particular the last displayed price is \(<2.1d(1+3k)\) for \(0\le k\le4119\) (use \(|h|\le1+264d(1+3k)\) in the constant term). The identity for \(p\) used here integrates \(D_0p=-c_{0,\theta}p+(bZ)_\theta h_\theta+bZ h_{\theta\theta}-Vh\), with the full scalar residual.

At the cut, the arriving density triple has height recovery bound 1550 and momentum recovery below .009. Consequently the *pair* in the Wronskian costs less than .1 times its density mass, including the worst \(k=4119\). Use \(H^{-1/2}\) on the output; its Fourier test is at most the magnitude just paid. The opposite-end norm is bounded by
\[
 {128(1550)(55000)(.1)I_J e^{10.7-.00384J+.0097K}
 \over\sqrt{(1-e^{-2(.00384-1/(1+J))})(1-e^{-.0194})}}.
\]
The [directed whole Jacobian calculation](2026-12-08-e68bc6c3-R594-negative-jacobian-bridge.mjs) verifies the six rows. For the asserted \(E_{46}\) estimate also add the incident momentum bound \(6\,10^{-23}\), allow \(\sqrt2\) for independent incidences at two ends, and use the two-trace norm \(1.25\). On a retained incidence graph the fast coordinate is \(w_f=w_s+N^{-1}(N^{1/2}E_eN^{1/2})w_s\) compressed to retained variables. R593 gives \(e_e<411.159127\) already at 16384, hence the two-component input costs less than \(\sqrt{1+(1+411.159127/20480)^2}<1.429\) per end. The complementary slow and fast ports remain independent finite variables.

In an elimination using an actual bounded low inverse \(M\) in these same material and product norms, the product of the **two negative scalar-body** cross terms costs at most \(4.00\,10^{-20}M\). This identifies one term of the full feedback. Mixed products with the natural or raw positive caps, augmented profiles and gauges, as well as the other finite rows, require their individual estimates.
