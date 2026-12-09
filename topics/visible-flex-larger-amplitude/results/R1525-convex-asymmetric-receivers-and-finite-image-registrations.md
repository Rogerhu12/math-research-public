# R1525 — Convex asymmetric receivers and finite image registrations

**已证明。** The statements below construct actual fixed receiver pieces and prove a conditional whole-image criterion. They do not assert the existence of the missing radial-metric upper shoulder or a completed task solution.

Fix a waist radius $w>0$, a horizontal unit vector $e$, and $\eta=0.12$. The construction below gives a stationary lower cap bounded by a horizontal circle. It also gives an image-change criterion for attaching a genuinely rotating upper disk. The existence of a closed isometric upper shoulder and its full normal tube remain separate questions.

## The physical lower cap

For $0\leq\lambda\leq\pi/2$ set $s=\sin\lambda$, $t=\cos\lambda$,
$$
J=\int_0^{\pi/2}\sqrt{\sin u}\,du,\qquad b=\frac{w}{1+\eta J},
$$
and define the reference meridian by
$$
r=w-b\left(1-t+\eta\int_0^\lambda\sqrt{\sin u}\,du\right),\qquad
z=-b(s+2\eta\sqrt s).
$$
Writing $e_q=(\cos q,\sin q,0)$, its revolution is $X_0=re_q+ze_z$ with outer normal $n=t e_q-s e_z$. Its meridional and azimuthal curvature radii are
$$
P=b(1+\eta/\sqrt s),\qquad Q=\frac rt=b\left(1+\frac\eta t\int_\lambda^{\pi/2}\sqrt{\sin u}\,du\right).
$$
Both are at least $b(1+\eta)$ since $\sqrt{\sin u}\geq\sin u$. Their pole limits are $b(1+\eta)$. At the waist $P\to\infty$ and $Q\to w$.

Let $e_0=-e_z$, $v=n\cdot e$, and choose $0.21\leq\delta\leq0.35$. On the lower open unit hemisphere change its support from $h_0=X_0\cdot n$ to
$$h=h_0+\delta w v s^2.$$
The resulting actual position $X=h n+\nabla_{S^2}h$ is
$$X=X_0+\delta w\left[s^2 e+2s v(e_0-s n)\right].$$
The true pole moves horizontally by $\delta w$. At the waist the position remains $we_q$ and the normal remains horizontal. For regularity there use $u=\sqrt{\sin\lambda}$: $z=-b(u^2+2\eta u)$ has nonzero first derivative, $r=w+O(u^3)$, the horizontal perturbation is $O(u^4)$ and its vertical part is $O(u^2)$. In height-angle coordinates the horizontal position is consequently $we_q+O(z^3)$ with its two derivatives extending across $z=0$. This is a genuine $C^2$ weld to a rotational receiver having vertical tangent, zero meridional curvature and waist radius $w$. Near the pole $r=b[(1+\eta)t+O(t^3)]$ and $z=z_{\rm pole}+O(t^2)$ are analytic in regular projected normal coordinates, as is the displayed perturbation. The intrinsic metric of this stationary component is fixed for all times.

## Curvature, convexity and asymmetry

In the Gauss parametrization the radius matrix is $\nabla^2_{S^2}h+hI$. Choose the origin of $q$ along $e$. Relative to the unit meridian and latitude directions its perturbation is $\delta w A$, where
$$
A=2t\begin{pmatrix}
(1-4s^2)\cos q&-s\sin q\\
-s\sin q&-s^2\cos q
\end{pmatrix}.
$$
This follows from $\nabla^2v=-vI$ and $\nabla^2s=-sI$ on the unit sphere. To bound its operator norm put $x=s^2$ and let $y$ be the squared meridional component of a unit test vector. Maximization over $q$ gives the squared Rayleigh value divided by four as
$$
(1-x)\{[(1-3x)y-x]^2+4xy(1-y)\}.
$$
At $y=0$ this is at most one. At $y=1$ it equals $(1-x)(1-4x)^2$, also at most one, with equality at $x=0$ and $x=3/4$. An interior maximum in $y$ need only be considered when $x>1/9$ and the vertex lies in $[0,1]$. The latter gives $12x^2\leq9x-1$ and hence $x\leq3/4$. Its value $16x^3/(9x-1)$ is at most $4x/3\leq1$. Thus $\|A\|\leq2$. Both principal radii of the perturbed patch are at least
$$
w\left(\frac{1+\eta}{1+\eta J}-2\delta\right)>0 .
$$
The strict inequality holds throughout the stated range, already using $J\leq\pi/2$. Every interior point has $K>0$ and the limiting meridional curvature at the waist is zero.

To check global convexity close the lower cap by its waist disk. Extend $h$ to normals in the upper hemisphere by the support $w\sqrt{n_x^2+n_y^2}$ of that disk. The degree-one homogeneous extension to $\mathbb R^3$ is convex on each halfspace: on the lower half its Hessian is positive semidefinite by the radius matrix (the radial direction is null), while on the upper half it is a scaled horizontal norm. The one-sided gradients agree across the equatorial plane away from the origin, both giving the appropriate point on the waist circle. Thus directional derivatives along crossing lines glue monotonically. Lines through the origin follow by continuity. This gives the support of a compact convex body. The positive lower radius matrix supplies the embedded Gauss patch with its indicated outer normal. The flat waist disk here closes only the auxiliary convex lower body.

The Hausdorff distance of this auxiliary closed convex body from its rotation by $\alpha$ about its specified vertical axis is exactly
$$
\frac{4\delta w}{3\sqrt3}\,|\sin(\alpha/2)| .
$$
Indeed for convex compact sets this distance equals the uniform difference of their support functions. The top supports coincide and $\max_{0\le s\le1}s^2\sqrt{1-s^2}=2/(3\sqrt3)$. In particular the anisotropy occurs on the full lower cap at fixed positive scale.

The horizontal first volume moment has strictly positive $e$ component. For the vertical reflection $Q$ across the plane perpendicular to $e$, $h(n)\geq h(Qn)$ whenever $n\cdot e\geq0$, with strict inequality on an open set in the lower hemisphere. For a point $x$ of the convex body with $x\cdot e<0$, its reflection $Qx$ satisfies every support inequality: in directions $n\cdot e\leq0$ its projection decreases, and otherwise $(Qx)\cdot n=x\cdot(Qn)\leq h(Qn)\leq h(n)$. Strict inequality in the support on an open set gives positive volume on the positive side whose reflection is absent.

## A finite set of possible rigid registrations

Let $M(h)$ be a Hausdorff-continuous family of compact embedded $C^2$ surfaces for $h$ in a connected interval. Suppose the same physical open patch $B$ of positive area is an entire connected component of $\{K>0\}$ on every member, and its setwise Euclidean stabilizer is finite. If $T M(0)=M(h)$ for a Euclidean isometry $T$, then $T^{-1}B$ is a positive-curvature component on $M(0)$ with the same area as $B$. There are at most $\lfloor\operatorname{area}(M(0))/\operatorname{area}(B)\rfloor$ such components. For each, all isometries carrying it to $B$ form a coset of the finite stabilizer, if any exist. Thus only finitely many rigid motions can realize any of these congruences, including improper motions. The rigid-copy orbit of any nonempty compact set is closed in the Hausdorff metric, since a convergent sequence of rigid copies has bounded translations and its orthogonal parts have a convergent subsequence.

Take $B$ to be the whole open lower cap above. Its interior is connected with $K>0$, its only boundary on the closed surface is the whole waist circle with $K=0$, and it is therefore a full positive-curvature component in every embedded $C^2$ completion. Any ambient stabilizer preserves that boundary circle and the downward side of its plane. It preserves the auxiliary convex closure and hence its support, which forces its horizontal orthogonal transformation to fix $e$. There are at most two choices, the identity and the vertical mirror containing $e$.

Attach any embedded $C^2$ upper disk $A$ to the fixed receiver with the appropriate horizontal circular collar and all matching two-jets. Assume $M(h)$ consists of the fixed piece and the upper piece $R_{-h}A$ rotating about the vertical axis, and the resulting surfaces are embedded throughout. The interiors of the two pieces are disjoint. If two images are the same set, deleting the same closed fixed piece and passing to the closure of its complement gives equality of the two rotated upper disks. The axial stabilizer of the compact disk $A$ is a closed subgroup of $S^1$. For the noncoaxial hard R1421 cap it is proper: the true cap pole at nonzero horizontal offset is locally isolated in its Gaussian curvature level, since on that open cap $K(r)=1/[\sigma^2(1-r^2)^4]$. A full axial rotation symmetry would create a nonconstant local arc of that level through the pole. Other occurrences of that curvature elsewhere on the shoulder do not affect local isolation. A proper closed subgroup of $S^1$ is finite. Each candidate registered initial image therefore occurs at only finitely many phases per turn. At every other phase the infimal Euclidean Hausdorff displacement from the initial image is strictly positive. This image conclusion uses the actual embedded pieces and places no prior condition on the unknown upper first moment or on its material metric.

For a separate quantitative diagnostic, close the moving and fixed pieces with oppositely oriented artificial circular disks. Their volume, first-moment and uncentered second-moment fluxes add by cancellation of those disks, including when the associated signed regions overlap. Rotation about the axis preserves each volume and uncentered polar moment. If both horizontal signed first moments are nonzero then $T-|P(h)|^2/V$ varies, where $P(h)=P_{\rm fixed}+R_{-h}P_{\rm upper}$. This gives another rigid invariant once the upper contribution has been computed for a particular completed surface.

## Shallow receiver with a wide, displaced flat bottom

A second physical receiver separates the waist radius from the depth. Fix $d>0$, $\eta>0$, a signed nonzero length $\Delta$, and the same horizontal unit vector $e$. Set
$$
 P(\lambda)=d\left(1+{\eta\over\sqrt{\sin(2\lambda)}}\right),\qquad
 r(\lambda)=w-\int_0^\lambda P(\ell)\sin\ell\,d\ell,\qquad
 z(\lambda)=-\int_0^\lambda P(\ell)\cos\ell\,d\ell.
$$
The ordinary-cuff source uses $\eta=0.10$. Symmetry about $\pi/4$ equates the two full integrals, and
$\int_0^{\pi/2}\sin\ell/\sqrt{\sin(2\ell)}\,d\ell
=B(3/4,1/4)/(2\sqrt2)=\pi/2$.
Thus $H=d(1+\eta\pi/2)$ is both the depth and the radial loss. Assume
$$
 r_b=w-H>0,\qquad d(1+\eta)-2|\Delta|>0.
$$
The open band has normal $n=t e_q-s e_z$ and azimuthal radius
$$
 Q={r\over t}={r_b+\int_\lambda^{\pi/2}P(\ell)\sin\ell\,d\ell\over t}
 \ \ge\ {r_b\over t}+d(1+\eta).
$$
Use the support perturbation $\Delta(n\cdot e)s^2$ of the first construction, with $\Delta$ in units of length. Its actual position increment is
$$
 \Delta X=\Delta\{s^2e+2s(n\cdot e)(-e_z-sn)\}.
$$
The same tensor estimate $\|A\|\le2$ gives
$\operatorname{diag}(P,Q)+\Delta A\succeq[d(1+\eta)-2|\Delta|]I$ throughout the open band. In particular $K>0$ there. The reference support is that of the band closed by its two horizontal disks, with the upper half of the normal sphere supplied by the waist disk. The perturbed support and its first spherical derivatives agree with the original on the equator. At the southern normal its homogeneous extension has a subgradient disk of radius $r_b$ translated horizontally by $\Delta e$. One may verify convexity along great circles as in the first construction. The smooth lower open band has positive radius matrix, the upper support is convex, and the slope jump at the southern normal is $2r_b>0$ in each unit great-circle direction. These statements give a genuine convex closure and the complete lower face is the disk
$\{(x,-H): |x-\Delta e|\le r_b\}$, in horizontal coordinates $x$.

Both boundary jets can be checked in coordinates regular on the physical surface. With $u=\sqrt\lambda$ at the waist, the height has a nonzero negative linear term in $u$, the radial deficit is $O(u^3)$, and the horizontal support perturbation is $O(u^4)$. The vertical perturbation starts in degree two. The coefficients are smooth in $q,u$ up to the boundary by the displayed integrals. In the height coordinate the radial graph has zero first and second height derivatives at the waist. It joins a collar having the same vertical tangent and zero meridional curvature there. With $u=\sqrt{\pi/2-\lambda}$ at the bottom, the horizontal position is $r_b e_q+\Delta e+c u e_q+O(u^2)$ with $c>0$, and the height is $-H+O(u^3)$. The same regular expansions give a horizontal graph with zero gradient and Hessian at the whole displaced rim. It joins the bottom disk in $C^2$. Both boundary circles have $K=0$.

The open positively curved band is consequently a full component of $\{K>0\}$ in any embedded $C^2$ completion with these fixed joins. Its boundary circles have distinct radii $w$ and $r_b$ and lie in distinct horizontal planes. An ambient symmetry must fix each circle and its center. It fixes the vertical direction and fixes the nonzero horizontal displacement $\Delta e$ between their centers. Thus its full Euclidean stabilizer has at most two elements. This annular component can serve as $B$ in the finite-component argument above.

A genuinely tilted open planar patch in the upper disk also suffices for the upper axial stabilizer to be finite. If the entire axial circle group preserved the upper disk, choose an interior point of the patch and rotate it through sufficiently small angles. The rotated points remain inside the patch's planar neighborhood on the embedded disk. Their tangent planes are therefore the same plane, yet also the rotations of the initial tangent plane. A plane invariant under every sufficiently small axial rotation must have vertical normal. This contradicts the nonvertical normal of the patch. The compact upper disk has a closed axial stabilizer, hence a finite one. In combination with the annular fixed component this proves strict image change at all but finitely many phases per turn for any actual embedded completion of the indicated type. The new argument permits a hard planar upper disk of positive radius at fixed nonzero tilt. A radial metric on its entire connecting shoulder and the normal tube of the completed movie still require their own construction.

## Literal input and scope

The shallow ordinary-cuff receiver is the physical formula in original source blob `74e5a01fd0dde93f5f042699385f68d4f32c21cc` (5282 bytes), whose original 32768-word placement budget ran as `48425171319`, job `148736717670`. Those finite placement tests are unnecessary for, and do not strengthen, the analytic receiver theorem above. The original 13,414-byte proof input is blob `0804360548b4efb7df62b864e44e62023b2c4898`. This publication executes no scientific calculation. All closed-surface material, full common-metric and reach conditions remain to be proved on the same actual completion.
