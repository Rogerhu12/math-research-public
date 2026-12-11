# R2277. A whole-surface reach budget in the current physical metric

**Proved.** Take any continuous fourth-level convex motion $P_t$ in R2171, R2175 and R2257. Let $V_t$ be a spatial $C^2$ vector field along its material map, continuous in that norm, with $V_0=0$. Regard $V_t\circ P_t^{-1}$ as an $\mathbb R^3$-valued function on the actual physical surface. Suppose, uniformly in materials and time, that
$$
 E=\sup |V_t|\le 4\cdot10^{-7},\quad
 L=\sup \|dV_t\|\le6\cdot10^{-8},\quad
 H=\sup_{|u|=1}|\nabla^2 V_t(u,u)|\le4\cdot10^{-6},
$$
where norms and the source covariant derivative use the induced physical metric at that time. Then the real positions $P_t+V_t$ on the same initial sphere obey all of the first four completion conditions and have full-time reach $>.330795$. Constants are absolute in the registered units of this sphere.

**Proof.** We first give the geometric inequality used in the numerical budget. Let $S$ be any compact boundaryless embedded $C^2$ surface with reach at least $r>0$. For the perturbation $x\mapsto x+V(x)$ assume $2L<1$ and $2E<r$. Its reach is bounded below by
$$
 r\min\left\{
 \frac{(1-2L)^2}{1+4(rH+L)},
 \frac{(1-2E/r)^2}{1+4E/r+2L}
 \right\}. \tag{1}
$$
Here and below the Hessian acts componentwise in the ambient Euclidean space.

Write $d=y-x$, $s=|d|>0$, let $\Pi$ be orthogonal projection to $T_xS$, and put $T=dV_x$. The tangent plane after perturbation is $(I+T)T_xS$. The distance of the new chord to that plane is at most
$$
 |(I-\Pi)d|+|V(y)-V(x)-T\Pi d|. \tag{2}
$$
Taking $(I+T)\Pi d$ in the plane proves (2). The first term is at most $s^2/(2r)$ by Federer's reach characterization.

For $s\le r$, the whole segment from $x$ to $y$ lies at distance at most $s/2$ from $S$. Nearest-point projection on this segment has differential norm at most $1/(1-s/(2r))\le2$. In normal coordinates its nonzero singular values are the reciprocals of $|1-u\kappa_i|$ at signed distance $u$, and reach bounds $|\kappa_i|\le1/r$. Its projected path gives intrinsic distance $\ell\le 2s$. Choose a unit-speed minimizing geodesic $\gamma$ from $x$ to $y$. Its ambient acceleration has norm at most $1/r$ by the bound on the second fundamental form; $(V\circ\gamma)''$ has norm at most $H$. Twice integrating and using $\dot\gamma(0)\in T_xS$ gives
$$
 |V(y)-V(x)-T\Pi d|\le \tfrac12(H+L/r)\ell^2 .
$$
The new chord length is at least $s-L\ell\ge(1-2L)s$. For $s\ge r$ its length is at least $(1-2E/r)s$, and the second term of (2) is at most $2E+Ls\le (2E/r^2+L/r)s^2$. These lower bounds also prove injectivity, and $L<1$ gives immersion. Compactness gives an embedding. Applying the squared-chord over twice tangent-distance characterization to both ranges proves (1). The characterization is Herbert Federer, *Curvature measures* (1959), Theorem 4.18.

For the registered sphere set $r=.3308$. The first denominator in (1) is below $1.00000554$, the second below $1.00000497$. The first numerator exceeds $.99999975$, the second exceeds $.99999515$. Either ratio times $.3308$ exceeds $.330795>.1D_0$. Since the new differential has relative lengths in $[1-L,1+L]$ against the old one, its relative squared lengths against $g_*$ lie between $(1-.869\cdot10^{-6})(1-L)^2$ and $(1+.869\cdot10^{-6})(1+L)^2$. Both relative errors are below $.990$ ppm. Translation-free material and image quotient distances to the initial map each lose at most $E$. The R2175 lower bounds $.6633345$ and $.0650345$ still give the required material and image changes. The formula for the perturbed map yields strong spatial $C^2$ time continuity.

**Converting the derivative tests.** In a flat reference chart write $s_0>0$ for a lower bound on the least singular value of $dP_t$ in orthonormal frames, $K$ for an upper bound on $\sup_{|w|=1}|D^2P_t(w,w)|$, and $A,B$ for the corresponding first and second derivative upper bounds on $V_t$. Then one can take
$$
 L\le A/s_0,\qquad H\le (B+(A/s_0)K)/s_0^2.
$$
Indeed the difference of the induced and flat connections on a pair $(w,w)$ is $(dP_t)^+D^2P_t(w,w)$, by tangential projection of the second derivative. Physical unit tangents have reference norm at most $1/s_0$. The argument also works in disk polar orthonormal frames when the flat Hessian includes its polar connection. Translations may be subtracted timewise before estimating $E$. For any fixed continuous $C^2$ perturbation family zero initially, all three suprema are finite by compactness, so the theorem gives an explicit admissible damping factor once its three bounds are known. It does not assert that the undamped nine spline fields meet these numerical budgets, or that damping lowers the Gram error on every material point.