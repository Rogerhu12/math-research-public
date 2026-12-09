# R631. An exact area mean at the prescribed rotation on the same metric

Take any of the Cauchy-matched locks \(v_A,g_A\) supplied by [R607](R607-an-explicit-cauchy-matched-meridian-at-the-prescribed-physical-rotation.md). Write \(B=\nabla_g^2v-g,\ W=2v-|\nabla v|_g^2,\ F=\det_g B-KW\). There is a radial \(C^2\) scalar \(\phi\), supported in the southern positive annulus, for which a unique \(|e|<4.2\,10^{-9}\) in this interval satisfies
\[
     G(v_A+e\phi,g_A):=\frac1{2\pi}\int_{S^2}F(v_A+e\phi,g_A)\,dA_{g_A}=0.
\]
The two-foot return of this field is the original R607 return, so its rotation is exactly \(\alpha_{1693}\). Both turning germs, both original gauges and both complete regular polar caps with their full Cauchy traces agree throughout this scalar segment. The added height, orthonormal gradient and covariant Hessian cost less than \(4.2\,10^{-9},\,7.1\,10^{-7},\, .000177\), respectively. The positive-wing Gauss equation away from the mean and its Dirichlet response at the changed field are still part of the full matching problem.

## The closed physical test

Use \(g_A=w^2(d\tau^2+d\theta^2)\) and angular measure \(d\theta/(2\pi)\). On the finite material annulus the raw density is \(N_A=w^2F_A W_A^{-3/2}\). R607 removes the frozen exterior multiplier and gives \(\|N_A\|_{H^1{}^*}<1.220\,10^{-15}\). The underlying polar calculation allows free tests at both cuts. At the actual matched field, the annular boundary primitive and the genuine cap primitive are identical for the whole cut Cauchy trace. Their difference vanishes even for a test whose trace is nonzero. Both true caps satisfy \(F_A=0\). Thus the spherical \(G(v_A,g_A)\) is exactly \(N_A(W_A^{3/2}|_{\rm ann})\). The test \(W_A^{3/2}\) is physically \(C^1\) on the closed surface, including the poles, since the matched field and metric are \(C^2\) and \(W_A>0\). Its restriction to the finite annulus is charged in the material norm. This uses every angular mode of the test. [Physical density and normalized measure](../notes/2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md) · [Complete polar matching and residual](../notes/2026-12-08-e68bc6c3-R606-explicit-polar-family.md)

The R608 annular bounds give \(W_A<7.278,\ |X_A|<8.217,\ |M_A|<1.476,\ |C_A|<12.252\) for the radial, mixed and angular entries of \(B_A\), whence \(\|B_A\|_{\rm op}<13.75\). The original first-gradient bounds \(1.529,.707\), the R628 comparison \(|\nabla_{g_b}(v_A-v_b)|<2.90\,10^{-6}\) and log-radius fee \(<3.1\,10^{-12}\) give \(|\nabla v_A|<1.69\). The material length is less than \(4.632+2.138+5.2<12\). The R489 estimate \(\exp(T_{60}u_*(T_{28}))<2.31\) bounds every middle-clock radius: each partial integral starts from radius one, uses length at most \(T_{60}\), and the upper baseline slope is \(u_*(T_{28})\) by the two turning signs. The two outer pieces are bounded by their join radii. Adding the baseline-to-R494 and R494-to-R607 log-radius costs still gives \(w<2.4\). [Original physical clock and transfer](R494-complete-geometry-transfer-to-the-final-phase-corrected-threefold-scalar.md) · [R628 field comparison](R628-the-complete-material-domain-of-the-actual-phase-bordered-response.md)

Since \(dW=-2B(\nabla v,\cdot)\), conversion from the metric derivative norm to the pair of material derivatives costs one factor \(w\). For \(\|u\|_{H^1}^2=\int\langle |u|^2+|u_\tau|^2+|u_\theta|^2\rangle_\theta\,d\tau\) we obtain
\[
 \|W_A^{3/2}\|_{H^1}^2
 <12\{7.278^3+[3\sqrt{7.278}(13.75)(1.69)(2.4)]^2\}<1600^2,
 \qquad |G(v_A,g_A)|<1.952\,10^{-12}.                       \tag{1}
\]

## A scalar column with a measured derivative

Let \(s\) be meridian arclength from the southern artificial cut into the annulus. On \(0\le s\le .025\) the metric is the original southern spherical metric. The frozen data start the middle clock at \(T=0,w=1\). The amplitude column vanishes for \(T\le1/64\), its log-radius primitive starts with fixed southern normalization, the original phase control and clock repair are supported in positive \(T\), and the later R607 pulse is adjacent to the northern turn. Throughout this southern branch, \(w(0)=e^{-4},\ w_s=\sqrt{1-(.998w)^2},\ K=.998^2\). In particular \(.0183<w<.044\) and \(0<w_s<1\) up to .025; the branch remains strictly before the join \(w=1\). [Frozen metric, original phase support and first clock knot](../notes/2026-12-06-e68bc6c3-amplitude-frozen-conformal-metric-data.json) · [Amplitude gate and compact clock repair](../notes/2026-12-06-e68bc6c3-amplitude-two-control-conformal-turning-certificate.mjs) · [Exact southern spherical branch](R507-a-signed-phase-column-on-the-exact-annular-gauss-mean-level.md) · [Later control support](../notes/2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md)

The actual cut has \(W_A>4.34\) from the R606 polar-family estimate on the width-\(2^{-16}\) Hermite supports. Hence \(W_A>4.34-2(13.75)(1.69)(.025)>3.17\) on the entire belt. Relative to R497, R608 gives
\[
 (|\Delta X|,|\Delta M|,|\Delta C|,|\Delta W|)<(.0103,.000018,.000010,.000002),\quad
 (|X_b|,|M_b|,|C_b|)<(8.206,1.475,12.251),\quad |F_b|<8\,10^{-8}.
\]
Here the two curvatures are equal. Expanding the determinant gives
\[
 |F_A|<8\,10^{-8}+12.251(.0103)+8.206(.000010)+(.0103)(.000010)
        +2(1.475)(.000018)+.000018^2+.998^2(.000002)<.13 .
\]
Consequently \(\det B_A=KW_A+F_A>3\). Its two real eigenvalues have the same sign throughout this connected belt. The trace has fixed sign, with magnitude at least \(2\sqrt3\). Thus \(8+3\operatorname{tr}B_A\) also has fixed sign and magnitude \(>2.39\).

Take \(\phi=64x^3(1-x)^3\) for \(x=(s-.001)/.024\in[0,1]\), and zero elsewhere. Both radial derivatives and the value match zero at its endpoints. By writing \(\phi=(1-y^2)^3,\ y=2x-1\), we obtain \(0\le\phi\le1,\ |\phi_x|<4,\ |\phi_{xx}|\le24,\ \int_0^1\phi\,dx=16/35\). The orthonormal Hessian entries are \(\phi_{ss},\,0,\,(w_s/w)\phi_s\). It follows that
\[
 |\nabla\phi|<167,\quad \|\nabla^2\phi\|_{\rm op}<42000,\quad
 E_\phi:=\frac1{2\pi}\int|\nabla\phi|^2\,dA<.044(.024)(4/.024)^2<30 .
\]

## The exact scalar equation

The closed two-dimensional Bochner identity in R507 gives on the fixed metric
\[
 G(v_A+e\phi)=G(v_A)+De+\frac{3K}{2} E_\phi e^2,\qquad
 D=-\frac K{2\pi}\int(2+3\Delta_gv_A)\phi\,dA .                   \tag{2}
\]
Indeed \(\det(\nabla^2v-I)=1-\Delta_gv+\det\nabla^2v\), and twice the integral of \(\det\nabla^2v\) is the integral of \(K|\nabla v|^2\). The term \(-KW\) gives the additional \(K|\nabla v|^2\) and \(-2Kv\). On subtracting the identity at \(v_A\), every difference is compactly supported inside the belt; \(K\) is constant there, so integration by parts gives (2). One can justify the difference for \(C^2\) fields by smooth approximation on a compact subannulus. Every boundary flux cancels because the fields coincide outside the belt.

Now \(2+3\Delta v_A=8+3\operatorname{tr}B_A\). The sign bound and the normalized area element \(w(s)\,ds\,d\theta/(2\pi)\) yield
\[
    |D|>.998^2(2.39)(.0183)(.024)(16/35)>.0004779.
\]
For \(|e|\le4.2\,10^{-9}\) the change in the derivative is \(<3(30)(4.2\,10^{-9})\), leaving magnitude \(>.0004775\). The two excursions exceed \(.0004775(4.2\,10^{-9})>1.952\,10^{-12}\). Equation (1) and monotonicity give the unique stated root. The perturbation misses both cut neighborhoods, the amplitude anchor and the two turning circles with the entire negative band between them. Hence neither original gauge changes and the two characteristic velocities and both endpoint charts agree identically with R607.

Adding the three perturbation costs to R628's original R607 comparison gives height difference \(<4.9\,10^{-9}\), gradient difference \(<3.61\,10^{-6}\), Hessian difference \(<.01118\), and log-radius difference \(<3.1\,10^{-12}\) from the R494 data. On the support the reference and actual metric coincide. The previous \(1.220\,10^{-15}\) full residual bound belongs to the initial field \(v_A\); only its area-mean row is set to zero here. Formula (2) also provides a continuation from the original field: for \(0\le t\le1\) prescribe \(G=(1-t)G(v_A)\). The unique small \(e(t)\) is continuous, starts at zero and stays on the exact rotation level throughout. The other Gauss rows, the whole boundary-value inverse, the genuine closed zero and the two open grips retain their separate requirements.

[Exact rational inequalities](../notes/2026-12-09-e68bc6c3-R631-fixed-metric-area-mean.mjs)
