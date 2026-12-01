# Removing anisotropy before applying a spatial conformal map

Let $X$ be a given immersed material body and $g$ its prescribed positive material tensor. This construction uses an invertible linear map before the special conformal motion of [the ordered-contact result](R935-an-ambient-conformal-identity-for-all-ordered-reach-contacts-and-two-moving-shells.md). The order allows two different scalar problems to be solved on one actual spatial body. All assertions about uncut conformal images below require the indicated points to use the same pole-free map. The globally regular cutoff of the earlier result remains available for a genuine complete trial.

## The least anisotropy among all common spatial linear maps

In a $g$-orthonormal frame put the two spatial tangent vectors in the rows of $A$. For $P=L^\top L>0$ the relative Gram matrix on $LX$ is $H=A P A^\top$. At a point, multiplying $H$ by an arbitrary positive scalar cannot lower the relative spectral error below
$$
 \gamma(H)=\frac{\sqrt{(H_{11}-H_{22})^2+4H_{12}^2}}{H_{11}+H_{22}}.
$$
Indeed, if $\lambda_-,\lambda_+$ are its eigenvalues, the best scaling factor makes the signed errors equal in magnitude and opposite in sign. Hence, for a fixed $\gamma$, the exact constraint $\gamma(H)\le\gamma$ at every point is one second-order cone per point:
$$
 \|(H_{11}-H_{22},2H_{12})\|_2\le\gamma\,\operatorname{tr}H.
$$
Every entry is linear in the same $P$. One may normalize $\operatorname{tr}P=3$, with any chosen positive eigenvalue bounds imposed as search bounds. The positive square root gives a real spatial map. This determines the best possible anisotropy within the selected linear class even when an arbitrary pointwise scale is permitted. The next step accounts for the additional requirement that all those scales come from one Euclidean conformal map.

## The exact scalar window and the Euclidean realization condition

Fix $P$ and the points $x=LX$. The straight image of the old tangent plane gives the new normal $n=L^{-\top}n_X/|L^{-\top}n_X|$. An ordered signed normal ratio on $x$ is
$$
 B_L=\frac{2 n_X\cdot (Y-X)}
 {|L^{-\top}n_X|\,(Y-X)^\top P(Y-X)}.
$$
The two signed curvatures and both target extrema at each source may therefore be computed on the actual linear image. For a later special conformal transformation, write $u(x)=a+2b\cdot x+c|x|^2$. A target error $\eta<1$ requires and suffices for the *actual* three relative Gram entries in spectral norm at the selected point that
$$
 \sqrt{\lambda_+/(1+\eta)}\le u(x)\le\sqrt{\lambda_-/(1-\eta)} .
$$
Here and below $u>0$ at the observations. For fixed radius $\tau$ the two-sided local curvature and global signed chord tests become $|u B_L+2(b+cx)\cdot n|\le1/\tau$, with $B_L$ running through the signed curvature values and contact extrema. These constraints are affine in $(a,b,c)$. The moving initial-diameter variant is the joint cone in §4 of the referenced result.

For $a>0$ the scalar field is realized by the stated Euclidean special conformal map exactly when
$$
 h(a,b,c)=c-\frac{|b|^2}{a}=0.
$$
Indeed its parameter is $w=b/a$ and its scale is $s=1/a$. When using the globally regular cutoff from the ordered-contact paper, impose $\|b\|\le w_* a$ for a fixed $w_*<9/50$; the three pairs of linear inequalities $|b_i|\le w_*a/\sqrt3$ suffice. If the coordinate radius is normalized by a fixed $h_0>0$, use $\|b\|\le (w_*/h_0)a$ and apply the cutoff to $x/h_0$. For the resulting native $w=b/a$, pass the exact inverse saturation parameter $v=h_0w/\sqrt{1-|h_0w|^2/(9/50)^2}$, and transform back by the same coordinate factor $h_0$. This realizes precisely the coefficient window at points in the cutoff core. The case without coordinate rescaling is $h_0=1$.

For a closed bounded convex coefficient set $\mathcal P$ with $0<a_{\min}\le a\le a_{\max}$, $h$ is concave. There exists a Euclidean realization in $\mathcal P$ if and only if $\min_{\mathcal P}h\le0\le\max_{\mathcal P}h$. Continuity and a line segment between points of opposite sign prove sufficiency. Along such a segment $ac-|b|^2$ is an explicitly known polynomial of degree at most two. A root in the segment gives the actual realization. For a polytope its minimum is attained at a vertex, since a convex combination has value at least the corresponding combination of the vertex values. For an unbounded search domain or one approaching $a=0$, any actual positive-$a$ segment carrying both signs is still sufficient; the compact extremum assertion is not required.

There is a finite approximation to the two extrema with an explicit quadratic error, without enumerating the vertices. Cover all attainable $b/a$ by a Euclidean $\delta$-net $W$. For $v\in W$ put
$$
 \ell_v(a,b,c)=c-2v\cdot b+a|v|^2,\qquad
 \ell_v-h=a|v-b/a|^2 .
$$
Thus $0\le\min_{v\in W}\ell_v-h\le a_{\max}\delta^2$ uniformly. To bound $\min h$, solve $\min_{x\in\mathcal P}\ell_v(x)$ for each $v$ and take the minimum. To bound $\max h$, maximize $t$ over $x\in\mathcal P,\ t\le\ell_v(x)$ for every $v$. Each quantity is an upper bound on the respective extremum and decreases to a lower bound after subtracting $a_{\max}\delta^2$. The programs are linear on a polytope and retain any other convex constraints in $\mathcal P$. Evaluating $h$ at actual feasible returned points gives the opposite-sign witnesses needed for an exact segment realization. A floating solver without validated feasibility and objective errors supplies numerical proposals only.

## A true endpoint material chord can be imposed on the same parameters

Fix an actual initial endpoint and the corresponding two material labels. Write $d_0$ for their initial chord, $d_L>0$ for their terminal chord on the linear spatial image, and $D$ for the initial diameter or a proved upper bound. Any orthogonal registration and translation incurs uniform discrepancy at least $|d_1-d_0|/2$. Under the uncut terminal conformal map, $d_1=d_L/\sqrt{u_i u_j}$. Thus a terminal contraction to $d_1\le d_0-.6D$, when the right side is positive, is equivalent to
$$
 u_i u_j\ge C^2,\qquad C=d_L/(d_0-.6D).
$$
This is a rotated second-order cone. Equivalently $r u_i+u_j/r\ge 2C$ for every $r>0$, since its minimum over $r$ is $2\sqrt{u_i u_j}$. For an expansion to $d_1\ge d_0+.6D$ put $C=d_L/(d_0+.6D)$. Any chosen $r>0$ gives the sufficient linear constraint $r u_i+u_j/r\le2C$, tight at $r=\sqrt{u_j/u_i}$. These statements keep the true same two material labels. With only a sampled initial diameter they are directions for a subsequent actual full-diameter bound. Independent two-handed weighted registrations can give stronger bounds after replay.

At different time levels these single-phase feasible sets need not admit the same parameter or a compatible continuous selection. An explicit trial can use positive matrix controls interpolated by the double-flat polynomial $10t^3-15t^4+6t^5$ between stored levels, take their positive square roots, and interpolate actual conformal $w$ and log-scales in the same way. The resulting path is $C^2$ in time, since the cone of positive matrices is convex and the positive square-root map is smooth there. Every new intermediate $P(t)$, Euclidean conformal parameter and cutoff is then part of the same spatial expression. All intermediate material Grams, true initial diameter, normal balls, curvatures and two endpoint discrepancies must refer to that expression. The nodal convex construction alone gives no between-node metric or reach certificate.
