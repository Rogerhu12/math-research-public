# Solving both Codazzi equations with the two physical cuts fixed

Write $A_\sigma$ for the Wiener algebra with norm $\sum_{n\in3\mathbb Z}e^{\sigma |n|}|\hat v_n|$. On the complete material annulus $[S,T]$ fix the actual radial metric $w$ and $u=(\log w)'$. Suppose $|u|\le5$ and $.04\le u\le .4$ on $[4.8,6.1]$. These inequalities hold in the original metric window by the two [physical roots and signed clock](2026-12-10-e68bc6c3-R634-the-first-angular-derivative-on-both-negative-characteristics.md). Let $f$ be even and $g$ odd, and put
$$
 F=\int_S^T\|f\|_{A_\sigma},\quad G=\int_S^T\|g\|_{A_\sigma},\quad
 F_0=\left|\int_S^T\langle f\rangle_\theta\right|.
$$
The two equations
$$
 \delta q_t+\delta m_\theta-u\delta a=f,\qquad
 \delta m_t+\delta a_\theta+u\delta m=g
$$
admit a linear right inverse into continuous $A_\sigma$-valued triples. Every component vanishes at **both** original cuts. The entire annulus, every angular order and the even mean are included. In the sup-time, same-width norm the costs are
$$
 \|\delta a\|\le .524F+19.255G+38.475F_0,\quad
 \|\delta m\|\le .558F+9.751G,\quad
 \|\delta q\|\le 2.255F+25.884G+F_0.                 \tag{1}
$$
The estimates have the same constants at every $\sigma\ge0$. They use the two conservative curvature rows with the phase, metric parameters and the domain of the remaining Gauss equation specified in [the frame reconstruction](2026-12-10-e68bc6c3-R634-curvature-evolution-and-reconstruction-of-the-same-physical-scalar.md).

**Construction.** For $n\ne0$ put $\ell=|n|+6$. Set $\lambda_n=\ell$ except for the two linear ramps from zero of width $.1/\ell$ at the cuts. Use
$$
 b_n(t)=\int_S^t K_n(t,r)g_n(r)\,dr,\qquad K_n(t,r)=\frac{w(r)}{w(t)}\exp[-\int_r^t\lambda_n].
$$
Thus $|K_n|\le E e^{-(|n|+1)(t-r)}$, $E=e^{.2}$. On the last interval of width $1/\ell$, let $\Upsilon_n=3x^2-2x^3$ in its increasing unit coordinate, zero before it. Put $B_T(t)=w(T)/w(t)$, and define
$$
 m_{0,n}=b_n-\Upsilon_n B_T b_n(T),\qquad
 a_{0,n}=(\lambda_n b_n+\Upsilon_n' B_T b_n(T))/(in).
$$
Set the zero coefficients to zero. The second row holds exactly and both traces vanish. On each terminal interval $B_T\le B=e^{5/9}$. Fubini's theorem, summing absolute Fourier coefficients after time integration, gives
$$
 \|m_0\|_\infty,\ \int\|\partial_\theta m_0\|\le E(1+B)G,\quad
 \|a_0\|_\infty\le E(3+4.5B)G,\quad
 \int\|a_0\|\le E(.75+B/3)G .
$$
Here $\int_r^T |nK_n(t,r)|\,dt\le E$ and $\int|n|\Upsilon_n\le1$. Hence $I(t)=\int_S^t(f+u a_0-\partial_\theta m_0)$ satisfies $\sup\|I(t)\|\le F+[5E(.75+B/3)+E(1+B)]G$. These bounds first hold for finite sums. Angular truncations converge in $L^1_t A_\sigma$, so the output triples converge uniformly in $A_\sigma$ with distributional derivatives in the displayed equations.

Write $D=I(T)$, $\mu=\langle D\rangle=\int\langle f\rangle$. Take $h=2\sin^2[\pi(t-4.8)/1.3]/1.3$ on $[4.8,6.1]$, zero outside. Its integral equals 1, $h<1.539,\ |h'|<3.72$. Then $b_0=\int(u^2 h+uh')=\int(u^2-u')h$ has $|b_0|<.72$: subtract .22 from $u$ in the second integrand and use $\int|h'|=2\max h$. Solve $(\partial_\theta^2+b_0)Y=D-\mu$ on nonzero modes. The multiplier bounds for $Y,Y_\theta,Y_{\theta\theta}$ are $1,3,9$ divided by $9-.72$. The complete answer is
$$
 \delta m=m_0+hY_\theta,\quad
 \delta a=a_0-(h'+uh)Y-h\mu/\int uh,\quad
 \delta q(t)=\int_S^t(f+u\delta a-\partial_\theta\delta m).
$$
At $T$ the change to $D$ is exactly $-(\partial_\theta^2+b_0)Y-\mu$. The correction to any partial primitive is bounded by $\|Y_{\theta\theta}\|+.4(2\max h+.4)\|Y\|+|\mu|$. This proves (1). Extending all changes by zero onto the two original polar disks introduces no distribution at the joins.

**A smaller real correction at R607.** For the original complete closed trial put $N=w^2F_AW^{-3/2}$, $f=\pi N,\ g=\beta N$ in the two equations above. Here $\pi=v_t/w,\ \beta=v_\theta/w$. The full material residual allows free tests at both cuts: the [retained and exterior rows](2026-12-08-e68bc6c3-R606-explicit-meridian-residual.md) include both polar boundary terms, which vanish for the actual matched scalar. Use $\|N\|_{(H^1)'}<1.220\,10^{-15}$, and $|N|\le.79$ including both width-.005 angular contours. Then the same two rows with both cuts fixed have real sup-norm corrections
$$
     |\delta q|<1.609\,10^{-7},\qquad |\delta m|<6.109\,10^{-8},
       \qquad |\delta a|<1.140\,10^{-7}.                             \tag{2}
$$

For (2) use a common $\lambda=100$ with two .001 ramps, and a common last .02 interval for $\Upsilon$, $|\Upsilon'|\le100$. Replace $1/(in)$ by the mean-free primitive $P=\partial_\theta^{-1}$. Its real sup-norm operator bound is $\pi/6<.524$, the mean absolute sawtooth kernel on a period $2\pi/3$. For this metric $.04466<u<.390,\ u'\ge0$ on the middle support and $u(T_{\rm turn})-u(S_{\rm turn})<.345$; hence $-.533<b_0<.153$. The sup bounds for $Y,Y_\theta,Y_{\theta\theta}$ follow from $Y=P^2(D-b_0Y)$, $Y_\theta=P(D-b_0Y)$, and $Y_{\theta\theta}=D-\mu-b_0Y$. The real kernel for $b$ costs $|K|\le e^{.2}e^{-95(t-r)},\ |\partial_rK|\le105|K|$.

For clarity, write $C(v,L,J)$ for $\|\int_S^t J(r)L[v(r)N(r)]\,dr\|_\infty$, with $L$ equal to identity, $P$, $\partial_\theta$, or the mean. The calculator uses exactly the following full-source estimate. At Fourier orders $|j|\le 2200$ test $N$ with $Jv$ times the translated kernel $D_L=L[1+2\sum_{j=1}^{2200}\cos(3j\theta)]$, using its reflected kernel for the convolution. If $a=\|D_L\|_2,\ a'=\|\partial_\theta D_L\|_2$, its weak budget is
$$
 \epsilon\left[\|J\|_2\sqrt{(va)^2+(v_ta)^2+(v_\theta a+va')^2}
                           +\|J'\|_2va\right],
$$
with absolute supremum bounds for coefficients. For a nonzero end at intermediate $t$, taper the kernel to zero on the preceding $\delta=8\,10^{-10}$, using the clipped linear ramp if $t-S<\delta$. Add $\epsilon\|J\|_\infty va/\sqrt\delta+\delta\|J\|_\infty(.79)v\|D_L\|_1$. A genuine free terminal cut or a vanishing kernel endpoint requires no taper. Above order 2200 sum $2(.79)v_\sigma(3j)^\alpha e^{-.015j}\|J\|_1$, $\alpha=0,-1,1$ for the first three operations; the mean has zero tail. The calculator uses $\|D\|_1\le1+\log(4401)$, obtained by integrating $\min(4401,\pi/|x|)$ on the period. Normalized integration gives $\|D\|_2^2=4401,\ \|D_\theta\|_2^2=3K(K+1)(2K+1)$, $\|D_{\theta\theta}\|_2^2=27K(K+1)(2K+1)(3K^2+3K-1)/5$ with $K=2200$. The [full annular contours](2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md) and the frame give $(v_\sigma,|v_t|,|v_\theta|)\le(1.531,18.45,6.51),(.709,2.96,34.17)$ for $\pi,\beta$ respectively, using $w<2,\ |u|\le5$.

The terms of $I(t)$ use the kernels $1$ against $\pi N$, $J_0(t,r)=\int_r^t K(s,r)ds$ against $\partial_\theta(\beta N)$, and $J_1(t,r)=\int_r^t u(s)\lambda(s) K(s,r)ds$ against $P(\beta N)$. Both $J_i(t,t)=0$, and differentiating the starting time gives $|\partial_r J_0|\le1+105e^{.2}/95,\ |\partial_rJ_1|\le500(1+105e^{.2}/95)$. The two terminal terms use $5e^{.1}\|P b(T)\|$ and $.02e^{.1}\|\partial_\theta b(T)\|$. With annular length below 12.1, this gives $\|I(T)\|<5.656\,10^{-8}$, $|\mu|<8.329\,10^{-14}$, and $\sup_t\|I(t)\|<7.003\,10^{-8}$. Substitution in the exact correction gives (2).

After this projection the one remaining local curvature row equals $\rho N+a\delta q+q\delta a-2m\delta m+\delta a\delta q-(\delta m)^2$. The projection preserves the prescribed polar curvature traces. Reconstructing the original scalar with its two grips, phase and physical rotation still requires the remaining Gauss equation and the complete two-ended and finite-dimensional conditions. [Directed constants](r508_physical_material_integral/r634_two_codazzi_rows_with_fixed_polar_cuts.mjs)
