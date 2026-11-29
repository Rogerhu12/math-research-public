# R150. An actual full-frequency cap-matched core trial at fixed physical curvature input

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved.** At the same fixed selected $\delta_*,\eta_0$, there is an explicit correction of the original moving cut which zeros the entire physical cap curvature mismatch, including its independent C mean and every odd B frequency. Its ordinary pointwise Euclidean displacement is $<2.28\,10^{-7}$. Its path keeps the original selected $\gamma_b$ exactly, so its far height, both tail metric choices and the strong parameter gate are those of the known selected input. Extending the corrected cut into a positive interior collar gives a continuous cap-matched trial. The extra distributed residual of such a lift is bounded explicitly in both the full angular $H^{-1}$ norm and the ordinary finite193 source norm. This constructs a trial with a paid interior defect, not a solution of the interior PDE.

Use [RA](R133-supplement-actual-radial-weighted-cap-and-complete-left-receivers.md), [W](R133-supplement-known-finite-cut-Wiener-angle-and-sharp-low-curvature-entry.md), [AR](R133-supplement-actual-cap-affine-height-and-single-integral-boundary-elimination.md), [M](R133-supplement-two-input-zero-width-cap-Phi-and-complete-inner-ports.md), [SCAP](R133-supplement-actual-selected-cap-and-complete-height-feedback-absorption.md), [FHC](R149-supplement-selected-far-height-feedback-through-the-true-physical-cut.md), [CH](R133-supplement-real-H1-physical-chart-remainder-and-complete-boundary-error.md), [the actual core scalar fees](R133-supplement-actual-selected-parameter-core-scalar-fees-and-collar-jets.md), [TH](R144-supplement-complete-low-norm-tame-Hessian-and-mean-preserving-smoothing.md) and [NF](R133-supplement-divergence-nonlinear-core-source-and-complete-finite193-receivers.md). No old integral or cap solve is rerun.

## Fix the correct input and match both physical fields

Write $Q_{\rm old}(r)=Q_0(r)+\delta_*Z(r)$, $Q_b=Q_{\rm old}(L)$ at $L=9/10$, and $(B_b,C_b)=\Psi(Q_b)$ in the original material normalization. Put $c_b=\langle C_b\rangle_\theta$, $\gamma_b=P_\perp(C_b-\widehat C)$. FHC.1 pays both SCAP.3 gates for this actual input. Use the actual selected height $f_b=F_Bw_{\gamma_b}$ and let $W_*=(B_*,C_*)$ denote the genuine physical cut trace from $\mathscr M(\gamma_b,f_b)$. The cap equation has $P_\perp C_*=P_\perp C_b$ identically. Define
$$
       b=B_*-B_b,\qquad a=\langle C_*\rangle_\theta-c_b .
$$
The first is a full odd function, the second a real scalar. RA.7 applies to this same point of the height ball, including all three completed posterior comparisons recorded there. RB's actual selected-to-reference physical component sum is $<10|\delta_*|$ (with equality zero at $\delta_*=0$); equivalently use AR.18–19 before the final 97 projection. For the C mean use the sharper W.1. Thus
$$
       \|b\|_\infty<2.977\,10^{-8},\qquad |a|<1.923\,10^{-8}.              \tag{1}
$$
Indeed $2.876221\,10^{-8}+10^{-9}<2.977\,10^{-8}$ and $1.921975\,10^{-8}+.065\,10^{-10}<1.923\,10^{-8}$. The parity giving zero B mean is the original reflection. Nothing sets the C mean defect to zero.

On $0\le t\le1$ keep the material phase and set
$$
 (B_t,C_t)=(B_b+tb,C_b+ta),\quad c_t=c_b+ta,\quad
 \Phi_t(\theta)=\theta+I_\theta(C_t/c_t-1),\quad\Theta_t=\Phi_t^{-1},
$$
$$
 Q_t=\left((B_t/C_t)\circ\Theta_t,\ (1/C_t)\circ\Theta_t\right).
                                                                            \tag{2}
$$
These maps use the true circle lifts, with physical mean of the periodic displacement fixed by $I$. M.12, or substitution of $d\phi=(C_t/c_t)d\theta$, gives $\langle v_t\rangle_\phi=1/c_t$, $\langle u_t\rangle_\phi=\langle B_t\rangle_\theta/c_t$, and $\langle\Theta_t-\mathrm{id}\rangle_\phi=0$. The normalized moving angle therefore is precisely $\Theta_t$. In particular
$$
 \Psi(Q_t)=(B_t,C_t),\qquad \gamma(Q_t)=\gamma_b,\qquad
 \Psi(Q_t)-W_*=-(1-t)(b,a).                                                \tag{3}
$$
The entire right curvature mismatch is zero at $t=1$, before taking any of the 97 rows. The input's strict high gate holds identically. All values use real angles. For this particular path $C_t$ is the known analytic $C_b$ plus a scalar; $B_*$ has the finite regularity of the current cap with the actual selected height from SCAP. The inverse in (2) requires neither a complex angle for $B_*$ nor a reset of a Euclidean frame. These identities are in the full curvature and moving coordinates.

## Small moving displacement on this entire physical path

The [saved complete cut scalar](../notes/selected_cut_shape_mean_ci/run-43715426316-1-selected-cut-shape-mean/actual-cut-shape-mean-conclusion.json) has the original signed mean $[-3.2072027190\ {\rm +/-}\ 4.13\,10^{-11}]$. The selected increment is $\delta_*\mu$ with $|\mu|<.003278096$ by W.3. Hence $3.207<|m_b|<3.208$. CH.1 gives $63/64<j_b<65/64$. Consequently $|1/C_b|\le3.208(65/64)<3.259$, $|1/C_t|<3.26$, $c_t<0$, $C_t<0$ and $1/|c_t|<3.209$, by (1). The inverse density of $\Phi_t$ costs less than $1.02$: indeed
$$
 \left|C_t/c_t-1\right|
  \le (|c_b|/|c_t|)\,\|1/(j_b\circ\Phi_b)-1\|_\infty<1.001/63 .
$$
In the angle difference use the cancellation of the entire constant addition:
$$
 \Phi_t-\Phi_b
   =-{t a\over c_t}\,I_\theta(C_b/c_b-1).
$$
Since the zero-mean primitive has $L^\infty$ operator bound $\pi/8$, the inverse-difference formula gives
$$
 \|\Theta_t-\Theta_b\|_\infty
 \le 1.02\,(\pi/8)\,3.209\,t|a|/63 <.023\,t|a|.                            \tag{4}
$$
The two old ratios before substitution are $u_b\circ\Phi_b$ and $v_b\circ\Phi_b$; each has derivative bounded by $(1/2)(64/63)<.52$ by CH.1. At fixed physical angle first subtract the two ratios in (2), then move the *old* function by (4). This order avoids any derivative of the new unknown odd trace in the size estimate. It gives
$$
 \begin{split}
 \|u_t-u_b\|_\infty
 &\le t[3.26(\|b\|_\infty+.02|a|)+.52(.023)|a|]<9.86\,10^{-8}t,\\
 \|v_t-v_b\|_\infty
 &\le t[(3.26)^2+.52(.023)]|a|<2.047\,10^{-7}t .
 \end{split}
$$
Adding the squares gives $\|Q_t-Q_b\|_{L^\infty_\phi(\ell^2)}<2.28\,10^{-7}t$ for $t>0$, with zero difference at $t=0$. The bounds with a factor $t$ are understood non-strictly at zero. In particular one can exactly pay the full affine cut without inferring the tiny scalar $H^1$ sufficient condition W.31 from a Euclidean state norm. The admissibility comes from (3).

## Place the actual corrected cut on the original core

Let $d=Q_1-Q_b$. For $0<\ell\le1/20$ define $\chi(r)=\max(0,1-(L-r)/\ell)$ for $0\le r\le L$. Take $Q_{\rm new}=Q_{\rm old}+\chi d$ on this interval, and the true cap moving readout for $(\gamma_b,f_b)$ on $[L,R]$. Both values agree at $L$ by (2)–(3) in the original angle and both physical means. At the inner end of the lifting collar the values agree exactly; the ramp is Lipschitz and has no distributional value jump. This leaves the entire negative/root region and the original waist state exactly as before. On the right the existing actual cap solves its own original equations with the selected far data. The extra *inner* residual, including the collar's affine, linear and nonlinear terms, is exactly
$$
       \Delta f=\chi'd-[F(Q_{\rm old}+\chi d)-F(Q_{\rm old})] .              \tag{5}
$$
The old core residual is still present and is added with its original sign. There is no invented zero condition on its even mean. Original independent jumps from any other input stay separate.

Here are explicit distributional and finite-ordinary bounds on (5). In the ordinary normalized Euclidean pair let $M=7.000001$. The original actual core fees bound $\|Q_0\|_{A^0}<7$, $\|Z\|_{A^0}<19$. Thus both $Q=Q_{\rm old}$ and $Q+\chi d$ have pointwise norm at most $M$. The intrinsic WLA head bounds recalled in TH.7 give $|\beta|\|D_K\|<B=4.730$, $\|C_\nu\|<G=13.862$ on $[0,L]$, with $C_\nu=\gamma_{\rm rad}J(K)$. On this fixed metric the full conservative field is
$$
 F(Q)=\partial_\phi[-\beta I(S_Q)Q+\langle v\rangle C_\nu Q]
     +\beta(-u,v)-\beta\langle S_Q\rangle Q,\qquad S_Q=Q^tD_KQ .
$$
For $h=\chi d$, subtract these expressions. The flux difference costs at most $P\|h\|_2$, the remaining ordinary difference at most $J\|h\|_2$, where
$$
 P=B[(\pi/8)M^2+M^2/2]+2GM<401,\qquad J=B(1+3M^2)<701.
$$
Indeed use $\|I S_Q\|_\infty\le(\pi/8)\|D_K\|M^2$, $\|I(S_{Q+h}-S_Q)\|_2\le(2\|D_K\|M/4)\|h\|_2$, and $|\langle h_2\rangle|\le\|h\|_2$. The mean reaction gives $M^2+2M^2$; none of it is a divergence. These facts hold pointwise on each original radial piece. Angular differentiation has $L^2\to H^{-1}$ norm one, and $\Pi_{96}\partial_\phi$ costs $384$ into moving ordinary $L^2$, including the independent even mean with weight one. With the original $dr$,
$$
 \begin{split}
 \|\Delta f\|_{L^2_rH^{-1}_\phi}
 &\le [\ell^{-1/2}+1102\sqrt{\ell/3}]\,(2.28\,10^{-7}),\\
 \|\Pi_{96}\Delta f\|_{L^2_rL^2_\phi}
 &\le [\ell^{-1/2}+154685\sqrt{\ell/3}]\,(2.28\,10^{-7}).                 \tag{6}
 \end{split}
$$
Here $384(401)+701=154685$. The true corrector is not projected before forming the nonlinear PDE. The projection occurs only on the source offered to the ordinary finite193 receiver.

For instance the *same* lift with $\ell=1/90000$ has full weak fee $<6.90\,10^{-5}$ and ordinary low fee $<1.37\,10^{-4}$. A different lift with $\ell=1/700$ gives full weak fee $<1.16\,10^{-5}$; its ordinary low fee is the second line of (6) with this same $\ell$. There is no entrywise minimum of costs of different trials. All signs in (5) remain available for a subsequent signed solver.

This construction zeros actual boundary values at this trial while moving their cost into a specific, localized distributed source and its changed linearization. The old base inverse cannot be reused at the new field without paying this change; a frozen original inverse instead takes (5) or an exact-subtraction equivalent with its sign. A full high ordinary estimate or a higher weak-to-strong return for this source needs further work. The trial has no asserted derivative matching from the left at $L$, no core PDE solution, no new phase or world closure, and no fixed-metric flex conclusion.
