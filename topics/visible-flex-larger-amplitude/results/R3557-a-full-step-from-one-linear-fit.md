# R3557. A full step from one linear fit

The following is a sufficient quantitative test, including a bound on how many successful refinements suffice. It does not prove availability of the fits.

Use R3553 and a continuous family of spatial $C^2$ ambient displacement fields $V_t$ along the old motion. Take both fields zero at the prescribed fixed clocks and require both to respect the symmetries. Keep $W_t$ zero at the two marked labels. For $0\le s\le1$ use
$$
 X_{t,s}=(X_t+sV_t)\circ(\Phi_t^s)^{-1}.
$$
All geometric checks and marked distance tests reduce to those on $X_t+sV_t$. In particular the pure material choice $V_t=0$ costs no geometric margin at any step.

Use uniform relative spectral norms on the fixed $G$ over the entire label and clock domain. Set
$$
 \begin{aligned}
 E&=g_t-G,\qquad L=2\operatorname{sym}((dX_t)^TdV_t),\qquad Q=(dV_t)^T dV_t,\\
 B&=\mathcal L_{W_t}G,\qquad R=E+L-B,\qquad K=\|B\|<1,\qquad
 J=\|\mathcal L_{W_t}B\|,\\
 C&=e^K\left(\|R\|+\|Q\|+\tfrac12 J e^K\right).
 \end{aligned}
$$
Here $J$ can be taken piecewise as in R3553. If
$$
 C/(1-K)<H<M_0=\|E\|,
$$
then the **true** price reaches $H$ for the first time at a step $s_*\in(0,1)$, and for every $0\le a<b\le s_*$ one has
$$
 M_a-M_b\ \ge\ (b-a)((1-K)H-C)>0.
$$

**Proof.** For each fixed clock, label and $G$-unit direction write
$$
 p_s=(g_t+sL+s^2Q)(u,u),\qquad
 a_s=((\Phi_t^s)^*G)(u,u),\qquad
 z_s=p_s/a_s-1.
$$
By the same change of variables $M_s=\max |z_s|$. In the scalar contractions below write $D_s=a_s-1-sB$. Then $|D_s'|\le sJe^K$, $|D_s|\le s^2Je^K/2$. The exact identity
$$
 p_s-a_s+(1-s)(p_s'-a_s')
 =R+(2s-s^2)Q-D_s-(1-s)D_s'
$$
gives an absolute bound by $Ce^{-K}$ since $s-s^2/2\le1/2$. In particular $M_1\le C$ by $a_s\ge e^{-K}$. The product rule gives
$$
 \left|z_s+(1-s)z_s'+(1-s)z_s a_s'/a_s\right|\le C .
$$
At a maximizing signed value $\sigma z_s=M_s$ and $s<1$,
$$
 \sigma z_s'\le -(M_s-C)/(1-s)+KM_s
$$
since $|a_s'/a_s|\le K$. The maximum is Lipschitz in $s$ by uniform derivative bounds. At each differentiability point of the maximum in $(0,1)$ its derivative equals that of any currently maximizing signed value, since their difference has a minimum there. While $M_s\ge H$, the displayed bound is at most $C-(1-K)H$. Continuity and integration prove the claim.

**Cumulative sufficient budgets.** Suppose a stage starts with $.01\cdot10^{-9}\le M_0\le .8\cdot10^{-9}$. For example, require
$$
 K\le2M_0,\qquad \|R\|\le .90 M_0,\qquad
 \|Q\|\le .005 M_0,\qquad J\le 10^8 M_0^2.
$$
Then $C/(1-K)<.946M_0$ using $e^K<1.000000002$. One can stop the step at $H=.946M_0$ with strict decrease throughout. If the same normalized budgets and the separate geometry checks hold anew whenever needed, at most 80 such steps suffice. Indeed $.946^5<.758$ and $.758^{16}<1/80$. For zero ambient cost $V_t=0$ the factor may be taken to be $.941$.

All stages use the same initial metric and the same time domain. To use these tests on refined representations, the quoted norms must include all interpolation, export and approximation errors on the continuous domain. A fit on a finite label set by itself gives none of these conclusions.

**An actual W13 step.** For the final straight interpolation of R3485 start with the R3469 degree-sixteen central bridge, the single 17-harmonic field of R3433 on piece 9, and the R3417, R3513 row 0 and R3373 insertions. This starts at parameter zero on the R3433 to R3477 segment of possible initial fields in R3505. Take $W_t=0$ and $V_t$ the displacement to the R3505 three-field correction on piece 9, zero everywhere else. In particular $Q=0$ off piece 9, so its R3505 bound applies to the whole step. The R3505 residue maxima before final allowances are below $.797102$ ppb. Even after $10^{-7}$ ppb arithmetic and $2\cdot10^{-9}$ ppb cutoff the final whole price is below $.79710211$ ppb since all other parts cost below $.700$. Here $R=E_1-Q$ where $E_1$ denotes the final Gram defect, and R3505 bounds $Q$ by $1.49\cdot10^{-8}$ ppb. Hence $C<.79710214$ ppb. The first hitting of $.7971022$ ppb exists since the starting price exceeds $.84530155045914$ ppb. Between **any** two steps up to this hitting the true decrease exceeds $5\cdot10^{-8}$ ppb times the step difference. This gives a continuous strictly decreasing family reaching the R3485 upper target, extending the guaranteed range past $.35$ by the R3505 lower witness at that fraction. It uses the very same interpolants and does not assert monotonicity beyond the hitting or count a second numerical refinement.
