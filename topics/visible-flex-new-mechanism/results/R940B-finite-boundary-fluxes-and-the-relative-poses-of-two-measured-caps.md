# Finite boundary fluxes for choosing two physical cap poses on a nonrotational material

Consider a material annulus $A$ cut out of the fixed surface, with a positive $C^1$ metric $g$ and piecewise smooth boundary. Fix the registration of both circles. On them the physical traces are two given closed curves $x_0(p),x_1(p)$, each followed by its own proper rigid motion $R_i x_i+t_i$. The boundary orientation is the increasing $p$ direction on circle 1 and the opposite direction on circle 0. In this statement $R_i$ are actual spatial controls. The separate rigid fit in the definition of material displacement ranges over all of $O(3)$.

[R755](R755-vector-area-harmonic-energy-and-all-pose-budget.md) derived the full vector-area budget and center ellipsoid for a radial metric and circular traces. [R844](R844-complete-boundary-spectrum-for-the-actual-material-capacity-and-horizontal-position.md) and [R934](R934-dirichlet-energy-of-the-two-full-marked-boundaries.md) treated marked boundary spectra. The construction below uses arbitrary measured three-dimensional traces on an arbitrary fixed annular metric. It avoids solving for an exact conformal angle or asserting that a finite harmonic energy with prescribed boundary values bounds the minimum from below.

## A finite matrix controlled by boundary traces

Take one smooth closed one-form $d\chi$ of winding one, normalized by $\int_{\{i\}\times S^1} d\chi=1$ in the increasing boundary direction. One may take $\chi=p/(2\pi)$ locally in an angular chart. Take periodic single-valued smooth functions $\psi_j$ and put $\alpha_0=d\chi$, $\alpha_j=d\psi_j$. Assume that the chosen forms are linearly independent in $L^2_g$. Define

$$
G_{ij}=\int_A\langle\alpha_i,\alpha_j\rangle_g\,dA_g,
\qquad
J_j=\int_{\partial A}Y\alpha_j,
\qquad
M(Y)=\int_A dY\,g^{-1}dY^T\,dA_g .
$$

These formulas also apply to continuous piecewise differentiable single-valued potentials with matching traces across the pieces, and to a winding-one potential whose jumps across a chosen angular cut are a constant. For any spatial vector $v$, Stokes gives $v\cdot J_j=\int_A d(v\cdot Y)\wedge\alpha_j$. This is the metric $L^2$ pairing with $-*\alpha_j$ for the conventional positively oriented Hodge star. The rotated forms have the same Gram matrix $G$. Orthogonal projection in the Hilbert space of one-forms gives

$$
M(Y)\succeq JG^{-1}J^T .                                                  \tag{1}
$$

The sign convention for the common star drops out of (1). Enlarging the space of forms can only raise the right-hand side in Loewner order. The finite bound uses only the material metric in $G$, and only the two physical boundary traces in $J$. Periodic test forms with zero boundary tangential trace have $J_j=0$ but can improve (1) by reducing the energy needed for the other test forms' orthogonal representatives.

Write $G=\begin{pmatrix}G_{00}&k^T\\ k&G_p\end{pmatrix}$ and $J=[J_0,J_p]$. Put

$$
h=G_p^{-1}k,\quad q=G_{00}-k^T h>0,\quad
C=J_pG_p^{-1}J_p^T,\quad v=J_0-J_ph .
$$

For an empty periodic family take $q=G_{00},C=0,v=J_0$. Block elimination gives $JG^{-1}J^T=C+vv^T/q$. The boundary integrals of all the periodic differentials vanish on each separate circle. Therefore $J_p$, and hence $C$, are independent of both translations. For the coordinate $\chi_* = \chi-\sum h_j\psi_j$, set $m_i=\int_{S^1}x_i\,d\chi_*$. Each integral uses the increasing circle direction. The weights have total mass one and may be signed. Consequently

$$
v=(R_1m_1+t_1)-(R_0m_0+t_0).                                             \tag{2}
$$

Both $m_i$ refer to the same winding and the same angular period. Altering a marked boundary parameter without pulling back its test forms changes the calculation.

## Permitted center differences and a prescribed material chord

Let $a=\operatorname{area}_g(A)$ and $B=\tfrac12\int_{\partial A}Y\times dY$. The two closed curves make $B$ independent of both translations. For a regular $Y$ with $dY^TdY\preceq s g$, $s=1+\eta$, let $n$ be its oriented normal and $j=dA_Y/dA_g$. Then $j\le s$, $dYg^{-1}dY^T\preceq s(I-nn^T)$, and $B=\int_A jn\,dA_g$. Scalar Cauchy–Schwarz applied to each spatial component against an arbitrary fixed vector gives the R755 budget $M(Y)\preceq saI-BB^T/(sa)$. With

$$
H=saI-BB^T/(sa)-C,
$$

(1) and (2) require $H\succeq0$, $v\in\operatorname{ran}H$, and $v^T H^\dagger v\le q$. Conversely these three statements exactly characterize the translations allowed by this finite matrix inequality. If $H$ is singular the same formula applies in its range. The allowed set is the compact ellipsoid $\mathcal E=\{\sqrt q H^{1/2}z: |z|\le1\}$. Its support in direction $e$ is $\sqrt{q\, e^THe}$.

Take material markers in two rigid cap pieces, with local physical points $P_0,P_1$. They can lie inside their caps. Let $b=R_1(P_1-m_1)-R_0(P_0-m_0)$, so that their physical chord is $b+v$. Among all center translations allowed by the finite matrix budget, the lengths form the entire interval $[l_-,l_+]$, where

$$
l_+=\max_{|e|=1}\{e\cdot b+\sqrt{qe^THe}\},\qquad
l_-=\max_{|e|\le1}\{e\cdot b-\sqrt{qe^THe}\}.                          \tag{3}
$$

The first formula follows by taking the maximum of the linear support formula for length over two compact sets. For the second let $w$ be the nearest point to zero in $b+\mathcal E$. If $w=0$, every value in the maximum is nonpositive and $e=0$ gives zero. Otherwise $e=w/|w|$ satisfies $e\cdot x\ge |w|$ on this convex set by the nearest-point condition. This proves equality with $l_-$; the reverse inequality holds for every $|e|\le1$. Connectedness supplies every intermediate length. Any terminal pose can be translated to realize each allowed center vector in (2). This is a statement about the boundary model and its finite necessary inequality.

If the initial distance of the same two labels is $l_0$, any terminal distance $l$ gives $\delta_{\rm mat}\ge|l-l_0|/2$ by the reverse triangle inequality, for both components of $O(3)$. Thus (3) provides cap poses for a large-chord construction whenever an allowed endpoint length makes $|l-l_0|$ large enough. To certify a fraction of the true initial diameter one must use that diameter or a proved upper bound in this sufficient test. Exclusion of both extreme lengths for this one labelled pair only excludes that pair as the proposed witness.

## Using the physical field

At each actual time, take the original fixed metric and the true boundary traces at that time. For a chart change, pull the metric and the material curves back together, or integrate over the actual preimage annulus. A fixed finite angular rule and a mass matrix computed by floating quadrature can select a trial. The asserted inequality for every candidate requires enclosures of the actual integrals and a positive inverse bound for $G$ before such computations can certify exclusion.

One can choose any $e$ with $e^THe>0$ and use the explicit boundary-vector proposal $v=\pm\sqrt q\,He/\sqrt{e^THe}$. The two finite rigid poses, the connecting whole-surface field, its three metric entries, both principal curvatures, every ordered normal-ball test, and its full material correspondence must be evaluated together. The end poses alone do not provide a regular annulus spanning them. The interior Cartesian degrees of freedom remain available if a rigid-cap choice obstructs continuation.


## 4. Completing a spatial meridian with a positive speed and testing the remaining two metric components

The planar tangent-angle construction in [R938 on marked meridian moments](R938-complete-marked-meridian-moments-and-two-spatial-fields.md) uses a lower turning radius, positive residual length and two displacement moments. [R823 on spatial closure](R823-convex-three-component-world-closure-on-the-true-meridians.md) adjusts unit tangent directions at fixed speed. Here the prescribed indicatrix is any spatial curve on the unit sphere; its traversal speed varies. The material on the two-dimensional B annulus can have a mixed metric term and can depend on the full material angle. The cap positions may be different proper rigid motions of their original *material* cap traces.

Use coordinates $(s,p)\in[a,b]\times S^1$, put $l=\sqrt{g_{ss}}>0$, $h(s,p)=\int_a^s l(\xi,p)d\xi$, $L(p)=h(b,p)$. Fix a unit vector field $T(u,p)$ on a second copy of $[a,b]\times S^1$, two prescribed spatial ends $A(p),B(p)$, and $d=B-A$. Write $w=ds_{\rm arc}/du$ for physical length per auxiliary parameter. Choose a positive background $w_0$ equal to the prescribed speed on both open collars, and a nonnegative smooth density $b_0$ supported away from the collars. Let $K$ be the closed convex hull of the support of the pushforward of $b_0(u,p)du$ by $T(\cdot,p)$. Its affine hull is understood. At each angle and physical time set

$$
 M=L-\int_a^b w_0,\qquad v=\big(d-\int_a^b w_0T\big)/M .
$$

For $M>0$, existence of $w=w_0+M f$, where $f$ is a probability density positive relative to $b_0du$ on its support, with $\int w=L$ and $\int wT=d$, is equivalent to $v\in\operatorname{ri} K$. Indeed a supporting linear functional nonconstant on the support has strict inequality at such a mean. For sufficiency choose

$$
 f=\frac{b_0 e^{\lambda\cdot T}}{\int b_0e^{\lambda\cdot T}}.
$$

On the linear space parallel to $\operatorname{aff}K$ the Hessian of $\log\int b_0e^{\lambda\cdot T}-\lambda\cdot v$ is the covariance of $T$ and is positive definite. Its coercivity follows from the same interior argument as in R938: the support exceeds $e\cdot v$ by a common positive amount in every unit direction $e$ of that space. For each $e$ this holds on a set of positive measure and persists for a neighborhood of $e$. A finite cover supplies a common positive lower mass, and hence a linear lower bound along all sufficiently long rays. The unique minimizer gives the desired mean. For zero affine dimension any normalized positive density does the job and the multiplier space is zero. At $M=0$ the only nonnegative excess with that total is zero and the original background displacement must itself match. An outside-hull exclusion applies only to this chosen tangent indicatrix and speed floor.

Assume enough smoothness of the inputs to take the derivatives below. On a parameter region of constant affine rank with a smooth local basis and a strict interior margin, the implicit function theorem supplies all required derivatives. Periodicity of the density follows from uniqueness. A change of affine rank needs an additional argument. For example, if $T=c+D\widetilde T$ and $v=c+D\tilde v$ in world coordinates, with smooth $(c,D,\widetilde T,\tilde v)$ and a uniformly nondegenerate strict moment problem for $\widetilde T$, solve that normalized problem even at parameters where $D$ loses rank. The resulting density still has physical mean $v$, since the displayed affine identities hold there as well. A tiny covariance eigenvalue of a sampled curve does not prove such a smooth factorization. To retain the exact initial body at time zero, choose $T=X_{0,u}/l$ there and arrange $w_0+M b_0/\int b_0=l$ pointwise there; then the zero multiplier gives the original density. A proposed speed floor incompatible with this identity requires a different floor or a different construction.

Put $H(u,p)=\int_a^u w$, $Z(u,p)=A(p)+\int_a^u wT$, and let $u(s,p)$ solve $H(u,p)=h(s,p)$. Positive $w$ gives one true inverse. The spatial position $Y=Z(u(s,p),p)$ has $Y_s=lT$, so the actual radial Gram entry is exactly $g_{ss}$. Suppose on each prescribed open collar $w_0=l$ and $T$ equals the derivative of the prescribed cap divided by $l$ in the auxiliary coordinate. Then $u=s$ follows there from $w=l$ and the two end total lengths. The displacement equation gives both original cap positions, hence the full position and all five first and second material derivatives agree there. If $w_0\ge r|T_u|$ everywhere, the physical curvature of each entire meridian is at most $1/r$ since its arclength derivative of tangent is $T_u/w$. This is a sufficient bound for the meridional curve; the principal curvatures in arbitrary surface directions and the nonlocal ordered normal balls still require evaluation.

For an explicit test of the remaining first form let $\beta=g_{sp}/l$, $m=(g_{pp}-\beta^2)^{1/2}$, and take all derivatives $Z_p,H_p$ at fixed $u$, evaluated at the inverse. Then
$$
 Y_p=Z_p+T(h_p-H_p),\qquad
 q=\frac{T\cdot Z_p+h_p-H_p-\beta}{m},\qquad
 v_\perp=\frac{|Z_p-(T\cdot Z_p)T|}{m}.
$$
In the orthonormal material directions $l^{-1}\partial_s$ and $m^{-1}(\partial_p-\beta l^{-1}\partial_s)$ the actual Gram is exactly
$$
 \begin{pmatrix}1&q\\ q&q^2+v_\perp^2\end{pmatrix}.
$$
The two $2\times2$ determinant tests, also used for angular registration in R937, give for $0<\eta<1$ the equivalent inequalities
$$
 (1-\eta)q^2\le\eta(v_\perp^2-1+\eta),\qquad
 (1+\eta)q^2\le\eta(1+\eta-v_\perp^2).
$$
At zero error they read $q=0$ and $v_\perp=1$ by the matrix identity itself. The angle derivative of the *variable* material clock, including $h_p$, is present in these tests. Positive quadrature and a converged moment residual give the corresponding finite moments. Between angles, times or radial nodes, any specified finite positional interpolant has its own two-jets and must be checked as that same position.


## 5. Finite changes of the two transverse metric entries with all meridian moments fixed

Keep the physical unit tangent indicatrix $T(u,p,t)$, the prescribed meridian length, both physical ends and the background speed of §4. Write $\rho=w-w_0\geq0$ for the free part of an already closed positive-speed solution. It vanishes on the prescribed collars. [R938 on two meridian fields](R938-complete-marked-meridian-moments-and-two-spatial-fields.md) varies the positive density of a planar indicatrix, recomputes its moments and differentiates the material clock. Here a finite linear family preserves all three spatial displacement moments without another nonlinear solve. It can cross changes of affine rank in a smooth input.

Let $b=(b_1,\ldots,b_d)^T$ be fixed smooth scalar functions with $|b(u)|_2\leq1$. Bernstein basis functions on the interval satisfy this because they are nonnegative and sum to one. For $m=(1,T^T)^T$ put
$$
 A=\int \rho\,m b^T\,du,\qquad G=AA^T,\qquad
 P_\epsilon(A)=\frac{\det(G)I_d-A^T\operatorname{adj}(G)A}{\det(G)+\epsilon},
 \qquad \epsilon>0 .
$$
The identity $G\operatorname{adj}(G)=\det(G)I_4$ gives $AP_\epsilon=0$. For rank four the operator is the orthogonal projection onto $\ker A$ times $\det(G)/(\det(G)+\epsilon)$. At lower rank its numerator vanishes: this follows by continuity from the full-rank formula and its norm bound when $d\ge4$. Equivalently, the columns of $\operatorname{adj}(G)$ lie in $\ker G=\ker A^T$ when $\det G=0$. Thus it is a smooth, symmetric positive contraction for every $A$, including at rank changes. Dividing the four rows by a common smooth positive mass or a fixed invertible normalization preserves the identity $AP_\epsilon=0$. This particular filter can discard directions at rank loss. An exactly known smooth lower-dimensional description may instead use its independent moment rows as in §4.

Choose a smooth $c(p,t)\in\mathbb R^d$ with norm strictly below one and set
$$
 w_c=w+\rho\, b^T P_\epsilon c .
$$
Then $w_c\ge w_0+(1-\lVert c\rVert)\rho$, $\int w_c=\int w$, and $\int w_cT=\int wT$. The same physical collar positions and initial body persist if $c(\cdot,0)=0$. The background radius bound on curve curvature persists pointwise whenever it was present. On the full-rank set this explores every moment-null direction among the specified finite basis functions, up to scaling. A uniform positive residual density is unnecessary at a clamped end. If the speed, profiles and indicatrix are smooth in all parameters and the positive speed lower bound is uniform, the same is true for the inverse material clock and resulting position. The final two-dimensional immersion, principal curvatures and nonlocal ball conditions remain separate requirements.

More explicitly, write $\delta w=\rho\, b^TP_\epsilon c$ for a direction, $Q(u)=\int_a^u\delta w$ and $u=u(s,p,t)$ for the unperturbed inverse clock. At fixed material labels the first derivatives of the position and the material radial column are
$$
 \delta Y=\int_a^u\delta w(v)\,[T(v)-T(u)]\,dv,\qquad
 \delta Y_s=-l\,T_u(u)\,Q(u)/w(u).
$$
Indeed $\delta u=-Q(u)/w(u)$ while $Z_u=wT$ and $Y_s=lT$. Both boundary variations vanish. Differentiating the first formula in $p$ at fixed $s$ gives $\delta Y_p$, including the angular derivative of the inverse. Hence $\delta g_{sp}=\delta Y_s\cdot Y_p+Y_s\cdot\delta Y_p$ and $\delta g_{pp}=2Y_p\cdot\delta Y_p$. The finite reconstruction retains exactly $g_{ss}$ for a continuous unit indicatrix; the two remaining entries must be measured at the finite new speed instead of extrapolating their first derivatives.

There is a consistent discrete version. Keep the common positive radial quadrature, and interpolate $V=wT$ and $w$ linearly between successive nodes. For an inverse evaluation between two nodes let $\tau=V/w$ denote the quotient of those two interpolants. Its norm can differ from one. The exact derivative of this *discrete* position at a fixed material radius is $\delta Y=\int\delta V-\tau\int\delta w$ with upper limit at the same unperturbed inverse. The radial derivative varies by
$$
 \delta Y_s=l\{(\delta V-\tau\,\delta w)/w
            -(V_u-\tau w_u)(\int\delta w)/w^2\}.
$$
At knots one can use a one-sided directional model and check the recomputed finite candidate on both neighboring cells. These expressions use the same primitives as the discrete position. A common periodic angular interpolant supplies transverse rows on a chosen rule. Solving those rows, taking a toleranced numerical rank, or observing a reduction there is a construction of a candidate. Its actual global space-time representation still requires its own two-jets, metric, material-amplitude and rolling-ball measurements.

## 6. Recovering the transverse tangent and the material clock together

Consider one positive-definite $C^1$ target metric on a material annulus with coordinates $(s,p)$, where $p$ has period $2\pi$. The calculation applies separately at each time of a specified family. Write
$$
 a=\sqrt{g_{ss}},\qquad c=g_{sp}/a,\qquad b=\sqrt{g_{pp}-c^2},
 \qquad A=(c_s-a_p)/b .
$$
Fix a $C^1$ field of spatial unit directions $T(u,p)$, periodic in $p$. Its bearing can be fully three-dimensional. The coordinate $u$ follows a chosen physical meridian. We seek a strictly increasing clock $u=u(s,p)$, with $u_s>0$, and a position whose radial tangent is $X_s=aT(u,p)$. A specified initial curve $X_\ell(p)$ fixes the translation on every meridian. Write $U(s,p)$ for a unit vector perpendicular to $T(u,p)$ and put $\gamma=T_u\cdot U$, with $T_p$ always taken at fixed $u$. The desired other tangent is $X_p=cT+bU$. No symmetry of the prescribed metric or the boundary curves is assumed.

On any region where $\gamma\ne0$, the two tangents satisfy the following radial equations and one transverse compatibility condition.
$$
 \begin{split}
 u_s&=A/\gamma,\qquad d=(b_s-a T_p\cdot U)/\gamma,\\
 U_s&=(a T_p+dT_u-b_s U)/b-AT,\\
 u_p&=(c u_s+d)/a .
 \end{split}
$$
In particular the radial right hand sides depend only on $(s,p,u,U)$. They use the two first derivatives of the prescribed unit tangent and first derivatives of the target metric. They apply on patches of either sign of $\gamma$ where $A/\gamma>0$. Continuous radial right hand sides give the usual local existence for the ordinary differential equation. Local Lipschitz dependence on $(u,U)$ gives uniqueness. The transverse test is a condition on the actual $p$ derivative of the resulting field. When that derivative is needed, use a solution differentiable in $p$, for example under the usual $C^1$ parameter dependence of the radial initial data and right hand sides. No differentiability of spatial torsion is required.

To prove the equations, equate $\partial_p(aT)$ and $\partial_s(cT+bU)$. Their components along $T$ and $U$ use $U_s\cdot T=-u_s \gamma$ and $U_s\cdot U=0$. This gives $\gamma u_s=A$ and $\gamma(a u_p-c u_s)=b_s-aT_p\cdot U$. The full vector identity then gives the displayed equation for $U_s$. Conversely the radial vector field is tangent to the constraints $|U|=1$ and $U\cdot T(u,p)=0$. Substitution shows that the two proposed tangent fields commute under the displayed transverse condition, in the sense $\partial_p(aT)=\partial_s(cT+bU)$. Suppose that $X_\ell'=cT+bU$ at the initial circle. The single-valued periodic position
$$
 X(s,p)=X_\ell(p)+\int_\ell^s a(\xi,p) T(u(\xi,p),p)\,d\xi
$$
then has precisely the two proposed derivatives and hence the full prescribed metric. This also proves $C^2$ regularity when those two tangent fields are $C^1$. Periodic fields and the periodic initial position supply the angular period. An outgoing prescribed cap or a second integration from the opposite end still requires the same actual position and the required seam traces. Agreement on a common open collar supplies those traces. At an isolated seam the two constructions must separately match position, both first derivatives and all three second derivatives.

There is a division-free version valid even at $\gamma=0$. Keep $v=u_s>0$ and $d=a u_p-cv$ as fields and require
$$
 \gamma v=A,\qquad \gamma d=b_s-aT_p\cdot U,\qquad
 b U_s=aT_p+dT_u-b_sU-bAT .
$$
The same proof gives necessity and sufficiency with the stated boundary data. At a zero of $\gamma$ both right hand sides of the scalar equations must vanish. This observation does not select $v$ or $d$ at such a point. On an open region with $A=0$ and $T_u\ne0$, strict clock monotonicity instead forces
$$
 U=\epsilon\,\frac{T\times T_u}{|T_u|},\qquad b_s=a T_p\cdot U ,
$$
where the sign $\epsilon$ is constant on each connected component. The remaining vector and clock equations still apply. A radial solver can use the division-free residual on this region and across transitions. A solution in a single region with $\gamma\ne0$ supplies no extension across its boundary by itself.

The target reach also constrains the rate without using third derivatives. For an exact solution, the physical arclength derivative of the unit meridian tangent is $vT_u/a$. Its component along $U$ is $A/a$. Its component along the surface normal is a normal curvature and has absolute value at most $1/\tau$ when the surface has reach at least $\tau$. Pythagoras gives
$$
 |A|\ \le\ |T_u|v\ \le\ \sqrt{A^2+(a/\tau)^2}.
$$
In the notation of §4, $w=a/v$ at the corresponding $(s,p)$. When $A\ne0$ this gives both a lower and an upper allowable density,
$$
 \frac{a|T_u|}{\sqrt{A^2+(a/\tau)^2}}\le w\le
 \frac{a|T_u|}{|A|}.
$$
For $A=0$ only the lower inequality is needed. In particular bounding the whole ambient curvature of every prescribed meridian by $1/\tau$ is a stronger possible design restriction when its intrinsic geodesic curvature is nonzero. These necessary rates concern an exact metric and a prescribed tangent family. An approximation in the three metric components alone does not control its normal curvature.

There is also a sufficient error bound for an actual reconstructed position. For differentiable trial fields with $|T|=|U|=1$ and $T\cdot U=0$, define
$$
 R=-bAT+(a u_p-c u_s)T_u+aT_p-b_sU-bU_s .
$$
The error $H=X_p-cT-bU$ of the position obtained by the integral satisfies $H_s=R$, including where $\gamma=0$. Hence
$$
 |H(s,p)|\le |X_\ell'(p)-(cT+bU)(\ell,p)|
              +\int_\ell^s |R(\xi,p)|\,d\xi .
$$
For an exact integration of the two radial equations on a regular patch, $R=aT_u[u_p-(cu_s+d)/a]$. In the material frame dual to $a\,ds+c\,dp,\ b\,dp$, the actual derivative matrix has columns $T$ and $U+H/b$. Its distance in operator norm from the isometric two-frame $(T,U)$ is $|H|/b$. Thus a uniform upper bound $\zeta$ on the right hand side of the previous estimate divided by the actual $b(s,p)$ gives
$$
 \|g^{-1/2}(dX^\top dX-g)g^{-1/2}\|_{\rm op}\le 2\zeta+\zeta^2 .
$$
For reverse radial integration one uses the absolute integral along the reversed segment. A directed supremum and integration error estimate would be needed to apply this continuous bound to a numerical field. Periodic interpolants, discrete derivatives and a numerical solve can instead supply candidate positions through the construction in §5. Normal-ball, diameter, aligned material displacement and genuine image noncongruence continue to refer to the same full physical family.

### The total turn and two-sided moment test for a prescribed tangent path

The [measured meridian curvature budget](R938-the-measured-meridian-curvature-budget-and-a-finite-three-moment-position-primitive.md) already gives the upper bound on space curvature by its decomposition into geodesic and normal curvature. For a prescribed spatial tangent path this gives a useful clock and a convex restriction on its endpoint displacement. On a single meridian put $k(u)=|T_u(u,p)|$ and suppress $p$. The pointwise bounds of §6 imply
$$
 \int_{s_0}^{s_1}|A|\,ds\ \le\ \int_{u_0}^{u_1}k(u)\,du
 \ \le\ \int_{s_0}^{s_1}\sqrt{A^2+(a/\tau)^2}\,ds .
$$
They apply between any two specified matching labels. Conversely, if $k>0$ on this compact segment and the total lies strictly between the two bounds, a positive $C^1$ clock meets the *two scalar rate inequalities*. Let $h_-=|A|$, $h_+=\sqrt{A^2+(a/\tau)^2}$, and take the unique constant $\lambda\in(0,1)$ for which $\int [h_-+\lambda(h_+-h_-)]=\int k$. Define $W(u)=\int_{u_0}^u k(v)\,dv$. Then
$$
 u(s)=W^{-1}\left(\int_{s_0}^s [h_-+\lambda(h_+-h_-)]\,d\xi\right).
$$
The integrand is positive because $a,\tau>0$. Its continuity suffices for a $C^1$ increasing clock. In general the clock must still match the actual two cap traces, spatial displacement and the transverse compatibility equation. Prescribed end collars can be kept by solving on the free interior and matching their traces there. Equality or zeros of $k$ require the original rate inequalities without division.

For a segment with constant nonzero geodesic-curvature magnitude $\kappa=|A|/a$ and positive $k$, the bounds on the physical speed in tangent-path coordinates become
$$
 l(u)=\frac{k(u)}{\sqrt{\kappa^2+\tau^{-2}}}
 \ \le\ w(u)\ \le\
 h(u)=\frac{k(u)}{\kappa}.
$$
The total physical length $L=\int a\,ds$ and displacement $d$ between the true cap endpoints must be attained by the *same* $w$. On any prescribed open collar first subtract the known contribution to the four moments. For the remaining interval set $f(u)=(1,T(u,p))\in\mathbb R^4$ and $m=(L,d)$ after that subtraction. More generally allow continuous $0<l\le h$, including a common fixed collar value. The complete condition for a measurable density with $l\le w\le h$ and $\int wf=m$ is
$$
 \left|\xi\cdot\left(m-\int \tfrac12(l+h)f\right)\right|
 \le\int \tfrac12(h-l)|\xi\cdot f|\qquad\text{for every }\xi\in\mathbb R^4.
$$
Indeed the box $0\le v\le1$ is weak-star compact in $L^\infty$. Its image under $v\mapsto\int[l+(h-l)v]f$ is compact and convex. Its centered support function is the integral on the right, attained by choosing the appropriate endpoint on each sign of $\xi\cdot f$. Separation proves the assertion, including lower-dimensional moment ranges.

In the relative interior there is a constructive smooth-density version. Let $V$ be the linear span of the essential values of $(h-l)f$. On $V$, minimize
$$
 \int (h-l)\log(1+\exp(\xi\cdot f))-\xi\cdot\left(m-\int lf\right).
$$
Its Hessian is positive definite there because the logistic derivative is everywhere positive and each nonzero direction in $V$ sees a nonzero squared evaluation on a set of positive $(h-l)\,du$ measure. The relative-interior assumption gives a positive ball about $m$ in the affine moment range. The support function of that ball and $\log(1+e^t)\ge\max(0,t)$ give coercivity on $V$. The unique minimum yields the density
$$
 w=l+(h-l)\frac{\exp(\xi\cdot f)}{1+\exp(\xi\cdot f)} .
$$
For $V=\{0\}$ the fixed moment must equal $\int lf$ and $w=l$ suffices. The constructed density is strictly between the bounds where they differ and has the regularity of $l,h,T$ in $u$. Where $h=l$ on an end neighborhood the prescribed density is untouched. Smooth parameter dependence across bearings or time requires a persistent span with a nonsingular restricted Hessian and the stated regular input. Boundary points of the closed moment range can require saturated speeds.

When $\kappa$ varies and its positive minimum and maximum on the target segment are $\kappa_-$ and $\kappa_+$, a necessary outer box uses $l=k/\sqrt{\kappa_+^2+\tau^{-2}}$ and $h=k/\kappa_-$. A sufficient inner box for the two rate inequalities alone uses $l=k/\sqrt{\kappa_-^2+\tau^{-2}}$ and $h=k/\kappa_+$, provided $l\le h$. Indeed for each actual label the required lower density decreases with its $\kappa$, and the required upper density also decreases with $\kappa$. For a positive admissible inner-box density, its cumulative length in $u$ and the target cumulative length in $s$ determine the same increasing clock as in §4. If $\kappa_-=0$ the outer box supplies no finite upper endpoint through this argument. One may still use the full un-divided rate condition or subdivide at known matching labels. A positive box test supplies no transverse metric or rolling-ball certificate. A negative numerical test without a directed separating functional and integration errors supplies no exclusion.

## 7. Transverse transport where the original meridians are geodesics

Use the notation of Section 6 and a tangent indicatrix $T(u,p)$ with $h=|T_u|>0$. For this subsection assume $T$ has two continuous derivatives with respect to $u$ and a continuous derivative with respect to $p$. The quantities below also require the displayed first derivatives of the spatial and material fields. For the statement at a crossing assume additionally that $A_s$, $u_{ss}$ and the differentiable angle of $U$ exist. The undivided first-order vector equations of Section 6 continue to apply with the lower regularity stated there.

Write $\ell=T_u/h$, $k=T\times\ell$, and $\omega=\ell_u\cdot k=T_{uu}\cdot k/h$. At fixed $p$, the moving frame satisfies
$$
 T_u=h\ell,\qquad \ell_u=-hT+\omega k,\qquad k_u=-\omega\ell .
$$
On any open band where the radial coordinate curves are $g$-geodesics up to parametrization, $A=0$. If $u_s>0$, the first equation in Section 6 forces $\ell\cdot U=0$. Hence $U=\epsilon k$, where $\epsilon\in\{1,-1\}$ is constant on each connected band with $h>0$. Taking the $k$ and $\ell$ components of
$$
 bU_s=-bA T+(a u_p-c u_s)T_u+aT_p-b_s U
$$
gives two equations on the same clock,
$$
 b_s=\epsilon a\,T_p\cdot k,\qquad
 u_p-\frac{c-\epsilon b\omega/h}{a}\,u_s=-\frac{T_p\cdot\ell}{h}.
$$
All indicatrix quantities are evaluated at $(u(s,p),p)$, and $T_p$ on the right denotes the derivative holding $u$ fixed. Conversely these equations, $A=0$ and $u_s>0$ imply the vector equation and $u_s T_u\cdot U=A$. They therefore give the full local mixed-derivative compatibility for the two tangents. Reconstruction on a full annulus also requires zero period of the angular position differential and the boundary traces of Section 6. For $\epsilon=-1$ the induced orientation of $U$ is retained throughout the connected band.

At a point of a crossing where $A=0$ but $A_s$ can be nonzero, write locally $U=\cos\psi\,\ell+\sin\psi\,k$. At the crossing $\sin\psi=\epsilon$ and differentiating $A=h u_s\cos\psi$ gives $\psi_s=-A_s/(\epsilon h u_s)$. The $k$ equation is unchanged there. Substituting $U_s\cdot\ell=-\epsilon(\psi_s+\omega u_s)$ into the other component gives
$$
 u_p=\frac{c-\epsilon b\omega/h}{a}\,u_s-\frac{T_p\cdot\ell}{h}
       +\frac{b A_s}{a h^2 u_s}.
$$
This formula prescribes a condition at the crossing; it does not extend an isolated $A=0$ point to an open geodesic band. Both alternatives derive from one physical coframe. For approximately geodesic sample cells a fit can use the two signs and the two multiplied residuals as trial directions, then evaluate the original undivided equations and integrate one physical position. The analytic proof for $A=0$ alone supplies neither the size of the residual between those samples nor a conclusion about the whole moving shell.
