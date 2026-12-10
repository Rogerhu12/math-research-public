# Every oblique vertical section must also pay the common radial length

Use the [true forced cap](R940-the-true-beta-rim-forces-global-support-and-uniqueness-of-a-common-positive-filling-and-both-material-mirrors.md) with a radial intrinsic disk. In coordinates in which the bare waist lies at height zero, write $P=X_b(s)$ and $N=N_b(s)$ for a true rim pair. Set $e=P_h/|P_h|$, $w=e_z\times e$,
$$
 b_e=\operatorname{atan2}(N_z,N\cdot e),\qquad n(t)=e\cos t+e_z\sin t .
$$
For the supported convex extension $C$ of the physical cap, $h_C$ its homogeneous support, and any bounded measurable real $\lambda(t)$,
$$
 L\le \int_{b_e}^{\pi/2} h_C(n(t)+\lambda(t)w)\,dt-P\cdot n'(b_e).
 \tag{1}
$$
Here $L$ is the actual common pole-to-rim length. The inclination multiplier can be chosen separately at every latitude. A direction with no tilt often wastes the information from the two true planes flanking this section.

For the particular rim, the map $s\mapsto e$ increases once around the entire horizontal circle. Indeed the [certified boxes](R940-the-true-transverse-beta-rim-has-complete-rolling-center-exposure-and-a-closed-thick-reflected-sphere-with-a-moving-circular-seat.md) give $P\cdot N>.338$, $N_z<0$, $|P|<1.45$, and the frame estimates to $.42$ and across $1/8192$ give $V_z>.89$, $|V_h|<.46$ and $P_z>.37$. The last height follows by integrating $V_z$ on this same interval. Hence $P_h\cdot N_h>0$, and
$$
 (P\times T)_z=(P\cdot N)V_z-(P\cdot V)N_z>0:
$$
use $P\cdot V\ge .37(.89)-1.45(.46)$ and $|N_z|\le |V_h|<.46$. The azimuth degree is the same as that of $N_h$ by the positive dot product.

The vertical plane cuts the body in a planar convex set with nonempty interior (the plane passes through the axis of the two mirrors). Its boundary contains the polar point on that axis and the two rim points of opposite azimuth. The upper arc from the pole on the positive horizontal side lies on the cap until the unique positive rim crossing: at the pole the strictly convex smooth patch is open in the body boundary, and its only possible exit is at the true rim. Equivalently apply the inverse Gauss chart on the open patch. At the rim the projected spatial normal has direction $n(b_e)$, at the pole it is vertical, and between them the planar outer normal turns monotonically by convexity. The standard planar length integral on this arc uses the support of the **section**, with zero pole derivative and initial derivative $P\cdot n'(b_e)$. It is valid by interior exhaustion up to the parabolic endpoint. Every point of the section has zero $w$ component, so the section support is at most $h_C(n+\lambda w)$ for every real $\lambda$. The arc is an actual path on the material disk between pole and rim; its length is at least $L$ by integration of the radial component of velocity. This proves (1).

For two opposite caps with the same boundary after inversion, take the same function $\lambda$ in both inequalities. Their mean has the following upper bound for each integrand with $u=n+\lambda w$:
$$
 r|u|+\sup_{y\in{\cal P}}u\cdot y,\qquad
 {\cal P}=\{y: |y|\le D_0/2-r,\quad
 y\cdot N_b(s)\le X_b(s)\cdot N_b(s)-r\ \text{for every }s\}.
$$
Indeed for common normals above the graph the two opposite inner balls yield this norm bound on the averaged center, and the half-spaces follow from the supported inward offsets. For normals below the graph the exterior support is itself the maximum over the common rim centers, which satisfy the same bound by their opposite balls. The supports are homogeneous on both sides. The right side can be further cut by the average center pole height. This uses no isometry of the average position. It bounds the **average of the two actual lengths**, to be compared with lower bounds for that same average. For one cap alone the norm constraint requires its own enclosure.
