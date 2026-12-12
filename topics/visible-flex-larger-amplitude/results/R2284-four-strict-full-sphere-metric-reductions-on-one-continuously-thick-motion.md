# R2284. Four strict full-sphere metric reductions on one continuously thick motion with no increase at any clock

On the whole original interval, with the unchanged physical R2151 initial map and metric $g_*$, there exists a $C^2$-continuous family $Y_t$ of embedded spheres with reach at least .330655, $\delta_{\rm mat}>.6636542$ and $\delta_E>.0653542$. At every original time the maximum relative spectral Gram error of $Y_t$ is at most that of $F_t$, hence below 7.400849 ppb. At all four R2280 clocks the surfaces are exactly the corrected spheres of that result, with upper bounds 1.551618, 1.499456, .463989 and .613006 ppb, respectively. Each strict improvement persists on a time neighborhood. The four hard clocks are retained at their original parameter values. The initial diameter satisfies $D_0<3.30655$ by R2194. Strict decrease of the maximum over the entire time interval and convergence to the solver tolerance remain open.

**Physical homotopies.** Write the four actual R2280 maps as $F_{u_i}+D_i$, where $D_i$ is held fixed in material coordinates. For every $0\le s\le1$, the immersion $F_{u_i}+sD_i$ has absolute principal curvatures at most 3.02423. On each material cell the first calculation supplies relative first derivative and covariant second derivative bounds $b,c$ for $D_i$ in the metric of $F_{u_i}$. If the original curvature bound on that cell is $k_0$, the new curvature is bounded by $(k_0+sc)/(1-sb)^2$. Indeed its new tangent length is at least $1-sb$ on original unit vectors, and projecting the covariant Hessian to the new normal costs at most $k_0+sc$. All cells passing with the original global $k_0=3.0229$ apply to the entire homotopy. For the remaining 12, 11, 2 and 2 cells a second calculation proves the stricter required bound on the original curvature. It verifies positivity of $k_0^2(\det g)^2 g-\widetilde B\,\operatorname{adj}(g)\widetilde B$, where $\widetilde B=|F_r\times F_q|\,II$ in the regular local frame. On 1536 radial Lobatto intervals and 512 angular intervals per quadrant, subtract a constant positive margin and the square of a fitted symmetric polynomial matrix. Full-degree norming encloses the residual strictly below the margin. Every remaining cell passed. [First- and second-derivative budgets](https://github.com/Rogerhu12/math-research-public/blob/0762e3f08ea365377a53bacc10287d40f4014f1e/.github/workflows/larger-6b811939-osc-frozen-metric.yml) · [Run 48952751997](https://github.com/Rogerhu12/math-research-public/actions/runs/48952751997) · [Positive-matrix verifier](https://github.com/Rogerhu12/math-research-public/blob/8ec71d89c3f80a6ff4f8121c7587eeeada7df31e/.github/workflows/larger-6b811939-osc-frozen-metric.yml) · [Run 48957540994](https://github.com/Rogerhu12/math-research-public/actions/runs/48957540994)

**Continuous weights.** Let $d(F)=\|F^*e-g_*\|_{\infty,g_*}$, $Q_i=\|(dD_i)^TdD_i\|_{\infty,g_*}$, and $m_i(t)=d(F_t)-d(F_t+D_i)-Q_i$. The four first-derivative maxima are below $1.00018\,10^{-5}$ in the corresponding $F_{u_i}$ metrics. R2259 converts their squares to $Q_i<.101$ ppb in $g_*$. The four R2280 disjoint brackets thus give $m_i(u_i)>.35$ ppb. The same derivative bound guarantees immersion of $F_t+sD_i$ for all $s,t$. Consequently $K_i(t)$, the largest absolute curvature over that complete material sphere and all $0\le s\le1$, is continuous.

Set $C(v)=\min(1,\max(0,v))$, $k=3.02424$, and
$$
 a_i(t)=\max(0,1-1024|t-u_i|)\,
 C\!\left(m_i(t)/( .35\,10^{-9})\right)
 C\!\left((k-K_i(t))/(k-3.02423)\right),\qquad
 Y_t=F_t+\sum_i a_i(t)D_i .
$$
The supports are mutually disjoint and $a_i(u_i)=1$. All extrema in the definition concern explicit piecewise finite material maps on compact sets and can be evaluated by convergent increasingly dense sampling with the native pole frame. Whenever $a=a_i(t)>0$, we have $K_i(t)<k$, and the exact Gram expansion gives
$$
 d(F_t+aD_i)\le(1-a)d(F_t)+a\,d(F_t+D_i)+a(1-a)Q_i
 \le d(F_t)-a\,m_i(t).
$$
Continuity gives strict inequalities near each specified time. At the other times where all weights vanish, the original R2245 curvature bound applies. [Original fixed-metric bound](R2259-a-whole-surface-parts-per-billion-metric-bound-on-the-fixed-fine-sphere.md)

**Global tube and displacement.** The four position changes are below $2.108\,10^{-7}$. Adding the R2151 distance .000670495 to the R2118 reference puts the whole constructed movie inside the .000671 halo. For $R=.3308$, $d=.000671$, $L=k+(R-d)^{-1}$, one has $2Ld<.00813$ and $\sqrt{2-2\sqrt{1-2Ld}}<.091$. R2151's full normal-cone test thus gives positive support at radius .3308 with surplus above .11476. The support is also positive at .330655, where the strict focal inequality $k\cdot.330655<1$ holds. The offset covering argument gives the claimed embedding and reach for every time. Only the terminal map changes in the displacement comparisons, at cost below $2.108\,10^{-7}$ from R2151's two lower bounds. [Normal-cone and marked-distance verification](R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md)

| Clock index | Job | SHA-256 of closed-positive-curvature-{index}.json |
|---|---:|---|
| 0 | 150578952481 | 2dd96ccd6402f6227c1e76b5ccb04d70e3a07beefe28605040bb2dbaaeb44856 |
| 1 | 150578952130 | b397f77768b56dd07f0ecf84082e51ec10d831a5985a457f7eded840a1f22fa2 |
| 2 | 150578952149 | aef5c2e0888654d4a0f3067fd40a4bb24b6a1cf2483e98a17f5d921a721af319 |
| 3 | 150578951959 | bfab8d75d1a2fbd287cbf164cea6230a9b7f2907c4c38374b5eb4e0427cb6e6c |
