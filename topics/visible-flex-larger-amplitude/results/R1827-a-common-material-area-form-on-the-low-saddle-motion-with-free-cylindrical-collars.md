# A common pointwise area form on the entire low saddle motion with all hard unit balls retained

**Status.** Proved. For the low, zero-yaw belt and two disks of [R1819](R1819-a-closed-low-saddle-sphere-avoiding-every-hard-unit-normal-ball.md), there is a single strongly spatial-$C^2$ motion of embedded spheres with exactly the same area form at every material point. It preserves genuine open collars of all three hard pieces, the full hard-based unit rolling inequalities, and $D_0\le9.962$. Some times arbitrarily close to the terminal time have both material displacement greater than $.2D_0$ and positive image displacement. The two remaining independent components of the first form and the reach test for free--free pairs are open on this motion.

## A free cylindrical patch with room to increase the radius

Use the material and the true expanded belt of R1819. Its upper free shoulder contains a smaller genuine outward collar of the belt $Y=w=1.04$. Write $d=6.54$, $w_*<1.043$ for a width through which that genuine collar has been retained. Take $w<w_1<w_2<w_*$. At a turn of the upper collar take
$$
 |X-(j+1/2)d|<.02,\qquad w_1<Y<w_2 .
$$
For the actual belt parameters, $|c|\le1$, $|s|\le1/\sqrt2$. Thus $|u|=|c(X-(j+1/2)d)-sY|<.02+1.043/\sqrt2<.76<\pi/4-.0001\le B-.0001$. This is a round cylinder of radius one at every time, with the outward unit normal, one outward principal curvature $+1$ in the convention $dn$, and the other zero. It has positive star support. Its material area element is $dX\,dY$. Choose one smaller compact rectangle inside it and include its half-turn copy. The lower copies are determined by the quarter-turn reflection of R1819. All the chosen compact rectangles stay in the free part.

Every point of these rectangles is at distance strictly greater than one from each *original* hard outer center. For an outer center $V_Q=Q+n_Q$ of the belt, the genuine enlarged collar lies in the same supporting half-space through $Q$ as the convex center body with its unit outer parallel surface. In that half-space the closed ball of center $V_Q$ and radius one touches only $Q$. The enlarged collar point is different from every original belt point by embeddedness. For disk centers the strict mixed-piece inequalities persist on a small true extension, as in R1819. Compactness gives a single positive clearance, uniform in time. On a ray from the origin through any of the rectangles, its current radius is at least the far endpoint of every original hard inside ball which meets the ray. Increasing the radius along that ray preserves this inequality.

Choose the radial completion from R1819 smooth on the open shoulders, with its genuine material coordinates on smaller collars. This choice can be made smooth up to both sides inside each shoulder. In polar slope and unwrapped azimuth coordinates, extend the two genuine boundary azimuth functions by freezing their radial arguments with smooth cutoffs. A convex interpolation of their lifts has positive angular derivative and can equal each genuine function on a smaller collar. At fixed world azimuth extend the two positive slope derivatives from the edges on narrow collars. Add a positive middle density with a scalar coefficient chosen so its integral gives the residual slope gap. The collars can be chosen sufficiently narrow, uniformly on the compact parameter and angle space, because the full gap is strictly positive. Integrating this density gives a smooth slope increasing from one genuine edge to the other, equal to both genuine slope functions on smaller collars. This supplies the smooth material registration of the smooth radial partition in R1819. This parametrizes the radial graph chosen in R1819. In particular all data used below are smooth on each compact subannulus, and the metric is the prescribed one on true end collars.

On the moving compact rectangles the true hard continuation at time zero has radius at most $4.98$, strictly below $4.981$. Hence there is $\eta>0$ such that one may increase the **squared** radius by any amount in $[0,\eta]$ on the supported rays, retaining the initial ceiling $4.981$ and the outer-ball clearance. Take a radial graph over the original direction sphere. Its positive radius automatically preserves embeddedness under every such smooth perturbation. The inequalities extend to the unchanged complement and all hard inner and outer balls by R1819. This remains valid for arbitrarily large spatial derivatives of the perturbation. It is an assertion about hard centers.

## Equalize the total area by a finite smooth physical modification

On the upper shoulder use the actual squared world radius $v_t(\omega)=|P_t(\omega)|^2$. Relative to the area of the ordinary unit direction sphere the physical area density is
$$
 {\cal A}(v,dv)=\sqrt{v^2+\tfrac14|dv|^2}.
$$
Indeed for $P=\rho\omega$ the first form is $\rho^2 g_{\mathbb S^2}+d\rho^2$, where $d\rho^2$ denotes $d\rho\otimes d\rho$, and $v=\rho^2$. Thus the displayed integrand is a norm of $(v,dv/2)$ and is convex. The domain of directions of the shoulder may vary in time. At a fixed time a change of radius on that domain leaves its directions fixed.

Use a smooth cutoff supported inside one chosen rectangle, equal to one on a smaller rectangle, copied with its symmetries. Push it to the direction sphere by the genuine cylinder's angular projection. Multiply it, before that projection, by $(2+\sin(n[X-(j+1/2)d]))/3$ and call the resulting upper bump $\chi_{t,n}$. Choose copies using their own reference coordinates so the bump is invariant under the upper half-turn. It is smooth, nonnegative, and bounded by one. Test $v_t+\lambda\chi_{t,n}$ for $0\le\lambda\le\eta$, and reflect to the lower shoulder. Denote the upper shoulder area by $A_t(\lambda,n)$. The original area $A_t(0)$ does not depend on $n$.

The first derivative at zero is positive, uniformly for all times and positive integers $n$. On these true cylinders the radial velocity vector is $\chi_{t,n}\omega/(2\rho)$ and its outward normal component is $\chi_{t,n}(P\cdot n_P)/(2\rho^2)$. The first derivative of the area for a compactly supported variation with this normal component is the integral of that component times $\operatorname{tr}(dn)=1$. This follows by differentiating the area element, integrating the tangential divergence, and using the zero boundary trace. Positive star support, compactness and the plateau where the multiplying factor is at least $1/3$ give a uniform positive lower bound $c_*$. Convexity implies $\partial_\lambda A_t(\lambda,n)\ge c_*$ throughout the interval.

There is a growing, uniform lower bound on $A_t(\eta,n)$ as $n$ increases. On the subrectangle on which the cutoff is one, its angular projection is uniformly nonsingular in time and the induced coordinate changes and Jacobians have uniform bounds. The integral of $|d\chi_{t,n}|$ in spherical area there is bounded below by $c_1 n$ for all sufficiently large $n$ and a fixed $c_1>0$, since the integral of the absolute cosine on the fixed $X$-interval is bounded below. The triangle inequality gives on this subrectangle
$$
 \int {\cal A}(v_t+\eta\chi,dv_t+\eta d\chi)
 \ \ge\ \tfrac\eta2\int |d\chi|-\tfrac12\int |dv_t| .
$$
The second integral is uniformly bounded. Choose a finite $A_*>\max_t A_t(0)$, then choose **one finite integer** $n$ large enough that $\min_t A_t(\eta,n)>A_*$. At this fixed integer each phase has a unique $\lambda(t)\in(0,\eta)$ giving area $A_*$. Strict monotonicity and compactness give continuity, and the implicit function theorem gives smoothness wherever the input is smooth in time. Each final surface uses the same fixed frequency. The allowed area range at a fixed frequency is finite.

The upper and lower shoulders now have individually constant equal areas by reflection. The remaining components already have their fixed prescribed metrics. The normal balls based on hard points avoid every point on each resulting surface by the preceding ray argument. Radius equality at a free point need not control a ball based at that free point.

## Restore the same area form at each fixed material point

On the upper annulus write the present area form as $a_t(s,q)\,ds\,dq$, with $0\le s\le L$ and $q$ periodic. It is smooth, positive, and agrees for all $t$ on the two genuine end collars. Equality of its total integral to that of $a_0$ has just been obtained. Here $a_0$ denotes the **modified** initial surface's area density. Let
$$
 f=a_0-a_t,\quad h(q)=\int_0^L f(s,q)\,ds,\quad H'(q)=h(q).
$$
Since $h$ has zero mean, take the periodic primitive $H$ with zero mean. Choose a smooth $b(s)$ supported away from the two collars and of integral one. Define the coordinate vector density
$$
 Y^q=b(s)H(q),\qquad
 Y^s=\int_0^s[f(v,q)-b(v)h(q)]\,dv .
$$
Its divergence $\partial_sY^s+\partial_qY^q$ is exactly $f$, and both components vanish on the two smaller end collars. At the right collar this uses $\int_0^L f(v,q)\,dv=h(q)$ at each angle.

For $0\le z\le1$ put $a_z=(1-z)a_0+za_t$. Integrate the time-dependent coordinate vector field $Y/a_z$ through parameter $z$, starting with the identity. Its flow $\Phi_z$ fixes both collars pointwise. Differentiating its pulled-back area form gives $\Phi_z^*[(a_t-a_0+\operatorname{div}Y)\,ds\,dq]=0$ for the derivative. Consequently $\Phi_1^*(a_t\,ds\,dq)=a_0\,ds\,dq$. Dependence on physical time $t$ is continuous in spatial $C^2$ for the smooth data used here. The construction commutes with the half-turn, by the zero-mean choice of $H$. Copy the map to the lower shoulder by the actual space-material symmetry and extend it by identity on all hard parts. The material movie obtained by composition has exactly the same area form throughout the sphere.

At time zero its radius is at most $4.981$ everywhere. The original hard opposite labels give terminal material displacement $>2.04$ under the full Euclidean group, hence still $>.2D_0$ on a time interval near the terminal phase. The true wide disks and their variable center principal curvatures persist. On the new initial sphere all possible congruent disk centers are intrinsically separated, using the full radial length of the disk to its boundary as in R1811. There are finitely many. At its center the squared curvature norm is $a^2+(1/36)^2/a^2$, with $a$ strictly increasing, so each such value occurs at at most two times. The image is therefore noncongruent at some times on that material interval.

## What remains for the complete metric and the free tube

With the area gauge just obtained, the endomorphism $B_t=g_0^{-1}g_t$ is positive self-adjoint and has determinant one. For $e=\operatorname{tr} B_t-2\ge0$ its larger eigenvalue is
$$
 1+\tfrac12(e+\sqrt{e^2+4e}).
$$
Thus the complete metric is exact precisely when this nonnegative scalar vanishes everywhere. The same formula bounds all three normalized errors using the operator norm relative to $g_0$. A square-root loss occurs when estimating a metric discrepancy from small positive trace excess.

There is also a low-frequency alternative when comparing nearby actual shapes. Use the smooth cutoff alone, with no oscillating factor, and keep the same positive lower bound argument. If $\max_t A_t(0)-\min_t A_t(0)<c_*\eta$, one can choose a common area in the overlap of the resulting intervals. The required amplitude is at most the target area increase divided by $c_*$. For this one fixed bump the spatial $C^2$ change in physical positions is bounded by a fixed constant times the amplitude. If the starting images already have a strict uniform tube margin above a prescribed radius, a sufficiently small such physical change preserves the margin, by compactness of the embedded normal product on a slightly smaller closed interval. The subsequent area registration leaves all images intact. Neither a starting free-tube margin at $.1D_0$ nor this area-spread bound has been verified on the present low shoulders. The general finite-frequency argument proves the area identity without paying the free-pair tube or the two remaining metric conditions.
