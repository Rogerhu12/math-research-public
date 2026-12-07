# The leading signed optical potential at each physical turn

For the R516 locked scalar and the R518 whole-cylinder comparison set $s_e=s$ or $S-s$. Uniformly in the real optical angle the potential has the form
$$ U(s,x)=U_e(x)s_e^{-2/3}+O(1). $$
The [complete angular receipt](2026-12-07-e68bc6c3-amplitude-turn-wave-coefficient-receipt.json) gives
$$1.1295472360<U_S<9.358210417,\qquad39.955214833<U_N<54.944474494.$$
This is a bound on the limiting coefficient. A directed estimate on the remaining $O(1)$ on an interval of specified thickness still requires the next jets. The sign at both endpoints matters when completing the opposite-direction term in the [finite-wave reference](../results/R523-finite-reference-waves-and-the-first-interaction-on-the-locked-negative-band.md).

Use inward material time $t$ and $\epsilon=d\tau/dt=+1,-1$ at the south and north respectively. Write $\varkappa=-k/t$, $c_0=-M/C$, $h=\sqrt{-k}/(wW)$ and $p=\log\sqrt{h}-\tfrac16\log\sin(\pi s_e/S)$. Straighten the mean characteristic by $\theta_t=\epsilon c_0(\tau,\theta)$, $\theta(0,q)=q$, $L=\theta_q$. For $b=\sqrt{\varkappa}/(QL)$ the exact equations for the compatible two labels are
$$ (s_e)_t=\sqrt t\, b\,x_q,\qquad x_t=\sqrt t\,b(s_e)_q. $$
Thus $x=H(q)+O(t^3)$ and along the mean characteristic
$$ s_e=A_0t^{3/2}(1+l t+m t^2+O(t^3)),\qquad A_0=\frac{2\sqrt{\varkappa}H'}{3Q},\quad l=\frac{3b_t}{5b},\quad m=\frac{3b_{tt}}{14b}. $$
All coefficients here are taken at the root. Inverting $x$ changes the initial label by $O(t^3)$, so the same expansion through degree two applies at fixed physical optical angle. All required expansions may be differentiated on the smooth root germs, using the interchange of the two null legs at $\sqrt t=0$.

Put $C_0=\tfrac14\log\varkappa-\tfrac12\log(wW)$ and
$$d_1=(C_0)_t-l/6,\qquad d_2=(C_0)_{tt}/2-(m-l^2/2)/6.$$
Since $(s_e/A_0)^{2/3}=t+(2/3)lt^2+O(t^3)$, the first two nonconstant coefficients of $p$ at fixed $x$ are $p_{01}=A_0^{-2/3}d_1$ and $p_{02}=A_0^{-4/3}(d_2-\tfrac23ld_1)$. In $-p_{ss}-2P_0'p_s$ the entire $s_e^{-4/3}$ contribution cancels. The $s_e^{-2/3}$ coefficient of $-p_{ss}-2P_0'p_s-p_s^2$ is $-(8p_{02}+4p_{01}^2)/9$. The terms containing angular derivatives remain bounded. At the same root $J=\sqrt t(\sqrt{\varkappa}/Q)[(x_\theta)^2-(s_e)_\theta^2]$, so the coefficient from $G=w^2V/(Jh)$ is $A_0^{-4/3}4w^3F/(3QW^{3/2})$, including the true signed physical residual. Consequently
$$ U_e=A_0^{-4/3}\left[-\frac89\left(d_2-\frac23 l d_1\right)-\frac49d_1^2+\frac{4w^3F}{3QW^{3/2}}\right]. $$

The [physical checker](r508_physical_material_integral/turn_wave_coefficient.py) uses the published exact metric-root Q160 brackets, the narrow turning means, and the R516 complete first derivative of $h_e=H_e\circ\Phi_e^{-1}$, since $H'_e/Q_e=h'_e/\bar Q_e$. At a turning circle $F(v+c_*)=F(v)$, so the R497 full actual bound applies to this term. The material log derivative of $b$ is computed from $\log b=\tfrac12\log\varkappa-\log Q-\log L$ with $(\log L)_t=\epsilon(c_0)_\theta$; neither an angular derivative of an interval enclosure nor a derivative of a sampled label is used. Full physical angular coefficients of each scalar time jet are differentiated before the complete angular-cell estimate. The two radial bubbles are inactive below their support and have exactly the integrated tail used by the existing root observer above it. Finite real corner data from $H'_e$ are sufficient. The positive fractional power in $A_0^{-4/3}$ uses monotone integer cube comparisons at separately rounded endpoints.

For the final native observation the command is
```sh
OPENBLAS_NUM_THREADS=1 python -W error r508_physical_material_integral/turn_wave_coefficient.py "$physical_jets" 2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json 2026-12-07-e68bc6c3-R498-narrow-physical-turning-means-receipt.json --cells 16384
```
Each side uses 16384 closed angular cells, including all physical scalar coefficients and the complete $|c_*|<8.95940\,10^{-11}$ window. An earlier provisional interval multiplication of a wide positive scale produced an overflow and gave no usable southern price. The receipt comes from the corrected cube enclosure with warnings fatal.

[True turning labels](2026-12-07-e68bc6c3-amplitude-genuine-locked-label-prices-receipt.json) · [Normalized physical comparison](2026-12-07-e68bc6c3-R515-covariant-optical-momentum-at-both-turns.md) · [Physical turning circles](2026-12-06-e68bc6c3-R487-final-physical-turning-circles-receipt.json) · [Exact turning means](2026-12-07-e68bc6c3-R498-narrow-physical-turning-means-receipt.json)
