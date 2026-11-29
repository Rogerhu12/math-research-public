# Resonant compression and the cubic opposite-parity return on the arithmetic sphere

**Proved.** Fix $d\ge2,\ \alpha=1+1/(2d),\ m=d(1+4j)>0$. Put
$$
 \Lambda=\sqrt{-\Delta_{S^2}+1/4},\quad A=\Lambda-\alpha D_\theta,\quad
 B=\Lambda+\alpha D_\theta,\quad L=AB,\quad D_\theta=-i\partial_\theta .
$$
Let $K f=\sum f_m y_m(\tanh x)e^{im\theta}$ on the positive resonant subspace, using the even Legendre functions normalized by $y_m(0)=1$. The adjoint uses the spherical measure and normalized longitude measure. Identifying $e^{id\theta}\sum_{j\ge0}f_{m_j}e^{4dij\theta}$ with its positive-index series on the circle, the compression $K^* P K$ of a smooth classical scalar pseudodifferential operator $P$ of order $p$ is a positive-frequency compression of a circle operator of order $p$, up to a smoothing operator. For a smooth order-two operator $P_1$ whose coefficients change angular parity under rotation by $\pi/d$, the two-interaction return
$$
     K^* P_1 L_c^{-1}P_1 K
$$
has order at most **two** under the same identification. $L_c^{-1}$ is the inverse on the orthogonal complement of the full resonant space. The bounds apply without an upper cutoff on the incoming resonance. Estimates for fixed symbol orders and a fixed finite number of remainder derivatives depend on finitely many seminorms of the coefficients. This theorem concerns the linear return in a prescribed smooth background. A nonlinear application must also control interactions having several large inputs and the dependence on nonsmooth data.

The actual arithmetic background and polar realization are [the flat-pole construction](R150-supplement-closed-flat-pole-sphere-arithmetic-modes-and-open-grip.md), with the general $d$ extension and continuous radial controls [recorded here](R150-supplement-continuous-principal-radial-control-for-all-weighted-moments.md).

## Why compression preserves the order

The principal symbol of $A$ is $|\xi|-\alpha\eta$, where $\eta$ is the axial covariable. Its zero cone is smooth, has $\eta>0$, and lies away from both poles. The Hamilton flow there is unit-speed round geodesic flow composed with axial rotation at speed $-\alpha$. Every such ray crosses the equator transversely since $\eta/|\xi|=1/\alpha\in(0,1)$. This explicitly deals with the turning latitudes, which are never a barrier in cotangent space.

First consider an operator microsupported over a sufficiently small neighborhood of the equator inside the oscillatory belt, and in either of the two characteristic branches. Write $S(x)=\int_0^x\sqrt{\alpha^2\operatorname{sech}^2u-1}\,du$. The normalized scalar ODE gives on this compact interval, modulo any prescribed $O(m^{-N})$ with differentiated bounds,
$$
 y_m(x)=e^{imS(x)}a_+(x,m)+e^{-imS(x)}a_-(x,m),
$$
where $a_\pm$ are classical symbols of order zero. One elementary verification uses $S$ as variable and divides by the leading WKB amplitude. The equation becomes $v_{SS}+m^2v=E(S)v$, with $E$ smooth. Substituting $e^{\pm imS}\sum_{k=0}^N a_{\pm,k}(S)m^{-k}$ gives successive first-order transport equations. Choose the constants at $S=0$ at each order to satisfy the even initial conditions; the two leading linear equations for those constants have nonzero determinant. The Volterra sine kernel $m^{-1}\sin(m(S-r))$ bounds the exact remainder on the whole interval. Repeating the expansion to higher degree gives any fixed number of differentiated remainder bounds.

Consequently the two local pieces of $K$ act as $f(\theta)\mapsto a_\pm(x,D_\theta)f(\theta\pm S(x))$. Acting on $e^{im(\theta\pm S(x))}$ times its symbol by $P$ gives the same phase times a classical symbol of order $p$: this follows by expanding the symbol at $(\xi_x,\eta)=m(\pm S'(x),1)$ in the local oscillatory integral. Equivalently change coordinates $(x,\theta)\mapsto(x,\theta\pm S(x))$, then apply ordinary symbol composition. Applying the adjoint of the same branch translates back and integrates a smooth circle symbol over compact $x$, preserving order. Cross-branch terms are smoothing, since $S'\ne0$ on this neighborhood and integration by parts in $x$ applies to the phase difference. Restricting both ends to $m=d+4dj$ takes Fourier coefficient offsets divisible by $4d$; it averages the circle symbol over translations by $2\pi/(4d)$, then conjugates by $e^{id\theta}$ and rescales the circle variable. Restricting to nonnegative series indices gives the stated positive-frequency compression, whose high-frequency symbol is insensitive to the finitely many indices near zero.

For the full sphere, select a finite pseudodifferential partition near the compact intersection of the characteristic cone with the cosphere. Each piece flows for some fixed time into one of the preceding waist neighborhoods. Finite subcovers exist by transverse crossing and compactness. Outside the characteristic cone elliptic parametrices for $A$ acting on $AK=0$ give smoothing errors of every prescribed order. To justify the input distribution bound needed here, the normalized modes have polynomial bounds in every global spherical Sobolev norm: the pointwise global bound is polynomial by the elementary turning-point energy estimate, and $\Delta y_m e^{im\theta}=-\ell_m(\ell_m+1)y_m e^{im\theta}$. Since $e^{itA}K=K$, conjugating a localized piece of $P$ by $e^{itA}$ preserves its compression exactly. Egorov's theorem transports its microsupport and order into the chosen waist neighborhood. This proves the compression assertion. Finite-order estimates in this argument follow by retaining a fixed finite number of transport terms and integrations by parts; no analyticity of the coefficient is used.

## The exact half-period cancellation

On spherical harmonics $e^{2\pi i\Lambda}=-I$, so $U(2\pi)=e^{2\pi iA}$ acts as minus rotation by $\pi/d$, with the sign of the rotation immaterial here. Put $G=(2\Lambda)^{-1}P_1$, of order one, and $G_t=U(t)GU(-t)$. The parity assumption gives $G_{t+2\pi}=-G_t$ exactly, hence $G_{4\pi}=G_0,\ \int_0^{4\pi}G_t\,dt=0$. Define
$$
  X={i\over4\pi}\int_0^{4\pi}t G_t\,dt .
$$
Finite-time Egorov gives $X$ of order one globally, since the signed generator $A$ has smooth real principal symbol away from the zero section. Differentiating $G_t$ and integrating by parts yields $[A,X]=G$ exactly on smooth inputs. Let $\Pi$ project onto the zero eigenspace of $A$ within $d$-fold periodic functions. That zero space has odd $m/d$ and positive $m$; $G,X$ switch parity, while the even block of $A$ has half-integer spectrum bounded away from zero. Thus $X\Pi=A_c^{-1}G\Pi,\ \Pi G=-\Pi X A$, and
$$
 \Pi G A_c^{-1}G\Pi=\tfrac12\Pi[G,X]\Pi.
$$
The scalar commutator has order at most one.

On even $m/d$, both $A,B$ have no zero eigenvalues, and $L^{-1}=(A^{-1}+B^{-1})(2\Lambda)^{-1}$ exactly by their commuting spectral calculus. Near the positive characteristic cone of $A$, $B$ is elliptic of order one. Its inverse can be replaced there by an order-minus-one parametrix modulo smoothing: the global even-block spectral inverse is bounded on every spherical Sobolev space, and the microlocal parametrix remainder is smoothing between slightly nested cutoffs. In the present sandwich the input $K$ and its adjoint are localized to this cone, and smooth pseudodifferential $G$ preserves that localization up to smoothing. Therefore
$$
 K^*P_1L_c^{-1}P_1K
 =K^*\,2\Lambda\,\bigl(\tfrac12[G,X]+G B_c^{-1}G\bigr)\,K
$$
is the compression of an order-two operator on this cone, modulo smoothing, by the first assertion. In particular simply counting a separate one-derivative gain in $L_c^{-1}$ would overestimate this return by one derivative. The proof also applies to operators first defined only in this cone, once their right and left application to $K$ has been justified modulo sufficiently smoothing errors; this last check is required for the geometric angular primitive.

References for the two standard operator facts are R. T. Seeley, [The powers $A^s$ of an elliptic operator $A$ (1968 translation)](https://www.mathnet.ru/eng/mat458), and Yu. V. Egorov, [The canonical transformations of pseudodifferential operators](https://www.mathnet.ru/eng/rm5554).