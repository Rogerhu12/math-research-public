# R150. Actual cap B/C means and unscreened span at the second selected variation

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved.** The SCAP selected full physical cap map is $C^2$ on the strict $H^{8193}$ interior into its original complete output spaces through order 470. In the low Hilbert output, its second derivative differs from the actual fixed-far-height curvature-input Hessian evaluated at the same cap point by at most $2^{-8754350}$ per normalized physical $L^2\times A^0$ direction pair. This is a bound on the complete joint output, including both physical cap means, the long holonomy mean, the unscreened mean-height span and the coordinate primitive.

Use [SCAP](R133-supplement-actual-selected-cap-and-complete-height-feedback-absorption.md), [M](R133-supplement-two-input-zero-width-cap-Phi-and-complete-inner-ports.md), [HL](R144-supplement-complete-L2-parameter-forcing-and-actual-second-seed-response.md), [KNJ](R150-nonlinear-selected-small-ordinary-Jacobian.md), and [the full mixed forcing](R150-nonlinear-full-mixed-selected-forcing-and-B-height.md), denoted MF. Coordinates are $G=\gamma/r_\gamma$, $U=|D_\theta|^2 f_B/r_B$, $r_\gamma=10^{-9}$ and $r_B=2^{-60}$. Write $Z(G)=(G,U(G))$ and $M(Z)$ for M's complete output normalized exactly as M.7 and M.11. The actual nonmean far height is $f_B=F_Bw_G$ with the same installation scale $s_B$; the known cap centre and its old Green operator are unchanged.

## 1. The full second variation and its small height-dependent part

Take strong directions $e,v$ with $\|e\|_2,\|v\|_{A^0}\le1$. The old bound $\|Z(G)\|_{\mathcal E}\le1/128+2^{-10}<1/16$ holds at every selected value. Hilbert directions in **either** input species obey $\|DM(Z)\|_{\mathcal E_0^H\to\mathcal O_0^H}<2^{21}$ by HL.5–7/SCAP.9. Marking one Hilbert slot and one Wiener slot in M.16 gives
$$
 \|D^2 M(Z)[h,k]\|_{\mathcal O_0^H}
 \le 2^{25}\|h\|_{\mathcal E_0^H}\|k\|_{\mathcal E}.
$$
Indeed the complete signed lag kernel has $\ell^1$ norm $<2^{17}$ and the mixed degree sum is $2\sum_{n\ge2}n(n-1)4^n(1/16)^{n-2}=4096/27<2^8$. Both species have already been summed in the direct-sum norm; each output coefficient is estimated in its full radial supremum before the Hilbert norm. This retains the zero mode as well.

KNJ and the graph trace give $\|U_e\|_2\le2^{60-440-40154782}\|e\|_2$ and $\|U_v\|_{A^0}\le 2^{61-440-40154782}\|v\|_2$, using $\||D|^2 f\|_{A^0}\le2\|f\|_{H^3}$. Write $\beta=2^{-40155161}$ for the wider coefficient. The two first derivatives are source outputs at the same physical cap. MF gives $\|U_{ev}\|_2<2^{60-8754440}=2^{-8754380}$ on the normalized pair. The exact composed Hessian is
$$
 D^2 M_{\rm sel}[e,v]
 =D^2 M(Z)[(e,U_e),(v,U_v)] +DM(Z)[(0,U_{ev})].
$$
It follows that, on this entire physical module,
$$
 \|D^2 M_{\rm sel}[e,v]-D^2 M(Z)[(e,0),(v,0)]\|_{\mathcal O_0^H}
 \le 2^{25}(2\beta+\beta^2)+2^{21-8754380}<2^{-8754350}.                  \tag{1}
$$
The comparison Hessian is at $(G,U(G))$, not at $(0,0)$ or the cached $K_0$. In particular the complete normalized Hessian costs $<2^{26}$. Density extends these low bounds to $L^2\times A^0$ and by symmetry to the exchanged slots while keeping the nonlinear input domain fixed.

Restoring units in (1) multiplies its right side by $\rho=3\cdot10^{-6}$ for the B/C curvature pair on the whole cap, $r_f$ for $|D|^2 f_*$, $r_Z$ for the true C-small-root parameter, $\kappa_*$ for the long mean and $a_Rw_R\kappa_*$ for the long mean-height span. Each of $D_\theta(p-\hat p),m-\hat m,\bar u-\widehat{\bar u},A-\hat A$ and the pair of physical ratios has its respective M.11 factor $32\rho,64\rho,64\rho,4\rho,64\rho$. For derivatives with respect to two unnormalized curvature inputs additionally multiply by $r_\gamma^{-2}$. A physical adjacent-end height $s_R f_*$ carries $s_R$. No attenuation factor is assigned to the long mean-height span.

## 2. Finite-Sobolev one-high estimate and the exact mean rows

For integers $0\le q\le470$ set $J_q=1+\|Z(G)\|_{\mathcal E_q}$, $C_q=2^{112(q+32)+18432}$. For strong directions of arbitrary size let $z_e=(e,U_e)$ and $z_{ev}=(0,U_{ev})$. The complete one-high formula is
$$
 \|D^2M_{\rm sel}[e,v]\|_{\mathcal O_q}\le
 2C_q\big(\|z_e\|_{\mathcal E}\|z_v\|_{\mathcal E_q}
     +\|z_v\|_{\mathcal E}\|z_e\|_{\mathcal E_q}
     +2J_q\|z_e\|_{\mathcal E}\|z_v\|_{\mathcal E}\big)
 + C_q(\|z_{ev}\|_{\mathcal E_q}+J_q\|z_{ev}\|_{\mathcal E}).
                                                                            \tag{2}
$$
The actual $D^2M$ exists by normal convergence of the twice marked mixed series M.16–20 on the low domain, with the one high norm placed on one slot only. Take the diagonal derivative limit in M.22 and polarize after separately normalizing by the two low norms to get the first line of (2). M.21 gives its last summand. The selected input $Z$ is $C^2$ into $\mathcal E_q$ on the strong interior by MF and the physical trace. This proves the stated $C^2$ composition there, rather than merely a one-point quadratic remainder.

All quantities in (2) have explicit directional costs. For $q\le470$,
$\|z_e\|_\mathcal E\le\|e\|_{A^0}+\beta\|e\|_2$ and
$\|z_e\|_{\mathcal E_q}\le\|e\|_{H^q}+2^{-380}2^{t_{\max(20,q-1)}}\|e\|_2$, with KNJ's interpolation exponent $t_s$ (and similarly for $v$). Put $P=\|e\|_2\|v\|_{A^0}$ or its slot-interchanged value. Then $\|z_{ev}\|_\mathcal E\le2^{-8754379}P$, and
$$
 \|z_{ev}\|_{\mathcal E_q}\le P
 \begin{cases}
  2^{-8754380},&q\le21,\\
 2^{-380}(2^{1+16777216-15321000}+2^{1+71303172-25532000}),&22\le q\le470 .
 \end{cases}
$$
Indeed $H^{q+2}$ fits $H^{472}$ precisely through 470; we used the same $2^{-440}$ graph trace and $2^{60}$ physical normalization once each. No high background factor in (2) is discarded.

At the actual fixed cut $c_0=\langle C\rangle$, $B_0=\langle B\rangle$, $j=C/c_0$, $p=I_\theta(j-1)$, $m=1/c_0$ and $\bar u=B_0/c_0$. Denote true selected derivatives by subscripts. The complete second rows are
$$
 (c_0)_{ev}=\langle C_{ev}\rangle,\quad
 j_{ev}=(C_{ev}-j(c_0)_{ev}-j_e(c_0)_v-j_v(c_0)_e)/c_0,\quad p_{ev}=I_\theta j_{ev},
$$
$$
 m_{ev}=2(c_0)_e(c_0)_v/c_0^3-(c_0)_{ev}/c_0^2,\qquad
 \bar u_{ev}=\{(B_0)_{ev}-\bar u(c_0)_{ev}-\bar u_e(c_0)_v-\bar u_v(c_0)_e\}/c_0 .
$$
These follow by differentiating the exact products $jc_0=C$, $mc_0=1$, $\bar u c_0=B_0$. The $j_{ev}$ input has zero physical mean. Real angular parity can force $B_0=0$ on the selected sector; the underlying row is always $B_0(r)=a(R)^2a(r)^{-2}B_0(R)$ with its actual nonlinear right-hand side in SCAP.10. The defining $C_{\ne0}(L)-\widehat C_{\ne0}(L)=\gamma$ has second derivative zero. Its independent C-mean readout is retained. The unscreened span in M.7 is an actual integrated scalar output; adding the single independent height $\lambda$ is affine, giving zero second derivative for that additive coordinate. If $\lambda$ is selected by external matching its second derivative is a separate input. The physical coordinate primitive above does not determine an independent Euclidean world position. The remaining core and world equations must still be solved on the same state.
