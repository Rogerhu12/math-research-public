# Actual shoulder curvature and compactness on a single fixed marked metric

**Status.** The estimates below hold for the R1956 position development on the marked Fermi shoulders. They give a fixed-metric convergence criterion. The two numerical fields recorded below fail its Gauss test.

Use $g=ds^2+J^2d\theta^2$ with the initial length and cap landing labels fixed. All angular derivatives in the proof hold $s$ fixed. In the notation of R1956 put
$$
 F_\theta=aT+(J+b_*)V+cN,\quad E=(a,b_*,c),\quad P=(\alpha-J_s,\beta-Jm,\gamma-Jb).
$$
Here $k,m,b$ satisfy the two Codazzi quadratures, $d=J(kb-m^2-K)$ and $T=F_s$. Assume $J+b_*>0$ and set $\rho=\sqrt{(J+b_*)^2+c^2}$ and $\eta=\operatorname{atan2}(c,J+b_*)$. The actual transverse unit tangent and the oriented surface normal are
$$
 \widetilde V=\cos\eta V+\sin\eta N,\qquad
 \widetilde N=\cos\eta N-\sin\eta V.
$$
The derivative along $\widetilde V$ acts on a material function as $(\partial_\theta-a\partial_s)/\rho$. Differentiating the developed frame now gives the three entries of the **actual** second form in the orthonormal frame $(T,\widetilde V)$:
$$
 \widetilde k=k\cos\eta,\quad
 \widetilde m={-\alpha\sin\eta+(\beta-ak)\cos\eta\over\rho},\quad
 \widetilde b={\gamma-am+\eta_\theta-a\eta_s\over\rho}.
$$
Indeed the first two follow by applying these two derivatives to $T$ and projecting on $\widetilde N$. Applying them to $\widetilde V$ gives $m+\eta_s=\widetilde m$ and the displayed last entry. Thus $\eta_s$ is already known algebraically. The only extra angular derivative is
$$
 \eta_\theta=((J+b_*)c_\theta-c(J_\theta+(b_*)_\theta))/\rho^2 .
$$
The same tilt controls the offset test. Replacing $N$ by $\widetilde N$ changes $W(F-rN)\cdot N$ in absolute value by at most $(|WF|+2r\|W\|)2|\sin(\eta/2)|$ for the fixed symmetric $W$ of R1924.

Set $B=\sqrt{k_\theta^2+m_\theta^2}$. Angular differentiation of the two skew-symmetric systems in R1956 gives
$$
 |P_\theta(s)|\le |P_\theta(0)|+\int_0^s (B|P|+|d_\theta|)\,du,\qquad
 |E_\theta(s)|\le |E_\theta(0)|+\int_0^s(B|E|+|P_\theta|)\,du .
$$
The derivative of either skew generator has operator norm $B$. The undifferentiated generator contributes zero to the norm derivative. These inequalities together with R1956 turn residual enclosures on the same physical metric into a finite curvature check, without twice differencing the developed world positions.

There is also a compactness conclusion which needs no angular derivative of the Gauss residual. Let $J$ and the marked domain be fixed, $\inf J>0$. Suppose the initial frame and position data converge with their required first angular derivatives, the initial $P,E$ errors tend uniformly to zero, the shape entries are uniformly bounded, and $\sup_{t,\theta}\int_0^{L(\theta)}|d|ds\to0$. R1956 gives $P,E\to0$ uniformly. The angular frame coefficients $(\alpha,\beta,\gamma)$ stay bounded, as do the longitudinal frame coefficients. At any fixed time the frames are therefore uniformly Lipschitz in space. A subsequence converges uniformly. Its limiting position satisfies $F_s=T$, $F_\theta=JV$ by convergence of the position and its first derivatives. This is a genuine spatial $C^{1,1}$ isometry on the shoulder.

If all three shape entries have a uniform modulus of continuity jointly in time and space and the initial frames converge uniformly in that product, extract them by compactness as well. The longitudinal frame equation gives uniform convergence of the frames on the entire time arc. The angular frame derivatives then converge uniformly because $P\to0$ and $(J_s,Jm,Jb)$ converge uniformly. Therefore the limiting $T,JV$ are spatially $C^1$ with derivatives continuous in time and space. The limiting movie is strongly spatially $C^2$. This does not require that a numerical upper bound for $\partial_\theta E$ tend to zero. Terminal two-jet matching, the polar disk equation, the quantitative global tube and the actual endpoint witnesses must hold on this same limiting family for a complete solution.

The unchanged frozen R1920 initial shoulder with a floating rigid cap was evaluated in run 48834370371, workflow `.github/workflows/larger-6b811939-osc-frozen-metric.yml` at `d7058aba437a004395f1aba93145573b2dea5ae8`. Sections 0 and 1 completed all ten and twelve steps per interior fit. The independent space/time refinements on their two interpolating movies yielded maximum Gauss residuals $21.26,36.13$, mixed Gram errors $.06046,.13980$ and transverse Gram errors $2.395,4.934$ (rounded upward). Their independent longitudinal Gram errors were below $2.10\,10^{-7},4.82\,10^{-8}$. This explicitly distinguishes a well-developed longitudinal direction from a compatible transverse one. Omitted output ZIP SHA256 in section order are `b2fe65d8a2461905841ec5eeb5e9578f238469bf4301b082bf3fb5a3f845c44b` and `2e5a3f69b6e5678134950a5ba55cfd9a2526bc2be61507f429e116928040defe`.
