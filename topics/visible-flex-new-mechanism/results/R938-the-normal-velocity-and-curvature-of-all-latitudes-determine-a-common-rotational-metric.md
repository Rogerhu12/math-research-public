# The normal velocity and curvature of all latitudes determine a common rotational metric

Let $I$ be an interval and $X:I\times\mathbb R/(2\pi\mathbb Z)\to\mathbb R^3$ a $C^2$ immersion. A latitude is the whole oriented closed curve with $t$ fixed. Use the same $t$ for every longitude. Put
$$
 h=|X_u|,\quad e=X_u/h,\quad ds=h\,du,\quad C=\partial_s e,\quad
 w=X_t\cdot e,\quad V=X_t-we,\quad S=|V|^2,\quad b=C\cdot V .
$$
$V$ is the velocity orthogonal to the curve tangent; it lies in the tangent plane of the surface. The angular parameter on each circle may change by a positive periodic diffeomorphism depending on $t$. The physical radius of the orbit in the intrinsic metric is $p(t)=\frac1{2\pi}\int_0^{2\pi}h\,du$. It is determined by the curve length and may differ from its Euclidean distance to an axis. Write $\overline b=\frac1{2\pi p}\int b\,ds$.

**Complete criterion.** Such a change of angular coordinates gives a metric invariant under every phase translation precisely when both $S(t,\cdot)$ and $b(t,\cdot)$ are constant on every full circle. In that case an additional phase depending on $t$ makes the metric
$$
 \lambda(t)^2\,dt^2+p(t)^2\,d\alpha^2,\qquad
 \lambda=\sqrt S>0,\qquad
 \frac{dp}{dt}=-p\,b,\qquad
 \frac{d\log p}{d\rho}=-\frac b\lambda,\quad d\rho=\lambda\,dt.
 \tag{1}
$$
These identities also prescribe the checks when the desired functions $p,\lambda$ are supplied in advance. On a compact cylinder with specified positive $p_{\rm given},\lambda_{\rm given}$, it suffices to verify $p(t_0)=p_{\rm given}(t_0)$, $b=-p_{\rm given}'/p_{\rm given}$ and $S=\lambda_{\rm given}^2$ on the cylinder. The periodic angular origin and its net phase must still agree with any prescribed endpoint charts.

Indeed $X_t=we+V$ gives
$$
 h_t=w_u-hb,\qquad p'=-p\overline b .
 \tag{2}
$$
For the degree-one lift $\theta(t,u)=p(t)^{-1}\int_0^u h(t,v)\,dv$ one has $\theta_u>0$ and $\theta(t,u+2\pi)=\theta(t,u)+2\pi$. Let $Y(t,\theta)=X(t,u)$ and $\widetilde w=Y_t\cdot e$. At fixed $\theta$ the velocity differs from $X_t$ by a multiple of the tangent, so $C,V,S,b$ have the same geometric values after relabelling. Applying (2) with $h=p$ gives
$$
 \partial_\theta\widetilde w=p(b-\overline b),\qquad
 Y_\theta=p e,\quad
 (g_{tt},g_{t\theta},g_{\theta\theta})=(S+\widetilde w^2,p\widetilde w,p^2).
 \tag{3}
$$
If $b$ and $S$ are constant on each latitude, so is $\widetilde w$. Replacing $Y(t,\theta)$ by $Y(t,\alpha+\phi(t))$ with $\phi'=-\widetilde w/p$ proves (1). If both material origins are fixed, the difference between the prescribed phases must be $-\int\widetilde w\,dt/p$ modulo $2\pi$ in the orthogonal chart. On a mirror meridian fixed by the reflection, its tangent velocity lies in the mirror plane and its orbit tangent is normal to the plane; then $\widetilde w(t,0)=0$ and the constant phase suffices. Conversely in any phase-invariant coordinates the angular speed depends only on $t$ and equals $p$ by the period. The mixed component gives $\widetilde w(t)$ and the radial component gives $S(t)$. Equation (2) at each angle gives $b=-p'/p$. Relabelling an orbit preserves these two scalars. Pole extensions or joins of several cylinders require the actual regular polar or common boundary position jets there. This local-to-cylinder argument gives the full period without asserting those additional boundary conditions.

**Regularity with two position derivatives.** Write $s(t,u)=\int_0^u h(t,v)\,dv$. Then
$$
 \begin{aligned}
 s_t &=\int_0^u e\cdot X_{tu}\,dv,\\
 s_{tt} &=[e\cdot X_{tt}]_0^u+
 \int_0^u\left\{\frac{|X_{tu}|^2-(e\cdot X_{tu})^2}{h}
                 -e_u\cdot X_{tt}\right\}\,dv .
 \end{aligned}
 \tag{4}
$$
For smooth maps this is integration by parts. On any compact subcylinder a periodic smoothing of a $C^2$ map converges in $C^2$ there; $h$ has a positive lower bound. Both right sides converge uniformly on one full period, proving (4) and the $C^2$ property of $s,p,\theta$ and its angular inverse. The boundary term in $p''$ vanishes by periodicity. Given $\widetilde w(t,0)$ from that chart, $\phi$ is $C^2$ as well. No third position derivatives enter.

**Fixed-curve lower bounds and first variations.** At one $t$ keep the actual spatial curve fixed, with $k=|C|$. If the new normal velocity differs by at most $d$ in sup norm and satisfies the two scalar conditions, then
$$
 2d\ge\max|V|-\min|V|,\qquad
 d\ge \sup_{i,j:\ k_i+k_j>0}\frac{|b_i-b_j|}{k_i+k_j}.
 \tag{5}
$$
The second bound is the exact infimum for the constant-$b$ requirement alone, allowing pointwise changes at the chosen stations: the intervals $[b_i-k_i d,b_i+k_i d]$ must have common intersection. Conversely choose a common $b_*$ and, where $k_i>0$, add $(b_*-b_i)C_i/k_i^2$ to $V_i$, with norm at most $d$. At $k_i=0$, $b_i=0$ already and the interval imposes $b_*=0$. Every interval intersects every other exactly when all share a value, also for the compact full circle. Simultaneously prescribing the speed, smoothness of the correction, or integrating it to a global $X$ can require more. All velocities in (5) refer to the fixed original clock $t$.

For a variation of the actual position write $\delta U=\delta X_u$, $\delta T=\delta X_t$, $\delta U_u=\delta X_{uu}$, $a=e\cdot X_{uu}$, $\delta h=e\cdot\delta U$, $\delta e=(\delta U-e\,\delta h)/h$. The exact linearization before any angular relabelling is
$$
 \begin{aligned}
 \delta S&=2V\cdot(\delta T-w\,\delta e),\\
 \delta b&=C\cdot\delta T+\frac{V\cdot\delta U_u}{h^2}
    -2b\,\frac{\delta h}{h}
    -\left(\frac{a}{h^2}V+w C\right)\cdot\delta e .
 \end{aligned}
 \tag{6}
$$
These follow by differentiating $C=(X_{uu}-ae)/h^2$ and $V=X_t-we$, using $V\perp e$ and $C\perp e$. Equations (3), (5), and (6) allow different physical stations to determine the radial-speed and geodesic-curvature errors in one closed map. The [implementation of the normalized angular jets](../scripts/r938_the_velocity_and_curvature_of_a_complete_physical_latitude_in_equal_arclength.py) uses this period. The [fixed spatial circle curvature condition](R938-the-space-curve-of-one-material-latitude-forces-a-whole-ring-curvature-budget.md) remains an independent geometry test.
