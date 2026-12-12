# R2561. Cancel the turning obstruction on every circle of a common physical polar cap

Keep the exact initial R2151 metric $g$, its material circles and its genuine moving physical height $z_t$. A single smooth radial height addition on each of the two caps eliminates the optimal signed radial obstruction on **every** sufficiently small material circle, for every physical time. The ensuing R2549 development has exact angular and mixed Gram entries, with relative radial error $O(r^3)$ uniformly over the entire time interval. The height addition, the developed position and the metric error vanish relative to the original surface at time zero. The coefficient in this cubic bound and its usable outer radius still require enclosures; R2553's explicit radius .004 concerns the original prescribed height.

**A sharp physical ring price.** Write $s=\sqrt{g_{qq}-z_q^2}$, $a=(g_{rq}-z_rz_q)/s$, $k=s_r-a_q$, $H=g_{rr}-z_r^2-a^2$, $S=g_{rr}-g_{rq}^2/g_{qq}$ in the positive R2545 region. On a strictly turning planar development let $y=\theta_q>0$. Its sole relative error is $((k/y)^2-H)/S$. There is a unique $\gamma>-\min H/S$ such that
$$
 \int_0^{2\pi}k(H+\gamma S)^{-1/2}\,dq=2\pi .
$$
The integral decreases strictly to zero at $+\infty$. At its other endpoint it diverges: locally about a minimizing longitude $H/S$ differs from its minimum by at most a constant times the squared distance, and $k>0$. An error smaller than $|\gamma|$ would force $\int y$ strictly to one side of $2\pi$, by the same order comparison. Conversely $y=k/\sqrt{H+\gamma S}$ is mirror-even, positive and has the required total turning. Integrating the tangent with speed $s$ gives a closed curve: each reflected quadrant has turn $\pi/2$ and the opposite arcs cancel. With the initial direction and horizontal center fixed by the mirrors this is admissible initial data for the outward parabolic development. Its true radial derivative there is $aT-(k/y)N$, so it attains the signed constant error $\gamma$. Thus $|\gamma|$ is the sharp ring price on this positive-turning branch with the height and its radial derivative prescribed.

**One radial control for every circle.** Adding $\ell(r)$ to the actual height leaves $s$ unchanged. At the circle put $c=\ell'$, $b=z_q/s$, $u=z_r$. The changed data are
$$
 a_c=a-cb,\qquad k_c=k+cb_q,\qquad H_c=g_{rr}-(u+c)^2-(a-cb)^2 .
$$
The zero-price equation $\int k_c/\sqrt{H_c}\,dq=2\pi$ depends on $c$ algebraically under the integral, with no radial derivatives of $c$. In the projected metric $\bar g=g-d(z+\ell)^2$, $k_c/\sqrt{H_c}\,dq$ is the signed geodesic curvature measure of the positively traversed circle. This follows by the metric connection in the orthonormal coframe $s\,dq+a_c\,dr,\sqrt{H_c}\,dr$, or by the Koszul formula along the circle. Gauss–Bonnet identifies the integral minus $2\pi$ with minus the total projected Gaussian curvature inside.

Let $A,B$ be the original two polar tangent speeds and $c_t,d_t$ the diagonal Cartesian height Hessian of the moving cap. Use $c_0,d_0$ at the physical initial pole. To expand the scalar for a given trial $c=r\mu$, take the auxiliary physical height $z_t+\mu r^2/2$, keeping $\mu$ constant for this expansion. At the pole its gradient vanishes and its height Hessian is $\operatorname{diag}(c_t+\mu,d_t+\mu)$. The R2545 Darboux identity gives
$$
 \bar K(0)=\frac{c_0d_0-(c_t+\mu)(d_t+\mu)}{A^2B^2}.
$$
Its area density at the center in Cartesian material coordinates is $|AB|$. Therefore the zero-price function divided by $r^2$ has limiting value
$$
 \frac{\pi}{|AB|}\big[(c_t+\mu)(d_t+\mu)-c_0d_0\big].
$$
The native first radial cell gives convergent one-sided radial expansions with smooth angular and time-dependent coefficients. The positive square roots remain uniformly regular after extracting $s=r\sigma$. Thus the divided function and its $\mu$-derivative extend smoothly to $r=0$. Equivalently one can integrate curvature on punctured annuli and take the pole limit, since the graph has a continuous true two-jet there.

R2547 gives $c_0d_0>0$, and the trace $c_t+d_t$ has fixed nonzero sign. Choose the root that is zero for $t=0$. The derivative of the quadratic there has absolute value $\sqrt{(c_t-d_t)^2+4c_0d_0}\ge2\sqrt{c_0d_0}$, uniformly. The implicit function theorem and compactness provide a common positive radial interval and a unique continuation $\mu(r,t)$ of that root. Now use the *actual* height correction $\ell_t(r)=\int_0^r v\mu(v,t)\,dv$. It has two continuous Cartesian derivatives at the pole, changes its height Hessian by $\mu(0,t)I$, and vanishes identically at initial time. Each circle has exactly zero optimal price. The radial correction may be cut off outside a smaller disk for an actual full-sphere prescribed height. Its collar must be charged separately in any global error statement.

**Pointwise radial error on the common polar development.** Put $h_*=\sqrt{H_c},\ y_*=k_c/h_*$. In the deformed projected metric $K(0)=0$ by construction, and $K=O(r)$ with angular derivatives on the first native piece. This uses its finite smooth radial expansions and Cartesian two-jet. With $\tau=\log r,\ s=r\sigma$, the intrinsic connection equation reads
$$
 (y_*)_\tau-\mathcal F_r(y_*)=-r s h_* K,\qquad
 \mathcal F_r(y)=\partial_q[(a_c y-\partial_q(k_c/y))/\sigma].
$$
Thus the entire forcing is $O(r^3)$. The positive kernel element $\psi$ of the leading angular linearization from R2549 still applies. The leading polar ellipse is unchanged and $D\mathcal F_r(y_*)\psi=O(r^2)$. At every small $\delta>0$ the ringwise result supplies closed starting data $y(\delta)=y_*(\delta)$. The profiles $y_*\pm Cr^3\psi$ are super- and subsolutions on a smaller common disk, since their additional time derivatives are $\pm3Cr^3\psi$ and their added fluxes are $O(Cr^5+C^2r^6)$. Comparison followed by R2549's unique $\delta\to0$ limit proves $y-y_*=O(r^3)$. Bounded $k_c,H_c$, positive turning and positive $S$ give the claimed physical relative radial error. For each fixed tolerance this is a common full-time true two-cap region. The size and the rest of the sphere are distinct requirements.

The same identity gives a useful independent audit on larger polar intervals with $k_c>0$. In ordinary radius the difference $e=y-y_*$ solves
$$
 e_r=\partial_q[(a_c e+\partial_q(k_c e/(yy_*)))/s]+s h_*K .
$$
Positivity and mass preservation of the periodic linear evolution give $\int|e(r)|\,dq\le\int_{D_r}|K|\,dA_{\bar g}$ when the common pole limit is used. For the calibrated height $\int e\,dq=0$ on every circle, so its remaining radial residual changes sign unless it vanishes identically.
