# Turning a flat disk through a deep bend forces the two displacements even after changing the return

**Proved.** A Euclidean material disk of radius $3.64$ admits a bending with rotational relabeling which has both of the following properties.

* There is a closed smooth sphere movie carrying the entire disk isometrically for every time, with $D_0<9.95$, reach $>1$ throughout, and simultaneous marked and unmarked discrepancies $>3.04$ and $>0$.
* In **any** closed isometric extension of this disk movie with $D_0\le10$ and reach at least one throughout, some times arbitrarily close to the final time satisfy $\delta_{\rm mat}>3.03,\ \delta_{\rm E}>0$. There is no assumption on the registration, topology or shape of the return except for a continuous family of closed isometric embeddings with these bounds.

The extension test uses geodesics continuing **outside** the specified disk. The ordinary opposed diameter comparison at the rim alone would give only about $2.62$. The actual closed carrier constructed here leaves one exterior disk without a common first form. Its diameter, tube and movement are genuine, with no one-ppm claim on that exterior.

## The moving disk

Use the constants
$$
      A=3.67,\qquad a=3.64,\qquad r=1.006,\qquad
                   u=1.018+.001t,\qquad B=r+u.
$$
In an $xz$ plane take a unit-speed curve $\gamma$ with $\gamma(0)=0$, initial tangent along positive $x$, and tangent angle $\omega(s)$ measured towards positive $z$. Begin with a semicircle of radius $B$ with straight upward legs at both ends, parametrized from the bottom with signed arclength $s$. Smooth its turning rate $B^{-1}{\bf1}_{[-\pi B/2,\pi B/2]}$ by convolution with an even smooth nonnegative bump of mass one, decreasing on its positive half and supported on $[-\eta,\eta]$. Fix $\omega(0)=0$ and integrate. The rate is even, nonincreasing for $s>0$ and between zero and $1/B$. Both legs are straight outside the transition, and the angle change is exactly $\pi$. Write $n=(-\sin\omega,\cos\omega)$ in this plane. Define
$$
                 x(s)=s-r\omega(s),\qquad
                 C_u(x(s))=\gamma(s)+r n(s).
$$
The inverse is smooth since $x'\ge u/B>0$. Thus $C_u$ has unit speed. It has curvature exactly $1/u$ in a central interval and is straight on both legs. Embed material points $(p,q)$ of the closed disk of radius $a$ by
$$
       (x,y)=\operatorname{Rot}(\pi t/2)(p,q),\qquad
                           (C_u(x),y)                                    \tag{1}
$$
where $y$ occupies the direction perpendicular to the $xz$ plane. The induced metric is exactly $dp^2+dq^2$. We take a sufficiently small fixed positive $\eta$ throughout. All the strict estimates below obtained at $\eta=0$ persist by uniform convergence of the angles, curves and inverse coordinates on compact sets, uniformly in the indicated $u$ range.

## The displacement in any exact extension

At time zero, take the two material radial segments from the center along the positive and negative $p$ axis. At their ends the positions have equal height, with half-separation below $1.020$ because the unsmoothed value is $u=1.018$. The outward tangents at both ends point straight up. At time one these labels are the ends of a straight segment of half-length $a$ in direction $y$, with opposed outward tangents.

Continue each radius by a **material** unit-speed geodesic for length $\ell=\pi/4$ beyond the rim. This is possible on a closed surface. Even for a $C^1$ metric coming from a $C^2$ initial embedding one may continue by local existence for the continuous geodesic equations and compactness of the unit tangent bundle; uniqueness is unnecessary. Use the same two continued curves in every pose. On an isometric image their accelerations are normal, of magnitude at most one by the reach bound. Indeed a tangent normal ball of radius approaching one bounds the second-order normal displacement and hence every normal curvature.

At elapsed length $s\le\ell$ the two initial-pose tangents differ in angle by at most $2s$, so half their vector difference has norm at most $\sin s$. Integrating bounds the initial half-chord between the new labels by $1.020+1-\cos\ell$. At the final pose each tangential projection on its own outward $y$ direction is at least $\cos s$. Thus the final half-chord is at least $a+\sin\ell$. The difference is greater than
$$
                     3.64-1.020+\sqrt2-1>3.034 .
$$
Any rigid alignment, including a reflection, must move at least one label by at least the half-chord change. Continuity preserves the strict $3.03$ bound in a terminal interval.

Moreover the full images cannot all be congruent to the initial image in any open time interval. Otherwise the initial image would have uncountably many nonempty disjoint open subsets: each time contributes a circular cylindrical patch of different absolute nonzero principal curvature $1/u$, transported by a congruence. Overlapping open patches would have equal principal curvature magnitudes. A compact surface is second countable. The rigidly aligned Hausdorff infimum for any noncongruent pair is positive by compactness after bounding translations. This proves the simultaneous assertion.

## A center sheet with a proved normal radius including its edge

To show the geometric requirements are compatible on a real closed carrier take the compact center sheet
$$
          S=\{(\gamma(s),y):\ (s,y)\in V\},\qquad
                      V=\{x(s)^2+y^2\le A^2\}.
$$
The parameter domain is convex with smooth boundary: $x(s)$ is odd, increasing and convex on the positive half-line. We prove $\operatorname{reach}(S)\ge B$, including all boundary normal directions.

For a chord of the planar curve let $d$ be its length, $D$ the arclength separation and $\Delta\le\pi$ the intervening turn. Project the chord along the bisector of the two tangent angles in increasing arclength. Since the turn rate is at most $1/B$, the projection is at least
$$
              2B\sin(\Delta/2)+(D-B\Delta)\cos(\Delta/2).
$$
Indeed integrate the cosine of the centered tangent angle with measure $B\,d\omega$ and use the minimum cosine on the remaining nonnegative measure $ds-B\,d\omega$. The displayed bound is decreasing in $\Delta\le\min(D/B,\pi)$ by differentiation. In particular $d\ge2B$ for $D\ge\pi B$, and $d\ge2B\sin(D/(2B))$ otherwise.

Write the signed projections of the chord from the starting point as $\xi$ along the tangent there and $\zeta$ along its normal. We have
$$
               |\zeta|\le d^2/(2B).
$$
In fact for a chord taken in increasing arclength, in the starting tangent coordinates the chord vector equals
$$
        B(\sin\Delta,1-\cos\Delta)+
                     \int (\cos v,\sin v)(ds-B\,d\omega),
$$
where $v$ is the angle relative to the starting tangent. Its normal component is nonnegative. Subtract $(0,B)$ from this vector and square. The cross term is nonnegative since $\sin(\Delta-v)\ge0$. This proves the inequality and reversing the curve with a reflected frame proves it at the other end.

For a sheet chord with full length less than $2B$ we have $D<\pi B$. For $D>0$ write $\xi=\lambda\,\Delta s$ with signed parameter difference $\Delta s$. Integrating the turn bound from the starting tangent gives
$$
        1\ge\lambda\ge \sin(D/B)/(D/B)>0,\qquad 1-\lambda\le d/B .
$$
For the last inequality use $1-\sin w/w\le w^2/6\le 2\sin(w/2)$ for $w\le\pi/3$, and $d\ge B$ for larger $w=D/B$. Set $\lambda=1$ at $D=0$.

At a boundary point let $(b_1,b_2)$ be the planar unit outward normal of $V$. Its pairing with $(\Delta s,\Delta y)$ is nonpositive by convexity. Hence
$$
       (b_1\xi+b_2\Delta y)_+\le (1-\lambda)|\Delta y|
                                \le d|\Delta y|/B .
$$
Any unit direction from a nearest point to a point off $S$ is a linear combination of the sheet normal and the lifted outward conormal with nonnegative conormal coefficient, or just a signed sheet normal at interior points. These statements follow by differentiating distance along all admissible directions. The projection of the chord on any such direction is at most
$$
        \sqrt{d^4/(4B^2)+d^2(\Delta y)^2/B^2}
                       \le \frac{d^2+(\Delta y)^2}{2B}.
$$
For longer chords the same last bound holds by length alone. Expanding squared distances proves uniqueness of nearest points at distances below $B$. It also proves that all the stated outward rays retain their feet through any smaller radius.

## Diameter on the undeformed carrier

Use the boundary $\Sigma=\{d_S=r\}$ of the tube about $S$, where $d_S$ is the ordinary distance. It consists of the two normal copies of the sheet and the outward semicircle over every boundary point. It is a sphere by that description and the uniqueness just proved. Its diameter is at most $\operatorname{diam}S+2r$. Here is a directed estimate at time zero before the small turn smoothing.

For fixed planar parameters the largest separation in $y$ uses opposite boundary points of their allowed intervals. By symmetry in $x$ choose the planar parameters on opposite sides of zero. It suffices to compare the points with nonnegative coordinate magnitudes given by
$$
 \begin{aligned}
    x&=A\sin b,\qquad y=A\cos b,\qquad
                 w=\min(x/u,\pi/2),\quad 0\le b\le\pi/2,\\
    X&=B\sin w,\qquad Z=B(1-\cos w)+x-u w .
 \end{aligned}
$$
For two rows the squared distance is $(X_1+X_2)^2+(y_1+y_2)^2+(Z_1-Z_2)^2$.

Run [the integer grid script](../scripts/r940_turn_a_flat_disk_across_a_complete_thick_hairpin.js) with Node, without arguments. It covers $b=i/512$, $0\le i\le804$, and gives the largest approximate squared distance in units of $10^{-40}$ as 621601072911070738649521131977243190148660 at indices $(179,179)$. Here are error details. The script uses integer arithmetic at scale $10^{20}$ with truncation towards zero and $\pi/2$ truncated at that scale (also obtained from Machin's formula by 20 terms at $1/5$ and 6 at $1/239$). Each sine or cosine recurrence through powers 31 or 30 costs at most one unit of truncation per step, with propagation factor at most $1.28$ on the first step and below one thereafter. The total summation error is below 500 units for either function. The tail is bounded by $1.6^{32}/32!<10^{-26}$. These estimates, the unit Lipschitz bounds and the displayed formulas put the coordinate errors below $10^{-13}$ and the distance error below $10^{-7}$. The grid values are below $7.885$. Each parameter is within $1/1024$ of a grid point including at the last endpoint. The curve of points has speed at most $A B/u<7.34$ by the two arclength coordinates. Adding $2(7.34)/1024<.0144$ and $2r$ gives an initial diameter below $9.920$. We may therefore take the smooth turn with enough slack for the stated $9.95$ bound.

## Smoothing the tube without changing the disk

We give details to ensure a full reach estimate survives. The distance $d_S$ is $C^{1,1}$ near $\Sigma$. Indeed if $p_i$ are two feet at distances at most $b<B$, the proved chord inequality gives
$$
 (z_1-z_2)\cdot(p_1-p_2)\ge(1-b/B)|p_1-p_2|^2
$$
for the ambient points $z_i$. Thus the feet are Lipschitz there, and differentiation of distance off the sheet gives $\nabla d_S=(z-p)/d_S$ by the two comparisons to the minimizing feet. The gradient is unit length. Along each ray the distance takes all values between zero and $B$ with the same foot and the same gradient. By the triangle inequality $\Sigma$ has two supporting tangent balls of any radii below $\min(r,B-r)$ on the respective sides, using the sheet foot and continuation on this ray. Equivalently its full normal product of any smaller width is injective.

On $|d_S-r|<.001$ the Hessian of distance has operator norm at most $1/1.005$ almost everywhere. In fact compare $d_S$ from above to distance to its foot and from below to $b-|z-z_b|$ for the farther point $z_b$ on its ray at distance $b<B$ from $S$. Both touch with the same first derivative. Their second directional bounds are $1/d_S$ and $-1/(b-d_S)$, so take $b\uparrow B$. This also gives the distributional bounds by the Lipschitz gradient, or by integrating the corresponding second differences on smaller neighborhoods.

Smooth distance by convolution with a positive compactly supported smooth unit kernel of sufficiently small radius. Keep the original distance on a smaller neighborhood of the inner sheet copy containing $x^2+y^2\le a^2$, by using a smooth cutoff with its entire transition inside the smooth part of distance. There is room since $A>a$ and the smooth normal chart away from the edge is regular up to these distances. On the transition the convolution converges in $C^2$. Thus in a smaller fixed collar the resulting function has gradient uniformly close to the unit gradient and Hessian norm at most $1/1.004$ for small enough smoothing. Its $r$ level there is a smooth sphere converging in $C^1$ to $\Sigma$: every normal fiber crosses the level once by the gradient bound and the sign at the two ends, and local graphs converge by the implicit equations. For sufficiently short chords of the new surface, Taylor expansion of the defining function along the ambient chord gives
$$
             |n_{\rm new}\cdot(z'-z)|
                         \le |z'-z|^2/(2\cdot1.002)
$$
since its gradient norm can be kept above $.999$. For chords of length at least the fixed short cutoff the same bound holds by compactness and the strict original supporting-ball estimates with radii arbitrarily close to $1.006$. This proves reach at least $1.002$ by the two-foot test. The original inequalities and the choices are uniform for the compact range of $u$. Distance and its spatial gradient are jointly continuous in $u$ on this collar by uniqueness of the feet. Convolution therefore gives continuity into every fixed spatial smooth norm there, using the original smooth normal charts where the cutoff acts. Equivalently the cutoff can be chosen in a moving smooth normal chart on the inner portion, identically one for a slightly larger disk. The additional diameter error may be made arbitrarily small.

## Actual exterior marks on the carrier

Before distance smoothing, take the two points on the edge semicircles over $x=\pm A,\ y=0$ at angle $\pi/4$ from the inward sheet normal towards the outward conormal. Their initial half-separation tends as $\eta\downarrow0$ to $u(0)+r(1-\cos(\pi/4))$. In the final shape use the two corresponding semicircles over $x=0,\ y=\pm A$ and the same angle. Their half-separation is $A+r\sin(\pi/4)$. The gain tends to
$$
                    A-u(0)+r(\sqrt2-1)>3.068 .
$$
Use the nearby points of the smoothed levels. They lie off the prescribed disk, and the gain can be kept above $3.05$.

For precision about labels, first register the family on one smooth sphere retaining the disk parametrization without its rotation. Over short time intervals use a smooth transverse field on the starting sphere and its transverse graph to the new level. Inside the unchanged larger disk use its given parametrizations instead, interpolating the two close registrations in local coordinates in a strictly interior collar of the larger disk. Small $C^1$ changes preserve diffeomorphisms. A finite subdivision gives continuous registrations smooth in space. The transverse graphs may be obtained in a fixed smooth tubular neighborhood at each starting time. On the material sphere now impose the rotation in (1), extending by a radial cutoff of its angular speed on a slightly larger disk. Finally move the two exterior labels to the desired endpoints by an isotopy supported off the closed prescribed disk. For example move each along a smooth path avoiding the other in the open complement, using an intermediate vacant point if necessary, and integrate smooth bump fields along those paths. Neither the images nor the disk metric change. The terminal half-chord test and continuity give the bound $3.04$ on a terminal interval, where some times have positive unmarked distance by the cylindrical-patch argument.

This supplies an open-disk input for a return search with slack even in the two geometric tests on the entire closed movie. The marked estimate in an unknown exact extension does not rely on the auxiliary exterior registration used for this carrier.
