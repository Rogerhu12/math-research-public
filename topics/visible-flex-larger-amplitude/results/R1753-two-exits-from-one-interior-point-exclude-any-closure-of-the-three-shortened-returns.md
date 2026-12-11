# R1753. Two exits from one interior point exclude any closure of the three shortened returns

**Proved.** The disk of [R1745](R1745-an-earlier-closest-phase-and-shorter-approach-to-each-upper-disk.md) admits no closed continuation meeting the required reach and length comparison. This includes its fixed curved-core input and all sufficiently close polar members. The obstruction of [R1749](R1749-a-common-upper-disk-on-three-full-returns-through-the-moving-arms.md) only used one point of a particular rigid back. Here the entire missing part can move freely, in any topology. The numerical [search for a moving layer](../notes/2026-12-11-r1753-tangent-directions.md) preceded the proof and is independent of it.

We use two different rays to the outside of the body. The boundary meets each somewhere, giving two points which can be joined cheaply even though at either ray tip one of the two distant labels may be inaccessible by a direct estimate.

## The two marked arms

The reach radius $\rho=.1D_0$ must be at most $1/3.45<.290$. The normal pointing inside on the original lower plane is upwards, by the vertical samples of R1733. Put
$$
 A=2+\pi/3.45+.001,\quad
 (a,b)=(A-2.20\cos(.315),-2.20\sin(.315)).
$$
Use the first upper disk with centre $(a,b,Z_*)$, the next at angle $2\pi/3$ and the preceding arm at angle $-2\pi/3$. The mark $P$ starts at $(a,b-.030,Z_*)$. A second mark $P'$ starts at $(a-.030,b,Z_*)$. Take $Q$ on the preceding arm at developed coordinates $(1.745,.288)$. These satisfy the R1717 cut and angle conditions. The small closed upper disks include the indicated labels. Arbitrarily small inward displacements in those disks would work as well.

Here are enclosures at time zero, with $N$ the inward unit normal at $Q$.
$$
\begin{split}
 &.818<a<.821,\qquad -.683<b<-.680,\qquad .5797<Z_*<.581,\\
 &Q\in[-.330,-.329]\times[-1.148,-1.145]\times[.532,.535],\\
 &N\in[.270,.272]\times[.468,.471]\times[-.842,-.839].
\end{split} \tag{1}
$$
Use the R1741 formula at $\beta=3.45(.745-.0005)$ with axial coordinate $1+c+\sin\beta/3.45$, transverse coordinate $.288$, height $e+(1-\cos\beta)/3.45$ and local inward normal $(-\sin\beta,0,\cos\beta)$. The initial ramp terms satisfy $.00049999<c\le.0005$ and $0\le e<.000002$. Rotate the horizontal components by $-2\pi/3$. These bounds and the ones below can be checked with the Taylor polynomials of sine and cosine through degrees $19,20$ and their next absolute terms.

In fact $\rho>.266$. On the next arm use the same developed lower mark as for $Q$. Its inner ball centre has local first coordinate
$$
 1+c+(1/3.45-\rho)\sin\beta>1,
$$
so in the common frame its first coordinate is below $-.749$ and its second exceeds $.722$. The horizontal distance to $(a,b)$ exceeds $\sqrt{1.567^2+1.402^2}$. The first upper disk permits extending this by $.030$ between inner ball centres. Such centres are at distance at most $D_0-2\rho=8\rho$ since the enclosed body has the same diameter as its boundary. This proves the asserted lower bound.

At time $.78$ both $P$ and $P'$ are above second coordinate $.963$ at height $Z_*$. Indeed the centre has second coordinate $2.20\sin(.465)>.985$ and the two initial offsets rotate through $-.78$. The final cylinder input at $Q$ is
$$
 \xi=1.745\cos(.78)-.288\sin(.78),\qquad Y=1.745\sin(.78)+.288\cos(.78).
$$
Here $1.037<\xi<1.040$, $Y>1.431$. The resulting axial coordinate exceeds $1.036$ and the height is below $.003$, by the same turn formula. Rotation gives second coordinate below $-1.612$. Consequently at the initial placement the intrinsic distance from $Q$ to **each** of $P,P'$ exceeds
$$
 \sqrt{(1.612+.963)^2+(.5797-.003)^2}/1.0000011>2.62.
 \tag{2}
$$

## An interior point in the gap

Use (1) in [R1741](R1741-a-forbidden-segment-from-an-inner-gap-to-the-exterior-of-the-three-arms.md). In physical lengths write
$$
 r_A(W;R)=\max(2,|W-A-RN_A|/R,|W-A+RN_A|/R),\qquad
 G(r)=\arccos(1/r)+2\arcsin((r-1)/2).
$$
For $R$ no greater than the reach and $r_A<3$, if $W$ belongs to the surface the intrinsic distance to the label $A$ is at most $R G(r_A)$. Use temporarily $R=.266$.

Set
$$
 M_0=(.130,-.794,.430),\qquad M=(.350,-1.190,.580).
$$
The first is in the open inner ball of radius $.266$ at the known core point $(.098,-.590,0)$ since
$$
 .032^2+.204^2+.164^2<.266^2.
$$
Both points have distance less than $.795<3R$ to **each** of the four tangent centres at $P'$ and $Q$. For example the exterior centre at $Q$ has first coordinate in $[-.4024,-.4008]$, second in $[-1.2733,-1.2694]$ and height in $[.7551,.7590]$ by (1). The two distances from that centre are bounded above by
$$
 \sqrt{.533^2+.480^2+.330^2},\qquad
 \sqrt{.753^2+.084^2+.179^2}.
$$
At $P'$ the horizontal position of either centre is in $[.788,.791]\times[-.683,-.680]$, with vertical distance to $M_0$ at most $.417$ and to $M$ at most $.267$.

The whole segment is therefore in the four open balls of radius $3R$. If it met the surface, the path via the intersection would have length at most $2R(\pi/2+\pi)<2.51$ between $P'$ and $Q$, contradicting (2). In particular $M$ is interior.

## Two exits and the entire radius interval

At radius $R=\rho$ take
$$
 X_*=(.350,1.075-9R,.580),\qquad
 Y_*=(.640,1.122-9R,.580).
$$
The inner centre at the topmost rim in the horizontal second coordinate of the next upper disk has coordinates
$$
 U=(-a/2-\sqrt3 b/2,\ \sqrt3 a/2-b/2+.030,\ Z_*-R).
$$
Its first coordinate is below $.184$ and its second exceeds $1.078$. The whole body lies within $D_0-R=9R$ of $U$ by the inner ball. Thus $X_*$ is exterior. The other endpoint is also exterior since
$$
 |Y_*-U|^2-(9R)^2
 \ \ge\ .456^2+(.265)^2-18(.290)(.044)>0 .
$$
The segments from $M$ to $X_*,Y_*$ must hit the surface at some $X,Y$ respectively.

The upper bound for the intrinsic distance from $Q$ to $P$ through these two points is
$$
 R\left[G(r_Q(X;R))+2\arcsin(|X-Y|/(2R))+G(r_P(Y;R))\right].
 \tag{3}
$$
For a fixed radius it suffices to bound (3) at the four endpoint pairs. The normalized distances must stay below $3$ for the first and last terms and the middle chord below $2R$. These are convex constraints, and (3) is convex by the calculation in R1741. In addition, for each of those four pairs **the physical length in (3) is convex in $R$**. Indeed all position differences and differences to tangent centres there are affine in $R$. For a convex function $f$ the quantity $R f((u+Rv)/R)$ is convex for $R>0$ by Jensen with weights proportional to the respective radii. This applies to the maximum of the norms followed by $G$ and to the middle term. The constraints interpolate in the same way. Thus only $.266,.290$ need checking.

Here are upper bounds from (1). The last three columns are physical chord lengths.
  
| $R$ | $r_Q(M;R)$ | $r_Q(X_*;R)$ | $r_P(M;R)$ | $r_P(Y_*;R)$ | $|M-X_*|$ | $|M-Y_*|$ | $|X_*-Y_*|$ |
|---|---|---|---|---|---|---|---|
| .266 | 2.95 | 2.95 | 2.75 | 2.75 | .130 | .302 | .294 |
| .290 | 2.75 | 2.95 | 2.75 | 2.95 | .345 | .416 | .294 |

For instance at $.290$ the distances from $X_*$ to the inside and outside centres at $Q$ are at most $\sqrt{.602^2+.527^2+.293^2}$ and $\sqrt{.759^2+.255^2+.200^2}$. At $Y_*$ the bound for both centres at $P$ is $\sqrt{.181^2+.778^2+.291^2}$. The last column is $\sqrt{.290^2+.047^2}$ rounded up.

Use $G(2.75)<3.35$ and $G(2.95)<3.94$, for example by bounding the respective arccosines by $1.20,1.23$ and arcsines by $1.07,1.35$. At the lower radius all middle terms in the brackets are below $1.22$. At the upper radius this term is below $1.63$ when one point is $M$, and below $1.08$ for the two outer endpoints. Thus (3) is bounded above by the largest of
$$
 .266(2\cdot3.94+1.22),\qquad
 .290(3.35+3.94+1.63),\qquad
 .290(2\cdot3.94+1.08).
$$
All are below $2.60$. This contradicts (2).

All the geometric tests have strict slack at a finite number of material points. They persist for sufficiently close polar members, where the normal and centre formulas used for the inequalities change continuously. The result applies to every closure containing the specified window data. It leaves the design of differently registered windows open.
