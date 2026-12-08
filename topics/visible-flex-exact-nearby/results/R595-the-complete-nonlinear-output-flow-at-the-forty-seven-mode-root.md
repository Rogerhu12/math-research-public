# R595. The complete nonlinear output flow at the forty-seven-mode root

**已证明 / Proved.** Astra-exact-e68bc6c3-20261206, 2026-12-08.

Let \(A=(v_A,g_A)\) be the single actual R590 \(P_{46},\alpha_{1693}\) root. This result gives an explicit analytic neighborhood and the complete quadratic remainder of its actual output change. It includes every angular frequency, all material times between the original two cuts, and joint scalar/radial-metric directions. It does not reuse the numerical \(1.25\,10^7\) remainder from the different R501 anchor.

Use exactly the [current frozen-profile row](../notes/2026-12-07-e68bc6c3-R590-complete-exterior-profile.md):
\[
 {\cal T}_A(v,w,\kappa)
 =-w^2 e^{Y_A}[(lF/W^{3/2})\circ\Psi_A]
                  +\kappa l_A b_b,                       \tag{1}
\]
where
\[
 B=\nabla_g^2v-g=\begin{pmatrix}A_0&M\\M&C\end{pmatrix},
 \quad W=2v-|\nabla_gv|^2,\quad F=A_0C-M^2-KW,\quad
 l=(-C)^{-\chi}.
\]
The full function \(l_A b_b\) and the cutoff \(\chi\) are frozen. In (1) the symbol \(A_0\) denotes a cofactor entry, while the subscript \(A\) denotes the R590 anchor. For \(z=v-v_A\),
\[
 X_A=-\frac{\chi z_\theta}{w_A^2C_A},\qquad
 Y_A=\frac{\chi u_Az_\tau}{w_A^2C_A}
 +\frac{\chi(1-\chi)(C_A)_\theta z_\theta}{w_A^2C_A^2}.     \tag{2}
\]
The map \(\Psi_A\) is the time-one angular flow of \(X_A\), at each fixed material time.

The anchor value, auxiliary column, raw polar rows and all material weak projections agree with R590 after division by the fixed \(l_A\). The actual derivative is the whole type-fixed self-adjoint operator used in R594, as proved by R499/R501 and the current frozen-profile lemma. The construction in this result remains frozen at this anchor.

## 1. Norm and the quantitative conclusions

Write \({\cal A}_r\) for the uniform norm over the full compact material time interval and physical angular strip \(|\Im\theta|\le r\). Time analyticity is not assumed. Define
\[
 \|z\|_{\mathrm{str},r}=
 \max\left\{
 \|z\|_r,\|z_\tau/w_A\|_r,\|z_\theta/w_A\|_r,
 \|z_\tau/w_A^2\|_r,\|z_\theta/w_A^2\|_r,
 \|(\nabla_{g_A}^2z)_{ss,s\theta,\theta\theta}\|_r
 \right\}.                                                \tag{3}
\]
The last maximum contains all three Hessian components. Work in the complete graph space of twice differentiable material-time functions with these continuous holomorphic angular jets.

For fixed metric put \(e=\|z\|_{\mathrm{str},.005}\). If \(e\le10^{-5}\), the complete Taylor remainder of (1), after division by \(w_A^2\), satisfies
\[
 \left\|w_A^{-2}
 \bigl({\cal T}_A(A+z,\kappa+\delta\kappa)
       -{\cal T}_A(A,\kappa)-D{\cal T}_A[z,0,\delta\kappa]\bigr)
 \right\|_{.00225}
 <1.65\,10^7 e^2.                                         \tag{4}
\]
After further division by fixed \(l_A\), the bound is \(1.238\,10^8e^2\).

For a radial metric increment use \(w=w_Ae^\gamma\), and set
\[
 e_*=\max\left\{\|z\|_{\mathrm{str},.005},
 |\gamma|,\ |\gamma_\tau/w_A|,\ |\gamma_{\tau\tau}/w_A^2|
 \right\}.
\]
Here the suprema are on the full time interval. For \(e_*\le3\,10^{-5}\), the joint Taylor remainder in the \((z,\gamma)\) chart, including all mixed terms, has the bounds
\[
 \|w_A^{-2}{\rm Rem}\|_{.00225}<1.96\,10^8e_*^2,\qquad
 \|w_A^{-2}l_A^{-1}{\rm Rem}\|_{.00225}<1.474\,10^9e_*^2.   \tag{5}
\]
The auxiliary part in (1) is affine with a fixed coefficient, so its second and mixed derivatives vanish identically. No restriction on \(\delta\kappa\) is needed for (4)--(5).

For the actual material weak norm of R590, with measure
\(d\tau\,d\theta/(2\pi)\) and the \(H^1\) norm controlling its material \(L^2\) norm, the complete **bulk** remainders of the row \({\cal T}_A/l_A\) satisfy
\[
 \|{\rm Rem}_{\rm bulk}\|_{(H^1)^*}
 <1.271\,10^9e^2\quad\hbox{at fixed metric},\qquad
 <1.514\,10^{10}e_*^2\quad\hbox{jointly}.                  \tag{6}
\]
The original nonlinear polar equations are unchanged by the output change. Their own nonlinear graph remainders must be included when using (6) in a complete boundary solve.

## 2. A new complete complex neighborhood at the actual anchor

The [whole-cylinder eight-jet table](../notes/2026-12-07-e68bc6c3-R590-remaining-material-equations.md) and its [directed reduction](../notes/2026-12-08-e68bc6c3-R590-complete-material-jet-prices.mjs) provide two distinct increments relative to the original R497 field and metric \(g_b\).

| Increment | Value | \(p/w_b\) | \(a/w_b\) | Hessian \(ss\) | \(s\theta\) | \(\theta\theta\) |
|---|---:|---:|---:|---:|---:|---:|
| Solved degree-138 field | 3.672288e-10 | 1.171271e-6 | 9.838563e-7 | 2.356962e-5 | 2.216930e-5 | 2.062575e-5 |
| Held degree-nine profile | 5.981957e-12 | 1.107690e-9 | 1.287583e-12 | 2.053933e-7 | 2.387500e-10 | 2.836627e-10 |

The metric increment obeys
\[
 |\gamma_b|<4.292012\,10^{-12},\quad
 |\gamma_b'|/w_b<4.968777\,10^{-10},\quad
 |\gamma_b''|/w_b^2<9.187825\,10^{-8}.                      \tag{7}
\]
These are whole \(96+240+240\) closed-row bounds. They are not bounds restricted to the turning collars.

At physical width .005 multiply the first row separately by \(e^{.69}\) and the second by \(e^{.045}\), by the trigonometric Bernstein inequality. The metric is radial. The original R501 whole-strip bounds apply to the unchanged R497 background. In particular its angular-gradient bound .512 is used on .005, not on a larger strip.

Here are the exact formulas used to change the metric. With \(H=\nabla_{g_b}^2(v_A-v_b)\) and \(\gamma_b=\log(w_A/w_b)\),
\[
 A_A+1=e^{-2\gamma_b}
 [A_b+1+H_{ss}-\gamma_b'(p_b+\Delta p)/w_b^2],
\]
\[
 M_A=e^{-2\gamma_b}
 [M_b+H_{s\theta}-\gamma_b'(a_b+\Delta a)/w_b^2],
\]
\[
 C_A+1=e^{-2\gamma_b}
 [C_b+1+H_{\theta\theta}+\gamma_b'(p_b+\Delta p)/w_b^2],
\]
\[
 W_A=2(v_b+\Delta v)-e^{-2\gamma_b}
       [(p_b+\Delta p)^2+(a_b+\Delta a)^2]/w_b^2,\qquad
 K_A=e^{-2\gamma_b}(K_b-\gamma_b''/w_b^2).                 \tag{8}
\]
All products and their cross terms are retained. Applying (8) to the continued jets and (7) gives
\[
 \Re W_A>.568890929465,\qquad
 -\Re C_A>.243208877001,\qquad
 |F_A|<.000879111403.                                     \tag{9}
\]
For the last inequality use \(F_b<2.20\,10^{-7}\) from the complete R501 Fourier envelope and expand the determinant and \(KW\) with all cross terms. There is no claim that the projected R590 zero makes \(F_A\) vanish.

The following strict containing constants are used subsequently:
\[
 |A_A|<8.153,\quad |M_A|<1.142,\quad |C_A|<7.526,\quad
 |W_A|<7.003,\quad \Re W_A>.5688,\quad-\Re C_A>.2431,
\]
\[
 |p_A/w_A|<1.512,\quad |a_A/w_A|<.513,\quad
 |K_A|<9.583,\quad |u_A|<1.002,\quad w_A<1.723,\quad
 \Re v_A>.5828,\quad |F_A|<.001.                          \tag{10}
\]
The short receipt retains the exact Q160 margins for every containing inequality.

## 3. Fixed-metric Gauss and coefficient remainder

For the new perturbation \(z\) at fixed \(g_A\), write
\[
 W=W_A+W_1+W_2,\quad
 W_1=2z-2(p_Az_\tau+a_Az_\theta)/w_A^2,\quad
 W_2=-(z_\tau^2+z_\theta^2)/w_A^2.
\]
By (3), (10), \(|W_1|\le6.05e\), \(|W_2|\le2e^2\). The exact changes of \(F\) are
\[
 L_F=C_AH_{ss}+A_AH_{\theta\theta}-2M_AH_{s\theta}-K_AW_1,
\]
\[
 R_F=H_{ss}H_{\theta\theta}-H_{s\theta}^2-K_AW_2,
 \qquad |L_F|\le75.94015e,\quad |R_F|\le21.166e^2.         \tag{11}
\]

Put \(G=lF/W^{3/2}\), \(L_0=.2431^{-1}.5688^{-3/2}\), and let
\(E_0,E_1,E_2\) be its anchor, linear and quadratic-remainder norms. The complete binomial majorant is
\[
 P(e)=
 (1-e/.2431)^{-1}
 [1-(6.05e+2e^2)/.5688]^{-3/2}.                           \tag{12}
\]
Its nonnegative coefficient series bounds all \(0\le\chi\le1\). It is legitimate for complex increments as well, using the half-plane branches. The normalized positive tails
\((P-1)/e\) and
\([P-1-(.2431^{-1}+3(6.05)/(2(.5688)))e]/e^2\)
are increasing on this radius, so evaluation at \(e=10^{-5}\) bounds the entire ball. In particular the directed calculation gives
\[
 L_0<9.589052,\quad E_0<.009589052,\quad
 E_1<728.386459e,\quad E_2<14821.588756e^2.                 \tag{13}
\]
The last estimate adds the quadratic, linear and constant pieces of \(F\) multiplied respectively by \(L_0P\), \(L_0(P-1)\), and the second tail in (12). Thus the actual nonzero \(F_A\) is included in every denominator remainder.

## 4. Complete output flow and loss of angular width

Use the working strip \(r=.003\), the input strip .005 and \(d=.00025\). Cauchy for \(1/C_A\) over the gap .002 and (2), (10) give
\[
 \|X_A\|_r<X_0e,\quad X_0<4.113533526,\qquad
 \|Y_A\|_r<Y_0e,\quad Y_0<518.313451255.                  \tag{14}
\]
The time-one flow is well defined on width \(r-3d=.00225\). Indeed the whole displacement is below \(d\); Cauchy gives local Lipschitz bounds on intermediate strips and repeated short-time Picard steps extend the solution to time one. The same construction gives the inverse flow and holomorphic dependence on scalar and metric parameter directions.

For \(x=X_0e/d,\ y=Y_0e\), the full second-order composition formula from R501, now with the new anchor coefficients, is
\[
 e^y\left[E_2+(x+y)E_1+
       \left(\frac32x^2+xy+\frac12y^2\right)E_0\right].    \tag{15}
\]
It retains the second derivative of the flow acting on \(G_A\), both first-order cross terms and the exponential multiplier remainder. For example
\[
 \partial_s^2(f\circ\Psi_s)
 =(X_AX_{A,\theta}f_\theta+X_A^2f_{\theta\theta})\circ\Psi_s,
\]
whose complete Cauchy price is \(3x^2\|f\|_r\). No radial analyticity of the frozen physical profile is used.

The unrounded coefficient in (15) is below 16439566.516780. This proves (4). Since
\(|l_A^{-1}|=|C_A|^\chi\le7.526\), the unrounded coefficient after fixed weak normalization is below 123724177.605284. The separately rounded constants in section 1 follow.

## 5. Joint metric directions on a larger complex parameter disk

Let \(R=6\,10^{-5}\), and continue the path
\[
 v_t=v_A+tz,\qquad w_t=w_Ae^{t\gamma}
\]
to \(|t|e_*\le R\). The exact formulas (8), now based at \(A\), apply with the new scalar and metric increments. In particular
\[
 C_t+1=e^{-2t\gamma}
 [C_A+1+tH_{\theta\theta}
       +t\gamma_\tau p_A/w_A^2+t^2\gamma_\tau z_\tau/w_A^2],
\]
with the corresponding negative connection terms for \(A_t,M_t\). The formulas for \(W_t,K_t\) keep the exponential and all quadratic products.

The same positive estimates give, on the entire parameter disk,
\[
 -\Re C_t>.241926076922,\quad
 \Re W_t>.568131027721,\quad
 |F_t|<.035379595595.                                     \tag{16}
\]
The full flow displacement is
\[
 X_0R<.000246812012<d.
\]
Thus all Gauss denominators, output multipliers and complex trajectories exist on the same output strip. The bulk part of (1), divided by \(w_A^2\), is bounded by
\[
 M_0=e^{2R}e^{Y_0R}
 \frac{.035379595595}{.241926076922\,
                          (.568131027721)^{3/2}},
\]
and the directed calculation with the unrounded inputs gives
\[
 M_0<.352334827698.                                      \tag{17}
\]
The ratio \(w_t^2/w_A^2\) is explicitly included in \(e^{2R}\).

Cauchy in the single complex parameter \(t\) bounds the sum after its constant and linear terms by
\[
 M_0\frac{(e_*/R)^2}{1-e_*/R}
 \le 2M_0e_*^2/R^2,\qquad e_*\le R/2.
\]
This is a joint Taylor estimate: it includes all scalar/metric cross derivatives. Its unrounded coefficient is below 195741570.943113; after division by fixed \(l_A\), below 1473151062.917868. The frozen auxiliary is exactly linear and contributes nothing to this error. This proves (5).

## 6. The same material weak norm

The actual material interval has length less than 11.971. For a unit test in the R590 material \(H^1\) norm, Cauchy--Schwarz gives
\[
 \left|\int w_A^2 h\,f\,
                  \frac{d\tau\,d\theta}{2\pi}\right|
 \le \left(\int w_A^4d\tau\right)^{1/2}\|f\|_\infty
 \le1.723^2\sqrt{11.971}\,\|f\|_\infty.
\]
The last factor is below 10.271544933. Apply this to
\(f=w_A^{-2}l_A^{-1}{\rm Rem}\). The two unrounded material-dual coefficients are below 1270838449.512520 and 15131537335.159579. This proves (6) in the same volume and test convention as the actual R590 residual, without identifying it with an endpoint Frobenius norm.

The output generators vanish on open collars of both original finite cuts, so this operation changes neither prescribed polar input traces nor the raw cap equations. A cap's nonlinear Dirichlet-to-conormal response is a separate row of the complete problem, not a missing term of the bulk norm estimate.

## 7. Reproduction and use in the remaining problem

The [new directed source](../notes/2026-12-08-e68bc6c3-R595-forty-seven-nonlinear-prices.mjs) validates seven published Git blobs, including the actual R590 jet reduction and its complete-field summary. The [short exact receipt](../notes/2026-12-08-e68bc6c3-R595-forty-seven-nonlinear-receipt.json) retains every complex anchor margin, flow gate, binomial remainder and final Q160 endpoint. The computation uses the already certified whole R590 field bounds and the exact output-flow identities. It neither repeats the field recovery nor reruns an old successful proof.

For later use, a real perturbation with \(e_*\le8\,10^{-6}\) satisfies the scalar, gradient and metric conditions of the current frozen-profile closed-root lemma; (8) also gives \(|C-C_A|<.000157\), within its .0009 allowance. That lemma still requires the stated true cap fillings, regular closedness, the additional weighted cut-trace budget, and \(|\kappa|\le9.8\,10^{-5}\). Once these hypotheses hold at a complete zero, its already proved KW pairing exceeds 2.103 and eliminates \(\kappa\).

The existing \(1.800\,10^{-11}\) residual is a weak norm. This result does not infer that its correction lies in (3) from that weak number alone. The complete finite/infinite inverse, source regularity and strong recovery, actual polar nonlinear remainders and the fixed-metric family remain to be connected. Equations (4)--(6) provide the missing same-point nonlinear estimates for that connection.

## 8. Exact anisotropic estimates on the two positive end collars

On every open end collar where \(\chi=0\), the generators (2) vanish, \(\Psi_A\) is the identity and \(l=l_A=1\). The complete nonlinear bulk row there is exactly
\[
 {\cal T}_A=-w^2F/W^{3/2}+\kappa b_b.                     \tag{18}
\]
Consequently only real \(C^2\) jets are needed on these collars. The angular analytic norm and the small flow radius used in sections 1–5 need only be imposed where \(\chi\ne0\).

Here is a componentwise majorant which can be applied to a thin end lift without replacing all its Hessian entries by its largest entry. At a fixed material point let
\[
 (z,p,q,h_{11},h_{12},h_{22})
\]
be nonnegative upper bounds for
\[
 (|v-v_A|,\ |(v-v_A)_\tau|/w_A,\ |(v-v_A)_\theta|/w_A,\
 |(\nabla^2_{g_A}(v-v_A))_{ss,s\theta,\theta\theta}|).
\]
Let \((g,g_1,g_2)\) bound
\((|\gamma|,|\gamma_\tau|/w_A,|\gamma_{\tau\tau}|/w_A^2)\).
Use the strict containing constants
\[
 a=8.153,\ m=1.142,\ c=7.526,\ W_0=7.003,\ d=.5688,\quad
 P=1.512,\ Q=.513,\ K_0=9.583,\ F_0=.001
\]
from (10). Set \(E=e^{2g}, E_m=E-1, E_r=E-1-2g\). Define the linear prices
\[
\begin{aligned}
 L_a&=h_{11}+g_1P+2g(a+1),&
 L_m&=h_{12}+g_1Q+2gm,\\
 L_c&=h_{22}+g_1P+2g(c+1),&
 L_W&=2z+2(Pp+Qq)+2g(P^2+Q^2),\\
 L_K&=g_2+2gK_0 .
\end{aligned}                                             \tag{19}
\]
The corresponding prices after subtracting the constant and linear parts are
\[
\begin{aligned}
 R_a&=E_r(a+1)+E_m(h_{11}+g_1P)+Eg_1p,\\
 R_m&=E_rm+E_m(h_{12}+g_1Q)+Eg_1q,\\
 R_c&=E_r(c+1)+E_m(h_{22}+g_1P)+Eg_1p,\\
 R_W&=E_r(P^2+Q^2)+2E_m(Pp+Qq)+E(p^2+q^2),\\
 R_K&=E_rK_0+E_mg_2 .
\end{aligned}                                             \tag{20}
\]
These follow by inserting the exact metric formulas (8) and separating every exponential into its constant, linear and remaining positive majorants. In particular the connection products \(g_1p,g_1q\), the metric–Hessian products and all scalar–gradient squares are retained.

For \(F=AC-M^2-KW\), put
\[
 f_1=cL_a+aL_c+2mL_m+W_0L_K+K_0L_W,
\]
\[
\begin{aligned}
 f_2={}&cR_a+aR_c+2mR_m+W_0R_K+K_0R_W\\
 &+(L_a+R_a)(L_c+R_c)+(L_m+R_m)^2
 +(L_K+R_K)(L_W+R_W).
\end{aligned}                                             \tag{21}
\]
Thus \(f_1,f_2\) bound respectively the first variation and the full remaining variation of \(F\). Write
\[
 \beta_1=L_W/d,\quad \beta_2=R_W/d,\quad
 {\cal P}=e^{2g}(1-\beta_1-\beta_2)^{-3/2}.
\]
Whenever \(\beta_1+\beta_2<1\), the Taylor remainder of (18), divided by \(w_A^2\), is bounded by
\[
 {\cal R}_{\rm end}
 =d^{-3/2}\left[
 f_2{\cal P}+f_1({\cal P}-1)
 +F_0\bigl({\cal P}-1-2g-\tfrac32\beta_1\bigr)\right].    \tag{22}
\]
The factor \(e^{2g}\) includes the actual \(w^2/w_A^2\). The last term includes the nonzero anchor residual. All series used in (19)–(22) have nonnegative coefficients after the indicated linear terms are removed, so (22) majorizes the complete joint scalar/metric remainder. The frozen auxiliary remains affine.

At fixed metric, (21) contains the actual bound
\(h_{11}h_{22}+h_{12}^2\) for the determinant remainder. A large normal Hessian on a thin lift therefore does not incur an artificial \(h_{11}^2\) cost.

For the uniform box in which the six scalar jets are at most \(e\), (22) gives, for every \(e\le10^{-3}\),
\[
 {\cal R}_{\rm end}<3000e^2
 \quad\text{at fixed metric},\qquad
 {\cal R}_{\rm end}<46300e^2
 \quad\text{if also }g,g_1,g_2\le e.                      \tag{23}
\]
The directed coefficients at \(e=10^{-3}\) are below
2913.987215707049 and 46257.82160918777. Their positive-series quotients by \(e^2\) are increasing, which proves the whole-radius assertion. The corresponding \(W\)-reserve ratios exceed .989360056258 and .980372995541.

For a nonuniform application, split the real material interval into
\(I_{\rm flow}=\{\chi\ne0\}\) and \(I_{\rm end}=\{\chi=0\}\).
Let \(B(\tau)\) bound the normalized remainder
\(w_A^{-2}l_A^{-1}{\rm Rem}\) on the first set by the flow estimates, and evaluate (22) from the actual separate jet bounds on the second. The same material weak norm as (6) then obeys
\[
 \|{\rm Rem}_{\rm bulk}\|_{(H^1)^*}
 \le
 \left[
 \int_{I_{\rm flow}}w_A^4 B(\tau)^2\,d\tau+
 \int_{I_{\rm end}}w_A^4{\cal R}_{\rm end}(\tau)^2\,d\tau
 \right]^{1/2}.                                         \tag{24}
\]
A finite closed-cell overcover may replace each integral by its cell length times the corresponding squared suprema. Equation (24) merely splits the same integral; it differentiates no indicator, changes no operator and introduces no artificial boundary row. It allows the real end-collar jets to have a different radius from the angularly analytic central jets.

The [directed endpoint source](../notes/2026-12-08-e68bc6c3-R595-positive-end-nonlinear-majorant.mjs) implements (19)–(22) for six separate scalar bounds and three metric bounds. Its [short exact receipt](../notes/2026-12-08-e68bc6c3-R595-positive-end-nonlinear-receipt.json) records the strict uniform constants in (23). The original nonlinear polar response is still a separate boundary row: (22) and (24) do not assert a complete nonlinear inverse or an exact closed embedding.
