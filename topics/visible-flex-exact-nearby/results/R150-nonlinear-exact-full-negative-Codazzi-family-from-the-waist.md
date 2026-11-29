# R150. An exact full negative Codazzi Cauchy family from the physical waist to the true turning circle

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved.** At the actual fixed $\eta_0,\nu_*=\nu_0+\delta_*$, there are genuine reflected, full-frequency solutions of the nonlinear moving Codazzi equations from $0$ to the true $r_*$, with exact waist $u(0)=0$, $\langle v(0)\rangle=-a_0$. They are smooth in angle up to the turning circle and have their original one-sided radial equations there. For the central waist shape below and its stated perturbations, writing $Q_b=Q_0+\delta_* Z$ and $h=Q-Q_b$, the ordinary component-sup error is $<6.2\,10^{-6}$ on $[0,c]$, $c=.2333968743003$, and $<.016$ on all $[0,r_*]$. In particular $v<-.073$ everywhere. This is the actual solution of a nonlinear Cauchy problem on the entire negative core. Its root trace, negative physical phase and remaining world data have not been identified with those needed by the positive solution.

## Exact waist and the complete forcing of the comparison

Use [SP's proved family equation](R133-supplement-complete-primitive-and-mean-strict-propagation-to-the-waist.md), [its complete actual certificate](R133-supplement-actual-complete-primitive-and-mean-strict-propagation-to-the-waist.md), [RP](R144-supplement-full-off-constraint-principal-return-Hessian.md), [NF](R133-supplement-divergence-nonlinear-core-source-and-complete-finite193-receivers.md), [FN](R150-finite-selected-negative-newton-body-and-waist.md), [ASQ26](R149-supplement-correlated-base-to-selected-negative-Newton-response.md), and [the true root Cauchy certificate](R133-supplement-actual-full-real-large-root-Cauchy-energies.md). Here $Q_b$ is the genuine repaired continuous selected trial, not an exact solution. All norms of vector values below are ordinary Euclidean pointwise norms unless a component supremum is specified. The measure on the fourfold circle is normalized.

Let $m_b(0)=\langle v_b(0)\rangle$, and take the smooth initial data
$$
       u(0)=0,\qquad v(0)=v_b(0)-m_b(0)-a_0+p(\phi),
 \quad \langle p\rangle=0,\quad p\ {\rm real,\ even},\quad
 \|p\|_\infty\le10^{-9},\quad\|p_\phi\|_\infty\le10^{-6}.                 \tag{1}
$$
They keep the genuine even mean and the entire chosen even profile. The [actual original96 waist lifting](R133-supplement-actual-complete-original96-waist-lifting.md) bounds $\|u_b(0)\|_2<8.93\,10^{-26}$; this background component has no frequencies above 384. Thus $\|u_b(0)\|_\infty<1.3\,10^{-24}$ by signed Cauchy–Schwarz. The known raw waist mean is $-a_0+\alpha V_0$ with the exact $V_0=1270129564654771/158456325028528675187087900672$ in the [23-gate actual scalar](../notes/2026-11-13-R133-final-waist-amplitude-chart-rational.json); $|\alpha V_0|<6.2\,10^{-15}$. [SM.29](R144-supplement-mean-exact-compact-centres-on-the-selected-metric.md) adds less than $3.861\,10^{-18}+19\,10^{-10}$. Consequently the initial even change is $<3\,10^{-9}$ including $p$. The raw waist angular derivative costs $<4.005977960$ by [A.6](R133-supplement-exact-waist-grid-and-complete-canonical-alignment.md); the selected correction and $p_\phi$ together add $<2\,10^{-6}$. SM.23–24 and SM.29 give $v_b<-.0899$ everywhere.

The full two-row ordinary $f= (Q_b)_r-F(Q_b)$ on $[0,r_*]$ obeys
$$
               \|\,\sup_\phi |f(r,\phi)|\,\|_{L^2_r}<4.85\,10^{-8}.         \tag{2}
$$
Use FN's actual integrated raw row Wiener envelopes $4.848887794\,10^{-8}$; these bound the pointwise angular norm before the angular integral. Its separate base repair has ordinary pointwise-in-$r$ cost $6.462763\,10^{-15}$ and support through 96, so multiply that cost by $\sqrt{193}\sqrt{.239}$ to bound its $L^2_rL^\infty_\phi$ contribution. ASQ26.4 bounds $f-f_0$ on the identical fixed negative window by $7.59\,10^{-17}$ in $L^2_rL^2_\phi$. Multiply by $\sqrt{577}$ for its known full support through 288. The sum is below (2). These support factors concern the old forces alone. The continuous repair kills their original value jumps.

## Characteristic continuation of the nonlinear difference on the whole strict segment

Put $q=\sqrt{-K}$, $d=-\beta I(u_b^2-q^2v_b^2)$, $I=\partial_\phi^{-1}P_\perp$. Use the real principal field evaluated at the **new solution** for the transport of the difference. Its matrix is
$$
       -\beta I(S_Q)\mathrm{Id}+\langle v\rangle\gamma_{\rm rad}J(K),
 \qquad S_Q=u^2+Kv^2 .
$$
Its two eigenvectors in variables $(h_1,qh_2)$ are the fixed sum/difference vectors. In particular variation of the moving even mean changes the actual angular speed; it is not set to zero. Let
$$
 H(r)=\max_{\sigma,\phi}|h_1+\sigma qh_2|,\quad
 R_b=\sup_\phi|(u_b,qv_b)|,\quad L_b=\sup_\phi|(u_{b,\phi},qv_{b,\phi})| .
$$
On $[0,c]$ SP's full same-family actual data give
$$
 .5338<q<1.03,\quad R_b<1.912,\ L_b<3.704,\quad
 D=\|d_\phi\|_\infty<.423,\quad N_z=|\beta|L_bR_b/2<.509,\quad
 N_\gamma=\gamma_{\rm rad}L_b<3.844 .
$$
Also $|\beta|<2$, $\gamma_{\rm rad}<7$ by RP.5. Use $F_{\rm loc}$ from SP.16, bounding the larger of the two $\ell_i-d_\phi/2$. SP's forward complete-log variation bounds $\int_0^c(q_r/q)_+<.847$. Furthermore on every subinterval
$$
 \int F_{\rm loc}\le\log(1.415).
$$
Indeed SP.17's forward nonradial comparison matrix has lower right diagonal $\max(0,F_{\rm loc}+N_z)$ and nonnegative off-diagonals. The actual whole product's $(2,2)$ is $<1.415$; its second column bounds the scalar exponential for every shorter interval. These are estimates of known coefficient functions only. They do not assign a linearized propagator to a nonlinear unknown.

Here is the complete supremum estimate. Write $h=(h_1,h_2)$, $B_h=u_b h_1-q^2v_bh_2$, $S_h=h_1^2-q^2h_2^2$. Then $|(h_1,qh_2)|\le H$, $|B_h|\le R_b H$, $|S_h|\le H^2$. The local linear reaction in the variables $(h_1,qh_2)$ is the matrix with diagonal $\ell_1,\ell_2$ from SP.16 and skew off-diagonals $-q\ell,q\ell$, with $\ell=-2\beta u_bv_b$. In sum/difference variables the logarithmic maximum-row rate is bounded by $\max(\ell_1,\ell_2)+|q\ell|\le F_{\rm loc}+D/2+|\beta|R_b^2$. The radial weight adds $(q_r/2q)(p_\sigma-p_{-\sigma})$ to $p_\sigma=h_1+\sigma qh_2$, hence adds at most $(q_r/q)_+$. Each component is transported on a real circle characteristic of the new state. Evaluating the upper derivative of their joint absolute supremum therefore gives the same zero-order row bound.

The linear nonlocal forcing on the old angular derivative is the sum of the primitive of $2B_h$ and the changing mean speed. In the sum/difference coordinates it costs at most $[(\pi/2)\sqrt2 N_z+\sqrt2 N_\gamma]H$ using $\|I\|_{\infty\to\infty}\le\pi/8$, $\|(u_b+\sigma qv_b)_\phi\|\le\sqrt2 L_b$ and $q|\langle h_2\rangle|\le H$. After using the full new principal part on $h_\phi$, the entire nonlinear remainder is the primitive of $S_h$ acting on $(Q_b)_\phi$ and the reaction $-\beta[S_h Q_b+(2B_h+S_h)h]$. Their combined cost is at most
$$
 |\beta|\big[(\pi/8)\sqrt2 L_b+(2+\sqrt2)R_b+H\big]H^2<18H^2
 \quad(H\le .001).
$$
The old residual contributes at most $1.44\sup_\phi |f|$. On the bootstrap $H\le.001$, the full integrated linear factor is therefore at most
$$
 1.415\exp\!\left(.847+c[.423/2+2(1.912)^2+
                 (\pi/2)\sqrt2(.509)+\sqrt2(3.844)+.018]\right)<89 .
$$
By (1)–(2) this proves, including the endpoint and all intermediate radii,
$$
 H(r)<89[1.3\,10^{-24}+1.03(3\,10^{-9})
                  +1.44\sqrt{c}\,(4.85\,10^{-8})]<3.3\,10^{-6}.           \tag{3}
$$
This strictly improves the bootstrap. In particular both raw components are within $6.2\,10^{-6}$ on the entire strict interval.

We detail existence behind this estimate. Away from the root use $R_\sigma=u+\sigma qv$ as actual unknowns. Their exact system has real transport speeds $-\beta I(S_Q)-\sigma\gamma_{\rm rad}q\langle v\rangle$ in the convention of a right-hand-side angular derivative and reactions
$$
           -\beta S_Q R_\sigma-\beta R_{-\sigma}
                    +(q_r/2q)(R_\sigma-R_{-\sigma}),\qquad S_Q=R_+R_- .
                                                                            \tag{4}
$$
On every compact strict radial piece the integral/mean speeds are locally Lipschitz in the sup norm of these two functions and are spatially Lipschitz with constants depending only on their sup norms, because $\partial_\phi I=P_\perp$. A local construction freezes the speeds and reactions at the preceding iterate and integrates the scalar transported source on each of the two flows. On bounded $C^1$ profiles it preserves a common $C^1$ bound for short time by differentiating these scalar transport equations. Comparing successive iterates in $C^0$, the flow displacement costs the integral of the preceding sup difference times a bounded exponential of the spatial speed Lipschitz constant. The common profile slope multiplies this displacement. The resulting Volterra estimates give convergence (or a contraction on a shorter interval). Differentiating again gives equibounded higher angular jets for smooth data on successively shorter local intervals, and the differentiated equations identify the smooth classical limit. Real reflection follows by uniqueness. On a compact strict subinterval bounded $R_\sigma$ suffice for continuation: the first angular derivative equation is *linear* in the first angular derivatives since the speed derivative depends only on the amplitudes. At order $j$ the highest angular derivatives enter linearly with lower-jet sources; no radial derivative of a discontinuous enclosure is used. This gives the usual continuation on each actual smooth piece and exact continuous transmission at the original seams. It justifies the use of (3) up to $c$.

## The true turning circle without a singular reverse operation

In [E.3a](R133-supplement-full-real-large-root-Cauchy-two-source-windows.md), every positive-length integration row has either $K_r$ lower at least one and $S_i=0$, or $S_i=(1-\kappa_i)/[2k_i(r_--u_i)]>0$. The actual root certificate reports exactly zero additional fee on each of the first five radii, including $1/200$. The larger fixed interval for that radius contains $[c,r_*]$. Thus $K_r\ge1$ a.e. there and $q_r/q\le0$ on its open negative part. The same actual certificate gives $q^2>49.16(r_*-r)$ there from its full root-ratio lower $49.1638$. No global sign is assigned to $K_r$ on the larger radius $1/50$, whose nonmonotone fee is positive.

At $c$ the actual new amplitudes have maximum $<\sqrt2(1.912)+3.3\,10^{-6}<2.705$. In (4) the possibly singular term $(q_r/2q)(R_\sigma-R_{-\sigma})$ now has nonpositive logarithmic maximum-row rate. If the amplitude maximum is $A$, its forward increase costs at most $2(A+A^3)$. On the entire remaining length $\le1/200$, the bootstrap $A\le3.1$ improves to $2.705+2(3.1+3.1^3)/200<3.1$. This uses both signs together; an absolute value of the singular coefficient itself would not be integrable.

The first angular derivative has a useful actual uniform bound. On $[0,c]$ differentiate the new equation in its original moving variables. The derivative has the local reaction matrix of the *new* state and the extra diagonal $(-\beta I S_Q)_\phi$. The angular speed mean has zero spatial derivative. By (3), the new local diagonal differs from the old one by $<.0001$, $|2\beta u qv|<7.321$, and $\|(-\beta I S_Q)_\phi\|_\infty<.424$. For the diagonal-difference check expand $\ell_1,\ell_2$ as in SP.16 and use $|\beta|\,3(2R_bH+H^2)$. The initial maximum of $|\partial_\phi R_\sigma|$ is $<4.13$ by (1). The same transport comparison as for (3) now bounds that maximum at all strict radii by
$$
        4.13(1.415)\exp[.847+c(.423/2+.424+7.321+.0001)]<88.
$$
In the last $1/200$, $\|(-\beta I S_Q)_\phi\|_\infty\le4(3.1)^2$. Differentiating (4) costs an additional rate at most $2[1+3(3.1)^2]$; the singular term remains dissipative. The complete first derivative therefore stays below $148$. In particular $|u_\phi|<148$. At every higher angular order the same dissipative term acts on the highest two derivatives. The remaining coefficients at top order are bounded by the bounded amplitudes and first derivatives, and the other terms use only previously controlled angular derivatives. Integration and induction give uniform finite bounds through any fixed order for each smooth datum in (1). 

To recover **unweighted** $v$, its original equation is
$$
        v_r=-\beta I(S_Q)v_\phi-\gamma_{\rm rad}\langle v\rangle u_\phi
                                     +\beta(1-S_Q)v.                       \tag{5}
$$
This is a scalar real transport equation with a bounded angular-derivative source coefficient. Since $|\langle v\rangle|\le\|v\|_\infty$, Gronwall gives a finite uniform sup bound to the root. Differentiating (5) gives bounds inductively for all its unweighted angular derivatives, using one more already controlled derivative of $u$. The original two-row equations then bound the one-sided radial derivatives of every angular jet. The angular profiles have actual limits at $r_*$; taking the limit in the original equations supplies the left radial derivatives there. This argument never reconstructs the turning trace by division by $q(r_*)$. Continuous dependence for smooth waist families at fixed metric follows on compact strict intervals from the local construction. Bounded smooth sets of initial data have the same finite-order derivative bounds just obtained, hence uniform radial equicontinuity through the root for each lower jet. Approximation by compact strict intervals gives continuity up to (and of the trace at) $r_*$. In particular $p=t p_1$ gives a continuous one-parameter family for all $t$ obeying (1), on this one metric.

## An ordinary physical sign and comparison at the root itself

For $[c,r_*]$ the old whole-domain bounds $\|Q_b\|<7.000001$, $\|(Q_b)_\phi\|<6.000001$ and $q<1.03$ give $R_b<7.211,L_b<6.181$. One may compare the two amplitudes directly in (4), transporting their difference at the new exact speeds. On $H\le.001$ the growth rate, apart from the nonpositive radial term, is at most
$$
 2[1+R_b^2+(2R_b+.001)(\sqrt2R_b+.001)]
     +\sqrt2 L_b[(\pi/4)(2R_b+.001)+7]<561 .
$$
This is the difference of the scalar reactions and speeds, using $|\Delta S|\le(2R_b+H)H$ and $q|\Delta m|\le H$. Hence $H\le e^{561/200}[3.3\,10^{-6}+1.44\sqrt{1/200}(4.85\,10^{-8})]<5.5\,10^{-5}$. In particular, until $r=r_*-10^{-6}$ the unweighted even error is at most $5.5\,10^{-5}/\sqrt{49.16\,10^{-6}}<.00785$, and the odd error is everywhere $<5.5\,10^{-5}$.

On the very last length $10^{-6}$ subtract the old equation from (5), with the new true drift on $h_{2,\phi}$. Bootstrap $|h_2|\le.02$. Then $|m_{\rm new}|<7.021$, $|\partial_\phi h_1|<155$, $|\Delta m|\le.02$, $|\partial_\phi u_b|,|\partial_\phi v_b|<6.001$, $|\Delta S|<(2(7.211)+.001)(5.5\,10^{-5})<.0008$, and $|\Delta d|<(\pi/4)(.0008)$. The sum of absolute zero-order terms in this difference equation before the known $f_2$ is at most
$$
  6.001(\pi/4)(.0008)+7(7.021)(155)
       +7(.02)(6.001)+2[1+(3.1)^2](.02)+2(.0008)(7.001)<7630 .
$$
Along its actual characteristics, $\|h_2\|_\infty$ is thus $<.00785+.00763+10^{-3}(4.85\,10^{-8})<.016$. This improves the bootstrap and proves the asserted root bound. The complete even mean and the actual material-angle density remain negative and positive, respectively, as required for the physical change of variables. In particular the true even and odd root traces are determined by this nonlinear evolution; neither trace, nor its high part, is specified independently at $r_*$.

The interval, source and first-order data in this proof concern the one selected $\nu_*$, and the family in (1) is a change of waist shape with $\nu_*$ fixed. It does not identify $\nu_*$ with the parameter that would solve the remaining matched system. The phase of these newly solved negative states can differ from the old trial's conjugacy. Joining their actual turning traces to the positive branch, paying its complete high/low, physical Robin, height, phase, mean and shared world conditions, and improving the near-root $.016$ to the much smaller whole-family geometric threshold remain open. No reach or closed embedding is inferred here.
