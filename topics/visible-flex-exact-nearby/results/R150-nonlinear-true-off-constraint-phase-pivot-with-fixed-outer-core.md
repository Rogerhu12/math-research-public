# R150. A strictly positive genuine metric pivot for the off-constraint phase of the exact inner solution

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved.** Fix any actual analytic waist solution $Q$ through the full positive root collar from [NC](R150-nonlinear-exact-entire-root-collar-and-actual-129-port-quadratic-error.md). Fix its *entire* state, metric and frame for $r\ge b=9/50$. Vary the original design parameter by $\kappa$ below $b$ and solve the true negative equations backwards with unchanged terminal state at $b$. Let $\mathcal H$ be the original selected conjugacy, with its original constant, and put
$$
        O(\kappa)=\left\langle\mathcal H\circ P_{Q_\kappa,\nu_*+\kappa}
               \circ\mathcal H^{-1}-R_\star\right\rangle .
$$
These are the original two-folded moving-angle lifts. There is no conjugacy assumed at the new background, and $O$ is an ordinary spatial average of the complete unnormalized defect in this fixed conjugacy coordinate. We prove
$$
                  |O(0)|<1.94\,10^{-7},\qquad .0317<O'(0)<.0458.          \tag{1}
$$
The new derivative is for a genuine family of nonlinear solutions with the entire outer core and actual root/positive collar held fixed. Its waist odd trace is free in this column. The mean phase equation, the nonconstant conjugacy equation, all homogeneous waist/outer compensation, and the final fixed-metric family are not inferred from a pointwise derivative.

Put $Q_b=Q_0+\delta_*Z$. All comparisons below use the one fixed $\nu_*$ at $\kappa=0$. Use [OT](R150-nonlinear-full-ordinary-turning-trace-return-and-negative-annulus.md), [HM](R150-nonlinear-turning-root-curvature-mean-from-quarter-holonomy.md), [RP](R144-supplement-full-off-constraint-principal-return-Hessian.md), [NP](R147-supplement-independent-strict-nu-particular-and-signed-waist-column.md), [ASB](R147-supplement-actual-short-parameter-errors-and-refined-signed-borders.md), [PH](R147-supplement-exact-nonlocal-phase-and-height-parameter-ports.md), and [APHI](R147-supplement-actual-nonzero-phase-border-of-the-strict-parameter-particular.md). Smooth dependence for small real $\kappa$ follows directly on the compact strictly negative interval $[0,b]$ by real transport with the terminal value $Q(b)$: the separated characteristic speeds in $u\pm\sqrt{-K_{\nu_*+\kappa}}v$ and their angular Lipschitz bounds persist locally. Differentiating that integral equation with smooth data gives the linearized equation and uniqueness, with derivative terminal zero. On any bounded compact continuation piece the differentiated smooth angular jets solve their linear highest-order equations as in the negative Cauchy theorem; a finite subcover of the known solution gives a parameter neighbourhood of all $[0,b]$. The intrinsic perturbation is compactly supported on $C=[1/20,b]$ with its true seam jets. Thus $Z_Q=\partial_\kappa Q_\kappa|_0$ solves the true strict zero-terminal particular, and vanishes above $b$. The frame can be initialized at the unchanged exterior in its one existing world. No alteration of $Q(b)$ or the exterior data is implicit in this direction.

## Actual size of the original averaged defect

Write $\mu=m-m_b$, $m=\langle v\rangle$, $S=u^2-q^2v^2$, $c_s=\gamma q$, and $f_b=(Q_b)_r-F(Q_b)$. The complete mean equation gives exactly
$$
     \mu'=\beta(1-\langle S\rangle)\mu
            -\beta\langle S-S_b\rangle m_b-\langle(f_b)_2\rangle .
$$
The original waist fee has $|\mu(0)|<1.91\,10^{-9}$. At the strict cut $c=2333968743003/10^{13}$, HM gives $\int_0^c\beta=\log(a(c)/a(0))<.02522$ with $\beta\ge0$. On this strict interval $|S|<(1.9121)^2$, $|\Delta S|<(2(1.912)+7.17\,10^{-7})7.17\,10^{-7}$ by OT. The forced old mean has $|m_b|<1.204$, by its scalar equation, old waist upper $1.069$ and $\int|f_b|\le\sqrt c(4.85\,10^{-8})$. Thus
$$
 |\mu|<e^{(1+1.9121^2).02522}
  [1.91\,10^{-9}+.02522(1.204)(2(1.912)+7.17\,10^{-7})7.17\,10^{-7}
                         +\sqrt c(4.85\,10^{-8})]<1.225\,10^{-7}.
$$
On $[c,r_*]$, the actual full-family [E.1 angular speed](R133-supplement-actual-full-real-large-root-Cauchy-energies.md) is $\gamma|m_b|<1.253802$. The true cut mean has $|m(c)|>1.1172$ by SP's actual cut lower and OT.1. Hence the terminal true scalar equation gives $|m|\ge1.1172e^{-.005(2)(1+3.1^2)}$, and $|m_b|\ge |m|-5.4\,10^{-5}$. It follows that $\gamma<1.26$ on this whole segment. With HM's $\xi<.298$, $\int_c^{r_*}\beta<.001878$. Use $|m_b|<1.246055$, $|\Delta S|<6.2(1.64\,10^{-6})$ and the same mean equation to obtain $|\mu|<1.54\,10^{-7}$ there. On the strict segment $\int\gamma q=\int d\xi/(a^2q)<.251/[1.06868^2(.5338)]<.412$. Finally $\|\Delta d\|\le(\pi/8)\beta\|\Delta S\|$ with the real primitive norm. The whole folded flow difference therefore costs at most
$$
 2e^{.074}\left[
 \frac\pi8\big(.02522(2(1.912)+7.17\,10^{-7})7.17\,10^{-7}
             +.001878(6.2)(1.64\,10^{-6})\big)
       +.412(1.225\,10^{-7})+.005(1.26)(.724)(1.54\,10^{-7})\right].
$$
Here Gronwall uses the known old angular Lipschitz integral. Multiplication by $\|\mathcal H'\|_\infty<33/32$ gives the first bound in (1) since the original conjugacy residual vanishes at $Q_b$. This step propagates the independent scalar mean rather than replacing it by the largest raw state error at every radius.

## Weak transfer of the true metric particular in divergence form

Let $e=Z_Q-h^a$, where $h^a$ is the unchanged original smooth NP trial. Its whole $H_0=\int_0^b\|h^a\|_2 dr<.006177$ is the copied $0.00617633057618903\ldots$ in the [actual APHI receipt](../notes/strict_nu_phase_ci/run-45915169627-1/actual-strict-nu-phase.json). ASB bounds its selected-background residual in $L^1_rH^{-1}_\phi$ by $1.478429\,10^{-7}$. The unprojected reflected two-row equation, including the true mean, has the exact form
$$
 \begin{split}
 F(Q)&=\partial_\phi G(Q)+R(Q),\\
 G(Q)&=-\beta I(Q^tD Q)Q+\gamma\langle v\rangle JQ,\qquad D=\operatorname{diag}(1,K),\\
 R(Q)&=\beta(-u,v)-\beta\langle Q^tD Q\rangle Q .
 \end{split}                                                               \tag{2}
$$
Thus differences of its full differential cost no unknown angular derivative in $H^{-1}$. On $[0,b]$, $|Q-Q_b|<\epsilon=1.345\,10^{-6}$ in Euclidean pointwise norm by OT. Both state norms are below $M=3.59$. Use $B=2.122$ for $|\beta|\|D\|$, $G_0=7(1.061)$ for $\|\gamma J\|$, and the actual RP metric derivative bounds $\|\partial_\nu(\gamma J)\|<24,\ |\beta K_\nu|<4$ on $C$.

The $L^2\to L^2$ norm of $DG(Q)-DG(Q_b)$ is at most $[(\pi/4+1)BM+2G_0]\epsilon$. Indeed the change of $-\beta I(S)$ costs $(\pi/4)BM\epsilon$ on the unmultiplied perturbation. The two changes in $-2\beta QI(Q^tDh)$ together cost $BM\epsilon\|h\|_2$ using $\|I\|_{2\to2}\le1/4$; the two changed mean terms each cost $G_0\epsilon\|h\|_2$. The lower reaction differential costs $6BM\epsilon\|h\|_2$. Their sum is $<75\epsilon\|h\|_2$ in $H^{-1}$. For the direct metric source the change of $-\beta K_\nu I(v^2)Q$ costs $3(\pi/8)4M^2\epsilon$, that of $m\partial_\nu(\gamma J)Q$ costs $2(24)M\epsilon$, and that of $-\beta K_\nu\langle v^2\rangle Q$ costs $3(4)M^2\epsilon$. Their sum is $<388\epsilon$ in $H^{-1}$ and is exactly zero off $C$. These estimates use the inhomogeneous physical Sobolev weight, for which both $\partial_\phi:L^2\to H^{-1}$ and the undifferentiated inclusion have norm at most one. The entire zero-terminal true error source therefore has bound
$$
    S_e<1.479\,10^{-7}+\epsilon[75(.006177)+388(.13)]<6.862\,10^{-5}.       \tag{3}
$$

We include a short same-metric weak receiver at $Q$; an old propagator at $Q_b$ is not silently substituted. On $[0,b]$ the SP.9 scaled envelopes of $Q$ differ in the increasing direction by at most $\Delta R=7.17\,10^{-7},\ \Delta L=.02814$, and its $D_0=\|d_\phi\|$ changes by $<.00002$ by OT. The reverse local SP.16 comparison rate at the new state can use the old upper plus $.00012$ by OT's diagonal expansion and the half-drift change. In SP.17 bound each new nonradial entry by its old nonnegative entry plus a nonnegative matrix of Euclidean norm $<1.25$. For explicit arithmetic, with $b_\beta\le2$, $\Delta(RL)\le1.912\Delta L+3.704\Delta R+\Delta R\Delta L<.05382$. The increments in $A_1,B_1,N_z,N_\gamma$ are $<.646,.431,.054,.197$. In $N_y=2b_\beta[L R+L^2/4]$ the increment is $<.426$. Entrywise upper increments can therefore be $.269,.091,1.073,.055$ in row order; their Frobenius norm is $<1.25$. Original chronological products for any shorter reverse subinterval have norm $<2.2$: their entries are bounded by the full old nonradial product, whose actual four entries are bounded by $1.462,.276,1.056,1.164$. This follows by nonnegativity and diagonals at least one. Duhamel for the changed nonradial comparison thus gives gain $2.2e^{.18(2.2)(1.25)}$. Here the Duhamel perturbation *does* include the old gain in its exponent. The radial coefficient is common and scalar; its actual short reverse cost is $<.578$ by ASB. Undoing SP.15 costs $1/.5338$ and SP.33's source insertion costs at most $(\sqrt{17}/4)1.03\sqrt{1.03}$. Allowing the small local-rate change once more as a harmless positive overestimate, the complete receiver is bounded by
$
  2.2\,\exp[.18(2.2)(1.25)]\,\exp[.578+.18(.00012)]\,
                 \frac{1}{.5338}\frac{\sqrt{17}}4(1.03)\sqrt{1.03}
                <12.986<14 .
$
Here $.578$ is the accumulated logarithmic radial cost, before exponentiation. The local $.00012$ was also allowed when forming the upper increments of the nonradial entries. Consequently
$$
 \sup_{[0,b]} \big(\|Ie\|_2^2+|\Pi e|^2\big)^{1/2}<14S_e<.000961 .         \tag{4}
$$
All norms of pairs include both components and their actual scalar means. This receiver uses the true signed local comparison and the true moving state in the principal transports.

## Off-constraint folded row, including its terminal Jacobian

Let $X_t,J_t=\partial_xX_t$ denote the original entire folded flow RP.6 on $0\le t\le T_0=2r_*$. For fixed Eulerian $\phi$, write $x=X_t^{-1}(\phi)$. Differentiation of $O$ gives the complete weight on $\dot V$,
$$
      \omega_Q(t,\phi)=
        \mathcal H'(x)\mathcal H'(P_Q(x))
                            \frac{J_{T_0}(x)}{J_t(x)^2}.                    \tag{5}
$$
Indeed the normalized average initially has density $\mathcal H'(x)dx$; the terminal map contributes $\mathcal H'(P_Q)$ and $D P_Q=J_{T_0}\int\dot V(t,X_t)/J_t\,dt$; the Eulerian change adds the second inverse $J_t$. On the second leg $\dot V=-\dot F_-$ as in RP.6. At $Q_b$ the exact conjugacy makes the terminal product $\mathcal H'(P_b)J_{T_0}=\mathcal H'(x)$; thus this is precisely the selected PH/APHI row, including its original normalized average. At $Q$ identity (5) is used in full.

The folded integral $\int\|\Delta V_\phi\|<.00002$ follows from $2(.239)4(6.2)(1.64\,10^{-6})$, and RP.11 bounds the old first/second angular integrals by $.074,19$. The old and new Jacobians lie in $[e^{-.07402},e^{.07402}]$. For all partial times the flow difference at fixed initial point is $<3.9\,10^{-6}$ by OT. Comparing the logarithms of the two Jacobians at the same initial point costs $<.00002+19(3.9\,10^{-6})<.000095$. The change in initial point for the same Eulerian angle is $<4.21\,10^{-6}$. Since $|\partial_x\log J_{t,b}|\le19e^{.074}$, the resulting total logarithmic Jacobian difference is $<.000182$, also at terminal time. The terminal arguments in $\mathcal H'$ then differ by $<8.45\,10^{-6}$. The old derivative strip bound $\|\mathcal H'\|_{A_{1/128}}<33/32$ includes constant one, hence $\|\mathcal H''/\mathcal H'\|_\infty\le(128/e)(1/32)/(31/32)<1.53$. Formula (5) now gives
$$
     .74<\omega_Q,\omega_b<1.34,\qquad
       \|\omega_Q-\omega_b\|_\infty<.00077,\qquad
       \|P_{\rm odd}\omega_Q\|_\infty\le .30 .                             \tag{6}
$$
For the first inequality use $(31/32)^2e^{-3(.07402)}$ and $(33/32)^2e^{3(.07402)}$; for the second use the logarithmic bound $3(.000182)+1.53(4.21+8.45)10^{-6}$ and the first inequality.

For a reflected error $e$ in (4), the angular integrand $D_QF_\sigma[e]=2\beta I(Q^t D e)-\sigma\gamma q\Pi e_2$ pairs with a weight $\omega$ satisfying (6). Its full dual vector is $\ell=-2\beta DQ\, I(P_{\rm odd}\omega)-\sigma\gamma q(\Pi\omega)(0,1)$, because $Q^tDe$ is even. The primitive of the odd weight has sup $<.118$ and derivative sup $\le.30$. Hence
$$
 \|\ell_\phi\|_2\le4[1.061(3.704+.02814)(.118)/.5338+
                                      1.061 M(.30)],\qquad
 |\Pi\ell|\le4(1.061)M(.118)+1.34(7)(1.03).
$$
The identity $\langle\ell,e\rangle=-\langle\ell_\phi,Ie\rangle+(\Pi\ell)\cdot(\Pi e)$ thus bounds the *entire two-leg* state error contribution by $7.04(.000961)$, using length $2b=.36$. Regularity of the weight's derivative is not needed in this weak pairing.

Finally both actual selected trial-field integrals (without weights) sum to $<.156$ in $L^1_rL^\infty_\phi$, by the [PHI.1--5 whole-field definition](R147-supplement-first-signed-nonlocal-phase-pairing-of-the-strict-parameter-column.md) and APHI's two actual same-trial uppers $.077616320$ and $1.577727\,10^{-8}$ on one leg, with reflection on the other. Replacing its weight costs $<.00077(.156)$. At unchanged trial $h^a$ the complete field changes by at most $2B c_I\epsilon\|h^a\|_2$ in its state part, $c_I<1/2$, and by $[(\pi/8)4(2M)+47]\epsilon$ in its direct metric part on $C$, using RP.13. The mean-speed variation inside $D_QF[h^a]$ depends only on $h^a$ and the unchanged metric; the direct $c_\nu\Delta m$ term is included in the 47. Both legs and their weights give a total trial-field fee at most $2(1.34)\epsilon[2B(1/2)(.006177)+((\pi/8)4(2M)+47)(.13)]<.000028$. The original selected true-to-trial phase fee is $<1.014851\,10^{-5}$ by PH.15. Therefore the change from the original selected actual APHI phase derivative is less than
$$
                 7.04(.000961)+.00077(.156)+.000028+.000010149<.00693 .
$$
Combining with $.038736784<c_b<.038768096$ proves the derivative claim in (1). This control differentiates a genuine fixed-exterior nonlinear branch and a specified off-constraint scalar; it neither assumes the new return is conjugate nor selects a parameter solving the entire phase equation. In particular the integrated base-value upper in (1) cannot be divided by this one-point derivative and called an actual finite parameter change.
