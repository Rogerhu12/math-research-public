# The first phase on each complete physical ray

Use the actual two compatible analytic labels of R516 on the negative region. Let $(s,x)$ be their optical cylinder, with $s$ increasing from south to north and $0<s<S$. Use the reference and $U$ from the [two-turn calculation](2026-12-07-e68bc6c3-R515-complete-optical-cosecant-reference.md). Write $L_\sigma=\partial_s+\sigma\partial_x$ for $\sigma=\pm1$ and $P=\log(\sqrt h)$, where $h=\sqrt{-k}/(wW)$. The ray $\theta^\sigma(\tau;\xi)$ is the material position of $x=\xi+\sigma s$. Its foot density is $J_\sigma=\partial_\xi\theta^\sigma>0$ at fixed $\tau$. Angular derivatives below use physical angle, so the material period is $2\pi/3$. Both labels increase by one material period on a full turn.

In the notation of R515, remove the average brackets from its integral and denote its physical density by
$$
 d=\frac{Q(L+g)^2}{8z}-\frac{w^3 WV}{2z}
     -\frac{z(\partial_\theta\log W)^2}{8Q},\qquad
 z=\sqrt{-k},\quad L=\frac{k_\tau}{2k},\quad
 g=-u-(\partial_\tau-M C^{-1}\partial_\theta)\log W .
$$
This includes the true residual in both $g$ and $V$. Define
$$
 B_\sigma(\xi)=\operatorname{FP}_t\int_{\tau_S}^{\tau_N}
  d(\tau,\theta^\sigma(\tau;\xi))J_\sigma(\tau;\xi)\,d\tau .
$$
Here the finite part uses the inward **material** time distance at both ends. At either end $e$, let $H_e(\theta)$ be the value of $x$ on that turning circle, $\kappa_e=\lim_{t\downarrow0}(-k)/t$, and
$$
 A_e=(2/3)\sqrt{\kappa_e}\,H_e'/Q_e,\qquad
 C_e=\partial_{x_e}\log\big(\kappa_e^{1/4}(w_eW_e)^{-1/2}A_e^{-5/36}\big).
$$
Since $w_e,\kappa_e$ are radial, this last value is $(H'_e)^{-1}$ times
$-\tfrac12\partial_\theta\log W_e-\tfrac5{36}\partial_\theta\log(H'_e/Q_e)$.

The complete directional integral of the regularized potential satisfies
$$
 \int_0^S U(s,\xi+\sigma s)\,ds
 =-2B_\sigma(\xi)+
 \sigma\big[C_N(\xi+\sigma S)-C_S(\xi)\big].
$$

**Derivation.** The Liouville term is $-L_\sigma L_{-\sigma}P-(L_\sigma P)(L_{-\sigma}P)$. Along the ray its first summand integrates to $-[L_{-\sigma}P]_S^N$. For the two remaining physical terms use $r=Q/z$ and $D_0=\partial_\tau-MC^{-1}\partial_\theta$. The Lorentz product times the area Jacobian is $r(D_0P)^2-r^{-1}P_\theta^2$. The ratio of $ds/d\tau$ along the ray to the area Jacobian is precisely $J_\sigma$. Now $2D_0P=L+g$ and $2P_\theta=-\partial_\theta\log W$, giving the claimed $-2dJ_\sigma$. Subtracting the reference potential adds the boundary primitive $5\pi\cot(\pi s/S)/(36S)$.

To evaluate its combination with $-L_{-\sigma}P$, put $s_e=s$ at the south end and $s_e=S-s$ at the north end, $\epsilon_e=\partial_s s_e$, and $\sigma_e=\sigma\epsilon_e$. At fixed material angle the two compatible root legs give $s_e=t^{3/2}A(t,\theta)$ with $A(0,\theta)=A_e$. Their mean gives $x=H_e(\theta)+O(t)$. The sign reversal of the two feet under $\sqrt t\mapsto-\sqrt t$ justifies these expansions and their needed derivatives on each smooth root germ. Along the specified ray,
$$
 \theta(t)=\theta_0+v_0t+\sigma_e(2/3)\sqrt{\kappa_e}Q_e^{-1}t^{3/2}+O(t^2).
$$
In particular the constant term in the material expansion of $1/s_e$ is $-\sigma_e\partial_{x_e}\log A_e$. The optical expansion is
$P=\tfrac16\log s_e+B_0(x)+B_1(x)s_e^{2/3}+O(s_e^{4/3})$ with
$B_0=\log(\kappa_e^{1/4}/\sqrt{w_eW_e})-\tfrac16\log A_e$. The primitive has terms $\epsilon_e[-1/(36s_e)-(2/3)B_1s_e^{-1/3}+\sigma_e B_0']$ up to terms vanishing at the end. Only $1/s_e$ adds a constant when the finite part is returned to the material clock. The resulting constant is $\sigma C_e$.

The material primitive has precisely the two subtractions of R515. If its local coordinate is the starting material angle $\theta_0$ at that end, the coefficient of $t^{-5/2}$ is $d_0=Q_e/(32\sqrt{\kappa_e})$. The coefficient of $t^{-3/2}$ is the fixed-angle first coefficient from R515 plus $\partial_{\theta_0}(d_0 v_0)$, where $v_0=-\epsilon_e M_e/C_e^{\rm mat}$ and $C_e^{\rm mat}=B_{\theta\theta}$ here. Dividing by $H'_e$ converts both coefficients to optical endpoint angle. The candidate $t^{-1}$ term is proportional to $\partial_\theta(d_0\sqrt{\kappa_e}/Q_e)=0$. The remaining term is $O(t^{-1/2})$. This gives an integrable formula at each foot, with no angular averaging in the cancellation.

For a two-reflection cycle choose $U_+(\xi)$ and $U_-(\xi+2S)$, where $U_\sigma$ denotes the directional integral in the displayed identity. The northern terms cancel at the common point $\xi+S$; the remaining southern contribution is $C_S(\xi+2S)-C_S(\xi)$. Inverting the rotation on this part requires only its known primitive $C_S$. In the signed phase convention of R515 the full mean of $-(U_++U_-)/4$ is its material $I$, since changing variables in each finite material interval preserves the normalized angular integral. The spatial Fourier coefficients of the two weighted material primitives, the opposite-direction interactions, and the fully coupled inverse still require their own prices.

## A regular conservative problem for the entire material primitive

Each half of $B_\sigma$ can be evaluated without a separate angular-Jacobian estimate along every ray. Use inward material time $t$ and speed $v(t,\theta)$ for the selected characteristic. In the next equations $D(t,\theta)=t^{5/2}d$ and $v_0=v(0,\theta)$. Define
$$
 f_0=-2D(0,\theta)/3,\qquad
 f_1=2\{\partial_\theta(v_0 f_0)-D_t(0,\theta)\},\qquad
 K_e=f_0 t^{-3/2}+f_1t^{-1/2}.
$$
The material density $\mathcal A_e$ solves $\partial_t\mathcal A_e+\partial_\theta(v\mathcal A_e)=d$. Its normalized solution is $K_e+B_e$ with $B_e(0)=0$. Indeed, in $y=\sqrt t$ the true equation for $B_e$ is
$$
 \partial_y B_e+2y\partial_\theta(v B_e)=
 2\frac{D-D(0)-tD_t(0)}{t^2}
 -2\partial_\theta\left(\frac{v-v_0}{t}f_0\right)
 -2\partial_\theta(vf_1).
$$
All three expressions extend continuously to the root, with the middle one evaluated **after** its angular derivative. Write $v=v_c(t,\theta)\pm\sqrt{t}\,g(t,\theta)$ with $g(0)=\sqrt{\kappa_e}/Q_e$. The term $\partial_\theta(g(0)f_0)$ vanishes identically. The first quotient then involves two ordinary time derivatives of the smooth material integrand, and $(v_c-v_0)/t$ and $(g-g(0))/t$ only first divided differences. Compatibility with the material finite part follows from $\operatorname{FP}_{t=0}[K_e(t,\theta(t))\partial_{\theta_0}\theta(t)]=0$, by the same cancellation.

At one common latitude $\tau_m$ let $A=\mathcal A_S+\mathcal A_N$ for the two inward problems belonging to the same characteristic family. If $\xi_\sigma(\theta)$ is its southern optical label there, then every Fourier coefficient of $B_\sigma$ is
$$
 \widehat B_\sigma(j)=\left\langle A(\theta)\exp(-3ij\xi_\sigma(\theta))\right\rangle_\theta .
$$
In particular the physical angular projection removes every ray Jacobian. For a smooth trial $\widetilde B_e$ the error in the material $L^1$ norm on this joining circle is bounded by its initial $L^1$ error plus the integral in $y$ of the full $L^1$ PDE residual. This follows by integrating the error times the positive angular ray Jacobian. For an $L^\infty$ error instead, multiply the pointwise residual at each time by the supremum of the inverse segment Jacobian to the joining circle. These error estimates apply to unprojected forcing and retain every output mode.

A floating threefold computation at $c=0$ used this full physical equation on each half and 256 uniform material angles for the output. It gave material joining density between $3.76983$ and $17.89764$ and mean $6.5989742$. For the first three nonzero modes of the slower-leg primitive $-U_-/2$, including both endpoint derivatives, it gave $-.241468+.147945i$, $-.056081-.018053i$, and $.029982+.006256i$. Under reversal symmetry the complete positive-exponent first-phase symbol has coefficients
$$
 a_j=\big[z_j+e^{2\pi i j\alpha}\overline{z_j}\big]/3,\qquad
 z_j=\widehat{(-U_-/2)}(j).
$$
For the same three modes $a_j$ was $.005556+.010498i$, $-.006229+.009158i$, and $.020202+.002243i$. A separate 384-angle finite-part quadrature of individual rays produced the corresponding coefficients $.005534+.010458i$, $-.006282+.009236i$, and $.020110+.002233i$. Its projected nonconstant Wiener sum through 64 was $.087715$. The conservative computation's scalar mean divided by $3\pi$ was $.700173$. The directed R515 interval supplies the true mean. These angular spectra and radial solutions are numerical observations. Neither their full PDE residual nor their Fourier remainder is certified here.

For reproduction, first run the R515 physical-time input with the verified cache, a temporary working directory, and the final argument `--jets-only`. Use the directional clock with that directory's `meta.json`, a temporary clock output path, and subdivision count 6. Then run the Python observer with the working directory, angular count 256, the clock filename relative to that directory, and the public weighted physical foot receipt. The observer uses its 76-term northern label. The finite label in the R516 receipt differs from these coefficients by less than $5.031\cdot10^{-15}$ termwise. All transported amplitudes and radial fields are regenerated locally. [Physical clock](r508_physical_material_integral/directional_clock.mjs) · [Conservative computation](r508_physical_material_integral/directional_probe.py) · [Short physical spectra](r508_physical_material_integral/directional_observation.json)
