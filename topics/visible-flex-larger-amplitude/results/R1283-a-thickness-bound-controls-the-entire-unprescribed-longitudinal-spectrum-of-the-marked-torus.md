# R1283. A thickness bound controls the entire unprescribed longitudinal spectrum of the marked torus

Let $F(s,\phi,t)$ be a genuine embedded closed smooth torus at each phase in the actual R1281 chart, $s\bmod L$, $\phi\bmod 2\pi$. Suppose the two full transverse metric rows are $\rho^2,0$, $\rho=.30$, and let $h=|F_s|>0$. The result below applies also to $C^2$ positions. For each phase assume its whole reach is at least $r>0$. Let $p$ be a known trigonometric polynomial of degree at most $N$ which equals $\Pi_N h$ at every station and phase. For $m=\lfloor N/2\rfloor+1$ put
$$
 B=(\rho/r)^2,\qquad J=\frac{3\pi^2}{4(2m^2+1)} .
$$
If $JB<1$, then
$$
 \boxed{\displaystyle
 \|h-p\|_\infty
 \le L_N=\frac{J\big(B\|p\|_\infty+\|p_{\phi\phi}\|_\infty\big)}
                   {1-JB}.}
\tag{1}
$$
All norms here can be taken on just the whole angular circle at one fixed $(s,t)$, or uniformly on the entire movie. The bound uses the **physical reach and exact rows on the actual candidate**. It requires no estimates for derivatives of its second fundamental form and no assumption about how many angular modes its position contains.

For every fixed $N\ge1$, R1282 constructs actual three-dimensional movies on a neighborhood $0<\eta<\eta_N$ with these two rows, the original initial immersion and both marks, $r>.261$, and the exact data $p=(1-\eta)H+\eta H_0$. Here $H$ is the reference speed from R1281 and $H_0$ its initial value. Thus (1) is an actual uniform high-frequency bound on these solutions whenever $JB<1$. The bound also gives a sufficient finite target for a proposed continuation. In particular for $N=12000$ and $1-10^{-7}\le\eta\le1$, the whole relative first fundamental form error is strictly below $8.6\cdot10^{-7}$ provided the same projected equations and radius hold there. The existence interval established by R1282 starts at $\eta=0$. Its continuation to this specified target, and refinement to a common numerical floor, remain to be achieved.

## 1. Gauss curvature in the physical chart

The intrinsic metric is $h^2ds^2+\rho^2d\phi^2$. The Gauss equation for this metric is
$$
 h_{\phi\phi}=-\rho^2 K h.
\tag{2}
$$
One direct verification also covers the regularity of a $C^2$ position, which a priori gives only $C^1$ metric coefficients. Write $E_2=F_\phi/\rho$, $E_1=F_s/h$, choose a continuous surface normal and use the connection one-form $\omega_i=(E_1)_i\cdot E_2$. From $|F_\phi|=\rho$ constant and $F_s\cdot F_\phi=0$ we get $\omega_\phi=0$ and $\omega_s=-h_\phi/\rho$. The first relation follows by writing $(F_s)_\phi=(F_\phi)_s$ and dotting with $E_2$; the second follows by differentiating the mixed row in $s$. The distributional identity
$$
 \partial_\phi\omega_s-\partial_s\omega_\phi
 = (E_1)_s\cdot(E_2)_\phi-(E_1)_\phi\cdot(E_2)_s
 = K h\rho
$$
is the flat ambient frame identity. For $C^1$ frames the product differentiation is justified by mollifying the two frames in charts and taking the limit of their first derivatives. In the middle term tangential contributions vanish when the orthonormal frame derivatives are written out, and the two normal products give the stated Gauss determinant. The right side is continuous. Hence the angular second derivative in (2) is a continuous classical derivative on every angular circle: integrate the continuous right side in $\phi$ and use the joint continuity of $h_\phi$ to identify the integration constants, initially distributionally. Whole reach at least $r$ bounds both principal curvatures in absolute value by $1/r$ (use the signed tangent balls and a second difference along any unit tangent). Consequently $|h_{\phi\phi}|\le B h$ everywhere.

## 2. An exact kernel moment and a uniform finite estimate

Set $f=h-p$. Normalize circle integration by $d\phi/(2\pi)$ and write $\langle\ \rangle$ for this average. Use the nonnegative even kernel
$$
 D_m(\theta)=\frac{\sin(m\theta/2)}{\sin(\theta/2)},\qquad
 Q_m(\theta)= D_m(\theta)^4/\langle D_m^4\rangle ,
$$
with its removable values, so $Q_m$ is a $2\pi$-periodic trigonometric polynomial of degree $2m-2\le N$. It has mass one, and $Q_m*f=0$ because every Fourier coefficient of $f$ through $N$ vanishes. Taylor's formula for $f(\phi+\theta)$ on $-\pi\le\theta\le\pi$ and evenness give
$$
 |f(\phi)|\le \tfrac12\|f_{\phi\phi}\|_\infty
                        \langle \theta^2 Q_m\rangle .
$$
The Fourier coefficients of $D_m^2$ at $|j|<m$ are $m-|j|$. Parseval thus gives $\langle D_m^4\rangle=(2m^3+m)/3$. The coefficients of $(1-e^{i\theta})D_m^2$ are the successive differences of this triangular sequence, exactly $2m$ entries of absolute value one. Hence $\langle\sin^2(\theta/2)D_m^4\rangle=m/2$. The bound $\theta^2\le\pi^2\sin^2(\theta/2)$ on the full cut interval proves $\|f\|_\infty\le J\|f_{\phi\phi}\|_\infty$. By (2),
$$
 \|f_{\phi\phi}\|_\infty
 \le B(\|p\|_\infty+\|f\|_\infty)+\|p_{\phi\phi}\|_\infty .
$$
Absorbing $JB\|f\|_\infty$ yields (1). Central differences on the lifted line also give $\|f_\phi\|_\infty\le\sqrt{2\|f\|_\infty\|f_{\phi\phi}\|_\infty}$: with step $d>0$ the derivative error is at most $d\|f_{\phi\phi}\|_\infty/2$ and the symmetric difference quotient is bounded by $\|f\|_\infty/d$. Thus the same geometry controls the full first angular derivative with order $1/N$ for bounded $p,p_{\phi\phi}$.

## 3. Actual constants and the relative two-dimensional norm

The entire R1281 reference center has reach $>.563$ as proved there, so $\|H-1\|_\infty\le .30/.563<.534$. For its initial center $(\cos u,\sin u,.01\sin2u)$ its curvature is at most $\sqrt{1+16(.01)^2}<1.001$ by the curvature cross-product formula. Thus $\|H_0-1\|_\infty<.301$ and $H_0>.699$. Both functions consist only of the constant one and first harmonics in $\phi$. For $0\le\eta\le1$, the same fact gives $\|p_{\phi\phi}\|_\infty=\|p-1\|_\infty<.534$, and $\|H-H_0\|_\infty<.835$. All constants refer to whole material coordinates, including the terminal phase.

For $r\ge .261$, $B\le(100/87)^2<1.322$. If $N=12000$ then $m=6001$; from $\pi^2<10$ one gets $J<1.042\cdot10^{-7}$ by integer comparison. Thus (1) already bounds the entire complement by $2.70\cdot10^{-7}$ at every $\eta$ where the physical equations and $r$ hold. For $1-\eta\le10^{-7}$ the sharper $\|p-1\|_\infty<.302$ gives
$$
 L_N<
 \frac{1.042\cdot10^{-7}(1.322\cdot1.302+.302)}
 {1-1.042\cdot10^{-7}\cdot1.322}<2.12\cdot10^{-7}.
$$
Together with $\|p-H_0\|\le.835(1-\eta)$ this yields $\|h-H_0\|_\infty<3.0\cdot10^{-7}$. The complete metric difference is $(h^2-H_0^2)ds^2$, and its spectral norm relative to the *same* positive target $H_0^2 ds^2+\rho^2d\phi^2$ is exactly $|(h/H_0)^2-1|$. It is bounded by $2(3\cdot10^{-7}/.699)+(3\cdot10^{-7}/.699)^2<8.6\cdot10^{-7}$. This estimate is invariant under a common change of material coordinates. The control norm in R1282 may grow with $N$ and is absent from (1) only because actual reach has separately been assumed or proved for the candidate.

## 4. Compactness of projected solutions at fixed phase without a bound on $h_s$

There is also a limiting statement. At a fixed phase suppose $N_j\to\infty$, actual positions $F_j$ satisfy the two exact rows and the above prescription with $\eta_j\to1$, and $\operatorname{reach}(F_j)\ge r>0$. Assume the translations bounded, or anchor one real mark. Then a subsequence converges in $C^1$ in the *same material coordinates* to a closed embedded $C^{1,1}$ isometry of the same target with reach at least $r$.

Indeed (1) gives uniform convergence $h_j\to H_0$. Section 2 also gives $(h_j)_\phi\to (H_0)_\phi$ uniformly, since the second angular derivatives are bounded by (2) and the known polynomial bound. Thus $h_j$ are bounded above and away from zero for all large $j$. Positions are uniformly Lipschitz. Choose $n_j=E_{1,j}\times E_{2,j}$, with the same material orientation for each. The Weingarten formula bounds $|(n_j)_i|\le |(F_j)_i|/r$ for $i=s,\phi$. From the connection computation in §1, $(E_{2,j})_\phi$ is purely normal with norm at most $\rho/r$, and
$$
 (E_{2,j})_s=((h_j)_\phi/\rho)E_{1,j}
             +\big[\mathrm{II}_{s\phi}/\rho\big]n_j,\qquad
 |\mathrm{II}_{s\phi}|\le h_j\rho/r .
$$
Hence both $E_{2,j}$ and $E_{1,j}=E_{2,j}\times n_j$ are uniformly Lipschitz. Compactness gives uniform limits for position and frames on a subsequence, with limiting orthonormal Lipschitz frame $E_1,E_2$. The first derivatives converge uniformly to $H_0 E_1,\rho E_2$. Therefore the limiting map is a $C^{1,1}$ immersion of the required metric. This argument uses no bound on the longitudinal derivative of the scalar speed $h_j$.

If two distinct limiting parameters had the same world position, their ambient chords in $F_j$ would tend to zero. The reach-distance inequality for compact positive-reach submanifolds gives intrinsic length distance at most $2r\arcsin(d_j/(2r))$ when the chord is $d_j<2r$ (Boissonnat, Lieutier and Wintraecken, Theorem 1, [original publication](https://doi.org/10.1007/s41468-019-00029-8)). But the metrics $h_j^2ds^2+\rho^2d\phi^2$ uniformly dominate a fixed positive product metric on this torus. Distinct fixed parameter points have a fixed positive lower distance in that metric, a contradiction. Thus the limiting compact immersion is embedded. The full ordered chord inequality $|n_j(p)\cdot(F_j(q)-F_j(p))|\le |F_j(q)-F_j(p)|^2/(2r)$ passes to the limit at all pairs. A nearest point of the limiting compact $C^1$ surface at distance $|z|<r$ has displacement $z n(p)$; expanding the squared distance to any other point shows it is strictly farther. This proves the reach assertion.

The same subsequence can be obtained at a finite or countable list of phases by diagonal extraction. A whole time-continuous limit requires time compactness as well. For example, uniform temporal equicontinuity of the *positions* suffices for simultaneous uniform spatial $C^1$ convergence after extraction when the hypotheses here are uniform in time. The material derivative fields are spatially equicontinuous uniformly in $t,j$: this follows from the Lipschitz frame estimates and uniform convergence of $h_j$ to the smooth $H_0$, handling finitely many early maps separately. Fixed-step spatial difference quotients then approximate both spatial derivatives uniformly. Temporal equicontinuity of positions makes those quotients temporally equicontinuous for each fixed step, and the uniform approximation transfers this to the derivatives. Arzelà–Ascoli now applies on the compact product. If both marks and the endpoint diameter witnesses persist with the margins of R1282, their inequalities pass to the respective limits (with non-strict limits at a common margin). The compactness argument supplies $C^{1,1}$ spatial regularity. It does not provide a $C^2$ movie, a branch extending to $\eta=1$, or an execution result for Run164.
