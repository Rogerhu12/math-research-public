# R601. A quadratic complete Cauchy retraction with no angular-strip loss

Use the actual R596 anchor, the original two regular R478/R484 caps, and the complete cap norms of R597. A complete Newton tangent can be returned to the genuine nonlinear Cauchy conditions by an explicit C2 correction at the two outer cuts. This correction leaves the entire negative band, both turning neighborhoods, the metric and the physical rotation unchanged. Its angular analyticity uses the same Wiener weight 1.01 as its input.

Write \(\epsilon\) for the maximum of the two **complete** R597 input norms: the normalized angular Dirichlet increment, scalar mean, free annular slope, and, jointly, the northern logarithmic scale. The free slope is not omitted from this maximum. At fixed metric require \(\epsilon\le .0005\); jointly require \(\epsilon\le .0002\).

The two new facts are
\[
 \frac{\|\partial_\theta\operatorname{Rem}P\|_{1.01}}
 {w\rho|d_A|}
 <12.5\epsilon^2\quad\hbox{(fixed)},\qquad
 <22.2\epsilon^2\quad\hbox{(joint)}.                     \tag{1}
\]
Here \(P\) is the entire genuine scalar normal graph, including its mean before differentiation. Combine (1) with R597's undifferentiated bounds \(8.01\epsilon^2,45\epsilon^2\).

For a tangent satisfying both **complete linearized Cauchy conditions**, the resulting retraction \(L\) has
\[
\begin{array}{c|cc}
 &\text{fixed metric}&\text{joint metric}\\ \hline
 \|L\|_{\text{eight scalar jets of R599}}
       &<7000\epsilon^2&<38300\epsilon^2\\
 \|L\|_{H^1_{\rm mat}}
       &<.000212\epsilon^2&<.001188\epsilon^2\\
 \|\Delta{\cal F}_{\rm complete}\|_{(H^1_{\rm mat})^*}
       &<.0053\epsilon^2&<.0298\epsilon^2 .
\end{array}                                                   \tag{2}
\]
For the final row require that the full retraction segment remain in the joint R600 strong-jet tube of radius .001. A sufficient condition is that the tentative step's strong radius plus the first row of (2) be at most .001. This condition is additional to the cap-chart radii. The metric and auxiliary are held fixed during this retraction.

The last row is a bound for the original raw bulk plus its naturally oriented raw polar primitives. Their boundary terms cancel exactly for this zero-Dirichlet correction. No weak estimate is being used to infer strong derivatives or analytic trace bounds. Affine gauges must still be evaluated on the retracted field.

## 1. One additional angular derivative of the complete cap remainder

Retain all R597 notation and its two genuine implicit inversions. The exact scalar output is
\[
 \frac{P_w(V)}{w\rho d_A}
 =\frac{w}{u\rho d_A}+e^\xi S,\qquad
 S=\frac{1+a_0+\langle AD\rangle}{u}
       +u\phi+I[B(1+D)] .
\]
Consequently
\[
 \partial_\theta S=u\phi'+[B(1+D)]^\circ .                 \tag{3}
\]
The first physical nonzero frequency is \(n=3\). Thus
\(\|\phi'\|_{1.01}\le(3/8)\|L_{\rm cap}\|_{1.01}\), and projection onto the nonconstant terms has norm at most one. Equation (3) does not differentiate the curvature history or spend angular width. It is a bounded map on the same complete Wiener algebra.

Here are explicit bounds for the new output differential. Set
\[
\begin{gathered}
 A_*=.003,\quad d_*=.0000012,\quad
 b_1=1.0315,\quad a_1=.013,\quad
 D_A=.000343201,\quad D_\xi=.0000004128,\\
 \beta=A_*b_1,\quad \alpha=A_*(1+a_1),\\
 L_D=1+\alpha+\beta/3,\qquad
 L_A=1+d_*(1+a_1)+b_1(1+d_*)/3 .
\end{gathered}
\]
For the output in (3) take
\[
\begin{split}
 N_A&=\tfrac38L_A+b_1(1+d_*)
               +(\tfrac38L_D+\beta)D_A,\\
 N_D&=\tfrac38L_D+\beta,\qquad
 N_0=\tfrac38(.004033)+\beta(1+d_*).
\end{split}
\]
Use \(i_v=(1-.00080284)^{-1}\) and \(x_1=.003000411\). In the local current-center normalization the complete first derivative is bounded by \(a_U U+a_m m\), where
\[
 a_m=i_v(N_Ax_1+N_0+N_DD_\xi),\qquad
 a_U=N_A/.989153+.000426\,a_m .                          \tag{4}
\]
Returning a mean increment to the fixed center can cost \(1/.998\); the angular first derivative's center factors cancel. The resulting uniform numbers are
\[
 a_U<1.552412539341,\qquad a_m/.998<.009240259577,
 \qquad N_0<.004606878714.                               \tag{5}
\]

For the second derivative use the positive coefficient triples of R597 equations (10)–(11). Its already proved curvature inputs are
\(D^2B<10.877100321\), \(D^2a_0<4.361717229\).
If \(L_{{\rm cap},i}\) and \([B(1+D)]_i\) are the three coefficients obtained from those complete products, replace R597's output triple by
\[
 N_i=\tfrac38L_{{\rm cap},i}+[B(1+D)]_i,\quad i=0,1,2 .
\]
For straight \(A,\xi\) the second coefficient of \(e^\xi\partial_\theta S\) is bounded by
\(N_2+\xi_1N_1+\xi_1^2N_0/2\). Its complete physical-input remainder also includes
\[
 N_A A_2+(N_0+N_DD_\xi)\xi_2 .                          \tag{6}
\]
Here \(A_2,\xi_2\) are exactly the second implicit corrections of R597 (11); neither the angular inversion nor the mean inversion is frozen.

The new directed calculation gives the local positive quadratic majorant
\[
 9.135672828\,U^2+3.195953920\,Um+.023299135\,m^2 .        \tag{7}
\]
Its unrounded sum is below 12.354925881. The same actual cap-chart argument as R597 gives \(.998<|d/d_A|<1.002\). Changing to the fixed center costs at most \(1.002/.998^4\) for (7), so the uniform fixed-metric coefficient is below
\[
 12.479169991<12.5.                                    \tag{8}
\]
All statements concern the entire angular series, with the same weight as the data.

For joint scale use the exact homothety
\[
 \partial_\theta P_{we^\gamma}(V)
   =e^{2\gamma}\partial_\theta P_w(e^{-2\gamma}V).
\]
Put \(r=\epsilon\), \(E=e^{2r}\), \(E_1=E-1\),
\(E_2=E-1-2r\), \(T=.001181283716\), \(M=.500802\).
As in R597 set
\[
\begin{gathered}
 U_*=Er+E_1T,\quad m_*=Er+E_1M,\\
 U_1=r(1+2T),\quad m_1=r(1+2M),\\
 U_2=E_2T+E_1r,\quad m_2=E_2M+E_1r .
\end{gathered}
\]
Let \(Q(U,m)\) be the unrounded quadratic (7) multiplied by the center factor, and let \(A(U,m)\) be the first bound (4) with the mean factor \(1/.998\). The full joint second-order output is bounded by
\[
 E_2N_0+E_1 A(U_1,m_1)
       +E\{A(U_2,m_2)+Q(U_*,m_*)\}.                    \tag{9}
\]
At \(r=.0002\), the transformed input is still inside the R597 chart and (9) divided by \(r^2\) is below 22.157558924. The numerator majorants have nonnegative series coefficients after removing their constant and linear terms, so this quotient is nondecreasing with \(r\). This proves the joint bound in (1) for the whole radius. Keeping the three different coefficients in (7) is useful here; replacing the transformed mean and angular sizes by their maximum would give an unnecessary coefficient above 56.

## 2. The actual C2 retraction

At either outer cut let \(s\ge0\) be material distance into the annulus, oriented as the cap-outward clock. For the tentative scalar and metric define its full slope defect
\[
 b(\theta)=P_{w_{\rm new}}(V_{\rm new})
                   -p_{\rm tentative}.
\]
If the step satisfies the full linearized Cauchy row at the matched anchor, \(b\) is exactly the nonlinear remainder of the cap graph. The derivative of the raw primitive at that anchor is a nonvanishing scalar coefficient times the derivative of this same Cauchy condition. Thus a complete zero primitive tangent is also a complete Cauchy tangent; a finite projection alone does not suffice.

For physical Fourier index \(n=3j\) put
\[
 \ell_n=(64+|n|)^{-1},\qquad
 \zeta(t)=t(1-t)^3\ (0\le t\le1),\quad \zeta(t)=0\ (t\ge1),
\]
and define on that end
\[
 L(s,\theta)=\sum_n b_n\ell_n\zeta(s/\ell_n)e^{in\theta}. \tag{10}
\]
It has \(L(0,\theta)=0\), \(L_s(0,\theta)=b(\theta)\). It therefore changes the slope to the exact full cap value while preserving the entire Dirichlet trace. It does not require iteration of the cap equation. The two lifts have disjoint support, each within material distance \(1/64\) of its own outer cut. The actual turning circles, at material times in the R590 intervals near 4.6714 and 6.2309, are separated from these outer collars; the full interval has length above 11.9. In particular the original negative band and both of its neighborhoods are unchanged.

The polynomial and its first two derivatives vanish at \(t=1\). Moreover
\[
 \|\zeta\|_\infty=27/256,\qquad
 \|\zeta'\|_\infty\le1,\qquad \|\zeta''\|_\infty\le6 .
\]
Let \(B_0=\|b\|_{1.01}\), \(B_1=\|\partial_\theta b\|_{1.01}\). The choice of width gives
\[
\begin{array}{lll}
 |L|\le(27/256)B_0/64,&
 |L_s|\le B_0,& |L_\theta|\le(27/256)B_0,\\
 |L_{ss}|\le384B_0+6B_1,&
 |L_{s\theta}|\le B_1,&
 |L_{\theta\theta}|\le(27/256)B_1 .
\end{array}                                                   \tag{11}
\]
These bounds hold in the same weighted angular norm. The derivative series up to order two converge uniformly, including at both cuts and at every shrinking support endpoint. Thus (10) is genuinely C2 on the closed annulus, not only modewise smooth.

In the base material metric, \(|u_A|<1.002\) and
\(w_A(s)\ge w_A(0)e^{-1.002/64}\) on the support. The three covariant Hessian entries are bounded by the corresponding ordinary second derivatives plus \(1.002\) times the appropriate first derivative, divided by \(w_A(s)^2\). Hence the eight-jet norm is at most
\[
 \frac{e^{2(1.002)/64}}{w_A(0)^2}
       \{(384+1.002)B_0+6B_1\}.                        \tag{12}
\]
This also dominates the value and both choices of first-derivative normalization. Since \(\rho/w_A(0)\le1\) and \(|d_A|<2.12\), substituting R597 and (1) into (12) gives coefficients below 6909.806936 and 38188.835029. This proves the first row of (2). The base-metric jets are the R600 ones; no changing metric factor has been dropped.

## 3. Exact material energy of the lift

The elementary integrals are
\[
 \int_0^1\zeta^2=\frac1{252},\qquad
 \int_0^1(\zeta')^2=\frac3{35}.                         \tag{13}
\]
Orthogonality on the material circle gives, for each physical mode,
\[
 \|L_n\|_2^2=\frac{\ell_n^3}{252}|b_n|^2,\qquad
 \|\nabla_{\rm mat}L_n\|_2^2
  =\left(\frac{3\ell_n}{35}
                +\frac{n^2\ell_n^3}{252}\right)|b_n|^2 .
\]
The gradient factor decreases for \(n\ge0\). Indeed the derivative of
\(I_1/(64+n)+I_0n^2/(64+n)^3\) has numerator
\(-I_1(64+n)^2+I_0n(128-n)<0\), since \(I_1=3/35>I_0=1/252\).
Therefore, writing
\[
 c_g^2=\frac3{35\cdot64},\qquad
 c_v^2=\frac1{252\cdot64^3},
\]
we have
\[
 \|\nabla L\|_2\le c_g B_0,\quad
 \|L\|_2\le c_v B_0,\quad
 \sqrt{c_g^2+c_v^2}<.036596459556.                       \tag{14}
\]
For the two disjoint end supports add their energy squares. The actual R597 physical scales are
\[
 s_S<.000709759271,\qquad s_N<.000127475002 .
\]
Their squared sum, multiplied by \(8.01^2\) or \(45^2\) and by (14), gives the two \(H^1\) coefficients below .000211386206 and .001187562951. This proves the second row of (2). No bound on the number of harmonics is used.

## 4. Exact cancellation of the two raw boundary variations

Use the natural weak orientation of the original cap primitives. With cap-outward slope \(p\) at either end, write
\[
 B_e(V,p)=\int_{P_e(V)}^p[-C(V,q)W(V,q)^{-3/2}]\,dq .
\]
The complete scalar weak functional is
\[
 \langle{\cal F}(v),\varphi\rangle
  =\int_\Omega {\cal R}(v)\varphi\,d\mu_{\rm mat}
      +\sum_{e=S,N}\int B_e(V,p)\varphi_e\,\frac{d\theta}{2\pi}.
                                                               \tag{15}
\]
If a row is recorded in the opposite material-clock convention, reverse its sign when writing (15). This is the natural interface orientation, not a replacement cap equation.

During the retraction hold \(g,\kappa,V\) fixed and put \(v_t=v_{\rm tentative}+tL\). R599 gives
\[
 D_v{\cal R}[L]=-\operatorname{div}(P_t\nabla L)+U_tL,
 \quad P_t=W_t^{-3/2}\operatorname{cof}B_t,\quad
 U_t=w^2(2K W_t^{-3/2}+3F_tW_t^{-5/2}).
\]
At a cut \(L=0\) and \(L_\theta=0\). The cap-outward direction is the negative of the annular outward normal. The bulk integration by parts therefore contributes
\(+ (P_t)_{\tau\tau}L_s\varphi_e\).
On the other hand, since the trace and the lower limit \(P_e(V)\) do not move,
\[
 \frac d{dt}B_e(V,p_t)
   =-C_tW_t^{-3/2}L_s=-(P_t)_{\tau\tau}L_s .
\]
They cancel exactly at both cuts for every \(t\). No second-normal-derivative trace of the test is used. Consequently
\[
 \langle{\cal F}(v_1)-{\cal F}(v_0),\varphi\rangle
 =\int_0^1\int_\Omega
       [P_t\nabla L\cdot\nabla\varphi+U_tL\varphi]
                       \,d\mu_{\rm mat}\,dt.             \tag{16}
\]

In the full joint R600 .001 tube its positive majorants give
\(W>.55\), \(\max(|X|+|M|,|C|+|M|)<9.4\),
\(|K|<9.7\), \(|F|<1\), \(w^2<3\).
For example the unrounded R600 envelopes at that radius have
\(|X|<8.173843\), \(|M|<1.145804\), \(|C|<7.545588\) and
\(|F|<.524513\).
It follows that
\[
 \|P_t\|<9.4/.55^{3/2}<25,\qquad
 |U_t|<3(19.4/.55^{3/2}+3/.55^{5/2})<200 .
\]
Equations (14) and (16) now cost, for the two ends together, at most
\[
 \sqrt{25^2c_g^2+200^2c_v^2}\,
    \sqrt{B_{0,S}^2+B_{0,N}^2}.
\]
The directed fixed/joint coefficients are below .005286536316 and .029699642220. This proves the final row of (2). In particular this bound includes the disappearance of the original cap residual, not just a bulk Dirichlet-test estimate.

## 5. Use with the complete Newton equation

At a complete linearized Cauchy tangent, (10) returns the tentative field to the exact nonlinear cap graph. It preserves the metric, control parameters, auxiliary, and the entire negative-band characteristic equation. Thus it also preserves that tentative field's actual physical rotation. It does not assert that a step which failed the genuine phase row had the desired rotation in the first place.

The original affine gauges may change by their actual value on \(L\); retain those rows. The projected meridional equations may likewise change by the complete weak amount just proved. A complete nonlinear iteration must use the retracted state when evaluating its next residual.

For a step with a given linear-solve defect, add the last row of (2) to the corresponding R599 or R600 remainder and keep the same original polar norm hypotheses. In the joint case the cap-dependent weak quadratic price is then at most
\((.031+.0298)\epsilon^2=.0608\epsilon^2\); all bulk, cut-flux and actual raw/type-fixed differences remain as stated in those results. At the retracted state the Cauchy hypothesis of R598 is now exact. Its other C1, cap and curvature-tube hypotheses still have to hold; under them its off-shell auxiliary estimate is applicable. No distributional Kazdan–Warner estimate for a mismatched seam is assumed.

The joined cap/annulus is Cauchy-matched at intermediate iterates. Global C2 agreement of the remaining normal Hessian follows at a complete Gauss zero, where the equation is affine in that Hessian entry with nonzero circular coefficient. This result does not declare an intermediate iterate to be a closed isometric embedding.

The [new source](../notes/2026-12-08-e68bc6c3-R601-cauchy-retraction.mjs) and [exact short receipt](../notes/2026-12-08-e68bc6c3-R601-cauchy-retraction-receipt.json) retain the entire calculation. The original cap and field producers are not replayed. This closes the original-cap nonlinear retraction interface; the actual full inverse, strong response, nonlinear convergence and genuinely gripped-cap persistence remain the next obligations.


## 6. The original primitive is the exact one-sided curvature jump

The boundary cancellation also has a geometric expression. At a cut put
\(r=\sqrt{2V}\), \(a=V_\theta\), \(p=v_\tau\), and
\(Q=w^2r^2-a^2>0\). For the auxiliary metric
\(\gamma=(g-dr^2)/r^2\), its material components are
\[
 E_\gamma=(w^2r^2-p^2)/r^4,\quad
 F_\gamma=-pa/r^4,\quad G_\gamma=Q/r^4,\quad
 \sqrt{\det\gamma}=w^2\sqrt W/r^3.
\]
Orient the normal of the cut toward increasing material \(\tau\). Its signed geodesic-curvature one-form is
\[
 k_\gamma\,ds_\gamma
 =\frac{\partial_\theta F_\gamma-\frac12\partial_\tau G_\gamma
       -\frac{F_\gamma}{2G_\gamma}\partial_\theta G_\gamma}
       {\sqrt{\det\gamma}}\,d\theta
 =\frac r{\sqrt W}
       \left(\frac{p(w^2-V_{\theta\theta})}{Q}-u\right)d\theta .
\]
The mixed derivatives cancel in this identity. Holding the entire Dirichlet trace and the material metric fixed gives exactly
\[
 \partial_p(k_\gamma\,ds_\gamma)/d\theta
 =\frac r{w^2W^{3/2}}(w^2-V_{\theta\theta}-up)
 =-rC W^{-3/2}.
\]
Therefore the change between the cap slope \(P(V)\) and the annular slope \(p\) is
\[
 (k_\gamma ds_\gamma)(p)-(k_\gamma ds_\gamma)(P(V))
       =r\,B(V,p)\,d\theta .                              \tag{17}
\]
Reverse the clock at the other pole consistently. Thus the original full primitive, including all angular modes and the mean, measures the exact one-sided curvature mismatch. Formula (17) is an identity of the two smooth one-sided boundary forms. It is not an assertion of an \(H^1\) test bound for a curvature measure at a mismatched seam; the retraction above removes this mismatch before using R598.
