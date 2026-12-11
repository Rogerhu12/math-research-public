# A rotation and two genuine physical sections determine the full tensor window on their entire straight interpolation

Let $X,Y:M\to\mathbb R^3$ be two spatial $C^2$ maps in the same material coordinates, and fix a single target metric $g$. Choose one $R\in SO(3)$ for the entire material surface. Translations can be arbitrary constants at the two ends. Along $Z_s=(1-s)X+sRY$, $0\le s\le1$, put $G_X=dX^\top dX$, $G_Y=dY^\top dY$ and $D_R=(dX-RdY)^\top(dX-RdY)$. Then
$$G_s=(1-s)G_X+sG_Y-s(1-s)D_R.$$
Consequently $G_s\preceq u g$ throughout precisely when both endpoints satisfy this bound. Write $A=G_X-l g$, $B=G_Y-l g$. The complete lower window $G_s\succeq l g$ throughout is equivalent to $A,B\succeq0$ together with the following test at every material point and every tangent vector $v$:
$$D_R(v,v)\le\big(\sqrt{A(v,v)}+\sqrt{B(v,v)}\big)^2.$$
For $0<s<1$, divide the lower window evaluated at $v$ by $s(1-s)$. The infimum of $A(v,v)/s+B(v,v)/(1-s)$ is the right side, including a one-sided limit when a slack is zero. In particular when both endpoint metrics equal $g$ and $l=1$, exact preservation on the whole straight interpolation forces $dX=RdY$ on each connected component.

There is also a two-polynomial implementation of the all-time directional test at a site. Set $C=\operatorname{sym}(dX^\top R dY)-l g$. Then
$$M(s)=(1-s)^2 A+2s(1-s)C+s^2B.$$
A real symmetric $2\times2$ matrix is positive semidefinite exactly when its trace and determinant are nonnegative. Here the trace has degree at most two and the determinant at most four. Endpoints and the real roots in $(0,1)$ of their respective derivatives suffice to test the lower window. A directed alternative uses Bernstein coefficients on successive time halves. Both tests include every time. The material coordinate and $R$ must agree between all entries of the polynomial.

If the upper window holds at the endpoints, the lower window is an intersection of affine inequalities in the entries of $R$, since $C$ is linear in $R$. The convex hull of rotations is useful when finding candidates. The final interpolation uses an actual rotation. Its second form and ordered-foot conditions are independent obligations. For example at a fixed ordered material pair the material tangent vectors and chord are affine in $s$. The unnormalized normal $N$ is quadratic, so the two signed ordinary ball tests reduce to nonnegativity of $|N|^2|d|^4-4r^2(N\cdot d)^2$, of degree at most eight, provided the section is immersed. For both local curvature signs put $J=|N|^2$, $B_{ij}=N\cdot\partial_{ij}Z$, $T=dZ$, and $G=T^\top T$. On $J>0$ the two focal bounds are equivalent to
$$J^2 G-r^2B\operatorname{adj}(G)B\succeq0.$$
Its entries have degree at most ten. This follows by squaring the two-sided bound for the symmetric shape operator in the $G$ inner product.

On an open time interval a sequence of edges may choose its relative poses independently. Give the shared section at the start of an edge the rigid pose prescribed by the preceding edge. Apply that pose to the whole next interpolation. The endpoint now has the preceding pose composed with the chosen relative pose. Induction gives an actual continuous family in spatial $C^2$, and the end section has its prescribed intrinsic metric and its original image up to rigid motion. The signed marked displacement minimized over each determinant class and the unmarked motion modulo rigid motion are unchanged if each end is reposed by a proper Euclidean motion. A closed time loop with a prescribed terminal pose would require a separate end condition.

These statements apply to interpolation of the actual registered physical positions. Interpolating raw spline controls before a varying conformal map, area normalization or material shear defines a different movie. It has a separate [nonadjacent-knot construction](R940-an-exact-bottleneck-recursion-selects-a-single-continuous-world-and-material-torus-from-the-actual-integer-time-knots.md).


For numerical screening on a material site the interval error can be bounded without locating any polynomial roots. Whiten the tangents in $g$, let $T_1-T_0=D$, and sample the tangents at uniform spacing $h$ in the interpolation parameter. On each small interval the difference between the linearly interpolated endpoint Grams and the true Gram is a positive matrix bounded by $h^2 DD^\top/4$. The least sampled eigenvalue minus $h^2\|D\|_{\mathrm{op}}^2/4$ therefore bounds the least eigenvalue throughout that interval from below. The upper eigenvalue over the entire edge is attained at an endpoint. A finite implementation reports both the sampled lower bound on the peak error and its interpolation allowance. It still has to cover the unsampled material positions and enclose any numerical jet and area errors before the result can certify the whole manifold.

A sequence may use $s=10u^3-15u^4+6u^5$ as the local time law, with $u$ the affine time fraction. This gives zero first and second time derivatives of the moving positions at both ends of every edge without changing their full range of shapes. When a smooth exact fixed-metric path is being approximated, the number of physical edges may increase while the target metric stays fixed. A uniform positive reach margin is needed to infer feasibility of interpolants from convergence in spatial $C^2$ alone.


## One shared material tangent correction across an edge

For $i=0,1$, let $T_i$ be the spatial tangent map, and let $u_i,z_i$ be two endpoint vectors. For a material tangent coefficient $a$ and $\rho>0$ write $m_i(a)=|u_i|^2-\rho|z_i-T_i a|$. Whenever $m_0,m_1\ge0$ and
$$ |u_0-Ru_1|^2\le(\sqrt{m_0(a)}+\sqrt{m_1(a)})^2, $$
the interpolated vectors satisfy $\rho|z_s-T_s a|\le |u_s|^2$ for all $s$. Indeed the norm on the left is bounded by the interpolation of its endpoint values. The squared norm on the right is the interpolation of its endpoint values minus $s(1-s)|u_0-Ru_1|^2$. The same scalar minimization as in the tensor test proves the claim. One may choose $a$ separately at each material pair or direction. A single $R$ applies to the entire edge.

For an ordered chord use $u_i=z_i=X_i(q)-X_i(p)$, $T_i=dX_i(p)$ and $\rho=2r$. For a focal direction use $u_i=T_i v$, $z_i=\partial^2_{vv}X_i$ and $\rho=r$ in common material coordinates. The normal component of $z_s-T_s a$ equals that of $z_s$. Thus these are sufficient conditions for both signs of the full-time tests. A failed sufficient condition alone does not show the physical edge violates the radius.

The largest resulting right side over all $a$ needs only a one-dimensional search. Put $G_i=T_i^\top T_i$ and $b_i=T_i^\top z_i$. Every maximizing pair of squared residuals belongs to the lower Pareto boundary of $(|z_0-T_0a|^2,|z_1-T_1a|^2)$. Its upper image, obtained by allowing nonnegative increases in both residuals, is convex by convexity of squared norms, and closed by positive definiteness of the endpoint Grams. A supporting line at a Pareto point has nonnegative weights $w,1-w$ after normalization. Strict convexity gives its unique minimizing coefficient
$$a(w)=(wG_0+(1-w)G_1)^{-1}(w b_0+(1-w)b_1),\qquad 0\le w\le 1.$$
The feasible set of $a$ is compact when nonempty, and the squared margin is strictly decreasing in either squared residual on its domain. Thus no maximizing pair is lost. Testing finitely many $w$ provides attainable sufficient margins, with no need to certify the continuous maximizer. Each resulting row is affine in the relative rotation. The physical selection procedure combines these rows with the directional Gram rows, solves on actual proper rotations, then independently evaluates the new integrable interpolation on the full test sets.


The physical computation also admits separate world and material changes at the two endpoint vertices. Each possible endpoint is an actual dyadic displacement and a complete anchored material shear from the previously returned physical fields. For each pair the algorithm computes new directed diameter and motion bounds before allowing it in a time path. The sampled normal ratios on an interior edge scale with that pair's diameter; the normal calculation, including its contact search, is independent of that radius. Pose products preserve the endpoint bounds for the selected modified pair. The all-time spectral upper test keeps the same fixed reference tensor even when the initial section changes. The selected changed endpoints admit a separate directed Dirichlet matrix integration directly on their raw Cartesian controls.


### Uniform refinement and the number of edges

Suppose a movie uses $m$ of these physical straight edges and satisfies $(1-\varepsilon)g\preceq G_s\preceq(1+\varepsilon)g$ throughout. At the midpoint of each edge the exact Gram identity gives
$$\|dX-RdY\|_{g,\mathrm{op}}\le\sqrt{8\varepsilon}.$$
After propagating the endpoint poses the final-minus-initial position map is $m\sqrt{8\varepsilon}$-Lipschitz on $(M,g)$. Its image has diameter at most $m\sqrt{8\varepsilon}\operatorname{diam}_g M$. A bounded subset of $\mathbb R^3$ of diameter $d$ has an enclosing ball of radius at most $\sqrt{3/8}\,d$. Indeed the center of its smallest enclosing ball is a convex combination of at most four supporting points. The squared radius is their weighted variance, at most $(1-\sum w_i^2)d^2/2\le3d^2/8$. Translating by that enclosing-ball center therefore proves
$$\delta_{\rm mat}\le m\sqrt{3\varepsilon/(1-\varepsilon)}\;\operatorname{diam}_{G_0}M.$$
The estimate also bounds the witness minimized over proper rigid motions when all the edge poses are proper. Thus a certified endpoint marked motion $L$ and any upper intrinsic diameter $U$ enforce $\varepsilon\ge L^2/(L^2+3m^2U^2)$. A sequence approaching exact common metric at fixed positive macro motion must refine its number of straight physical edges or introduce new nonlinear sections. This conclusion applies to the polygonal interpolants.

The implementation bounds the initial intrinsic diameter independently of the material shear by using the raw initial torus parameters. Each shortest coordinate lift has both increments in $[-1/2,1/2]$. It suffices to bound one half of $\max\{|F_u+F_v|,|F_u-F_v|\}$ on the periodic sheet. Each raw Cartesian derivative is a positive spline average of first differences. Any two contributing first differences at the same station differ in their two lattice indices by at most eight, since the spline degree is five. Maximizing the norms of their sums and differences in this enlarged neighborhood bounds both directional derivatives. The ambient conformal factor is bounded above by $(1-|b|\sup|X|)^{-2}$. The positive initial area scale cancels in $L/U$. This produces an independent edge-count requirement with directed inputs on the actually selected initial surface.

## All interpolation times at a fixed material site

With each time measured by the interpolation fraction $v\in[0,1]$, the two tangent rows $a(v),b(v)$ and all three spatial second derivatives are affine in $v$. Even after a smooth change of the time clock, their ranges are the same. For tangent rows whitened by the fixed metric, put $T=|a|^2+|b|^2$ and $D=|a\times b|^2$. The lower threshold $\ell=1-\epsilon$ holds exactly when $T-2\ell\ge0$ and $D-\ell T+\ell^2\ge0$ on the whole interval. These have degrees at most two and four. The upper threshold $1+\epsilon$ needs the two endpoints because the Gram matrix is matrix-convex in $v$. All directions in the material tangent plane are included.

For the physical rows before whitening write $G=(a,b)(a,b)^T$, $N=a\times b$, $D=|N|^2$, $B_{ij}=N\cdot F_{ij}$, and $P=\operatorname{tr}(\operatorname{adj}(G)B)$. At an immersion $D>0$. The two focal windows $|r\kappa_i|\le1$ are equivalent to the following three polynomial inequalities:
$$
4D^3-r^2P^2\ge0,\qquad
J=D^2+r^2\det B\ge0,\qquad
J^2-r^2D P^2\ge0 .
$$
Indeed, both eigenvalues of each real symmetric metric-normalized matrix $I\pm rS$ are nonnegative precisely when its trace and determinant are nonnegative. The mean-curvature trace is $P/D^{3/2}$ and the Gaussian curvature is $\det B/D^2$. These three tests have degrees at most 12, 8 and 16. For an ordered pair of distinct material sites, $d(v)=F(v,q)-F(v,p)$ is affine. The two signed normal-ball tests reduce to the single degree-eight condition
$$
D(v)|d(v)|^4-4r^2[N(v)\cdot d(v)]^2\ge0 .
$$
A separate strict lower bound on $|d|^2$ detects the potential coincidence of distinct sample points.

The implementation bounds the polynomials in the Bernstein basis with outward binary64 intervals, including the rotation reconstructed from the integer quaternion. A negative value at a dyadic parameter gives a specific failing time, and budget-limited branches remain unresolved. These checks treat each supplied binary jet as exact. The numerical quadrature, spatial continuum, and ordered pairs outside the selected pressure set require separate enclosures. The endpoint selector also admits independently changed raw spline sections at indices 164 and 315, where a previous directed harmonic calculation found a discrepancy. The retained vertex labels specify which full interior shape entered each edge.

## Arbitrary continuous spatially constant scale along a physical chord

Let $X,Y$ be two $C^1$ immersions of the same compact, connected, oriented surface without boundary into $\mathbb R^3$. Suppose that the three induced metrics of $X,Y$ and $s(X+Y)/2$ lie between $(1-\epsilon)g$ and $(1+\epsilon)g$ for $s>0$ and $0\le\epsilon<1/3$. In a $g$-orthonormal frame write $A=dX^TdX$, $B=dY^TdY$, $C=dX^TdY$, and denote the normalized midpoint metric by $M$. Then
$$
\|\operatorname{sym} C-cI\|_{\rm op}\le(c+2)\epsilon,
\qquad c=2/s^2-1 .
$$
The smooth case of Stokes' theorem gives $\int\sum_i dX_i\wedge dY_i=0$; $C^1$ approximation gives the same statement at the regularity assumed here. At some point the integrand vanishes, so $C$ is symmetric there. The two tangent planes in $\mathbb R^3$ intersect in a line. Consequently the largest singular value of the product of their orthonormal frames equals one. Each of the two frame scale factors has smallest singular value at least $\sqrt{1-\epsilon}$, giving $\|C\|_{\rm op}\ge1-\epsilon$. Hence either $c\ge(1-3\epsilon)/(1+\epsilon)$ or $c\le-(1-3\epsilon)/(1-\epsilon)$. On the positive branch,
$$
(dY-dX)^T(dY-dX)=2(A+B)-2(c+1)M\ \preceq\
{16\epsilon\over1+\epsilon} I .
$$
On the negative branch $(dY+dX)^T(dY+dX)=2(c+1)M\preceq4\epsilon(1+\epsilon)/(1-\epsilon)\,I$.

For an entire straight world segment multiplied by an arbitrary positive continuous function of time, the branch is positive. Indeed, after absorbing the two endpoint scales into $X$ and $Y$, write the film as $F_u=a(u)X+b(u)Y$. Its coefficient ray $[a(u):b(u)]$ runs continuously and monotonically from $[1:0]$ to $[0:1]$, since the time-dependent common factor cancels in this ratio. For each $u$ the ray $[1+a(u):b(u)]$ is realized between the start and $u$ and yields a continuous positive $s(u)$ for which $s(u)(X+F_u)/2$ is a frame of the same movie. At $u=0$, $s(0)=1$. The two allowed intervals for $c$ are disjoint, so continuity keeps $c$ positive even if the chosen area normalization is large. Translations and consistent proper ambient poses have no effect on the conclusion.

For $m$ such physical edges, choose the endpoint poses consistently along the open time interval. If the intrinsic diameter of the actual initial surface is at most $U$ and its centered marked displacement has proper-orientation lower bound $W$, the derivative estimate along intrinsic paths followed by Jung's three-dimensional radius bound gives
$$
 W^2\ \le\ {6 m^2 U^2\epsilon\over1-\epsilon^2}.
$$
In detail, the material difference map after the accumulated proper pose has differential norm at most $4m\sqrt{\epsilon/(1+\epsilon)}$ in $g$. Its diameter is therefore at most this number times $U/\sqrt{1-\epsilon}$. Its centered weighted variance is at most $3/8$ of the squared diameter. This concerns the number of actual straight world edges, not the number of time samples. The implementation applies this additional bound with the same directed intrinsic diameter and marked displacement as the unscaled estimate.

## A positive world scale as an edge control

For the actual straight interpolation fraction $u$, let $q(u)=1+\beta u(1-u)$ and scale the entire section by $q(u)^{-1/2}$. The endpoint surfaces and their signed and unmarked motion bounds are unchanged. The search uses dyadic $\beta\in[-3.75,0]$. Every intermediate shape is a spatial similarity of the unscaled chord at the same fraction, so its reach is the original reach divided by $\sqrt{q(u)}$ and its marked Dirichlet matrix is unchanged. The material Gram changes by the factor $1/q(u)$.

Fix a $g$-unit material vector, let $x,y$ be its two endpoint image tangents, and put $D_R=|x-Ry|^2$. Let $a_i$ be the two squared endpoint lengths minus $1-\epsilon$ and $b_i$ be $1+\epsilon$ minus those endpoint lengths. Nonnegative endpoint margins are necessary. The full upper and lower conditions for this vector and all interpolation times are equivalent to
$$
 D_R+(1-\epsilon)\beta\le(\sqrt{a_0}+\sqrt{a_1})^2,\qquad
 -D_R-(1+\epsilon)\beta\le(\sqrt{b_0}+\sqrt{b_1})^2.
$$
Each is affine in the entries of the same relative rotation and in the same physical scale parameter. The scalar endpoint formula follows by dividing out $u(1-u)$ and minimizing $a_0/u+a_1/(1-u)$, including zero endpoint margins by limits. Positive $\beta$ cannot improve the full metric peak over $\beta=0$: the unscaled upper spectral peak is attained at an endpoint, and the unscaled lower spectral error is no larger than for positive $\beta$. The same comparison favors $\beta=0$ for thickness. Negative values can genuinely repair compression inside the segment.

At a material station, use $T-2\ell q$ and $D-\ell qT+\ell^2q^2$ for each threshold $\ell$. The trace has the opposite sign for the upper threshold. The greatest degree is still four. In the focal and ordered-pair expressions replace $r^2$ by $r^2q(u)$; the highest degrees remain 16 and eight respectively. The Bernstein tests enclose all times for the supplied binary jets and integer rotations/scales. A second set of spatial enclosures would be needed to turn these station checks into a continuous surface certificate.

For an independent whole-world scale on a selected physical edge, write $N(v)=a(v)\times b(v)$. It is a quadratic Bernstein polynomial with vector coefficients $N_0,N_1,N_2$. On any restricted subinterval the norm is bounded above by the quadratic Bernstein combination of the three control norms. A lower bound is $\big((1-v)n_0+vn_2\big)\cdot N(v)$ in the local subinterval coordinate, where $n_i=N_i/|N_i|$ at the endpoints. This cubic lower bound agrees with the true area density at both endpoints. Integration with any common positive measure preserves both bounds. Thus the true area scale can be addressed with directed spatial enclosures of finitely many coefficients.

The [quadrature implementation](../scripts/r940_enclose_the_time_dependent_area_scale_of_a_real_physical_torus_chord_from_its_three_normal_vector_controls.py) defines a separate explicit movie with denominator $q_h(v)=A_h(v)/[(1-v)A_h(0)+vA_h(1)]$ on the fixed $31\times35$ grid. The sampled area of the changed shape is exactly the linear interpolation of the two endpoint sampled areas. Both endpoint maps are preserved. The reported time estimates for this alternative use floating-point jets; they do not assert that finite quadrature is the true surface area. On all original measured curvature and ordered-pair stations a bound on $\sup \sqrt{q_h/q_\beta}$ transfers the corresponding geometric estimate from the selected physical edge. The harmonic matrix of each individual section is invariant under either spatial similarity.


## Eliminating the continuous world scale on a posed edge

Let $Z(u)$ be the unscaled straight interpolation in a single relative pose. Fix the target $g$, the required radius $r$, and both endpoint scales equal to one. Assume that the unscaled sections are closed $C^2$ embeddings varying continuously in spatial $C^2$, and that both endpoints have reach at least $r$. Let $m(u),M(u)$ be the extrema over the entire $g$-unit tangent bundle of the squared tangent length of $Z(u)$. Write $k(u)=1/\operatorname{reach}(Z(u))$. For a positive denominator $q$, the new map $Z(u)/\sqrt{q(u)}$ is feasible exactly when
$$
 {M(u)\over1+\epsilon}\le q(u)\le\min\!\left({m(u)\over1-\epsilon},{1\over r^2k(u)^2}\right).
$$
This combines the fixed-target version of the general scale elimination with the covariance of the normal tube under positive similarities. If the resulting optimum is below one, it is
$$
\max\left(\max_{i=0,1}\{1-m(i),M(i)-1\},\;\sup_u{M(u)-m(u)\over M(u)+m(u)},\;\sup_u\{r^2 M(u)k(u)^2-1\}\right).
$$
All interval endpoints are continuous. For $k$, the ordered Federer ratio extends to the compact space formed by keeping the limiting tangent direction at coincident material feet, where the limit is the absolute normal curvature. A local Taylor expansion with the uniform spatial $C^2$ modulus gives joint continuity there. Projecting the constant one onto the displayed interval at each time gives a continuous denominator and preserves both endpoint positions. A section with an exact self-intersection cannot be repaired by a positive world scale.

For a constructive time bound at a given set of material sites, $M(u)$ is convex: it is a supremum of squared norms of affine vectors. On a mesh of size $h$, choose one positive dyadic denominator at each node and interpolate the denominators linearly. The maximum upper spectral ratio is attained at a mesh node. Write $S=\sup_{|v|_g=1}|(dZ(1)-dZ(0))v|^2$. On a cell with endpoint tangent Grams $G_i,G_j$, the matrix lost by linear interpolation is at most $h^2Sg/4$. The lower spectral ratio on that cell is therefore at least
$$
 \min_{a=i,j}\;{m(a)-h^2S/4\over q_a}.
$$
These bounds apply over every material point if the extrema used are global. The [registered torus implementation](../scripts/r940_eliminate_continuous_world_scale_at_every_knot_of_the_actual_registered_torus_section_graph.py) takes its extrema over the actual supplied stations, uses a separate geometric diameter for every pair of endpoint modes, and stores the integer denominator at every node. Its spatial and geometric sampling remains finite. An unresolved visibility or curvature margin on that mesh only skips the corresponding proposed path. A selected path defines a single movie in the original material coordinates; its denominator depends on time alone.


For the [spatial two-jet enclosure](../scripts/r940_enclose_all_six_spatial_jets_of_a_marked_equal_area_torus_section_after_its_ordered_material_shears.py), each derivative of the quintic field is a lower-degree cardinal spline of its exact control differences. The marked shear subtracts the value of its displacement at a protected point times the localized factor $(1-|z-a|^2/R^2)_+^3$. Its first and second scalar derivatives use $3s_+^2$ and $6s_+$, including boxes crossing the boundary. All relevant periodic lifts are included. The complete value, two tangents and three Hessian vectors are passed through the ordered shears and the physical conformal map. The normalization uses enclosures of the actual integrated raw surface area and of the common original area. The numerical $97\times109$ quadrature used while searching gives separate approximate jets.

On a retained physical edge the [localized verifier](../scripts/r940_cover_actual_material_rectangles_at_the_tight_focal_and_ordered_feet_of_one_retained_physical_torus_edge.py) can apply the full-time Bernstein tests to the resulting genuine spatial intervals. Each ordered-foot test uses two independent material rectangles, the same physical interpolation fraction and the same relative pose. A successful rectangle certifies only its reported material neighborhood. A remaining interval is inconclusive. If a piecewise-linear scalar denominator is used, a quintic clock that stops to second order at all of its breakpoints gives a jointly $C^2$ temporal reparametrization without changing any intermediate world section.


For the spatial foot audit one common similarity removes the unknown common area exactly. If the raw transformed initial area is $A_0$, express every raw section of area $A_k$ in units multiplied by $\sqrt{A_0/A_k}$ and use $D_{\mathrm{raw},0}/10$ as the radius. Both are obtained by multiplying the original entire movie and its radius by the same $\sqrt{A_0/A_*}$. The initial factor is exactly one. The terminal factor uses the area bounds from the very same pair of endpoint modes. This change of units is used only for the geometric test and leaves every marked displacement ratio unchanged.

## Curved world arcs and shared interior scales

Let $X_i,X_m,X_j$ be genuine registered sections. Choose two proper poses, put $A=X_i$, $B=R_mX_m$, $C=R_jX_j$, and let
$$Z(v)=(1-v)A+vC+4a v(1-v)\bigl(B-(A+C)/2\bigr),\qquad 0\le v\le1.$$
This is a single spatial map for every $v$. For $a=1$ it attains the middle shape at $v=1/2$. On a time cell let $U,V,W$ denote its three quadratic Bernstein tangent controls whitened by the same frozen material tensor. With $S(P,Q)=(PQ^T+QP^T)/2$, its squared metric has five degree-four Bernstein coefficients
$$S(U,U),\quad S(U,V),\quad [S(U,W)+2S(V,V)]/3,\quad S(V,W),\quad S(W,W).$$
For positive node denominators $x,y$, divide the spatial map by the square root of their linear interpolant. Elevating that denominator to degree four gives $d_k=(1-k/4)x+(k/4)y$. All inequalities $(1-\epsilon)d_k I\preceq G_k\preceq(1+\epsilon)d_k I$ imply the spectral window throughout the cell. Node contact tests may be included as upper bounds on $x,y$ or their midpoint. They certify only the actually tested feet and times unless an enclosure of the full contact field is supplied.

Adjacent cells share exactly the same denominator at their common port. Its feasible values form an interval along a fixed path. Indeed each mixed constraint is a lower or upper affine bound on $x$ in terms of $y$. Compare every lower line to every upper line, including the interval attained from the preceding cell. The resulting one-dimensional inequalities describe exactly the feasible interval of $y$ for these Bernstein conditions. Back substitution gives a single continuous positive denominator. Prescribing the first denominator to be one preserves the initial diameter. The other node scales remain physical variables. Proper poses concatenate by multiplying the preceding pose into the next local segment. A flat-ended monotone time reparametrization on each cell gives a differentiable temporal joining when desired.

At the last port the terminal scale $u$ can also vary while both signed material witnesses and image displacement stay strictly above their thresholds. If $D$ is the certified raw initial diameter upper bound, $[l,h]$ encloses the old final-to-initial area scale, and $(A_s,B_s,T_s)$ are the exact centered Procrustes moments for sign $s$, the new signed lower bound is
$$D^{-1}\sqrt{\min_{w\in[ul,uh]}(A_s+B_sw^2-2T_sw)}.$$
The actual terminal diameter chord $L$ gives the absolute image-motion lower bound $s_{0,\min}(ulL-D)/2$. These same quadratic tests applied to the entire interval from $1$ to $u$ select a connected scale window containing the original end. The final selected dyadic denominator must pass the signed tests at its own terminal similarity. The initial comparison metric, initial diameter and material labels are shared throughout.
