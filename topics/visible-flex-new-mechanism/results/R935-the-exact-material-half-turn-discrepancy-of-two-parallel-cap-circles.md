# The exact material half-turn discrepancy of two parallel cap circles

The [two independently placed cap axes](R935-two-independently-placed-cap-axes-and-material-sliding-on-a-fixed-annulus.md) permit a concrete large-material-motion target. This result concerns the actual material correspondence on two complete flat collar circles. It supplies an exact finite-dimensional minimax value and a sufficient enclosing box for the required amplitude and the comparisons between those two flat collars. It does not construct the intervening fixed-metric annulus, prove its embedding, or bound its reach.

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

## Use in a fixed-metric spatial step

The parameters above specify target cap poses for the existing metric; they do not replace the metric by one induced after a successful geometric arrangement. Along a moving wing the full radial and mixed Gram entries still contain the actual pose derivatives and the Cartesian correction field. The final cap pose comes from that same wing. A cap cannot simply be moved independently of its connecting material.

For $a>0$ and $B>0$ the exact lower witness has derivatives
$$
L_a=\frac12\left(\frac{a+2r}{A}-\frac{a-2r}{B}\right),\qquad
L_b=\frac b2\left(\frac1A-\frac1B\right),\qquad
L_r=\frac{a+2r}{A}+\frac{a-2r}{B}.
$$
They can guide real endpoint-pose directions together with all three Gram, curvature and ordered-ball rows. They do not permit accepting a failed spatial trial. If the current reference shape changes during a spatial solve, the ratio uses the diameter of its actual phase-zero image, and a derivative or enclosing bound for that denominator must be included. With unequal collar radii the two-point lower bound remains valid after replacing $2r$ by their sum; the equality assertion (1) is only proved here for equal radii.

A corresponding point-evaluation allowance $e_0$ at phase zero and $e_\pi$ at phase $\pi$ reduces the two-label lower bound by at most $e_0+e_\pi$. With a certified complete initial diameter upper bound $\overline D$, the sufficient comparison is $L-e_0-e_\pi\ge 0.3\overline D$. Enclosing the true cap pose and radius must likewise be included when they are known only approximately.

Finally, these circles have unchanged unmarked images. Equations (1)–(4) give material sliding after a single best rigid alignment; they do not establish image noncongruence. The distinct-relief-circle argument in the independent-axis result supplies a separate conditional strict $\delta_E>0$ for an embedded full shell. Its absolute bound $\delta_E\le 5/4096+3\cdot10^{-15}$ remains unchanged. No full closed flexible family meeting the metric and reach requirements is asserted by this result.
