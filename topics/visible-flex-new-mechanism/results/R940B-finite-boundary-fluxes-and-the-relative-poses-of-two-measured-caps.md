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
