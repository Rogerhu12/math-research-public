# R150. A true zero of the averaged folded phase on the fixed-exterior nonlinear branch

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved.** In the original moving angle and the original fixed conjugacy chart, let $O$ be the average defined in [NPTRUE](R150-nonlinear-true-off-constraint-phase-pivot-with-fixed-outer-core.md). Start from any of the true analytic negative/whole-positive-collar solutions there, and keep the entire solution, metric and frame at and above $b=9/50$. Below $b$ vary the original compact metric parameter by $\kappa$ and solve backwards. The waist odd datum is free during this operation. Write $k=9\,10^{-6}$, $C=[1/20,b]$, and $Q=Q_{\kappa=0}$. There is a unique smooth compensator $|\kappa(t)|<6.3\,10^{-6}$ on the original $|t|\le10^{-9}$ waist branch for which $O(\kappa(t))=0$. The entire slope is positive on $[-k,k]$. All numerical conditions on the frozen trial are paid by the completed 739-window certificate below.

## Frozen coefficient and integrated metric bounds

Use [SP](R133-supplement-complete-primitive-and-mean-strict-propagation-to-the-waist.md), its [actual complete implementation](R133-supplement-actual-complete-primitive-and-mean-strict-propagation-to-the-waist.md), [ASB](R147-supplement-actual-short-parameter-errors-and-refined-signed-borders.md), [OT](R150-nonlinear-full-ordinary-turning-trace-return-and-negative-annulus.md), [HM](R150-nonlinear-turning-root-curvature-mean-from-quarter-holonomy.md) and [PH](R147-supplement-exact-nonlocal-phase-and-height-parameter-ports.md). Denote the metric at $\nu_*+s$ by a subscript $s$, omitting subscripts at $s=0$. Set $K=-q^2$, $c=\gamma q$, $C_s=\gamma_s J_s$ for the two-by-two Codazzi principal matrix without the mean, and $D_s=\mathrm{diag}(1,K_s)$. In estimates $I=\partial_\phi^{-1}(1-\Pi)$ has $\|I\|_{\infty\to\infty}\le\pi/8<.393$ on the fourfold circle. The following uniform constants are valid for $|s|\le k$:
$$
 \begin{gathered}
 .5337<q_s<1.031,\quad |q_s-q|<.0001,\quad
 \int_0^b(-q_{s,r}/q_s)_+<.580,\quad \int_0^b\beta<.02522,\\
 \int_0^b |\beta|\|D_s\|<.02682,\qquad \int_0^b\|C_s\|<.276,\\
 \int |\beta K_s'|,\ \int |\beta K_s''|<.083,\qquad
 \int \|C_s'\|<.447,\quad \int\|C_s''\|<.226,\quad
 \int |c_s'|<.207,\quad \int |c_s''|<3.68 .                    \tag{1}
 \end{gathered}
$$
Here primes in the last line are parameter derivatives and all such terms vanish outside $C$. To verify the curvature and radial bounds use the SP.24 upper $1.048\,10^{-7}$ at $d_*=10^{-8}$. At $1000d_*$ each positive constituent of $k_\Delta$ scales by at most $1000e^{1000d_*}$. The changes from $\nu_0$ to $\nu_*$ themselves cost at most $1.048\,10^{-7}$, and from $\nu_0$ to $\nu_*+s$ take the $1000d_*$ bound. Divide the resulting difference by the positive sum of the two square roots; the original whole minimum exceeds $.533885$ and maximum is $<1.029023$. In SP.27--28 the original denominator margin exceeds $.9999996458$, hence $1000d_* H_0<.000355$. The whole positive new integral is at most $1000(2.210269\,10^{-6})/(1-.000355)<.002212$. Add the actual ASB unperturbed short reverse logarithmic cost $.577270977$. The metric stays strictly hyperbolic; no old full-state operator has been extrapolated. HM gives the $\beta$ budget and PH.12 gives $\|\gamma\|_{L^2(0,b)}<.610$.

For the last line put $\xi=\beta/\gamma$, $T=\beta/(2a^2\gamma^2)$ and $w=4096y^6(1-y)^6$ on its original compact support. Exactly,
$$
 \gamma_s=\gamma e^{sw/2},\quad K_s=e^{-sw}(K+sTw_r),\quad
 c_s^2=c^2-s\beta w_r/(2a^2).
$$
Use $|w|\le1,\ \int|w_r|=2,\ \int w|w_r|=1$, $\xi<.251$, $a>1.06868$ and $\int_C\gamma<.610\sqrt{.13}$. In the first and second $K$ derivatives the common integrated upper is $e^k[1.061(.02522)+(2+2k)(.251)^2/(2(1.06868)^2)]<.083$. The two variable entries in $C_s$ are, up to signs, $\gamma e^{sw/2}$ and $\gamma e^{-sw/2}(K+sTw_r)$. By adding the two absolute entry bounds, the integrated first derivative is at most $e^{k/2}[(1+1.061)(.610)\sqrt{.13}/2+(1+k/2)(.251)/(1.06868)^2]<.447$. For the second use $e^{k/2}[(1+1.061)(.610)\sqrt{.13}/4+(1+k/4)(.251)/(2(1.06868)^2)]<.226$. Finally $|c_s'|=\xi_s|w_r|/(4a^2q_s)$, $\xi_s=\xi e^{-sw/2}$. Also $c_s''=-(c_s')^2/c_s$. In the $\nu_0$ formula from SP.28, $|c_s'/c_s|\le H_0/[2(1-1000d_*H_0)]<17.72$ because $H_0<35.42$; the optical square is affine in the original parameter. This proves (1), including the $c_s''$ bound.

## Actual strict angular difference and full strong first residual

Write $Q_b=Q_0+\delta_*Z$ for the original selected trial from NPTRUE, and $h=h^a$ for its fixed septic parameter trial (these subscripts distinguish the old trial from the radius $b$). Let $H=7.17\,10^{-7}$. On the strict part through $r_c=2333968743003/10^{13}$, OT proves the two characteristic differences $\le H$, and NPTRUE independently gives $|\Pi(v-v_b)|<1.225\,10^{-7}$. The integrated speed difference on this whole strict part is therefore
$$
 \int |\Delta V_\sigma|_\infty
  <(\pi/8)(2(1.912)+H)H(.02522)+.412(1.225\,10^{-7})<7.763\,10^{-8}.
$$
The frequency bound for the old *centre* is $4(32)=128$, with angular Wiener slope $<5.437241+1.970\,10^{-17}$ by D.6; only the separate direction term $83|\delta_*|$ needs the $4(96)$ bound. Consequently $\max_\sigma\|(u_b+\sigma q v_b)_{\phi\phi}\|_\infty<1.44[128(5.437241+1.970\,10^{-17})+384(83)10^{-10}]<1004$. In OT.4 the two remaining inhomogeneous coefficient differences cost at most $(2(6.2)+6(3.1))|\beta|H(8.75)$. Retain the full OT.5 source and the OT homogeneous propagator, with gain paid at every insertion. This gives
$$
 \max_\sigma\|\partial_\phi(u-u_b+\sigma q(v-v_b))\|_\infty
 \le4.62[1.031\,10^{-6}+1.44\sqrt{r_c}(1.87\,10^{-5})
       +1004(7.763\,10^{-8})+(2(6.2)+6(3.1))H(8.75)(.02522)]<.000448.
$$
In ordinary pair norm on $[0,b]$ set $\epsilon=1.345\,10^{-6}$, $\epsilon_1=.00084$; then $|Q-Q_b|<\epsilon,\ |Q_\phi-Q_{b,\phi}|<\epsilon_1$. Both raw state norms are $\le M=3.59$, both raw slopes $\le L=6.95$, the old and genuine mean moduli are below $m_0=1.205$.

The full equation in nondivergence form is $Q_r=F_s(Q)=V_s(Q) Q_\phi+T_s(Q)$, with $V_s=-\beta I(S)\,\mathrm{Id}+m C_s$, $S=Q^tD_s Q$, $T_s=\beta(-u,v)-\beta S Q$. Subscript $s$ on $F$ here specifies the metric. The fixed trial's true first residual is $r=h_r-D_QF_0(Q)h-\partial_sF_0(Q)$ with zero terminal data. NPTRUE gives $\int\|r\|_{H^{-1}}<6.862\,10^{-5}$. We additionally have
$$
                               \int\|r\|_\infty<.00098.             \tag{2}
$$
The old ASB full $\int L^2$ error source is $<2.126\,10^{-6}$ and every term of its original finite trial output has index $\le288$ (degree96 state/trial and cubic local nonlinearity, scalar metric source). Its sup source costs $\sqrt{577}$, including the constant mode. The complete physical Bernstein receipt below gives $H_0=.009314568$ for its integrated pair sup and $H_1=.039937277$ for its integrated angular sup. Put $P=\pi/8,B=2.122,G=7(1.061)$, $K_1=.083,C_1=.447$ from (1). Changing the linearized state term in nondivergence form costs at most
$$
 (2PBM+G)\epsilon H_1+
 2PB\epsilon L H_0+(2PBM+G)\epsilon_1 H_0+6BM\epsilon H_0 .
$$
These are, in order, the changed principal velocity on $h_\phi$, the changed coefficient in $D_QV[h]$ on the old slope, that unchanged coefficient on the slope difference, and the changed cubic differential. Changing the direct metric term costs at most
$$
 (2PK_1M+C_1)\epsilon L+
   (P K_1 M^2+C_1m_0)\epsilon_1+3K_1 M^2\epsilon .
$$
The sum with the old source is $<.000974$. Both norms in (2) involve the actual two equations and the entire ordinary even mean.

## Uniform finite-parameter Cauchy tube

The actual [739-window original frozen NP certificate](https://github.com/Rogerhu12/math-research-public/actions/runs/46268130789/job/141362645594), run 46268130789/1 at event 02fc06560c309807243e410e68dc5e5750b29699, consumed all four immutable arrays and every septic window. The full science log SHA256 is `ae54c955278779a6d245cd2ff490cc5eca4de52fc49a5bd2186c1f9dbd31431c`, the canonical ordered windows SHA256 is `d20b4b5ba4557b01f9daba0c2c83f841cfef1ec36f9420823511f43849a50509` and the summary SHA256 is `d856efb9e8ac65d2b0cb817c6e9e9bf5d341fe7b81c76c3b481d2d9f51f0f840`. With denominator $2^{76}$ the joint maxima numerators are respectively $14494609420420005665648$ and $61339584595662488927591$, and the two corresponding integral numerators are $703788818590474374899$ and $3017575262325200767345$. Thus, in the original moving angle, $A<.191835$ and $D<.811823$. For a common transparent comparison we first use the looser bounds
$$
                 A=\sup_{[0,b]}|h|<3,\qquad D=\sup_{[0,b]}|h_\phi|<1000 . \tag{3}
$$
They concern the raw physical components in the original moving $\phi$. The trial is used in a comparison; the nonlinear Cauchy solution has its full angular expansion. For the segment $Y_s=Q+s h$ one has $|Y_s|<3.591$, $|\Pi(Y_s)_2|<1.206$, $|(Y_s)_\phi|<6.96$ for $|s|\le k$. Write $B_I=.02682,\ G_I=.276$, and set, for any raw path slope bound $E$,
$$
 \begin{aligned}
 x_1(E)&=2 B_I(3.591)E+.083(3.591)^2,\\
 x_2(E)&=2 B_I E^2+4(.083)(3.591)E+.083(3.591)^2,\\
 y_1(E)&=.393x_1(E)+.447(1.206)+G_I E,\\
 y_2(E)&=.393x_2(E)+.226(1.206)+2(.447)E .
 \end{aligned}
$$
On any straight state/metric segment with slope $E$, $x_j$ bound $\int|\beta|\,\|\partial_s^j S\|_\infty$ and $y_j$ bound $\int\|\partial_s^j V\|_\infty$. This follows by the product rule; $S''=2h^tD_s h+4K_s'v_s h_2+K_s''v_s^2$ and the scalar mean derivative has its full raw bound. Thus the complete second derivative of $F_s(Y_s)$ has integrated pair sup at most
$$
        6.96y_2(3)+2(1000)y_1(3)+3.591x_2(3)+2(3)x_1(3)<4100 .
$$
Taylor's formula with (2) gives the genuine integrated strong defect of $Y_\kappa$ at its own metric as $<|\kappa|(.00245+4100|\kappa|/2)$, with terminal value exactly $Q(b)$.

Solve backwards at that metric, with true evolving characteristic speeds, and write $W=\max_\sigma\|(Q_\kappa-Y_\kappa)_1+\sigma q_\kappa(Q_\kappa-Y_\kappa)_2\|_\infty$. On $W\le.001$ the comparison characteristic amplitudes $u\pm q_\kappa v$ of both states are $<2.712$. Indeed the original scaled Euclidean $Q$ norm is $<1.912+H$; switching the weight costs $.0001(3.59)$, adding $\kappa h$ costs $1.031(3)k$, then take $\sqrt2$ and add $.001$. The trial characteristic angular slopes are $<5.3$ by $\sqrt2(3.704+.000448)+.0001(6.95)+1.438(1000)k$. The absolute row-sum of the local reaction derivative in characteristic variables is bounded by $|\beta|(1+3(2.712)^2)$; use its exact expression $-\beta(R_\sigma^2 R_{-\sigma}+R_{-\sigma})$. The state-dependent speed difference is bounded by $[(\pi/4)(1.92)|\beta|+\gamma_\kappa]W$, using the scaled Euclidean radii $<1.92$ for both states and $q_\kappa|\Delta m|\le W$. The reverse logarithmic growth of the radial $q_{\kappa,r}$ coupling equals $(-q_{\kappa,r}/q_\kappa)_+$. Therefore the maximum-principle gain from any source radius is at most
$$
 \exp[.580+.02522(1+3(2.712)^2)+5.3((\pi/4)(1.92)(.02522)
                                      +e^{k/2}(.610)\sqrt{.18})]<15.5 .
$$
The insertion factor is $\sqrt{1+1.031^2}<1.438$ and the ordinary conversion costs $1/.5337$. With terminal difference zero this proves, throughout $[0,b]$,
$$
        \|Q_\kappa-Q-\kappa h\|_\infty<.88|\kappa|,\qquad
                        \|Q_\kappa-Q\|_\infty<4|\kappa|.             \tag{4}
$$
The preceding estimate on $W$ itself strictly improves $.001$. On every compact continuation interval the true mean and even component stay negative by (4) and the previous true margins. The differentiated characteristic equation has only linear highest angular jet terms: the angular derivative of the principal velocity depends on the state amplitude through $P_\perp S$, and the physical means are radial. Hence bounded amplitude on this strictly hyperbolic compact interval continues the smooth Cauchy solution to the waist as in the negative Cauchy theorem. Existence, uniqueness and continuous dependence hold for the entire closed interval $[-k,k]$. The old exterior and its periodic frame stay exactly at their one original world placement; radial frame integration backwards preserves all angular connection and period equations by flatness.

## Full weak secant and terminal phase feedback

For $E\le4$ use the straight state/metric path from $(Q,\nu_*)$ to $(Q_\kappa,\nu_*+\kappa)$, with slope $(Q_\kappa-Q)/\kappa$. Its state and mean bounds are still $3.591,1.206$. The divergence representation $F=\partial_\phi(VQ)+\beta(-u,v)-\beta(\Pi S)Q$ from NPTRUE controls the entire second derivative without any derivative of this unknown slope. The integrated inhomogeneous $H^{-1}$ bound on it is at most
$$
    3.591 y_2(4)+2(4)y_1(4)+3.591x_2(4)+2(4)x_1(4)<81 .
$$
Apply Taylor's formula to the exact PDE and subtract its true linearization at $Q$. Thus $e=(Q_\kappa-Q)/\kappa-h$ satisfies the *one fixed* full linear equation at $Q$ with zero terminal and integrated weak source $<6.862\,10^{-5}+81|\kappa|/2$. The same-metric NPTRUE receiver gives
$$
             \sup_r(\|Ie\|_2^2+|\Pi e|^2)^{1/2}
                     <14(6.862\,10^{-5}+81|\kappa|/2).               \tag{5}
$$
No derivative of the parameterized solution is assumed at a displaced metric.

The two folded phase velocities are $\beta I(S)-\sigma c m$, with the reverse-leg sign as in NPTRUE. In its true Eulerian off-constraint row (NPTRUE.5) put $\omega_0=\mathcal H'(x)\mathcal H'(P_Q(x))J_T(x)/J_t(x)^2$. Its original $|\omega_0|<1.34$, $\|P_{\rm odd}\omega_0\|\le .30$, $\|I P_{\rm odd}\omega_0\|<.118$ bound the complete linear state pairing against $e$. Integrate its differentiated dual and mean, as in NPTRUE.6, this time retaining the measured $r$ integrals:
$$
  2\{2(1.061)(.02522)[(3.705/.5338)(.118)+3.59(.30+.118)]
                    +1.34(1.03)(.610)\sqrt{.18}\}<.963 .
$$
This maps (5) to the full two-leg scalar state error, including the independent even mean. The direct second derivative of each folded velocity along the straight segment has integrated sup at most $.393 x_2(4)+2(.207)(4)+1.206(3.68)<8.73$ by (1).

For completeness, interpolate the complete *velocities* linearly between their two endpoints, transporting their original lift on both legs; use (NPTRUE.5) for this entire homotopy. The sum of the two legs' $\int\|\Delta V\|_\infty$ is $<.79|\kappa|$. Indeed, the old selected trial derivative integral is $<.156$ on both legs, the change to $Q$ is $<.000028$ before adding the weight (the NPTRUE upper there already multiplies by $1.34$); the remaining state derivative with $e$ costs $2[2(.393)(.02682)(3.591)+1.031(.610)\sqrt{.18}](.88)$, by (4). Add $8.73|\kappa|$ for the integrated two-leg Taylor remainder after division by $|\kappa|$. The integrated difference of the first angular velocity derivatives is bounded by $4x_1(4)|\kappa|<7.37|\kappa|$; only the drift contributes. On the entire *unmoved* true folded path $\int\|V_\phi\|<.07402$ by NPTRUE; and $\int\|V_{\phi\phi}\|<20$. For the latter compare to the previous $19$ of RP, since the derivative of $S$ is $2(u,qv)\cdot(u_\phi,-qv_\phi)$, OT's global scaled differences in state and first derivative are $<1.64\,10^{-6},.047$, and both old and new scaled state radii are $<3.1$. The change on both legs is below $4(.02522+.001878)[1.64\,10^{-6}(6.181)+3.1(.047)]<.016$.

At a common initial label, flow differences from the base are $<e^{.07402}(.79)|\kappa|<.86|\kappa|$ uniformly over intermediate times and the interpolation parameter. All direct and inverse Jacobians are $<e^{.07402+7.37k}<1.078$. The change in the inverse label at the same Eulerian angle is $<.93|\kappa|$. Comparing the logarithmic Jacobian at the same initial label costs $(7.37+20(.86))|\kappa|$, then changing the label costs $20(1.078)(.93)|\kappa|$. These quantities sum to $<45|\kappa|$, also at terminal time. The terminal argument of the true $\mathcal H'$ changes by $<(.86+1.078(.93))|\kappa|<1.87|\kappa|$. Since $\|(\log\mathcal H')'\|<1.53$, every interpolating Eulerian weight has $\|\omega-\omega_0\|_\infty<190|\kappa|$ by NPTRUE.5 and the positive bound $(33/32)^2 e^{3(.07402+7.37k)}<1.34$. This estimates the genuine off-constraint terminal factor together with the chronological composition, rather than inserting a fixed conjugacy on the perturbed branch.

The true *trial* phase pairing at $Q$ differs from the original APHI signed derivative by $<.00077(.156)+.000028+.000010149$, including its comparison to the original exact selected linear response. Consequently for $0<|\kappa|\le k$ the signed secant obeys
$$
 {O(\kappa)-O(0)\over\kappa}>
 .038736784-.00077(.156)-.000028-.000010149
 -.963(14)(.00006862+81k/2)-1.34(8.73)k-190(.79)k>.031 .
$$
This uses the full transported functional derivative integrated over the true velocity interpolation and applies to both signs of $\kappa$. With $|O(0)|<1.94\,10^{-7}$ this gives opposite strict signs at $\kappa=\pm 6.3\,10^{-6}$. Continuity therefore supplies at least one genuine $\kappa$ with $|\kappa|<6.3\,10^{-6}$ and $O(\kappa)=0$. Equation (4) and OT give the actual whole raw negative-state proximity at this root, while the unchanged outer state keeps the earlier whole-collar comparison. Only this averaged equation has been solved. The nonconstant phase, planar physical waist, outer positive boundary/height and the final fixed-metric closed visible family require their remaining common solution.

## Uniform derivative, uniqueness and the original waist-branch parameter

A first angular derivative of the displaced true solution is needed before one may use a weak inverse at that solution. With $R_\sigma=u+\sigma q v$ at the base, let $K_2=\max_\sigma\|(R_\sigma)_{\phi\phi}\|_\infty$. On $[0,b]$ the genuine base has $|R_\sigma|<2.712$, $\max |(R_\sigma)_\phi|<5.3$, scaled Euclidean radius $<1.92$ and scaled angular slope $<3.705$. At its exact waist, $u=0$; [AC](R150-nonlinear-analytic-waist-crosses-the-true-turning-circle.md) gives the old raw even angular slope $<4.005978$ at degree $128$, with repair and selected derivative $<2\,10^{-17}+83|\delta_*|$ at degree $384$. The mean shift is constant and the true perturbation has $|p''|\le16\,10^{-9}$. Thus $K_2(0)<529$. Differentiating the true characteristic equation twice gives the local diagonal $2d_\phi$, the full local derivative $DT$ and the same radial coupling on the second angular derivatives. The lower angular sources are $D^2T[R_\phi,R_\phi]+d_{\phi\phi}R_{\sigma,\phi}$, bounded by $|\beta|[6(2.712)(5.3)^2+2(1.92)(3.705)(5.3)]$. The forward radial log cost is $<.847$. Consequently
$$
 K_2\le e^{.847+.02522(1+3(2.712)^2+4(1.92)^2)}
    [529+.02522(6(2.712)(5.3)^2+2(1.92)(3.705)(5.3))]<3300.       \tag{6}
$$
All quantities in (6) refer to the infinite exact solution.

Write $R^\kappa_\sigma=u_\kappa+\sigma q_\kappa v_\kappa$ in its *own* metric. We have $|q_\kappa-q|\le9.9|\kappa|$. In the original $\nu_0$ formula, termwise differentiate $e^{-\delta w}(K_0+\delta T_0 w_r)$: the absolute derivative on $|\delta|\le10^{-5}$ is bounded by $e^{10^{-5}}(1+10^{-5})$ times the original positive $k_\Delta/d_*$ majorant at $d_*=10^{-8}$, whose complete maximum is $<10.48$. Divide by $2(.5337)$. More precisely, with the original $H=T_0w_r/q_0^2$ and $\delta=\delta_*+\kappa$, SP.28 gives
$$
 {q_{\kappa,r}\over q_\kappa}-{q_r\over q}
 =-{\kappa w_r\over2}-{\kappa H_r\over2(1-\delta H)(1-\delta_*H)},\qquad
 \int\left|{q_{\kappa,r}\over q_\kappa}-{q_r\over q}\right|<222|\kappa|.
$$
For the integral multiply the original full positive $J_q/d_*<221.027$ by $(1-.000355)^{-2}$. Both radial-first-derivative expressions use the same $\nu_0$ reference.

By (4), $|R^\kappa_\sigma-R_\sigma|<42|\kappa|$. Compare their first angular equations with the new characteristic speeds on the unknown difference. Its homogeneous reaction is $DT(R^\kappa)+d_{\kappa,\phi}\mathrm{Id}$ and the radial coupling is the actual one at $q_\kappa$. The resulting reverse gain from any source satisfies
$$
            e^{.580+.02522(1+3(2.712)^2+2(1.92)^2)}<3.85.
$$
The difference of transport speeds hits $(R_\sigma)_{\phi\phi}$ in (6). The two genuine characteristic PDE speeds are the negatives, up to permutation, of the two folded phase-speed functions on their underlying radial interval. Hence the combined integral of sup differences used above is indeed $<.79|\kappa|$ here. The remaining three source coefficients are the changes of $DT,d_\phi$ and $q_r/q$ on the known angular slope. Their integral costs at most $[6(2.712)(42)(.02522)+2x_1(4)+222]|\kappa|$. Terminal first angular difference is zero since both metrics and states coincide at $b$. We conclude
$$
 \max_\sigma\|(R^\kappa_\sigma-R_\sigma)_\phi\|_\infty
  <3.85|\kappa|[3300(.79)+5.3(6(2.712)(42)(.02522)+2x_1(4)+222)]
  <.136 .                                                        \tag{7}
$$

The actual SP.17 weak receiver at $(Q_\kappa,\nu_*+\kappa)$ now follows with a small integrated perturbation of the original nonnegative comparison at $(Q_b,\nu_*)$. Scaled state and slope upward increments are at most $d_R=.00042,d_L=.17$. For the former add $H+1.031(4)k+9.9k(3.59)$ to the original radius. For the latter use the raw characteristic differences (7) together with the base strict $.000448$. Write $R=1.912,L=3.704,B_*=.02522,G_*=.610\sqrt{.18},D_S=(2R+d_R)d_R,D_{RL}=Rd_L+Ld_R+d_Rd_L$. All norms here are on the original angular chart. The absolute integrals bounding the upward increments of the SP.9 quantities are
$$
 \begin{array}{c|c}
 A_1,\ B_1 & 6B_*D_{RL},\quad 4B_*D_{RL}\\
 N_y,\ N_z & 2B_*[D_{RL}+(2L d_L+d_L^2)/4],\quad B_*D_{RL}/2\\
 N_\gamma &G_*[d_L+(e^{k/2}-1)(L+d_L)]\\
 D,\ B_{\rm rev}& 2B_*D_S,\quad 4B_*D_S .
 \end{array}
$$
In the last row use the complete changed signed local diagonal of SP.16. The cubic diagonal entries $3u^2-q^2v^2$ and $u^2-3q^2v^2$ change by at most $3D_S$ by the scaled Euclidean norm, and the half-drift part costs $D_S$. Combining these positive increments according to SP.17 bounds the integrals of the four entrywise perturbations by $.02079,.01414,.08216,.00429$, respectively. Their sum is below $.122$, hence also bounds the integral of their matrix operator norm. The unperturbed chronological product on every subinterval is $<2.2$ as in NPTRUE, so Duhamel gives $2.2\exp[2.2(.122)]$. Including the actual radial factor, insertion and ordinary conversion, the complete receiver of $\int H^{-1}$ into $\sup_r(\|Iz\|_2^2+|\Pi z|^2)^{1/2}$ is bounded by
$$
       2.2 e^{2.2(.122)} e^{.580} \frac{\sqrt{17}}4
                              \frac{1.031\sqrt{1.031}}{.5337}<11.         \tag{8}
$$
Each output here is for the genuine linearized PDE with its actual terminal value zero; neither the selected reference nor its metric is substituted for a new principal operator.

The true smooth compact Cauchy problem differentiates with respect to $\kappa$ at any interior point of the parameter interval, with terminal derivative zero. One can differentiate its characteristic integral equations before exhausting the interval; amplitude and all finite angular jets are bounded by the triangular differentiated equations on each compact piece, as in the negative Cauchy theorem. At fixed $t$ put $z=\partial_\kappa Q_\kappa-h$. The change in the integrated weak residual of $h$ at the displaced state is at most $81|\kappa|$. Indeed it is the integral of the mixed second differential of the **divergence** representation, one direction the straight state/metric secant with state norm $\le4$ and metric component one, the other the fixed trial $h$ with state norm $\le3$ and metric component one. The product-rule majorants $x_2(4),y_2(4)$ proved above apply unchanged with both directions bounded by four: the two first-derivative factors in the mixed polarizations are bounded separately, including both orders and both true scalar mean variations. There is no angular differentiation of either unknown in this weak source. Thus (8) gives $\sup_r(\|Iz\|_2^2+|\Pi z|^2)^{1/2}<11(6.862\,10^{-5}+81|\kappa|)$.

On the displaced phase row, the previous homotopy bounds give $\|\omega_\kappa-\omega_0\|<190k$, so the odd and primitive odd parts are bounded by $.302,.119$. The integrated full dual, with $3.874=3.704+.17$, is at most
$$
 2[2(1.063)(.02522)((3.874/.5337)(.119)+3.591(.302+.119))
              +1.34(1.031)e^{k/2}(.610)\sqrt{.18}]<.970.
$$
Evaluating the fixed trial phase derivative on the displaced state rather than at $Q$ now costs at most $2(8.73)|\kappa|$ before the weight, by the mixed product-rule bound on the two folded velocities. Its integrated sup on both legs is below $.156+.000028+2(8.73)k<.157$. Starting with the original signed APHI lower bound and including these three complete changes, we obtain
$$
  O'(\kappa)>.038736784-.00077(.156)-.000028-.000010149
        -190k(.157)-1.34(2)(8.73)k
        -.970(11)(.00006862+81k)>.0295.                                \tag{9}
$$
In particular the zero bracketed above is unique throughout $[-k,k]$, for every original $p=t\cos(4\phi),\ |t|\le10^{-9}$. The physical waist data, same-metric negative Cauchy solution and its trace at $b$ depend smoothly on this finite parameter on the strictly hyperbolic interval. The full moving lift and its averaged observation have the same dependence by differentiation of the chronological flow and the uniformly regular compact Cauchy system. Hence (9) and the finite-dimensional implicit function theorem produce one smooth $t\mapsto\kappa(t)$ on this whole interval, with the endpoint derivatives understood one-sided. The parameters $\nu_*+\kappa(t)$ may differ as $t$ varies. This is an exact scalar compensation with the exterior held to its prescribed $t$-member. It still leaves the original fixed-metric, planar waist, full rotation/conjugacy and distant positive boundary requirements open.

## Sharper actual branch bounds from the measured trial

The complete per-trial maxima and integrals above give more room than the broad gates (3). With $A=.191835,D=.811823$, the displayed product rules give $6.96y_2(A)+2D y_1(A)+3.591x_2(A)+2A x_1(A)<18$. Keeping the actual $.00098$ in (2), (4) improves to
$$
 \|Q_\kappa-Q-\kappa h\|_\infty<.045|\kappa|,\qquad
                         \|Q_\kappa-Q\|_\infty<.237|\kappa|.             \tag{10}
$$
Indeed $15.5(1.438)(.00098+18k/2)/.5337<.045$. In the same-metric true weak subtraction (5) now $3.591y_2(.237)+2(.237)y_1(.237)+3.591x_2(.237)+2(.237)x_1(.237)<11$. The integrated absolute difference of the two folded velocities divided by $|\kappa|$ is $<.188$, by replacing $.88$ by $.045$ in its previous proof. The direct optical/state second derivative on each leg costs $<6$ by $.393x_2(.237)+2(.207)(.237)+1.206(3.68)$. Keeping even the old $190k$ difference of terminal weights gives
$$
 {O(\kappa)-O(0)\over\kappa}>
 .038736784-.00077(.156)-.000028-.000010149
 -.963(14)(.00006862+11k/2)-1.34(6)k-190k(.188)>.0365 .
$$
Thus the actual unique root is already inside $|\kappa|<5.32\,10^{-6}$, and its raw strict change from the starting true state is $<1.27\,10^{-6}$. Equation (9) still guarantees uniqueness on the larger parameter interval and smooth dependence on the original waist parameter.
