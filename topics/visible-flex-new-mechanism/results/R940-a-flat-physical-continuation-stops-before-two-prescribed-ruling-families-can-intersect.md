# A flat continuation stops before two prescribed ruling families intersect

On an open Euclidean material domain suppose a $C^2$ isometric immersion has an open patch of parallel rulings of fixed direction $b$, with nonzero second fundamental form and constant derivative along each ruling. Then through any point of this patch the ruling continues with the **same nonzero second form** up to the first boundary of that domain along the line.

## Propagation without a third derivative

Write $G=DF$ and $F_{ij}=h_{ij}n$ since the metric is constant. The flat Gauss equation gives $\det h=0$. Indeed for smooth approximations
$$
 \partial_{12}(F_1\cdot F_2)-\tfrac12\partial_{22}(F_1\cdot F_1)
 -\tfrac12\partial_{11}(F_2\cdot F_2)=F_{11}\cdot F_{22}-|F_{12}|^2 .
$$
Pass to the distributional limit by local $C^2$ convergence. The left side vanishes and the right side is continuous.

At every nonflat point $G$ is locally a $C^1$ map of rank one into the space of three-by-two matrices. By constant rank write $G=Z(t)$ with $t$ a $C^1$ submersion. Symmetry of second derivatives gives
$$
 Z'(t)v\,dt(w)=Z'(t)w\,dt(v).
$$
Thus the kernel of the nonzero matrix $Z'(t)$ is the tangent to the local fiber. It is constant along that fiber, which is therefore a straight segment with constant $G$.

Follow $p+sb$ from the given patch in the component of the nonflat locus along this line containing $p$. By the local result and continuity the kernel stays equal to the span of $b$. For every compact segment from zero to $s$ inside this component all parallel segments starting at nearby $p'$ remain nonflat and start in the given patch. The same open-and-closed argument applies to them, so $G(p'+sb)=G(p')$. Differentiating in $p'$ yields $DG(p+sb)=DG(p)$, hence $h(p+sb)=h(p)$ with the consistent normal. An interior endpoint could not be flat by continuity.

## The limit at a gap

Take two adjacent nonzero turns of the [rolling return](./R940-the-twenty-one-unit-rolling-annulus-closes-exactly-and-stays-embedded-throughout-the-motion.md) with different constant slopes $q_1,q_2$. At strip half-width $W$ their gap has midline length
$$
 g=W\sqrt{.04^2+(q_2-q_1)^2}+.002 .
$$
Write $s_0$ for the first ending midline label. For every sufficiently small $d>0$ the rulings
$$
 u+q_1v=s_0-d,\qquad u+q_2v=s_0+g+d
$$
start in open parallel nonflat patches, even within the quintic taper. They meet at $v_d=(g+2d)/(q_2-q_1)$. A Euclidean continuation containing both segments to this intersection in its interior would force two distinct kernels there while keeping rank one. Thus the half-width of a whole flat cylinder in these coordinates is at most $g/|q_2-q_1|$. A one-sided enlargement has this bound on the side of the sign of $q_2-q_1$. Locally one needs only the two segments from the prescribed patches, not the entire cylinder.

This also excludes convergence on the enlarged flat domain to a $C^2$ isometric immersion with the prescribed patches if the convergence is locally $C^2$. A nonzero tolerance on relative Gram matrices alone does not imply the exact ruling propagation.
