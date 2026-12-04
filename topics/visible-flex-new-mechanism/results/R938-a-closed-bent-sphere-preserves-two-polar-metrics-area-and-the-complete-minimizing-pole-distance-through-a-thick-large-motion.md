# A closed bent sphere with two fixed polar metrics, the same minimizing pole distance and constant positive Gaussian curvature mass

**Proved on 2026-12-04.** For every $0\le t\le1$ this construction gives one $C^2$ embedded sphere on the same material sphere, with a common open unit-sphere metric at the two material poles, the same complete minimizing pole distance, the same total area, and the same $\int K_+\,dA$. All sixteen signed meridian swings survive at both endpoints of the time interval. The whole two-sided reach is at least $.68$ and the initial diameter is below $6.68$. At $t=1$ the material displacement exceeds $2.16$ under every Euclidean registration; the unmarked Hausdorff displacement at this same time exceeds $.52$. The central and corridor metrics still change. The final section gives a quantitative obstruction to any common near-isometry with the displayed registration.

## Three pieces in physical arclength

Write $\Theta=1+3.4t$, $e=.001$, $n=8$, $Q=\pi/2+e/2$, $\sigma=.045$. Let $p(u)=10u^3-15u^4+6u^5$ on $[0,1]$, extended by 0 and 1. On $0\le q\le Q$ put $\alpha=q^2/(2e)$ until $q=e$, then $\alpha=q-e/2$. Set
$$
w(q)=p((q-Q+2\sigma)/\sigma),\qquad h_a(q)=a+(1-a)w(q).
$$
The cap from equator to pole has axial coordinate $z=\int_0^q h_a\cos\alpha$, radius $r=\int_q^Q h_a\sin\alpha$ and meridian element $h_a\,dq$. Denote its meridian length by $c(a)$, equator radius by $A(a)$, axial advance by $d(a)$ and area divided by $2\pi$ by $I(a)=\int_0^Q r h_a\,dq$. Where $q\ge Q-\sigma$, the cap is exactly an open unit sphere including its smooth pole: $r=\cos\alpha$, $ds=d\alpha$. Here $c,A,d$ are affine in $a$, and $I$ is quadratic. The curvature at the joining equator is zero in the meridian direction.

In each straight axial corridor of meridian length $W$, let the tangent angle $\gamma$ make $n$ cycles, each traversing $0,\Delta,0,-\Delta,0$ in four equally long quarters. In every quarter the monotone progression from 0 to 1 has derivative $p(x/.035)p((1-x)/.035)/(1-.035)$ on $0\le x\le1$. Take
$$
 \sin\Delta=(4.4-\Theta+.1)/(4\pi n),\qquad W=.035+4.25n\Delta/1.32.
$$
The profile in outward meridian arclength $y$ has $z'=\cos\gamma$, $r'=-\sin\gamma$. Its two end radii are $A$ by antisymmetry. Put $m=\int_0^W(r-A)\,dy$; $-W^2\Delta/(2n)\le m\le0$. The corridor's axial advance lies between $W\cos\Delta$ and $W$. All its endpoint curvatures in the meridian direction vanish.

Fix $S=4+2c(1)$, and take $L=S-2(c(a)+W)$. The central cross-section has radius $A$. On $0\le x\le1$ set $\beta=\Theta(H(x)-1/2)$ where $H(0)=0$ and $H'=p(x/e)p((1-x)/e)/(1-e)$. Use $T=(\cos\beta,0,\sin\beta)$, $B=(-\sin\beta,0,\cos\beta)$ and $Y=(0,1,0)$. Take $C'=(L+A\beta')T$ and 
$$X=C+A(B\cos v+Y\sin v),\qquad X_x=[L+A(1-\cos v)\beta']T.$$
Attach the two straight-axis corridors then the two caps along the terminal tangents (opposite at the starting end). The canonical material meridian $s\in[0,S]$ is the actual arclength on $v=0$; the central segment has $ds=L\,dx$. Collapse the end circles to two material poles. The physical meridian angle, its first derivative, and the joining curvature/heading rate have their required endpoint values. The zero endpoint derivative of $H'$ also matches second position derivatives in the material clock. Thus the true joined position has two continuous derivatives; at each pole the ordinary Cartesian disk chart comes from the unchanged round metric. All time parameters vary continuously, with $W$ bounded away from zero and a fixed finite $n$.

## Intrinsic equalities

At $\Theta=1$ set $a=1$. Use its normalized area $C_*$ for all times by solving
$$
 A(a)\{S-2c(a)+A(a)\Theta\}+2I(a)+2m=C_*.
$$
The first term counts both corridors and the central tube, the second counts the caps, and $2m$ corrects the two corridor areas. The directed bounds below enclose a unique root with $.70<a<1.003$ on every parameter slab, and bound the derivative of the left side strictly above zero. In particular the family is continuous. In this material clock the metric has zero mixed coefficient. Its meridian speed is 1 on the corridors and caps and at least 1 on the central tube. Hence the distance between the material poles equals $S$ by projection to the interval, with equality along $v=0$, globally.

On a surface of revolution parametrized as above, $K\,dA=(\sin\gamma)'\,dy\,dv$. Both caps contribute $4\pi$ to the positive mass. A single corridor contributes $4\pi n\sin\Delta$. The central tube contributes $2\Theta$, by integrating the positive part of $-\beta'\cos v$. Consequently $\int K_+\,dA=4\pi+2(4.4+.1)$ independently of time. This controls one curvature integral, while a true isometry controls the entire material curvature field.

## A normal-cone bound including both endpoints of an open spine

Extend the central planar curve along each terminal tangent by the actual axial advance of its corridor, stopping at the cap equators. Its monotone total turning is $\Theta$ and its radius of curvature is bounded below by
$$R_*=A+L(1-e)/\Theta.$$
For any subarc whose turn $\omega$ is at most $\pi$, its planar chord decomposes as the chord of a radius-$R_*$ circular arc plus a positive integral of intermediate unit tangents. In start-tangent coordinates write $T_\phi=(\cos\phi,\sin\phi)$ and $N_\phi=(-\sin\phi,\cos\phi)$. Thus $D=R_*(N_0-N_\omega)+V$, where $V$ is such a positive integral. Since $V\cdot N_\omega\le0$, $|D-R_*N_0|\ge R_*$. Also $D\cdot N_0\ge0$. These are both endpoint normal-ball inequalities for an interior source. At an initial endpoint any vector in the nearest-point normal cone can have an additional backward tangent component. When $D\cdot T_0\ge0$ the maximal positive projection on that cone is at most $D\cdot N_0$ (out-of-plane directions contribute zero). If $D\cdot T_0<0$, necessarily $\cos\omega<0$, and $D\cdot(\sin\omega,-\cos\omega)\ge R_*(1-\cos\omega)$ implies $D\cdot N_0\ge R_*(1-1/\cos\omega)\ge2R_*$. Reverse the traversal for the other endpoint.

For $\pi\le\omega\le\Theta$, project instead onto the mean tangent direction. The circular contribution is $2R_*\sin(\omega/2)$; the residual mass on any subarc is at most $2W+Le$, and each of its unit tangents has projection at least $\cos(\omega/2)$. These bounds prove the two-point inequality for every unit vector in every normal cone of the whole spine, with radius
$$
R_{\rm sp}=
\begin{cases}
R_* &\Theta\le\pi,\\
R_*\sin(\Theta/2)+(W+Le/2)\cos(\Theta/2) &\Theta>\pi .
\end{cases}
$$
In particular nearest points to the spine are unique at distances strictly below $R_{\rm sp}$; squaring the distance to a competing point gives this directly. The same strict inequalities establish injectivity of its normal bundle there. Existence of a nearest point follows from compactness.

## All signed offsets of the actual closed sphere

Every cap point lies within $A+.0016$ of the center of its equator. Indeed compare the profile at angle $\alpha$ to $(a\sin\alpha,a\cos\alpha)$. The initial smoothing contributes at most $a(e+e^2/2)$ in norm, since $1-\alpha'$ vanishes after $e$. The change of speed at the pole contributes at most $|1-a|\int w$, by the two disjoint pieces of that integral. If $a\le1$, the increase of $A$ already includes $(1-a)\int w\sin\alpha$, with $1-\sin\alpha<.0041$ on this support of width $.09$. If $1<a<1.003$, the two extra terms in comparison with $A$ sum to at most $2(.003)(.09)$. These bounds give the stated constant. The corridor radii lie in $[A-W\Delta/(2n),A]$.

The directed check establishes $R_{\rm sp}>A+.0016+.68$ for every time. It also establishes $R_*-A>.68$, $a>.68$, $A-W\Delta/(2n)>.68$ and $|\gamma'|<1/.68$. Both principal curvatures of each cap are bounded by $1/a$ when $a\le1$, and by 1 when $a>1$: $r\ge\min(a,1)\cos\alpha$ and $0\le\alpha'\le1$ in the $q$ parameter. The lateral cylinder/tube curvatures have the same strict budget by the displayed inequalities (the central circular curvature is $1/A$).

For signed displacement $u\in[-.68,.68]$, all central normal offsets remain in the true normal fiber of their own spine point and have positive radius $A+u$. On each straight-axis piece, including its cap, the signed offset has meridian coordinates
$$
 z_u=z+u\sin\gamma,\qquad r_u=r+u\cos\gamma
$$
with $\gamma=\alpha$ on the cap. The axial derivative with respect to meridian arclength is $\cos\gamma(1+u\,d\gamma/dy)>0$ up to the pole, and $r_u>0$ off the pole. Both corridor endpoint axial coordinates stay fixed; the cap lies on the outward side of the equator. Its points therefore belong to the terminal normal cone, whereas each corridor point has foot in the appropriate straight piece. The spine bound above makes those pieces disjoint from one another and from the bent middle, apart from their stipulated seams. Within either straight-axis assembly, at fixed axial coordinate and azimuth the derivative of the offset radius with respect to $u$ is $1/\cos\gamma>0$. The cap axis intercept moves outward with derivative 1. Thus different signed levels cannot meet, and each level is embedded. The full normal map is injective on the closed interval, proving the asserted reach.

## The same terminal time for the two witnesses

The initial spine spans only one radian, so all its tangents have positive pairwise dot product and its endpoints realize its diameter. Its diameter plus $2(A+.0016)$ bounds the entire initial body. Symmetry gives the signed pole chord by projecting the two corridor advances and both cap advances onto the angular-bisector tangent. For the central term $|H(x)-x|\le e$, so it differs from $2(A+L/\Theta)\sin(\Theta/2)$ by at most $L\Theta e$. The final whole-body diameter is at most $2(A+L/\Theta+L\Theta e+W+A+.0016)$. The two fixed material poles give half the absolute change in their chord as a lower bound for the material residual under all orthogonal maps and translations. The initial pole chord minus the final whole-body diameter, divided by two, bounds the unmarked Hausdorff residual under the same group.

The finite compensated Cartesian family has its own [official position and common-metric read](../notes/2026-12-04-47449710055-two-fixed-polar-metrics-survive-the-full-sphere-motion-while-the-common-metric-error-remains-large.md). The normal proof above concerns its literal analytic parent. On the whole parent the opposite marked meridian $v=\pi$ has length $S+2A\Theta$. Its two different endpoint lengths already rule out exact isometry with this registration. Correcting the complete metric still requires changing the actual geometry or the material correspondence beyond these invariants.

## Directed receipt

The [interval source](../scripts/r938_certify_every_signed_normal_of_the_area_and_pole_distance_preserving_bent_sphere_family.py) and [registered parameters](../computations/registered-whole-normal-cones-of-the-fixed-area-bent-sphere-20261204.json) bound the three affine cap integrals and its ordered quadratic area by subdividing each of the four coefficient intervals into 8,192 closed cells. The cap sine, cosine and monotone transition are enclosed between endpoints. In the double integral the unfinished contribution of the current cell lies in the hull of zero and its complete integral. For each of 1,536 closed turning intervals, two separate bisections of the strictly monotone area equation bound all roots, including uncertainty from the two corridors. The latter term is enclosed by the analytic bound on $m$, without treating a floating orbit as exact. Every assertion was evaluated by Arb at 112 bits.

Run **47450682721**, job **145451352837**, attempt 1, certified all 1,536 slabs. The radius parameter lies strictly between $.71416$ and $1.00087$. The minimum certified excess of $R_{\rm sp}$ above $A+.0016+.68$ exceeds $.00886$. The initial diameter is less than $6.64843$ and the final diameter is less than $5.25651$. The common later time $t=1$ gives $\delta_{\rm mat}>2.17958$ and $\delta_E>.56946$. The first directed attempt, **47450361264**, stopped at the first slab with a nonfinite interval. The successful source uses native Arb interval unions and evaluates the smoothstep cubic by multiplication at zero. No earlier turn slab had passed.

The successful source blob is `8f986d32e40eace9c46dd28595c1f7b37ef96906`; configuration SHA-256 `d1b801fd8303286f821664a3b62332e0b70e27dfe529a5eb1fdb88e0ecc5bcdd`. Artifact **15902601702**, 837 bytes, SHA-256 `9e1b121772325db22164a9472ada06f0ecedc56d31d2bbf1210a68b158274641`; summary SHA-256 `61d60655f600f7067df36a25d91cb65bc1e0a35fc2a1bf2393abe5f854eeb56f`. Its recorded 332,926,581 ns are independent of the original numerical fit.
