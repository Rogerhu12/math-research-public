# Unequal interior and exterior tangent balls give distinct curvature bounds on the same mixed-cell level

Let X be a prescribed oriented surface patch, with normal n. Choose positive radii R and U, set A={X−Rn} together with any free interior sites, and set B={X+Un}. Assume every a∈A and b∈B has |a−b|≥R+U. All sites of A are contained in a compact set. Put c=R/(R+U) and define

    H(x)=min_μ {|x−m|²+cV},   m=∫a dμ,   V=∫|a−m|² dμ,
    F(x)=(H(x)−R²)/(2R).

Minimization is over probability measures on A. At fixed x this is a convex problem in the probability weights since 1−c>0. Its minimizing mean m is unique by strict convexity in m. The dual expression is

    H(x)=max_y [c dist(y,A)²−c|x−y|²/(1−c)].

Indeed the expression at any y is bounded above by |x−m|²+cV for every feasible measure. At a minimizing measure, first variation against each site puts its full support on the nearest-site sphere at y=(x−(1−c)m)/c, giving equality.

For p on the prescribed patch take a=p−Rn, b=p+Un. The singleton a gives H(p)≤R². The choice y=b in the dual gives the opposite inequality by separation. Therefore F(p)=0, ∇F(p)=n. This calculation works pointwise on a continuous prescribed patch, including its whole open collar when the separation hypotheses hold for it.

On a Delaunay simplex with affine projection Π on its vector span, x=(1−c)m+c y. The two components move in complementary primal and dual directions. Differentiating gives

    D²F=(I−Π)/R−Π/U.

This also gives global semiconvex and semiconcave constants 1/U and 1/R, by the dual and primal variational representations, without assuming a generic triangulation. At a regular zero p let v=R|∇F(p)|. The open balls of radii v and (U/R)v tangent at p are on the F<0 and F>0 sides respectively. This follows by the corresponding global quadratic Taylor inequalities. Consequently

    reach({F=0}) ≥ min(1,U/R) sqrt(R²−c Vmax),

where Vmax bounds the variance of every active minimizing mean at every zero. For a compact body K={F≤0}, each singleton ball belongs to K, while K is contained in conv(A)+R times the unit ball since cV≥0. Thus diam K=diam A+2R.

For a finite mixed simplex, write α=|a−y|² for its dual nearest-site radius squared. Its material variance ranges between 0 and M, the largest variance on that primal simplex. Since |y−m|²=α−V, the value of H is c²α+c(1−c)V. The active interval of V at a zero is therefore the intersection of [0,M] and

    [(R²−c²α_max)/(c(1−c)), (R²−c²α_min)/(c(1−c))].

This yields a complete finite test across all simplex dimensions and both signs. A numerically evaluated maximum gives a candidate lower bound. To obtain a strict upper obstruction from this dissection, one must exhibit a real open zero patch with a sufficiently large actual curvature, or a separate pair violating a required ball condition. For c=1/2 the two eigenvalues of the ambient Hessian have opposite sign and equal magnitude. At least one of their eigenspaces has dimension two on every open three-dimensional mixed cell. Its intersection with the world tangent plane then realizes absolute normal curvature 1/(R|∇F|) wherever the level is regular. At unequal radii, the two signed curvature scales differ.

For a computable primal measure and any trial dual y, their objective difference bounds (1−c)|m−m_*|², where m_* is exact. In particular an inherited numerical positional error bound based on sqrt(2 gap) remains conservative for c≤1/2. All candidate shape changes must recheck both hard-ball families, D, material motion and actual initial routes. Compared to [the equal-radius envelope](R940-opposite-tangent-balls-determine-a-bounded-Wells-envelope-with-an-exact-diameter-and-a-global-variance-thickness-test.md), changing c also changes the entire implicit surface and its metric.
