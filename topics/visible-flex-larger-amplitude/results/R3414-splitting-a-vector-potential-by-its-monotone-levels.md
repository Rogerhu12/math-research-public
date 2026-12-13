# R3414. Splitting a vector potential by its monotone levels

**Proved.** The following two changes to the limiting descent criteria are valid.

1. In R3298 it suffices that the two marks at a double point be **distinct** lines. In this version no test at all on the intrinsic curvature, ruled patches, seams or straight segments is necessary. The initial metric can be any of the sphere metrics in the setting of R3242, retaining the compactness, margins, symmetry, single line per sign, critical half-Hölder bound and strict chamber support. In particular this gives the limiting strict variation even for an individual $C^2$ embedding with the stated mark and support conditions.
2. On the R2151 and B metrics the same replacement of orthogonality by distinctness is valid in R3410 and hence in R3406. No direction modulus beyond the particular covering condition is added. Retain the other hypotheses there.

The key is local. Even when the pressure equations in the two asymptotic coordinates are coupled by the angle between the directions, the mixed product estimate separates their divergences. This avoids differentiating a scalar product of rough unit vectors.

## A local splitting lemma

Let $dY=P+Q$ on a plane box, where $Y$ is a locally bounded BV vector and $P,Q$ are vector-valued one-form measures with mutually singular variations. Assume there are coordinates $x,y$ and a fixed functional $b$ such that
$$
 \lambda=b\,\partial_yY\ge c(|P|+|Q|),\qquad c>0.
$$
The $y$ components of $P,Q$, divided respectively by their $b$ components, lie in two disjoint compact sets $K_P,K_Q$ almost everywhere for their own masses. Assume that along a sequence of smooth nonnegative ordinary convolutions of radii decreasing to zero, with kernels dominated by $C/r^2$ in radius $r$,
$$
 \int |\partial_x Y_j\times\partial_yY_j|\longrightarrow0       \tag{1}
$$
locally. Then $P,Q$ are **separately closed**.

Write $h=bY$, $t_j=h_j+\epsilon_j y$, with $\epsilon_j>0$ tending to zero. The derivative $(t_j)_y$ dominates the variation density of $Y_j$ up to a fixed constant, and $|(t_j)_x|\le C(t_j)_y$. Use coordinates $(x,t)$ with $t=t_j(x,y)$ and inverse $y=y_j(x,t)$. Set $F_j(x,t)=Y_j(x,y_j(x,t))$. On the transformed domain
$$
 |(F_j)_t|\le C,\qquad
 \int |(F_j)_x|\,dx\,dt
 \le C\int\left(|(Y_j)_x\times(Y_j)_y|+\epsilon_j|(Y_j)_x|\right)dx\,dy.
$$
Indeed the numerator of the horizontal derivative is contraction of the alternating product with $b$ plus the regularizing term, and the Jacobian cancels the denominator. The bound tends to zero on the image of any relatively compact box.

Here are details ensuring a common domain. Work about the origin. Use an outer vertical interval $[-3d,3d]$, an inner one $[-d,d]$ and a common horizontal interval $I$ centered at zero and so short that $C|I|<d$. The slope inequality ensures that the image of the inner box lies in
$$
 I\times J_j,\qquad
 J_j=[\max_{\bar I}t_j(x,-3d),\,\min_{\bar I}t_j(x,3d)],
$$
itself contained in the image of the outer box. This follows by integrating on straight segments in the cone of increase. All $J_j$ lie in one bounded interval. Pass to converging endpoints with limiting interval $J$. Their symmetric differences from $J$ tend to zero in length. If $J$ is a singleton the inner box has zero variation by the bound on $\int (t_j)_y$ there. Otherwise work first on closed subintervals of its interior.

## Identifying the sign in the transformed coordinates

Let $w=d(\partial_y Y)/d\lambda$. This bounded function belongs almost everywhere to $K_P$ or $K_Q$, and identifies the two mutually singular masses. We claim that $(F_j)_t$ converges strongly in $L^1$ on the common inner rectangles after a subsequence. For this, $y_j(x,t)$ converges almost everywhere after taking a subsequence. Indeed $t_j\to h$ almost everywhere on the original box after extraction. On almost every vertical line there is convergence at a dense set of $y$ to a nondecreasing representative there. Inversion gives convergence for all interior $t$ except at the countably many values of constant intervals. At a jump, intermediate values invert to the jump point by the same two-sided squeeze. Values at the outer ends are handled by clipping the inverse to the outer interval.

Approximate $w$ in $L^1(d\lambda)$ on a slightly larger closed box by a continuous bounded $v$. The estimate
$$
 \int |(F_j)_t-v(x,y_j)|\,dx\,dt
 \le \int |(w\lambda)*\rho_j-v(\lambda*\rho_j)|\,dx\,dy
       +C\epsilon_j\|v\|_\infty
 \le \int |w-v|\,d\lambda+o_v(1)
$$
holds with the last integral on that larger box, by positivity and uniform continuity. Here $\rho_j$ is the convolution kernel. The left side is taken over the common rectangle and the first right integral over the outer box. The continuous approximations converge after composition by bounded convergence. This proves the strong Cauchy assertion. The same estimate applied to distance from $K_P\cup K_Q$, using the Lipschitz property of distance and changing back to the original variables for the continuous approximation, shows that the limit lies in that union.

The distributional $x$ derivative of the limit is zero, by interchanging the derivatives of $F_j$ and applying (1) with the preceding bound. Consequently the limit is a function $W(t)$ of the level alone. Use exhaustion by closed subintervals and denote the indicator of $W(t)\in K_P$ by $\chi(t)$, extended by zero outside $J$.

## Pulling the splitting back

Take a Lipschitz function $l$ equal to one on $K_P$ and zero on $K_Q$, with values in $[0,1]$. On the inner original box
$$
 P*\rho_j-l\!\left(\frac{(Y_j)_y}{(t_j)_y}\right)dY_j\ \longrightarrow\ 0
 \quad\text{in }L^1 .                                          \tag{2}
$$
In fact $P=l(w)dY$. Replace $w$ on that side by the continuous $v$ before convolution and move $l(v)$ through the convolution. This costs at most $C\int|w-v|d\lambda+o_v(1)$ by domination by $\lambda$. On the other side use the same approximation estimate just proved and $|dY_j|\le C(t_j)_y$. Let the approximation error go to zero.

In (2) one can replace the scalar factor by $\chi(t_j)$. In the transformed coordinates the cost is bounded by $C\int|l((F_j)_t)-\chi(t)|\,dx\,dt$ on $I\times J_j$. This tends to zero by strong convergence and the bounded integrand on the omitted end intervals. Finally,
$$
 d(\chi(t_j)dY_j)
$$
tends to zero in distributions. To see this, first replace $\chi$ by a fixed smooth function on the bounded interval of levels. The distributional error against a fixed test is bounded by a constant times the $L^1(dt)$ approximation error, uniformly in $j$, by the same change of variables. For the smooth factor use the product rule. The integral of $|dt_j\wedge dY_j|$ tends to zero by (1) and the regularizing term. Passing to the limit and then removing the approximation gives $dP=0$. Subtracting gives $dQ=0$. This proves the lemma, including possible jumps of the original potential.

## Application to the critical line criterion

In R3290 and R3298 only separation of the two directions is needed for the height, cone and trace estimates. At a double point prescribe the two signed values of a world functional on the two independent directions. For the R3190 test the mixed coefficient at coincident sources contains the squared area of the material pair times a strictly positive area factor and the support height, with the negative sign. Compactness gives uniform separation on the double set. Hence the entire argument through R3298 (3) and the vanishing mixed product applies unchanged. No use of the final asymptotic-coordinate argument there is needed.

Locally split the potential differential into the two signed contributions $P,Q$. The mixed product bound gives mutual singularity. Otherwise a nonzero common submeasure on a compact patch would have mollifications of positive fixed mass with squared integral tending to zero by the kernel comparison. Choose a vertical coordinate direction transverse to both material lines and prescribe $b$ on the two world directions so both signed vertical contributions are positive. Shrink so the normalized vectors stay in disjoint compact sets. The potential is locally bounded by R3370. Ordinary convolution in this chart satisfies (1) along the dyadic sequence. Indeed mixed pairs cost the vanishing ball product, and the absolute like contributions are bounded by the integral in the last step of R3298, with the chart Lipschitz constants included. Thus the lemma applies at each double point. Off the double set the splitting is automatic. Each sign is separately divergence free on the whole sphere, impossible by testing against $X$.

## Application with no global line modulus

In R3410 independence suffices in (3) and in the projected cone argument. All the earlier point and strip comparisons through R3406 use separation only. At rank one the second mark at a null first mark has nonzero normal curvature by distinctness. In the tangential boxes this gives $n=o(m)$ upon shrinking as in R3394, and the determinant of the stress density still contains the squared area of two independent vectors. The bounds for each sign in R3382 use the normal equation and the respective simple asymptotic root on $k<0$. Its mixed coefficient again uses just separation. These observations preserve the vanishing ball product off the parabolic set and the zero-mass conclusion on it.

Off that set, as in R3290, double points with both curvatures nonzero carry no mass, by local comparability. The normal equation therefore makes each sign follow its own null lines on its support in these open boxes. In positive curvature no mass remains. At a double support point of negative curvature inside an analytic cell, use the two $C^1$ asymptotic coordinates of R3266 with R3270. Their construction uses only the negative curvature and the second form, before testing the scalar derivatives of the stresses. Shrink so the two signs follow different coordinate lines. In these coordinates each of $P,Q$ is a vector measure times one fixed coordinate differential. Thus the like terms vanish identically under ordinary convolution, and the mixed terms tend to zero in $L^1$ by the ball product and local bi-Lipschitz bounds. The lemma again excludes common divergence there. At points outside one of the two supports the result is immediate.

Only the arcs and vertices of R3274 can remain. Its segment representation now follows from separate closure off the arcs. Its null endpoint calculation uses the intrinsic resultant of these fixed metrics, and the tangency and endpoint projections require just independence and uniform transversality of one of the two directions at the point in question. The finite vertex argument also uses only distinctness. These exclude all remaining common divergence. R3242 gives the asserted uniform descent in both versions. Neither version quantifies the onset or secures compactness along repeated refinements.
