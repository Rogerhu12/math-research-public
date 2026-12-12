# Slope fibers in a nonnegative graph with full curvature support

**Proved.** Let $u\in C^{1,1}_{\rm loc}(\Omega)$ on an open plane domain and assume
$$
        \det D^2u\ge0\ \text{a.e.},\qquad
        \int_B\det D^2u>0\quad\text{for every disk }B\Subset\Omega .
$$
Write $P=Du$. Fix an interior point $a$ of a compact disk $D\Subset\Omega$ and its slope $p=P(a)$. At least one of the following holds.

1. On a neighborhood of $a$ the graph is convex or concave.
2. The fiber $\{x\in D:P(x)=p\}$ contains a compact connected subset of positive diameter through $a$, and on that subset $u(x)-p\cdot x=u(a)-p\cdot a$.

Also, a fiber cannot contain two straight segments forming a nondegenerate angle at a common endpoint in the interior. This will allow the [dense round pieces](./R940-zero-Gaussian-curvature-has-no-interior-and-nonnegative-open-sets-have-dense-round-pieces.md) to be tested at their boundaries.

## Positive local degree and connected subsets

For an open $V\Subset{\rm int}\,D$ containing a preimage of $p$ and with $p\notin P(\partial V)$, the degree at $p$ is a positive integer. Indeed nearby almost every slope avoids the gradient images of the nondifferentiability and singular derivative sets, by Lipschitz continuity and the area formula. All its preimages are isolated and of local degree one by differentiability with positive determinant. Compactness gives finitely many in $V$. Some of these regular values in any sufficiently small slope ball do have preimages in $V$, by applying the positive-integral assumption and area formula in a small disk about the given preimage. This proves strict positivity, also for arbitrary open subdomains satisfying these conditions.

Suppose the connected component of $a$ in the compact fiber is a singleton. Then arbitrarily small open neighborhoods $V$ of $a$ with the indicated boundary avoidance exist. For example join points of the compact fiber by chains of steps less than $1/n$. Each class is relatively clopen and separated by at least $1/n$ from its complement in the fiber. The decreasing classes of $a$ have connected intersection: separation of the compact intersection into disjoint closed pieces would put all sufficiently late classes in disjoint neighborhoods too far apart for their chains. Thus the classes shrink to $a$. Take small open thickenings of them.

In fact $a$ is isolated in the fiber. Otherwise take successively smaller nested such neighborhoods with closures inside their predecessors, each annular difference containing another preimage. The positive degree on each difference and additivity contradict the finite degree on the first neighborhood.

## The planar gradient index used here

Put $f=u-p\cdot x-\big(u(a)-p\cdot a\big)$. At an isolated critical point of a $C^{1,1}$ planar function the local gradient degree is at most zero if the point is not a local extremum. At a local extremum it is one. We include a proof to cover this regularity.

Choose a small closed round disk about the point with no other critical point. In the nonextremal case choose its radius so the zero level meets the boundary transversely, allowing empty intersection. This is possible by one-dimensional Sard applied to radius on the regular level away from the center, in countably many $C^1$ charts. For a sufficiently small $d>0$ there are no boundary critical values of the restriction in $[-2d,2d]$ and both levels $\pm d$ are regular. In the extremal case choose $d$ with the boundary values strictly above $2d$ for a minimum, changing the sign for a maximum. Sign change preserves degree in dimension two.

The gradient degree equals the difference of Euler characteristics of the disk sublevels at $d$ and $-d$, in that order. To verify this, approximate in $C^1$ by a smooth function with nondegenerate interior critical points, using smoothing and a small generic linear tilt. There are no changes in the two sublevel topologies under sufficiently small approximation: on collars of the two levels the gradient stays nonzero and on the boundary the tangential gradient stays nonzero. Flow along a field increasing the original function there, tangent to the boundary there, and compare each nearby level as a graph along its flow lines. The boundary gradient winding is unchanged. For the approximation all interior critical points lie in the band, by isolation and uniform closeness of gradients and values. The sublevels vary by collars away from critical levels, with no boundary critical point in the band. At an interior nondegenerate critical point the Morse quadratic coordinates add a disk for a minimum, attach a band for a saddle, or cap a boundary circle for a maximum. The changes $1,-1,1$ are exactly the local gradient degrees; simultaneous critical values use disjoint neighborhoods. This proves the formula.

At a nonextremal isolated critical point neither sublevel has a hole: a bounded interior component of the superlevel would supply a local maximum. Every component of either sublevel meets the outer circle, since an interior one would supply a local minimum. On the outer circle each nonempty component of the higher sublevel contains a point of the lower one by absence of boundary critical values in the band. Thus the number of components cannot increase. For these compact planar regions with regular boundary and transverse corners the Euler characteristic is the number of components minus the number of holes. This proves the nonpositive bound. For a minimum the lower sublevel is empty and the upper one has one component and no hole, again by absence of other critical points and the boundary choice. This proves the index assertion.

## A local extremum supplies an actual convex neighborhood

Positive degree therefore implies a strict local extremum at the isolated inverse point. Choose a smaller disk about it with the strict supporting inequality on the boundary, changing sign to obtain a minimum. Slopes near $p$ attain their tilted minimum in its interior. The degree is one, so a.e. such slope has a unique inverse in that disk. In a still smaller disk with gradients in this range, those inverse points are dense by positive curvature integral on every subdisk. Their support inequalities pass to all points, giving convexity there, as in the linked dense-piece argument.

## Heights on a connected fiber

We use the following elementary null-image fact. A scalar $g$ on a bounded subset $E\subset\mathbb R^2$ with
$$
                 |g(x)-g(y)|\le C|x-y|^2
$$
has image of length zero. Extend to the closure. A null subset has null image by covering by disks of arbitrarily small total squared radius. At every area density point $x$ of the closed set, the oscillation on $E\cap B_r(x)$ is $o(r^2)$. Indeed for fixed integer $m$ every point of the disk is within $r/m$ of $E$ for all sufficiently small $r$, by the density bound in $B_{2r}$. Approximate the $m$ equal steps from $x$ to any point of $E$ in the disk by such points of $E$ and sum the squared-step bound to get $9Cr^2/m$. Taking $m$ arbitrarily large proves the claim. For any $\eta>0$ cover the density points by fivefold enlargements of disjoint small disks centered there, chosen with oscillation on the enlarged disk at most $\eta$ times its squared radius. The sum of the squared radii is bounded by the containing area up to a constant. Let $\eta\downarrow0$.

Apply this to $g=u-p\cdot x$ on the fiber by Taylor's inequality. Its image on a connected component is connected and null, hence a point. This proves the second assertion of the alternative.

## No branching by straight segments

If two noncollinear segments belong to a fiber, shorten them to form two sides of a triangle $T$ compactly in the domain. Put $v=u-p\cdot x$ and let $l$ be signed distance to the third side's line. The weak Hessian determinant identity gives
$$
 \int_T l^2\det D^2 v
      =-\tfrac12\int_T \nabla v^{\,T}\operatorname{cof}(D^2 l^2)\nabla v\le0 .
$$
For compact tests the identity follows by integrating the two-dimensional determinant twice by parts, or by smoothing $v$. To use $l^2$ insert cutoffs vanishing within distance $h$ of each side and equal to one beyond $2h$, with derivatives of orders one and two bounded by $C/h,C/h^2$. In the first two side collars $|\nabla v|\le Ch$ since the sides are in the fiber. In the third, $l^2=O(h^2)$ and $\nabla l^2=O(h)$. Thus all cutoff errors are integrals of bounded functions over vanishing area, including the corners. The left side must be positive by full curvature support, a contradiction.
