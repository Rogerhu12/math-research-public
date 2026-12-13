# A mirror across the compressing circles of a thick torus forces a twenty percent perimeter gap

**Proved.** Let $X$ be a $C^2$ embedded torus in $\mathbb R^3$ of diameter $D$ and reach at least $r=D/10$. Use angular and transverse coordinates with periods
$$
      X(s,\theta+2\pi)=X(s,\theta),\qquad
      X(s+L,\theta)=X(s,\theta+\gamma).
$$
Assume that some $s=\mathrm{const}$ circle bounds an embedded disk on the **bounded side** of the torus, with the disk interior off the surface and transverse meeting at its boundary. This is the compressing circle in the statement. No compression in the unbounded component is used.

Suppose reflection in a plane acts on the surface by
$$
                          (s,\theta)\mapsto(s,-\theta).
$$
A constant choice of origin of $\theta$ is immaterial. Then $\gamma=0$ modulo $2\pi$, and the two fixed circles have lengths $L_i,L_o$ in order from the inner to the outer planar curve. They satisfy
$$
                              L_i\le .8L_o .                                \tag{1}
$$
Consequently the metric cannot be independent of $\theta$. More generally, for **any** positive comparison tensor $g$ independent of $\theta$, a relative error bound
$$
                    (1-\epsilon)g\le X^*e\le(1+\epsilon)g
$$
requires $\epsilon\ge9/41$. The reflection is a condition on the actual surface and its given marking, not just on $g$. This excludes using a reflection along the two longitudinal curves to simplify a search for a material circle action along the compressing direction. The [angular curvature test](R940-a-quantitative-all-frequency-closure-test-for-meridian-orbits-of-a-Killing-torus.md) handles some other cases without any reflection.

There is also a result without the mirror for an exact orthogonal metric, proved at the end. Two opposite longitudinal curves within the same slab of **total width** $.12r$ cannot have nested projections to its central plane.

## Two nested curves

Let two disjoint simple $C^2$ closed plane curves be nested, with union of diameter at most $D$ and reach at least $r$. Write $L_i,L_o$ for the lengths and $A_i,A_o$ for their enclosed areas. Put $d=D/r$. We claim
$$
                \frac{L_i}{L_o}\le\frac{(d-2)^2}{8d}.                      \tag{2}
$$

For either curve both normal strips of width $t<r$ are embedded, and all four strips are disjoint away from their base curves. Indeed for an open distance tube with unique nearest point the nearest point and signed displacement give a continuous injective map into the product of the union and $(-r,r)$. It is open by invariance of domain and relatively closed by the normal formula for its inverse. Its image meets each component on the central curve. This also justifies the normal-strip assertion for the disconnected union.

With either curve oriented counterclockwise, the inner strip has area $tL-\pi t^2$ and the outer strip $tL+\pi t^2$. These follow by integrating the offset Jacobian and using total turn $2\pi$. In the inner disk use its inner strip. In the intervening annulus use both available strips. Letting $t$ increase to $r$ gives
$$
                 A_i\ge r L_i-\pi r^2,\qquad
                 A_o\ge A_i+r(L_o+L_i).
$$
Also $A_o\le L_o^2/(4\pi)$ and $A_o\le\pi D^2/4$. The latter follows by taking the convex hull, whose perimeter is at most $\pi D$ by integrating the widths, and using the planar isoperimetric inequality. For polygons the width bound follows by summing the absolute projections of the edges, which give twice the width in each direction, and the general convex case follows by approximation.

Set $x=L_o/(\pi r)$ and $y=L_i/(\pi r)$. The curvature bound $1/r$ from the normal strips gives $x\ge2$ by the total turn. Therefore
$$
       x+2y-1\le\frac14\min(x^2,d^2),\qquad
       \frac yx\le\frac{\min(x^2,d^2)-4x+4}{8x}.
$$
For $d\ge2$ this last upper bound increases up to $x=d$ and then decreases. If $d<2$, the previous inequality already contradicts $x\ge2$. This proves (2). In particular equal lengths require $D/r\ge6+4\sqrt2$.

## Reflection and topology

Compatibility of the involution with the periods requires $2\gamma=0$ modulo $2\pi$. Its fixed points have $\theta=0,\pi$. Along these points the $s$ direction is in the reflection plane and the angular tangent is perpendicular to it, by the two eigenvalues of the reflection. Thus the plane cuts the surface transversely, and the whole intersection is exactly the fixed set since $X$ is an embedding.

If $\gamma=\pi$ modulo $2\pi$, the two lines of fixed points close up to a single curve. The complementary angular strips are exchanged by one transverse period and give a connected complement. This is impossible because the two open sides of the plane give disjoint nonempty open sets covering that complement.

Thus the two fixed curves close separately. If they are side by side, each bounds a planar disk on the bounded side of the surface. Indeed the exterior portion of the plane is in the unbounded component and crossing one curve changes side by transversality. The interiors of the two planar disks have no intersection with the surface. Each boundary meets the specified compressing circle transversely in a single point. Two such disks in the same side cannot have this boundary intersection number modulo two. To see it, put their interiors in transverse position while keeping the boundaries and a small collar with transverse intersection at the crossing. Their compact intersection is a one-dimensional manifold having exactly that single boundary point, which is impossible. This proves nesting.

Any point of the reflection plane at distance less than $r$ from the plane curves has a unique nearest point on the surface. Reflection fixes that nearest point, so it belongs to the union of the two curves. In particular the plane union has reach at least $r$. Applying (2) proves (1). The comparison lengths of the two lines are the same because $g_{ss}$ is independent of angle. Their actual ratio is at least $\sqrt{(1-\epsilon)/(1+\epsilon)}$ for $0\le\epsilon<1$. This proves the stated lower bound for $\epsilon$.

## A slab version for a torus without reflection

Here assume the exact metric
$$
                       ds^2+R(s)^2d\theta^2,\qquad \gamma=0 .
$$
Do not assume any compression. Take the two curves $\theta=\alpha,\alpha+\pi$ for any $\alpha$. They are unit-speed geodesics of common length $L$. Suppose both lie in $|z|\le hr$, $h=.06$, for a suitable rigid coordinate system. We show their orthogonal projections to $z=0$ are regular, disjoint and simple, and must be side by side.

First, reach gives the curvature bound $1/r$ and tangent balls on both sides, by the same tube argument. At a minimum of $R$ the angular circle is a closed geodesic, so $R\ge r$ by applying Wirtinger to its unit tangent. For two points of the surface at distance $d_0<2r$, their intrinsic distance is at most
$$
                           2r\arcsin(d_0/(2r)).                             \tag{3}
$$
Indeed the distance to the first point, restricted to the surface, has gradient of length at least $\sqrt{1-d^2/(4r^2)}$ at positive distance $d<2r$ by the two tangent balls. Following the normalized negative gradient and integrating gives a finite-length path limiting to the first point with the required bound.

The two opposite curves have intrinsic separation at least $\pi r$ by the angular term of the metric and the absence of shear. Their spatial separation is therefore at least $2r$. For two points on the same curve the shorter arc length equals their intrinsic distance by the $s$ term.

Write $T$ for the spatial unit tangent to either curve and let $c=1-h=.94$. Its horizontal speed $u=\sqrt{1-z'^2}$ is at least $c$. In fact if $z'=\sin\beta\ge0$, $0\le\beta\le\pi/2$, the turning bound gives vertical speed at arclength $v$ in either direction, with the tangent kept in the original orientation, at least $\sin(\beta-|v|/r)$ for $|v|\le r\beta$. Integration gives a height difference at least $2r(1-\cos\beta)$ and the opposite sign follows by reversal. Consequently the projected lengths $P_i,P_o$, in case of nesting, lie between $.97L$ and $L$. To see the improved lower bound use
$$
 \int z'^2\,ds=-\int z z''\,ds\le h\int u\,ds,\qquad
 L-\int u\,ds=\int\frac{z'^2}{1+u}\,ds\le \frac h{1+c}\int u\,ds .
$$
Here $|z''|\le u/r$ since $T'$ is perpendicular to $T$.

The projected curvature is bounded by $1/r_0$ for $r_0=c^2r$, by projecting the acceleration and dividing its normal component by $u^2$. Opposite curves project at separation at least $2r\sqrt{1-h^2}>2r_0$. Two projected points on the same curve at distance less than $2r_0$ have a connecting arc of projected length $\ell<\pi r_0$. Indeed their spatial separation is at most $2r\sqrt{c^4+h^2}$, and the shorter spatial arc is at most $2r\arcsin\sqrt{c^4+h^2}<2.2r<\pi r_0$ by (3). For the strict scalar estimate one can use $\sqrt{c^4+h^2}<.886$ and $\sin(1.1)>.89$ by its alternating series.

A projected arc of length $\ell<\pi r_0$ has chord at least $2r_0\sin(\ell/(2r_0))$ by integrating the tangent projection onto the middle tangent. This precludes any projected self-intersection. It also gives reach at least $r_0$ for the plane union. If a point at distance $b<r_0$ had two different nearest points they would lie on the same simple curve and admit the short arc above. The two normal offsets to the point have the same sign, since their open segments are disjoint from the curve and lie on the same side by the Jordan separation. The normal turn on the arc is at most $\ell/r_0$, so the chord between the feet has length at most $2b\sin(\ell/(2r_0))$, a contradiction.

If the two projected curves were nested, (2) with $d=10/c^2$ would give $P_i/P_o<.959$, while the length estimate gives $P_i/P_o\ge.97$. This proves the slab assertion.