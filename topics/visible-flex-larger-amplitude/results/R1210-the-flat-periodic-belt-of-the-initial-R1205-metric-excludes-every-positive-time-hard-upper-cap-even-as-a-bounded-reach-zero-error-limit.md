# R1210. The flat periodic belt of the initial R1205 metric excludes every positive-time hard upper cap, even as a bounded-reach zero-error limit

This result concerns the true initial metric and the prescribed *upper disk* of R1205. The lower disk and the entire three-dimensional return may be replaced freely. For every fixed positive time there is an open part of the prescribed upper disk where its unique straight ruling is the closed direction of a flat cylinder in the **initial** metric. No regular, single-valued isometric immersion can realize this disk and cylinder together. With any fixed positive reach bound, the infimum of the uniform relative metric error for such embeddings is strictly positive. No numerical lower bound at one part per million is claimed. The comparison fields, the full tube and the macroscopic fixed-frame displacement in R1205 remain as stated there.

## 1. A flat cylinder visible in the actual target

Use the unregistered R1205 coordinates $(u,y)$ on the straight product portion of its carrier. Here $u$ runs once around the whole regular convex perimeter $C(u)=(C_x,C_z)$ in the $xz$ plane, including both caps, both shoulders and the true turns. The arclength parametrization is periodic with period $P>0$, $|C'|=1$ and
$$
 -.54=-2h\le C_z(u)\le0 .
$$
On the upper cap segment $C_z=0$, and $C_x$ is affine of slope $+1$ or $-1$ according to orientation. With the original marking the actual Cartesian field in this portion is
$$
 (C_x(u),X_d(y),C_z(u)+Z_d(y)),\qquad X_d'=\cos\theta_d,\quad Z_d'=\sin\theta_d .
$$
Consequently its true first form at the initial $d_0=.051$ is
$$
 g_*=du^2+2 C_z'(u)\sin\theta_{d_0}(y)\,du\,dy+dy^2.                  \tag{1}
$$
The initial carrier is a closed sphere, and precisely the same $u$ label represents the point after one full period, including in an unrestricted spatial competitor.

In R1205 the ground angle is $-\beta$, $\beta=.205$, on $[-.12,.345]$. A compact trapezoidal excursion is translated along this plateau. The length of each linear rise or fall is $2w$, with $w=.205/3.9$, starting from zero at $-w$ before convolution. Let $a$ be the supremum of the support of the actual symmetric nonnegative smoothing probability kernel; $0<a\le.00025$. The first rise of the initial excursion has true left support endpoint
$$
 A=.051-w-a,\qquad -.00182<A<-.00156.
$$
For $-.12<y<A$ the initial sine in (1) is exactly the constant $p_b=-\sin .205$. This is strictly inside the straight product region on the whole $u$-circle; the footprint corners and the stationary marks are away from it. On the periodic cover of the cylinder, define
$$
 x(u)=\int_{u_0}^u\sqrt{1-p_b^2 C_z'(v)^2}\,dv,\qquad
 Y=y+p_b C_z(u).
$$
The first derivative of $x$ is at least $\cos\beta>0$. Its period increment
$$
 B=\int_{u_0}^{u_0+P}\sqrt{1-p_b^2 C_z'(v)^2}\,dv>0
$$
is independent of $u_0$. Direct squaring gives $g_*=dx^2+dY^2$. This is a whole spatially periodic band, not just a flat cap coordinate: putting
$$
 I=(-.12+.54\sin\beta,\ A)
$$
gives a genuine Euclidean product cylinder $(\mathbb R/B\mathbb Z)\times I$ in the original material. Indeed $p_bC_z$ ranges in $[0,.54\sin\beta]$, so $Y-p_bC_z(u)$ stays strictly between $-.12$ and $A$ at **every** perimeter label. The width of $I$ exceeds $.008$, by $\sin(.205)<.204$. The complete return $u\mapsto u+P$ maps to $(x,Y)\mapsto(x+B,Y)$ on the same marked material.

## 2. An incompatible ruling at every nonzero phase

Now fix $0<t\le1$. The rise region has translated to the left by $\Delta=.102t>0$ while the base angle stays $-\beta$. Its derivative is strictly positive on the entire interval
$$
 (A-\Delta,\ A-\Delta+2(w+a)).
$$
To see the strictness right up to the actual support endpoints, the original rising derivative is $k{\bf 1}_{(-w,w)}$, $k=3.9$. Its convolution integrates the nonnegative kernel over the moving interval of length $2w>2a$. Near either extremity this interval contains a neighborhood, on the interior side, of the corresponding extremity of the true support, which has positive mass by definition of support; farther inside it contains the entire support. The negative derivative for the falling excursion is separated by $b=.225>2(w+a)$. No base transition occurs here. The right end of the displayed interval exceeds $A$ even for $\Delta=.102$, because $2w>.1051$. Its intersection with $I$ therefore contains a nonempty open interval for every $t>0$. Pick any $Y_t$ in that intersection.

At the terminal phase one may simply take $Y_t=-.005$. Its initial lifted horizontal line has ordinates between $-.005-.54\sin .205$ and $-.005$, strictly within $(-.12,A)$. At the current upper disk $y=Y_t$, and $y-d=.046$ is in the genuine unsmoothed linear part, since $.046<w-.00025$. Thus $\theta_d'=3.9$ at this sample. The choice of $Y_t$ above treats even arbitrarily small positive times, without requiring a common width of the nonzero intersection as $t$ decreases.

On the interior of the upper cap portion of that cylinder, in the Euclidean developed coordinates the actual prescribed cap is, up to a constant rigid pose, of the form
$$
 (c_0\pm x,\,X_d(Y),\,Z_d(Y)).
$$
Its $YY$ derivative is $\theta'_d(-\sin\theta_d,\cos\theta_d)$ in its final two coordinates; its $xx$ and $xY$ derivatives vanish. At any chosen $x_0$ in this open cap segment at $Y_t$, its differential is not locally constant and its unique ruling has direction $\partial_x$. This is unchanged by a complete registration of the grip or by any allowed rigid pose of the hard cap at this phase.

We recall the precise planar developability theorem used here. De Lellis and Pakzad, *The geometry of $C^{1,\alpha}$ flat isometric immersions*, Definition 1.1, Remark 1.2 and Theorem 1.3, give the following conclusion on a planar domain. A locally $C^{1,\alpha}$ Euclidean isometric immersion into $\mathbb R^3$ with $\alpha>2/3$ is either affine in a neighborhood of a point or its full Jacobian is constant on a straight line through the point, up to both ends of the connected component of that line in the domain. Their stronger little-Hölder endpoint is unnecessary. Thus both $C^2$ and locally $C^{1,1}$ satisfy the needed regularity, including when the line goes through other regions of zero curvature. [Primary theorem and definition](https://doi.org/10.1017/prm.2024.55) · [Authors' manuscript](https://arxiv.org/abs/2001.11000).

For precision take a bounded rectangle on the cover containing $(x_0,Y_t)$ and $(x_0+B,Y_t)$ as interior points, with its closure in $\mathbb R\times I$ and with a small positive margin at both horizontal ends. An exact regular single-valued realization would lift to a Euclidean isometric immersion there. It is not affine near the first point. If its Jacobian is constant along a line in the rectangle through that point, restrict the line to the genuine upper-disk neighborhood. There the nonzero $YY$ derivative forces the $Y$ component of the line direction to be zero. The theorem therefore makes the Jacobian constant all along the horizontal segment to $(x_0+B,Y_t)$. Its space chord has length $B$ because $|\partial_x F|=1$ there. Its endpoints have the identical material label and hence have space distance zero. This contradiction needs just that one cap germ on a complete original periodic cylinder. It applies to each fixed $t>0$ even without a time-dependent family of competitors or a reach bound.

R1205's orthogonal labeling does not remove the cylinder. At time zero it is a single fixed diffeomorphism of the entire target. On the upper cap its flow is the identity since $C_z'=0$ there. Pulling all material data back by that initial diffeomorphism gives (1), the same closed return and the same prescribed cap germ. Left and right ends, a freely movable bottom and a change of spatial coordinate axes do not affect the contradiction.

## 3. Uniform reach excludes a sequence with vanishing error

Fix one $t>0$ and $r_0>0$. Suppose there were $C^2$ embeddings $F_j$ of the full marked surface with $\operatorname{reach}(F_j(M))\ge r_0$, the upper-cap germ at this time prescribed up to a rigid pose, and
$$
 (1-\epsilon_j)g_*\le (dF_j)^T dF_j \le(1+\epsilon_j)g_*,
 \qquad \epsilon_j\longrightarrow0 .                                    \tag{2}
$$
After applying the inverse of its cap pose to each embedding, the cap germ can be fixed in one world frame. A uniform-limit cap prescription to this same marked germ also suffices, after such registration. Uniform boundedness and equicontinuity on the compact material body follow from (2), the bounded intrinsic diameter of the fixed target and one fixed point. Extract a uniformly convergent subsequence with limit $F$. It is single-valued on the material surface and has the same germ pointwise.

We verify its regularity and isometry on the flat band without taking derivatives of (2). Work in a Euclidean disk contained injectively in the developed cylinder. On every smaller compact subdisk there is an $\eta>0$ such that for $|p-q|<\eta$ the true original global distance equals $h=|p-q|$: the straight segment is available, while a path leaving the larger coordinate disk must first traverse a fixed positive distance in the original metric. Choose $\eta$ also smaller than the margin to the chart boundary. Write $g_j=F_j^*e$. The global quadratic-form comparison in (2), integrated along arbitrary material paths, bounds the $g_j$ distance between these labels between $\sqrt{1-\epsilon_j}h$ and $\sqrt{1+\epsilon_j}h$.

There is a distance-minimizing intrinsic path for the compact $C^1$ Riemannian metric $g_j$. The usual direct limit of an equi-Lipschitz minimizing sequence gives a rectifiable minimizer; constant-speed parametrization makes it an energy minimizer on coordinate subintervals. The weak Euler–Lagrange equation gives a bounded derivative of its momentum $g_{j,ik}\dot x^k$ for each fixed $j$. Inverting the $C^1$ metric gives a locally Lipschitz velocity, and the same equation gives a continuous derivative and the classical geodesic equation. These fixed-$j$ statements do not give or use any uniform bound on the material Christoffel symbols. Its *spatial* unit-speed image has zero tangential acceleration. Its normal acceleration is precisely the second form in the unit tangent direction, hence its magnitude is at most $1/r_0$. This last bound follows from the two-sided reach: the two tangent balls of every radius $r<r_0$ bound the second normal derivative along any surface tangent, and then $r$ can increase to $r_0$.

If $L_j$ is its length and $T(s)$ is its space unit tangent, then
$$
 |T(s)-T(0)|\le s/r_0,\qquad
 \langle T(s),T(0)\rangle\ge1-s^2/(2r_0^2).
$$
Integrating shows $|F_j(q)-F_j(p)|\ge L_j-L_j^3/(6r_0^2)$. Since $L_j\to h$ and the space chord is always at most $L_j$, the uniform limit satisfies
$$
 h-h^3/(6r_0^2)\ \le\ |F(q)-F(p)|\ \le h .                           \tag{3}
$$
This is a local estimate on the limit. It does not treat an original material straight segment as a $g_j$ geodesic.

Now take $p-he,p,p+he$ for any Euclidean unit vector $e$ on a smaller disk, with $2h<\eta$ and $2h$ sufficiently small compared with $r_0$. The parallelogram identity and (3) give
$$
 \begin{aligned}
 |F(p+he)+F(p-he)-2F(p)|^2
 &\le 4h^2-\left(2h-\frac{8h^3}{6r_0^2}\right)^2\\
 &\le {16\over3r_0^2}\, h^4 .
 \end{aligned}                                                         \tag{4}
$$
This yields local $W^{2,\infty}$ in material Euclidean coordinates. Indeed paired against a compactly supported smooth test function, the second divided differences converge distributionally to $\partial_{ee}F$ and are uniformly bounded by $4/(\sqrt3\,r_0)$ locally. Thus the directional second derivatives are $L^\infty$; the two coordinate directions and their normalized sum give the mixed derivative by polarization. The locally Lipschitz map therefore has the $C^{1,1}_{\rm loc}$ representative furnished by this Sobolev regularity. It is the existing continuous limit. Dividing (3) by $h$ and sending $h$ to zero in each direction gives $|dF(e)|=1$ for every unit direction. Polarization gives the full exact Euclidean first form, so $F$ is an immersion regardless of any global self-contact in its limit.

Lift $F$ to the finite rectangle of §2. A smooth cap prescribed in the limit is the very same Cartesian map on an open neighborhood, so its two-jet needed there is just the given cap's two-jet. The $C^{1,1}$ version of the same developability theorem gives the identical contradiction with period $B$. Consequently the infimum of the error for (2), with this $t,r_0$ and fixed cap germ, is positive (or the admissible set is empty). Equivalently, an error tending to zero and a common positive reach are incompatible with this prescription. No uniform $W^{2,\infty}$ assertion on the material coordinates of the approximating $F_j$ has been used. All second-difference estimates were taken **after** the uniform limit.

## 4. What must change in the next physical return

The result does not restrict a freely chosen cap at $Y_t$ merely because a separate small grip, $|y|\le .0002$, has been fixed. The critical open intersection is strictly below $-.00156$; it is disjoint from that grip. A genuine successor can release the upper cap there, change its ruling to a nonclosed material direction, or change the actual initial metric so that this entire periodic strip is no longer Euclidean. A change of sign was not needed for the obstruction: a curvature switching from zero to one nonzero value on a whole flat periodic belt is enough. An arbitrarily small change to a source parameter is not by itself an existence argument for a successor. Conversely the positive but unquantified lower error in §3 gives no license to claim a known value at $10^{-6}$. Finite reported samples and the R1205 geometric bounds are independent of this restriction.
