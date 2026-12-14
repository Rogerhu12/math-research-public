# At every shrinking scale up to the tube, a whole family of material lines must become straight

**Proved.** Let $g$ be a continuous positive metric on a compact surface, and $Y_j$ be $C^2$ embeddings with
$$
          (1-\epsilon_j)g\le Y_j^*e\le(1+\epsilon_j)g,\qquad
          \epsilon_j\to0,\qquad \operatorname{reach}(Y_j)\ge r_j>0 .
$$
The poses may be chosen at arbitrary times, even from different movies. Take arbitrary material centers $p_j$, and any scales $l_j\downarrow0$ with $l_j/r_j\le C<\infty$. In a fixed chart containing the centers in its interior compactly, let $E_j$ be linear $g(p_j)$-orthonormal frames. Write
$$
              U_j(z)=\frac{Y_j(p_j+l_j E_j z)-Y_j(p_j)}{l_j}.
$$
Every subsequence has a further subsequence converging locally uniformly and in $W^{1,2}_{\rm loc}$ on the **entire plane** to
$$
            U(sa+tb)=s e+\gamma(t),                                \tag{1}
$$
where $(a,b)$ is an orthonormal basis, $e$ a fixed spatial unit vector, and $\gamma$ a unit speed $C^{1,1}$ plane curve perpendicular to $e$. The normals converge locally uniformly. In particular on each fixed bounded window there are parallel material lines with a **common** unit image direction on which all increments have additive error $o(l_j)$, uniformly in the line and the two endpoints in the window. In this assertion one can choose both directions for each $j$, without taking a subsequence. The conclusion includes affine limits.

There are two consequences for the [fixed middle and short movie](./R940-exact-C1-motions-with-arbitrarily-little-chord-contraction-on-all-scales.md).

* At a pose and material point where $Z_0^*e<g$ strictly in both directions, any fixed-metric refinement with $\|Y_j-Z_0\|_\infty\le\tau_j\to0$ must have $r_j=o(\tau_j)$. In particular, choosing ever smaller position tolerances for the original short movie while driving the error to zero cannot give the tube. The assertion also holds with the bound imposed just on a fixed neighborhood of that point.
* More locally, put $A_j=DZ_0(p_j)E_j$ at the chosen times, and take a subsequence with $A_j\to A$. If on some neighborhood of fixed size the changes from $Z_0$ are bounded by $O(l_j)$ after subtraction of a translation, then necessarily $Aa=e$. Even if the unchanged direction was unspecified, one singular value of $A$ must be one. If the other is strictly smaller the ruling direction is thereby prescribed. If both are one, bounded drift alone permits a transverse curve at bounded distance from a straight line of speed one. The additional lower chord bound $|Y_j(q)-Y_j(p)|\ge(1-o(1))|Z_0(q)-Z_0(p)|$ forces affinity in that case.

## Proof in the original material coordinates

The rescaled metric tends uniformly on compact sets to the identity, so the maps are locally equi-Lipschitz and tend on a subsequence to a 1-Lipschitz map $U$. Their intrinsic distances between any two bounded arguments $x,y$ tend to $|x-y|$. Indeed the straight segment gives the upper bound. A minimizing path cannot leave a sufficiently large fixed rescaled ball by uniform metric comparison there. Thus the matching lower bound follows in that ball. Normals also have bounded local Lipschitz constants by the curvature bound and the first derivative bound.

For $C>0$ and $|x-y|<1/(2C)$, one has
$$
        \frac2C\sin(C|x-y|/2)\le|U(x)-U(y)|\le |x-y|.
$$
In fact a unit speed shortest path has ambient acceleration bounded by $C$ after rescaling, so its velocity projected onto the midpoint velocity is at least the cosine of $C$ times distance along the path from the midpoint. Integrate and take the limit. One can always increase $C$ to be positive. The same argument works for $C^2$ surfaces since the intrinsic minimizer in a regular chart satisfies the geodesic equation with continuous coefficients by the Euler equation for energy.

For $P=U(z+h)-U(z)$ and $Q=U(z)-U(z-h)$ this gives
$$
 |P-Q|^2=2|P|^2+2|Q|^2-|P+Q|^2
 \le4|h|^2-4C^{-2}\sin^2(C|h|)=O(C^2|h|^4).
$$
Mollify in $z$ and take second differences along every unit direction. The resulting smooth maps have uniformly bounded Hessian, hence $U$ is $C^{1,1}$, and the small-distance bounds give pointwise isometry. The rescaled derivatives converge weakly in $L^2$ on every bounded disk and their squared norms converge in integral to the squared norm of $DU$, proving strong convergence. This identifies the locally uniform normal limit after fixing orientation.

Apply the flat developability theorem as stated by Robert L. Jerrard and Mohammad Reza Pakzad, [Sobolev spaces of isometric immersions of arbitrary dimension and codimension](https://arxiv.org/pdf/1405.4765), 2014 preprint, Theorem 1, p. 2, to expanding disks. At every point where $DU$ is not locally constant there is an entire line on which it is constant, by uniqueness on nested disks. Such a line cannot meet a locally affine open disk: all sufficiently small parallel translates need not a priori be rulings, but approaching the given point by points with different $DU$, their ruling lines converge to the original line by compactness and uniqueness. To detail the choice, in an arbitrarily small neighborhood join the point to one with different derivative by a segment. By continuity an interval of derivative values in some scalar component occurs. Only countably many can be the values on locally constant open sets. Thus the approaching points can be taken nonflat. Their lines entering the same affine disk would have its same derivative, a contradiction. Hence two nonparallel such lines cannot exist: their intersection would be nonflat and violate uniqueness. All nonflat lines are parallel, and their complement is a union of parallel open strips or half-planes, on each of which $DU$ is constant. In the entirely flat case take any direction. Integration in the common direction gives $U(sa+tb)=s e(t)+\gamma(t)$. The 1-Lipschitz bound for arbitrarily large $s$ forces $e(t)$ independent of $t$. This proves (1). A subsequence contradiction gives the asserted uniform increment test.

The bounded drift hypothesis implies $|U(z)-Az|$ is bounded for all $z$, by first taking limits on each fixed disk with the same drift constant. Applying (1) on the ruling gives $Aa=e$. Under the extra lower chord hypothesis with $A$ isometric the limit preserves every chord and is affine. Taking $l_j=\tau_j$ on any subsequence with $r_j\ge c\tau_j$ proves the first consequence. For the actual short input strictness away from the middle is given by its construction. This argument uses no prior control of second **material** derivatives or derivatives of the Gram error.
