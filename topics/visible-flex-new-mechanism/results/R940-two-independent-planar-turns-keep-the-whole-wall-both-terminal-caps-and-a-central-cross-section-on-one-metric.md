# Two independent planar turns keep the whole wall, both terminal caps and a central cross section on one metric

**Proved.** There is a smooth embedded closed sphere varying continuously in spatial $C^2$ with
$$
 D_0<9.87,\qquad \operatorname{reach}>1,\qquad
 \delta_{\rm mat}>3.15,\qquad \delta_{\rm E}>.24 .
$$
The last two bounds hold at the same pose. The tube holds throughout. Material area, enclosed volume and total mean curvature are constant. One exact common metric holds on a connected region including

* a complete vertical wall of height $.40$ all around the body,
* two rigid terminal caps including their curved shoulders and straight continuations, and
* a transverse rigid band through the middle, including both upper and lower shoulders.

The complement consists of **four disks**, isometric to one another by the material symmetries at each pose. Thus the remaining metric problem can use a single disk with the indicated seam identifications. We have no common metric on that disk yet.

The mechanism permits the two rigid end pieces to move with **no slip relative to either arc** of the wall between them. The inner turn has a fixed radius and variable angle. On the outer turn two peaks grow while shallow bulges on the arms subside. This gives two separate arclength identities and an area identity simultaneously. The cross section avoids the complete circular meridians of the [constant radius pipe obstruction](R940-the-total-normal-rate-on-each-meridian-locks-a-whole-spatial-pipe-and-prices-the-bent-capsule.md).

## 1. The planar set

Use the following constants:
$$
 b=1.005,\quad d=2.025,\quad r=d-b=1.020,\quad
 Z=.95,\quad A_0=5.22,\quad B=4.30,\quad \alpha=.52.
$$
Write $n=(\cos q,\sin q)$, $e=(-\sin q,\cos q)$, $\nu(t)=(-\cos t,\sin t)$,
$$
                       \delta=\pi/2-q,\qquad A=A_0+r q.
$$
The parameter is $0\le\beta\le1.27$. We specify $q=q(\beta)$ below. The planar set $K$ is symmetric about the horizontal axis. Its inner edge is the arc $d\nu(t)$, $-\delta\le t\le\delta$, with two tangent straight continuations. In the upper arm, include
$$
     u n+(d+y)e,\quad 0\le u\le A,\quad 0\le y\le f(u),
\qquad f(u)=
 \begin{cases}
   w\sin^2(\pi u/B),&0\le u\le B,\\
   0,&B\le u\le A .
 \end{cases}                                                            \tag{1}
$$

On the bend put $\xi=\arcsin(\sin\beta/2)$. Except in the two angular gaps of half width $\xi$ centered at $\pm\alpha$ the set consists of the arc alone. In a gap include all radii from $d$ to
$$
             R(t)=d(2\cos l-\sqrt{4\cos^2l-3}),                          \tag{2}
$$
where $l$ is angular distance to the nearer end of the gap. This is the first intersection on that ray with the disk of radius $d$ centered at twice the radius on the nearer end ray. Thus a peak consists of two reverse circular arcs of radius $d$, meeting at a convex corner. The limiting zero-width segments in this description are part of the compact set. We will thicken in space before using it for material.

For one peak the increase over ordinary outer arclength and the area added are
$$
    E=2d(\beta-2\xi),\qquad I=d^2(2\sin(\beta-\xi)-\beta).                \tag{3}
$$
Indeed in coordinates with the central ray horizontal the arc down from the upper endpoint has position
$$
    P(v)=2d(\cos\xi,\sin\xi)-d(\cos v,\sin v),\qquad \xi\le v\le\beta .
$$
It ends at the central ray. Each half therefore replaces $d\xi$ by $d(\beta-\xi)$. Its absolute radial area integral uses $|\det(P,P')|=d^2(2\cos(v-\xi)-1)$, which is positive in this range. Subtracting the sector of angle $2\xi$ proves (3).

The extra straight-side arclength is
$$
   J(w)=\int_0^B\left(\sqrt{1+(\pi w/B)^2\sin^2(2\pi u/B)}-1\right)du.
$$
Set $I_*=I(1.27)$ and choose
$$
    w_i=.025+2I_*/B,\qquad
    w=w_i-2I/B,\qquad
    q=\frac{E+J(w)-J(w_i)}{2b}.                                         \tag{4}
$$
Then $I+Bw/2$ and $2b\delta+E+J(w)$ are constant. Both have direct geometric meanings below.

For $0<\beta\le1.27$, $E'>0$ and, writing $c=\cos\beta$, $C=\cos\xi$,
$$
                  I'/E'=d c(2C-c)/3\in(0,d/3].
$$
This follows by $\xi'=c/(2C)$ and $C^2-c^2=3\sin^2\xi$. Also $0\le J'(w)\le\pi^2 w/(2B)$. Thus $q$ is increasing from zero. Useful bounds are
$$
\begin{gathered}
 \xi<.49787,\quad .51394<I_*<.51396,\quad .26403<w_i<.26406,\\
 .5328<q(1.27)<.5332,\qquad
 \delta>1.0375,\quad \alpha-\xi>.022,\quad \alpha+\xi<\delta,\\
 |f'|<.194,\qquad |f''|<.283\quad\text{a.e.}
\end{gathered}                                                           \tag{5}
$$
For example at the endpoint $.4978645<\xi<.4978647$ by comparing sines, and $1.11079<E<1.11081$. Use
$$
      B(v^2/4-3v^4/64)\le J(w)\le Bv^2/4,\qquad v=\pi w/B,
$$
from the two quadratic and quartic bounds for $\sqrt{1+x^2}$. These scalar bounds can use the first eleven Taylor terms for sine and cosine up to $1.6$ with error below $2\cdot10^{-16}$, and $3.14159265358979<\pi<3.14159265358980$.

## 2. Reach, including the peaks

We prove $\operatorname{reach} K\ge d$. For a unit proximal normal $v$ at $P$ we verify
$$
                      2d\, v\cdot(Q-P)\le |Q-P|^2\qquad(Q\in K).           \tag{6}
$$
This says the open disk with center $P+d v$ and radius $d$ misses $K$. It implies uniqueness of the nearest point at distances below $d$, by expansion of squared distances.

First consider the inner arc. Its inward normal disk is centered at the origin and misses $K$. On the inner straight edge the corresponding center is $u n$. Every upper arm point is at transverse distance at least $d$. Every bend point has nonpositive projection on $n$ and radius at least $d$. A point of the lower arm is $v_0(\cos q,-\sin q)+a(-\sin q,-\cos q)$ with $v_0\ge0$, $a\ge d$. Its squared distance to $u n$ is
$$
        (v_0-u)^2+a^2+4uv_0\sin^2q+2u a\sin(2q)\ \ge\ d^2 .
$$

Now place a test center at $2d\nu(t)$ for any bend angle outside the open gaps. The disk misses the entire bend by (2), since the nearest possible center angle to a gap point is one of its two edges. In the upper arm coordinates the test center is $(-2d\sin j,2d\cos j)$, $j=\delta-t\in[0,\pi]$. Its distance squared to $(u,d+y)$ in these coordinates is at least
$$
                  u^2+(d-y)^2\ge d^2
$$
since $0\le y\le f(u)\le .283u^2/2$. Use reflection for the lower arm. These are exactly the test centers of the outer arc and both reverse arcs, including the one-sided centers at a peak.

At the upper peak let $p=\nu(\alpha)$. Its tip is a support point in direction $p$. On the bend this follows from the radial maximum. On the upper arm, projection on $p$ at $u$ is bounded by
$$
              (d+f(u))\cos(\delta-\alpha)-u\sin(\delta-\alpha)
                  \le d ,
$$
using $|f'|<.194$ and $\delta-\alpha>.51$. The reflected arm has smaller projection. The two extreme normals at the tip make angles $\pm\beta$ with $p$. An intermediate normal at angle $j\in[0,\beta]$ is the sum of $\sin j/\sin\beta$ times the positive extreme and $\sin(\beta-j)/\sin\beta$ times $p$. The first multiplier is at most one and the second is nonnegative, so (6) holds throughout the cone. The other half and the other peak are covered by the same calculation.

Finally on the upper outer straight graph the center in $(n,e)$ coordinates is
$$
           (u-d f'/\sqrt{1+f'^2},\ d+f+d/\sqrt{1+f'^2}).
$$
Against its own arm the graph Taylor inequality gives (6), since $.283<1/d$. The center has first coordinate nonnegative and second coordinate at least $2d$. For these two assertions use $|f'|\le .283u$, $f'^2\le 2(.283)f$ (Taylor toward a descending step on the nonnegative zero extension), and $1-1/\sqrt{1+v^2}\le v^2/2$. All bend points have first coordinate nonpositive and second coordinate at most $2d$ by (2), so the center is at least as far from them as $2d e$ is. Its world height is positive, hence comparison against the lower arm follows by reflection. At the endpoint $A n+d e$ one can add a nonnegative $n$ component to either transverse normal with the transverse coefficient reduced to keep unit length. The vector $n$ supports the whole set there and the same argument as for the peak proves (6). At zero-width regular pieces the possible unit normals are the two choices already tested, also at the tangential splits. At interior points of positive-area pieces no nonzero proximal normal exists. This proves (6).

## 3. The full body and its two independent lengths

Use the boundary of
$$
              (K\times[-Z,Z])+\overline B_b^3
$$
as a reference. The product has reach at least $d$ by separate projection. The reference tube is at least $\min(b,d-b)=b$ by the normal rays, and its boundary is $C^{1,1}$. It is a sphere. For example $K$ retracts to the inner path by shrinking the straight widths and radial excesses. Its product is contractible and the positive parallel body retracts to the product. The boundary of the compact three-manifold is a homology sphere by duality and the relative homology sequence, so is a sphere. The sets vary continuously in Hausdorff distance, including at $\beta=0$. The tube gives $C^1$ continuity in local graph charts. This also follows directly from the continuous unique projections for distances in a compact interval about $b$.

For $0<l<d$ the planar offset $\Omega_l=K+\overline B_l^2$ is a Jordan disk. The test disks in Section 2 verify all normal arcs used in forming the boundary, since a point at signed offset $l$ on any of those rays has the given foot as unique nearest point. In particular there is no unidentified crossing at a peak. On the upper half the inner length from the middle to the terminal turn is
$$
                       (d-l)\delta+A .
$$
The outer length is
$$
                       (d+l)\delta+A+E+J(w).
$$
Indeed each reverse arc contributes $(d-l)(\beta-\xi)$, the convex tip contributes $2l\beta$ and the regular parts of the original arc have radius $d+l$. On the straight graph the normal has equal endpoint directions and the offset adds zero net length by integration of the signed turning angle. The two sides are connected by the half circle of radius $l$ at the end. At $l=b$ **both** displayed lengths are constant by (4) and $A=A_0+r q$. Also
$$
       |\partial\Omega_l|=P+2\pi l,\qquad
       P=2[2d\delta+2A+E+J(w)] ,
$$
with constant $P$. Since $|K|=2I+Bw$ is fixed too, integration of the distance layers gives
$$
                           |\Omega_l|=|K|+Pl+\pi l^2 .
$$
The volumes of all spatial positive parallel solids with radii in a neighborhood of $b$ are constant. At radius $l$ integrate the last area at radius $l$ over the middle height $2Z$, and at radius $\sqrt{l^2-v^2}$ over each end interval $0\le v\le l$. This proves constancy of the volume, area and total mean curvature of the reference bodies.

The vertical wall over $\partial\Omega_b$ is a full unrolled cylinder. Along it the arclength coordinates of **both** contacts with each terminal turn stay fixed when measured from the corresponding middle stations. On each arm the last $.80$ of the underlying straight line has no positive width in $K$, by $A_0-B=.92$. The whole spatial cap over that part, through its two rounded shoulders and including the terminal face, is a rigidly moved piece. Its shape is the layer of a straight vertical rectangle up to its terminal edge. The normal rays show this without needing any assumption on the moving part of the arm. In the middle, through $|t|<.021$, the underlying set is just the circular arc on the bend. The two complete shoulder profiles there and the vertical walls are rigidly fixed in space. These three parts connect the two long wall arcs on each of the two faces.


## 4. Smooth material and the four disks

We give details of exact registration, since a prescribed arclength clock on a wall need not agree with the movements of the terminal caps.

Smooth the full reference by convolving its signed distance with a small radial smooth kernel, and taking the zero level. Do this symmetrically under reflection of the second coordinate and of the vertical coordinate. Arbitrarily close first jet approximation and a uniform tube strictly above one are available. Indeed on a tube of width $\eta$ the gradient of the signed distance is Lipschitz locally with bound $1/(b-\eta)$, as follows from the radius $b$ tangent balls or differentiation along normals. The convolved function is regular near its zero level, with gradient norm uniformly close to one. This gives a strict focal margin there. On small tangent graph charts the margin gives strict ordinary normal ball inequalities by Taylor, and for pairs separated by a fixed distance use the full reference tube. Compactness over the parameter interval makes these estimates uniform.

The smoothing is exactly cylindrical for $|z|<.93$ at sufficiently small scale, by translation invariance in the middle of the slab. Denote the resulting smooth horizontal boundary by $C_\beta$. It approaches $\partial\Omega_b$ uniformly with its tangent. At the last $.75$ of each straight arm, including the complete terminal turn and upper and lower caps, smoothing preserves congruence across all poses. In $|t|<.020$ in the middle, again including the upper and lower shoulders, it preserves exact stationarity. Here these assertions refer to neighborhoods of the indicated original pieces. Their common shape on larger neighborhoods gives this by locality of the convolution and uniform normal projection. The same argument gives the full rotational symmetry of the central pieces on any closed subinterval of the available angular range, in meridian charts.

Take one point on each half of the rigid terminal wall, for instance on the two generators of the straight section at distance $.60$ before the terminal-center station. Cut the length measurements there. The two lengths of $C_\beta$ from the two middle stations to the two cut points are uniformly close to constants by Section 3. Correct each to a constant by a small horizontal deformation supported in $.013<t<.017$ on its own wall, and reflected on the lower planar arm. In this interval the original two walls are circular arcs of radii $r,d+b$. A fixed smooth compact normal speed with nonzero integral has nonzero length derivative on each, uniformly for small smoothing scales. The arcs themselves and the corrections in each such window are separated from the smaller stationary portion $|t|<.010$. Extend the displacements in space identically in $z$ for $|z|\le .91$ and by a smooth cutoff just beyond that, including reflection in $z$. The length adjustments exist by the inverse function theorem, are uniformly small in $C^2$ and continuous in the pose. The remaining part between the cuts is already rigid.

Unroll the corrected cylinder $|z|\le .90$ by its arclength from the inner middle station and by $z$. This gives the exact flat metric on a common annulus. Both middle stations are now fixed material stations, and the wall movements are the prescribed rigid motions on all overlaps with the terminal caps. Indeed the cut stations have fixed arclengths, and lengths within each rigid piece are fixed. The same argument applies on the smaller stationary middle portion. Keep as assigned material the cylinder $|z|\le .20$, the last $.50$ of each straight rod with both whole terminal caps, and the full central cross band $|t|\le .008$. All these cuts may be made within the larger common neighborhoods. Smooth the boundary corners within the spare collars, keeping the indicated pieces. This gives one connected region whose two faces each have a transverse dividing band, hence four complementary disks. The two reflections permute the disks transitively and the assignment is equivariant.

The three integral identities can be made exact on this same smooth family. The uniform tube and first jet approximation give convergence of parallel volumes at fixed nearby radii and hence of volume, area and total mean curvature. Choose three free test patches on the upper face of the upper arm as follows.

1. On the planar top over the straight bulge take $u=B/2$, $y=.012$ in (1). These points have a common open plane neighborhood since $w\ge .025$.
2. On the inward shoulder of the straight arm take the same $u$ and a normal at $45^\circ$ to the vertical. This is an open cylinder of radius $b$.
3. On the inward shoulder in the angular window $.013<t<.017$ take a point strictly above $Z$, also with normal at $45^\circ$ to the vertical. This has nonzero Gaussian curvature, with principal curvatures $1/b$ and $-\cos(\pi/4)/(d-b\cos(\pi/4))$ in the outward normal differential.

Choose compactly supported smooth normal variations on the three patches, copied by the reflections. Their first variation columns for the three integrals are integrals of $(1,\operatorname{tr}dN,\det dN)^t$ against speed times area, by differentiation of the nearby parallel volumes. These columns are independent on sufficiently small patches, since the first two have zero determinant entry and distinct trace and the third has nonzero determinant entry. On these smooth reference neighborhoods the smoothing and subsequent small corrections converge also in $C^2$, uniformly over the clock. Thus a small symmetric correction achieves constant integrals while preserving the strict tube. All corrections here are away from the assigned material, and can also be kept away from the cylinder $|z|\le .90$.

Finally use the relative area registration as in [the two-return carrier, Section 4](R940-the-two-return-annulus-has-a-closed-sphere-carrier-with-a-thick-initial-window.md). First identify the closed surfaces in small time steps by transverse projection, correcting on the assigned pieces to the prescribed maps using spare collars. This can be done equivariantly, using invariant tubular charts and cutoffs and correcting the small displacements by the exponential map for an invariant base metric. The area forms agree in an open neighborhood of the assigned region and have the same integrals on each free disk by reflection symmetry and the total area identity. Relative area correction on one disk with its three reflected copies gives the asserted full material area identity, preserving the common metric and yielding continuous spatial $C^2$ regularity.

## 5. Whole initial diameter and the two changes

At the initial pose the bend has no peaks. Two points of $K$ on opposite arms have distance at most $\operatorname{hypot}(A_0,2(d+w_i))$. A pair on the bend and an arm has distance at most
$$
          d+\max\{\operatorname{hypot}(A_0,d),\operatorname{hypot}(B,d+w_i)\}.
$$
The same-arm and same-bend bounds are smaller. Thus $\operatorname{diam}K<7.6241$ there and the closed reference has initial diameter at most $2b+\operatorname{hypot}(7.6241,2Z)<9.868$.

Use the marks on the two terminal ends at the upper position $(A+b)n+d e$ and its planar reflection, both at $z=0$. Half their distance is
$$
                        d\cos q+(A_0+r q+b)\sin q .
$$
It starts at $d$ and ends above $5.182$ by (5). For sufficiently small smoothings the two marks in the rigid patches still give increase greater than $3.15$ in half-distance. This bounds the marked discrepancy under all ambient rigid motions. The last distance exceeds $10.36$ and the first closed diameter is below $9.87$, so half their excess gives the stated unmarked bound. The tenth-diameter tube follows from the same strict estimates.

## 6. Why the retained height is cut down

The cylindrical metric itself registers almost to the full slab height. There is a quantitative reason to leave the outer parts free. In fact retaining the same clocks out to $|z|=.90$ and the present initial metric would exclude **every** last disk filling with the required tube and common spectral error at most $.12$. We also give a family of chord and tangent comparisons explaining the smaller height chosen above.

Work first in the limit before arbitrarily small smoothings. In the initial bend, take matching stations at angle $t$ on the inner and outer walls. Their initial arclengths from the respective middle stations are $rt$ and $(d+b)t$. For $z>0$ the upper path in that radial section has length
$$
                       L(z)=2(Z-z)+\pi b .
$$
Its boundary tangents point vertically up and down in traversal order.

At the last pose take $t=\alpha+E(1.27)/(2(d+b))$. This is between $.70329$ and $.70331$. The outer label then goes exactly to the middle of the peak's rounded tip by the excess calculation in Section 3. Its radius there is
$$
       P=d(2\cos\xi-\cos\beta)+b\in(3.9633,3.9635)
$$
at angle $\alpha$, with outward normal $\nu(\alpha)$. The inner label stays at $r\nu(t)$ with normal $-\nu(t)$. The horizontal chord has length $c>2.966$. Its acute angles with the two normal lines are below $.063$ and $.247$, respectively, since the smaller angle is
$$
                  \arctan\frac{r\sin(t-\alpha)}{P-r\cos(t-\alpha)}
$$
and the other exceeds it by $t-\alpha$.

On any closed surface of reach at least $R_0=.985$, the tangent of a path at arclength $s$ projects on the unit chord by at most $\sin(\gamma+s/R_0)$ for $0\le s\le R_0(\pi/2-\gamma)$ if the initial normal line makes angle $\gamma$ with the chord. Indeed the normal line can turn at speed at most $1/R_0$ and the tangent is perpendicular to it. Here the two end intervals are disjoint even for a path of length $c$, since the sum of the angles exceeds $.308$ and $c>R_0(\pi-.308)$. Consequently every such path has length at least
$$
      c+R_0\sum_{\rm ends}(\pi/2-\gamma-\cos\gamma)>3.80 .
$$
The reference initial diameter is greater than $9.86$. One pair attaining the bound of Section 5 uses the upper endpoint of the straight rod at height $Z$ and the opposite point of the bend at height $-Z$, extended by the two radius $b$ balls. After small smoothings the tenth-diameter requirement still implies $R_0$. Since $L(.90)<3.258$ and $\sqrt{1.12/.88}\,3.258<3.68$, the transported original path cannot exist at the larger retained height. All estimates persist by first jet convergence and convergence of the arclength clocks. The test uses only endpoint positions and normal lines at the last pose.

For the reduced height there is a simultaneous comparison for **all** $0\le t\le\pi/2$ and all poses, with the same initial radial-section pairs. The current inner foot has radius between $r$ and $r\sqrt{1+q^2}<1.157$. Its polar angle in the $\nu$ convention is either $t$ or $\delta+\arctan(t-\delta)$, so it differs from $t$ by less than $.05$, in the decreasing direction. If the current outer foot is still on the bend, its radius lies between $d+b$ and $3.964$. For the lower bound use $|2d\nu(j)-r\nu(k)|\ge2d-r$ on the reverse arcs and the fact that on the rounded tip the smallest radius is at one of its ends. For the upper bound the radial maximum is at the peak plus the offset, using (2). Its angle lies in
$$
                     [t-E/(d+b),t] .
$$
Indeed the absolute derivative of polar angle with respect to arclength is at most $1/(d+b)$. Apply this from each end of the bend, whose outer length is $(d+b)\delta+E$. There is no angular wrap since each of the indicated arcs is in the upper half plane with polar angle increasing. On the reverse arcs the angular derivative has this sign by $2d\cos(\beta-\xi)>r$, and on the tip by $\beta<\pi/2$. As $E/(d+b)<.367$, the squared chord is at most
$$
               (3.964-r)^2+2(3.964)(1.157)(1-\cos(.367))<3.05^2 .
$$
If the outer foot has passed the bend, its arclength on the straight-side offset is $(d+b)(t-\delta)-E\le r(t-\delta)\le r q$ since $E\ge2b q$. Both feet are then within $r q$ of the respective tangent joins, which are $2b$ apart. Their chord is below $3.10$.

For any unit vector making angle $\gamma$ with the upward tangent, the sum of the chord projection and the two unit-radius tangent-turn costs $f(v)=v-\sin v$ is therefore bounded by
$$
        3.10\sin\gamma+f(\gamma)+f(\pi-\gamma)
                      \le \pi+1.10<4.25 .
$$
This is less than $L(.20)>4.65$, leaving strict slack under small smoothings. The same comparison holds for the reflected paths. It tests only this family of initial paths, without asserting that the remaining disks admit a common metric.
