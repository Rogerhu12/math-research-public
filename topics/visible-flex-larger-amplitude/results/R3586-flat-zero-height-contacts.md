# R3586. Flat contacts of zero support height need no size test

Here is a further sufficient condition for R3414's second version on B or R2151. Keep compactness, margins, symmetry and one continuous marked line of each sign on its closed projection, with distinct lines at double points. Let $Z$ be the finite arc and vertex set of R3274. For each limiting embedding allow a compact set $E\subset Z$ contained in chamber interiors and disjoint from the finite vertices. Require
$$
 II_X=0,\qquad H_C=(X-p_C)\cdot N=0\quad\hbox{on }E .
$$
Require strict positive support height on the double projection outside $E$. Outside $E$ retain R3406's countability condition for the flat tangential marked exceptions. Then uniform relative descent for sufficiently small positive error follows as in R3242. No size or direction modulus test on $E$ is needed, and its stress mass may be positive.

The result is a conditional limiting descent criterion. It gives neither the starting threshold nor preservation of compactness by the actual numerical corrections.

## A collar whose entire cost vanishes

Use the alleged equilibrium, potential $Y$ and total mass $\mu$ of R3370. On fixed coordinate boxes $Y$ is bounded, $|dY|\le C\mu$ and $\mu(B_r)\le Cr$. The world vectors of $dY$ are surface tangent. Around each point choose the common cone and scalar functional $b$ of R3370, after shrinking once, so the directional derivatives of $bY$ in that cone dominate $|dY|$. A finite choice suffices on $E$.

Write $B=X-p_C$. For $e\in E$, set $n_e=N(e)$. Uniform continuity of $dN$, its vanishing on $E$ and $H_C(e)=0$ give, on every fixed multiple of a radius-$h$ ball about $e$,
$$
 |N-n_e|=o(h),\qquad |B\cdot n_e|=o(h),\qquad
 |n_e\cdot dY|\le o(h)\,\mu .                       \tag{1}
$$
All little-oh bounds are uniform in $e$. The second estimate follows by integrating $n_e\cdot dX$ from $e$. A fixed larger ball remains in the chosen box.

For ordinary positive convolutions at radii $0<s\le h$, (1) and the cone give
$$
 |n_e\cdot(Y_s-Y_h)|=o(h)                           \tag{2}
$$
throughout the smaller ball. To justify the estimate even at BV jumps, choose $\eta(h)=o(h)$ large enough that both $\eta bY+n_e\cdot Y$ and $\eta bY-n_e\cdot Y$ are nondecreasing along the smaller common cone. Their derivative inequalities hold as measures by (1). On a box of diameter $O(h)$, use common earlier and later cone points in a fixed larger box. Monotonicity bounds the oscillation of $n_e\cdot Y$ by $C\eta$ times the oscillation of $bY$, which is uniformly bounded. Convolution preserves these bounds for almost-everywhere representatives. This proves (2) uniformly for every $s\le h$.

Take $0\le\chi_h\le1$, equal to one near $E$, supported within distance $2h$ of $E$, with slope at most $C/h$. Multiply by any fixed smooth box weight. With $\mu_h$ the positive scalar convolution, (1) gives pointwise
$$
 |B\cdot(dY_h\times dY_h)|\le o(h)\,\mu_h^2 .
$$
Since $\|\mu_h\|_\infty\le C/h$ and $\int\mu_h\le C\mu(S^2)$, its weighted integral is $o(1)$.

Compare radii $s$ and $h$ by Stokes with the primitive
$$
 (Y_s-Y_h)\times(dY_s+dY_h).
$$
At every point of the collar choose a nearest $e\in E$. Both differences and derivatives have normal components bounded by (1) and (2). Hence
$$
 \big|B\cdot[(Y_s-Y_h)\times(dY_s+dY_h)]\big|
 \le o(h)(\mu_s+\mu_h).
$$
The term with $d\chi_h$ is $o(1)$ after integration, uniformly in $s\le h$. Terms with the fixed box derivative have smaller bounds. For the derivative on $B$, use $dB=dX$, $|Y_s-Y_h|\le C$ and the usual equilibrium commutator
$$
 |dX\times dY_r|\le Cr\mu_r .
$$
Their integrated cost is $O(h)$. Thus ordinary averages have
$$
 \lim_{h\downarrow0}\ \sup_{0<s\le h}
 \left|\int\chi_h B\cdot(dY_s\times dY_s)\right|=0 . \tag{3}
$$

For fixed $h$, replace these local averages by the global rotational ones using R3382 (2). That comparison uses independence, linear growth and the equilibrium, and needs no support inequality. Use a fixed finite partition on the boxes, then let $s$ tend to zero before $h$. This proves the same vanishing collar cost for the chamber sum. All estimates used total mass and uniform little-oh bounds. No sum over $h$-balls and no hypothesis $\mu(E)=0$ occur.

## Completing the descent argument

Fix a compact test set off $Z$ and choose the collars away from it. Outside a fixed collar of $E$, the compact flat tangency exception is covered by the countable point argument of R3406. Handle transverse flat contacts and nonflat tangencies there by the same strip estimates, with strict support on the relevant double set. Use the R3382 complementary sign test and (3), sending its point and strip errors to zero first. Finally shrink the $E$ collar. The mixed ball product vanishes on the fixed test set.

Apply R3414's local splitting lemma off $Z$. The two signs are separately closed there. It remains to exclude common divergence on $Z$, without asserting that either mass vanishes on $E$. This is exactly the arc part of R3274. Separate closure on the two open sides gives mixtures of straight segments. Their transverse endpoints have zero arc length by the fixed metric's intrinsic resultant. On the arc the signed equation forces each mass to be tangent. At a double support point one marked line is transverse. The tangential mass is absolutely continuous in arc length by the monotone projection estimate, whereas the transverse endpoint measure is singular. Testing with the surface conormal makes their common divergence zero. This uses distinctness as in R3414 and covers $E$ itself. The finite vertex argument is unchanged. Testing a separately closed positive stress against $X$ gives the contradiction. R3242 supplies the uniform conclusion over the specified compact class.
