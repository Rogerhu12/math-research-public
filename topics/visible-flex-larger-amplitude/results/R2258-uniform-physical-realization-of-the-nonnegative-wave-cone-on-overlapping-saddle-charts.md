# R2258. Uniform physical realization of the nonnegative wave cone on overlapping saddle charts

**Theorem (a uniform metric tangent realized by actual closed surfaces).** Let $P_t$ be a movie of immersions of a closed smooth surface $M$, continuous in spatial $C^2$ with uniformly Lipschitz second derivatives in a finite smooth atlas. Use a fixed smooth background norm. Let $\mathcal C_t$ be the uniform closure of physical first variations $J_{P_t}(V)=2\operatorname{sym}(dP_t^T dV)$ plus finite nonnegative sums of the two local covector squares annihilating asymptotic lines, with smooth compactly supported coefficients on $K<0$. Suppose $H_t$ is continuous in the uniform norm, $H_0=0$, and $H_t\in\mathcal C_t$ at every time.

For every $\eta,\rho>0$, for all sufficiently small $\epsilon>0$ there is a movie of actual immersions $Y_t$ continuous in spatial $C^2$ such that $Y_0=P_0$ and
$$
 \|G(Y)-G(P)-\epsilon H\|_\infty\le\eta\epsilon,\qquad
 \|Y-P\|_{C^2}<\rho,\quad
 \|Y-P\|_{C^1}\le C_{\eta,\rho}\sqrt\epsilon,\quad
 \|Y-P\|_{C^0}\le C_{\eta,\rho}\epsilon .
$$
All norms include the full time interval. In particular one can have $o(\epsilon)$ error and $o(1)$ spatial $C^2$ cost by a diagonal choice. If the original movie consists of embeddings, small enough choices keep this property by compactness. No global characteristic coordinates, orientability of the asymptotic lines, or disjointness of the initially proposed positive waves is needed.

The main point is to **choose disjoint wave supports before separating the cone**. Cutting off already fitted overlapping waves could leave an error of order $\epsilon$ along every cut. We use cuts invisible to every equilibrium measure, simultaneously at all times.

### A family of cuts

There is a $C^1$ function $\beta$ of one real variable, $|\beta'|<1/10$, whose derivative is not Lipschitz on any set of positive length. Up to a fixed small positive factor take
$$
 \beta'(y)=\sum_{j\ge1}10^{-j}\sin(2\pi\,10^{j^2}y).
$$
At a density point of such a set use an interval of length $10^{-j^2}$ starting at the point. At least one third of the interval has the $j$th sine differing from its starting value by at least $1/2$, by choosing the opposite sign with magnitude at least $1/2$. The differences of later terms sum to at most $(2/9)10^{-j}$, those of earlier terms to $o(10^{-j})$ by the derivative bound for the finite partial sum. For large $j$ the given set meets this third. The difference quotients there are unbounded, which proves the assertion.

Work in smooth spatial coordinates $(x,y)$. Every graph $x=\beta(y)+b$ inside the strict saddle set has tangent asymptotic only on a set of $y$-measure zero. At such a tangency the finite slope $\beta'$ is one of two distinct local line slopes, using the graph convention $dx/dy$. For the line with finite slope its local continuation is Lipschitz since the second form is Lipschitz and its slope root is simple. Compose with the graph and use a countable local cover. A positive-measure coincidence would contradict the construction. The same holds with the variables interchanged and for arbitrary constant shifts at each time.

### Equilibrium cannot charge these cuts in the saddle set

Fix one time and let $\sigma$ be any finite symmetric contravariant measure annihilating $J_P$. The normal tests give $B:\sigma=0$. On a cut $r=x-\beta(y)-b=0$, its restriction has zero transverse column. Indeed test by $\lambda^{-1}\phi\,\zeta(\lambda r)$ for a compactly supported vector field $\phi$ and a compact smooth scalar $\zeta$ with $\zeta'(0)=1$. These $C^1$ tests are admissible by approximation. Bounded convergence gives $dP\,\sigma\,dr=0$ on the cut and $dP$ is injective. By symmetry the remaining measure there has direction $(\beta',1)^{\otimes2}$. The second-form test kills it except at the exceptional slopes above.

For completeness, those slopes cannot carry the remaining measure. Locally $T^j=P_i\sigma^{ij}$ satisfies $\partial_jT^j=0$, so $T^2=\partial_x Z$ for a locally integrable vector potential $Z$ as in [R2254](R2254-elimination-of-finite-stresses-on-star-shaped-elliptic-caps-with-transverse-parabolic-boundaries.md). For a compact null set $E$ of $y$ values, test against $\phi(x,y)\chi_j(y)$ where $0\le\chi_j\le1$ tend pointwise to its indicator. The derivative in $x$ never hits $\chi_j$, so the integral against $T^2$ tends to zero by local integrability. Thus $T^2$ assigns zero measure to this cylinder, and likewise for all null $y$ sets by regularity. The surviving column on the cut would be $dP(\beta',1)$ times the scalar measure. This is a nonvanishing vector, completing the exclusion. Interchange coordinates for the other cuts.

### Disjoint open sets in material and time

Write $\mathcal U=\{(p,t):K_t(p)<0\}$. Around every point of $\mathcal U$ choose a small spatial rectangle and time interval on which the two null families have separated bounded slopes over a common spatial axis, with strict margins. On a slightly smaller rectangle both characteristic flows can be followed to an initial transverse segment within the larger one. The coordinates can be rotated and the flow interval shortened to ensure this. Inside such a neighborhood use boxes in the three variables
$$
 x-\beta(y),\qquad y-\beta(x),\qquad t+x-\beta(y).
$$
These give a local $C^1$ coordinate system. Intersect with $0\le t\le1$ in the relative topology. Take a countable cover by such open boxes $U_j$ with compact closures inside their flow neighborhoods. Define $W_j=U_j\setminus\bigcup_{i<j}\overline{U_i}$. They are disjoint open sets. The uncovered part of $\mathcal U$ is contained in the countably many box boundaries. At **every** time each of these boundaries consists of subsets of the cuts just considered. There is no full spatial face at a time subdivision.

At fixed $t$ restrict all positive waves to have compact support in individual slices $W_j(t)$. This restricted cone has the same uniform closure as before. In fact a polar measure annihilates all physical first variations. In each open slice the local nonnegative tests force both covector contractions to be nonpositive as measures, also if only squares of smooth amplitudes are tested. The omitted cuts have zero measure. This gives the same two inequalities on every local saddle chart, hence the same polar as for the original cone. Equality of the closures follows by separation.

Choose a finite approximation at each time within $\eta/8$. Extend its fields and amplitudes to a short time neighborhood, keeping their compact wave supports in the same $W_j$. The dyads continue by their distinct lines. The approximation then costs at most $\eta/4$. Take zero fields on an initial neighborhood using $H_0=0$. A finite time partition with compact relative supports now gives a single continuous physical field $V$ smooth in space and finitely many nonnegative dyad coefficients supported on compact subsets of the disjoint $W_j$. Take $V$ and all coefficients zero near time zero. In each box collect the contributions to each of its two families before passing to physical waves.

### Physical realization

Use the phase construction of [R2250](R2250-signed-physical-metric-correction-on-a-closed-saddle-annulus.md) locally in each retained flow rectangle. The two phases $u,v$ are the initial transverse coordinates of the integral curves, here real-valued. For smooth data the two prescribed nonnegative coefficients in the coframe $du,dv$ can be approximated uniformly by squares of smooth amplitudes supported in the same open set. For Lipschitz second form, the following order of choices avoids any dependence on derivatives of the original flow with respect to its initial labels.

Write the collected wave tensors in **unit** background covector squares with continuous nonnegative coefficients. Approximate the square roots uniformly by smooth functions with compact relative support in the respective $W_j$, zero near the initial time. Spend at most $\eta/4$ in the metric norm on these approximations. Choose $h=\sqrt\epsilon/c$ with $c>0$ small and fixed. Smooth the second form in space at scale $\delta=\sqrt h$ on the larger rectangles before constructing the phases. The unit squares of $du,dv$ differ from the prescribed ones by $O(\delta)$ because the null directions are separated. The phase coframes and their inverses are uniformly bounded, with derivatives of orders one and two bounded by $C\delta^{-1}, C\delta^{-2}$ by the scalar flow estimates in R2250. Divide the smooth approximate square roots by $|du|,|dv|$ respectively and multiply by $c$ to get the two R2238 amplitudes. The off-diagonal entry of the smoothed form in this coframe stays away from zero. Choose $c$ to give the strict inverse denominator in all the finitely many boxes.

Add the [R2238](R2238-two-interacting-asymptotic-waves-with-a-pointwise-gram-identity.md) position increments to $P$, using the R2250 smoothing of normal and dual tangent at scale $h$, with no slow normal height. Extend by zero off each compact support. At every point of space and time at most one box contributes. By R2250 the metric change equals $\epsilon$ times the fitted wave tensor up to the approximation just allowed and $O_c(h^2\delta+h^3/\delta)$. The second-jet change is at most $C c+o_c(1)$. Also add $\epsilon V$. Its cross term with the waves is $O_c(\epsilon h)$ and its square is $O(\epsilon^2)$. Thus the first variation adds exactly the required linear contribution to leading order. First choose $c$ for the $C^2$ cost, then $\epsilon$ for the remaining errors. The construction preserves the entire initial map exactly and gives the stated bounds.

In particular under the hypotheses of [R2357](R2357-nonnegative-physical-wave-loads-on-complete-saddle-bands-and-at-convex-projected-ends.md), with the regularity here, every continuous $H$ vanishing initially is physically attainable to first order in the metric norm. For $H=G(P_0)-G(P_t)$ this gives genuine uniform descent whenever the original maximum is positive. No lower bound on the allowable $\epsilon$ in terms only of that maximum is proved, nor does the construction give compactness of a repeated iteration.
