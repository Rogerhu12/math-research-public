# The exact material half-turn discrepancy of two parallel cap circles

The [two independently placed cap axes](R935-two-independently-placed-cap-axes-and-material-sliding-on-a-fixed-annulus.md) give a setting for an exact material-motion calculation. This result concerns the actual material correspondence on two complete flat collar circles. It supplies an exact finite-dimensional minimax value and a sufficient enclosing box for the required amplitude and the comparisons between those two flat collars. It does not construct the intervening fixed-metric annulus, prove its embedding, or bound its reach.

## Exact minimax on the two complete circles

Let two circles have the same radius $r>0$, parallel horizontal planes, and centers $c_+,c_-$ with horizontal separation $a\ge0$ and signed vertical separation $b$. Their material positions at phases zero and $\pi$ are
$$
X_{\pm,0}(v)=c_\pm+v,\qquad
X_{\pm,\pi}(v)=c_\pm-v,\qquad v\cdot e_z=0,\quad |v|=r.
$$
Initial yaw of either material circle is absorbed in its own parameter $v$; its half-turn still sends $v$ to $-v$.

Set
$$
A=\sqrt{(a+2r)^2+b^2},\qquad
B=\sqrt{(a-2r)^2+b^2},\qquad
L=\frac{A-B}{2}.
$$
Then
$$
\min_{Q\in O(3),\,d\in\mathbb R^3}
\max_{\pm,\,|v|=r,\,v\cdot e_z=0}
|X_{\pm,\pi}(v)-QX_{\pm,0}(v)-d|=L. \tag{1}
$$
Consequently a complete material surface containing these actual circles has $\delta_{\rm mat}\ge L$, independently of the behavior of its other labels.

For the lower bound, use the two material points directed towards opposite ends of the line of horizontal separation: $v_+=r e_x$ and $v_-=-r e_x$, after rotating that line to the $x$ axis. Their initial and terminal separations are $A$ and $B$. The previously used two-label distance inequality, also used in the [turned-back sphere](R938-a-complete-turned-back-bending-sphere-with-a-large-labelled-amplitude.md), gives the residual lower bound $(A-B)/2$ for every orthogonal part and translation. It already includes reflections. If $a=0$, any horizontal direction gives the asserted zero lower bound.

For attainment translate the midpoint of the centers to the origin and write $w=c_+-c_-=(a,0,b)$. For a unit vector $q=(\sin\theta,0,\cos\theta)$, take the proper half-turn $Q=2qq^T-I$ about the line spanned by $q$. In the original coordinates take $d=(c_++c_-)/2-Q(c_++c_-)/2$. The residual on either circle is
$$
\pm(I-qq^T)w-2q(q\cdot v).
$$
Its two summands are perpendicular. Hence the maximum squared residual on both entire circles is exactly
$$
(a\cos\theta-b\sin\theta)^2+4r^2\sin^2\theta. \tag{2}
$$
The smaller eigenvalue of this two-dimensional quadratic form is
$$
\lambda_-=\frac{s-\sqrt{s^2-16a^2r^2}}2,\qquad
s=a^2+b^2+4r^2.
$$
The identities $A^2+B^2=2s$ and $AB=\sqrt{s^2-16a^2r^2}$ give $\lambda_-=L^2$. A minimizing unit eigenvector supplies a direction $q$ attaining the lower bound. This proves (1), including all degenerate eigenvalue cases. The attaining rigid map is proper, while the lower bound applies to all of $O(3)$.

This exact value is for the restriction to the two circles. A complete-shell alignment can have a larger residual. Separate fits of the two circles, each of which has residual zero, are not the alignment in (1).

## A concrete amplitude and inter-collar thickness target

Choose
$$
c_\pm=(\pm r,0,\pm 2r/\sqrt{15}).
$$
Then
$$
a=2r,\quad |b|=4r/\sqrt{15},\quad
A=16r/\sqrt{15},\quad B=4r/\sqrt{15},\quad L=6r/\sqrt{15}.
$$
Suppose the entire initial shell, including both reliefs and the complete connecting annulus, lies in the actual box
$$
|x|\le\frac{21}{10}r,\qquad
|y|\le\frac{11}{10}r,\qquad
|z|\le\frac35 r. \tag{3}
$$
The diameter of this box is
$$
\overline D=\frac{\sqrt{598}}5r.
$$
Thus the complete initial diameter satisfies $D\le\overline D$, and
$$
\frac{\delta_{\rm mat}}D\ge\frac{L}{\overline D}
=\frac{30}{\sqrt{8970}}>\frac3{10}. \tag{4}
$$
The strict comparison follows from $8970<10000$. The target circles themselves are strictly inside the coordinate bounds in (3): their horizontal extents are $2r$ and $r$, and $2/\sqrt{15}<3/5$. The additional room can contain actual relief; its containment still has to be proved or measured for the complete physical shape. Containment of sampled vertices alone does not prove (3) for an interpolated surface.

There is also a strict margin for every ordered signed normal-ball comparison between the two flat collar circles. Let $\tau=D/10$ and put $\overline\tau=\overline D/10$. Since
$$
|b|=\frac4{\sqrt{15}}r>2\overline\tau
=\frac{\sqrt{598}}{25}r,
$$
for any cross-circle chord with horizontal part $h$ and either normal sign one has
$$
|h|^2+b^2\mp 2\tau b
\ge |b|(|b|-2\overline\tau)>0. \tag{5}
$$
The normals of a flat collar are $\pm e_z$, so (5) is exactly the squared distance from its signed sphere center to the comparison point minus $\tau^2$. The inequality holds in both source orders and at every phase, as each circle keeps its spatial image. The same proof applies to planar disks in those planes. It does not cover the nonplanar reliefs, a collar-to-annulus pair, two points of the annulus, or the local principal curvatures of that annulus. These remain part of the full physical calculation.

## Scope of the box for the actual 800b waist

The box (3) is a conditional geometric example. It cannot contain the current retained convex planar 800b waist at the existing collar radius. The statement in the first version that these parameters were a target for that existing material was too strong.

The actual waist uses `WAIST=.825` in [the broad-shoulder source](../scripts/r935_actual_broad_shoulder_and_shared_closed_material.py), and [its registered support-coordinate source](../scripts/r935_release_all_arclength_waist_harmonics_on_the_same_metric.py) has $|\gamma_p|=\mathrm{WAIST}$ on the entire $2\pi$ period. Its positive support radius makes this a convex planar curve. Its perimeter is $2\pi\,\mathrm{WAIST}$. For a convex planar curve, the perimeter is the integral over $[0,\pi]$ of its directional width; each width is at most its diameter. Consequently its diameter is at least $2\,\mathrm{WAIST}$.

The actual flat collar has radius `HARD=.305` in [the displaced circular meridian](../scripts/r912_displaced_circular_meridian_and_folded_sheet.py); the unbent interval extends to $31/100$, and the [stationary relief](../scripts/r935_shallow_stationary_relief_for_reach_one_tenth.py) ends before that collar. At the stated rational parameters the waist diameter is at least $33/20$, whereas (3) would give $D\le61\sqrt{598}/1000<61/40<33/20$. The distinction between written decimal constants and their binary representations cannot reverse this: $\mathrm{WAIST}>4/5$, $r<31/100$ and $\sqrt{598}<25$ already give a waist diameter greater than $8/5$ and a box diameter less than $31/20$.

This excludes using (3) for this actual retained planar waist and these cap radii. It does not exclude other poses, another full-shell enclosure, a change of the waist class, or a new explicitly identified metric with different radii. Formula (1) remains valid at the actual radius, but the original box example is not a feasible target for the current shell.

## Use in a fixed-metric spatial step

The exact minimax and its derivatives can be used at actual cap poses without imposing the inapplicable box. The metric remains the one fixed for that branch. Along a moving wing the full radial and mixed Gram entries still contain the actual pose derivatives and the Cartesian correction field. The final cap pose comes from that same wing. A cap cannot simply be moved independently of its connecting material.

For $a>0$ and $B>0$ the exact lower witness has derivatives
$$
L_a=\frac12\left(\frac{a+2r}{A}-\frac{a-2r}{B}\right),\qquad
L_b=\frac b2\left(\frac1A-\frac1B\right),\qquad
L_r=\frac{a+2r}{A}+\frac{a-2r}{B}.
$$
They can guide real endpoint-pose directions together with all three Gram, curvature and ordered-ball rows. They do not permit accepting a failed spatial trial. If the current reference shape changes during a spatial solve, the ratio uses the diameter of its actual phase-zero image, and a derivative or enclosing bound for that denominator must be included. With unequal collar radii the two-point lower bound remains valid after replacing $2r$ by their sum; the equality assertion (1) is only proved here for equal radii.

A corresponding point-evaluation allowance $e_0$ at phase zero and $e_\pi$ at phase $\pi$ reduces the two-label lower bound by at most $e_0+e_\pi$. With a certified complete initial diameter upper bound $\overline D$, the sufficient comparison is $L-e_0-e_\pi\ge 0.3\overline D$. Enclosing the true cap pose and radius must likewise be included when they are known only approximately.

Finally, these circles have unchanged unmarked images. Equations (1)–(4) give material sliding after a single best rigid alignment; they do not establish image noncongruence. The distinct-relief-circle argument in the independent-axis result supplies a separate conditional strict $\delta_E>0$ for an embedded full shell. Its absolute bound $\delta_E\le 5/4096+3\cdot10^{-15}$ remains unchanged. No full closed flexible family meeting the metric and reach requirements is asserted by this result.

## An actual noncircular-waist and cap material pair

For the current small caps a waist-to-cap pair uses the larger actual waist chord. Let two positions of one waist material point over a half period be $\gamma_0=\gamma(p)$ and $\gamma_1=\gamma(p+\pi)$, at the same waist height. No central symmetry is assumed. Set
$$
m=\frac{\gamma_0+\gamma_1}{2},\qquad
d=\frac{\gamma_0-\gamma_1}{2}.
$$
Let a cap label have positions $c+v$ and $c-v$ at the same two phases, where $v$ is its actual radius vector in the cap plane. With $q=c-m$ and $w=d-v$, the two actual cross-piece chord lengths are $|q-w|$ and $|q+w|$. Hence the already established two-label inequality gives
$$
\delta_{\rm mat}\ \ge\
\frac12\bigl||q+w|-|q-w|\bigr|. \tag{6}
$$
The label on the waist is the same material point at both times; the two different spatial waist positions are not two interchangeable labels. The same holds for the cap point. Thus (6) holds after a single arbitrary rigid alignment, including reflections, of the complete material surface.

For a horizontal cap, take $d\ne0$, $e=d/|d|$ and the actual rim vector $v=-re$. If its center is placed so that $c-m=ae+be_z$ with $a\ge0$, then $w=(|d|+r)e$. Writing $S=|d|+r$ gives
$$
L_{\rm waist,cap}
=\frac{\sqrt{(a+S)^2+b^2}-\sqrt{(a-S)^2+b^2}}2. \tag{7}
$$
This uses the true noncircular waist chord. Replacing it by an assumed central radius is unnecessary. Neither the second cap nor the rest of the shell has to satisfy the symmetric two-circle target above.

The general vector form is useful when the cap tilts. At a configuration where $A=|q+w|>0$, $B=|q-w|>0$ and $A>B$, put $u_+=(q+w)/A$ and $u_-=(q-w)/B$. Then
$$
dL=\tfrac12(u_+-u_-)\cdot dq+
    \tfrac12(u_++u_-)\cdot dw,
$$
where
$$
dq=dc-\tfrac12(d\gamma_0+d\gamma_1),\qquad
dw=\tfrac12(d\gamma_0-d\gamma_1)-dv.
$$
If $A<B$, reverse the sign of this differential. At equality use the two signed chord inequalities rather than a nonexistent derivative of the absolute value. These are derivatives of actual positions on the complete candidate, including both reference and terminal legs; a cap-pose derivative must include its radius-vector rotation.

Equations (6)–(7) are lower witnesses and a usable spatial direction. They assert no exact whole-surface minimax, no compatible annulus, and no feasible large-amplitude box. The complete true initial diameter remains the denominator, with any enclosing and position allowances handled as above. All metric, curvature and ordered normal-ball conditions still concern that same full candidate.

