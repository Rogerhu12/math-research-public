# Critical momentum-to-height transfer on both actual moderate media

On either R540 double lock let $T_{12}$ take zero southern height and arbitrary material $L^2$ momentum to northern height. The complete estimate on the threefold circle, with all intermediate orders, is $\|T_{12}\|_{2\to2}<108227$. This includes the mean and both reflection sectors. The input and output norms use physical $d\theta/(2\pi)$.

Write $t=\epsilon(\tau-\tau_e)$ inward from either root, up to the same dyadic section $\tau_m=5.45176731631273$. Orient momentum accordingly. Put $\kappa=-k$, $A=1/a$, $D_t=\partial_t+c\partial_\theta$ for the physical drift $c$. The R518 Hamiltonian is
$$
D_ty=ap,\qquad p_t+(cp-\kappa D y_\theta)_\theta=-Vy .
$$
Use $z=\langle p\rangle$, $\phi_\theta=p-z$. With $I=\partial_\theta^{-1}$ on mean-zero functions, fix the primitive's constant by
$$
D_t\phi=\kappa D y_\theta-cz-I(Vy-\langle Vy\rangle),\qquad z'=-\langle Vy\rangle .
$$
Differentiation recovers the momentum equation. This choice also works outside the reflection-even sector. Let $g_A=D_t\log A+c_\theta$, $g_D=D_t\log D-c_\theta$. If $J$ is the drift Jacobian then $QJ=Q_e\exp\int\mathcal H$, $\mathcal H=\epsilon(uS/C+p_bF/(CW))$ for the background field. Hence $g_A=\mathcal H-\epsilon u-D_t\log W$ and $g_D=-\mathcal H-\epsilon u-D_t\log W$. The code uses the full trial residual in these relations.

For the two squared energies
$$
E_1^2=\langle D y_\theta^2+a p^2/\kappa+A y^2\rangle,\qquad
E_0^2=\langle A y^2+\phi^2/(\kappa D)\rangle+z^2/\kappa ,
$$
all spatial principal terms cancel by integration by parts. The diagonal rates for $E_1^2$ are $g_D,-g_A-(\log\kappa)',g_A$; those for $E_0^2$ are $g_A,-g_D-(\log\kappa)',-(\log\kappa)'$. After symmetric normalization the strong cross rate is $\sqrt\kappa |1-aV/\kappa|$. The weak rates for the three pairs are bounded by $\sup\sqrt{a\kappa}|1-V/\kappa|$, $\sup(|V|\sqrt a)\sup D^{-1/2}/(3\sqrt\kappa)$ and $\sup |c|/\sqrt D$. Here $\|I\|_{2\to2}=1/3$ on the threefold mean-zero sector. Use the maximum row sum of the symmetric bounds, including both off-shell contributions. In particular the spatial suprema around $I$ must be separate. The adverse logarithmic rate near either simple root is zero. The checker integrates its positive part by the endpoint logarithm on sign-definite cells and by enclosures on the others, adding .035347 on the northern perturbation support. For either subinterval the gains in $E_1,E_0$ are bounded respectively by $(13.27,18.36)$ south and $(2.861,3.273)$ north.

For input supported in $n\le |k|<2n$, $n=3\cdot 2^j$, let $X$ be the actual drift from the turn, $\ell=.04(3/n)^{2/3}$, and subtract the trial $(0,\chi X_*P)$ from the exact wave. Here $X_*$ pushes a density forward and $\chi$ is one until $\ell/2$, linear to zero at $\ell$, then zero. The discrepancy has zero initial height and momentum. Its sources have magnitudes $a\chi X_*P$ and $|\chi'| X_*P$. The reciprocal-curvature forcing is integrated exactly using $\int|\chi'|t^{-1/2}dt<1.172/\sqrt\ell$. Write $a/J\le A_+$, $D_-\le D/J\le D_+$, $|\partial_x(a/J)|\le A_x$, $\kappa\ge m t$ for $t\le t_0=.04$, where $x$ is the incident material coordinate. The derivative uses the full identity for $QJ$, including $\int\partial_\theta\mathcal H\,J$. Before applying the appropriate gain and the middle-section norm conversion the strong and weak costs per $\|P\|_2$ are bounded by
$$
\begin{aligned}
2^{j/3}\,[t_0\{\sqrt{D_+}(A_x+6A_+)+\sqrt{A_+}\}
 +1.172\sqrt{A_+/(m t_0)}],\\
2^{-2j/3}\,[t_0\sqrt{A_+}+1.172/(3\sqrt{D_-m t_0})].
\end{aligned}
$$
For the weak source take the primitive $(IP)\circ X^{-1}$ with its available additive constant. At the mean replace the second summand's $1/(3\sqrt{D_-})$ by $1$ and add $1.172\sup|c|\sqrt{t_0/(m\inf D)}$ from $X^{-1}-\theta$. The strong mean estimate deletes $6A_+$. These are estimates for smooth data up to the turn by the regular Cauchy equation and then for all incident data by density.

The middle-section $H^1\times L^2$ conversion factor is $\sqrt{\max(\sup a,\sup D^{-1},\sup\kappa/a)}$. Its $L^2\times H^{-1}$ counterpart is $\sqrt{\max(\sup a,\sup\kappa D,\kappa)}$ by integration of $\phi_\theta$ against the physical test. Fourier Cauchy–Schwarz interpolates the two bounds for the same output, giving $C 2^{-j/6}$ in $H^{1/2}\times H^{-1/2}$. Orthogonality is used only on the incident bands, giving total $\sqrt{C_{\rm dc}^2+C^2/(1-2^{-1/3})}$. The certified half-section costs are below 534.055 and 202.651. Pairing the full traces by their conserved material Wronskian proves the displayed $T_{12}$ estimate.

For either inward-oriented interior subinterval $[s,t]$ no lift is needed if $s>0$. For physical input supported in $|n|\ge N$, the initial primitive has $\|Ip\|_2\le\|p\|_2/N$, so
$$
\|T_{12}(t,s)P_{\ge N}\|_{2\to2}
 \le \sqrt{\sup a(t)/(\kappa(s)\inf D(s))}\,G_0(s,t)/N .
$$
All intermediate frequencies remain in this propagation. The full critical constant alone leaves a substantial uncertainty when applied to the two small polar conormal errors in R547.

[Interval source, with the physical primitive enabled](r508_physical_material_integral/two_sided_critical_momentum.py) · [Directed half-section receipt](2026-12-07-e68bc6c3-R547-critical-l2-propagation-receipt.json)
