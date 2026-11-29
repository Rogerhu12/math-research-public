# R895. The finite positive core, its two spatial derivatives, and the moving-end quadrature defect

This concerns the two positive-curvature core annuli of R873 as represented in the finite Cartesian jobs. The calculations use the same physical longitude, phase and ruling radius throughout each estimate. There are two separate approximations. The spatial skew primitive is tiny even after its explicit periodic correction. The spherical director has a moving-end quadrature rule whose reported angular derivative can be proved to differ from the derivative of its own finite position. The distinction already occurs with exact real arithmetic.

The relevant original implementations are positive_macro_director.py (Git 7d4dc5ac0ae8d7b95ad56ab32d7c01af955dfe19) and consistent_macro_material_director.py (Git 44559ea587f78bea1db605bf81aa8fd4933eb9bc) used by the immutable Run96 and Run99 science. The core is parametrized by \(1\le r\le2\) and a full physical longitude \(\tau\). Write \(u=(\cos\beta\,e_r,\sin\beta)\). The lower core is the same spatial field translated down by \(H=.50\).

## 1. A strict first-derivative defect in the actual moving-end rule

Put \(a=1/4,\ w=\arccos(1/9)\). At the right outer edge of the wide packet let \(x=w+a-e\), \(0<e<2a\). Let \(Q\) be the positive 16-point Gauss rule normalized to \([0,1]\). Write \(v=a-eu\). The *position* contribution to \(\tan\beta\) returned by the finite formula is exactly, in real arithmetic,
\[
 S(e)=e Q\left[K(a-eu)\{\,.90\cos(w-e(1-u))-.10\,\}\right].
\]
The code separately returns the integral of the differentiated cosine for its first derivative. Since \(dx/de=-1\), its corresponding \(e\)-derivative is \(G(e)=e Q[K(a-eu)\,.90\sin(w-e(1-u))]\). The second derivative has a further analytic endpoint term. These are three separately evaluated quantities.

Expand \(K(a-z)=\sum_{p=4}^8 A_p z^p\), where
\[
 A_p={315\over256a}\binom4{p-4}\,2^{8-p}(-1)^{p-4}a^{-p},
 \qquad .90\cos(w-z)-.10=\sum_{j\ge1}B_j z^j .
\]
Thus \(B_{2k}=.10(-1)^k/(2k)!\) and \(B_{2k+1}=.90\sin(w)(-1)^k/(2k+1)!\).
For \(S'(e)-G(e)\) the coefficient contributed at \(e^{p+j}\) is
\[
 A_p B_j Q\!\left[{d\over du}\{u^{p+1}(1-u)^j\}\right].
\]
Indeed differentiating \(S\) gives the factor \(p+j+1\), and subtracting the purported derivative supplies the remaining \(j\)-term. The exact integral of this polynomial derivative is zero. The Gauss rule integrates it exactly through degree 31. Its first potentially nonzero coefficient, at degree 32, equals
\[
 33\{Q[u^{32}]-1/33\}\sum_{p=4}^8 A_pB_{32-p}(-1)^{32-p}.
\]
The first factor is strictly negative. Subtract the square of the monic degree-16 node polynomial from \(u^{32}\). The difference has degree at most 31 and the square is positive on a set of positive measure, but vanishes at every node. In the sum the signs after removing the common positive factors are precisely those of \(B_{32-p}\). Terms \(p=8,7,4\) are positive. Relative to the \(p=8\) term, the two negative terms together have modulus bounded by
\[
 {24a^2\over25\cdot26}
 +{32a^3\,9\over25\cdot26\cdot27}<.003 .
\]
Consequently the displayed coefficient is strictly negative. On an open interval close to this genuine outer edge the reported first angular derivative differs from the true derivative of the represented position. Applying \(\arctan\) preserves this strict difference. It is a finite-quadrature effect, independent of the measured Cartesian stencil size and independent of floating-point roundoff. This argument neither establishes a geometric corner nor proves zero reach for the old core.

The discrepancy can be minute. For each fixed \(x\) replace \(\cos(x-v)\) with its degree-23 Taylor polynomial in \(v\) about zero. The same construction works for \(\sin(x-v)\). The product with \(K\) has degree at most 31 and the Gauss evaluation equals its exact integral on *every* truncated interval. On \(|v|\le1/4\), the bounds on the Taylor remainders and their first two \(v\)-derivatives are \(a^{24-j}/(24-j)!\), \(0\le j\le2\); the same bounds apply after differentiating in \(x\). Parameterize each truncated interval affinely over \([0,1]\). Its length is at most \(1/2\), its endpoint speeds are at most one, and its endpoints have zero second derivative inside each branch. With \(\|K\|_\infty<5,\|K'\|_\infty<160,\|K''\|_\infty<10^4\), the position, its true first two one-sided derivatives, and the separately integrated tags differ from the corresponding exact-convolution quantities by less than \(2^{-78}\) separately in exact Gauss arithmetic. The proof uses the integral bound and the sum of the positive quadrature weights before applying the product rule twice. A tiny two-sided error is not an identity of one-sided traces. In particular the strictly positive reach proof for the exact spherical normal offsets cannot simply be assigned to the old tagged six-jet.

## 2. The spatial primitive and its periodic correction as actual functions

Fix an actual divisor \(N\), the three primitive arrays, and the three window arrays. There is no passage to another divisor. The original science uses \(112,160,240,352\), with up to \(1.5\) and \(2\) times the final physical divisor in independent rediscretizations. Put \(h_0=d\,{\tt ratio}\). The source's calibration denominator gives
\[
 0<d\le 10^{-13},\qquad |h_0|\le10^{-10},\qquad
 d\sum|c_j|\le 10^{-10}(.0015)^2/10^5=2.25\,10^{-21}.
\]
These bounds do not require a lower bound for the period-calibration singular value. Let \(I_i\) be the actual seven-component piecewise-quintic primitive and \(J_j\) the three-component window primitive, each extended constantly beyond its support. With \(\lambda_N=p_b+\sum I_i^0(+\infty)/(2\pi)\), \(p_b=\cos(\arctan .14),z_b=\sin(\arctan .14)\), the uncorrected \(U_N\) is the following *one* spatial position:
\[
\begin{split}
 \lambda_N (U_N)_h &=(h_0p_b^2-dp_bz_b)(e^{i\tau}-1)/i\\
 &\quad+\sum_i e^{ic_i(\alpha)}
       \{h_0(I_i^3+iI_i^4)+d(I_i^5+iI_i^6)\}
       +\sum_j d c_j(J_j^x+iJ_j^y),\\
 \lambda_N (U_N)_z &=(h_0z_bp_b+dp_b^2)\tau+
          \sum_i(h_0 I_i^1+d I_i^2)+\sum_j d c_jJ_j^z .
\end{split}
\]
Each packet argument is \(\tau-c_i(\alpha)\); its spatial center rotates the corresponding complex component. Only the third packet moves. The three \(J_j\) already use world longitude. The stored endpoint values in these same formulas give \(\Delta_N(\alpha)=U_N(2\pi)-U_N(0)\). This is precisely the source's period-defect formula under the mathematical convention \(e^{2\pi i}=1\). Let \(b=B((\tau-.245)/.010)\) on the indicated free interval, extended by 0 and 1, with \(B(t)=10t^3-15t^4+6t^5\). Then, at every angle and phase,
\[
 P_N=U_N-b\Delta_N,\quad (P_N)_\tau=(U_N)_\tau-b'\Delta_N,\quad
 (P_N)_{\tau\tau}=(U_N)_{\tau\tau}-b''\Delta_N .
\]
Here \(\|b\|=1,\ \|b'\|=187.5,\ \|b''\|=10^4(10/\sqrt3)<58000\). Both derivatives of the correction vanish at its ends. The entire corrected primitive has zero period when evaluated as this mathematical continuous position. Computing a difference of separately rounded values still has its own floating-point error.

There is also a direct bound for *any actual stored Bernstein coefficients*, without identifying a returned slope tag with a derivative. For a cell of width \(h>0\) with stored controls \(c_0,\ldots,c_5\), define for \(k=0,1,2\)
\[
 A_k(c)=\max_{0\le m\le5-k}{5!\over(5-k)!h^k}\,|\Delta^k c_m|.
\]
Take the maximum across all its cells, including the constant pieces. This bounds the genuine derivatives of the represented polynomial by the convex hull property. At each joint the one-sided endpoint expressions are obtained by taking respectively the last or first of these signed differences. These formulas are exact for dyadic controls interpreted as real numbers; outward evaluation can use exact rational arithmetic. They also expose any separate control-rounding mismatch at a knot. They bound the full continuous angular circle for every phase because translation does not change a maximum and \(e^{ic_i}\) has modulus one. The finite actual phase is not frozen to the first sample.

For clarity, if all packet components have these bounds \(M_k\), all window components \(W_k\), and \(L=\lambda_N>0\), then uncorrected bounds are, for \(k\le2\),
\[
 C_k={2(2\pi+1)(|h_0|+d)+3\sqrt3(|h_0|+d)M_k+
             \sqrt3 d\sum_j|c_j| W_k\over L}.
\]
The first term also covers the linear vertical primitive and both derivatives of the base circle. In particular \(\|\Delta_N\|\le C_0\) because the primitive starts at zero. A directly calculated endpoint bound can be smaller. Thus the full corrected upper bounds are \(2C_0,C_1+187.5 C_0,C_2+58000 C_0\), component-independent Euclidean norms. The original R873 primitive may use different legitimate period calibration and windows. In common physical longitude its three bounds are \(\pi10^{-8},\,1.90\,10^{-8},\,5\,10^{-7}\), by the original material derivative bounds, \(|\psi_\tau|<1.90\) and \(|v'|/\lambda<11\). Adding these three numbers to the corresponding corrected bounds gives actual same-longitude difference bounds without equating the two calibrations, families or phase-zero metrics.

An a priori specialization states explicitly the arithmetic under which the constants are proved. Interpret all original quadrature sums, shared endpoint data and conversion from exact Hermite jets into Bernstein controls in real arithmetic, with the stored divisor and no passage to a limit. The old broad position and its two tags differ from the exact R873 longitude profile by the small errors just estimated on each branch. With \(|(f,f')|<.942\), \(0<f+f''<4.59\), their arctangent gives \(p>.727,\ v<1.376\), \(|\beta'|<.943,\ |\beta''|<7.25\), and \(|v'|<7.4\), including the derivative of the actual sampled slope in \(v\). For that last inequality apply Cauchy–Schwarz to \(v=|(p,\beta')|\) and \((p',\beta'')\). Any extra difference from differentiating a separate edge quadrature for \(\beta'\) admits the same Taylor-remainder estimate. Directly in the seven component integrands this gives \(|g|<4,\ |g'|<40\) and the tagged endpoint slopes are also below 40. For the windows \(|g|<1.4,\ |g'|<1500\): the derivative of \(\exp(-1/(1-x^2))\) has absolute value at most \(8/e^2\) on the unit interval before division by .0015. The three translated packet supports remain disjoint throughout.

For any cell the positive quadrature increment \(D\) satisfies \(|D|\le h M\) and \(|D-hg(0)|\le Hh^2\) if the genuine integrand is \(H\)-Lipschitz. The endpoint Hermite controls are
\[
 Y_0,\quad Y_0+hg_0/5,\quad Y_0+2hg_0/5+h^2g'_0/20,\quad
 Y_1-2hg_1/5+h^2g'_1/20,\quad Y_1-hg_1/5,\quad Y_1 .
\]
Subtract the affine primitive \(Y_0+s g_0\). Each residual control is bounded by \(1.5Hh^2\) using \(|g_1-g_0|\le Hh\) and the slope bounds, even if a bounded tagged slope was used as the prescribed Hermite acceleration. First and second Bernstein differences now give \(|Y'|\le M+15Hh,\ |Y''|\le120H\). The largest packet cell has \(h<.0306\) and its total support length is below 3.42; a window cell has \(h\le.003/16\). Directly from the unsimplified six controls or their differences one can take
\[
 (M_0,M_1,M_2)=(14,23,4800),\qquad
 (W_0,W_1,W_2)=(.005,6,180000).
\]
The global normalized quadrature \(\lambda_N\) is the exact positive quadrature average of the spherical speed on the disjoint packets and its constant value on their complement, so \(.727<\lambda_N<1.376\). Substitution in \(C_k\) gives \(C_0<1.22\,10^{-8}\), \(C_1<1.9\,10^{-8}\), \(C_2<3.5\,10^{-6}\). In particular the corrected spatial skew in common physical longitude has the explicit one-sided bounds
\[
 \|P_N\|<2.5\,10^{-8},\qquad
 \|(P_N)_\tau\|<2.4\,10^{-6},\qquad
 \|(P_N)_{\tau\tau}\|<.00072 .                                      \tag{1}
\]
These inequalities are uniform on the entire circle and all phases. They use neither donated coordinates nor measurements on a handful of meridians.

The corresponding *material* derivatives are those of the inverse of the very same arclength primitive: write \(J=\partial_\tau(\lambda_N\psi)\). Then
\[
 \tau_\psi=\lambda_N/J,\qquad
 \tau_{\psi\psi}=-\lambda_N^2 J'/J^3,\qquad
 (P_N)_{\psi\psi}=(P_N)_{\tau\tau}\tau_\psi^2+(P_N)_\tau\tau_{\psi\psi}.
\]
For example the five speed controls of an exact-data quintic arclength, including its base term, are \(v_L,\ v_L+h v'_L/4,\ 5\overline v-2(v_L+v_R)+h(v'_R-v'_L)/4,\ v_R-hv'_R/4,\ v_R\). The rule has centered mean \(h/2\) and positive weights, so \(|\overline v-v_{L,R}|\le7.4h/2\). Thus \(J>.727-2.5(7.4)(.0306)>.15\) and \(|J'|<120(7.4)<890\). Away from the period correction use \(C_1,C_2\); **on** its support \(J=p_b,\ J'=0\), because the whole correction occupies a free interval at every phase. The two estimates give \(\|(P_N)_\psi\|<3.4\,10^{-6}\) and \(\|(P_N)_{\psi\psi}\|<.012\). At equal numerical material labels add \(10^{-8}\) and \(10^{-7}\), respectively, for the R873 skew. This additive comparison controls the small skew alone. The arclength reparametrizations can differ, so it does not identify the full director or the full phase-zero material fields at two different divisors. In an actually returned binary representation, the non-rounded quintic estimates and the finite coefficient formulas above are to be distinguished. Without the actual coefficient bounds and trace checks, (1) is not an interval certificate for the data stored by a particular runner.

## 3. A finite polynomial director with true spatial derivatives

There is a repair which needs neither an approximate moving-boundary derivative nor a change of the macro design. It gives a slightly different physical donor, which must acquire its own phase-zero metric. Let
\[
 C(t)=\sum_{j=0}^{11}{(-1)^j t^{2j}\over(2j)!},\quad
 w_*={145945531\over10^8},\quad
 m_*(t)=
 \begin{cases}.10+.90\{C(t)-C(w_*)\},& |t|\le w_*,\\
 .10,& |t|>w_* .
 \end{cases}
\]
Use the even periodic continuation. The cutoff \(w_*\) differs from \(w\) by less than \(10^{-7}\), by the alternating cosine series applied to \(w_*\pm10^{-7}\) and monotonicity there. The exact value \(.10\) at both endpoints avoids a step in the original nonsmoothed profile. \(C\) is strictly decreasing on the positive interval: its first derivative differs from \(-\sin t\) by at most \(t^{23}/23!\), whereas \(\sin t\ge 2t/\pi\) there. The kernel and the marks are the original ones. The new broad position \(f_*=.04+K*m_*+b_1+b_2\) is piecewise polynomial with rational coefficients; translating the polynomial by \(c_\alpha\) is its only phase dependence. This donor may be evaluated without quadrature. On the outer wing \(y=w_*+a-|x|\in[0,2a]\) put \(B_j^*=.90(-1)^j C^{(j)}(w_*)/j!\). The entire nonconstant wing equals precisely
\[
 \sum_{p=4}^8\sum_{j=1}^{22}
       A_pB_j^*\,{p!\,j!\over(p+j+1)!}\,y^{p+j+1}.                 \tag{2}
\]
On the inner interval the broad excess is the single polynomial
\[
 .90\left\{\sum_{j=0}^{22}{C^{(j)}(x)\over j!}
                        \int_{-a}^{a} K(v)(-v)^j\,dv-C(w_*)\right\}. \tag{3}
\]
Each integral is rational, and the odd ones vanish. At the outer boundary (2) has a zero of order at least six. At \(|x|=w_*-a\) the small excluded sliver between the full integral (3) and the truncated one has width \(d\); one factor from \(C-C(w_*)\), four from the kernel, and integration give a factor \(d^6\). Consequently the two exact positional polynomials have identical derivatives at the shared endpoint through order five. Direct differentiation of (2) and (3), with the sign of \(|x|\), gives the actual first and second derivatives of this single position. There is no difference even in principle between its differentiated finite position and its mathematical derivative. These identities hold for the exact rational polynomials. If converting to machine coefficients, keeping an endpoint-factored common Hermite representation preserves their common nodal jets in the definition; a floating evaluation error is reported separately. Independently rounding unrelated monomial pieces and assuming their joins remain exactly equal would undo the argument.

The difference from the R873 exact convolution includes the change of cutoff. On \([-w_*-10^{-6},w_*+10^{-6}]\) the errors in \(C,\ C',\ C''\) are at most \(1.47^{24}/24!,1.47^{23}/23!,1.47^{22}/22!\). Everywhere, including the short fringe where only one unsmoothed support remains active, \(\|m_*-m\|_\infty<2\,10^{-7}\). Transfer derivatives to the compact kernel to cover the entire angle without using derivatives across an unsmoothed corner. The first two \(L^1\) derivative norms of \(K\) are below 10 and 5000 respectively: the first is twice the height, and the second follows even from its absolute supremum \(<10^4\) times its support length \(1/2\). Thus \(\|(f_*-f, (f_*-f)', (f_*-f)'')\|\) is bounded separately by \(2\,10^{-7},2\,10^{-6},.001\). In particular \(f_*+f_*''> .0259,\ \kappa_*<4.60,\ |(f_*,f_*')|<.943,\ p_*>.727,\ v_*<1.377\). These margins give the same signed spherical offset proof through angle .20: \(\cos(.20)-4.60\sin(.20)>0\), radial component exceeds .51, and \((.727)^2\cos(.20)/1.377-\sin(.20)>0\). The entire unskewed truncated cone therefore has reach at least \(\sin(.20)\), including both boundary circles. This is a uniform continuous statement about the new polynomial donor.

## 4. Transfer to the two corrected core annuli

Here is the needed perturbation argument without assuming that a general finite skew has the special analytic form \(h u+dN\) after interpolation. Set \(G(r,\tau)=r u_*(\tau)\), \(X=G+P_N\). Use the shortest lifted longitude difference \(\delta\in[-\pi,\pi]\). From \(|ru-r'u'|^2=(r-r')^2+rr'|u-u'|^2\) the unskewed chord is at least \(c|(\Delta r,\delta)|\), \(c=.46\), since \(2(.727)/\pi>.46\). The columns \(u_*,r\partial_\tau u_*\) are orthogonal and have lengths at least .727. Their total second differential has norm below 30: \(G_{\tau\tau}=r(-p e_r-2z\beta'e_\phi+\beta''e_\beta-(\beta')^2u)\), \(G_{r\tau}=u_\tau\), \(G_{rr}=0\), with the bounds above. At a fixed point set \(A=I+P_\tau\otimes d\tau\) using the tangent covector \(d\tau\) extended by zero on the unskewed normal. Then \(A\,DG=DX\), \(\|A-I\|\le\eta=\|P_\tau\|/.727\). For each unit normal-cone vector \(n\) of the perturbed annulus, \(A^Tn\) belongs to the unskewed normal cone also at either boundary: it has the correct sign on every feasible tangent velocity. Its norm is at most \(1+\eta\). Taylor expansion along the lifted segment bounds the remainder
\[
 |P(\tau+\delta)-P(\tau)-(A-I)\{G(r',\tau+\delta)-G(r,\tau)\}|
 \le {1\over2}(\|P_{\tau\tau}\|+30\eta)|(\Delta r,\delta)|^2.
\]
The full unskewed normal-cone inequality and \(|\Delta X|\ge(1-\zeta)|\Delta G|\), \(\zeta=\|P_\tau\|/.46\), give
\[
 {2\langle n,\Delta X\rangle\over|\Delta X|^2}
 \le {(1+\eta)/\sin(.20)+(\|P_{\tau\tau}\|+30\eta)/.46^2
               \over(1-\zeta)^2}.                                  \tag{4}
\]
The chord bound in particular gives embedding. For the repaired real Hermite primitive the slight latitude changes leave \(|g|<4, |g'|<40,\lambda_N>.727\) and all bounds (1) valid. The right side of (4) is below \(5.05\), so each closed corrected annulus has reach above .198. Two unskewed cones vertically separated by .50 are separated by at least \(.50/\sqrt{1+.943^2}\) using their homogeneous horizontal Lipschitz graph over the entire plane. Their perturbations cost at most \(5\,10^{-8}\). The separation still exceeds .363, so their full union has reach above .1815, uniformly in phase and for each declared finite divisor. The same calculation with the actual measured rational coefficient bounds is available for a stored finite realization whose corresponding seams and angular inverse are certified.

This proves the core estimate for the *corrected* finite mathematical position. In particular no smoothness or reach is inferred from the old mismatched Gauss tags. The global physical metric on the two lips, their mixed and longitudinal principal curvature, all contacts involving those lips and the terminal held displacement of the complete closed image require the actual newly defined field. The full science must compare any such field with its own true \(F_0\). The polynomial comparison, the small period size and the old finite mesh outcomes do not supply those remaining quantities.
