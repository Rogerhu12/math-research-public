# R1741. A forbidden segment from an inner gap to the exterior of the three arms

**Proved.** No closed continuation of the smaller platforms of [R1729](R1729-width-of-the-three-upper-platforms-and-a-smaller-return-for-joining-them.md) can meet the reach and common metric requirements. This includes the fixed $p=1$ input with a curved centre of [R1733](R1733-an-exact-isometric-bridge-between-two-moving-platforms-and-its-two-possible-sides.md), and every sufficiently close true polar member of R1729. Neither a strip between the platforms nor any hypothesis on the topology or curvature of the missing surface is needed. Only the initial and terminal placements and length comparison by a factor $1.0000011$ are used.

The key pair consists of a mark on the upper disk of one arm and a mark near the lateral edge of the **preceding** arm. The large change of their spatial separation forbids the surface from meeting a convex set at the first placement. We show that two points in that set would have to lie on opposite sides of the closed surface.

## A four-ball test

First measure lengths in units of a radius known to be no greater than the reach. At a surface mark $P$ let $U_P,V_P$ be its two unit tangent-ball centres, inside and outside respectively. For a point $Y$ let
$$
 r_P(Y)=\max(2,|Y-U_P|,|Y-V_P|),\qquad
 G(r)=\arccos(1/r)+2\arcsin((r-1)/2),\qquad 2\le r<3 .
$$
If $Y$ is on the surface and $r_P(Y)<3$, then
$$
 \operatorname{dist}_{\rm intrinsic}(P,Y)\le G(r_P(Y)).
 \tag{1}
$$
Indeed write $h$ for the length of the tangential projection of $Y-P$ and $z$ for the absolute normal component. Put $s=\sqrt{h^2+(1+z)^2}$, the larger untruncated distance to the two centres. Advance a unit-speed geodesic from $P$ in the direction of that projection by $\theta=\arctan(h/(1+z))$, using no step for $h=0$. The displacement along its initial direction is between $\sin\theta$ and $\theta\le h$, and the perpendicular displacement has norm at most $1-\cos\theta$, by the unit curvature bound. The remaining chord is at most
$$
 \sqrt{(h-\sin\theta)^2+(1+z-\cos\theta)^2}=s-1<2.
$$
Use the short-chord estimate of R1713 and $\theta\le\arccos(1/s)$ to get (1).

The function $G$ increases and is convex on $[2,3)$. In its second derivative the negative term has magnitude $(2r^2-1)/(r^2(r^2-1)^{3/2})$, decreasing from $7/(12\sqrt3)$. The positive term $(r-1)/(4(1-(r-1)^2/4)^{3/2})$ increases from $2/(3\sqrt3)$. Thus $G(r_P(Y))$ is convex wherever defined. The same is true of $2\arcsin(|Y-Z|/2)$ as a function of the pair for $|Y-Z|<2$.

In particular if two labels $P,Q$ have intrinsic distance greater than $2G(r)$, the intersection of the four closed radius-$r$ balls at their tangent centres contains no point of the surface. To decide which side the intersection belongs to, suppose $M$ in it is outside the body. The segments from $U_P,U_Q$ to $M$ each meet the surface. Each first unit of length is protected by the corresponding inner ball. If $J_P,J_Q$ denote the points one unit from the respective centres towards $M$, the two intersections therefore lie in
$$
 [J_P,M]\times[J_Q,M].
$$
For any pair $Y,Z$ in this product, where all three terms are defined, set
$$
 H(Y,Z)=G(r_P(Y))+2\arcsin(|Y-Z|/2)+G(r_Q(Z)).
 \tag{2}
$$
If the three distance constraints hold strictly at the four corners, they hold everywhere by convexity, and the maximum of (2) is bounded by the largest corner value. Applied to the two surface intersections, this gives an upper bound on the same intrinsic distance. This second test can force the intersection of the four balls inside the body.

## Choice of labels in the moving disk

Return to the original units. Write $D_0$ for initial diameter. On the R1733 disk the argument of (1) in [R1737](R1737-any-single-generalized-cylinder-of-the-natural-span-fails-to-join-these-moving-platforms.md) gives
$$
 .286<.1D_0\le1/3.45
$$
in any proposed closure. Its proof uses only the arms and the two inner ball centres at the initial placement, so these bounds also apply to all sufficiently close R1729 disks. In particular it establishes the direction of the interior side, upwards on the lower plane and downwards on the upper platforms. Use the **fixed** radius $R=.286$ from now on, at both times. The inequalities below have slack. We calculate on the $p=1$ formula and then use continuity at just the indicated labels for the other members.

Use the first arm with direction $(1,0)$, the preceding arm at angle $-2\pi/3$ and the next arm at $2\pi/3$. Let $A=2+\pi/3.45+.001,\ B=2.18,\ \tau=.39$. In the initial horizontal plane let
$$
 P=(A-B\cos\tau-.0295,\ -B\sin\tau-.005,\ Z_*).
$$
Here $Z_*$ is the height of the upper platforms. The displacement from the first centre has norm below $.03$. Take $Q$ on the preceding arm at developed coordinates $(1.74,.288)$ in its own frame. This is in the old domain since $\arctan(.288/1.74)<.167$ and $1.74<1.754-.288\tan(.03)$.

At the terminal time $.78$ the second coordinate of $P$ exceeds $.845$. Indeed the centre now has second coordinate $B\sin\tau$ and the platform displacement has rotated by $-.78$. Its height is still $Z_*\ge2/3.45$. At $Q$ the terminal cylinder input is
$$
 \xi=1.74\cos(.78)-.288\sin(.78),\qquad
 Y=1.74\sin(.78)+.288\cos(.78).
$$
Thus $.034<\xi-1<.035$, $Y>1.427$, and the horizontal axial coordinate after the small bend exceeds $1.033$. The height is below $.0022$, using $\kappa(\xi-1)^2/2$ with $\kappa=3.45$. Rotation by $-2\pi/3$ gives second coordinate below $-1.607$. The two spatial positions are therefore separated by more than $2.50$. At the initial placement the intrinsic distance between the two labels exceeds $2.50/1.0000011$, or **$8.7$ units of $R$**.

## The segment

At the initial placement choose the following two spatial points.
$$
 M=(.22,-.943,.342),\qquad X=(.343,-1.424,.579).
$$
The four tangent centres for radius $R$ are enclosed as follows.

| Centre | First coordinate | Second coordinate | Height |
|---|---:|---:|---:|
| $U_P$ | $[.8657,.8659]$ | $[-.8340,-.8337]$ | $[.2937,.2948]$ |
| $V_P$ | $[.8657,.8659]$ | $[-.8340,-.8337]$ | $[.8657,.8668]$ |
| $U_Q$ | $[-.2521,-.2517]$ | $[-1.0125,-1.0121]$ | $[.2929,.2933]$ |
| $V_Q$ | $[-.412,-.410]$ | $[-1.290,-1.287]$ | $[.767,.770]$ |

Here are details for checking the intervals. Use $2/3.45\le Z_*\le2/3.45+.001$. At $Q$ the bend angle is $\beta=3.45(.74-.0005)$ by the symmetric ramp. In the local frame of the preceding arm the first coordinate and height of $U_Q$ are
$$
 1+(1/3.45-R)\sin\beta+c,\qquad
 1/3.45-(1/3.45-R)\cos\beta+e,
$$
where $c,e$ are the integrals of $(1-\beta'/3.45)(\cos\beta,\sin\beta)$ over the initial $.001$ ramp. The weight integrates to $.0005$, so $.00049999<c\le.0005$ and $0\le e<.000002$. For $V_Q$ replace $-R$ by $+R$. Keep the second coordinate $.288$ before rotating by $-2\pi/3$. All decimal enclosures here and below follow by elementary substitution, for instance using the Taylor bounds for sine and cosine through degrees $19,20$ with the next absolute terms.

Both $M$ and $X$ lie within $.845<2.96R$ of **each** of these four centres. Thus every point of the segment $[M,X]$ meets the four constraints with $r=2.96$. Since $G(2.96)<4.0$, the segment cannot meet the surface, by (1).

On the other hand $X$ is exterior. Use a further mark of the next upper disk at initial displacement $(0,.02)$ from its centre. Its inner ball centre has second coordinate
$$
 (\sqrt3/2)(A-B\cos\tau)+B\sin\tau/2+.02>1.20.
$$
The distance from it to $X$ is greater than $2.624$, whereas every point of the enclosed body is within $D_0-R\le10/3.45-.286<2.613$ of this centre. This last fact follows by taking the far point of the closed inner ball in the opposite direction and using that the body and its boundary have the same diameter.

## Why the other end is interior

Suppose $M$ were exterior. Write
$$
 J_P=U_P+R(M-U_P)/|M-U_P|,\qquad
 J_Q=U_Q+R(M-U_Q)/|M-U_Q| .
$$
The table gives $.656<|M-U_P|<.658$ and $.478<|M-U_Q|<.481$. Substitution in the two formulas, or bounding each unit component by its own magnitude and the perpendicular components separately, gives
$$
 \begin{split}
 J_P&\in[.583,.587]\times[-.883,-.880]\times[.313,.317],\\
 J_Q&\in[.027,.032]\times[-.974,-.968]\times[.320,.325].
 \end{split}
$$
In particular $|J_P-J_Q|<.569<2R$. The other nonzero cross distances at the four corners are at most $.372$ and $.195$. In units of $R$, $r_P(J_P)<2.23$ and $r_Q(J_Q)<2.52$. Therefore (2) applies on the entire product rectangle. The bounds
$$
 G(2.23)<2.47,\qquad G(2.52)<2.92,\qquad G(2.96)<4.0
$$
give these upper bounds at its corners.
$$
 \begin{array}{ll}
 (J_P,J_Q): & 2.47+\pi+2.92,\\
 (J_P,M):   & 2.47+1.43+4.0,\\
 (M,J_Q):   & 4.0+.70+2.92,\\
 (M,M):     & 4.0+4.0 .
 \end{array}
$$
For example the two middle-chord bounds follow from $.372<2R\sin(1.43/2)$ and $.195<2R\sin(.70/2)$. To check the three $G$ bounds, use respective upper bounds $1.11,1.17,1.23$ for the arccosines and $.67,.87,1.375$ for the arcsines, by the same elementary sine and cosine inequalities. All four totals are below $8.7$. This contradicts the length forced by the terminal separation.

Thus $M$ must be interior, while $X$ is exterior and the connecting segment cannot intersect the boundary. This contradiction rules out every closed continuation specified at the start. All positional bounds use strict slack, and the argument for close members only needs the continued marked labels and the continuous convergence of their tangent data. The proof uses no numerical search or assumptions about the missing surface. A [separate experiment](../notes/2026-12-11-r1741-sampled-two-label-regions.md) records the sampled regions and the limitations of testing only known exterior balls.
