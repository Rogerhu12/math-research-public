# R150. Exact planar waist and the prescribed full rotation on the same nonlinear negative solution

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved.** For each original $p=t\cos(4\phi)$, $|t|\le10^{-9}$, some $|\kappa|<8.5\,10^{-6}$ at fixed $\eta_0$ gives a genuine Gauss--Codazzi solution on the entire negative annulus at $\nu_*+\kappa$. On this **same** solution the whole odd waist trace is zero, its ordinary even mean is $-a_0$, and the actual folded two-ray map is smoothly conjugate to the prescribed lift $R_{\Omega_{15}}$. Its genuine unweighted root trace is analytic on width $.00133$. The raw negative state differs there and throughout the negative annulus by less than $10^{-4}$ from the prescribed geometric candidate. The normalized angle, globally periodic frame and position belong to this solution in its canonical waist world. The positive root/data are actual outputs of this forward solve; they are allowed to change. Parameter uniqueness or equality for distinct $t$, the exact prescribed cap and the full closed family remain open.

Use [K](R150-nonlinear-unique-finite-supported-parameter-for-the-genuine-averaged-phase.md), [RT](R150-nonlinear-genuine-full-target-rotation-and-smooth-phase-conjugacy.md), [OT](R150-nonlinear-full-ordinary-turning-trace-return-and-negative-annulus.md), [AC](R150-nonlinear-analytic-waist-crosses-the-true-turning-circle.md), [SP](R133-supplement-complete-primitive-and-mean-strict-propagation-to-the-waist.md), and the [actual SP products](R133-supplement-actual-complete-primitive-and-mean-strict-propagation-to-the-waist.md). Let $Q$ denote the original true planar solution at $\nu_*$, $Q_b$ the old selected trial, and $h$ the complete original NP septic, extended by zero beyond $b=9/50$. All three of its terminal derivative jets and its value vanish there. Put $k=9\,10^{-6}$ and $c=.2333968743003$.

## A prescribed true forward waist and its full forcing

At $\nu_*+\kappa$, $|\kappa|\le k$, prescribe exactly
$$
 \widehat u(0)=0,\qquad
 \widehat v(0)=v(0)+\kappa[h_2(0)-\Pi h_2(0)].                         \tag{1}
$$
The new initial data are fourfold, smooth, even in their second component and negative, with their original exact mean. No previous terminal state is imposed. Compare to $Y=Q+\kappa h$ on the entire negative interval, in the metric with $q_s=\sqrt{-K_{\nu_*+\kappa}}$, $\gamma_s=\gamma_{\nu_*+\kappa}$. The exact defect $f_Y=Y_r-F_{\nu_*+\kappa}(Y)$ is supported on $[0,b]$. By K's nondivergence Taylor calculation and the actual trial $A<.192,D<.812$,
$$
 \int\|f_Y\|_\infty <(.00098+18 k/2)|\kappa|<.001062|\kappa|,
 \quad \int\|f_Y\|_{H^{-1}}<.000052|\kappa|.                           \tag{2}
$$
For the second sharpen the first-order weak estimate NPTRUE.3 by retaining its measured metric integrals. At $M=3.59,\epsilon=1.345\,10^{-6}$ this gives
$1.479\,10^{-7}+\epsilon[75(.006177)+3(1+\pi/8)(.083)M^2+2(.447)M]<.0000112$. The weak second derivative on this trial-state segment is $<9$ by K's $3.591y_2(.192)+2(.192)y_1(.192)+3.591x_2(.192)+2(.192)x_1(.192)$. This proves (2), including the independent mean of its source.

From WINDOW 0 of the [original completed envelope job](https://github.com/Rogerhu12/math-research-public/actions/runs/46268130789/job/141362645594), with denominator $2^{76}$, the raw odd, even angular derivative and even mean numerators on $[0,1/4096]$ are $978894339180880626935,\ 4081890515334324056649,\ 21589279573312$. Thus the initial odd denominator-free sup is $<.012956$, the even derivative $<.054024$ and $|\Pi h_2(0)|<2.86\,10^{-10}$. The saved entire [ANP.4 waist density norm](R147-supplement-actual-independent-strict-nu-particular-and-signed-column.md) is $<.002835$. By the exact SP waist conversion it equals $(n_g/\sqrt q)$ times the joint primitive-and-mean norm of $(h_1,qh_2)$, evaluated at the old selected waist. Here $\sqrt q/n_g<1$ by its actual $q<.926,\ a_0>1.06868,\ |m_b(0)|<1.06874$. In particular $\|I h_1(0)\|_2<.002835$.

## True scaled forward weak propagation and an independent ordinary mean

Let $W=(\widehat u,q_s\widehat v)$, $W_Y=(Y_1,q_sY_2)$, $Z=W-W_Y$, $D=\operatorname{diag}(1,-1)$, and let $J$ be the symmetric exchange matrix. Write $H=\max_\pm\|Z_1\pm Z_2\|_\infty$, $P=\|IZ\|_2$, $M_z=|\Pi Z|$ and $\mu=\Pi(\widehat v-Y_2)$. For $q_s>0$ the exact scaled system is
$$
 W_r=\partial_\phi[-\beta I(W^t D W)W-\gamma_s(\Pi W_2)JW]
 +\beta(-W_1,W_2)-\beta(\Pi W^t D W)W+(q_{s,r}/q_s)(0,W_2).
$$
The quadratic remainder from linearizing at $W_Y$ costs, in integrated $H^{-1}$, at most $[(1+\pi/8)(3(3.101)+k)(.02522+.001878)+.779]\,\sup H^2<1.14\sup H^2$. Indeed the cubic flux and mean reaction each yield $(3|W_Y|+H)H^2$ with their respective primitive/mean factors, and the full independent-mean matrix flux costs $\gamma_s H^2$. Here $\int_0^c\gamma_s<.773$ from HM's $\int\gamma q<.412$, $q>.5338$ and the supported exponent; on the final interval $\int\gamma_s<.0063$. The same metric has $\int_0^c \gamma_s q_s<.413$ by K.1, and the final integral is $<.00457$. Each of $P,M_z$ is one of the two exact SP scaled comparison coordinates. Inserting an $H^{-1}$ source already in scaled raw variables costs at most $\sqrt{17}/4$ into their joint norm, by the normalized $4\mathbb Z$ primitive multiplier; the raw $f_Y$ in (2) first costs at most $1.031$. The sign of that source is immaterial in this estimate.

Bootstrap $H\le|\kappa|$ for nonzero $\kappa$. Write $b_\beta=.02522$, $G_s=.773$ and $R_0=1.912,L_0=3.704$ for the old strict scaled state and slope. The trial $W_Y$ at its own metric differs in those two sups by $d_R=.00037$ and $d_L=.0012$ in the increasing direction: use respectively $7.17\,10^{-7}+.0001(3.59)+1.031k(.192)$ and $.000448+.0001(6.95)+1.031k(.812)$ from K. The integrated positive perturbations of the four forward SP.17 matrix entries are bounded by $.00043,.00031,.00086,.00020$ in row order. In detail set $d_{RL}=R_0d_L+L_0d_R+d_Rd_L$, $d_S=(2R_0+d_R)d_R$. For $A_1,B_1,N_y,N_z,N_\gamma,D_0,F_{\rm loc}$ their upper integrated changes are $6b_\beta d_{RL},4b_\beta d_{RL},2b_\beta[d_{RL}+(2L_0d_L+d_L^2)/4],b_\beta d_{RL}/2,G_s[d_L+.0000046(L_0+d_L)],2b_\beta d_S,4b_\beta d_S$. Substitution gives the entries above. The last estimate compares the signed local diagonals, including their half-drift; the principal speeds themselves are those of $W_Y$. The sum of the integrated entry changes is $<.0018$. On each strict subinterval the old nonradial propagator has Euclidean norm $<2.52$ and its first column is bounded by $(1.646,1.229)$ from the whole actual forward product. These entrywise bounds follow from nonnegative chronological products with diagonals at least one. Duhamel increases the operator by at most $2.52(e^{2.52(.0018)}-1)<.0115$, before paying the scalar radial factor. The forward radial cost is $<.850$ by the original $.846949$ plus the full $|\partial_r\log(q_s/q_0)|$ fee $<.002212$ of K. Both endpoint curvature weights agree with the original compact-support endpoints. Thus the new first-column entries are $<3.88,2.91$ and the complete source gain $<5.93$ on the strict window.

Initially $P<.002835|\kappa|$, $M_z<3\,10^{-10}|\kappa|$ by (1). Inserting (2) and the full nonlinear remainder shows
$$
 \max(P,M_z)|_{[0,c]}
 \le[3.88(.002835)+5.93(3\,10^{-10}
  +(\sqrt{17}/4)(1.031(.000052)+1.14k))]|\kappa|<.0115|\kappa|.
$$
On $[c,r_*]$ the forward radial cost is zero. For $R=3.101,L_1=6.23$ the first row sum of SP.17 is at most $\beta[1+7R^2+(19/8)RL_1+L_1^2/8]+\gamma L_1/4$ and the second is at most $\beta[1+4R^2+(17/2)RL_1+L_1^2/2]$. These follow directly from SP.9, $\|d_\phi\|\le2\beta R^2$ and $F_{\rm loc}\le\beta(1+4R^2)$. Exponentiate the maximum of the two constant $\beta$ coefficients times $.001878$, plus $.0063L_1/4$, to get a max-norm gain $<1.536$. Here $f_Y=0$. Including the same upper nonlinear source on this interval proves $P,M_z<.0178|\kappa|$ up to the root by the limit from $q_s>0$.

To recover the *ordinary* independent mean use its scalar equation directly, without division of $M_z$ by a vanishing $q_s$. Write $m_Y=\Pi Y_2$ and $\widehat S=W^tDW$. Integration by parts gives $\Pi(W_Y^t D Z)=-\Pi[(W_Y)_\phi^t D IZ]-(q_s m_Y)(q_s\mu)$. Hence
$$
 D^+|\mu|\le\beta(1+|\widehat S|+2q_s^2m_Y^2)|\mu|
       +2\beta |m_Y|\,|(W_Y)_\phi|_\infty P
       +\beta |m_Y|H^2+|\Pi(f_Y)_2| .
$$
Use strict bounds $|W|<1.92,\ \|(W_Y)_\phi\|<3.706,\ |m_Y|<1.206$, and terminal $3.101,6.23,1.2461$. The scalar gain is $<\exp[.02522(1+1.92^2+2(1.031\cdot1.206)^2)+.001878(1+3.101^2+2(.724\cdot1.2461)^2)]<1.246$. By the just-proved two $P$ bounds and (2),
$$
 |\mu|\le1.246[3\,10^{-10}+2(.02522)(1.206)(3.706)(.0115)
     +2(.001878)(1.2461)(6.23)(.0178)
     +1.247(.0271)k+.000052]|\kappa|<.004|\kappa|.                     \tag{3}
$$

## Strong amplitude, angular analyticity and real ordinary root trace

In characteristic variables the exact local reaction is $-\beta(R_\sigma^2R_{-\sigma}+R_{-\sigma})$. On the strict interval its row slope is $\le\beta(1+3(2.712)^2)$ and the trial characteristic slopes are $<5.26$ using the strict bounds above. Retain the scalar mean separately in the speed difference, so only $(\pi/4)(1.92)\beta H$ is multiplied into the unknown $H$; the optical mean source is $\gamma_s q_s|\mu|$. Thus
$$
 H|_{[0,c]}\le e^{.850+.02522[1+3(2.712)^2+5.26(\pi/4)(1.92)]}
 [.012957+1.438(.001062)+5.26(.413)(.004)]|\kappa|<.121|\kappa|.
$$
On the terminal interval the trial is the old genuine $Q$ and $q_r\le0$. The corresponding upper is
$e^{.001878[1+3(3.102)^2+8.80(\pi/4)(3.101)]}
 [.121+8.80(.00457)(.004)]|\kappa|<.134|\kappa|$.
Both strictly improve the bootstrap, giving full forward continuation on each compact subset of $[0,r_*)$; the physical mean retains its negative sign. The angular speed derivative only uses amplitudes and all higher derivatives obey linear top-order equations. The regular unweighted recovery of $v$ at the root works as in OT, or by the analytic bounds that follow.

In the angular Taylor sum of AC, start $\tau(0)=.002$. The genuine finite initial change in its positive-order sum is at most $1.03k(.054024)(e^{384(.002)}-1)/384$, since $h_2(0)$ has physical degree $384$. With AC's original initial bound this gives $Z_N(0)<.00941$. The true real one-leg $\int\|d_\phi\|$ stays below $.038$: the old one is $<.037$, and the complete drift derivative increment is at most
$$
 2[B_S+k(x_1(.192)+.02522(2\cdot1.92)(.121)
                            +.001878(2\cdot3.101)(.134))]<.000021,
$$
with $B_S,x_1$ from RT and K. In AC's finite Taylor comparison use the homogeneous instantaneous maximum row-sum $\beta(1+3|R|_{\max}^2)+(q_{s,r}/q_s)_+$ at each angular order. The strict and terminal $|R|_{\max}$ limits are $2.712,3.102$. In the radius ODE subtract $\tau[\|d_\phi\|+\beta(2(3.102)+.1)(.1)]$. Hence on $Z_N\le.1$ the AC commutators are absorbed and the radius always exceeds $.002\exp[-.038-.0271(2(3.102)+.1)(.1)]>.00189$. The higher-order reaction remainder is at most $\beta[3(3.102)(.1)+.1^2]Z_N$. The total finite-order bound is
$$
 Z_N\le.00941\exp[.850+.02522(1+3(2.712)^2)+.001878(1+3(3.102)^2)
                            +.0271(3(3.102)(.1)+.1^2)]<.043 .
$$
It closes the bootstrap in the same norm for every $N$. Thus the true $R_\pm$ are analytic in the strip $.00189$, with modulus $<3.15$. On $[c,r_*]$ recover $v$ by the true drift equation; at $c$ the modulus is $<3.15/.5337<5.91$. On the smaller strip $.0014$ the angular odd derivative costs $<.043/(.00189-.0014)<88$ and the complex drift slope costs at most $\beta[(3.15)^2+(3.102)^2]$. Backwards along a complex characteristic ending at width $.00133$, its imaginary part stays below $.00133 e^{.001878[(3.15)^2+(3.102)^2]}<.0014$. The full scalar mean coupling then gives $|v|<e^{.001878(1+3.15^2)}[5.91+.0063(1.247)(88)]<7$. As in AC the uniform holomorphic bounds and the real equations supply all ordinary limiting jets and negative-root continuation, with continuous parameter dependence in lower jets. In particular the actual ordinary trace is analytic on width $.00133$.

For the real raw error, on $[c,r_*]$ each characteristic and the odd difference from $Q$ has real sup $<.134 k$ and complex modulus $<6.4$ at width $.0014$ by AC and the preceding estimate. Three lines and Cauchy give each difference of first derivatives on the real axis $<e(.134k)\log[6.4/(.134k)]/.0014<.037$. Take $\rho=.00015$. Up to $r_*-\rho$ the ordinary even difference is bounded by $.134 k/\sqrt{49.16\rho}<.0000141$ on the terminal window. On the last $\rho$, bootstrap an even difference below $.00005$ and use the difference of the full scalar $v$ equations as in OT. The old true angular slopes are $<9.42$ by AC's $3.41$ angular difference plus the complete old finite slopes. The drift difference is at most $(\pi/8)\beta(2(3.101))(.134k)$ and $\gamma<1.26, |\beta|<.376, |m|<1.247$. The complete nontransport source has absolute value at most
$$
 9.42(\pi/8)(.376)(6.202)(.134k)
 +1.26(1.247)(.037)+1.26(.004k)(9.42)
 +.376(1+3.102^2)(.00005)+.376(6.202)(.134k)(7.01)<.059 .
$$
Thus $|\widehat v-v|<.0000141+\rho(.059)<.000023$ throughout, improving the bootstrap and proving the physical sign. On the strict interval $|\widehat Q-Q|<(.192+.121/.5337)|\kappa|$. Adding OT's original comparison gives the full negative raw $10^{-4}$ ball. The root errors against $Q_b$ satisfy $\varepsilon_1<2.86\,10^{-6},\ \varepsilon_2<.000078$. From (1), the exact mean, true normalized angle and flatness, the OT waist frame and position construction gives a single periodic isometric immersion up to this root.

## The complete signed phase after the planar waist change

For the trial path $Y=Q+\kappa h$ the combined integral of the two folded phase velocity increments is at most $[.156+.000028+6k]|\kappa|$, by K's comparison to both original measured NP trial fields and the integrated direct state/metric second derivative at $A=.192$. This phase evaluation does not require a solved trial. The subsequent difference from $Y$ to $\widehat Q$ costs in combined integrated sup at most
$$
 2[(\pi/8)(.02522(2\cdot1.92)(.121)+.001878(2\cdot3.101)(.134))
                                   +(.413+.00457)(.004)]|\kappa| .
$$
Here the two stated scaled radii include both $W$ and $W_Y$, so the square is accounted for in the two-state difference bound. In particular the total subsequent two-leg integral from $Q$ to $\widehat Q$ is $<.171|\kappa|$. Its combined angular derivative costs at most $4[x_1(.192)+.02522(2\cdot1.92)(.121)+.001878(2\cdot3.101)(.134)]|\kappa|<4.50|\kappa|$.

Use the velocity interpolation between $Q$ and $\widehat Q$ in the genuine off-constraint formula NPTRUE.5. The just-proved velocity and slope fees are smaller than the $.79,7.37$ fees used in K. Every Eulerian weight on that interpolation is within $190k$ of the base $\omega_Q$, its sup is $<1.34$, its odd part has sup $<.303$, and its odd primitive has sup $<.120$. The fixed trial first derivative at the base, paired against this weight, therefore differs from the original signed exact APHI derivative by at most $.00077(.156)+.000028+.000010149+190k(.157)$. The two-leg trial Taylor term costs $<1.34(6)k$ after division by $|\kappa|$.

It remains essential to account for the entire change $Z$ in this pairing; estimating its raw sup in every Fourier slot does not give the following fee. At the same metric the two velocity changes are, with the respective leg signs,
$$
       2\beta I(W_Y^t D Z)+\beta I(Z^t D Z)-\sigma\gamma_s q_s\mu .
$$
The linear drift term on a single leg pairs against $\omega$ by the primitive/mean identity. The dual vector is $-2\beta D W_Y I(P_{\rm odd}\omega)$, whose angular slope costs $2\beta[L_Y(.120)+R_Y(.303)]$ and mean costs $2\beta R_Y(.120)$. This uses the exact even parity of the scalar quadratic product. The quadratic term is bounded directly by $(\pi/8)\beta H^2$. Consequently the complete change divided by $|\kappa|$, for both legs including their orientation, is bounded in absolute value by
$$
 \begin{split}
 4\{&.02522[(3.706(.120)+1.92(.303))(.0115)+1.92(.120)(1.031)(.004)]\\
 +&.001878[(6.23(.120)+3.101(.303))(.0178)+3.101(.120)(.724)(.004)]\}\\
 &+2(1.34)(.413+.00457)(.004)
           +2(1.34)(\pi/8)(.0271)k <.00601 .
 \end{split}
$$
In particular the true average $\widehat O(\kappa)=\Pi(\mathcal H P_{\widehat Q}\mathcal H^{-1}-R_\star)$ has
$$
 {\,\widehat O(\kappa)-O(0)\over\kappa}>
 .038736784-.00077(.156)-.000028-.000010149
               -190k(.157)-1.34(6)k-.00601>.0321                     \tag{4}
$$
at every nonzero parameter in the interval. This signed result is for exactly the forward solution (1), including its freely changing true outer negative and turning data.

## Full rotation including all nonconstant frequencies

We transfer RT's rational-quadrature bound to this new entire return. Against the old finite $Q_b$, the two-leg velocity difference has integral $<1.717\,10^{-7}+.171k$. Thus flow difference at a common initial point has sup $X<1.845\,10^{-6}$. Its integrated first angular derivative difference is below $d_1=.000041$ by the true one-leg angular estimate above including $4B_S$. The logarithmic Jacobian changes by $D_J<d_1+19X<.000077$.

For the second angular velocity difference, first compare the genuine characteristics $\widehat R_\sigma$ at $q_s$ and $R_\sigma$ at $q$ on the strict interval. Their initial angular difference is $<.057|\kappa|$ from (1). Their amplitude difference is $<36|\kappa|$, by the actual trial, the strong $.121|\kappa|$ bound and the change $9.9(3.59)|\kappa|$ of weight on $v$. The differential equation for their first angular difference is exactly K's (7) with *forward* radial factor. Here $K_2<3300$ for the original true solution, its angular slope is $<5.26$, the total two-leg velocity difference is $<.171|\kappa|$, and its metric-logarithm radial derivative difference integrates to $<222|\kappa|$ (K). The drift derivative difference on one leg costs $<2.25|\kappa|$. The forward homogeneous gain for this angular equation is at most $e^{.850+.02522[1+3(2.712)^2+2(1.92)^2]}<5.05$. Therefore the maximum strict angular difference is below
$$
 5.05 k[.057+3300(.171)+5.26(6(2.712)(36)(.02522)+2.25+222)]<.083.
$$
The strict angular difference from $Q_b$ adds $.000448$. On the terminal use the already established $.037$ for this true/old-true difference and $.047$ from OT. The strict scaled state difference from $Q_b$ is below $7.17\,10^{-7}+k[1.031(.192)+.121+9.9(3.59)]<.000324$ and the terminal value costs $1.64\,10^{-6}+.134k$. As in RT, differentiation of the signed drift gives the complete second angular derivative integral
$$
 d_2\le4[.02522(1.92(.083+.000448)+3.704(.000324))
                    +.001878(3.101(.037+.047)+6.181(1.64\,10^{-6}+.134k))]<.0183 .
$$
Use the old finite third angular integral $810$ and the genuine chronology, $|\partial_x\log J_T-\partial_x\log J_{T,b}|\le1.078[d_2+810X+19D_J]$, as in RT. Its original $\mathcal H$ multipliers then yield for $w=\mathcal H P_{\widehat Q}\mathcal H^{-1}-R_\star$ the full bounds
$$
                 \|w\|_\infty<1.88\,10^{-6},\qquad
               \|w'\|_\infty<.000080,\qquad \|w''\|_\infty<.025 .
$$
For the third number use $e^{D_J+.80X}[1.078(d_2+810X+19D_J)
+1.078(151)X+1.078(.80)D_J]/.9836$. The exact same 331 target translates and positive trapezoid weights in RT.6--7 apply on the original circle $L=\pi/2$, giving a genuine increasing test lift with pointwise translation error from $\Omega_{15}+\widehat O(\kappa)$ less than
$$
              (.004875)^2(.025)/12+86(.000080)(1.88\,10^{-6})
                              <6.3\,10^{-8}.
$$
At $\kappa=\pm8.5\,10^{-6}$ the signed gap in (4) from the target average is at least $.0321(8.5\,10^{-6})-1.94\,10^{-7}>7.8\,10^{-8}$. Thus the complete true translation numbers bracket $\Omega_{15}$ strictly. The forward Cauchy solution from the explicit waist varies continuously, including up to the root by its uniform analytic bounds, so the translation number is continuous as in RT. At an interior parameter it equals the exact quadratic irrational target. The entire smooth orientation-preserving return is smoothly conjugate to the prescribed lift by the global Yoccoz theorem with exactly the hypotheses and normalization verified in RT. The current physical material chart is obtained by the actual $\Theta_0$; both the whole raw waist condition and the dynamical phase thus hold on this one solution.
