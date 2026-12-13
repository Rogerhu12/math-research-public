# A closed thick sphere carrying three full moving ovals and more than sixty-seven units of common metric

**Proved.** The three orthogonal ovals can be placed on one continuous motion of closed embedded spheres. There are $C^2$ embeddings $F_t:S^2\to\mathbb R^3$, continuous in $C^2$ for $0\le t\le1$, with
$$
    D_0<9.64,\qquad \inf_t\operatorname{reach}(F_t)\ge .97>.1D_0 .
$$
At time $295/324$ the two displacements satisfy
$$
             \delta_{\rm mat}\ge2.95>.30D_0,\qquad \delta_{\rm E}>.05.
$$
At time one the material lower bound reaches $3.24$. On a fixed connected material subset of area greater than $67.29$ all these embeddings induce exactly the same metric. This includes three entire annuli of widths $1.58,.66,.66$ meeting at six stations. There are eight complementary disks. **The present construction gives geometric fillings of those disks. Their metric has not been made common.**

We first give an explicit closed $C^{1,1}$ surface with reach at least one. Its center set is nonconvex during part of the motion. A two-sided estimate for the rounded boundary comes from an exterior ball inequality for that center set, including at the intersection of the moving sides. We then smooth the closed motion while retaining exact common-metric strips. The widths can also be decreased, for example to $.50,.20,.20$, to allow larger domains for changing the fillings.

## Modified ovals and their center profiles

Use the [three-oval construction](R940-three-orthogonal-ovals-sharing-six-flat-crossings-move-with-one-metric-on-a-thick-octahedral-neighborhood.md) with the parameters
$$
 a=4.70-3.24t,\quad c=6.16-a,\qquad b=4.20,\quad e=.80,\quad L=6.84.
$$
Here the central quarter in $xz$ is unchanged, and the two transverse quarters in $xy,zy$ use the new $b,e,L$. Write $B=b-1=3.20$. For either starting coordinate $p=a,c$ solve (1) of the three-oval proof for $u,\ell,v$, with its constant $b-e-1=2.40$. On $[-.96,.63]$ the function $p(u)$ decreases strictly from above $4.71$ to below $1.43$. Here $\ell>1.50$ and $v>.28$ by the same derivative calculation. More precisely $v>.339$ throughout the actual interval of controls. At its two ends use $u\in(-.95050,-.95046)$ for $p=4.70$ and $u\in(.61732,.61738)$ for $p=1.46$, then use $v'=-\ell\tan u$. The switch occurs at
$$
                      p(0)=L-b+2-\pi/2<3.070.
$$
Thus at most one of the two quarters has $u>0$. All these numerical bounds follow by substitution, for instance with the same trigonometric truncations as in the three-oval proof.

Use first the unrounded quarters. The inward centers at distance one in a transverse plane form the boundary of
$$
           \{(r,y): |y|\le B,\ |r|\le f_p(|y|)\}.
$$
Indeed the first straight gives $f_p=p-1$ on $[0,e]$. For $u\le0$, the first circular arc collapses to one point under this offset and
$$
             f_p(y)=p-1+(y-e)\tan u,\qquad e\le y\le B .
$$
For $u>0$, set
$$
 \begin{split}
   y&=e+2\sin\theta,\qquad f_p(y)=p+1-2\cos\theta
                          \quad (0\le\theta\le u),\\
   f_p(y)&=p+1-2\cos u+(y-e-2\sin u)\tan u
                          \quad (e+2\sin u\le y\le B).
 \end{split}
$$
The final turn in either case collapses to $(v,B)$ and $f_p(B)=v$. The final straight supplies the remaining boundary up to the axis. The whole half-width function is strictly greater than $.339$. For $u>0$ it is convex, nondecreasing, $C^1$ and has derivative in $[0,1)$ on the positive half. At any $y\ge0$ with derivative $F$ one has
$$
                             y\ge 2F/\sqrt{1+F^2}.                       \tag{1}
$$

Define the compact solid
$$
 \mathcal K=\{(x,y,z): |y|\le B,\quad |x|\le f_a(|y|),\quad |z|\le f_c(|y|)\}.
$$
All profiles and solids depend continuously on the motion parameter in uniform and Hausdorff distance, respectively. Only the $u>0$ case can produce nonconvexity.

## Exterior balls of radius two at all center contacts

We claim that for every unit outward normal $n$ in the normal cone at $P\in\partial\mathcal K$,
$$
                       4n\cdot(Q-P)\le |Q-P|^2\quad(Q\in\mathcal K).       \tag{2}
$$
Here the cone is the nonnegative span of the gradients of the active inequalities, including both supporting gradients at a corner of a concave width function. This suffices for every direction to an exterior point from its nearest foot. In fact, if such a direction were outside the gradient cone there would be a separating vector strictly increasing its scalar product and satisfying all the linearized constraints. A small perturbation makes all those constraints strict, by moving inward in the active transverse coordinates and inward in $y$ if at the top or bottom. A short step would decrease the distance. The same proof applies at a width kink by using the two affine inequalities there.

When both widths give convex constraints the claim is immediate. Otherwise interchange $x,z$ if necessary so that the nonconvex constraint has width $f=f_a$ with $u>0$ and the other has width $g=f_c$ with nonpositive turn. We may take the coordinates of $P$ nonnegative by reflection. If the $f$ constraint is inactive, the active supporting planes already give (2). Otherwise put $y=P_y$, $F=f'(y)$. Write
$$
 n=(\lambda,-\lambda F+\mu G+\tau,\mu),\qquad
                \lambda,\mu,\tau\ge0 .
$$
Here $-G$ is a supporting slope of $g$ at $y$ with $G\ge0$. A positive $\mu$ requires an active $g$ constraint and a positive $\tau$ requires $y=B$. We set $G=0$ when $\mu=0$.

All coordinates of $P+2n$ are nonnegative. For the middle one, if $\lambda F-\mu G-\tau>0$, unit length gives
$$
        \lambda F-\mu G-\tau\le F/\sqrt{1+F^2}
$$
by using $\lambda\ge(\lambda F-\mu G-\tau)/F$. Now apply (1). Hence to check distance at least two to $P+2n$ it suffices by reflection to take $Q$ nonnegative as well.

Write $Q-P=(w,h,v)$ and $U=4(w-Fh)$. If $\mu>0$, then $v+Gh\le0$ by the supporting plane of $g$. Also $\tau h\le0$. We only need to consider $U>0$. We have the planar estimate
$$
                         U\le\sqrt{1+F^2}(w^2+h^2).                      \tag{3}
$$
Indeed $(f(y),y)+2(1,-F)/\sqrt{1+F^2}$ belongs to the outer offset of the transverse oval by one. Its distance from the whole inward center region is at least two by the nested planar layers in the three-oval proof. This holds also at the top endpoint, using the limiting side normal. For an interior point of the region the bound follows by intersecting the segment with its boundary.

Let $D=1+F^2$ and $\xi=\mu G+\tau$. Unit length gives
$$
 \lambda\le\frac{F\xi+\sqrt{D(1-\mu^2)-\xi^2}}{D}
           \le \lambda_0+\frac{F\tau}{D},\qquad
 \lambda_0=\frac{F\mu G+\sqrt{D(1-\mu^2)-\mu^2G^2}}{D}.
$$
The second square root is real since $\xi\ge\mu G$. For $\tau=0$ the value $\lambda_0$ gives a unit vector with the indicated other coefficient $\mu$. Thus
$$
 \lambda_0-\frac1{\sqrt D}\le\frac{\mu FG}{D},\qquad
 \lambda_0\sqrt D\le
   \sqrt{\frac{(1+F^2)(1+G^2)}{1+F^2+G^2}}
      \le1+\frac{G^2}{2}.                                               \tag{4}
$$
For the middle inequality minimize $\lambda_0^2+\mu^2+(\mu G-\lambda_0 F)^2$ over the second coefficient at fixed $\lambda_0$.

If $h\ge0$, $U>0$ requires $h>0$, so $\tau=0$ and $0\le w\le h$ by the unit slope bound for $f$. Equations (3)–(4) give
$$
              \lambda U-(w^2+h^2)\le G^2h^2\le v^2.
$$
The last inequality uses the supporting plane when $\mu>0$, and $G=0$ otherwise. This proves (2) in that case.

If $h=-d<0$, we have $-Fd<w\le0$, hence $U\le4Fd$. The $\tau$ term in the bound on $\lambda$ contributes at most $4\tau F^2d/D\le2\tau d$ to $\lambda U$. This is covered by $-4\tau h$. The two estimates of (4) and (3) now give
$$
       \lambda_0 U-(w^2+h^2)\le\min(2\mu Gd,G^2d^2) .
$$
Finally,
$$
                      v^2+4\mu(Gd-v)\ge\min(2\mu Gd,G^2d^2).
$$
For $\mu>0$ minimize the left side over $v\le Gd$, with minimizer $\min(2\mu,Gd)$. The assertion for $\mu=0$ is immediate. These inequalities imply
$\lambda U+4\mu(v+Gh)+4\tau h\le w^2+h^2+v^2$, proving (2) at the remaining contacts. In particular the two widths are allowed to move simultaneously, including places where their normal generators have negative scalar product.

## The closed unit offset and its topology

An exterior point $P+s n$ with $0<s<2$ as above has $P$ as its unique nearest point of $\mathcal K$. Indeed (2) gives the strict lower bound
$$
          |P+s n-Q|^2\ge s^2+(1-s/2)|P-Q|^2 .
$$
Define $\mathcal A=\mathcal K+\overline B_1$ and $\Sigma=\partial\mathcal A$. Then $\Sigma$ is the unit distance level and has interior and exterior unit balls at every point $P+n$, centered at $P$ and $P+2n$. More explicitly the function $s(X)=\operatorname{dist}(X,\mathcal K)-1$ has a continuous unit gradient on $0<\operatorname{dist}(X,\mathcal K)<2$ by uniqueness and continuity of the projection. This follows by bounding the change in squared distance using the nearest points before and after a displacement. In this region it equals signed distance to $\Sigma$, by going along the indicated normal and using the one-Lipschitz bound. The signed levels are regular and the two tangent balls give reach at least one. For instance any two distinct candidate nearest points at distance $r<1$ would contradict the ordinary tangent-ball inequality by expansion of squared distances.

In fact $\Sigma$ is a radial graph about the origin. At any point $P+n$ use reflections to take $P$ in the first octant. When the solid is convex we have $P\cdot n\ge0$. Otherwise retain the notation of the exterior-ball proof. The only potentially negative contribution is $\lambda(f(y)-yF)$. By convexity, $f(y)-yF$ decreases on the positive interval, with minimum $v-B\tan u$. In the positive-turn case $v>1.70$ and $\tan u<.72$, using $0<u<.618$ and the decrease of $v$ there. Hence $1+P\cdot n>1+1.70-3.20(.72)>.39$, since $\lambda\le1$. Every ray from the interior origin exits exactly once by transversality and the compactness of the solid. This proves the sphere assertion.

## The three bands on the unit offset

For $|y|<e$ the central rectangle of $\mathcal K$ has constant half widths $a-1,c-1$. Its planar normal cones at all edges and corners lie in the corresponding spatial cones. Thus its entire rounded unit boundary in the $xz$ plane at this $y$ belongs to $\Sigma$, giving the central cylinder. For $|z|<.339$, the inward centers of the entire $xy$ oval at this $z$ are in $\mathcal K$ with slack in the $z$ constraint. The outward normals from these centers to the oval are in the cone used for (2). On the plane sides this is direct. At a collapsed first circular arc the directions run between the two side normals, and at the final circular arc they run between the side normal and the $y$ cap normal. The same applies to the $zy$ cylinder for $|x|<.339$. These give relatively open pieces of $\Sigma$, since at each interior point the two surfaces are local graphs over the same tangent plane. They overlap in flat rectangles by the station analysis of the three-oval construction. We will keep the slightly smaller closed half widths $.79,.33,.33$.

## Relative smoothing with a common metric on the bands

We give the argument because an unrestricted smoothing of the sphere could change the band metrics. All neighborhoods, distances and mollifier scales can be chosen uniformly in time. The functions $s_t$ above are continuous in time, and their spatial gradients are jointly continuous in a fixed small neighborhood of their zero levels, by compactness and uniqueness of the nearest point to $\mathcal K_t$. The two tangent-ball inequalities give a uniform second-difference bound. At $X=P+(1+\delta)n$ the two functions
$$
             1-|Y-P-2n|,\qquad |Y-P|-1
$$
bound $s_t(Y)$ below and above and agree with it at $X$. For $|\delta|\le\eta<1$ their Hessian norms at $X$ are at most $1/(1-\eta)$. In particular the second differences along short unit-direction increments of length $h$ are bounded in magnitude by $h^2/(1-\eta-|h|)$. Convolution in space on a small scale gives smooth functions converging in spatial $C^1$ on this neighborhood, with Hessian norm at most $1/(1-\eta-o(1))$ on the smaller tube. This also gives the $C^{1,1}$ regularity of the original levels.

On slightly larger open subbands than those retained use instead the signed plane distances to the **rounded** ovals of the three-oval construction, extended in the perpendicular coordinate. These local defining functions are $C^2$ in space, continuous in spatial $C^2$ in time for any fixed averaging length. The endpoint correction argument there applies for sufficiently small averaging lengths with the present data, since $\ell(1+\sin u)$ has a positive uniform lower bound. Their first derivatives and values converge uniformly to those of $s_t$ in sufficiently small fixed neighborhoods of the closed subbands. To see the equality of the limiting defining functions there, extend the product subbands within the open strips above. Their nearby normals realize signed distance to both the plane cylinders and $\Sigma_t$ by the normal cone and uniqueness estimates. Compactness gives uniform neighborhoods for the smaller closed bands. Convergence then follows by the continuity of the planar normal projections, also for the rounded profiles since their layers are nested by the same angle monotonicity. The Hessian bound for the new local functions in the tube is at most $1/(1-\eta-o(1))$ by the curvature bound one or by the same tangent-ball comparison.

The replacement neighborhoods may overlap only where both local models are on the same station plane, where the two signed functions agree exactly. Indeed we may take intermediate half widths strictly between the specified ones and $.80,.339,.339$ respectively. Every overlap on the limiting surface is strictly inside the two straight ranges in the relevant coordinates, since the central straights are at least $.46$ and the final transverse straights exceed $.339$. The positive margins allow smaller ambient neighborhoods with this property. The exact endpoint adjustments keep the station planes unchanged.

Choose a fixed smooth partition on space and time subordinate to these neighborhoods and the complement of the closed bands, using only the cylindrical functions near the bands. Blend the globally convolved defining function and the replacements there. For the resulting function $H_t$, the derivatives of the partition introduce $o(1)$ errors through order two, since they multiply differences of functions or first derivatives tending to zero. Thus $H_t\to s_t$ in spatial $C^1$, and at small fixed $\eta$ the Hessian norm in the smaller tube is at most $1/(1-\eta)+o(1)$. The level $H_t=0$ there is a closed $C^2$ sphere continuous in time, a small graph over $\Sigma_t$ along its continuous normals. For this last statement $H_t$ increases strictly on all sufficiently short normal segments, and the endpoint signs are opposite. The original normal coordinates cover a tube by (2), so the level has no extra component in that tube. The gradients and regular local graph charts are continuous in time, in the latter case with two spatial derivatives.

For the reach, choose $\eta$ small enough that the Hessian bound divided by the minimum gradient norm is strictly below $1/.97$ after smoothing. On chords shorter than a fixed small length, Taylor's formula then gives the ordinary tangent-ball inequalities at radius $.97$. On the remaining pairs use compactness and convergence of positions and normals to the original levels. Their radius-one inequalities have strict slack at $.97$ away from coincident feet. The restored inequalities imply reach at least $.97$, since a point having two nearest feet at distance less than $.97$ would violate them. This proves the all-time bound.

One can keep the material fixed on these bands throughout. Each rounded band has fixed arclength and its flat product metric. The overlapping rectangles are independent of time in their material coordinates. To extend the material parametrization to the whole sphere, at a fixed time $s$ choose a smooth ambient vector field transverse to the smoothed sphere, for example a smooth approximation of its unit normal. For nearby times first map each band point to its prescribed image and taper this displacement to zero in a slightly larger band neighborhood on the sphere of time $s$. Such neighborhoods exist by taking the pure cylindrical regions of the partition slightly larger than the retained bands. From each displaced point move a short distance in the chosen transverse direction at the original point until hitting $H_t=0$. The implicit function theorem gives a continuous $C^2$ family of maps, unchanged on the bands. It consists of diffeomorphisms for nearby times by $C^1$ closeness to inclusion, compactness and connectedness of the target. Composing such local identifications over a finite subdivision of time gives the asserted material motion. The smoothed initial sphere remains strictly radial by the preceding normal estimate and can be parametrized by $S^2$.

With $L_0$ the central quarter length, tending to $6.16-2+\pi/2$, the common area is
$$
                 1.58\cdot4L_0+1.32\cdot4L
                      -4(1.58)(.66)-2(.66)^2>67.29
$$
for sufficiently small fixed smoothing. The open cycles and overlaps have the same combinatorics as before.

## Whole-sphere diameters and displacements

For the unrounded model central symmetry gives the diameter of $\Sigma_t$ as twice one plus twice the maximum norm in $\mathcal K_t$. The squared maximum on a horizontal section of $\mathcal K_t$ is $y^2+f_a(y)^2+f_c(y)^2$ for $0\le y\le B$. It is convex separately on $[0,e]$ and $[e,B]$, since each nonnegative profile is constant on the first interval and affine or convex on the second one. Thus it suffices to test $e$ and $B$.

At the initial time, taking the squared norms before adding the unit ball gives
$$
             3.70^2+.46^2+.80^2,\qquad
                     v(4.70)^2+v(1.46)^2+3.20^2 .
$$
The first is larger since $v(4.70)<.342,\ v(1.46)<1.712$ by (1) of the three-oval proof. The initial outer radius is below $4.814$. At $t=295/324$ the two radii $a,c$ are $1.75,4.41$. In (1) there the angles lie in $(.5161,.5162)$ and $(-.7396,-.7395)$, respectively. Hence $v(1.75)>1.812$ and $v(4.41)>1.220$. The section $y=B$ alone gives an outer radius greater than $4.874$. Taking the smoothing sufficiently small, with Hausdorff change below $.002$, gives $D_0<9.64$ and a diameter increase greater than $.10$. This forces $\delta_{\rm E}>.05$ under every rigid alignment. The two $x$ stations remain exactly in place on the prescribed bands at each time, meaning their respective coordinates are $(\pm a,0,0)$. Their distance change gives both marked lower bounds.

The proof supplies a closed sphere throughout the motion with the required tube and both displacement margins. It leaves the full metric across the eight complementary disks unresolved.
