# R1679. A horizontal crossing that no deep inward collar can make

**Proved.** This tests an entire opening, including steered and asymmetric openings. It needs neither straight meridians nor equal heights, opposite sectors, prescribed transverse angles, or a prescribed bottom. It rules out the radial cap under the measurements below. More generally, an arbitrary filling on the separated side of this opening must have early cut points. We give a quantitative curvature consequence or a short orthogonal geodesic in that case. This argument concerns one static surface.

Measure length in units of a reach lower bound. On a compact connected embedded closed $C^2$ surface of reach at least one and diameter at most ten, start a radial metric band at a flat circular collar of radius $d$ in the plane $z=0$, centred at the origin. Use coordinates $v,u$ with $F(0,u)=d e(u)$, $F_v(0,u)=-e(u)$, $e(u)=(\cos u,\sin u,0)$, and metric $dv^2+R(v)^2du^2$. Let the band reach the embedded circle $C$ at
$$
  V>0,\qquad 0\le\beta,\qquad V+\beta<1+\pi/2 .
$$
Here $\beta$ is a freely chosen delay. For a separating $C$ the upper bound on $V+\beta$ may be dropped if $d>\sqrt{20}-1$. Write $P=F(V,u)$, $E=F_v(V,u)$, and $N$ for either normal at $P$. Horizontal projection uses subscript $h$. Use
$$
 g=\arccos(1/3),\qquad
 m=3\sin^2((g-\beta)_+/2),\qquad
 c=\sqrt{4+m^2}-m .
$$
One may reduce $c$ to any positive smaller value. Put $r_*=2$ or, if $V+\beta\ge g$, take $r_*=1.18$. Assume these two tests.

* For each sign $\epsilon=\pm1$ there is a point on $C$ with $w=\epsilon E_z>0$ and
$$
 \epsilon P_z>\beta+\arccos w+\sqrt{1-w^2}.
 \tag{1}
$$
* Use any collection of points $P$ on $C$ with $|P_h|>0$ and
$$
 q(P)=|P|^2+c|P\cdot N| < 4+2c .
$$
The open sets
$$
 \{u:q(P)+r_*^2+c r_*-2r_*e(u)\cdot P<4+2c\}
$$
from the collection cover the angular circle.

Then **no radial disk ending at a regular pole can complete the band** within these geometric bounds. The pole can be anywhere. In fact even an embedded radial continuation of the annulus through $V+\pi+\beta$ is impossible, irrespective of topology. A radial continuation of any shorter positive width cannot end at a constant height either. More generally suppose $C$ separates, the continuation lies on its side away from the starting circle, and the whole metric is $C^2$. At least one of the following must happen.

1. Some inward normal geodesic of $C$ has a focal point at distance less than $\pi+\beta$. If $a=R'(V)/R(V)\ge0$, the intrinsic curvature along that ray satisfies
$$
 \int_0^B(B-s)(1+as)\,K_+(s)\,ds\ \ge\ 1+aB,\qquad B=\pi+\beta ,
 \qquad K_+=\max(K,0).
 \tag{2}
$$
2. There is a geodesic of length less than $2(\pi+\beta)$ perpendicular to $C$ at both ends, in the inward side and minimizing to $C$ from its midpoint along both halves.

For $\beta=0$ one has $c=\sqrt5-1$. Condition (1) holds if both signed heights exceed $.78$ at points with $w\ge.93$. For $r_*=2$, four angular samples suffice if their azimuths lie within $.07$ of four equally spaced angles, with
$$
 2.10\le |P_h|\le 2.46,\qquad |P_z|\le.25,\qquad |P\cdot N|\le.25 .
$$
Indeed $q(P)<6.424$, and $q(P)/(4|P_h|)<.653$ by bounding with $(x^2+.0625+.25(\sqrt5-1))/(4x)$ at $x=2.46$. This is less than $\cos(\pi/4+.07)$. The arc test also accepts irregular spacings and any number of samples.

For $\beta=.60$ one can use $c=1.72$ since $g<1.231$, $m<.30$. Take $V+\beta\ge g$. Signed heights $>.95$ with $w\ge.986$ suffice for (1). Four samples suffice within $.16$ of four equally spaced angles if
$$
 2\le |P_h|\le2.60,\qquad |P_z|\le.20,\qquad |P\cdot N|\le.35 .
$$
Here $q(P)\le7.402<7.44$. With $x=|P_h|$ the second test follows from
$$
 x^2+.642+1.18^2+1.72(1.18)-2(1.18)(.58)x < 7.44 ,
$$
by substituting $x=2.60$ and using $\cos(\pi/4+.16)>.58$.

## A sharper point exclusion than the short chord

For any two points $P,X$ at intrinsic distance at least $\pi+\beta$, set $D=|X-P|$, $b=|(X-P)\cdot N|$, $A=\sqrt{D^2-b^2}$. We claim
$$
 D^2+c b\ \ge\ 4+2c.
 \tag{3}
$$
By the short-chord bound of [R1659](R1659-the-two-facing-geodesics-and-the-depth-of-a-double-backing.md), $D\ge2$. This suffices for $b\ge2$, so take $b<2$, $A>0$. It also suffices to prove (3) for $c=\sqrt{4+m^2}-m$ and $t=D^2+2b<8$.

From $P$ go along a unit geodesic toward the tangential projection of $X-P$, for length $s=\arctan(A/(1+b+m))$. Then $s\le g$ since $A\le\sqrt8$. Its endpoint is at intrinsic distance at least $\pi+\beta-s$ from $X$ and thus has squared chord to $X$ at least
$$
 4-4\sin^2((s-\beta)_+/2)\ge4-2m(1-\cos s).
$$
Indeed the ratio $\sin((s-\beta)_+/2)/\sin(s/2)$ is nondecreasing up to $g$ and $\sin^2(g/2)=1/3$. Geodesic existence suffices here.

The ball estimate in [R1661](R1661-four-moving-marks-on-a-single-circular-disk-and-a-deep-backing.md) bounds the same chord above by
$$
 \sqrt{(A-\sin s)^2+(b+1-\cos s)^2}.
$$
Indeed use its centre at distance $\lambda=(A(1-\cos s)+b\sin s)/(b+1-\cos s)$ along the tangent. This lies between $\sin s$ and $A$, hence is at least $\tan(s/2)$. Adding the distance from the centre to $X$ and the ball radius gives the stated expression, by splitting the straight segment in the plane from $(A,b)$ to $(\sin s,-(1-\cos s))$ at its horizontal crossing.

Squaring the comparison and using the chosen $s$ gives
$$
 t+2(m-1)\ge 2\sqrt{(1+b+m)^2+A^2},\qquad
 t\ge 4-2m+2\sqrt{4+m^2+2bm}.
$$
The second inequality follows by squaring again and using $t\ge4$ to select the upper root. The chord of this concave function of $b$ on $[0,2]$ gives (3).

## A latitude forced to cross the plane

The inward tangent balls at the planar circle have centres at height $1$ or $-1$, vertically above or below that circle. Opposite centres chosen on the inside are distance $2d$ apart. Their balls are contained in the enclosed body, which has the same diameter as its boundary. Thus $d\le4$.

First suppose the inward meridians continue a further length $\pi+\beta$, depend continuously on the initial angle, and still minimize distance to $C$ at their endpoints. First treat the case where $C$ separates these endpoints from the planar circle. On the two geodesics of (1), at every time up to $\pi+\beta$ the displacement toward $z=0$ is bounded above by $\beta+\arccos w+\sqrt{1-w^2}$. Indeed the tangent makes initial angle $\theta=\pi-\arccos w$ with the direction of this displacement. The projected velocity is at most $\cos(\max(\theta-t,0))$ by the curvature bound one. The integral is convex in time, and its endpoint values are zero and $\pi+\beta-\theta+\sin\theta$. Consequently the two endpoints have opposite heights and some endpoint $X$ has $X_z=0$. The same sign argument forbids any earlier constant-height terminal circle.

This argument applies to a radial disk. Its meridians cannot reach the common pole in the next $\pi+\beta$ units since then the signs would disagree there. Before the pole the radial coordinate difference is a lower bound on length to $C$ from the inward side, also for paths through the pole. The circle $C$ separates the disk interior from the starting circle.

Now $X$ has intrinsic distance at least $\pi+\beta+V$ from the planar circle, since after the crossing of $C$ the full radial band must be traversed. Put $x=|X_h|$, so $|x-d|\ge2$. The possibility $x\ge d+2$ would force the radial path of total length $V+\pi+\beta$ to cross the cylinder of radius $d$ after first entering it. At that crossing the two tangent balls of the starting circle require $|z|\ge2$, since the path cannot revisit the starting circle. Thus some signed height along the path has an interior maximum of at least two. Both at the start and at the maximum its derivative is zero. A unit speed curve with curvature bounded by one needs at least $\pi$ to do this. For duration $B<\pi$ the signed gain is bounded by integrating $\sin(\min(t,B-t))$, giving $2(1-\cos(B/2))<2$. From the maximum the return to height zero takes at least $1+\pi/2$ more, by integrating $\sin(\min(t,\pi/2))$. This contradicts the allowed $V+\beta$. If $d>\sqrt{20}-1$, the inside ball at the opposite starting point would alone give diameter at least $1+\sqrt{(2d+2)^2+1}>10$, for any duration.

Therefore $x\le d-2\le2$. We need intrinsic distances at least $\pi+\beta$ from $C$ and $\pi+\min(g,V+\beta)$ from the planar circle. These have both been proved.

For a possibly nonseparating $C$ assume that the radial band continues as an embedded annulus all the way from the planar circle to $V+\pi+\beta$. The two height estimates still supply the same crossing. Its distance from the plane's axis must be $x<d$, since the preceding rise and descent argument applies to any return to radius $d$, with $V+\beta<1+\pi/2$ here. Any shortest path from the planar circle to $X$ entering the annulus first traverses its full radial width, unless it revisits the starting circle, which would contradict minimality. A shortest path leaving the other way starts with the outward horizontal tangent $e$. It has length at least $\pi+d-x$ because projection on $-e$ gains at most $-\sin s$ in length $s\le\pi$ and at most $s-\pi$ thereafter. Thus the distance is at least $\pi$, which already implies $x\le d-2$. Using this back in the length bound gives at least $\pi+\min(g,V+\beta)$. A path from $C$ to $X$ either traverses the full inward width or passes through the starting circle, then costing at least $V+\pi>\beta+\pi$ by (1). This gives the same two distances without separation.

In both cases for $V+\beta\ge g$, applying (3) to the closest point of the planar circle with delay $g$ and $c=2$ yields $d-x\ge\sqrt8$, so $x<1.18$. Write $X=x e(u)$ and choose a covering sample at angle $u$. At $x=0$ the left side of (3) is $q(P)<4+2c$. At $x=r_*$ it is at most
$$
 q(P)+r_*^2+c r_*-2r_*e(u)\cdot P<4+2c.
$$
Convexity in $x$ contradicts (3) throughout the segment. This proves both radial assertions and, in the separating case, the failure of a minimizing inward collar of width $\pi+\beta$.

## The first cut in a general filling

For the $C^2$ metric, launch the inward normal exponential map of $C$. Its first loss of minimizing distance occurs at a radius $0<\tau<\pi+\beta$ by the preceding argument and the initial tubular neighbourhood. If the map is nonsingular through $\tau$, take longer nonminimizing rays with lengths tending to $\tau$ and a convergent subsequence of initial points. The limiting endpoint has two different minimizing inward normals. Indeed a closest point for each of the failing endpoints supplies the second limit, which must differ by local invertibility. The endpoints are on the inward side by separation and their positive limiting distance from $C$.

At a common endpoint the two terminal unit velocities must be opposite. Otherwise displacing the endpoint a little against their sum decreases both length coordinates by the Gauss lemma. Both preimages are then minimizing below $\tau$, impossible since extending one branch slightly below $\tau$ gives a shortcut by smoothing the corner with the other branch. Opposite velocities give the stated orthogonal geodesic.

If singularity occurs at or before $\tau$, the normal Jacobi coefficient $J$ with $J(0)=1,J'(0)=a$ has a first zero there or earlier. Replacing $K$ by $K_+$ in $J''+KJ=0$ gives a solution $Y$ with a first zero $b\le\tau$, by differentiating $Y'J-YJ'$ while both are positive. For $a\ge0$ one has $0\le Y(s)\le1+as$ up to $b$. Hence
$$
 1+ab=\int_0^b(b-s)K_+(s)Y(s)\,ds.
$$
Divide by $1+ab$ and use that $(b-s)/(1+ab)$ increases with $b$ for fixed $s$. This proves (2). The theorem leaves both early-cut possibilities open and also allows changing the entry itself.
