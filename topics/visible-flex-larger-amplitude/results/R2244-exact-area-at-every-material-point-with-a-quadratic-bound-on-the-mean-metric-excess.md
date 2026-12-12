# R2244. Exact area at every material point with a quadratic bound on the mean metric excess

Normalize the physical images by the R2196 similarity, retaining the six marked vertices. Denote their common total area by $A$. If the whole native Gram of such an image differs from the initial metric by at most $\eta\le10^{-3}$ in relative operator norm, there is a marked $C^2$ material registration with the initial area density **at every point** and
$$
 \frac1A\int_M\left(\tfrac12\operatorname{tr}_{g_*}g_{\rm reg}-1\right)dA_*
 \ \le\ \tfrac12(54M/m+2K/m)^2\eta^2 .
$$
Only the reference surface enters $m,M,K$. Use a fixed, reflection-equivariant, area-normalizing map for its density on the unit round material sphere, constructed by the heat flow in [R2212](R2212-the-original-area-element-on-99-percent-of-the-fixed-material-sphere-with-the-complete-mirror-metric-still-exact.md). In these coordinates write $G$ for the initial metric, with constant area density relative to round area. Here $m$ and $M$ bound its smallest and largest eigenvalues relative to the round metric, and $K$ bounds its covariant derivative in round operator norm. These constants are finite. They have not been numerically enclosed here. On the fixed [R2151](R2151-geometry-transfer-to-the-fixed-fine-sphere-from-position-and-normal-cones.md) images the prior bound gives $\eta\le2d/(1-d)<1.481\,10^{-8}$, where $d=7.400849\,10^{-9}$. The motion is continuous in spatial $C^2$ and uses the same normalized images as [R2196](R2196-the-marked-conformal-reduction-on-the-complete-fixed-sphere-preserves-both-displacements-and-the-physical-tube.md).

## A divergence chosen along the material trajectories

Use normalized round area throughout the proof. Let $f=1+\zeta$ be the ratio of target to initial area densities in the reference coordinates. Its mean is one and $\delta=\|\zeta\|_\infty\le\eta$. On $0\le s\le1$ solve for the scalar $w$, the gradient velocity $v$, and its flow $\Phi$,
$$
 w_s+v\cdot\nabla w=-w^2,\quad w(0)=\zeta,\qquad
 v=\nabla\Delta^{-1}(w-\bar w),\qquad
 \dot\Phi=v\circ\Phi .
$$
The Laplacian is $\operatorname{div}\nabla$. Integration gives $\dot{\bar w}=-(\bar w)^2$. Hence its mean stays zero. Along a particle $w(s,\Phi_s(x))=\zeta(x)/(1+s\zeta(x))$. Integrating the log-Jacobian yields $J\Phi_s=1+s\zeta$. Consequently $\Psi=\Phi_1^{-1}$ satisfies $\Psi^*(f\,dA_*)=dA_*$. Uniqueness preserves the reflections and fixes the six axial vertices.

For clarity the classical flow exists through $s=1$ for the actual $C^{1,\alpha}$ positive densities after the reference density change (use any smaller $0<\alpha<1$). Local existence follows by characteristic iteration for this transport equation because bounded $C^{1,\alpha}$ scalars give bounded $C^{2,\alpha}$ velocities by Poisson estimates, and the successive scalar differences contract locally in the uniform norm since the Green gradient is integrable and the previous scalar gradients are bounded. The round Green Hessian away from the diagonal is $O(r^{-2})$. Its principal value cancels on constants with a bounded local term. Splitting the integral at $r=\min(1,\|w\|_\infty/\|\nabla w\|_\infty)$ gives $\|\nabla v\|_\infty\le C\|w\|_\infty[1+\log^+(\|\nabla w\|_\infty/\|w\|_\infty)]$. Thus the equation for $\nabla w$ along characteristics bounds its norm up to time one by a logarithmic Grönwall inequality. Bounded Lipschitz norm of $w$ bounds the $C^\alpha$ norm of $\nabla v$ by Poisson estimates. The transported gradient equation then bounds the Hölder seminorm of $\nabla w$, allowing continuation. The same estimates, using a smaller Hölder exponent for differences, give continuity in the movie parameter. In particular the velocities and both flows are spatially $C^2$. This argument uses density derivatives only for existence and continuity.

## Derivative control in mean

On the unit round sphere the Green gradient has $L^1$ norm $\pi/2$ at every point. For mean-zero $b$ and $2\le p<\infty$,
$$
 \|\nabla^2\Delta^{-1}b\|_{L^p(\mathrm{HS})}\le4p\|b\|_\infty .
$$
Indeed lift to $SO(3)$ with its bi-invariant metric normalized so that the three rotations $X_i(x)=e_i\times x$ induce $\sum X_i^2=\Delta$. The compact-group second-order Riesz bound applied to a matrix with one unit entry yields $\|X_iX_j\Delta^{-1}b\|_p\le(p-1)\|b\|_p$. The inverse and derivatives descend from the rotation action, and both measures are normalized. Passing to covariant derivatives adds at most $(\pi/2)\|b\|_\infty$ per entry because $|\nabla_{X_i}X_j|\le1$. The identity $\sum X_i\otimes X_i=g_{\rm round}^{-1}$ and the triangle inequality in $L^{p/2}$ bound the Hilbert–Schmidt norm by three times the largest entry norm. [Bañuelos and Baudoin, Theorem 4.1](https://www.math.purdue.edu/~banuelos/Papers/manifoldmartingales.pdf)

Let $Z(x)=\int_0^1|\nabla v_s(\Phi_s x)|\,ds$. Using $1-\delta\le J\Phi_s\le1+\delta$ and $|w|\le\delta/(1-\delta)$ gives $\|Z\|_p,\|Z\circ\Psi\|_p\le4.03 p\delta$. For either flow, its derivative differs from parallel transport along the particle path by operator norm at most $a=e^Z-1$, evaluated on the appropriate particle. The path length is below $1.58\delta$. The exponential series and $k!\ge(k/e)^k$ give $\|a\|_2<25\delta$, $\|a\|_4<49\delta$ when $0<\delta\le10^{-3}$. The zero case is the identity.

At the registered point compare $G$ along the round path by parallel transport, paying at most $1.58K\delta$. Replacing the parallel map by $d\Psi$ costs at most $M(2a+a^2)$, and the original target discrepancy costs at most $\eta M(1+a)^2$. Divide by $m$ and take the $L^2$ norm. The relative Gram discrepancy is therefore at most $(54M/m+2K/m)\eta$ in $L^2$. Because the signed area is exactly one pointwise, writing the two relative eigenvalues as $h\pm s$ gives $h-1=s^2/(h+1)\le s^2/2$, proving the bound. Thus the quadratic mean estimate survives simultaneous exact area registration. A common uniform bound tending to zero for the two remaining shear components on a fixed physical refinement sequence is still required.
