# The outer medial spheres of an inward-center set control the full tube of a canonical completion

Let $A\subset\mathbb R^3$ be compact and nonempty. Include all prescribed inward centers $p-RN_p$ in $A$. Every prescribed outward center $p+RN_p$ must have distance at least $2R$ from $A$. Extra inward centers are allowed. For $y\in\mathbb R^3$ put $d=d_A(y)$, and let $C(y)$ be its compact set of closest centers in $A$. Let $b(C)$ denote the radius of the smallest enclosing Euclidean ball of a compact set.

Fix $0<r<R$. Assume that at every $y$ with
$$
             \sqrt2 R\le d<\sqrt{2R^2+2r^2}
$$
one has $d^2+b(C(y))^2<4R^2$. Then a canonical compact $C^{1,1}$ boundary through the prescribed feet, with the prescribed normals, has **reach at least $r$**. Its enclosed set contains the union of all open $R$-balls centered in $A$ and is contained in $\operatorname{conv}(A)+\overline B_R$. In particular its diameter is at most $\operatorname{diam}(A)+2R$. All the data on any connected prescribed surface patch lie on the same connected component.

For example, if all nearest-center sets in the shell $\sqrt2R\le d<2R$ have diameter at most $D<4R/\sqrt3$, one obtains
$$
               \mathrm{reach}\ \ge\ \sqrt{R^2-3D^2/16}.
$$
One needs to control only empty spheres in the indicated outer shell whose contact sets are sufficiently spread. Volumes far from that shell impose no covering condition. At $R=.87$, a lower bound of .86578 allows contact diameter .1976. The bounds below characterize the minimum zero-level gradient of this particular construction. The geometric reach can be larger.

## Dual form of the sharp gradient extension

Write $u(x)=\min(R/2,-R/2+d_A(x)^2/(2R))$. Take the greatest convex minorant of $u+|x|^2/(2R)$ and subtract $|x|^2/(2R)$, obtaining $F$ from the [signed-center extension](R940-the-two-signed-center-sets-have-an-optimal-gradient-extension-and-their-second-moments-constrain-every-closed-tube.md). The opposite-center separation gives the lower Taylor obstacles for the prescribed jets. The upper obstacles use $A$. Thus $F(p)=0$, $\nabla F(p)=N_p$ and $\operatorname{Lip}(\nabla F)\le 1/R$.

There is also the explicit formula
$$
 F(x)=\sup_y\left\{-\frac{|x-y|^2}{2R}
       +\min\left(\frac R2,-\frac R2+\frac{d_A(y)^2}{4R}\right)\right\}.
$$
Indeed the function before convex minorization is the infimum of $R/2+|x|^2/(2R)$ and the quadratics $-R/2+(|x-a|^2+|x|^2)/(2R)$ for $a\in A$. Their conjugates, maximized over this list, give $R|v|^2/2+\max(-R/2,R/2-d_A(Rv)^2/(4R))$. Conjugating again and setting $y=Rv$ gives the formula. The maximizer is unique since the conjugates have a common positive lower Hessian bound and hence have strongly convex supremum. The envelope derivative is $\nabla F(x)=(y-x)/R$.

The upper obstacle ensures $F<0$ on the open balls of radius $R$ centered in $A$. Outside $\operatorname{conv}(A)+\overline B_R$ choose the outer projection normal to $\operatorname{conv}(A)$ and take $y$ a distance slightly less than $R$ farther along that direction from $x$. Then $d_A(y)>2R$, giving $F(x)>0$. This also proves compactness of the zero set.

## Exactly which empty spheres can lower the gradient

At $F(x)=0$, use the unique maximizer $y$. If $d_A(y)\ge2R$, the formula gives $|y-x|=R$. Otherwise it gives
$$
     2|y-x|^2=d^2-2R^2 .
$$
The subgradient condition on the active set gives $x=(y+\bar a)/2$ with $\bar a$ in the convex hull of $C(y)$. This follows directly from the conjugate's active quadratic gradients $(y+a)/2$. Conversely, every choice of such a barycenter at $d<2R$ gives this same maximizing $y$ for the corresponding $x$, by convex duality. Write $V$ for the variance of a representing probability measure on $C(y)$. Since every supported center has distance $d$ from $y$,
$$
   V=d^2-|y-\bar a|^2,\qquad
   F(x)=0\ \Longleftrightarrow\ V=4R^2-d^2,\qquad
   R^2|\nabla F(x)|^2=R^2-V/2 \quad(F(x)=0).
$$
The attainable variances form the whole interval $[0,b(C(y))^2]$. The upper bound follows by centering at a smallest enclosing ball's center. That ball's contact points have its center in their convex hull by the separating hyperplane theorem. A probability supported there attains the squared radius, and taking continuous mixtures with a point mass fills the interval. Thus the condition in the statement rules out exactly the zero points with $R|\nabla F|<r$. Jung's dimension-three inequality gives $b(C)^2\le 3D^2/8$ and the diameter corollary. It also follows directly by representing the enclosing ball's center by at most four boundary points with weights $w_i$: its squared radius is half the average squared pair distance, at most $D^2(1-\sum w_i^2)/2\le3D^2/8$.

The nonzero gradient gives a compact embedded $C^{1,1}$ level surface, oriented by $\nabla F$. For any two zero points Taylor's inequality implies the ordered chord bound $2r|N_x\cdot(x'-x)|\le |x'-x|^2$. Accordingly its reach is at least $r$, including separation between different components.

## Finite and moving tests

For finite $A$ the nearest set is constant on the relative interior of each Voronoi face, including lower-dimensional faces where several centers tie. The distance $d$ there is the distance to any one of those centers. It ranges over an interval by connectedness. Testing this interval against $2R^2\le d^2<2R^2+2r^2$ and $d^2+b(C)^2\ge4R^2$ therefore gives a finite face test, with strict face endpoints or their adjacent lower-dimensional faces treated explicitly. The condition is stronger than necessary for a chosen component if another component has the only small gradients.

A finite outer approximation can test a smooth physical $A$ without replacing its original prescribed continuum. For a spatial cell of radius $\delta$ with center $y_0$, take a finite $\eta$-net $a_i\in A$ and set $d_0=\min_i|a_i-y_0|$. Throughout the cell $d_A(y)\in[d_0-\eta-\delta,d_0+\delta]$. A closest center lies within $\eta$ of a net point satisfying $|a_i-y_0|\le d_0+\eta+2\delta$. Any ball containing these candidate points, enlarged by $\eta$, contains the entire true nearest set. Use the upper squared radius and the upper $d^2$ to discard inactive cells. Bounds uniform over a time interval can replace the static values.

If $A_t$ varies in Hausdorff distance continuously in a common bounded region, then $F_t$ varies continuously locally uniformly by the dual formula. Uniform spatial Lipschitz gradient bounds upgrade this convergence to local $C^1$. A common strict regular-level margin yields a continuous isotopy of compact level components through the prescribed material. Smooth approximation or a separately chosen $C^2$ registration with strict numerical slack is still needed for the problem's smooth category. The construction supplies no common metric on the free material. Those two further tasks must be addressed on the same completed movie.

## A connected solid set of admissible rolling centers on the actual two-pole handle

Use the common frame, origin, actual screw and retained sectors of [the two-pole disk](R940-one-rigid-disk-on-the-moving-two-pole-handle-and-the-curvature-and-area-still-required-outside-it.md). Let $R=.87$. Let $C_-=(-2.22,0,0)$, $C_+=(2,0,2)$, and let $\Gamma$ run along the segment from $C_-$ to the origin and then along the quarter circle $(2\sin t,0,2-2\cos t)$ from the origin to $C_+$. The notation $C_\pm$ in this subsection refers to the two fixed locations in the moving frame. Adjoin to the prescribed inward rolling centers the following three-dimensional compact set:
$$
 (\Gamma+\overline B_{.10})\ \cup\ \overline B_{.25}(C_-)
 \ \cup\ \overline B_{.129}(C_+)
 \ \cup\ \{C_++u(0,0,1):.129\le u\le.13\}.
$$
The last point is the actual inward center of the upper polar foot. Consequently the augmented inward-center set $A_t$ is connected. It varies continuously in Hausdorff distance. Each outward center of the physical handle remains at distance at least $2R$ from it. The initial inward-center diameter stays below $6.91771$ before arbitrarily small earlier physical regularizations. The resulting canonical scalar field has the prescribed jets and its negative region contains a **connected fixed-shape solid of volume greater than 19.6714**, transported by the same rigid frame throughout the motion. The complete diameter budget remains below $8.6578$. Whether every zero point has enough gradient to give the required geometric reach remains a separate whole-space test.

For the old moving screw use the outward enclosure in the material latitude, longitudinal width limit and entire pitch. At the reference center of each coordinate box, the distance to the axis segment follows by clamping its first coordinate. For the quarter circle the squared minimum subtracts four times the maximum of the projection of $(2-j,a)$ onto the positive quarter unit circle, in coordinates $(a,n,j)$. Use the norm on the quarter and the larger endpoint elsewhere. For the maximum initial distance use the minimum projection. Include the ball radii and the uncertainty of the coordinate box by the triangle inequality. A total of **148 visits and 113 terminal pitch intervals** returned zero unresolved comparisons. Lower bounds against the four parts (the segment, bend, south ball and full radius-.13 north ball) were respectively $1.74117439$, $1.74108053$, $2.07912235$, $2.81054357$. At the initial pitch the four upper bounds against the old inward centers were $6.681624$, $6.886016$, $6.762241$, $6.784995$. These strict bounds allow the small pulse, actual positive longitudinal widths, and common-frame placement used in the two-pole construction. [Directed full-pitch source](../scripts/r940_fit_a_solid_connected_rolling_center_core_between_the_two_polar_disks_on_the_screw_motion.js)

For completeness the new centers must also respect the existing rigid return. The positive elbow and hemisphere outward centers have distance $1.87$ from the quarter circle and nonnegative first coordinate. They therefore also have distance at least $1.87$ from the negative axis segment. Their distance to $C_-$ is at least $\sqrt{1.87^2+2.22^2}$. Their distance to $C_+$ is at least $1.87$. For the short extra radius to the north polar inward center equality at $2R$ can only concern the polar ray itself: the whole hemisphere is an exact concentric piece there. Away from a neighborhood of that point there is strict slack, including the rounded join with the elbow.

For a negative neck outward center of first coordinate $z$ and radial coordinate $p$, the actual meridian estimates give
$$
  -.913s\le z\le-.88s,\qquad
  1.87+.045s^2\le p\le1.87+.057s^2,\qquad 0\le s\le1.98 .
$$
In the lower bound for $z$ use $Z\le s$ and $G\ge s/10$. In the lower bound for $p$ use $H\ge1+.05s^2$ and $1-Z'\le.1067^2s^2/1.977$. Hence its squared distance to $C_-$ is at least $(2.22-.913s)^2+(1.87+.045s^2)^2>2.0796^2$, by completing the square even after dropping the quartic term. For the negative sphere the actual sphere center lies within $.04$ of $C_-$ and the outward-center radius exceeds $2.09$. The portion of this sphere with negative tilt has $p>2$. For its remaining portion its distance from the entire negative axis segment is at least $2.09-.04$, by projection along the negative axis. All negative centers satisfy $p\le2-z$ and $z<0$ except the starting circle with $z=0$. For the neck this follows from the bounds above, and the sphere has $z<-1.74$, $p<2.11$. Subtracting the squared distance to the origin from that to a point of the quarter circle gives a lower bound $4(2-p)(1-\cos t)-4z\sin t\ge0$. This also treats the positive terminal ball. The extra solid and the original rigid inward centers lie in the same ball of radius 3 about the origin. At all smoothing collars the inequalities have strict slack; the possible concentric polar equality remains on the unchanged polar disk. These bounds give the joint assertions for the true physical pieces.

Finally the negative region contains the open $.97$-neighborhood of $\Gamma$. The compact arc has normal-disk radius at least 2. In the bend plane, the circle's normal parametrization is one-to-one below that distance, the tangent segment and the two end caps are separated by the planes normal to the joining or terminal tangents, and out-of-plane coordinate is preserved. The two end half balls and the normal cross sections give volume $\pi(.97)^2(2.22+\pi)+4\pi(.97)^3/3>19.6714$. This construction prescribes additional inward centers as a choice of completion. The proof of a scalar zero level through the data and the quantitative medial-shell criterion above keep their respective hypotheses.

## A second completion tests a single distance level

Take $R_->0$, $R_+\ge r>0$, $L=R_-+R_+$, and a compact $A$ containing each prescribed inward center $p-R_-N_p$. Require $d_A(p+R_+N_p)\ge L$. Put $B=\{d_A\ge L\}$. At each $y\in\partial B$ let $C(y)$ be the nearest centers in $A$. If
$$
 m(y)=\operatorname{dist}(y,\operatorname{conv}C(y))\ge R_++r,
$$
the closed surface $\{d_B=R_+\}$ passes through the prescribed material, has the prescribed normals, reach at least $r$, and diameter at most $\operatorname{diam}A+2R_-$. Its bounded side contains the open $R_-$-balls of the centers in $A$. This is a second choice of surface for the same data. Only the exact distance level $d_A=L$ enters this test.

To prove it, fix a boundary point $y$ with any realized unit proximal normal $v$ of $B$ toward its complement. Every $w$ with $(y-a)\cdot w>0$ for all $a\in C(y)$ is strictly feasible by compactness: $y+tw\in B$ for small positive $t$. Hence $v\cdot w\le0$. Strict directions exist because $m(y)>0$. Finite-dimensional polarity of this cone gives $v=(\bar a-y)/|\bar a-y|$ for some $\bar a\in\operatorname{conv}C(y)$. The cone of such multiples is closed since that compact convex hull stays away from $y$. Every $z\in B$ satisfies $|z-a|^2\ge L^2=|y-a|^2$. Expanding and averaging over the centers representing $\bar a$ gives
$$
            2(R_++r)v\cdot(z-y)\le |z-y|^2 .
$$
Here a nonpositive left scalar product is automatic. Expansion of squared distances now gives uniqueness of nearest points throughout the open tube of radius $R_++r$ about $B$. The same inequality extends any realized normal ray with its nearest foot up to that radius. Distance is locally $C^{1,1}$ in this tube away from $B$. The level at $R_+$ admits tangent open balls of radius $r$ toward the nearest point because $r\le R_+$ and in the opposite direction by extending that normal. The 1-Lipschitz bound for distance makes both balls empty of the level. This proves the reach claim. At each prescribed $p$, the inward center's open $L$-ball excludes $B$, and the actual outward center belongs to $B$ at distance $R_+$. Therefore $d_B(p)=R_+$ and the normal toward the unbounded side is $N_p$ whenever the outward center lies in that side. In general the orientation toward $B$ already gives that normal. The open $R_+$-ball at every level point lies within $\operatorname{conv}(A)+\overline B_L$. Taking support in each direction gives the stated diameter bound.

Alternatively take $B$ to be the closure of the unbounded component of $\{d_A>L\}$. It suffices that every prescribed outward center lies in this $B$ and that the same $m$-bound holds on its boundary. Indeed a uniformly strict direction for the active centers makes each nearby active squared distance strictly increasing in this direction. All remaining centers outside a compact neighborhood of the active ones are inactive. Thus on a small box the common strict superlevel is locally the region above a continuous graph, and every strict direction enters that same component. Polarity and the proof apply unchanged. Every point outside $\operatorname{conv}(A)+\overline B_L$ remains in the unbounded component. This choice can discard enclosed cavities.

On the exact level $m(y)^2=L^2-b(C(y))^2$ by the variance identity. With both radii $.87$ and $r=.86578$, the enclosing-radius threshold is $\sqrt{1.74^2-(.87+.86578)^2}>.1211$. Finite sites require only clipped Voronoi faces meeting this one level. True continua use the net and spatial cell bound above restricted to cells containing $L$. Under a uniform strict $m$-bound for the full level, compactness and local increase along strict directions ensure that its boundary varies continuously when $A_t$ varies in Hausdorff distance. If the unbounded component is used, access to it from the specified outward centers must also be established.

Chazal, Cohen-Steiner, Lieutier and Thibert obtained the double-offset reach bound using the $\mu$-reach, which controls the critical function over all smaller radii. The proof here uses the cone on the one offset level and identifies the prescribed jets and diameter. [Shape smoothing using double offsets, Sections 4 and 5](https://membres-ljk.imag.fr/Boris.Thibert/Publications/DoubleOffsetSPM07.pdf)
