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
