# R2922. A fixed number of independent times suffices for a shared physical initial surface and a full refinement chain

**A sufficient system with a time count independent of the moving dimensions for the convex constraints.** Use a finite list of physical resolutions on the R2151 material sphere. Let $x$ in a compact convex subset of $\mathbb R^m$ select an affine initial position $X(x)$. At each resolution $j$ and time $t$ take actual positions $Y_j(t,x,y)$ affine in $(x,y)$ and continuous in spatial $C^2$, where $y$ ranges over a fixed compact convex body for that resolution. Require $Y_j(0,x,y)=X(x)$ identically. The Cartesian basis can incorporate position corrections of the type in R2798. Choose decreasing tolerances $a_j<10^{-6}$ ending below $10^{-11}$.

Use the following **closed convex constraints**, with continuous data. Use R2910 for both signs with tolerance $a_j$, at every point. Use the quadratic forms themselves so no choice of continuous eigenbasis is necessary. With $P=P(t)$ from R2151, also require
$$
 |Y-P|\le .00038,\qquad |d(Y-P)v|\le .034|dPv|.
$$
Write $n=n_P$, $\Pi=I-nn^T$, $H=(\nabla dY)(v,v)$ for a prescribed material connection. Choose fixed continuous target vectors $c(t,p,v)$, for example $dPv$. Impose
$$
 |n\cdot H|+.034|\Pi H|\le 3.0235(2c\cdot dYv-|c|^2).
$$
Use all unit directions of a fixed background metric. For each nonfinal resolution at one selected time and direction impose a witness of error $b_j$ with $a_{j+1}<b_j<a_j$. For example with fixed vector $w$ impose either
$$
 2w\cdot dYv-|w|^2\ge(1+b_j)|dXv|^2,\quad\text{or}\quad
 |dYv|^2\le(1-b_j)(2w\cdot dXv-|w|^2).
$$
Choose the sign in advance.

Suppose that for **each set of at most $m+1$ times** these problems are feasible with a single shared $x$ for that set, including all resolutions but independent local variables at each time. The conclusion is unchanged if only a dense set containing zero and the witness times is tested. Then one physical initial surface and continuous movies exist with all the claimed error thresholds, strictly decreasing actual peaks, full geometry and the endpoint amplitude bounds below. This is a reduction. It does not assert feasibility of the particular dictionaries now being computed.

**Proof.** Intersect the problems of all resolutions at each tested time and project onto $x$. These are compact convex sets. If finitely many have empty intersection take a minimal such family. For each member pick a point in all the others. More than $m+1$ points admit an affine dependence, giving one point as two convex combinations on disjoint index subsets. For every member one combination avoids its own index, a contradiction. Compactness gives a single $x$ for all times. This part is an equivalence for the static constraints.

Select successively finer time meshes in the dense set with all witness times included. Choose any feasible coefficients at their vertices. Interpolate coefficients linearly. All continuous constraints hold with a uniform $o(1)$ relaxation by compactness and convexity at the evaluation time, comparing both endpoint choices separately with their tests. The isolated witnesses remain exact. Injectivity of the differential follows from the .034 bound with slack for small relaxations. Thus the initial metric is uniformly positive and the true relative errors are at most $a_j+o(1)$. Each witness gives a true lower bound by the tangent inequality for a squared norm. A sufficiently fine choice retains every strict drop and both final thresholds. Time meshes can be nested and refined further at each successive spatial resolution.

The normal of $Y$ has tangential projection relative to $P$ of norm at most $.034+o(1)$, by testing it against $dPv$. Normal contraction of $H$ removes the connection term. The last geometric constraint therefore bounds absolute principal curvature by $3.0235+o(1)$. The R2694 homotopy applies since the differential stays injective and the normal displacement stays below $.0341$, preserving the positive support surplus there. Hence the images are embedded, and reach is bounded below by the minimum of $.3308$ and $1/(3.0235+o(1))$. The initial diameter is at most $3.30655+.00076+o(1)$ by R2151, so this exceeds one tenth of it. The two displacements exceed $.66289,.06459$ by the same comparison. This also proves strong spatial $C^2$ continuity by the finite position representation.
