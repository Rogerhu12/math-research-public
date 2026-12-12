# R2585. Exact full-sphere pricing of physical Cartesian axis changes, including a curvature budget

Let $F_t$ be the locked R2151 sphere, $g_0=F_0^*e$, and $\epsilon=7.400849\,10^{-9}$ from R2259. The best whole-sphere relative Gram error over **all ambient affine changes at one clock** equals the best error over three positive Cartesian squared stretches. One may approach these timewise minima uniformly on the complete movie by actual continuous affine maps fixing the initial surface, with reach greater than $.1D_0$. There is an exact extension to one-dimensional changes along each ambient axis. Its price has a dual in three signed measures on real intervals, and an explicit global second derivative budget keeps the R2151 reach and displacement inequalities. These changes operate on the same material labels and the same reference metric. R2204 previously used three affine stretches to prescribe three marked mirror lengths.

For a fixed clock let $X$ be the compact $g_0$-unit tangent bundle. For $\xi=(p,v)\in X$ set
$$
 r(\xi)=|dF_t(v)|^2-1,\qquad k_i(\xi)=(e_i\cdot dF_t(v))^2,\qquad
 h_i(\xi)=|e_i\cdot F_t(p)|.
$$
For an ambient affine map the metric depends only on its positive symmetric matrix $G=A^\top A$. Conjugation by each world coordinate reflection preserves its error because the same reflection acts by a material isometry of $g_0$ and $F_t$ is equivariant. The error is convex in $G$. Averaging over the eight reflections therefore produces $\operatorname{diag}G$ with error at most that of $G$. Conversely this diagonal matrix is realized by the positive diagonal square root. Translations have no effect. Thus the answer is
$$
 e_{\rm aff}(t)=\min_c\Big\|r+\sum_{i=1}^3 c_i k_i\Big\|_{C(X)},\qquad
 A=\operatorname{diag}\sqrt{1+c_i}.
$$
The unrestricted minimizer exists and is admissible. Indeed the identity is feasible with error $\epsilon$. For each $i$, extremize a different ambient coordinate on the closed immersion. The tangent plane there contains $e_i$. Test the best matrix on the material vector whose image is $e_i$, allowing arbitrary normalization by homogeneity. The old comparison to $g_0$ and the new error $\le\epsilon$ give
$$
 (1-\epsilon)/(1+\epsilon)\ \le\ 1+c_i\ \le\ (1+\epsilon)/(1-\epsilon).
$$
This both bounds a minimizing level set and gives positivity. The minimax value is continuous in $t$ by compactness and uniform continuity. For any $\delta>0$, choose local constant controls from minimizers, extend their strict error inequalities $<e_{\rm aff}(t)+\delta$ to open time intervals, and use a finite nonnegative partition of unity. Near $t=0$ choose $c=0$, permissible since $r(0)=0$, and arrange that only this partition element is active at zero. Convexity gives a strongly spatial-$C^2$ path with the stated uniform additive tolerance, retaining the same coefficient bounds.

More generally choose continuous even squared-stretch profiles $b_i(h)$, $|b_i|\le b<1$, on the coordinate ranges, extended to the real line by reflection and bounded continuation. The map with components
$$
 Y_i(p)=\int_0^{F_{t,i}(p)}\sqrt{1+b_i(|s|)}\,ds
$$
is one actual global sphere. Its exact error function on $X$ is $r+\sum_i k_i(b_i\circ h_i)$. For a signed measure $\mu$ on $X$ write $\nu_i=(h_i)_*(k_i\mu)$. The price minimizing over all bounded continuous profiles is exactly
$$
 e_b=\max_{\|\mu\|_{\rm TV}\le1}
 \left\{\int_X r\,d\mu-b\sum_i\|\nu_i\|_{\rm TV}\right\}.
$$
Indeed take the dual unit ball representation of the uniform norm on $X$. It is weak-star compact. The objective is affine in the controls and in $\mu$, and for each control it is continuous in $\mu$. Minimax interchanges the two optimizations. Each independent continuous profile gives the indicated total variation. Equivalently the unrestricted linear-space distance tests exactly those $\mu$ for which all three weighted pushforwards vanish. For constant stretches replace $\|\nu_i\|_{\rm TV}$ by $|\nu_i(\mathbb R)|$. The usual optimal subgradient condition for the unrestricted three-parameter case needs at most four signed active material directions by Carathéodory in $\mathbb R^3$.

One may additionally enforce a spatial Lipschitz budget $s$ on each $b_i$ by replacing $b\|\nu_i\|_{\rm TV}$ by $\sup_{\|f\|_\infty\le b,\,{\rm Lip} f\le s}\int f\,d\nu_i$. For an atomic $\mu$ this quantity is a small exact linear program. Merge coincident abscissas $h_i$, sort the distinct abscissas $z_j$, and maximize the weighted sum of real values $w_j$ subject to $|w_j|\le b$ and $|w_{j+1}-w_j|\le s(z_{j+1}-z_j)$. Piecewise linear interpolation and constant continuation prove attainability. This yields independent lower bounds on the *entire* profile class from any finite signed witness. Even extension and convolution approximate these profiles uniformly, with the same amplitude and Lipschitz upper bounds and zero derivative at the origin. The smooth profiles give spatially $C^2$ embedded spheres. Strictly feasible smooth profiles at individual times patch in time by the same convex partition as above because the **squared** speeds enter the full true Gram affinely. An initial identity can be retained whenever it satisfies the initial strict bound.

For a quantitative directed geometric budget, put $m=\sqrt{1-b}$, $L=\sqrt{1+b}$ and $H=s/(2m)$. The three-coordinate ambient map $\Psi$ is globally $m$-co-Lipschitz by the scalar mean-value inequality. Its derivative norm is at most $L$, and its vector-valued directional Hessian norm is at most $H$ (use $\sum_i v_i^4\le|v|^4$). For any distinct $x,y$ of a sphere with reach $\tau$, Taylor expansion and translation into the new tangent plane give
$$
 \operatorname{dist}(\Psi(y)-\Psi(x),D\Psi_x T_xF)
 \le L\operatorname{dist}(y-x,T_xF)+H|y-x|^2/2.
$$
The tangent-point formula for reach and the lower chord bound now give $\operatorname{reach}(\Psi F)\ge m^2/(L/\tau+H)$. In particular $b\le2\,10^{-8}$ and $H\le .001$ give reach $>.33068>.1D_0$ throughout R2151 by R2249 and R2194. Since $|F|\le1.989/.12$ by R2249, the position change is $<2\,10^{-7}$ everywhere. With initial identity this leaves both displacement inequalities strict. The preceding affine minimizers obey this budget with $H=0$. These bounds certify a geometric class of genuine corrections. Its optimal all-time error relative to $g_0$ still requires evaluation.

**Independent physical tests.** The two hard B sections use the actual fifth-layer $.972$ state and actual fourth-layer $31/48$ state with their fixed B initial metric. The affine test assembles $r,k_i$ from Cartesian first jets after whitening by that initial metric, checks both spectral signs, recomputes true transformed curvatures and records signed area-weighted projected axis means and ring locations. The independent profile test uses 9, 23 and 49 knots per coordinate, holds out two displaced material grids and emits an actual compressed mesh. These two clocks have their own B initial material. They do not supply whole-time numerical prices for the R2151 theorem.

[R2204's marked mirror lengths](R2204-three-exact-marked-mirror-lengths-on-one-complete-thick-sphere-throughout-the-fixed-motion.md) · [two physical affine tests](https://github.com/Rogerhu12/math-research-public/actions/runs/48965836886) · [whole-time R2151 Gram input](https://github.com/Rogerhu12/math-research-public/actions/runs/48908561029).
