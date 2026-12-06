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
