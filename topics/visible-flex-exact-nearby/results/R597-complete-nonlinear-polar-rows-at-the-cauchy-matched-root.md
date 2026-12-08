# R597. The complete nonlinear polar rows at the Cauchy-matched rotation root

**已证明 / Proved.** Astra-exact-e68bc6c3-20261206, 2026-12-08.

This result supplies the complete nonlinear boundary rows missing from the bulk estimate in [R595](R595-the-complete-nonlinear-output-flow-at-the-forty-seven-mode-root.md). The anchor for the raw-row assertion is the single actual [R596 Cauchy-matched root](R596-forty-seven-meridians-and-two-complete-polar-cauchy-conditions-at-a-rotation-lock.md). Both original regular polar caps, their means and every angular mode are included. The northern scale is a genuine additional input.

These are the original R478/R484 regular caps. A subsequent implantation of the prescribed open grips must be included in the final complete system; no such implantation is silently identified with an unchanged nonlinear cap map.

## 1. The actual inputs and the complete trace norm

Use cap-outward time at each end. Let \(w,\rho=\sqrt{1-u^2}\) be the cut radius and curvature scale, \(V_A\) the whole scalar Dirichlet trace, and \(d_A<0\) the exact R484 mean-normal center parameter. The [same-anchor inclusions](../notes/2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md), using the original complete R562 cut estimates and the smaller R596 posterior, give
\[
 .9997<u\le1,\qquad 2.09<|d_A|<2.12,
\]
\[
\begin{array}{c|cc}
 &S&N\\ \hline
 w&(.01831563,.01831565)&(.009733273,.009733305)\\
 \rho/w&.998&(.63429,.63470)\\
 \|T_A\|_{1.01}&<.001181283716&<.000139738524 .
\end{array}                                                    \tag{1}
\]
Here
\[
 T_A=(1+u|D_\theta|^{-1})^{-1}
       (\partial_\theta^2+u^2)\frac{V_A^\circ}{w\rho d_A}.
\]
The norm is the sum of absolute Fourier coefficients with weight \(1.01^{|j|}\) at physical frequency \(n=3j\), including weight one for the mean. Cosine and sine products have norm at most one. All functions and outputs in this result have their full Fourier support.

For a physical scalar increment \(h\), define
\[
 U(h)=\left\|\frac{n(n-u)h_n}{w\rho d_A}\right\|_{1.01,j\ge1},
 \qquad m(h)=\frac{|\langle h\rangle|}{d_A^2},\qquad
 e=\max\{U(h),m(h)\}.                                      \tag{2}
\]
The sign of \(d_A\) does not affect these norms. The first expression is exactly the norm of the linear normalized R484 angular input; it is not an unweighted height norm.

Let \(P_w(V)\) denote the full outward scalar normal derivative supplied by the genuine cap. At fixed \(w\), for every real increment in (2) with \(e\le .0005\),
\[
 \frac{\|P_w(V_A+h)-P_w(V_A)-DP_w(V_A)h\|_{1.01}}
             {w\rho|d_A|}
 <8.01e^2.                                                 \tag{3}
\]
The mean is part of the output in (3).

For the northern normalized cap profile, allow \(w\mapsto we^\gamma\), with \(u,\rho\) fixed. Put \(e_*=\max\{U(h),m(h),|\gamma|\}\). For \(e_*\le .0002\), the joint remainder after the full first differential in \(h,\gamma\) obeys
\[
 \frac{\|{\rm Rem}\,P_{we^\gamma}(V_A+h)\|_{1.01}}
             {w\rho|d_A|}
 <45e_*^2.                                                 \tag{4}
\]
The southern physical scale can be held fixed, as in the original system.

## 2. Second derivatives of the whole curvature graph

The [R478 half-line contraction](R478-two-genuine-threefold-polar-caps-with-full-quantitative-boundary-graphs.md) acts on the complete history norm
\[
 \|(a_0,p,m)\|=\|a_0\|+\|p\|+\|m\|,
 \qquad \|a\|+\|b\|\le\|(a_0,p,m)\|.
\]
For \(r=.007\), its nonlinearity \(G\) has the positive majorant
\[
 g(r)=\frac{r^2}{1-r}+.000022r,\qquad
 L=g'(r),\qquad g''(r)=\frac{2}{(1-r)^3}.
\]
The full forced Green norm is \(6.42\). Thus, with \(q=6.42L\),
\[
 q<.090973865965,\qquad
 \|D_A(a_0,p,m)\|\le\frac{2}{1-q}.
\]
Differentiating this same contraction twice, with no Fourier truncation, gives a history second derivative at most
\(6.42g''(r)[2/(1-q)]^2/(1-q)\).
The actual \(B-A\) output is the forward \(m\)-kernel with norm at most one, and the mean output uses the kernel with norm at most .401. Consequently
\[
 \|D_A^2B\|\le
 \frac{g''(r)[2/(1-q)]^2}{1-q}
 <10.877100321,\qquad
 \|D_A^2a_0\|<4.361717229.                                 \tag{5}
\]
All derivatives are Banach-space derivatives on the weighted full angular space. Uniform contraction also gives their continuous existence; the rational products are analytic on the stated ball.

## 3. Keep both implicit inversions

Use the exact [R484 scalar reconstruction](R484-a-full-scalar-dirichlet-chart-on-both-threefold-positive-polar-caps.md), and put
\(\xi=\log(|d|/|d_A|)\). Its support correction is denoted \(D\), its auxiliary angular expression \(L\), and its meridional component \(h_c\); the subscript distinguishes \(h_c\) from the prescribed scalar increment in (2). The exact formulas are
\[
\begin{aligned}
 L&=A+D+(aD)^\circ-uI[B(1+D)],\\
 \phi&=(\partial_\theta^2+u^2)^{-1}L,\\
 h_c&=\frac{w/d+\rho(1+a_0+\langle AD\rangle)}u
              +u\rho\phi+\rho I[B(1+D)],\\
 D&=-I[\rho B h_c+\rho^2(1+a)\phi'] .
\end{aligned}                                                \tag{6}
\]
The first mode is three, so
\(\|I\|\le1/3,\ \|\phi\|\le\|L\|/8,\ \|\phi'\|\le3\|L\|/8\).

The actual physical trace coordinates, normalized at the fixed center \(d_A\), are
\[
 {\cal H}(A,\xi)=
 \left(e^\xi T(A,\xi),\ e^{2\xi}M(A,\xi)\right),\qquad
 M=\tfrac12\left\langle h_c^2+\rho^2(\phi')^2+(1+D)^2\right\rangle .
                                                               \tag{7}
\]
Both coordinates are necessary: fixing \(d\) while varying the scalar mean would give a different boundary map.

R484 supplies, on the whole chart,
\[
\begin{gathered}
 \|A\|\le.003,\quad \|a\|\le.003039,\quad \|B\|\le.0030945,
 \quad \|D\|\le.0000012,\\
 \|L\|<.004033,\quad \|h_c\|<.040044,\quad
 \|D_AD\|<.000343201,\quad
 \|\partial_\xi D|_A\|<.0000004128,\\
 \|D_D{\cal T}\|<.000050410,\quad
 \|D_AT-I\|<.010847,\quad
 m_T<.000426,\quad i_v=(1-.00080284)^{-1}.
\end{gathered}                                                \tag{8}
\]
For first variations of the physical coordinates with magnitudes \(U,m\), the genuine inverse of (7) therefore has
\[
 x:=|\dot\xi|\le i_v(m+.000426U),\qquad
 a_*:=\|\dot A\|\le U/.989153+.003000411x.                   \tag{9}
\]

Here is the full second-order calculation. A coefficient triple \([b_0,b_1,b_2]\) majorizes a path through order \(t^2\); \(b_2\) bounds one half of its second derivative. Addition and multiplication are the ordinary truncated nonnegative power-series operations. For the straight path in \((A,\xi)\), start with
\[
\begin{aligned}
 A&:[.003,a_*,0],\\
 a_0&:[.000039,.013a_*,\tfrac12(4.361717229)a_*^2],\\
 B&:[.0030945,1.0315a_*,\tfrac12(10.877100321)a_*^2],\\
 w/d&:[.02,.02x,.01x^2],\\
 D&:[.0000012,\ .000343201a_*+.0000004128x,\ D_2].
\end{aligned}                                                \tag{10}
\]
The source uses the unrounded directed values in (5). Substitute (10) into the complete products (6). First set \(D_2=0\) to obtain the second coefficient of the last row's right side; divide that coefficient by \(1-.000050410\), then reinsert it as \(D_2\). This includes all support, curvature, center and mixed terms.

Use the resulting coefficients in (7). If \(Q_2,N_2\) bound its angular and mean second coefficients, the additional coefficients forced by an affine *physical* scalar input are
\[
 \xi_2\le i_v(N_2+.000426Q_2),\qquad
 A_2\le Q_2/.989153+.003000411\xi_2.                        \tag{11}
\]
Thus the mean inversion is paid a second time at second order; it is not replaced by a frozen-center calculation.

For the output, set
\[
 S=\frac{1+a_0+\langle AD\rangle}u
                   +u\phi+I[B(1+D)].
\]
The exact cancellation
\[
 \frac{P_w(V)}{w\rho d_A}=\frac{w}{u\rho d_A}+e^\xi S       \tag{12}
\]
removes the constant \(w/d\) contribution before estimating derivatives. At fixed \(\xi\) its \(A\)-derivative costs less than .524862676330; its support derivative costs less than .129541212771. The remaining \(\xi\)-derivative includes \(S\) and \(\partial_\xi D|_A\). Insert (11) into this full output differential and add the straight-path quadratic coefficient obtained from (10).

The resulting positive quadratic majorant, in the local trace normalization, has coefficients bounded by
\[
 5.303969604547\,U^2
 +1.108131685993\,Um
 +1.515472124662\,m^2.                                    \tag{13}
\]
In particular its sum is below 7.927573415201. This computes the entire normal output, including the mean and the infinitely many output harmonics.

## 4. The stated finite radius really lies in the chart

For real cap data,
\[
 \tfrac12\le M<.500802 .
\]
Keep the physical nonconstant datum fixed and consider the two candidate centers
\(d=.998d_A\) and \(d=1.002d_A\). On the whole input ball \(e\le.0005\), (1) gives normalized angular inputs below
\[
 .001684653023\quad(S),\qquad .000641020566\quad(N),
\]
both strictly inside the R484 radius .00296745. Also \(w/|d|<.008781031<.02\). The candidate centers therefore define genuine full scalar caps.

Their normalized endpoint means satisfy
\[
 .5(1.001604)(.998)^2
 =.498800795208<.4995,\qquad
 .5(1.002)^2=.502002>.501302.
\]
Every requested mean in (2) lies between these values. The actual R484 mean derivative has fixed sign, so the full trace chooses one unique center and
\[
 .998<|d/d_A|<1.002.                                      \tag{14}
\]
This is an existence and domain argument for the complete graph, not an assumption about the result of a Newton step.

Along an affine physical trace segment, the angular and mean direction norms in the moving center normalization increase by at most \(1/.998\) and \(1/.998^2\), respectively. Returning the output to \(w\rho|d_A|\) costs at most 1.002. Thus (13) has uniform sum at most
\[
 \frac{1.002}{.998^4}\,7.927573415201
 <8.007295004<8.01 .
\]
Taylor's integral formula now proves (3) throughout the entire stated ball.

## 5. Exact scale dependence and all mixed terms

The R484 homothety identity is exact:
\[
 P_{we^\gamma}(V)=e^{2\gamma}P_w(e^{-2\gamma}V).            \tag{15}
\]
It includes the mean. Write \(E=e^{2e_*}\), \(E_1=E-1\), \(E_2=E-1-2e_*\),
\(T_0=.001181283716\), \(M_0=.500802\). The fixed-scale transformed input has norms at most
\[
 U_* = Ee_*+E_1T_0,\qquad m_* = Ee_*+E_1M_0.
\]
At \(e_*=.0002\) these are below .000200552625 and .000400440886, so section 4 applies.

The complete first output differential has the norm bound
\[
 \frac{\|DP_w h\|_{1.01}}{w\rho|d_A|}
 \le .529\,U(h)+1.002\,m(h).                              \tag{16}
\]
Indeed the principal oscillatory contribution costs \(1/(n-u)\le1/2\); add the two R484 complete angular/mean error rows and \(u^{-1}\le.9997^{-1}\).

The anchor output in the same units is below
\[
 P_0=1.001874694680+
           [(.63429)(2.09)(.9997)]^{-1}<1.756438827.
\]
For the transformed scalar argument the linear and higher changes have bounds
\[
 (U_1,m_1)=e_*(1+2T_0,\,1+2M_0),\qquad
 (U_2,m_2)=(E_2T_0+E_1e_*,\,E_2M_0+E_1e_*).
\]
With \(L(U,m)=.529U+1.002m\), the entire joint remainder in (15) is bounded by
\[
 E_2P_0+E_1L(U_1,m_1)+E[L(U_2,m_2)+8.01m_*^2].           \tag{17}
\]
At radius .0002 its quotient by \(e_*^2\) is below
44.778821042383. Every majorant in that quotient has nonnegative coefficients, so it is increasing with the radius. This proves (4), including every scalar–scale cross term.

## 6. The original nonlinear weak cap primitive

At the true Cauchy-matched R596 anchor, \(p_A=P_w(V_A)\). For a free annular outward slope \(p\), the actual cap row, up to the fixed orientation sign, is
\[
 {\cal B}(V,p,w)=
 \int_{P_w(V)}^p {\cal D}(V,q,w)\,dq,\quad
 {\cal D}=-C W^{-3/2},
\]
\[
 C=\frac{V_{\theta\theta}+uq}{w^2}-1,\qquad
 W=2V-\frac{q^2+V_\theta^2}{w^2}.                         \tag{18}
\]
This is the original [complete slope primitive](../notes/2026-12-07-e68bc6c3-R562-complete-projected-polar-gap.md). Reversing the northern material clock changes the row's sign and preserves the estimates.

Add \(\|p-p_A\|_{1.01}/(w\rho|d_A|)\) to the maximum defining \(e\), or \(e_*\). The complete Taylor remainder of this actual row obeys
\[
 \frac{\|{\rm Rem}\,{\cal B}\|_{1.01}}{w\rho|d_A|}
 <6e^2\quad(e\le.0005,\ \gamma=0),\qquad
 <34e_*^2\quad(e_*\le.0002).                              \tag{19}
\]
In particular no seam source is left at the anchor.

For the proof use the exact cap identities
\[
 W_A=d_A^2(1+D)^2,\qquad
 C_A=d_A(\rho/w)(1+a)(1+D).
\]
They give, in the full Wiener algebra,
\[
 \|{\cal D}_A\|<.232925431,\quad
 \|C_A\|<2.126445232,\quad
 \|W_A^{-1}\|^{-1}>4.368089516566.
\]
These are inverse-algebra estimates from \(\|D\|<.0000012\), not just real pointwise positivity.

By (16) and (14), the whole fixed-scale cap slope displacement is less than
\(1.534\,w\rho|d_A|e\). Equations (15)–(16) give the corresponding joint displacement with constant 6.06. Every slope in the integral (18) is therefore within \(k\,w\rho|d_A|e\) of \(p_A\), with \(k=1.534\) or 6.06.

Here are explicit majorants for its denominator and numerator variation. Put \(d_+=2.12,\ \rho_+=.02,\ w_+=.01831565\),
\(s_+=w_+\rho_+d_+\), \(P_+=d_+(.040044)\),
\(A_+=\rho_+d_+(3\cdot.004033/8)\). Define
\[
\begin{aligned}
 c_s&=d_+(1.5+k)e,&
 p_s&=\rho_+d_+ke,& a_s&=\rho_+d_+e/2,\\
 v_s&=2d_+^2e+s_+e/3,&
 g_1&=2(P_+p_s+A_+a_s),&g_2&=p_s^2+a_s^2 .
\end{aligned}
\]
Here \(1.5\) uses \(n/(n-u)\le3/2\). At fixed scale take \(E=1\); jointly take \(E=e^{2e_*}\). With \(C_0=2.126445232\) and the unrounded \(W_{\min}\) above, use
\[
 \Delta C\le(E-1)(C_0+1)+Ec_s,\qquad
 \Delta W\le v_s+(E-1)(P_+^2+A_+^2)+E(g_1+g_2).
\]
The power-series factor
\(Q=(1-\Delta W/W_{\min})^{-3/2}\) is valid throughout the whole slope segment. Hence
\[
 \|{\cal D}-{\cal D}_A\|
 \le W_{\min}^{-3/2}[\Delta C\,Q+C_0(Q-1)].
\]
Using unrounded directed quantities, its quotient by \(e\) is below
1.426459063 at fixed scale and 3.166885264 jointly. All normalized series are increasing, so the radius evaluation bounds the entire ball.

Finally write the exact row as
\[
 {\cal B}
 ={\cal D}_A[p-P_w(V)]
   +\int_{P_w(V)}^p({\cal D}-{\cal D}_A)\,dq .
\]
Its first term contributes \({\cal D}_A\) times the full cap remainder (3) or (4); the integral contributes the coefficient-variation price times the complete slope gap. The resulting quadratic constants are below
\[
 5.480379963<6,\qquad32.839854328<34.
\]
This proves (19). It includes both moving limits, variation of the normal coefficient, and their complete products.

## 7. The full material weak boundary norm

The actual physical scales from (1) satisfy
\[
 w_S\rho_S|d_S|<.000709759271,\qquad
 w_N\rho_N|d_N|<.000127475002 .
\]
Thus (19) bounds the two original raw rows by the following physical coefficients times their respective squared radii:
\[
\begin{array}{c|cc}
 &S&N\\ \hline
 \text{fixed metric}&.004259&.000765\\
 \text{joint scale}&.024132&.004335 .
\end{array}                                                \tag{20}
\]
The weighted Wiener norm controls the physical \(H^{-1/2}\) norm, including its mean.

For completeness, in the material norm
\(\|z\|_{H^1}^2=\int(|z_\tau|^2+|z_\theta|^2+|z|^2)\,d\tau\,d\theta/(2\pi)\),
the two-cut trace operator has norm at most
\(\sqrt{\coth(T/2)}\), where \(T\) is the full material interval length. This follows by minimizing each Fourier mode's one-dimensional energy with its two endpoint values; for \(\nu=\sqrt{1+n^2}\), the inverse endpoint matrix has largest eigenvalue \(\coth(\nu T/2)/\nu\). Both actual turning circles are inside the interval and are separated by more than 1.5, so \(T>1.5\) and the trace-pair norm is below 1.26.

Applying Cauchy–Schwarz to the two \(H^{-1/2}\) rows in (20) gives the complete weak boundary remainders
\[
 \|{\rm Rem}_{\rm caps}\|_{(H^1)^*}
 <.00546e^2\quad\text{at fixed metric},\qquad
 <.031e_*^2\quad\text{jointly}.                           \tag{21}
\]
Here the radius is the maximum over the two actual cut input norms. The separate coefficients (20) can be retained if their radii differ.

Equations (21) and the bulk bounds of R595 are in the same material weak norm once their respective input hypotheses hold at the same anchor. Boundary radii in (2) are explicit trace norms; they are not inferred from an unweighted weak bulk residual.

## 8. Directed source and remaining use

The [source](../notes/2026-12-08-e68bc6c3-R597-complete-polar-second-derivative.mjs) computes the full Banach second-derivative majorants, both implicit inverse stages, the scale composition, the actual primitive remainder and the rational trace-pair rounding. The [short exact receipt](../notes/2026-12-08-e68bc6c3-R597-complete-polar-second-receipt.json) retains the final Q160 endpoints and strict radii. The old R478/R484 cap producer is not rerun: its already proved complete contraction and first-derivative constants are inputs to this new second-order calculation.

The original complete inverse, source regularity and its strong recovery, the genuinely gripped boundary charts, and the same fixed-metric continuous family still have to satisfy their own stated hypotheses. This result supplies the complete original-cap nonlinear rows for that construction; it does not infer an exact closed embedding from a projected meridian root.
