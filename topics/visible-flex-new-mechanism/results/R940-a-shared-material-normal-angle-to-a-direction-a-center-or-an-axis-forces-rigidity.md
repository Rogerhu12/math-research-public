# A shared material normal angle to a direction, a center or an axis forces rigidity

**Proved.** Let $F_t$ be a continuous family in spatial $C^1$ of $C^2$ isometric immersions of a connected closed smooth surface $(M,g)$ in three-space. The time interval contains zero. Allow continuous choices of ambient frames and centers, using rigid motions first to put them at the usual coordinates. In any one of the following three tests, if the indicated scalar is independent of $t$ at **every material point**, then all $F_t$ are congruent by rigid motions respecting the labels.

| Test | Shared scalar | Assumption |
|---|---|---|
| Direction | $\lvert N\cdot e_z\rvert$ | None |
| Center | $\lvert N\cdot X/\lvert X\rvert\rvert$ | $X=F_t(p)$ avoids the origin |
| Straight axis | $\lvert N\cdot e_r\rvert$, $e_r=(x,y,0)/\sqrt{x^2+y^2}$ | The image avoids the axis |

Here $N$ denotes either unit normal. In particular, for a common metric the area density of the horizontal projection cannot stay fixed on the whole material surface in a nonrigid motion. This includes time-dependent shears of normal directions that keep their elevation, and permits arbitrary critical sets of the heights. The result applies to every genus. It leaves open changes of these scalar fields and hypotheses restricted to a proper part of the surface. The test concerns exact equality.

The main ingredient is a rigidity fact for a continuous family of solutions of an eikonal equation. It will first give shared heights or radii up to additive constants. We then treat the three different possibilities for the remaining coordinates.

## Fixed gradient length on a closed surface

Suppose $g$ is a $C^1$ Riemannian metric on a closed connected surface. Let $u_t$ be real $C^2$ functions continuous in $C^1$ with
$$
                   |du_t|_g=f\qquad\text{for every }t .                   \tag{1}
$$
Then $du_t=du_0$ for all $t$. In particular no differentiability in time or nondegeneracy of the critical points is necessary.

To prove this, let $\mathcal O=\{f>0\}$ and $m=f^2g$ there. The function $f$ is Lipschitz, and is $C^1$ on $\mathcal O$ by using $u_0$. The vector fields
$$
                        E_t=\nabla_m u_t
$$
have unit $m$ length and are $C^1$ on $\mathcal O$. By symmetry of the Hessian and constant norm, $\nabla^m_{E_t}E_t=0$. Each positive orbit of such a field is a unit speed geodesic which leaves every compact subset of $\mathcal O$ in finite time. Indeed $u_t$ increases at speed one and the oscillation of every $u_t$ is less than
$$
                       L=1+\sup f\,\operatorname{diam}_g M .
$$
The maximal positive time is less than $L$. A return to a compact subset arbitrarily late would permit continuation by the local existence time on that compact subset. In particular $f$ tends to zero along the orbit.

If the conclusion fails, at some point two members give different unit directions. On a small coordinate disk in $\mathcal O$, trivialize the unit tangent circles and choose an angular coordinate covering a subinterval of the parameter path on which the direction changes. More explicitly choose two times with distinct directions at the point and with the intervening directions in a single angular chart, using a short part of the continuous path. Shrink the disk so this holds throughout it and the two endpoint angles bracket the same open angle interval. Thus a nonempty open set of initial unit directions consists entirely of the above finite-time trajectories. Choose a compact subset $W$ of that set of positive measure for
$$
                  d\mu_m=dA_m\,d\alpha=f^2dA_g\,d\alpha ,
$$
where $\alpha$ is the unit tangent angle. Its base has $f$ bounded away from zero.

We show this is impossible, including at the stated regularity of $m$. Fix $\delta>0$ with $2\delta$ below the minimum on the base of $W$. Take a continuous function $\chi_\delta$ of $f$ equal to one on $[\delta,2\delta]$, between zero and one, supported in $[\delta/2,3\delta]$. Use the continuous function
$$
             b_\delta=\chi_\delta(f)\,|df|_g/f
$$
on $\mathcal O$, extended by zero elsewhere. Along each trajectory from $W$ the integral of $b_\delta$ up to the first time $f=\delta$ is at least $\delta$. This follows by taking the last preceding passage through $2\delta$ and using $|df/ds|\le |df|_g/f$.

For a smooth metric the natural unit tangent measure is invariant under the geodesic flow. To see the normalization, in cotangent coordinates the Hamiltonian $H=m^{ij}\xi_i\xi_j/2$ gives a divergence-free vector field $(H_\xi,-H_x)$ for coordinate volume. Its equations, identifying $\xi=m(\dot x,\cdot)$, are the geodesic equations. In each cotangent plane the coordinate volume element becomes $\sqrt{\det m}\,dH\,d\alpha$ by polar coordinates, so conservation of $H$ gives the claimed invariance on $H=1/2$ by restriction to thin shells.

For the $C^1$ metric here, approximate $f^2g$ in $C^1$ by smooth positive metrics $m_j$ on the whole closed surface. This is possible by smoothing the $C^1$ nonnegative tensor $|du_0|_g^2 g$ in charts with nonnegative weights and adding a small positive metric. Identify the unit directions over $W$ by normalization to $m_j$ length one. In these coordinates $d\mu_{m_j}$ tends uniformly in density to $d\mu_m$ over $W$. The smooth geodesics from each such initial condition converge up to the first hitting time of $\delta$ of the **original** trajectory. For this convergence it suffices to check uniqueness of the original geodesic at these initial data. If $V$ is its velocity and $E=E_t$ is a field realizing the initial direction, then on any alternative solution
$$
                    \nabla^m_V(V-E)=-\nabla^m_{V-E}E .
$$
A bound on $\nabla^m E$ on compact subsets forces $V=E$ by the linear norm inequality with zero initial data. The integral curve of $E$ is unique. Convergence now follows from uniform convergence of the geodesic vector fields on a compact neighborhood of the given finite orbit segment and subsequence compactness there. If an approximating trajectory exited such a neighborhood first, a limit up to the exit would contradict uniqueness in the same way.

On the smooth metrics use the full time interval $[0,L]$ and the nonnegative integrand $b_\delta$ pulled back from the base. The preceding convergence gives a pointwise lower limit of at least $\delta$ on $W$. Fatou's inequality and the smooth invariant measures therefore give
$$
 \begin{aligned}
       \delta\mu_m(W)
        &\le 2\pi L\lim_j\int_M b_\delta\,dA_{m_j}\\
        &=2\pi L\int_{\mathcal O}\chi_\delta(f) f |df|_g\,dA_g\\
        &\le 6\pi L\delta\,\operatorname{Lip}_g(f)
                           A_g\{0<f\le3\delta\}.
 \end{aligned}
$$
After division by $\delta$ the right side tends to zero as $\delta$ decreases to zero. This proves (1) forces a fixed differential.

## The three ambient functions

Use for $u$ respectively $z$, $\rho=|X|$ or $r=\sqrt{x^2+y^2}$. In each case its ambient gradient is a unit vector $e$, and $|du|_g^2=1-(N\cdot e)^2$ on the immersed surface. The result just proved gives
$$
                         u_t=u_0+c(t),\qquad c(0)=0 .
$$
Set $h=g-du_0^2$. Its rank is two where $|du_0|_g<1$ and one where $|du_0|_g=1$. The full rank set is nonempty, since $u_0$ has a maximum. It is the same set at all times.

### Direction

Remove the additive height by translation. For the horizontal maps $Y_t$ one has $dY_t^\top dY_t=h$. Thus
$$
                         dY_t=B\,dY_0
$$
for a $C^1$ field of plane rotations $B$ at each fixed time. At full rank the orientations agree by time continuity. At rank one a single nonzero column selects the unique rotation, and using that column in a neighborhood proves the claimed regularity. Locally let $\phi$ be its angle. Taking exterior derivatives shows $d\phi\wedge dY_0=0$ componentwise. At full rank $d\phi=0$. At rank one $dY_0(\nabla_g u_0)=0$, so $d\phi(\nabla_g u_0)=0$ there too. Thus $B$ is constant along the flow of $\nabla_g u_0$. From every point this flow reaches the open full rank set in finite forward time, since otherwise $u_0$ would increase forever at speed one. The time map of the $C^1$ flow carries a neighborhood into a region of constant $B$, so $B$ is locally constant everywhere. Connectedness and integration prove rigidity.

### Center

Use $\rho=\rho_0$ and $U_t=X_t/(\rho+c)$, a unit vector. On the full rank set these are local diffeomorphisms into the sphere, with metrics
$$
                G_t=U_t^*g_{\mathbb S^2}=\frac{h}{(\rho+c)^2}.
$$
Take $U_0$ coordinates locally, where $G_0$ is the sphere metric and $\rho$ is $C^2$. The change of curvature under a conformal factor $e^{2w}$ in dimension two is $e^{-2w}(K-\Delta w)$, with $\Delta$ the divergence of the gradient. This follows directly in isothermal coordinates from $K=-e^{-2v}\Delta_{\rm flat}v$ for conformal factor $e^{2v}$. Applying it to $w=\log\rho-\log(\rho+c)$ gives
$$
       (1-\Delta\log\rho)(\rho+c)^2+(\rho+c)\Delta\rho
                                  -|d\rho|^2=\rho^2 .                     \tag{2}
$$
The operators use $G_0$. Both here and in the next part, the coordinate changes for the displayed $C^2$ metrics can be taken through third derivatives. Indeed a $C^2$ local isometry has its second derivatives expressed by the Christoffel symbols and its first derivatives, hence these second derivatives are $C^1$.

At any one full rank point (2) is a polynomial equation for $c$, nonzero since setting $c=-\rho$ would give $-|d\rho|^2=\rho^2$. Continuity forces $c=0$. There is now a $C^1$ field of rotations $B$ in three-space carrying $(U_0,dU_0)$ to $(U_t,dU_t)$. As before use $U_0$ and one nonzero derivative for a local orthonormal frame and use time continuity for the other derivative. Differentiating $U_t=B U_0$ shows $B^{-1}dB$ kills $U_0$, so it is the cross product with $U_0$ times a scalar one-form $\eta$. Differentiating $dU_t=B dU_0$ gives $\eta\wedge dU_0=0$, since cross product with $U_0$ is invertible in its tangent plane. The same flow argument as for the direction shows $B$ constant, since $\eta=0$ at full rank and $\eta(\nabla_g\rho)=0$ at rank one.

### Straight axis

Write $r=r_0$, and use the horizontal angle $\theta_t$ locally. The covectors $d\theta_t$ are global even if the angle is multi-valued. We have
$$
       h=(r+c)^2d\theta_t^2+dz_t^2 .
$$
At a rank one point the common Hessian of $r_t$ in $g$ satisfies
$$
               \nabla^2_g r=(r+c)d\theta_t^2\le\frac{h}{r+c}.             \tag{3}
$$
Indeed the ambient Hessian is $(r+c)d\theta_t^2$, and its restriction has no second form correction there because $N\cdot e_r=0$. At any maximum of $z_0$ the normal is vertical, so the point has rank one, and equality occurs in (3) at time zero. The inequality there at time $t$ gives $c\le0$. Interchanging zero and $t$ using a maximum of $z_t$ gives $c\ge0$. Hence $c=0$.

At every rank one point (3) now fixes $d\theta_t^2$, and $h$ fixes $dz_t^2$. Both covectors are fixed by continuity in time. Consider any connected full rank component. It has a boundary in the rank one set by compactness, connectedness and the maximum of $z_0$. The ordered coframes
$$
                    (a_t,b_t)=(r\,d\theta_t,dz_t)
$$
are orthonormal in $h$ with the same orientation. Suppose the rotation between the coframes at zero and time $t$ is the identity somewhere in this component. Then it is the identity throughout. In fact if $(A_t,B_t)$ denotes the dual frame, the connection form defined by $\nabla^h A_t=\omega_t B_t$ satisfies
$$
             da_t=\omega_t\wedge b_t,\qquad db_t=-\omega_t\wedge a_t,
             \qquad \omega_t=-(B_t r/r)\,a_t .
$$
Here $da_t=(dr/r)\wedge a_t$, $db_t=0$. The difference $\omega_t-\omega_0$ is the differential of the local angle of the frame change. Its right hand side is smooth in that angle and zero at angle zero. Ordinary uniqueness along paths proves the assertion.

Consequently if any coframe is ever changed on this component, then at **every** point its directions vary over an interval as time changes. In the coordinates $(\theta_t,z_t)$ the metric is $r^2 d\theta_t^2+dz_t^2$, so
$$
               K_h=-\frac{r_{z_t z_t}}r=-\frac{(\nabla^2_h r)(B_t,B_t)}r .
$$
This follows from the same connection equations, or the Christoffel symbols of the diagonal metric. Constancy of this quadratic form on an interval of unit directions forces $\nabla^2_h r$ to be a scalar multiple of $h$.

To see the contradiction explicitly, use $(x,y)=(\theta_0,z_0)$ on a small rectangle. The cross and equal diagonal conditions are
$$
       r_{xy}-r_x r_y/r=0,\qquad
       r_{xx}-r_x^2/r+r r_y^2=r^2r_{yy}.
$$
Writing $\log r=P(x)+Q(y)$ from the first gives $P''e^{-2P}=Q''e^{2Q}=D$ constant. Integrating once yields
$$
         (P')^2=D e^{2P}+A,\qquad (Q')^2=-D e^{-2Q}+B,\qquad
                    |dr|_h^2=A+B r^2 .
$$
The constants $A,B$ in the last identity agree on overlapping rectangles if $r$ takes two values on the overlap. If $r$ is constant on any open set, the two ordinary equations with zero derivatives there force it constant on the entire rectangle, and then throughout the component by continuation. Thus in either case $|dr|_h$ is bounded on the component. But inverting $h=g-dr^2$ gives
$$
                 |dr|_h^2=\frac{|dr|_g^2}{1-|dr|_g^2},
$$
which diverges at its rank one boundary. This proves that the coframes never change. Integrating the two fixed covectors proves rigidity by a rotation about the axis and an axial translation, also when the angle has nonzero periods.

The direction test in particular precludes completing a pose family solely by preserving the height of every material layer. The center and axis tests allow the radii initially to be unspecified across poses. A construction can instead leave these angles free in a part of the moving region.
