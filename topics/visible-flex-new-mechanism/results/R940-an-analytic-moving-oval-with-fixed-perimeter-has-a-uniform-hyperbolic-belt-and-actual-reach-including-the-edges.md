# A physically moving analytic oval with a common hyperbolic metric, a full-width normal tube and a single reflected cap problem

We give a new explicit alternative to reserving a swept sector. The motion is the composition of a change of a real noncircular belt and a shift in its arclength parameter. We prove all-time embeddedness and actual reach at least $.296$ on the fixed domain $|r|\le .13$, including the edges. The smooth solution itself exists on $|r|\le .42$. On the smaller domain both signs of the material comparison cost at least $.895$ at the end, and the two images differ. The domain still has two boundary circles. We specify below which conclusions persist under closure.

## Preserving the perimeter and both axes

Put $d=.323$, $b=.895$, $I=\prod_{i=1}^{10}2i/(2i+1)$, $M=b/(I-1/21)$. For $0\le t\le 1$ prescribe the radius of curvature as a function of the planar outward normal angle $a$ by
$$
 \rho_t(a)=d+M\sin^{20}a+
 \frac{.0168t}{336}\big(25\cos 4a-168\cos 8a+143\cos 12a\big).
$$
In particular $.3062\le\rho_t<4.36$ by the triangle inequality. The curve is obtained by integrating
$$
 X_a=\rho_t(a)(-\sin a,\cos a,0)
$$
with symmetry center zero. Only even modes occur in $\rho_t$, so this closes exactly. The curve is strictly convex and has both axis mirrors. The perimeter $2\pi C$ is constant with
$$
 C=d+M{20\choose10}/4^{10}.
$$
The perturbation vanishes at the axis angles. The two relevant quarter moments against $\sin a$ and $\cos a$ vanish for the perturbation because the integrals of either against $\cos(4ja)$ are $-1/(16j^2-1)$ and $25/15-168/63+143/143=0$. Thus for all $t$ the horizontal semiaxes are
$$
 p=d+M I\in(1.4094,1.4095),\qquad q=d+M/21=p-b .
$$
Write $s=\int_0^a\rho_t$ for arclength modulo $2\pi C$. All four axis labels in $s$ are fixed. At time zero the planar radius is at most $p$: in the first quadrant $x=\int_a^{\pi/2}\rho_0(v)\sin v\,dv\ge \rho_0(a)\cos a$ and $y=\int_0^a\rho_0(v)\cos v\,dv\le \rho_0(a)\sin a$. This makes $x^2+y^2$ nonincreasing.

The different ovals are incongruent. A congruence would preserve the plane and act on the normal angle by $a\mapsto\pm a+a_0$. The common nonzero cosine coefficient at frequency two forces $a_0$ to be a multiple of $\pi$. The coefficient at frequency four then distinguishes the times.

## An explicit common interval for the two characteristics

Set $\gamma=1/2$, $f=\cosh(\gamma r)$ and prescribe the fixed metric $dr^2+f^2 ds^2$. The geodesic at $r=0$ is the preceding oval, with $T=X_s$, $V$ the upward vertical unit vector, $N=T\times V$ the outward normal. Take the matrix of $dN$ in the orthonormal frame $T=F_s/f,V=F_r$ to have entries $(k,m;m,l)$. Initially $k=1/\rho_t$, $m=0$ and $l=-\gamma^2\rho_t$. Use $l=(m^2-\gamma^2)/k$. With $a_*=f'/f$ the Codazzi equations are
$$
 k_r=m_s/f+a_*(l-k),\qquad m_r=l_s/f-2a_*m .
$$
Transform by
$$
 P=\tan A=(\gamma+m)/k,\qquad Q=\tan B=(\gamma-m)/k.
$$
Direct substitution gives
$$
 (\partial_r+Q f^{-1}\partial_s)A=a_*Q,\qquad
 (\partial_r-P f^{-1}\partial_s)B=a_*P.
$$
Both initial angles are $\arctan(\gamma\rho_t)$. They remain positive and bounded below by $\arctan(.1531)$ for $r\ge0$. To bound both from above, compare with the scalar equation $y'=a_*\tan y$ using the largest initial angle. Its solution satisfies $\sin y=f\sin y(0)$. The comparison follows along the two respective characteristics, first using a strictly increased scalar upper solution. At $r=.42$,
$$
 \cosh(.21)\frac{2.18}{\sqrt{1+2.18^2}}<\frac{2.52}{\sqrt{1+2.52^2}}.
$$
Hence $.1531\le P,Q<2.52$ throughout this interval of continuation.

For completeness these bounds prevent gradient blowup here. Write $W=P+Q$ and denote the two transport operators above by $D_+,D_-$. Differentiation and cancellation give
$$
 D_+(WA_s)=a_*(1+PQ)WA_s+a_*(1+Q^2)WB_s,
$$
$$
 D_-(WB_s)=a_*(1+PQ)WB_s+a_*(1+P^2)WA_s .
$$
For example $D_+W=a_*W(1+PQ)+(1+Q^2)WB_s/f$, exactly canceling the term from differentiating the speed in the first equation. Integration along characteristics and Gronwall bound both derivatives uniformly because $W$ is separated from zero. Further spatial or parameter derivatives satisfy linear transport systems at top order with bounded coefficients and already bounded lower-order terms. This justifies smooth continuation up to $.42$ by the local characteristic construction. Explicitly, on short strips one iterates the two linear equations with speeds and sources evaluated at the previous iterate. Uniform first and second derivative bounds follow by differentiating the iterates and taking the strip short in terms of the starting bounds. The differences in sup norm contract by a factor of order the strip length using the uniform first derivative bound. The limit solves the equations, is unique by the same estimate, and the higher derivative estimates permit restarting. The original data and equations are analytic; only smooth continuation is used for the estimates.

Recover $k=2\gamma/W$, $m=\gamma(P-Q)/W$, $l=-2\gamma PQ/W$. The compatible frame and position integrate on the universal cover, with trivial monodromy from the initial oval and frame. Uniqueness gives the two vertical mirrors and reflection $r\mapsto-r$ in the horizontal plane. This supplies the negative interval as well. Local analytic regularity near the initial oval also follows from the solved analytic Cauchy system. The estimates give smooth dependence on the physical time.

## Injectivity of the normal coordinates on a height slab

Let the subscript $z$ indicate the vertical component and let $S$ be the shape matrix. Its eigenvalues are $\gamma\cot((A+B)/2)$ and $-\gamma\tan((A+B)/2)$, by the determinant and trace. Their absolute values are at most $1/.3062$ and $1.26$ respectively. Also
$$
 k>1/5.04,\quad |m|\le .5,\quad |l|\le 1.26,\qquad
 |V_r|=|N_r|=\sqrt{m^2+l^2}<1.36 .
$$
Since $T_r=-m N$ and $V$ initially points up, on $|r|\le .42$ we have
$$
 V_z\ge\cos(1.36r)>.84,\quad |N_z|\le\sin(1.36|r|),\quad
 |T_z|\le .34 r^2 .
$$

For $R=.296$ form the normal map $\Psi=F+\xi N$, $|\xi|\le R$. Its differential is nonsingular, and the vertical derivative with respect to $r$ is at least $.84-1.36R>0$. The heights at $r=\pm .42$ lie beyond $\pm .235$ respectively, by the lower bound
$$
 (1/1.36-R)\sin(1.36\cdot .42)>.235.
$$
Thus at any fixed height $|\zeta|\le .235$ and each $\xi$ the horizontal slice is parametrized by the entire $s$ circle.

We prove that all these slice curves are strictly convex and nested in order of $\xi$. The tangent at any point has direction $T-\eta V$, $\eta=T_z/V_z$, with $|\eta|<.072$. The shape operator of the offset in the same tangent plane is
$$
 S(I+\xi S)^{-1}=\frac{S-\xi I/4}{\det(I+\xi S)}.
$$
Its quadratic form on this direction has numerator bounded below by
$$
 1/5.04-.074-.072-(1.26+.074)(.072)^2>0.
$$
The unit normal of the plane curve is the normalized horizontal projection of $N$, so its signed curvature in this normal convention is positive. Its turning number is one by continuous deformation in $(\zeta,\xi)$ to the initial convex oval. In particular the curve is simple, strictly convex and the projected normal is outward. At a fixed horizontal normal direction the support derivative in $\xi$ equals $1/|N_{\rm hor}|>0$: the velocity of the support point has zero vertical component and scalar product one with $N$. The additional terms from varying the labels are tangent to the offset. Thus distinct offsets at this height have disjoint boundaries, proving injectivity of the normal map restricted to this slab. This is a statement about the actual spatial coordinates, including different normal distances and different polar labels.

On $|r|\le .16$, all normal centers have height at most $.16(1+1.36R)<.235$ in absolute value. From any belt point lift the segment to such a center, provided its length is less than $R$. The segment stays in the slab and the inverse coordinate $\xi$ has gradient $N$ of norm one, so no lift can leave through $|\xi|=R$. Compactness and the height bounds at $|r|=.42$ prevent any other exit. If the center were at distance $R$ on a different normal this would contradict injectivity. Hence **both ordered normal-ball inequalities** hold everywhere on the fixed belt $|r|\le .16$.

## The actual reach including the edges of a fixed material domain

Restrict for this purpose to $|r|\le r_0=.13$. All edges below are curves of constant $r$. If a point at distance $0<d_*<R$ has two nearest feet, their separation is less than $2R$. At either foot the equidistance identity for the chord $D$ to the other foot and unit vector $U$ toward the point is $U\cdot D=|D|^2/(2d_*)$. Interior feet are excluded by the preceding normal balls. At the top edge $U$ is a linear combination of $N,V$ with nonnegative coefficient of $V$. At the lower edge replace $V$ by $-V$.

For opposite edges the height difference is at least $2\sin(1.36r_0)/1.36>.258$. At the upper foot $V\cdot D\le -.258\cos(1.36r_0)+2R\sin(1.36r_0)<0$, so here too $U\cdot D\le |N\cdot D|$ and the normal balls suffice.

For two feet on the same edge we give a full space-curve bound. Use physical arclength on that edge. The tangent is $T$ and
$$
 T'=-kN-(f'/f)V,\quad |T'|<3.268,\quad |T_z|<.00575,\quad |T'_z|<.62 .
$$
The horizontal speed exceeds $.99998$. The horizontal projection has strictly positive curvature since $kV_z-(f'/f)N_z>0$ in the vertical component of $T\times T'$. Its turning number is one by deformation to the oval. The curvature is at most $|T'|/.99998^2<1/.305$. Hence its tangent circles of radius $.305$ are admissible on both sides. One direct proof for the inside is to subtract $.305$ from the positive radius-of-curvature function in normal angle. The remaining curve is closed and convex, and adding the disk recovers the original enclosed convex set.

Choose the edge arc of lesser projected turn $\alpha\le\pi$ and let its spatial length be $L$. Put $d_1=|D|<.592$. Integration of the projected tangent component along the bisector gives
$$
 d_1\ge .610\sin(\alpha/2),\qquad d_1\ge .99998L\cos(\alpha/2).
$$
For the horizontal normal at the first foot the absolute chord component is at most $d_1^2/.610$. The other unit direction normal to the spatial tangent can be taken to be the projection of the vertical axis perpendicular to $T$, normalized by the horizontal speed. Its absolute chord component is bounded by
$$
 \frac{1}{.99998}\min\left\{2(.00575)L,\ \tfrac12(.62+.00575\cdot3.268)L^2\right\}.
$$
Indeed its integrand is $(T_z(v)-T_z(0)\,T(0)\cdot T(v))/|T_{\rm hor}(0)|$, which vanishes at zero. For $d_1<.16$, the turn bound gives $L/d_1<1.037$ and the quadratic expression is below $.345d_1^2$. For $.16\le d_1<.592$, $L/d_1<4.16$ and the linear expression is below $.300d_1^2$. As
$$
 \sqrt{.610^{-2}+.345^2}<1/(2R),
$$
the full chord component orthogonal to $T$ is too small for the equidistance identity. This excludes the remaining feet and proves the claimed reach.

## Motion and reflected completion

Use the material label $s$ at time zero and evaluate the time-$t$ solution at $s+t\pi C/2$. This changes no metric coefficient. The two opposite long-axis labels start at separation $2p$ and end at $2q$. By the triangle inequality the maximum material error is at least $p-q=.895$ even for the full Euclidean group. On the fixed belt $|r|\le .13$ the time-zero diameter is at most
$$
 2\sqrt{(p+1.36(.13)^2/2)^2+.13^2}<2.86
$$
by integrating $V$ and its inclination bound. The waist is intrinsically characterized by maximal distance to the boundary, so the distinct ovals force different images of these compact belts.

For closure prescribe a disk on $r\ge0$ with outer two-jet
$$
 F=X,\quad F_s=T,\quad F_r=Z,\quad F_{ss}=-N/\rho_t,\quad
 F_{sr}=0,\quad F_{rr}=\rho_t N/4 ,
$$
where $Z$ is the upward unit vector. It may keep a positive width of the belt or use the initial jets alone. The other disk is its mirror in the horizontal plane. The jets match through order two. Require a regular pole, the same radial metric at every time, and positive height in the interior of the upper disk. In a general radial coordinate one can solve also for a common positive radial speed and then transfer to meridian distance. For an exact common metric completion the waist is again preserved by every inter-time congruence, by the [intrinsic pole argument](./R940-two-scalar-controls-preserve-the-axis-jets-and-force-distinct-images-of-every-radial-completion.md) with initial curvature $-1/4$ (constant negative curvature cannot produce a pole here). Thus the image discrepancy remains strictly positive. This inference needs an exact completion or a separate check for an approximate solution.

There is a useful simplification of the **remaining global tests** on this class of disks. Given embedding of the upper disk and an outward unit normal field $N$, it suffices for reach $R$ of the closed reflection to test its own two ordered tangent balls and the scalar inequality
$$
 Z\cdot F\ \ge\ R |Z\cdot N|
$$
on the upper disk. Necessity follows by taking the reflected point itself for every point of positive height. For sufficiency all centers $F\pm RN$ lie on or above the mirror, so the distance to any lower reflected point is at least the distance to its upper partner. Reflection supplies both orders from below. These ball inequalities imply reach on the closed surface by the nearest-foot identity. With the two vertical mirrors as well, the closed set is centrally symmetric and its diameter is twice the largest distance from zero. In particular a bound $|F_0|\le1.48$ suffices, with no diameter condition imposed on later times. This yields the target ratios from $.895>.3(2.96)$ and $.296=.1(2.96)$.

The open hyperbolic belts and the reduction do not establish the existence of the required **full** positive disks with one radial metric. The two-jet version leaves the curvature beyond the edge free to change sign.
