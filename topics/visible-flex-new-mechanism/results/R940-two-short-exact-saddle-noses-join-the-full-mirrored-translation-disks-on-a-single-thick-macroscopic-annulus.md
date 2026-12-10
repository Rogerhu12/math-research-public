# Two short exact saddle noses join the complete mirrored translation disks on one thick macroscopic annulus

**Proved.** Keep both full [clipped translation disks](R940-a-finitely-bending-thick-translation-disk-has-a-complete-flat-outer-annulus-and-four-moving-planar-open-seats.md) and their original marked correspondence and reflection in $z=-H$, $H=1.015$, for $.02\le\lambda\le1$. Replace the long return by two disjoint, short, positive-width bridges at the **middles** of the two transverse edges. This gives a connected embedded $C^2$ annulus on one fixed metric, continuous in $C^2$, with the following properties:

* On the whole annulus, for every phase and every ordered pair of its points,
$$
 2\cdot .995\,|\mathcal N(P)\cdot(Q-P)|\le |Q-P|^2 .
$$
* At the initial phase all the annulus points and all their inward unit balls fit inside a ball of diameter less than $9.78$.
* The unchanged marks give $\delta_{\rm mat}>2.9821382$. For any admissible closed completion with $D_0\le9.94$ they still give the required ratio, and the unchanged terminal hard balls give $\delta_{\rm E}>.021$.

The unit balls here are the geometric balls centered one unit into the prescribed normal, not an assertion of reach one. The ordered inequalities concern surface normals, not the normal cones of free edges. There is no cylindrical receiver in this construction. It is not claimed that removing a strip from the old initial U sphere installs these two new returns or that the old helical completion would work. The two remaining boundary circles still need a common-metric filling.

## Closing both meridian ends at a single material length

In the notation of the clipped disks write
$$
 A(x)=(a(x),0,u(x)),\quad B(y)=(0,b(y),v(y)),\qquad
 A'=(\sqrt{1-\lambda^2 p^2},0,\lambda p),\quad
 B'=(0,\sqrt{1-q^2/\lambda^2},q/\lambda).
$$
All primitives start at zero. We use $|p'|\le .99(1-p^2)$, $|q|\le .003404$, $|q'|\le .004$; the bound on $q$ follows directly from $(.004/.3)\tanh(.3\cdot .87)<.003404$. At $y=1$ the tangent angle is $\alpha=\arcsin(q(1)/\lambda)$, $0<\alpha<.172$, and the planar ordinate in the $z$ direction is $v_1\in[0,.003404/\lambda]$. Work in the oriented $(y_{\rm space},z)$ plane. Complete the line $x=0$ from $y=1$ to the mirror plane by an arc of fixed length $L=2.20$ turning from angle $\alpha$ to $-\pi/2$. Reflect it in the mirror plane and repeat on the opposite side by $y_{\rm space}$ reflection.

First use a model with an initial straight length $t$ at angle $\alpha$ and a clockwise circular turn of radius $R$. With $a_*=\pi/2+\alpha$ the equations and solution are
$$
 L=t+Ra_*,\quad R\cos\alpha=H+v_1+t\sin\alpha,\qquad
 t=\frac{L-(H+v_1)a_*/\cos\alpha}{1+a_*\tan\alpha}.
$$
They give $.079<t<.606$, $1.015\le R<1.32$. In particular $1/R<.986$. The drop supplied by the turn is $R\cos\alpha$, not $R(1-\sin\alpha)$.

Use instead a smooth positive turning rate $k_\lambda(s)=-\phi'_\lambda(s)$ on $0<s\le L$, where $\phi_\lambda(0)=\alpha$. Near the entrance choose
$$
 q_e(s)=q(1)-\epsilon\int_0^s\zeta(l)\,dl,\qquad
 k_{\rm in}(s)=\epsilon\zeta(s)/\sqrt{\lambda^2-q_e(s)^2}.
$$
Here $\zeta$ is zero for $s\le0$, positive for $s>0$, and one for $s\ge .005$, with a fixed smooth step. Use this formula before $t-\epsilon$ and $1/R$ after $t+\epsilon$, interpolating the rates by a smooth increasing cutoff across that interval. For small $\epsilon$ use the two nearby variables $t,R$ to restore exactly $\phi_\lambda(L)=-\pi/2$ and $\int_0^L\sin\phi_\lambda=-H-v_1$.

To justify uniform solvability, the total turn and the vertical integral converge with their first $(t,R)$ derivatives to those of the sharp model. This follows by integrating the rate: the derivative in $t$ of the cutoff is a signed approximate unit concentrated at $t$ with uniformly bounded integral norm, so the integrated angle derivative converges off an interval of length $2\epsilon$ with uniform bounds; the $R$ derivative uses ordinary dominated integration. The first equation has nonzero $R$ derivative $-(L-t)/R^2$ at the model (for total turn); after elimination the derivative of the signed height is $\sin\alpha+\cos\alpha/a_*>0$. Compactness and the ordinary implicit function theorem in its uniform perturbation form give the nearby continuous parameters, tending uniformly to the model. Fix $\epsilon>0$ small enough that $0<k_\lambda<.99$ for $s>0$, and the true meridians are as close as needed in $C^1$ to the models. At the mirror plane the terminal circular part continues smoothly across reflection. At the entrance the centerline agrees on an open interval with the extension of the translation graph using the single new $q_e$ in the material generator. The same holds at the other three entrances.

In particular every point $R_0$ of the resulting central plane loop satisfies
$$
 \lambda\max(0,(R_0)_z)<.0062 .                         \tag{1}
$$
For the sharp model the maximum is bounded by
$$
 .003404(1+.62)+1.32\frac{.003404^2}{.02(1+\cos(.172))}<.00591,
$$
using $R(1-\cos\alpha)$ for the rise on the initial part of the turn. Uniform convergence suffices for (1).

## All ordered pairs before thickening

Orient the planar normal on the upper right quadrant by $n=(-\sin\phi,\cos\phi)$. It points into the material body as on the upper disk. The central loop has an injective normal map for $|d|<1$. In fact on the quadrant from $y=0$ to the mirror plane the derivative of an offset is $(1-d\phi')(\cos\phi,\sin\phi)$ with positive first factor since $|\phi'|<1$ also on the old generator. The horizontal coordinate increases strictly to the terminal vertical tangent. The height first increases and then decreases, since the angle changes sign once in the turn. It starts at height $d>-H$ and ends on the mirror plane. Thus interior points stay in the open quadrant. At fixed horizontal position the height of the offset has derivative $1/\cos\phi>0$ in $d$, by differentiating at fixed horizontal position. The range of admissible offsets there is an interval, since their terminal horizontal position increases linearly in $d$. The two axis positions also separate the offsets. Reflection proves injectivity for the full loop. The planar ordered inequalities at radius one follow: an offset point at distance $|d|<1$ has its indicated foot as nearest by compactness and normal injectivity, then take limits.

For an upper disk point $P=A(x)+B(y)$ and any plane loop point $R_0$, put $D=B(y)-R_0$. Both generators of $A$ in the $(x_{\rm space},z)$ plane are part of one complete graph. Its curvature is at most $.99\lambda$ in absolute value because $|p'|\le .99(1-p^2)$ and $\sqrt{1-\lambda^2p^2}\ge\sqrt{1-p^2}$. Thus, with $n_A=(-\lambda p,\sqrt{1-\lambda^2p^2})$,
$$
 2u\le .99\lambda |A|^2,\qquad 2|n_A\cdot A|\le .99\lambda |A|^2 .       \tag{2}
$$
Indeed each normal offset of signed distance $|d|<1/(.99\lambda)$ is a proper horizontal graph with derivative a positive multiple of the original tangent; its height at fixed horizontal position increases strictly with $d$. Use normal injectivity as above, with feet at zero and at $x$. This also proves $u\ge0$ in conjunction with the generator sign.

At the disk foot, writing $a'=da/dx$, $b'=db/dy$, $W=\sqrt{1-p^2q^2}$, we have
$$
 \mathcal N(P)\cdot(P-R_0)=(b'/W)n_A\cdot A+(a'/W)n_B\cdot D .
$$
Here $n_B$ is the planar normal at $B(y)$; both coefficients are at most one. At the loop foot the first term of the analogous decomposition has absolute value at most $u$, the other is just the planar comparison. Thus twice either absolute normal projection is at most $.99\lambda |A|^2+|D|^2$. On the other hand (1) and (2) give
$$
 |P-R_0|^2=|A|^2+|D|^2+2u(v(y)-(R_0)_z)
 \ \ge\ (1-.99\cdot .0062)|A|^2+|D|^2 .
$$
This dominates both required expressions. The lower disk follows by reflection, and all pairs between the two original disks and within them were proved in the cited disk construction. We have both ordered comparisons at radius one on the **entire union** before thickening. This union is injective after the intended material identifications: the disks meet the center plane only on their own generators and the planar loop is simple.

## A single intrinsic extension for all phases

On the extended translation graph $x=0$ is a geodesic, and the $x$-direction is the constant unit spatial vector perpendicular to the center plane. Use Fermi coordinates $(l,w)$ along the centerline, with $l$ its arclength and $w$ signed transverse distance in that direction. On the actual entrance continuation the metric is $dw^2+J(l,w)^2 dl^2$, $J(l,0)=1$, $J_w(l,0)=0$, independent of phase. The centerline has zero geodesic torsion. On the upper turn its normal curvature in the loop normal is $-k_\lambda$, and in the transverse direction on the entrance it is
$$
 n_{\rm in}= .99\lambda\sqrt{1-q_e^2/\lambda^2}.
$$
The common intrinsic Gaussian curvature there at the centerline is $-.99\epsilon\zeta$, by the product or by the translation formula. These same statements hold at the reflected end with the corresponding coordinate choices.

Use the unmodified extension up to $s=.02$, say, measuring from either end into the half turn. Start transverse evolution a little earlier, at $s=.01$. On the full centerline between these two starting stations $k_\lambda$ is strictly positive, with positive uniform minimum $m$ for the fixed smoothing. Choose a constant $0<\mu<.5m$. Prescribe a smooth phase-independent Gaussian curvature function $\mathcal K(l,w)$ equal to the actual intrinsic entrance curvature through $s=.02$ and equal to $-\mu$ after $s=.04$, interpolating by a smooth convex cutoff in between at each end. Both transitions occur within the common initial small-rate formula, since the straight duration in the model exceeds $.079$. On the entrance we use the actual function in Fermi coordinates, not merely its centerline value. This curvature stays strictly negative in a uniform narrow strip since $q_e'<0$ there and $p'(0)>0$. Solve
$$
 J_{ww}=-\mathcal K J,\qquad J(l,0)=1,\quad J_w(l,0)=0 .
$$
The positive solution near the center defines a single metric, agreeing identically with the translation metric on the entrance overlaps. The transverse curvature required along the center is $-\mathcal K(l,0)/k_\lambda$. It is at most $.99$ in magnitude, by the entrance formula, the bound on $\mu$ and convex interpolation. The mixed component vanishes. Thus the whole shape operator on this line has norm at most $.99$.

Use the [transverse Gauss–Codazzi construction with actual open overlap](R940-an-exact-six-degree-bridge-matches-two-moving-open-end-patches-without-changing-the-installed-U-metric.md) with initial curve this entire turn between the two starting stations. The longitudinal second form is bounded away from zero there, even if $m$ is small; the metric is smooth and strictly negatively curved. The prescribed plane curve, oriented frame, longitudinal second form and zero mixed datum agree with the original translations on open end intervals. With one uniform positive transverse width the developed field therefore agrees with them on actual two-dimensional end rectangles. No curve data need to be integrated past a zero of the longitudinal entry. Use translation directly up to those rectangles, including the flat and sign-changing portions. Reflect to the other side in space and material. The two disjoint strips attach to both complete disks in their original open charts. Two disks connected by one such bridge give a disk, and the second gives an orientable annulus (the prescribed normals extend on both bridges). The boundaries may be rounded in the enlarged charts outside the original closed disks.

To see the uniform ordered inequalities, decrease the width if necessary. Any failing sequence at radius $.995$ as widths tend to zero has limiting feet on the proven union. Distinct limiting images give a strict margin by the unit comparison. Coincident images have a common material chart by the injectivity statement and the true overlaps. In that chart second-order Taylor expansion gives a limiting absolute normal curvature at least $1/.995$; this contradicts the centerline bound and the original disk bound below $.991$. This argument uses charts extended on both sides of the cut edges and is uniform in phase by compactness and $C^2$ continuity. The corresponding first-order argument gives embeddedness. The two strips and small boundary roundings may all be chosen at one positive width.

## Initial diameter budget and terminal tests

Measure distances from $(0,0,-H)$. At the initial phase the inward unit centers of the two disks have norm less than $3.8855$ by the coordinate bounds $H_x,H_y,H_z$ in the clipped-disk proof. On each sharp circular turn the circle center is on the mirror plane at horizontal distance
$$
 d_c=b(1)+t\cos\alpha+R\sin\alpha .
$$
The inward unit centers are on radius $R+1$, hence have norm at most
$$
 d_c+R+1\le 2+2.20\cos\alpha+
 R(1+\sin\alpha-a_*\cos\alpha)<3.66 .
$$
Indeed $a_*\cos\alpha-1-\sin\alpha$ decreases on $[0,.172]$ to a value greater than $.545$, and $R\ge1.015$. The straight part at the initial phase has unit-center norm less than $2.8$, using $t<.606$, $H=1.015$, $\sin\alpha\le.003404$ and $v_1\le.003404$. By uniform $C^1$ convergence the same new centers have norm below $3.7$ after smoothing. By continuity and further shrinking the transverse width, the whole set of initial centers has norm below $3.89$. Adding the unit balls proves the claimed diameter budget. This bounds the prescribed points and balls, not a future closed surface.

The four original labels $(\pm3.2,0)$ on the two disks prove the stated marked lower bound with both signs of rigid alignment. The [terminal interior-ball argument](R940-two-terminal-hard-ball-centers-certify-unmarked-diameter-growth-for-the-complete-unfolding-translation-disk-family.md) at $(3.297,.98289)$ and its opposite uses only the two unchanged disks and their specified inward orientations. At $D_0\le9.94$ its lower bound exceeds $.021$. No strength is transferred from a different closed reference. A closed completion still has to realize the two free circles, including the long sides of both bridges, and verify its own diameter and full normal tube.
