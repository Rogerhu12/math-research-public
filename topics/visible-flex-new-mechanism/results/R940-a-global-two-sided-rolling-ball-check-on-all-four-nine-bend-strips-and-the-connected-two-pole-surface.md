# A global two-sided rolling-ball check on all four nine-bend strips and the connected two-pole surface

**Proved by a finite verification.** In the [diagonal four-strip construction](R940-four-diagonal-transverse-strips-close-exactly-through-the-entire-opening-of-the-two-pole-meridians.md), choose sufficiently small meridian and cylinder cutoff widths, positive polar parameter and positive material widths. On this single common-metric motion with eight holes, for every time, every pair of marked points and $r=.944$,
$$
           |X(p)+rN(p)-X(q)+rN(q)|\ge 2r .                               \tag{1}
$$
Here $N$ is consistently inward on the meridians, continued over the whole surface. Both sign orders are covered by exchanging the two points. The actual initial diameter is less than $9.4$. In particular the two systems of normal balls on the prescribed surface satisfy the necessary separation for the target radius. This test concerns the prescribed points and their two normals. It does not handle the outward conormal directions at free edges, or supply an isometric filling. Distances in any future complete surface impose additional constraints.

The [verification script](../scripts/r940_bound_all_oppositely_signed_centers_on_four_oblique_nine_bend_strips_and_their_meridians.js) runs with Node and no arguments, importing the previous script. It uses its actual anchor construction and bounds.

## Which pairs are compared

First take the ideal center paths of the preceding proof and solve the four equations exactly as there. Denote by $L$ the transverse lead of length $.47$, and by $C_i$ the successive nine cylindrical segments after it. Use the eight orthogonal maps
$$
            Q^j,\quad Q^j J,\qquad j=0,1,2,3 ,
$$
where $Q$ is the positive quarter turn about the vertical. These give the eight halves of the four diagonal strips. The old meridians are generated from the lower half of the positive $x$ meridian by the same group. Its three parts are the initial turn of length $T$, the straight part of length $d$, and the lower half of the middle turn. For the flat polar regions initially include both full plane disks of radius $A$.

The old parts alone satisfy (1) by the rounded-cylinder proof with plane caps. In the ideal profiles one takes limits of the smooth models. To include the entire plane disks of radius $A$ one may take the horizontal section to be a round disk for this comparison, as only its four axial meridians are needed. For the smooth model with a normal map injective up to the chosen radius and a closed separating surface, an inward and an outward open ball tangent at the surface are in disjoint complementary components. The limit gives (1). At a common radius strictly below that available, the inequality for distinct points is strict. Indeed for $P=X(p)-X(q)$ the squared slack is
$$
 |P|^2+2r P\cdot (N(p)+N(q))-r^2|N(p)-N(q)|^2 ,
$$
a concave quadratic with strictly positive value at zero for $p\ne q$. The polar attachments other than the plane disks are obtained later by small perturbations.

By symmetry put the first point on $L,C_1,\ldots,C_9$. The second is on a plane disk, any transformed lower meridian, or any transformed lead or diagonal half. The lead against its own lower meridian follows directly by orthogonal projection onto $y=0$, since its normal does not change with transverse position. In comparing two halves one can exchange the two indices and invert the group element, since both sign orders are checked. This removes $Q^3$ in favor of $Q$, and for self-inverse elements permits ordering the indices. Only the same segment, successive segments of the same half, and $C_9$ meeting $JC_9$ are left for the differential argument below. Index zero in the program denotes $L$.

## Comparisons away from a common joint

At each of the $6145$ trial anchors check the **actual curves** of signed centers of the trial paths, with slack $.0045$ in distance. The meridian in the code uses fractional length on each part. The half of the middle turn runs backwards from its midpoint, at parameter $f\in[0,\pi/2]$, with points and normals
$$
 \begin{split}
 X&=(A+Tz/\beta+\lambda(d+\cos f),0,-\int_0^f\sqrt{1-\lambda^2\sin^2 v}\,dv),\\
 N&=(-\sqrt{1-\lambda^2\sin^2 f},0,\lambda\sin f).
 \end{split}
$$
The midpoint integration uses up to $512$ equal panels over the full quadrant. The same total variation bound as before gives error at most $(\pi/1024)^2/4<.00000236$ at each stored point. The first-turn and straight formulas use the already checked $w$. The elementary evaluations and the nine-bend coordinates have arithmetic errors below $10^{-8}$, by the preceding estimates. The extra $.00002$ in the distance test covers these errors and the error in the squared-chord correction below. For that correction, on each piece the two endpoint errors are bounded by $.0000024$ each and the signed chord length is at most $3.2$. Thus the error in the sum of two squared chords divided by four is below $.000016$, costing less than $.000005$ in the tested distance. The arithmetic in forming squared distances of coordinates below $15$ has errors below $10^{-10}$.

For a subarc of reference length $l$, bound the deviation of its signed center from the segment between the two obtained endpoints as follows.

* For the leads and straight parts it is zero.
* For the first meridian turn and each constant cylinder bend it is at most $l^2/4$. Their signed centers have second derivative norm below $2$ with respect to reference arclength, using $|k|<.990$ at the trial anchors and $|\psi'|<1$ on the first turn.
* For the middle meridian it is at most $l^2/2$. Both signed parallels have length below $2l$, and the turning range of their unit tangents is at most $l$ since the meridian curvature is bounded by one. In normalized arclength the deviation at a fraction $a$ is $a(1-a)$ times total length times the difference of the average tangents before and after that fraction. Its magnitude has the claimed bound. This avoids differentiating the curvature near a straight end.

If two chords have endpoint pairs $x,X$ and $y,Y$, the minimum of their four squared endpoint distances minus
$$
                       (|X-x|^2+|Y-y|^2)/4
$$
bounds their whole squared separation below, by taking independent convex combinations and subtracting the two variances. The same estimate with one variance applies to distance from either signed cap disk, by first fixing a point in it and then taking the infimum. For the first center sign $\sigma=\pm1$, the two opposing plane disks have heights $\pm(Z+\sigma r)$; distance is obtained by clamping the horizontal radius to $A$. The program starts with whole pieces and subdivides one side at a time if the bounds are insufficient. All tests terminate successfully within the grid of $32$ subintervals of each piece.

### From anchor positions to the true continuous motion

At every fixed material fraction of a diagonal segment the signed center differs by less than $.00164$ from linear interpolation of the two trial signed centers. Indeed using $S,B,\rho,h$ in the preceding proof, the interpolation and solving errors together are bounded by
$$
        335h^2/8+(4.4+r)(S^2/8+B\rho)<.00164 .
$$
For the meridian and plane disks the interpolation error is at most $700h^2/8<.000005$. The latter bound follows by the same square-root derivative bound $2/\sin(.01)$ applied both to the integral in the height and to the normal component, and by the elementary first-turn bounds. In either case the signed centers at successive trial anchors differ by less than $.008$, by $6h+(4.4+r)S$ on the diagonals and the analogous first derivative bounds on the meridian. For a relative vector of two trial centers the additional variance loss in the **squared** separation between anchors is therefore at most $.016^2/4$. Consequently the exact separation away from the listed joints exceeds
$$
                 \sqrt{(2r+.0045)^2-.016^2/4}-.00328>2r .
$$

## Joints and smoothing

Write $P_\sigma=X+\sigma rN$ along a forward path parametrized by arclength $s$. On a smooth piece $P_\sigma'$ is perpendicular to $N$. For $s<t$ the slack
$$
       |P_\sigma(s)-P_{-\sigma}(t)|^2-4r^2
             =2\int_s^t\int_s^v P_\sigma'(u)\cdot P_{-\sigma}'(v)\,du\,dv        \tag{2}
$$
follows by differentiating in the second variable and subtracting the diagonal. This holds piecewise as well, since both center paths are continuous.

On a cylindrical piece write $H=\cos(\alpha-\psi)>0,\ B_1=\sin(\alpha-\psi)$. The signed velocity is
$$
           H(1-\sigma r k)p+B_1 q .
$$
For the cutoff versions $k$ here is the instantaneous signed curvature in the direction $p$. The two velocities in (2) on the same piece have strictly positive dot product, since the factors of $p$ are positive, the angle change of $p$ is below $.49$, and $q$ is constant. For consecutive pieces, express their velocities using the common tangent frame of their joint. Write $P,Q$ for their two positive factors in the curvature directions, $b,y$ for their signed perpendicular coefficients. If $a,a'$ are their angle offsets from the common frame, the dot product is
$$
 (P Q\cos a\cos a'+b y)\cos(\psi'-\psi)
 +(bQ\cos a'-P y\cos a)\sin(\psi'-\psi)
 +P Q\sin a\sin a'.
$$
For $C_9$ continuing onto its half-turned copy, the second piece when followed forward has the same material direction at the joint: the reversal compensates the action of $J$ on the tangent plane. The curvature has the same sign relative to the continued normal.

For each anchor interval the script bounds the curvatures by the two trial endpoints enlarged by $.0002$ in either direction and including zero. This covers the true solution since $\max_i r_i\rho<.00014$ in the preceding test. It also allows the smooth cutoff versions, with the corrected controls as close as desired to those of the uncut solutions. If $m$ is the largest absolute value in this curvature enclosure, the cosine factors are bounded between $\cos(mh_i)$ and one, and the absolute sines by $\sin(mh_i)$. After bounding the last sine product below by the negative product of these two sine bounds, the expression is multiaffine in the four remaining factors $P,Q,\cos a,\cos a'$. The script takes every vertex in those four variables, for both signs. The minimum exceeds $.03889$ over the entire time range and all consecutive cylinder pairs. Rounding here costs less than $10^{-9}$ by the trigonometric bounds of the previous proof.

The first joint between $L$ and $C_1$ has a different bound. The transverse unit vector on the lead is $E$. Its dot product with the first cylinder velocity is at least $-.18$: the negative term has magnitude at most $(1+.944)\cos(\alpha_1-\psi_1)|\sin\psi_1|$ and the positive term is $\sin(\alpha_1-\psi_1)\cos\psi_1$, with $\alpha_1=.0991853,\psi_1=-1.161362$. On the first cylinder the within-piece velocity product exceeds $.89$ already by $\sin^2(\alpha_1-\psi_1)$. Thus for lengths $x,y$ on the lead and the first bend, (2) is bounded below by $x^2+.89y^2-.36xy>0$ unless both lengths vanish. This finishes the comparisons at joints.

## Run and transfer to positive widths

The script visits $6145$ trial anchors, makes $7\,951\,630$ starting segment-pair comparisons outside the cap tests, and visits $10\,685\,696$ nodes in those comparisons. The minimum consecutive-cylinder dot bound before outward rounding is $.0388958620$. No unresolved pair remains. The tests use only the displayed parameter scripts.

The separated comparisons persist under the small changes used to solve again after cutting off the cylinder curvatures and smoothing the meridian turns. The differential inequalities above already include the cutoffs. The lead against its own meridian still projects to that meridian, and the old smooth meridians remain eligible for radii strictly greater than $.944$. For fixed such cutoffs the center paths have open smooth isometric neighborhoods as previously constructed. At coinciding feet the strict focal margin gives the needed local inequality uniformly. Indeed the quadratic part of the squared slack in a tangent displacement $v$ is $|v|^2-r^2|S v|^2$, where $S$ is the shape operator. This follows from (2) along any short coordinate segment. Compactness gives uniform positivity in all the adjoining charts, including the lead overlaps. Distinct limiting feet already have strict slack by the preceding comparisons. Therefore sufficiently narrow positive neighborhoods satisfy (1) throughout. Small graph insertions at the poles and the two signed side extensions on the turns are $C^2$ perturbations on these neighborhoods, preserving the strict far comparisons and the local focal margin.

Condition (1) is an all-pairs necessary condition for completion. In particular it does not bound from above the intrinsic distances available in the missing parts. A shorter closed-surface distance test may still obstruct this choice of frames.
