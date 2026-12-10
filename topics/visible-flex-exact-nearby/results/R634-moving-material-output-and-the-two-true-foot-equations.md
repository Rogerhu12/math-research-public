# A moving material Newton equation with two fixed-frequency foot equations

Use physical material time and angle on the R607 sphere. The two genuine Dirichlet disks, their two conormals, the original finite constraints, and the two exterior receiving collars are retained. The construction gives an iteration criterion for the entire forced boundary problem. It supplies explicit material Taylor and transport bounds throughout a strong neighborhood and the complete inverse for the angular labels once the scalar and control step is given. A moving inverse for the field and its physical boundary rows remains an input.

## A single equation throughout the iteration

Put \(N=w^2W^{-3/2}F,\ l=(-C)^{-\chi},\ l_A=(-C_A)^{-\chi}\), where \(\chi\) is the R594 output cutoff. Set \(l=l_A=1\) off its support. On the annulus take
\[
 {\cal G}(v,g,\kappa)=- (l/l_A)N+\kappa b_b-f .
\]
Here \(b_b\) is the complete frozen R607 column and \(f\) is supported in the unchanged receiving collars. The frozen factor is essential. At a zero before grip insertion the equivalent physical equation has multiplier profile \((l_A/l)b_b\) and the same \(f\). At \(\kappa=0\) this is the physical forced row because \(l=l_A=1\) on the support of \(f\). For the regular closed solution after insertion, the physical curvature profile is the original \(Z\) multiplied by \((l_A/l) w_b^2(\sqrt{W_b}/v_b^2)/[w^2(\sqrt W/v^2)]\). It is the no-angular-transport case of the R517 multiplier-removal argument. The quantitative removal for this profile in the specified tube is given below. The cap hypotheses and the actual registration are retained. [Frozen augmentation](R517-one-frozen-auxiliary-profile-gives-the-exact-annular-operator-at-the-physical-phase-root.md)

At the current iterate let \(h\) be its full scalar change, including any held scalar. Define
\[
 X_h=-\chi h_\theta/(w^2 C),\qquad
 Y_h=\chi u h_\tau/(w^2 C)+\chi(1-\chi) C_\theta h_\theta/(w^2 C^2),\qquad
 {\cal L}_h r=X_h\partial_\theta r+(Y_h+X_h\partial_\theta\log l_A)r .
\]
Use the following annular linear row for the complete step \(p\):
\[
 {\cal B}[p]=D{\cal G}[p]+{\cal L}_h{\cal G}. \tag{1}
\]
Include the true derivatives of both caps, all their matching rows and both gauges. On the scalar part of the first term of \({\cal G}\), (1) gives exactly \(-w^2(l/l_A)\widetilde L_v h\), with \(\widetilde L_v\) the real self-adjoint Jacobi flux operator before multiplication by this positive factor. Indeed differentiating \(lN/w^2\) produces the excess \((\phi_\theta h_\theta-u\phi h_\tau)/w^2\) after division by \(l\), where \(\phi=\chi W^{-3/2}F/C\). The \(X_h\) and \(Y_h\) terms cancel these two terms exactly, including \(C_\theta\). This is the R501 identity applied with its center reset at the *current* state. Its principal matrix after removing \(W^{-3/2}\) is \(\bigl(\begin{smallmatrix}C&-M\\-M&A-\chi F/C\end{smallmatrix}\bigr)\). On the entire negative band and both turning collars its determinant is \(K W\). No approximate angular projection of \(F(v)\) enters this identity.

The additional scalar row at nonzero \(\kappa\) is precisely \(\kappa{\cal L}_h b_b\), and the multiplier column remains \(b_b\). It is a first-order scalar term even when the present multiplier is much larger than the residual. The receiving force has \({\cal L}_h f=0\). On a pure metric change use
\[
 -\frac{w^2l}{l_A}\left[D_g(W^{-3/2}F)+
       (2\dot\gamma-\chi\,\dot C_g/C)W^{-3/2}F\right],
 \qquad \dot C_g=-2\dot\gamma(C+1)+\dot\gamma'v_\tau/w^2 .
\]
The time cutoff is fixed. The changes of the true roots and of the two disks are still part of their corresponding rows. At R607, \(\kappa=0,\ l=l_A\), so (1) agrees with the complete original typed material derivative, including the two physical metric contributions and the signed divergence. Away from R607 it is a residual-dependent modification of the derivative of one fixed map. If \({\cal B}[p]=-{\cal G}\), the uncancelled first-order term in the next residual is exactly \(-{\cal L}_h{\cal G}\). [Every-state principal symbol](R499-a-nonlinear-normalization-with-the-exact-type-fixed-principal-symbol.md) · [Signed drift cancellation](R501-an-exact-self-adjoint-newton-row-by-an-angular-change-of-the-residual.md) · [Fixed-anchor bounded output](../notes/2026-12-10-e68bc6c3-R633-a-bounded-output-with-the-exact-physical-derivative.md)

## Same-width material quadratic bound and one loss on the previous residual

Use the original eight scalar frame coordinates about R607 and its three metric coordinates. Bound each by .001 in either the physical strip supremum or the Fourier Wiener norm at any width \(s\le .00114\). Use unit coordinates for the two independent joint directions. On the cutoff support write \(r=.001,\ E=(1-2r)^{-1},\ c=.242,\ P_A=(v_A)_\tau/w_A\). For the increment coordinates \(B=H_{22,A}(v-v_A),\ p=(v-v_A)_\tau/w_A,\ t=\gamma'/w_A\) the exact identity is
\[
 C=e^{-2\gamma}[C_A+1+B+t(P_A+p)]-1.
\]
On the original .005 complex strip the absolute Taylor coefficient majorants, including their weights \(r\), therefore satisfy
\[
 \begin{split}
 d&=2rE(13.252)+E[r+r(1.530+r)],\\
 D&=13.252+r+r(1.530+r),\quad D_1=1+1.530+2r,\\
 d_1&=E(2D+D_1),\qquad d_2=E(4D+4D_1+2).
 \end{split}
\]
These bound \(\Delta C,\ DC,\ D^2C\). We have \(q=d/c<.121\). The value and two derivative majorants of \(a=(1+\Delta C/C_A)^{-\chi}\) are
\[
 a_0=(1-q)^{-1},\quad a_1=(d_1/c)(1-q)^{-2},\quad
 a_2=(d_2/c)(1-q)^{-2}+2(d_1/c)^2(1-q)^{-3}.
\]
Off the cutoff use \(a=1\). The R608/R633 raw-density certificate gives joint Wiener bounds \(n_1=6184+54858,\ n_2=197420+2(1006524)+2007295,\ n_0=14(.79)+rn_1\). These are the outward upper bounds for fourteen times the corresponding absolute contour majorants. In the supremum proof use \(n_i/14\). In the Wiener proof convert each complete Taylor coefficient of \(a\) once using the same two-contour Parseval argument, keeping the identity in \(a_0\) exact. The product rule for \(aN\) yields
\[
 \begin{array}{c|c}
 \text{space} & \|D^2{\cal G}[p_1,p_2]\|,\quad\|p_i\|\le1\\ \hline
 \text{physical angular strip supremum} &1\,918\,000\\
 A_s &321\,100\,000 .
 \end{array}                                                     \tag{2}
\]
The frozen multiplier and receiving force add no second derivative. These are material volume bounds. The receiving strips for the caps, the five physical controls and observations, and the variation of the true characteristic maps keep their own estimates. In particular the measured bound .000999826 at width .000021 for the specified eight slots places that field inside the *supremum* tube. Its remaining certified supremum radius about that specified field is .000000174. The same calculation does not put it in the .001 Wiener ball. [Raw coefficient majorants](../notes/2026-12-10-e68bc6c3-R633-the-complete-Gauss-density-at-fixed-angular-width.md) · [Specified physical strip](../notes/2026-12-10-e68bc6c3-R633-eight-physical-jets-on-every-material-element.md)

For \(s'>0,\ \delta=s-s'>0\), the actual transport coefficient on the transition regions can be written
\[
 Y_h+X_h\partial_\theta\log l_A=
 \frac{\chi}{w^2C}\left[u h_\tau+
 h_\theta\,\partial_\theta\big((1-\chi)\log(-C)+\chi\log(-C_A)\big)\right].
\]
On the varying support \(|\log(-C)|,|\log(-C_A)|<3\) on the supremum strip because \(\Re(-C)>.242-d,\ |C|<12.252+d\). On the Wiener strip the mixed logarithm costs at most \(14(3+q/(1-q))<44\). This follows from the original log branch and the series for \(\log(1+\Delta C/C_A)\). The cutoff is real and radial. Use \(|u|<5+1.726r\) and \(E/(c-d)\) for the frame multiplier, or fourteen times this last bound in the Wiener proof. Cauchy on the previous state and its previous residual gives
\[
 \|{\cal L}_h{\cal G}\|_{s'}\le
 \begin{cases}
 (24+19/\delta)\|h\|_{s'}\|{\cal G}\|_s&\text{supremum},\\
 (331+3000/\delta)\|h\|_{s'}\|{\cal G}\|_s& A_s .
 \end{cases}                                                     \tag{3}
\]
Thus \(C_\theta\), which is an actual third angular derivative of the previous scalar, has been accounted for on a narrower strip. It is not an additional trial coordinate. The bounds extend to the real slice.

At the final closed root after sewing, the original profile proof defines \(E_{\rm KW}={\cal K}-1-\kappa e^j Z\). Here it equals \(\kappa e^j Z(l_A/l-1)\) on the annulus and zero on the caps. For \(C_A,C<0\), the real ratio \((C/C_A)^\chi\) lies between 1 and \(C/C_A\), so its change is at most \(|\Delta C|/.388\) where \(\chi\ne0\). On the whole real .001 tube \(d<.029094\); if \(|\kappa|\le .000006\) this gives \(\|E_{\rm KW}\|_\infty<9.18\,10^{-7}\). Alternatively, start from the specified physical field, with actual \(|C-C_A|<.000311661\), and allow the additional eight plus three coordinate changes of .000000174 within the original tube. The previous \(d_1<29.1\) gives \(|C-C_A|<.000316725\). For the entire original range \(|\kappa|\le.000098\), \(\|E_{\rm KW}\|_\infty<1.64\,10^{-7}\). In both cases use \(e^j|Z|\le2/.981\). Thus the original closed-sphere estimate applies under its two cap conditions with area \(<2.004\). Its inequality \(2.10|\kappa|\le2.00153\int|E_{\rm KW}|d\mu\) has right side below \(.615|\kappa|\) or \(.0067|\kappa|\), respectively, and forces \(\kappa=0\). This is applied after the two genuine donors are attached, not to an annular trial with uncancelled receiving forcing. [Closed C² axial pairing](../notes/2026-12-10-e68bc6c3-R633-frozen-column-removal-on-the-closed-C2-sphere.md)

## Two feet and one physical phase equation

Work in material end angles of period \(2\pi\). Let \(f_\pm(v,g)\) be the two complete south-to-north feet, including moving ends, and let \(k_e\) be inverse label lifts, \(a_*=\pi\alpha_{1693}\). Introduce the two errors
\[
 E_\pm(x)=f_\pm(k_S(x))-k_N(x\pm a_*).
\]
At zero these give the physical rotation and both true labels up to a common angular origin. Put \(\delta k_e=k'_e\zeta_e\). Direct differentiation gives
\[
 \delta E_\pm=D_{v,g} f_\pm[p]\circ k_S+
             (k'_N)_\pm(\zeta_S-\zeta_{N,\pm})+E'_\pm\zeta_S .
\]
In the Newton equations keep the first two terms and retain \(E'_\pm\zeta_S\) in the next residual. Its cost is at most \(\|E_\pm\|_s\|\zeta_S\|_{s'}/\delta\) in the end angle. For the actual directional feet put \(t_\pm=(E_\pm+D_{v,g} f_\pm[p]\circ k_S)/(k'_N)_\pm\). The *only* missing scalar in the zero-mean label solve is
\[
 \langle t_+-t_-\rangle=0.                                    \tag{4}
\]
At an exact conjugacy the mean of the directional part (using \(dx/(2\pi)\)) is \(2\pi\) times the original derivative in cycles for \(f_+f_-^{-1}\). Indeed its variation at \(k_N(x-a_*)\), divided by \(k'_N(x+a_*)\), is the difference of the two directional parts of \(t_\pm(x)\). Thus (4) retains the actual pulse and meridional row. No rotation-number derivative at neighboring rational maps is needed.

With (4), solve \(\zeta_N(y+2a_*)-\zeta_N(y)=(t_+-t_-)(y+a_*)\) at zero mean. Then recover \(\zeta_S=\zeta_{N,+}-t_+\). A common rigid shift of the source labels fixes their origin, and reflection symmetry is preserved by the unique normalized solution. For \(\alpha_{1693}=(-1114+3\sqrt3)/1693\) the original homogeneous arithmetic theorem gives \(|e^{2\pi i j\alpha}-1|>.3846014141606/|j|\) for all \(j\ne0\). In the label Fourier norm the scalar zero-mean inverse costs \(2.601/\delta\). In strip supremum use coefficient Cauchy and \(2\sum_{j\ge1}je^{-j\delta}\le2/\delta^2\), giving \(5.201/\delta^2\). These are the rotation-label inverse costs, separate from the subprincipal chord and the coupled height-pressure inverse. [Actual R607 labels](R609-analytic-characteristic-labels-at-the-explicit-physical-rotation-lock.md) · [Original homogeneous arithmetic](../notes/2026-12-06-e68bc6c3-amplitude-A1693-constant-proof.md)

For an angular trace \(g\), replacing the true outgoing readout \(g(k_N^{-1}f_\pm k_S)\) by \(g(x\pm a_*)\) also has an error proportional to \(E_\pm\). Precisely, require the segment between the two arguments of \(k_N^{-1}\) to lie in its certified domain, and the resulting label segment to lie inside the strip of \(g\) with a margin \(\rho\). Its supremum cost is at most \(\|(k_N^{-1})'\|\|E_\pm\|\|g\|/\rho\). When \(g\) is a step trace this is a quadratic error. The full amplitudes, changes of pressure, both endpoint shifts and all off-diagonal body terms must be retained by the field solver. This estimate by itself says nothing about an unweighted real \(L^2\) trace under a small translation.

## A test for the entire iteration

For example choose output widths \(s_{n+1}=s_n/64,\ s_0=.000021\). Fix norms for the *complete* forced row and the full field, labels, caps and controls. Use strip supremum for the material bound if starting from the specified field. Include enough collar regularity and any weaker observation norms needed to assemble the linear response. Suppose for every reached state one can choose a single step with norm at most \(I B^n\epsilon_n\), where \(\epsilon_n\) bounds the complete current residual. Include (4) exactly or enclose its complete solve residual. Let any error in the complete linear solve cost at most \(J D_J^n\epsilon_n^2\) on the output strip. Let \(H D_H^n\) bound the second derivative of all exact rows along the proposed segment, and \(T D_T^n\) the total coefficient of prior residual times step from (1), the two foot equations and any certified readout replacement. Width margins for these estimates and for the unknown step must all fit between the two stated strips. The material contributions in (2),(3) and the fixed-divisor label costs above are explicit. Set
\[
 L=H I^2/2+T I+J,\qquad D\ge\max(1,D_H B^2,D_T B,D_J,64B).
\]
Taylor's formula yields \(\epsilon_{n+1}\le LD^n\epsilon_n^2\). If \(q_0=LD\epsilon_0<1\), then
\[
 \epsilon_n\le\frac{q_0^{2^n}}{LD^{n+1}},\qquad
 \sum_n\|p_n\|_{s_{n+1}}\le\frac{I\epsilon_0}{1-q_0}.
\]
These follow by squaring \(LD^{n+1}\epsilon_n\). On the real line the sum of the first angular derivatives of the label changes costs at most \(64 I\epsilon_0/[s_0(1-q_0)]\). Check these budgets against the state tube, the positive label derivative margins, the actual zero-set geometry, and the complete cap boxes. The contraction test can restart after any finitely many independently validated steps. Convergence of all eight real slots, with continuous second jets in the chosen trial domain, gives a real \(C^2\) limit. Angular derivatives of any fixed finite order converge on the real line by Cauchy and the double exponential. The two augmented label equations then impose the actual physical lock. For the family of receiving forces one also needs a continuous choice in the weaker topology, or the finite-degree alternative, and the positive collar donor estimates in the fixed strip of R473. A shrinking interior strip alone does not establish the fixed donor strip. [Two-grip fixed-strip construction](../notes/2026-12-08-e68bc6c3-R473-fixed-angular-strip-grip-forcing.md)

The sum has a fixed angular Gevrey bound as well. Put \(c_0=\log(1/q_0)>0,\ s_b=s_0/64\). For a physical Fourier mode \(m=3j\), the sum of all corrections costs at most
\[
 \frac{I}{LD(1-B/D)}
 \exp\!\left[-\frac7{6^{6/7}}\,
      c_0^{6/7}s_b^{1/7}|m|^{1/7}\right] .                     \tag{5}
\]
Indeed the \(n\)th coefficient contains \(\exp[-c_0 2^n-s_b|m|64^{-n}]\). The weighted arithmetic-geometric mean gives the displayed exponent, uniformly in \(n\). At every intermediate state on half of its current strip the same estimate for its accumulated corrections holds with \(s_b/2\), since each earlier step then retains at least half its own width. Thus all previously accumulated angular derivatives of a *fixed* finite order are uniformly controlled, rather than growing as a fresh negative power of the latest width. If the exponent in (5) is \(2t\), the Gevrey Fourier sum at radius \(t\) costs at most the prefactor times \(1+2(7!)/(3t^7)\), by integrating \(e^{-t(3x)^{1/7}}\). The initial state carries its own original bounds. On regular portions with \(C\ne0\) the actual limiting equation determines \(v_{\tau\tau}=u v_\tau+w^2[1+(M^2+KW+F)/C]\); \(F\) here is the known forced expression obtained from \({\cal G}=0\). Successive time derivatives follow by replacing every pair of time derivatives using this identity and taking the required angle derivatives and *actual* time derivatives of the force and metric. The cap poles and any piecewise-smooth radial interface require their respective regularity hypotheses.

The principal-symbol identity, estimates (2)–(4), and scalar quadratic induction concern all angular modes. To apply the last test here still requires a uniform right inverse or verified approximate solves for the whole moving material, both polar interfaces, all controls and the two-foot mean row, together with full residual and moving-foot bounds in the receiving norms. The existing two-wave Schur inverse and the original one-way R607 Hardy estimate do not give these quantities.

Run [the rational gates](../notes/r508_physical_material_integral/r634_moving_material_newton_gates.py) locally with Python 3 without arguments. The 468-byte JSON stdout (including final LF) has Git blob 38232f3c8ff1d990757b20e1aa9925f57a9e2cd4.
