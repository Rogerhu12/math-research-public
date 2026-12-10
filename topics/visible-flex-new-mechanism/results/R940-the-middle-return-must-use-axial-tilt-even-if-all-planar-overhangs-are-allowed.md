# A trapped pair of offsets forces axial tilt even with overhangs

Use the actual fifteen-edge roll, the optional left bump and the hypotheses of the [return-arc estimates](./R940-every-return-of-the-fifteen-edge-roll-needs-reverse-curvature-and-the-middle-gap-requires-overhang-or-axial-tilt.md). The overhang option in the previous alternative can be removed on a nearby interval.

**At phase $.43$, in every regular section $Y=y$ with $.300\le y\le.320$, the component through the roll has some point with $|N_Y|>.15$.** This point is outside the rolled disk. The conclusion holds for every possible exterior shape, even if the planar section folds back repeatedly, and is independent of the genus. In particular a construction with a second directrix in a uniform axial strip through these levels cannot work, whatever signed curvature or length is assigned to the return.

The proof compares the area of the two-sided planar tube with the area actually available between the two parallel curves. We use $R=.81$ for the planar radius, and put $t=2R=1.62$ in this proof.

## A genuine section and the length it must carry

Take $a=-4.552$, $b=3.863$ in the current directrix parameter. The closed rectangle $[a,b]\times[.300,.320]$ after rotation back by $.43$ has distance greater than $.0015$ from every original supporting line on the inside. This follows by the four corner determinants as in the cited proof. The optional bump center has current $Y=-4.13\sin(.01)$ and its support radius is at most $.34$, so it misses the entire strip. The disk part of the section is unchanged. Traverse the directrix $G=\Gamma|_{[a,b]}$ forward, then the rest of its section component $C$ back to $a$. In comparing these two labels with phase zero the chord at $y=.31$ has length greater than $4.1399$. Indeed at that phase the directrix arguments are $a\cos(.43)+.31\sin(.43)$ and $b\cos(.43)+.31\sin(.43)$ and the axial separation is $(b-a)\sin(.43)$. The unsmoothed chord is in $(4.14017,4.14019)$ and smoothing costs at most $.00017$. The loss elsewhere in the strip is at most $.02\sin(.43)$. By the common metric test the complementary length exceeds $4.13$ even with the allowed relative error. Therefore
$$
 |C|>8.415+4.13=12.545.
$$

Assume throughout $C$ that $|N_Y|\le.15$. The spatial tube radius exceeds $.82$ by the initial width estimate. For a chord in this plane the two-point ball inequalities hold with the projected unit normal and radius at least $.82\sqrt{1-.15^2}>R$. Indeed the normal component of the chord is divided by $\sqrt{1-N_Y^2}$ in normalizing the projection. Thus the planar curve has a regular injective tube up through both offsets of size $R$. For clarity each point on a normal segment of that length is strictly closer to its own foot than to any other foot by the strict two-point inequalities. The diagonal limit bounds curvature strictly below $1/R$. In particular the area between these two offsets equals
$$
 2R |C|=t|C|,
$$
by integration of the normal coordinate Jacobian $1+u k$ on $-R\le u\le R$.

## Two arcs and their convex hulls

Use the right normal $n$ of the oriented plane curve in the original $(X,Z)$ coordinates. The two offsets of the **whole** curve will be denoted $I=C-Rn,\ O=C+Rn$, using position parametrizations. The same operations on $G$ give known arcs $G_i,G_o$. Each pair of opposite tangent disks of radius $R$ lies on opposite sides of the simple curve and has disjoint interiors. Thus
$$
 \operatorname{dist}(I,O)\ge t .
$$
Let $K_i,K_o$ be the convex hulls of the two known arcs. Both boundaries consist of the respective arc and its end chord. Indeed their speeds relative to $G$ are $1\mp R\kappa>0$, and their common tangent turns monotonically through
$$
 4.14832<\Theta<4.14834.
$$
For each arc the chord from its final to its initial point has forward angle between $\Theta$ and $2\pi$, with both added positive turns below $\pi$. This is also verified by the coordinates below. Completing by that chord gives the boundary of a convex set since the total turn is $2\pi$ with no reversal (projection on any direction has just one increasing and one decreasing part, allowing flats).

Use orthogonal coordinates $(u,v)$ in the plane with origin $G_o(b)$, $G_o(a)=(d,0)$ and positive $v$ on the side opposite the known outer arc. Let $B=G_i(b)$ and $A=G_i(a)$. The following enclosures suffice:
$$
 \begin{gathered}
 3.2368<d<3.2373,\qquad
 B\in(1.448,1.4493)\times(-.726,-.7245),\\
 A\in(1.849,1.8505)\times(-.8373,-.8358),\qquad
 .415<|B-A|<.417 .
 \end{gathered}
$$
The coordinates follow by the [constant-cell recurrence with the same smoothing bounds](./R940-four-negative-curvature-departures-and-one-entire-common-collar-of-the-changing-fifteen-edge-roll.md). To reproduce them start at $-4.6$. The unsmoothed initial position is $(.048,0)$ and the final position and angle are $(-.93898961,1.52906124,4.14832693)$ within $2\cdot10^{-7}$ per entry. Use $n=(\sin\theta,-\cos\theta)$ and add or subtract $Rn$. In computing $A,B$ one may use the dot products of the two vectors $-t n$ with the unit chord and its perpendicular, adding $(d,0)$ at $A$. The chord changes by at most $.00017$ and the endpoint angles do not change. The normalized chord changes by less than $.000106$ by the triangle inequality. The same elementary trigonometric bounds as in the directrix proof apply.

Both known chords have length below $2t$, so each point on either chord has distance less than $t$ from at least one of its own endpoints. Therefore $I$ cannot intersect $\partial K_o$, and $O$ cannot intersect $\partial K_i$. The arc $G_i$ is inside $K_o$ at some point. For example $B$ lies strictly inside the triangle of $G_o(b),G_o(a),G_o(0)$, since the same recurrence places $G_o(0)$ in $(1.86,1.88)\times(-4.23,-4.20)$ in these coordinates. The point $G_o(b)$ is outside $K_i$ by support in direction $n(b)$. Connectivity gives
$$
 I\subset \operatorname{int}K_o,\qquad O\cap K_i=\varnothing .
$$
Since the two offsets are nested, $O$ must be the enclosing one. Otherwise the interior offset in the bounded-component sense would meet the boundary of a convex body strictly containing the enclosing curve. In what follows we use the bounded regions of $I,O$ with their boundaries included.

## Upper bound for the region enclosed by $I$

In fact $I$ lies in the union $K$ of $K_i$ and the triangle with vertices $B,A$ and
$$
 P=(d/2,-\sqrt{t^2-d^2/4}).
$$
To see this take $p\in I\setminus K_i$ and its nearest point on $K_i$. If the foot is on the smooth open arc, $p$ lies outward on the normal there. Its outward distance is at most $t$ by support of $K_o$ in that direction. This contradicts distance at least $t$ from the corresponding point on $G_o$. Thus the foot is on the chord or at an endpoint.

The outward chord normal, proportional to $(B_v-A_v,A_u-B_u)$, has both components positive. Its dot products with the two endpoint normals $-B/t$ and $((d,0)-A)/t$ are positive by the displayed boxes. Hence in all three cases $p$ lies above the line $BA$. More explicitly, at either endpoint the possible outward directions form the cone generated by the corresponding endpoint normal and this chord normal. These directions have positive vertical component. Project the cones up to $v=0$. The extreme rays from $B$ meet that line at $0$ and between $1.63$ and $1.67$ in the $u$ coordinate. From $A$ they meet it between $2.07$ and $2.10$, and at $d$. The chord interior rays interpolate between the two rays in its normal direction. Since $v(p)\le0$, in particular $0\le u(p)\le d$.

The two forbidden open disks of radius $t$ centered at $(0,0)$ and $(d,0)$ force
$$
 v(p)\le-\sqrt{t^2-\min(u(p),d-u(p))^2}.
$$
On $[0,d/2]$ this convex graph passes through $B,P$, with positive derivative at $B$, while the line $BA$ slopes down. Thus $u(p)<B_u$ is impossible and between $B_u$ and $d/2$ the graph is below the segment $BP$. On $[d/2,d]$ the graph passes through $P,A$ and its derivative at $A$ is less than $-1$, strictly below the slope of $BA$. This likewise excludes $u(p)>A_u$ and gives the upper boundary $PA$. This proves the claimed containment. The set $K$ is a simple region without holes and therefore includes the whole bounded region enclosed by $I$.

## Upper and lower area comparisons

The outward parallel region $K+\overline B_t$ contains the region enclosed by $O$. Indeed the entire tube to the outside of $I$ is swept by straight segments of length $t$ from it to $O$. The following numerical bounds follow directly from the boxes (in particular $.0661<|P_v|<.073$):
$$
 \begin{aligned}
 |G_i|&=8.415-R\Theta<5.055,\qquad
 \operatorname{per}(K_i)<5.48,\\
 |BP|&<.682,\qquad |PA|<.806,\qquad
 \operatorname{per}(K)<6.55,\qquad
 \operatorname{area}(\triangle BPA)<.17 .
 \end{aligned}
$$
We have the outer area upper estimate
$$
 \operatorname{area}(K+\overline B_t)
 \le \operatorname{area}(K_i)+.17+6.55 t+\tfrac12 t^2(4.149+2.66).
$$
Here is a direct verification that allows for the nonconvex joins of $K$. Every outside point of this parallel region has a closest point on the boundary. For a smooth piece, integrate its outward normal Jacobian $1+u k$ for $0\le u\le t$, using nonnegative curvature of the known arc and the two segments. Overlaps only increase the estimate. The integral of curvature on the arc is $\Theta$. Neither $A$ nor $B$ contributes a positive normal sector. In fact the line segment from $B$ toward $P$ is strictly outside the supporting line of $K_i$ at $B$, as seen from the convex circle graph through $B,P$ and its tangent at $B$. The same holds at $A$. Thus both corners are reflex, with no exterior directions for a closest point at the vertex. At $P$ the normal sector has angle below $2.66$. Its supplementary angle is at least
$$
 \arctan\frac{1.6184-1.4493}{.726}
 +\arctan\frac{1.849-1.61865}{.8373}>.49 .
$$
This proves the estimate by including that sector of radius $t$.

For the opposite comparison, each point of $O$ has distance at least $t-.015$ from $K_i$. The only issue is the chord. For a nearest foot in its relative interior the squared distance to the nearer chord endpoint is at least $t^2$ and at most the squared distance to the chord plus $.417^2/4$. Use $\sqrt{t^2-.417^2/4}>t-.015$. All other feet lie on $G_i$. Moreover $K_i$ lies inside $O$ because it is connected, misses $O$ and contains $G_i\subset I$. Any point of $K_i$ at depth greater than $.015$ from its boundary has distance greater than $t$ from $O$, by following a segment to an arbitrary point of $O$ up to its first exit from $K_i$. It therefore lies inside $I$, since the entire annulus between the two curves has distance at most $t$ from $O$.

The area of this inner strip of width $.015$ in $K_i$ is at most $.015\operatorname{per}(K_i)$. For example, at each positive inner level below the inradius the inner parallel is convex, with perimeter no greater than that of $K_i$ by integration of projection widths. The latter formula follows by integrating the absolute projected tangent along a convex boundary, twice the projected width in each direction. Integration over the depth levels gives the assertion by coarea, since distance to the boundary has unit gradient almost everywhere in the interior. Consequently the area enclosed by $I$ is at least $\operatorname{area}(K_i)-.015(5.48)$.

Subtracting the two areas and dividing by $t$ gives
$$
 |C|\le 6.55+.81(4.149+2.66)+\frac{.17+.015(5.48)}{1.62}<12.23,
$$
contradicting the material bound $12.545$. This accounts for all allowed amounts of planar backtracking. The conclusion does not apply to unrestricted changes of the input roll or to returns with the required axial tilt.
