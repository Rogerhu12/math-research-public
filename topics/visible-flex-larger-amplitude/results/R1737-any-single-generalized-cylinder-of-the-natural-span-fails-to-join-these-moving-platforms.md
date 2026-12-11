# R1737. Any single generalized cylinder of the natural span fails to join these moving platforms

**Proved.** Keep the actual flat-core input of [R1733](R1733-an-exact-isometric-bridge-between-two-moving-platforms-and-its-two-possible-sides.md), including the optional fixed graph inside radius $.15$. On its two upper disks mark the centres. No closed solution of reach at least $.1D_0$ can join them by **one generalized cylindrical strip** with a straight developed path of length at most $\sqrt3(2.18)$. This is the span used by R1733. The developed direction, the cylinder axis at each time, the profile, and its total turning are all free.

We give the precise class. The strip has one Euclidean material development containing the straight segment between the two marks, with open overlaps on the upper disks, and isometrically immerses as a generalized cylinder at each time. Thus in some orthogonal coordinates on the development it is a unit-speed profile in a plane plus translation along a perpendicular ruling. This formula is to hold over the whole segment, with the frame of the corresponding disk on each overlap. The placement varies continuously in spatial $C^2$. The rest of the alleged closed surface can have any topology. We use the closed-surface reach requirement, in particular its two tangent balls and the curvature bound. This result concerns exact cylinders and the stated input. It leaves open other developments and noncylindrical strips.

## A lower bound on the required physical radius

Use the R1733 notation
$$
 \tau=.39,\quad B=2.18,\quad A=2+\pi/3.45+.001,\quad
 L_0=\sqrt3 B,\quad C=\sqrt3 A,\quad \delta=\tau-t .
$$
Measure horizontal vectors in the positively oriented orthonormal basis $E,T$ of that result, with $E$ the unit direction from the first arm to the second at the near phase. In complex notation the centre difference is $C-L_0e^{i\delta}$. Both upper disks are at height $Z_*$ with $2/3.45\le Z_*\le2/3.45+.001<.581$ and have common frame rotation by $\delta$ from the near phase.

Write $\rho=.1D_0$. We have $\rho\le1/3.45$ and by R1729 and R1733 the interior faces upwards on the lower plane, hence downwards on the upper disks. In fact
$$
 .286<\rho<.290 .
 \tag{1}
$$
To see the new lower bound, use the first upper platform and a point of the second lower arm at time zero. In the original horizontal coordinates of R1733 the upper centre is
$$
 (A-B\cos\tau,-B\sin\tau),
$$
with first component above $.894$ and second below $-.828$. The second point has transverse coordinate $.288$ and cylinder parameter $w=.74$, inside the R1717 cut. Its inner ball centre in the second arm's own axes has horizontal coordinates $(J,.288)$ with $1\le J<1.005$. Indeed
$$
 J=1+(1/3.45-\rho)\sin\beta+
       \int_0^{.001}(1-\beta'/3.45)\cos\beta .
$$
For the upper bound $J<1.005$ one should use (1) **after** the lower bound has been established. Only $J\ge1$ is needed now. Rotating by $2\pi/3$, the horizontal displacement from this lower inner centre to the upper one has length at least
$$
 \sqrt{(.894+.5+.249)^2+(.828+.866-.144)^2}.
$$
The upper disk allows a further $.03$ in this direction before taking the inner centre. The resulting separation is greater than $2.288$. Since it cannot exceed $D_0-2\rho=8\rho$, (1) follows. This also justifies $J<1.005$.

## Reduction to a turning angle

Let $M$ be the complex vector of the marked segment in the physical frame of the first overlap at $\delta=0$, and put $n=|M|\le L_0$. In the moving frame rotated back by $\delta$ the physical chord and the change from the developed vector are
$$
 d=C e^{-i\delta}-L_0,\qquad D=|M-d| .
$$
At either far endpoint $|d|=f$ where, writing $d=x\pm iy$,
$$
 .887<x<.890,\quad 1.916<y<1.919,\quad
 2.110<f<2.117,\quad 1.13<\arg(x+iy)<1.15 .
$$
One has $n>f$. Equality would make the segment straight in space at both endpoints and give two different values for $M$. Thus $D>0$ throughout.

The ruling direction is horizontal because the strip is tangent to the horizontal disks on open sets. Projection along the ruling is unchanged from the developed segment. Hence the horizontal profile axis is necessarily $(M-d)/D$ in the moving frame, with its sign chosen to give positive projected material length $u$. The signed spatial projection $v$ satisfies
$$
 u-v=D,\qquad u+v=\frac{n^2-|d|^2}{D},\qquad
 u^2-v^2=n^2-|d|^2.
 \tag{2}
$$
Indeed a unit-speed profile can only lose projection along its own starting direction. Denote its tangent angle from that horizontal direction towards the upward vertical by $\theta(s)$, $0\le s\le u$. The terminal tangent is the starting tangent by the common frame registration, and the height change is zero. We have
$$
 \theta(0)=0,\qquad\theta(u)=2\pi k,\qquad
 |\theta'|\le1/\rho,\qquad
 \int_0^u e^{i\theta(s)}\,ds=v .
 \tag{3}
$$
The second equation uses a single integer $k$ for the whole clock. Indeed the profile axis is continuous by $D>0$, and projecting the material tangent perpendicular to the ruling and normalizing it determines this unit tangent continuously.

## The zero-turn obstruction

We first give a general inequality. If (3) has $k=0$ and $v=-w\le0$, then
$$
 u\ge w+4\rho\left(\pi-\arctan\left(\frac{w}{2\rho}\right)\right).
 \tag{4}
$$
Let the angle range be $[\alpha-q,\alpha+q]$. Every nonnegative continuous function of the angle integrates in arclength to at least $2\rho$ times its integral over that range. To see this, start at zero, take successive visits to the two extrema and finish back at zero. On each piece integrate the function against $\rho|\theta'|\le1$ and bound below by the absolute integral between the endpoint angles. Thus one may subtract the indicated uniform angle measure, leaving a nonnegative measure. If $q\ge\pi$, the two traversals of a complete angular period already cost $4\pi\rho$ with zero mean, so $u\ge4\pi\rho+w$.

Otherwise $|\alpha|\le q<\pi$. Projecting (3) onto the middle direction gives
$$
 -w\cos\alpha\ge4\rho\sin q+(u-4\rho q)\cos q.
$$
This forces $q>\pi/2$. Put $V=w/(4\rho)$. The projection bound and the norm of the residual vector after subtracting $4\rho\sin q\,e^{i\alpha}$ give
$$
 \frac{u}{4\rho}\ge q+
 \max\left\{-\tan q-V,\sqrt{V^2+2V\sin q\cos q+\sin^2 q}\right\}.
$$
Both estimates use $\cos\alpha\ge\cos q$. With the initial $q$ included the first expression decreases and the second increases. For the latter, subtract the square of $V\cos(2q)+\sin q\cos q$ from the radicand to get $(V\sin(2q)+\sin^2 q)^2$. At $q=\pi-\arctan(2V)$ the two expressions coincide, including the endpoint limit when $V=0$. This proves (4).

At one of the two far phases, $M\cdot d\le nx<f^2$, so $v<0$. Apply (4) and (2). With $z=w/(2\rho)$ and $b=\pi-\arctan z$,
$$
 n^2\ge f^2+16\rho^2 b(b+z).
$$
The minimum of $b(b+z)$ for $z\ge0$ occurs between $1.20$ and $1.28$. Its derivative has the sign of $b(z^2-1)-z$, and $(z-1/z)b$ increases strictly for $z\ge1$, with values below and above one at the two stated bounds. Thus $b(b+z)>2.23(2.23+1.20)$. The lower bound on $n^2$ is greater than $L_0^2$ by (1). This excludes $k=0$.

## Which directions can wind

If $k\ne0$, the angle integral contains at least one complete turn with density $\rho$, so
$$
 D\ge K,\qquad S:=u+v\ge K,\qquad K=2\pi\rho>1.796 .
 \tag{5}
$$
This follows by integrating $1\mp\cos\theta$. For $\psi=\arg M$ in $[-\pi,\pi]$, take the more adverse of the two far phases in the inequality $D\le(n^2-f^2)/K$. It yields
$$
 x\cos\psi-y|\sin\psi|
 \ge\frac{n^2+f^2-(n^2-f^2)^2/K^2}{2n}>-1.48 .
$$
Indeed $n^2-f^2\ge K^2$, and the displayed fraction decreases with $n$ on that range and increases with $f,K$. Use $n<3.776,f>2.110,K>1.796$. The interval $1.30\le|\psi|\le2.78$ violates this inequality, as seen at its endpoints and the unique intervening minimum. If $\arg(x+iy)\le|\psi|\le1.30$, the closer of the two far chords instead gives
$$
 D^2\le(n-f)^2+nf(.17)^2<1.796^2,
$$
again impossible. It remains to consider alignment and near reversal.

## Alignment and the secant angle

If $|\psi|<\arg(x+iy)$ there is a phase at which $M$ and $d$ have the same direction. Then $u=n$, and the actual marked segment maps into a single vertical plane with no transverse drift. Its image $\gamma$ must be a simple regular arc from $(0,0)$ to $(|d|,0)$ with initial and final tangents pointing to the right. Use these local coordinates in its plane.

The secant angle of $\gamma(b)-\gamma(a)$, $0\le a<b\le n$, extends as a direction on the diagonal by the tangent. Lift it continuously to a real angle on the closed parameter triangle with value zero at $(0,0)$. Its value at $(n,n)$ is $2\pi k$ and its value at $(0,n)$ is a multiple of $2\pi$. One of the two edges with a fixed endpoint therefore sees a complete circle of directions from that endpoint. In particular there are points on both the upward and the downward vertical rays from the endpoint, each at distance at least $2\rho$ by its two tangent balls.

Suppose $k>0$. The curve of centres
$$
 C_+(s)=\gamma(s)+\rho(-\sin\theta(s),\cos\theta(s))
$$
has length $n-2\pi k\rho$ because its speed is $1-\rho\theta'\ge0$. At the downward point it lies at horizontal distance at most $\rho$ from the endpoint's vertical line and at height at most $-\rho$. Its ball is on the opposite side of the surface from the ball centred directly below the endpoint. Their centres are at distance at least $2\rho$, forcing the height of $C_+$ there to be at most $-(1+\sqrt3)\rho$. Since its two endpoint heights are $\rho$, this implies
$$
 n\ge (2\pi+4+2\sqrt3)\rho>L_0.
$$
For $k<0$ use the reflected argument with $C_-$ and the upper point. This eliminates the entire alignment range.

## The first upward turn in the reversed range

It remains that $|\psi|>2.78$, so write $\psi=\pi+\eta$ modulo $2\pi$ with $|\eta|<.362$. At either far phase $M\cdot d<0$ since
$$
 -.887\cos(.362)+1.919\sin(.362)<0 .
$$
Thus $S\le(n^2-f^2)/\sqrt{n^2+f^2}<2.3$ there.

Suppose $k>0$. At time zero the angle must reach $\pi/2$ before $-\pi/2$. Otherwise the extra visit to $-\pi/2$ and return to zero before a full positive turn would imply
$$
 S\ge 2\pi\rho+2\rho\int_{-\pi/2}^0(1+\cos\theta)\,d\theta>2.3 .
$$
At the first upward vertical tangent the horizontal displacement along the profile axis $e$ is at least $\rho$. Indeed up to that time $\cos\theta\ge0$, and its integral is at least $\rho$ times the change in $\sin\theta$. The inward normal, initially downwards, now points along $e$.

Here $e$ is the unit direction of
$$
 \big(-n\cos(\tau+\eta)-(C-L_0\cos\tau),\quad
       -n\sin(\tau+\eta)+L_0\sin\tau\big)
$$
in the fixed $E,T$ basis. Since $n\ge\sqrt{f^2+K^2}>2.77$ and $.028<\tau+\eta<.752$, the first coordinate is below $-3.57$ and the second has magnitude below $1.37$. Thus $e\cdot E<-.933$ and $|e\cdot T|<.36$. The horizontal coordinates of the first platform centre $P_0$ in this basis satisfy $P_0\cdot E<-1.188$, $|P_0\cdot T|<.272$. The lower inner centre used in (1) has $E$ component at least $\sqrt3/2+.144$ and $T$ component of magnitude below $.255$. Therefore the projection along $e$ from that lower centre to $P_0$ exceeds
$$
 .933(1.188+\sqrt3/2+.144)-.36(.272+.255)>1.85 .
$$
At the first vertical tangent the displacement along $e$ and the inward normal offset add at least another $2\rho$. The two inner balls force $D_0>1.85+4\rho>2.90$, a contradiction.

## The downward passage over the retained lower plane

For $k<0$ in the reversed range there is a phase with $|\delta|<.10$ at which $M$ and $d$ point in exactly opposite directions. Indeed the argument of $C e^{i(.10)}-L_0$ exceeds $.362$. At this phase set $d_*=|d|$. We have
$$
 1.267<d_*<1.342,\qquad
 u=n,\qquad v=-d_* .
$$
The whole marked segment lies in the vertical plane through the two platform centres. Use $X$ along the chord **from** the first centre towards the second, with origin at the chord midpoint, and keep the physical vertical coordinate $Z$. The vertical plane is at horizontal distance $r_*=d_*/(2\sqrt3)$ from the pole by the equilateral arrangement of the three platforms. In particular $.36<r_*<.388$.

Write $F$ for the arc in this plane, $N$ for the inward normal, $I=F+\rho N$ and $O=F-\rho N$. If $\beta=-\theta$, the tangent and inward normal in this orientation are
$$
 F'=(-\cos\beta,-\sin\beta),\qquad
 N=(\sin\beta,-\cos\beta).
$$
Thus $I'=(1-\rho\beta')F'$ with nonnegative factor, and
$$
 \operatorname{length}(I)=n-2\pi |k|\rho<1.98,\qquad
 X_I'=|I'|N_Z.
 \tag{6}
$$
Both ends of $I$ have height $Z_*-\rho$. The sum of the distances from any point of $I$ to these ends is at most $1.98$, giving
$$
 |Z_I-(Z_*-\rho)|\le\tfrac12\sqrt{1.98^2-1.267^2},
 \qquad -.48<Z_I<1.057 .
$$

Consider a subarc of $I$ crossing from $X_I=-.25$ to $X_I=.25$ and remaining in that interval. One may take a first hit of the right side and the last hit of the left before it. We claim $Z_O>.76$ all along this crossing.

At $X_I=0$ the flat lower mark directly underneath is available. Its exterior ball centre at height $-\rho$ must have distance at least $2\rho$ from $I$. The lower height bound on $I$ forces $Z_I\ge\rho$. Consequently $Z_F\ge0$, and $F$ also projects to the flat part of the lower disk, since $|X_F|\le\rho$ here and the radial distance is between $r_*$ and $\sqrt{r_*^2+\rho^2}$. These are distinct labels on an embedded surface, so the ball above the lower mark forces $Z_F\ge2\rho$. This proves $Z_O\ge\rho$ here.

Throughout the crossing $|X_O|\le.25+2\rho<.83$. The horizontal radius of $O$ lies between $.36$ and $\sqrt{.388^2+.83^2}$. Its horizontal distance from the retained flat annulus $.15<r\le.60$ is therefore less than $.317$. The corresponding lower inner ball centres are at height $\rho$. Since $O$ is an exterior centre,
$$
 |Z_O-\rho|\ge\sqrt{4\rho^2-.317^2}.
$$
The sign is positive by the midpoint test and continuity, proving the claim.

It follows that $Z_I>.76+2\rho N_Z$ and hence $N_Z<.52$ on the crossing. By (6) its length is at least $.50/.52$. At both ends $N_Z\ge0$, since there are arbitrarily close points of positive $X_I'$ on the crossing side. In particular the height at both ends exceeds $.76$. Reaching those ends from the platform centres of the offset curve costs at least
$$
 2\sqrt{(1.267/2-.25)^2+(.76-.295)^2}.
$$
Adding this to $.50/.52$ exceeds $1.98$, contradicting (6). This finishes the last case.

The obstruction uses a single ruling axis per time and one developed straight path of the stated span. Longer paths, a change of ruling family along the path and passages through nonzero Gaussian curvature are distinct questions.
