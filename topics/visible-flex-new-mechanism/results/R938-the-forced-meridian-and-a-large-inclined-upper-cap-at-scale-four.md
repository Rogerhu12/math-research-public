# The forced meridian of the scale-four sphere and a large inclined upper pose

Use the [registered meridian and its true length](R938-motion-forced-on-the-upper-hard-cap-of-the-scale-four-reference.md) and the [hard-disk geometry](R938-upper-cap-motions-that-clear-both-whole-hard-disks.md). In the original material let $B$ be the lower point $u=1,v=0$ and $U$ the upper point $r=.505,p=0$. From $B$ towards $U$ the registered curve initially moves along increasing lower-generator $u$. Its initial metric length $L$ satisfies $1.926<L<1.960$. In initial cylindrical rings the points at $p=\pm\pi/2$ have identical $u=0$ and opposite $v=\pm(R+c)$; their other two coordinates coincide by the given field. The quarter's $c>.2997$ gives $D_0\ge2(R+c)>2.6094$. The problem's reach lower bound thus implies normal curvature bounded in absolute value by $1/.26094$, and in particular by $1/.26$.

## The exact fixed-metric meridian has a prescribed initial direction

The reference and its metric in a neighborhood of the whole $p=0$ curve are invariant under reflection $p\mapsto-p$. None of the three marks lies in that neighborhood. In these coordinates $g_{sp}=0$, $\partial_sg_{sp}=0$ and $\partial_pg_{ss}=0$ on $p=0$. Hence $\Gamma^p_{ss}=0$ there, and $\Gamma^s_{ss}=\partial_sg_{ss}/(2g_{ss})$. Reparametrizing by the actual arc length cancels the latter term. Thus for any exact isometric immersion the spatial meridian has zero tangential acceleration, with no geodesic uniqueness assumption. Terminal initial tangent from $B$ is $(\cos\Theta,0,-\sin\Theta)$ and $B_z<-1.900$.

For any unit-speed curve with curvature at most $1/r$ and initial angle $\gamma$ to $+e_z$, its projected displacement is at most $L-r(\gamma-\sin\gamma)$ when $L\ge r\gamma$: integrate $\cos(\gamma-s/r)$ on $0\le s\le r\gamma$, then bound the remaining projection by its length. Here $r=.26094$, $\gamma=\pi/2+\Theta=\pi-1/1024$ and the indicated turn interval fits. It follows for *every* upper pose and any intrinsic upper angular choice that the registered point must obey
$$
 U_z\le B_z+L-.26094(\pi-1/1024-\cos\Theta)<-.758 .                 \tag{1}
$$
The lower turn's outer junction is entirely free in this statement. Equation (1) assumes exact equality to the fixed metric, which is what makes this known material meridian a geodesic.

## A finite-tolerance exclusion for the old translated, unregistered upper disk

Prescribe the original lower disk and terminal upper translation $-e_z/4$, zero internal angular phase, and any additional spatial yaw. The upper point then has $U_z=.505^2/4-.25>-.187$ and $|n_U\cdot e_z|=(1-(.505/4)^2)/(1+(.505/4)^2)>.968$. Assume only the required radial metric tolerance on the one registered meridian and the stipulated reach. This gives an actual path of length less than $1.960\sqrt{1+10^{-6}}<1.960001$ from $B$ to $U$. Take an actual intrinsic shortest geodesic on the complete closed immersion between those points. A minimizer exists by compactness. Its arc-length Euler equation in local coordinates with $C^1$ induced metric gives a $C^2$ geodesic and hence curvature at most $1/.26$. The proof controls that curve even though the registered material meridian itself need not be a geodesic under the perturbed metric.

Up to its first exit from the lower disk or its first encounter with a mark, the geodesic is a straight segment in the intrinsically Euclidean $(u,v)$ coordinates. If it encounters a mark, the first portion has length greater than 1.4 from $u=1$, since the rightmost marked abscissa is below $-.417$. Its height there is $-1$ up to the tiny downward dent, so reaching $U$ then costs more than $.813$ additional length. Otherwise let $z\in[-1,1]$ be its initial unit direction's $u$ component. The length to its first exit and the exit abscissa are
$$
 s=-z+\sqrt{R^2-1+z^2},\qquad u_e=1+sz .
$$
The exit vertical tangent component is $-z\sin\theta(u_e)$, and the vertical separation remaining is at least $U_z+1+J(u_e)$. If a tangent has vertical component $w$, the directed turning debit to the upward direction is $r f(w)$, where $f(w)=\arccos(w)-\sqrt{1-w^2}$. At the upper endpoint every unit tangent makes angle at least $\arcsin(.968)$ with the vertical, so its debit exceeds $.26(\arcsin(.968)-.968)>.088$. For $z\ge0$ or $-.2\le z<0$ the exit lies on the terminal straight piece, with $u_e>.91$. The remaining vertical distance exceeds 1.5, whereas the two disjoint end comparisons require only $.26(\pi+\pi/2)<1.226$. Here the end comparison uses the lower bound on the final angle, at most $\pi/2$; it does not require the actual angle to be acute.

* If $z\ge.04$, then $s\ge.005$, $J(u_e)\ge J(1)>.901$ and the exit debit is greater than $.158$. Indeed $-z\sin\Theta<-.0399$. Total length then exceeds $.005+.813+.901+.158+.088>1.960001$.
* If $0\le z<.04$, then $s>\sqrt{R^2-1}-.04>.060$, with exit debit at least $.26(\pi/2-1)>.148$. The same contradiction follows.
* Write $z=-d$ with $0<d\le.2$. Since $0\le J'\le1$, $s+J(u_e)\ge J(1)+(1-d)s>.901+.080$. The exit debit is at least $.26 f(.2)>.10$, again giving a contradiction.
* For $.2\le d\le.75$ one already has $(1-d)s\ge2d(1-d)\ge.32$, and no turning debit is needed. For $d\ge.75$, $s\ge1.5$ and $J(u_e)\ge0$ suffice.

This rules out that specific terminal upper pose even if the whole intervening shoulder can change and its metric merely meets the radial tolerance. The proof uses the exact prescribed mathematical hard disk; for a finite stored cylindrical primitive with varying speed one must instead use its true developed coordinate $w(u)=\int\nu(u)\,du$ before applying the exit calculation. Increasing the upper disk's spatial tilt or changing its material registration changes the hypothesis.

## A large pose that clears all pairs between the two hard disks for the whole motion

Set $Q(t)=R_y(t)$ with positive convention $Q(t)e_z=(\sin t,0,\cos t)=v_t$, and translate the upper disk by $b=(.74t,0,-.62t)$ for $0\le t\le1$. Keep zero intrinsic upper phase and the original lower motion. The lower source normal directed upward is $m=(\sin\theta,0,\cos\theta)$. The maximum of $v_t\cdot F$ over the lower disk occurs where $\theta=t$, since its $u$ derivative is $\sin(t-\theta)$. This material abscissa exists because $\mu\Theta\ge t$ and the generating interval is wholly inside the disk. At $t=0$ use any initial straight point. The same maximizer applies to each of $F\pm.28m$: the scalar derivative is $(1\pm.28\theta')\sin(t-\theta)$ with the factor positive. Their supports are respectively that of $F$ plus or minus $.28$. On a mark, the position changes by less than $2^{-30}$ and its unit normal by less than $10^{-7}$, changing these bounds by less than $10^{-6}$.

Writing $a=-.1$, integrate up to the maximizing abscissa and use that $du-(.34/\mu)d\theta$ is nonnegative on the bend with total mass $e=1/256$. This gives
$$
 \max v_t\cdot F\le-\cos t+a\sin t+(.34/\mu)(1-\cos t)+e\sin t .
$$
The minimum upper projection is at least $v_t\cdot b-.064$, and the upper normal makes angle less than $.253$ with $v_t$. The gap between the projected positions exceeds
$$
 (1-.62t)\cos t+(.74t+.1)\sin t-.064-(.34/\mu)(1-\cos t)-e\sin t-10^{-6}>.59 .
$$
Indeed $\cos t\ge1-t^2/2$, $\sin t\ge5t/6$, $\mu\ge t$, and $e<.004$ give a lower bound $.93599-.711t+.1166t^2+.31t^3$. The tangent lines of the last two monomials at $t=.75$ give a bound greater than $.595$ throughout $[0,1]$. Therefore all points of the two disks are separated by more than $2(.28)$, giving both normal signs in both source orders. Between upper inward and lower outward centers the separation is at least the position gap. Between upper outward and lower inward centers it is at least the gap minus $.28(1-\cos .253)$, still larger than $.56$. The lower tip and entire initial sphere are unchanged, so the original macroscopic witness against that entire initial image remains greater than $.895$. These full-time estimates use the analytic generating law; a numerical full-sphere solver measures its own stored hard disks and both orders.

## A complete, curvature-controlled terminal meridian

For this same large pose the meridian can join the actual positions, tangent directions and accelerations of *both* hard ends with its true registered scalar metric. In the $xz$ plane use heading from positive $x$ toward positive $z$. The initial heading is $A=-\Theta$ and the final inward Enneper heading is $B_1=\pi+2\arctan(.505/4)-1$. Thus $3.94<B_1-A<3.98$. Write $t_\gamma=(\cos\gamma,\sin\gamma)$ and $n_\gamma=(-\sin\gamma,\cos\gamma)$ in this plane, and $d=U-B$. Direct substitution gives
$$
 .80<d_x<.84,\qquad .88<d_z<.92 .
$$
For example $B_x$ is within $1/256+.00034$ of $-.1+.34\sin\Theta+(1.1-.34\Theta-1/256)\cos\Theta$, and $-1.908<B_z<-1.900$. For the upper point use exactly $Q(1)(.505-.505^3/48,0,.505^2/4)+b(1)$. These inequalities and the elementary angle bounds give $-.70<(n_{B_1})_x<-.66$, $-.75<(n_{B_1})_z<-.71$, $(n_A)_x>.99999$, $0<(n_A)_z<.001$.

A left circular turn of radius $r$, then a straight segment in heading $\gamma$, then a second left turn of the same radius have displacement $r(n_A-n_{B_1})+h t_\gamma$. Set $h t_\gamma=d+r(n_{B_1}-n_A)$, and let
$$
 H(r)=r(B_1-A)+|d+r(n_{B_1}-n_A)|.
$$
For $.28\le r\le.4$ both components of the latter vector are positive, hence $A<\gamma<B_1$ and $h>0$. At $.28$ the straight length is below $\sqrt{(.84-.28(1.6599))^2+(.92-.28(.71))^2}<.815$, hence $H(.28)<1.930$. To compare with $1.926$ use the endpoint formula above more tightly: $U_z<-1.006$, $B_z>-1.908$ give $d_z<.902$, and $U_x<1.066$, $B_x>.235$ give $d_x<.831$. Then $h<.798$ and $H(.28)<1.913$. At $.4$, $h>.88-.4(.751)>.579$, so $H(.4)>2.15$. Throughout, $H'(r)\ge B_1-A-|n_{B_1}-n_A|>1.94$. There is a unique radius $r\in(.28,.4)$ in this family for the registered length $L$.

To obtain a smooth curve with strict curvature below $1/.28$, reserve a short genuine hard arc at each end, moving their matching positions and headings by quantities tending to zero with the reserved lengths. The initial straight part and the rotated upper reference germ have curvature strictly below $1/.28$; the upper radial Enneper curvature has magnitude $\frac12(1+(.505/4)^2)^{-2}$. Replace the four circular curvature jumps by smooth ramps of small arc length, constant in a neighborhood of each attachment or equal there to the corresponding end-germ curvature. For prescribed $r,\gamma,h$ adjust the length of each constant-curvature part to retain its specified total turn: the added signed turn is the integral over the ramps and the remaining positive constant rate is $1/r$. All these parts remain of positive length. The resulting position and length mapping converges in $C^1$ in the three parameters to its circular/straight counterpart as the ramp and germ lengths tend to zero. This follows directly by integrating sine and cosine of the integrated bounded ramp profiles and by differentiating with respect to $r,\gamma,h$ in compact neighborhoods where the constant segments stay positive. The limiting Jacobian is nonsingular: after resolving the vector equation for $h,\gamma$ its scalar length derivative is $H'(r)>0$, while the vector Jacobian in $h,\gamma$ has determinant $h$. The implicit function theorem therefore restores the exact endpoint displacement and length with a strict curvature margin, preserving the actual end germs. Pull back the resulting unit-speed curve by the cumulative true initial arclength of the $p=0$ path. It realizes that prescribed radial metric and the two hard radial two-jets on the whole meridian. Other angular labels, the two transverse metric components, self-contact, and the complete sphere at intermediate times require separate construction.
