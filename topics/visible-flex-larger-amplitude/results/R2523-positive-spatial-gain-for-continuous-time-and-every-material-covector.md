# R2523. A positive spatial Sobolev gain on the entire continuous time interval and every material covector

At the actual R2483 material label, all three time slabs of R2151 obey a common finite-type condition on the **entire real projective circle**. It persists on a fixed open material square. In particular, for the degree-one scalar symbol of the R940 adjoint,
$$
 p_t(X,\xi)=B_t(X)(J\xi,J\xi)/|\xi|,
$$
and every $s>1/2$, there is a localized estimate
$$
 \|z\|_{H^{-s}_tH_X^{1/1632}}
 \le C_s(\|p_t(X,D)z\|_{L^2_{t,X}}+\|z\|_{L^2_{t,X}}).
$$
It allows arbitrary multiple clock roots and projectively double spatial roots. R2519 gives the larger gain $1/2$ on the R2511 cone. This statement estimates the scalar adjoint. It does not by itself solve a global nonlinear matching problem.

**Time sublevels from the physical pencil.** In each native time slab write $U=DP_x,V=DP_q,H_{ij}=DP_{ij}$ with their common time denominator. Clearing the positive weighted Bernstein denominator of degree at most 25 and the two barycentric denominators of combined degree at most 111 bounds each numerator degree by 136. Consequently
$$
 N(t,X,v)=(U\times V)\cdot \sum_{ij}v_i v_jH_{ij}
$$
has degree at most 408 for each $X,v$. The actual $B_t(v,v)=N/(D|U\times V|)$. The denominator is bounded above and bounded away from zero locally, by R2511, smooth spatial variation, and compactness. At the two endpoints of **each** of $[0,1/4],[1/4,3/4],[3/4,1]$, R2499 proves the two actual homogeneous forms have nonzero resultant. Thus $N$ cannot vanish identically for any projective direction on any slab. The minimum over $X,v$ of its time supremum is strictly positive on a smaller closed square by compactness. For the endpoint-resultant condition one can already use the R2507 18-pose half-width $3.28696\,10^{-9}$, since those eight-denominator poses contain all four endpoints.

For a polynomial of degree at most $D_*=408$ on a fixed interval, if it is bounded by $\epsilon$ on a set of measure $m$, then its supremum is at most $C_{D_*}m^{-D_*}\epsilon$. Indeed choose $D_*+1$ points in the set successively separated by $m/(2D_*+2)$, and use the Lagrange formula. Hence, with $\alpha=1/408$ and any unit $\omega$,
$$
 |\{t\in[0,1]: |p_t(X,\omega)|\le\epsilon\}|\le C\epsilon^\alpha .
$$
If a stronger uniform order bound $k$ at real temporal zeros is available, the same estimate holds with $\alpha=1/k$. A compact cover by rectangles on which a fixed derivative of order $j\le k$ has fixed sign bounded away from zero proves this version. Divided differences on $j+1$ separated sublevel points give the length bound $C\epsilon^{1/j}$.

**A frozen symbol.** For $|\xi|\asymp\lambda\ge2$ and $1\le L\le\lambda$, the sublevel bound and a dyadic sum give
$$
 \int(1+|p_t(X_0,\xi)/L|^2)^{-1}dt\le C(L/\lambda)^\alpha .
$$
Cauchy–Schwarz in time, then spatial Plancherel, give for any function $w$ supported in this spatial Fourier annulus and any temporal multiplier $|b(t)|\le1$
$$
 \big\|\int b(t)w_tdt\big\|_2
 \le C (L/\lambda)^{\alpha/2}
       \big(\|w\|_2+L^{-1}\|p_t(X_0,D)w_t\|_2\big).
$$
All right-side norms include time. The constants are the same at every allowed point $X_0$ and for all $b$.

**Spatial variation.** Extend the three coefficients of $B_t$ by composing their spatial argument with a smooth map into the verified rectangle, equal to identity on the test patch and constant at infinity. With $\Delta_\lambda$ a spatial dyadic annular cutoff take $u=\Delta_\lambda z,\ h=\lambda^{-1/2},\ L=\lambda^{1/2}$. Use translates of the product of two bandlimited Schwartz cutoffs $\chi_j(X)=\chi(X/h-j)$, with $\sum_j\chi_j^2=1$. A narrow Fourier support and Poisson summation give this normalization. Both $\sum_jh^2|\nabla\chi_j|^2$ and $\sum_j|(X/h-j)\chi_j|^2$ are bounded. Thus $\chi_j u$ stays in a comparable annulus for large $\lambda$. Freeze at $X_j=hj$. In the square-summed $L^2$ norm the change from $\chi_j p_t(X,D)u$ to $p_t(X_j,D)(\chi_j u)$ costs
$$
 C(h\lambda+h^{-1})\|u\|_2 .
$$
Indeed each of the three terms has a spatial Lipschitz coefficient times a fixed multiplier $m(D)=(J D)_i(J D)_j/|D|$. The coefficient difference contributes $Ch\|m(D)u\|_2$. For its commutator with $\chi_j$, localize the multiplier to the enlarged annulus. Its kernel has first absolute moment bounded independent of $\lambda$. The difference of all cutoffs at two points has square-summed norm bounded by $C|X-Y|/h$, giving the second cost by Minkowski. Applying the frozen estimate, the two errors divided by $L$ are bounded independently of $\lambda$. Since the cutoffs do not depend on $t$, their squared sum recovers the averaged norm in the following inequality.
$$
 \lambda^{\alpha/4}\big\|\int b(t)\Delta_\lambda z_t\,dt\big\|_2
 \le C(\|\Delta_\lambda z\|_2+
       \lambda^{-1/2}\|p_t(X,D)\Delta_\lambda z\|_2).
$$
For the dyadic sum one may commute $\Delta_\lambda$ through $p_t$. The commutators $([\Delta_\lambda,B]m(D)z)_\lambda$ are square-summably bounded by $C\|z\|_2$ for the smooth spatial coefficients. In Fourier variables the square-summed dyadic difference times $m(\zeta)$ is bounded by $C|\eta|$ for coefficient frequency $\eta$, from the mean value theorem at $|\eta|\le|\zeta|/2$ and finite overlap otherwise. Integrate against $|\widehat{B}(\eta)|$ after removing the exterior constant. Finite low bands cost $C\|z\|_2$. Finally take $b=e^{int}$ on a bounded time interval embedded in a circle, and sum with weights $\langle n\rangle^{-2s}$. This proves the estimate for the continuum and the full cotangent circle on the fixed spatial patch.

[Endpoint resultant certificate](https://github.com/Rogerhu12/math-research-public/actions/runs/48945113212) · [Verified spatial coverage](https://github.com/Rogerhu12/math-research-public/actions/runs/48946869065) · [Native time degrees and denominators](https://github.com/Rogerhu12/math-research-public/actions/runs/48946951703).
