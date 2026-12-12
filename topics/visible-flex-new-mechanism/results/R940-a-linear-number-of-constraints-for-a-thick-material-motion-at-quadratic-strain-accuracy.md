# A linear number of constraints for a thick material motion at quadratic strain accuracy

**Proved.** Fix a smooth closed connected material surface with a positive $C^{1,1}$ metric $g$, and a tube radius $R>0$. For all sufficiently small $h$ we give a position test with $\asymp h^{-2}$ three-dimensional points and $O(h^{-2})$ scalar inequalities per pose. It produces a closed $C^2$ embedding with
$$
  \|F^*e-g\|_{g,\mathrm{op}}\le Ch^2,\qquad
  \operatorname{reach}F\ge R-Ch,\qquad
  \sup_i |F(p_i)-x_i|\le Ch^2,\qquad \|DF\|+\|D^2F\|\le C.       \tag{1}
$$
The linear reconstruction preserves translations and maps continuous point motions to continuous motions in spatial $C^2$. Constants are uniform in the arrays. True $C^2$ isometric motions continuous in that topology with strict reach margin above $R$ pass the test by direct evaluation for every sufficiently small $h$. Thus the local constraints added to the [all-pairs construction](./R940-constructing-a-thick-C2-motion-from-finite-three-dimensional-distance-inequalities-with-no-derivative-data.md) allow much coarser sampling and few nonlocal distances without excluding such a solution.

## Data and inequalities

Use finitely many fixed smooth coordinate squares with enlarged squares and a subordinate smooth nonnegative partition of unity supported strictly inside. In each take the square lattice of step $h$ on the original square plus a collar of at least ten cells; distinct charts can have distinct labels over the same point. Add cells if necessary so the supports are covered with room to spare. Only lattice points within this finite system are used. Write $p_i$ for the material point and $x_i$ for its unknown position.

* For all pairs with $d_g(p_i,p_j)\le Kh$ impose
$$
       \big||x_i-x_j|^2-d_g(p_i,p_j)^2\big|\le B h^4 .             \tag{2}
$$
Take $K$ large enough for all the stencils in the same ball used below. This constant depends only on the atlas and metric. One may take $B>K^4/(12 R^2)$ for direct evaluation of exact motions. Larger fixed $B$ works as well.
* Take a subset forming a $C_0\sqrt h$-net with $O(h^{-1})$ points, for example by subsampling each chart at stride $\lfloor h^{-1/2}\rfloor$. On its pairs with $d=d_g(p_i,p_j)\ge\pi R/2$ impose
$$
 |x_i-x_j|\ge c_R(d)-B h,\qquad
 c_R(d)=2R\sin(\min\{d/(2R),\pi/2\}).                               \tag{3}
$$
* In each chart let $Z$ be the tensor product centered cardinal cubic B-spline **sum with coefficients $x_i$**, knot spacing $h$. For each grid cell meeting the support take the unit normal $n$ to the plane of the three coefficients at its lower left corner $c$ and the positive unit grid steps from $c$ in the two coordinates. It exists by (2) for small $h$. Write the matrix of vector polynomials $(\partial_{ab}Z)$ on this cell in Bernstein form of common bidegree $(3,3)$, with derivatives in the original chart coordinates. For every one of its sixteen matrix coefficients $H$ require
$$
                 -g(c)/R\ \le n\cdot H\le\ g(c)/R .               \tag{4}
$$
The signs of chart normals are immaterial. All local tests cost bounded work per point since any fixed multiple of an $h$-ball has bounded lattice count in each chart. All coarse pairs together cost $O(h^{-2})$. Each inequality has bounded arity and is semialgebraic with fixed real constants; the positive normalizing length can also be introduced as an auxiliary variable.

## Reconstruction

For definiteness, take the centered cubic to be the fourfold convolution of the indicator of $[-1/2,1/2]$ with itself. Its integer translates at argument $u$ sum to one, their first moment in the label $i$ equals $u$, and the centered second moment is $1/3$. Indeed on $[0,1]$ the weights of labels $-1,0,1,2$ are
$$
 \tfrac16\big((1-u)^3,\ 4-6u^2+3u^3,\ 1+3u+3u^2-3u^3,\ u^3\big).
$$
Consequently rescaled sums reproduce affine functions and reproduce quadratics up to a constant of order $h^2$. Their derivative weights of order $j\le2$ have absolute sum $O(h^{-j})$. Denote the partition average of the chart sums by $F$.

At a material point $p$ choose coordinates $z$ centered at $p$ making $g=I+O(|z|^2)$ as in the all-pairs proof. Take the three labels at one contributing cell as above. Include every coefficient of every chart sum contributing at $p$ and any label over $p$. All labels lie within a fixed multiple of $h$ of $p$, so all pair comparisons hold for our choice of $K$. Boundaries of cells use either adjacent formula. Chart changes and the quadratic normalization have uniformly bounded derivatives of every needed order. In these coordinates all squared image distances between the labels differ from the Euclidean coordinate squares by $O(h^4)$ by (2) and the metric estimate.

The two anchor differences in $z$ have singular values comparable to $h$. The linear map from these differences to their two image differences has Gram $I+O(h^2)$. Its polar factor gives an isometry $A:\mathbb R^2\to\mathbb R^3$. Subtracting squared distances to the three anchors and solving the two-by-two system now gives, for a single translation $b$ and common perpendicular $\nu$,
$$
                  x_i=b+A z_i+A\,O(h^3)+\nu\,O(h^2).               \tag{5}
$$
In fact the projected components have errors $O(h^4)/h$ and the remaining squared length is $O(h^4)$. In the same chart the two differences of an anchor triple give a normal equal to $\pm\nu+O(h)$.

In every chart Taylor expansion of the smooth coordinate function $z$ through degree two and the three moment identities give value error $O(h^2)$, first derivative error $O(h^2)$ and bounded second derivatives for its sum. Use these estimates in (5). At $p$ every contributing $Z$ has value $b+O(h^2)$, differential $A\,dz+A\,O(h^2)+\nu\,O(h)$ and bounded second derivatives. Derivatives of the partition multiply differences, so these statements hold for $F$ too. This proves (1) except for the tube and embedding. In particular it gives an immersion with a common second derivative bound. The construction works with overlapping charts even when none of their grid points coincide.

A unit normal of $F$ at $p$ differs up to sign by $O(h)$ from each cell normal. By (4), convexity of the matrix interval, the bound on second derivatives and $g(c)=g(p)+O(h)$ in the contributing chart, the normal component of the second derivative of $Z$ in any $g(p)$-unit direction has absolute value at most $1/R+O(h)$. Under a change of coordinates its extra term is a first derivative of $Z$ on a bounded vector; this has component $O(h)$ along the chosen normal. Partition derivatives again contribute at most $O(h)$. Thus the principal curvatures for the actual first form are at most $1/R+O(h)$ in absolute value.

## Why the square-root net suffices for the whole tube

Put $r=R-C_1h>0$ so that the curvature bound is $1/r$. Use intrinsic distance $u$ on the material surface for the induced metric, before assuming embedding. For $u\le\pi r$ a unit-speed minimizing geodesic in the immersion has tangent turning at rate at most $1/r$. Integrating its projection on the midpoint tangent gives chord at least $2r\sin(u/(2r))$. This comparison needs no uniqueness of geodesics.

If the compact pair set $u\ge\pi r$ is nonempty, minimize squared chord on it. A minimizer on the boundary has chord at least $2r$. At an interior minimizer $(p,q)$ the first derivatives of squared chord vanish in **both** variables. All second derivatives are uniformly bounded by the local bounds above and the diameter bound obtained by integrating $dF$ on $M$. Choose coarse net points $p_i,p_j$ within $C_0\sqrt h$ of $p,q$. It follows that
$$
 |F(p)-F(q)|^2\ge |F(p_i)-F(p_j)|^2-O(h)
                 \ge |x_i-x_j|^2-O(h).
$$
Here $d_g(p_i,p_j)\ge\pi R-O(\sqrt h)$ by the first form comparison and $u\ge\pi r$. Thus (3) applies and $c_R(d_g(p_i,p_j))\ge2R-O(h)$ by the zero derivative at the threshold. These **two** quadratic gains give chord at least $2R-O(h)$ even on the coarse net. This also rules out coincidences, proving embedding by compactness.

For two distinct nearest points of a common center at distance $\rho$, chord at most $2\rho$ settles the case $u\ge\pi r$. In the short case let the chord be $q>0$. Radial projection of the joining path onto the sphere of radius $\rho$ about that center does not increase length, so
$$
                   2\rho\arcsin(q/(2\rho))\le u
                      \le 2r\arcsin(q/(2r)).
$$
The right side uses the short chord bound; if $q>2r$ the claim already follows. The arc function is strictly decreasing in the radius, hence $\rho\ge r$. This completes (1).

## Necessity with margin and passage to chains

For a true $C^2$ isometric motion of reach strictly above $R$ with uniform margin, use the point values themselves. The distance bounds $c_R(d)\le q\le d$ follow from Jean-Daniel Boissonnat, André Lieutier and Mathijs Wintraecken, [The reach, metric distortion, geodesic convexity and the variation of tangent spaces](https://doi.org/10.1007/s41468-019-00029-8) (2019), Theorem 1. They give (2) and (3), including the claimed choice of $B$ by $d^2-c_R(d)^2\le d^4/(12R^2)$ at small $d$. For (4) take the true quadratic Taylor polynomial at the cell corner. Its Hessian is reproduced exactly. The remaining $o(h^2)$ errors at the finitely many coefficients give $o(1)$ in every Hessian Bernstein coefficient since this is a fixed linear operation after multiplication by $h^2$. The plane normals converge uniformly as well. The strict curvature margin gives (4); all estimates are uniform in time by compactness in $C^2$.

A finite chain of arrays passing the tests with corresponding positions at consecutive vertices within $h^3$ also suffices. Along its straight edges squared distances in (2) change by $O(h^4)$ and (3) has extra loss $O(h^3)$. The cell normal changes by $O(h^2)$ and all Hessian coefficients by $O(h)$, since after multiplication by $h^2$ they are fixed linear combinations of a bounded number of positions. The coefficients at a vertex are bounded by (5) and affine reproduction applied after the chart change. Thus (4) holds along the edges with extra $O(h)$, which the proof already allows.

This is a reduction of the required spatial test size at fixed material geometry. It does not supply the requisite arrays on the presently computed oval spheres.