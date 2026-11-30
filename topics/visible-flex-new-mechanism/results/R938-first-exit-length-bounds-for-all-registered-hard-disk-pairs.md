# A first-exit lower bound for every registered path between the two scale-four hard disks

Consider the [complete marked reference sphere](R938-a-complete-marked-reference-sphere-with-a-large-bending-disk-and-one-frozen-metric.md). Fix one time and one lower interior point $B$, one upper point $U$ and a fixed material path between their labels. Denote by $\Lambda$ any valid upper bound on its current length. For example the radial path to the same material angle has upper bound $\sqrt{1+10^{-6}}\int\sqrt{g_{ss}}\,ds$ under the radial component condition. Allow arbitrary current upper material registration and rigid pose, with corresponding unit normal $N_U$. Require reach at least $r>0$. The exit below runs around the entire actual lower boundary. Only the hard pieces and the material length upper bound are needed; the unknown shoulder may have arbitrary position or connection.

Use the lower disk's [actual generating coordinates and marks](R938-upper-cap-motions-that-clear-both-whole-hard-disks.md). If $u$ is the abscissa along its generator and $v$ its ruling coordinate, define $k(u)=\int_0^u\nu(w)dw$ with $\nu=\sqrt{C'^2+J'^2}>0$. For the ideal unit-speed generator one can use $k=u$. With a finite common polynomial primitive both $k$ and its frame must be evaluated from the actual derivatives. In the developed coordinates $\xi=(k,v)$ the lower first form is Euclidean away from the marks; at each mark it is $I+dh\otimes dh$, since that complete mark lies on the initial straight horizontal piece. In particular, for any exit $W$ from the lower disk and $S=|\xi_W-\xi_B|$, the initial length to $W$ is at least $S$.

On the hard boundary define $D_W=(\cos\theta_W,0,-\sin\theta_W)=(C',0,-J')/\nu$. With $\xi_W-\xi_B=(d_1,d_2)$ and $S>0$, the estimated unit exit tangent is
$$
 T_W=(d_1D_W+d_2e_y)/S .
$$
For a shortest arc from $B$ to $U$ of length at most $\Lambda$, let $T$ be its actual unit tangent at the first exit. Whenever $\Lambda\le 4$ one has $\angle(T,T_W)<3\cdot10^{-15}\Lambda$. For paths missing the marks the angle is zero. To prove the uniform estimate, write a mark as its amplitude times $(1-|z|^2)^4(1+|z|^{2+g})$, on the unit disk in scaled horizontal coordinates, where $g\in[1/4,2/5]$. The first and Hessian norms of the first factor are at most $8,56$; those of the second at most $2.4,3.36$. Its value is at most $2$. Thus $|Dh|<19(96)2^{-41}<10^{-9}$ and $\|D^2h\|<155(96)^2 2^{-41}<7\cdot10^{-7}$. The supports are disjoint. The Christoffel quadratic in velocity is $Dh\,D^2h[\dot\xi,\dot\xi]/(1+|Dh|^2)$, with $|\dot\xi|\le1$. The developed velocity of a unit physical geodesic therefore has acceleration of norm below $7\cdot10^{-16}$. At the boundary its developed velocity has norm one. For initial arc length $s$, integrate backwards to obtain $|(\xi_W-\xi_B)/s-\dot\xi(s)|\le7\cdot10^{-16}s/2$. Passing to the unit chord and using chordal angular distance gives the stated bound. The developing frame at $W$ is an isometry into the tangent plane.

Set $d=|U-W|$. For any constant unit direction $e$, take
$$
 \alpha=\max\{0,\angle(T_W,e)-3\cdot10^{-15}\Lambda\},
 \qquad \beta=\arcsin|e\cdot N_U|.
$$
For $a\in[0,\pi]$ and $l\ge0$ write
$$
 F_r(a,l)=c-r\sin a+r\sin(a-c/r),\qquad c=\min(l,ra).
$$
This is the loss of longitudinal projection allowed by curvature at most $1/r$ over an initial arc of length $l$ at angle at least $a$. For a final arc use the same forward tangent orientation integrated backwards. If the actual remaining arc length is $L'$, any $0\le z\le d$ allocates disjoint initial and final intervals of lengths $z$ and $d-z$, since $d\le L'$. Consequently
$$
 L'\ge e\cdot(U-W)+F_r(\alpha,z)+F_r(\beta,d-z).
$$
The right side is maximized by $z=\operatorname{clip}((d+r(\alpha-\beta))/2,0,d)$. Indeed the uncapped derivative $1-\cos(a-l/r)$ decreases to zero; equalizing the two remaining angles gives the displayed split, with either endpoint or both saturated allowed. This form also pays the two turns when the full end intervals overlap, using no direction assumption on the interior. These projection estimates extend the [two identified meridians](R938-the-opposite-registered-meridian-restricts-the-upper-cap-translation.md) to freely selected lower and upper labels.

For each exit $W$ let $H(W)$ be the maximum of $S+d$ and of $S+e\cdot(U-W)+F_r(\alpha,z)+F_r(\beta,d-z)$ over any chosen directions. The necessary condition for that pose and pair is
$$
 \inf_{W\in\partial \mathrm{lower\ disk}} H(W)\le \Lambda .
$$
The order of these extrema matters: the unknown exit may depend on the pair and the pose. One may impose this condition for all registered pairs. A greater value at one hypothesized exit alone does not rule out that pose. Compactness of the induced closed metric supplies an actual shortest curve. Before first exit it is an intrinsic geodesic of the prescribed disk; on the entire completed surface its spatial curvature is bounded by $1/r$. Thus this test uses no derivatives of a nearly isometric shoulder metric. It applies to the physical hard pieces specified in the premises.

For use with an exterior interval cover, let a closed cell of exit angles have center $\theta$ and halfwidth $h$, with $u=R\cos\theta$, $v=R\sin\theta$. Let $V=R\max(1,\sup\nu)$ and choose $S_*>0$ no larger than the developed chord to any exit in the cell; one available lower bound is $\max(0,S(\theta)-Vh)$. Both $W$ and $\xi_W$ move by at most $Vh$. The developed unit chord turns at angular speed at most $V/S_*$. The boundary frame turns at speed at most $R\sup |d\theta_W/du|$, using the actual generator and including its straight portions. Hence a valid lower angle throughout is the center value $\angle(T_W,e)$ minus the mark error and minus $h(V/S_*+R\sup |d\theta_W/du|)$, clipped below by zero. If $S_*=0$, simply take the lower angle zero or subdivide. In both bounds defining $H$, replace $S$ by the valid cell lower bound $S_*$. In the formula take the lower chord $\max(0,d(\theta)-Vh)$ for the available split (and for the direct chord bound), and subtract $Vh$ from the center value of $e\cdot(U-W)$. All terms remain lower bounds on the entire cell. Taking the minimum over all covering cells then gives a valid lower bound for the infimum. Raw point sampling of exits does not supply that lower bound. This argument certifies a full set of exits for a specified pair; to exclude a continuous family of upper poses one must also cover those poses or supply a separate uniform estimate.
