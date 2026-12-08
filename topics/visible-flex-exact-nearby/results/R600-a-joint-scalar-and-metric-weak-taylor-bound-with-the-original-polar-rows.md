# R600. A joint scalar and metric weak Taylor bound with the original polar rows

Let \(A=(v_A,g_A)\) be the R596 Cauchy-matched state, with the actual coefficient and cap inputs in its common-anchor note. Use the raw output
\[
 {\cal R}(v,g,\kappa)=-w^2F/W^{3/2}+\kappa b_b
\]
and the two original complete raw polar primitives. The auxiliary \(b_b\) remains fixed. Consider a real path
\[
 v_t=v_A+th,\qquad g_t=e^{2t\gamma}g_A,\qquad 0\le t\le1,
\tag{1}
\]
where \(\gamma\) is radial, vanishes on the southern metric germ, and is constant on the northern germ. In particular \(\gamma_\tau=0\) on collars of both outer cuts. These are the end conditions of the original metric controls.

Let \(e_*\le .001\) bound the eight scalar jets of R599 in the base metric and
\[
 |\gamma|,\qquad |\gamma_\tau|/w_A,\qquad
 |\gamma_{\tau\tau}|/w_A^2 .
\]
Independently let \(\epsilon_{\rm cap}\le .0002\) bound both complete joint trace norms of R597, including the scalar means, free annular slopes and the northern constant scale. Write, in actual material measure \(d\tau\,d\theta/(2\pi)\),
\[
 E_0=\|h\|_2,\quad E_1=\|\nabla_{\rm mat}h\|_2,\qquad
 G_0=\|\gamma\|_2,\quad G_1=\|\gamma_\tau\|_2 .
\]
The complete field weak functional, including both raw polar rows acting on the free cut traces, obeys
\[
\boxed{
 \begin{split}
 \|Q_{\rm complete}(h,\gamma)\|_{(H^1_{\rm mat})^*}
 \le{}& e_*\left[(367E_1+6.72G_1)^2
      +(12930E_0+831G_1+45466G_0)^2\right]^{1/2}\\
 &+.228e_*^2+.031\,\epsilon_{\rm cap}^2 .
 \end{split}}
\tag{2}
\]
This is the remainder after the true full first differential of the raw map in (1). It includes all scalar/metric mixed terms. The frozen auxiliary has no second or mixed derivative. Affine material gauges have no remainder. A nonlinear phase equation, and the difference between the raw derivative and a type-fixed derivative, remain separate rows or errors.

The more precise formulas below use each jet separately and permit local energy integration. The second metric derivative is still present in the strong coefficient budget; the weak factor in (2) uses only \(G_0,G_1\). The statement does not infer those strong bounds from a weak inverse.

## 1. An exact metric column with a first-order weak form

Use \(p=v_\tau\), \(a=v_\theta\), \(G=|\nabla_gv|^2=2v-W\), and
\[
 B=\operatorname{Hess}_gv-g=
 \begin{pmatrix}X&M\\M&C\end{pmatrix},\qquad J=W^{-3/2}.
\]
For a radial logarithmic metric tangent \(\gamma\), at fixed \(v\),
\[
\begin{array}{lll}
 \dot X=-2\gamma(X+1)-\gamma_\tau p/w^2,&
 \dot M=-2\gamma M-\gamma_\tau a/w^2,&
 \dot C=-2\gamma(C+1)+\gamma_\tau p/w^2,\\
 \dot W=2\gamma G,&
 \dot K=-2\gamma K-\gamma_{\tau\tau}/w^2.&
\end{array}
\]
Substitute into \(F=XC-M^2-KW\). The coefficient of \(\gamma\) is exactly
\(-4F-4Kv-2(X+C)\). Consequently
\[
 D_g{\cal R}[\gamma]
 =M_0\gamma+M_1\gamma_\tau-\beta\gamma_{\tau\tau},
\tag{3}
\]
where
\[
 \beta=W^{-1/2},\qquad
 M_0=w^2J\,[2F+4Kv+2(X+C)+3FG/W],
\quad M_1=-J[(X-C)p+2Ma].
\tag{4}
\]
There is no metric derivative of \(b_b\).

The scalar identity \(\nabla_gW=-2B\nabla_gv\) gives
\(W_\tau=-2(Xp+Ma)\). Thus
\[
 M_1+\beta_\tau=J(Cp-Ma)=:T_0.
\tag{5}
\]
Integrating only the \(\gamma_{\tau\tau}\) term in (3) gives, including the true boundary term,
\[
 \langle D_g{\cal R}[\gamma],\phi\rangle
 =\int_\Omega [\beta\gamma_\tau\phi_\tau+
                  T_0\gamma_\tau\phi+M_0\gamma\phi]\,d\mu_{\rm mat}
       -[\beta\gamma_\tau\phi]_S^N .
\tag{6}
\]
This identity includes the complete angular dependence of its coefficients; it does not project either the test or the field.

For the scalar column put
\[
 P=J\operatorname{cof}B,\qquad
 U=w^2(2KJ+3F W^{-5/2}).
\]
R599 proves \(D_v{\cal R}[h]=-\operatorname{div}_{\rm mat}(P\nabla h)+Uh\).
Along (1), let \(A_P,A_\beta,A_U,A_T,A_M\) be nonnegative bounds for
\(\|\dot P_t\|_{\rm op},|\dot\beta_t|,|\dot U_t|,|\dot T_{0,t}|,|\dot M_{0,t}|\).
The joint Taylor remainder has gradient-test coefficient
\[
 \int_0^1[(P_t-P_0)\nabla h+(\beta_t-\beta_0)\gamma_\tau e_\tau]\,dt
\]
and value-test coefficient
\[
 \int_0^1[(U_t-U_0)h+(T_{0,t}-T_{0,0})\gamma_\tau
                       +(M_{0,t}-M_{0,0})\gamma]\,dt .
\]
Their total volume norm is bounded by
\[
 \frac12\left[(A_PE_1+A_\beta G_1)^2+
             (A_UE_0+A_TG_1+A_MG_0)^2\right]^{1/2}.
\tag{7}
\]
With variable certified bounds one instead takes the \(L^2\) norm of the corresponding two pointwise expressions. No artificial cell indicator is differentiated. The boundary term is minus the outward normal component of the displayed gradient-test coefficient, acting on the two free traces.

## 2. Explicit majorants for the entire path

Use the fixed coefficient constants
\[
 X_*=8.153,\ M_*=1.142,\ C_*=7.526,\ P_*=1.512,\ Q_*=.513,\quad
 K_*=9.583,\ F_*=.001,\ d=.5688,\ v_*=2.218,\ w_*=1.723 .
\tag{8}
\]
The first nine are the R595 envelope included at R596; \(v_A<2.218\) follows from its actual radius \(r<2.106\). Let
\((z,p,q,h_{11},h_{12},h_{22})\) be the six nonnegative scalar jet bounds of R599, and let \((g,g_1,g_2)\) bound the three logarithmic metric jets above. In this section \(p,q\) denote increment bounds, not the physical derivatives in (3)–(6).

Set \(E=e^{2g}\), \(P_b=P_*+p\), \(Q_b=Q_*+q\), and \(B_g=P_b^2+Q_b^2\). Bounds for the actual Hessian entries along the path are
\[
\begin{split}
 X_m&=X_*+(E-1)(X_*+1)+E[h_{11}+g_1P_b],\\
 M_m&=M_*+(E-1)M_*+E[h_{12}+g_1Q_b],\\
 C_m&=C_*+(E-1)(C_*+1)+E[h_{22}+g_1P_b].
\end{split}
\]
Bounds for their path derivatives are
\[
\begin{split}
 X_d&=E[h_{11}+g_1(P_*+2p)+2g(X_*+1+h_{11}+g_1P_b)],\\
 M_d&=E[h_{12}+g_1(Q_*+2q)+2g(M_*+h_{12}+g_1Q_b)],\\
 C_d&=E[h_{22}+g_1(P_*+2p)+2g(C_*+1+h_{22}+g_1P_b)] .
\end{split}
\tag{9}
\]
These follow from the exact conformal frame and connection formulas. For example,
\[
 X_t+1=e^{-2t\gamma}
 [X_A+1+t(\operatorname{Hess}_{g_A}h)_{ss}
       -t\gamma_\tau(v_A)_\tau/w_A^2
       -t^2\gamma_\tau h_\tau/w_A^2],
\]
and the circular entry has the plus sign on its two connection terms.

Next define
\[
\begin{gathered}
 G_m=EB_g,\quad G_d=2E[gB_g+P_bp+Q_bq],\\
 \Delta_W=2z+(E-1)(P_*^2+Q_*^2)
             +E[2P_*p+2Q_*q+p^2+q^2],\\
 d_*=d-\Delta_W>0,\quad W_d=2z+G_d,\quad
 v_m=v_*+z,\quad W_m=2v_m,\\
 K_m=E(K_*+g_2),\quad K_d=E[g_2+2g(K_*+g_2)],\\
 F_d=X_dC_m+X_mC_d+2M_dM_m+K_dW_m+K_mW_d,\quad
 F_m=F_*+F_d .
\end{gathered}
\tag{10}
\]
Then \(W_t\ge d_*\), \(G_t\le G_m\), \(|\dot G_t|\le G_d\), \(|\dot F_t|\le F_d\), and \(|F_t|\le F_m\) for the whole real path. The upper bound \(W_t\le2v_t\le W_m\) uses the real positive metric. No field equation or curvature sign is used here.

For compact notation set \(J_*=d_*^{-3/2}\),
\(J_d=\frac32d_*^{-5/2}W_d\), and
\[
 B_m=\max(X_m+M_m,C_m+M_m),\qquad
 B_d=\max(X_d+M_d,C_d+M_d).
\]
One can take
\[
 A_P=J_*B_d+J_dB_m,\qquad A_\beta=\tfrac12J_*W_d,
\tag{11}
\]
\[
\begin{split}
 A_U=w_*^2E\big[
 &2g(2K_mJ_*+3F_md_*^{-5/2})
 +2K_dJ_*+3K_md_*^{-5/2}W_d\\
 &+3F_dd_*^{-5/2}+\tfrac{15}{2}F_md_*^{-7/2}W_d
 \big],
\end{split}
\tag{12}
\]
\[
 A_T=w_*\{J_*[C_dP_b+C_mp+M_dQ_b+M_mq]
                     +J_d[C_mP_b+M_mQ_b]\}.
\tag{13}
\]
Indeed the material derivatives \(v_{t,\tau},v_{t,\theta}\) are bounded by
\(w_AP_b,w_AQ_b\), and their path derivatives by \(w_Ap,w_Aq\).
The \(w_A\) in (13) is the base metric radius; the changing frame was already included in \(C_t,M_t\).

Finally let
\[
\begin{split}
 L_m={}&2F_m+4K_mv_m+2(X_m+C_m)+3F_mG_m/d_*,\\
 L_d={}&2F_d+4(K_dv_m+K_mz)+2(X_d+C_d)\\
       &+3[F_dG_m/d_*+F_mG_d/d_*+F_mG_mW_d/d_*^2].
\end{split}
\]
Then
\[
 A_M=w_*^2E[J_*L_d+(2gJ_*+J_d)L_m].
\tag{14}
\]
Differentiating \(P,\beta,U,T_0,M_0\) in (4)–(6) proves (11)–(14). All expressions have nonnegative majorant terms, with the sole reserve requirement \(d_*>0\). These equations give explicit, separately variable prices for the complete scalar/metric mixed derivative.

## 3. Uniform endpoint calculation and monotonicity

Substitute .001 for all nine independent jet bounds. The directed 160-bit arithmetic gives \(d_*>.5576361598638103\) and the following full-path derivative constants. The second column is already divided by \(2e_*\), because integration of \(t\) in the Taylor remainder costs \(1/2\).

| coefficient | directed upper bound after division by \(2e_*\) | bound in (2) |
|---|---:|---:|
| \(A_P\) | 366.13257894117726 | 367 |
| \(A_\beta\) | 6.7114952098731235 | 6.72 |
| \(A_U\) | 12929.307018092766 | 12930 |
| \(A_T\) | 830.2977722593909 | 831 |
| \(A_M\) | 45465.823770726936 | 45466 |

Every numerator is a positive majorant power series in the scalar and metric bounds; \(d_*\) decreases as any of them increases. For the uniform ray, after dividing a first variation by \(e_*\), all remaining coefficients are nonnegative. The displayed prices therefore apply for every \(0<e_*\le.001\), with the zero case by continuity. They prove the volume term of (2) through (7). This check is a new joint weak-norm calculation, not a repetition of the R595 pointwise observer.

For actual corrections one should use (9)–(14) with their separate values. For example, a bound on a second radial derivative is not inserted as a bound on \(\gamma\), \(h\), or the actual \(L^2\) norm of either. Formula (7), or its cellwise version, then preserves that separation.

## 4. Both free outer cuts and the genuine polar scale

The complete boundary coefficient is
\[
 -\nu_e\cdot\int_0^1[
 (P_t-P_0)\nabla h+(\beta_t-\beta_0)\gamma_\tau e_\tau]\,dt .
\tag{15}
\]
For the specified metric germs \(\gamma_\tau=0\) on both cut collars, so the second summand vanishes exactly. For a more general radial metric variation it would have to be retained; it is not included in the numerical cut price in (2).

The eight scalar jets imply
\(\|\nabla h|_e\|_{L^2(S^1)}\le\sqrt2 w_{A,e}^2e_*\).
With \(w_{A,S}<.01831565\), \(w_{A,N}<.009733305\), and the full two-cut trace constant \(\sqrt{\coth(T/2)}<1.26\), the two physical boundary terms together cost at most
\[
 1.26\sqrt2(366.132578942)
 \sqrt{(.01831565)^4+(.009733305)^4}\,e_*^2
 <.227421219e_*^2<.228e_*^2.
\tag{16}
\]
The calculation uses the base cut radii because the derivatives of \(h\) in (15) are material derivatives; all changing-metric factors are already in \(A_P\). No normal trace of an arbitrary H1 function was invoked: the correction's cut derivatives are specified strong inputs, while the test uses only the bounded free value trace.

The R597 joint nonlinear primitive estimate includes the exact northern homothety
\({\cal P}_{we^\gamma}(V)=e^{2\gamma}{\cal P}_w(e^{-2\gamma}V)\), the complete implicit mean, every nonconstant angular mode, and the free annular slope. With its stated \(\epsilon_{\rm cap}\) the two polar Taylor remainders have combined material weak norm below
\(.031\epsilon_{\rm cap}^2\). Add this to (7) and (16) to prove (2).
The raw bulk boundary terms and the raw polar remainders are charged separately. No off-equation cancellation is assumed.

The same proof works for the C2 annulus by approximation and the distributional identities of R599. At the matched anchor the complete R484 caps are the actual ones. A nonzero polar remainder is allowed after the tentative step and is measured in the full weak functional; no assertion that the tentative step is already Cauchy-matched or a closed immersion is made.

## 5. Scope of the complete estimate

The estimate uses one fixed material domain, the actual R596 field and its regular cap charts. It is a joint Taylor bound, not an existence theorem. The final problem still requires the inverse of the entire finite/high operator, a true response in the strong norms consumed here, and the true phase equation with its control direction. R598 applies to Cauchy-matched fields in its own C1 and curvature tube; this theorem's larger purely analytic radius alone does not imply membership in that geometric tube. The original complete gripped-cap perturbation must likewise be connected to an actual nonlinear root.

[Fixed-metric weak estimate with all cut fluxes](R599-an-anisotropic-material-weak-taylor-estimate-for-the-raw-gauss-equation.md) · [R596 actual common-anchor inputs](../notes/2026-12-08-e68bc6c3-R596-common-anchor-inclusions.md) · [R597 complete polar second derivatives](R597-complete-nonlinear-polar-rows-at-the-cauchy-matched-root.md) · [New directed joint source](../notes/2026-12-08-e68bc6c3-R600-joint-material-weak-remainder.mjs) · [Exact endpoint receipt](../notes/2026-12-08-e68bc6c3-R600-joint-material-weak-remainder-receipt.json).
