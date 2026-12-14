# Three axial chord lengths suffice to test image change on any symmetric embedded sphere

**Proved.** Let $S\subset\mathbb R^3$ be a $C^1$ embedded two-sphere. Consider every line about which a half turn preserves $S$. Each line cuts $S$ at exactly two points. Write $\mathcal A(S)$ for the set of lengths of the resulting chords, including **all** these axes. Then
$$
                         |\mathcal A(S)|\le 3.                                \tag{1}
$$
The same bound holds on including every axis of every nonidentity proper rotation preserving the sphere. In particular a triaxial ellipsoid shows sharpness. Neither convexity nor a marked symmetry of the comparison map is required.

Consequently, if a family of embedded spheres has one tracked rotation-axis chord whose length takes four distinct values at four specified times, at least one of the four images has strictly positive registered Hausdorff distance from **any one fixed comparison image**. The successful time can depend on that image. A nonconstant affine chord length has at most three exceptional times on the entire interval. If the comparison sphere has three known distinct axial lengths, a single time with a chord length different from all three suffices. New symmetry axes or an improper rigid alignment cannot invalidate the test.

The [Sard test for a signed mirror polynomial](R940-one-common-time-moment-and-node-tests-for-the-full-tube-of-a-signed-mirror-polynomial.md) permits a null exceptional set by using the full collection of critical radii. Restricting to chords on actual rotation axes gives the finite bound (1). It works even without a common center of inversion.

## Intersection with an axis

Let $R$ be a nonidentity proper rotation preserving $S$. If its order is infinite, take a half turn about the same axis in the closure of its powers, using compactness of $S$. Hence consider an order $n\ge2$ rotation. It preserves the bounded side and the outward unit normal. At any fixed point the normal is therefore parallel to its axis. The intersections are transverse and finite, say $b$ in number. Every nontrivial power of $R$ has precisely the same fixed points.

The quotient of $S$ by the cyclic group is a closed connected orientable surface. Near a fixed point, project the invariant surface germ to the tangent plane perpendicular to the axis. This identifies the local quotient with the disk modulo a plane rotation, which is a disk, preserving orientation away from its center. Elsewhere the action is free. Writing $\chi$ for the Euler characteristic of the quotient, deleting small invariant disks and lifting a cell decomposition gives
$$
                   2-b=n(\chi-b),\qquad 2=n\chi-(n-1)b .
$$
In particular $\chi>0$. For a closed connected orientable surface this forces $\chi=2$, hence $b=2$. No symmetry of the two points about a center was assumed.

## Counting axis directions

Put the origin at the center of the smallest enclosing ball of $S$. Its center is unique, since the midpoint of two distinct minimizing centers would give a smaller radius by the parallelogram identity. Every rotation axis passes through this origin. Let $G$ be the closed subgroup of $SO(3)$ preserving $S$.

If $G$ is finite and nontrivial, let $P$ consist of all unit vectors fixed by some nonidentity element. For $u\in P$ denote the stabilizer by $G_u$. Count pairs of a nonidentity rotation and one of its two fixed unit vectors. Summing over the orbits of $P$ gives
$$
    2(|G|-1)=\sum_{u\in P} (|G_u|-1)
       = |G|\sum_{[u]\in P/G}\left(1-\frac{1}{|G_u|}\right).
$$
Each term in the last sum is at least $1/2$, and their sum is less than two. There are at most three orbits. Chord length is constant on each orbit of directions. The trivial group has no such axes.

For completeness, if $G$ is infinite, compactness gives nonidentity elements tending to the identity by taking successive quotients of a convergent sequence. Pass to a subsequence with oriented axes tending to a unit vector $u$. By choosing integer powers whose angles tend to any prescribed angle, $G$ contains every rotation about $u$. If an element takes $u$ to $v\ne\pm u$, it contains all rotations about $v$ and about $v'$ obtained by rotating $v$ by $\pi/2$ about $u$. The three vectors $u,v,v'$ are linearly independent. The product of the three rotations, as a function of the angle triple, has surjective differential at zero. Hence $G$ is open and is all of $SO(3)$ by connectedness. All directions then give one length. In the other case every element preserves the line of $u$, so every nonidentity rotation is about that axis or a half turn about an orthogonal one. All orthogonal axes are equivalent under the circle already in $G$. This gives at most two lengths.

## Application to continuous intervals of real positions

The set $\mathcal A$ is invariant under every Euclidean isometry, since conjugation takes a half turn to a half turn. Noncongruence of compact nonempty images implies strictly positive registered Hausdorff distance. Indeed a sequence of rigid registrations with distance tending to zero has bounded translations and a convergent subsequence.

For a three-mirror affine interval with positive intercepts $x(t),y(t)$ on the first two axes, the half turns about these axes are products of two mirror reflections. Their lengths are $2x(t),2y(t)$ by the intersection proof. If $x(t)-y(t)$ has nonzero slope, at least one tracked length is nonconstant affine. For a polynomial interval with a nonconstant tracked length of degree at most $d$ the exceptional set has at most $3d$ elements. Thus if the marked threshold holds on a subinterval, any $3d+1$ times having distinct values of a chosen nonconstant tracked length give a finite simultaneous test. For an affine interval with nonzero intercept-gap rate, any four distinct times work even without selecting the axis in advance.

In particular, for any embedded subinterval of the [symmetric ninth-position continuation](../notes/R940-shared-physical-changes-and-a-continuous-interval-at-the-sixteen-level-ninth-position.md) with its actual mirror conditions and nonzero prescribed gap rate, there can be at most three times congruent to any one fixed comparator. The same argument applies to a terminal affine piece near an axis-exchanged endpoint with strict marked slack. The axis argument does not provide the common metric, a tube estimate or a lower bound on the length of an interval that can be attached.
