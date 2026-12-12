# Every nonnegative curvature open patch of the selected peak is spherical, including arbitrary zero sets

**Proved.** On the [superlacunary equilibrium sphere](./R940-one-saturated-equilibrium-testing-superlacunary-directions-in-the-physical-octant.md), let $U$ be a connected open set where the Gaussian curvature $K$ of the induced metric is nonnegative a.e. Then $U$ lies on a sphere of radius $R$. In particular every nonspherical open patch has a **positive-area** subset where $K<0$. This requires no regularity of $K$ and allows a priori a positive-area zero set in every putative transition. The proof below removes the exceptional zero set left by the [dense-piece result](./R940-zero-Gaussian-curvature-has-no-interior-and-nonnegative-open-sets-have-dense-round-pieces.md).

## A boundary arc with nontrivial slope fibers

By that result, $U$ contains an open spherical piece of radius $R$, and on every graph disk $u$ in $U$ the nonnegative $\det D^2 u$ has positive integral in every subdisk. The ball with the center of this piece and radius $R$ has empty interior intersection with the surface by the tube bound. Denote the contact set of this fixed ball by $A$. If $U$ is not contained in $A$, the interior of $A$ in $U$ has a boundary point in $U$.

Near that point the surface and the sphere are small-slope $C^{1,1}$ and smooth graphs on the same plane. Write their functions as $u$ and $v$, respectively. Locally on the sphere, central projection from its center to a tangent plane sends the contact set to a relatively closed convex set in a small convex window. Indeed any two nearby contacts give the whole shorter spherical arc by the [short contact theorem](./R940-every-short-two-point-contact-is-a-probability-of-focal-variations-on-a-real-circle.md), and these arcs project to segments. All these arcs remain in the graph neighborhood by choosing the window small. As the set is full dimensional and has a boundary here, its boundary locally is a Lipschitz convex or concave graph after a rotation and restriction. For instance rays towards a fixed interior disk supply an interior cone near the point, and a supporting line supplies the other side. Return by the smooth chart changes to the horizontal graph plane. We obtain an injective boundary arc $a(s)$, bi-Lipschitz in its scalar parameter, with one-sided nonzero tangents and a tangent a.e. The one-sided tangent directions are the corresponding limits along differentiability points, by monotonicity of the one-sided slopes before the smooth chart changes.

At each of its points the graph cannot be locally convex or concave. Otherwise saturation and that local sign of the form imply an open sphere by the [fixed-sign theorem](./R940-one-fixed-signed-principal-curvature-forces-an-open-patch-of-the-charged-peak-to-be-round.md). Overlap with the original spherical interior forces the same center, contradicting the choice of boundary. Apply the [slope fiber lemma](./R940-in-a-nonnegative-graph-with-full-curvature-support-each-slope-is-isolated-convex-or-continues-in-a-fiber.md) in a fixed compact graph disk $D$ containing the arc in its interior. Set
$$
            p(s)=Dv(a(s))=Du(a(s)),\qquad
            b(s)=v(a(s))-p(s)\cdot a(s).
$$
Through every $a(s)$ there is a nontrivial compact connected subset of
$$
         \{x\in D: Du(x)=p(s),\quad u(x)=p(s)\cdot x+b(s)\}.         \tag{1}
$$
On a smaller open arc the distance reached from $a(s)$ by such a set can be taken at least a **uniform** $d>0$. In fact on a compact parameter subinterval the condition of reaching at least $1/j$ is closed, by compactness of nonempty compact subsets of $D$ in Hausdorff distance, preservation of connectedness and the continuous equalities (1). Use Baire and then shorten $d$ below the margin to $\partial D$.

## For almost every boundary slope, the whole fiber in (1) is on a line

At a differentiability point $s$ of the boundary put
$$
       F(s,x)=u(x)-p(s)\cdot x-b(s),\qquad
       F_s(s,x)=p'(s)\cdot(a(s)-x),\qquad
       p'(s)=D^2v(a(s))a'(s).
$$
The sphere Hessian is definite, so $p'(s)\ne0$. We claim that the parameters admitting **any** point of (1) with $F_s(s,x)\ne0$ have length zero. Split all such pairs into countably many sets on which
$$
                    |F(t,x)|\ge |t-s|/m
                  \quad\text{for }0<|t-s|<1/m
$$
and restrict $s$ on each to an interval of length less than $1/m$. This covers by scalar differentiability at the individual pair. For two pairs $(s,x),(t,y)$ in one set, Taylor in the spatial variable at $y$ gives $|F(t,x)|\le C|x-y|^2$, since $F(t,y)=0$ and $Du(y)=p(t)$. Thus $s$ is a single-valued function of $x$ there with
$$
                            |s-t|\le mC |x-y|^2 .
$$
Its image has length zero by the elementary quadratic-modulus lemma in the slope fiber proof. Take the countable union. No differentiation in a chosen family of connected sets is needed.

Consequently for a.e. $s$ the connected set from (1) lies on the line through $a(s)$ perpendicular to $p'(s)$. It contains a straight segment of length $d$ from that point. The line is transverse to the boundary since $a'(s)\cdot p'(s)\ne0$. The inward half-line initially enters the open contact interior at a differentiability point of the boundary, where $Dv$ is locally injective. Thus the segment goes **outward**.

## Corners cannot split a fiber

Take sequences of these good parameters from both sides of any interior parameter. Limits of the position, slope and outward segments still satisfy (1) along straight segments of length $d$. If the boundary had a corner, the two one-sided tangents would be noncollinear. Their images under the same invertible $D^2v$ would be noncollinear as well. We would have two noncollinear segments in one slope fiber, forbidden by the triangle determinant identity of the slope fiber lemma. There are no corners. The convex graph in the initial chart now has continuous tangent, since its monotone slopes have no jumps. The outward unit segment direction $n(s)$ is continuous, and passage to limits gives
$$
                      Du(a(s)+r n(s))=p(s)
                    \qquad(0\le r\le d)
$$
for every parameter in the interior interval.

After restriction the $p(s)$ are distinct, by local invertibility of $Dv$ and injectivity of $a$. Hence $(s,r)\mapsto a(s)+r n(s)$ is continuous and injective on an open rectangle with $0<r<d$, so its image is open by invariance of domain. All gradients there belong to the Lipschitz curve of slopes $p(s)$, of planar measure zero. The area formula gives zero determinant integral on this open image. This contradicts full curvature support. There is no such boundary, and connectedness proves $U\subset A$.

The sign conclusion is local. It does not imply that negative curvature has full measure, or that the smooth target has the curvature of the peak.
