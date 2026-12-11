# Physical post-affinities of a thick closed torus under a fixed metric comparison

Let $X_t$ be the [all-knot physical torus](R940-a-saved-world-and-material-direction-lowers-both-extreme-registered-strains-on-the-ninth-torus.md#complete-normal-tube-for-the-changed-all-knot-world). Its area is constant and its entire closed movie satisfies the required normal tube and both motion bounds.

## A lower bound for the positive world matrices

Suppose $Y_t=P_t^{1/2}X_t$, with $P_0=bI$ and $(b+d_t)I\preceq P_t\preceq(b+2d_t)I$, $d_t\ge0$. These conditions preserve the tube relative to the actual new initial diameter. If a common metric is within relative error $\epsilon<1$ in every phase, write $u=(1+\epsilon)/(1-\epsilon)$. Surface area gives $1+d_t/b\le u$. The restriction of $P_t^{1/2}$ to a tangent plane has singular-value ratio at most $\sqrt{(b+2d_t)/(b+d_t)}$. The Dirichlet energy matrix of the transformed phase therefore differs from that of the original phase by factors between the inverse of this number and the number itself. This follows by applying the two-dimensional singular-value bound to each trial one-form and taking the infimum in its marked class. The initial similarity preserves its marked energy exactly. Every identity-homotopic registration preserves the same marked classes. Consequently each original initial-to-time marked-energy ratio $\rho$ satisfies
$$
\rho\le u\sqrt{(2u-1)/u},\qquad
u\ge\frac{1+\sqrt{1+8\rho^2}}4 .
$$
The directed $0$ to $315$ energy ratio exceeds $1.1072979804923$, so **every such positive-matrix movie requires $\epsilon>0.03471230$**, even after choosing its best fixed metric and registrations in this mapping class. The [physical affine optimization](../scripts/r940_change_the_certified_torus_with_a_free_initial_similarity_and_positive_time_dependent_physical_matrices.py) also prices the three registered Gram entries on the selected fixed tensor. It uses a free initial similarity.

## Equal-area affine images with both signs of anisotropy

For one old phase let $P$ be positive definite. Write $n$ for the original unit normal, $\Pi=I-nn^\top$, and $\langle\cdot\rangle$ for its surface-area average. The area multiplier before normalization is
$$
\theta(P)=\left\langle\sqrt{\det(P)\,n^\top P^{-1}n}\right\rangle .
$$
This is concave and positively homogeneous in $P$, since its integrand is the determinant square root of the compression of $P$ to the tangent plane. If $P=\sum w_jP_j$ with $w_j\ge0$, then
$$
m(P)=\sum w_j\theta(P_j)\;\le\;\theta(P)\;\le\;M(P)=\tfrac12\langle\operatorname{tr}(\Pi P)\rangle .
$$
Both endpoints are linear in the weights. The map $Y_t=\sqrt{b/\theta_t(P_t)}P_t^{1/2}X_t$ has constant area $b A(X_0)$. With $P_0=I$ its initial diameter is $\sqrt bD_0(X)$. At a material point let $T$ contain the two old tangent rows. For fixed $b$, target $g$ and $\epsilon$, the two affine matrix inequalities
$$
bTPT^\top\succeq (1-\epsilon)M(P)g,\qquad bTPT^\top\preceq(1+\epsilon)m(P)g
$$
suffice for both true metric inequalities. For a single initial dictionary element $I$ they are exact at the identity.

There is a compatible contact constraint. For a nonzero oriented old chord $d$ from a material point with normal $n$, let $v=d/|d|$ and $c=2r|n\cdot d|/|d|^2$. For a unit tangent direction $v$ instead let $c=r|\mathrm{II}(v,v)|$. Under the normalized affinity the corresponding dimensionless ratio at the new radius $\sqrt b\,r$ is exactly
$$
c\,\frac{\sqrt{\theta(P)}}{(v^\top Pv)\sqrt{n^\top P^{-1}n}} .
$$
Cauchy–Schwarz gives $1/(n^\top P^{-1}n)\le n^\top Pn$. The arithmetic-geometric mean inequality proves that
$$
v^\top Pv\ \ge\ \tfrac12 c\,[M(P)+n^\top P n]
$$
suffices at a finite step. It is linear in the same coefficients and is exact at $P=I$. Testing every oriented chord proves the normal-tube condition by the chord characterization of reach. A finite set of normals and chords gives only a finite test. Directed full-surface averages, or stated outward bounds for them, are needed for a quantitative continuum certificate. The transformed endpoint marks and the actual unmarked displacement also require their own estimates.

## Adding physical directions on both independently covered tori

The three secant fields from the two retained closed worlds and two local spatial fields oriented by the measured extremal strains gave a new accepted quarter step. The physical and registered metric at 698 comparison times now gives $(0.32100628923,0.32165256324)$ against the same static tensor. Its preceding all-knot world gave $(0.32155833692,0.32192910434)$. The new initial diameter is less than $2.588620650831$; the signed motions exceed $0.30756764D_0$ and $0.57587438D_0$, and unmarked motion exceeds $0.18861186$. The largest measured geometry ratio at 450 times is $0.99603751$. The first marked coordinate span grew from approximately $0.10219$ to $0.10460$. Its held complete metric improved, while its marked modulus still requires a physical correction.

The [independent full comparison](../scripts/r940_preserve_and_certify_the_joint_two_world_quarter_step_against_its_actual_initial_diameter_and_the_same_frozen_material_metric.py) reopens the true quarter step with the original material chart, evaluates both registered spectra against its parent on the same new grid, and computes five directed period matrices and a continuous geometric cover. The [equal-area post-affine calculation](../scripts/r940_optimize_equal_area_physical_affinities_on_the_covered_torus_against_one_tensor_and_its_actual_curvature_and_chords.py) takes this accepted quarter step as its physical base. Its normalization is applied after the actual conformal pole map. The retained integer world and material controls for the quarter step reside in artifact 16502885774 with ZIP SHA-256 `bcc53ab880cd584a65b54abcb1a10d85c355dda8f0f3a1d2e9c38eb123e576ee`.

## Recentring the contact tests at a finite affine deformation

A feasible affine deformation can serve as the exact point of tangency for the next inner test. Fix $P_*>0$, let $J_*(n)=\sqrt{\det(P_*)n^\top P_*^{-1}n}$ and set
$$
w_n=\frac{P_*^{-1}n}{n^\top P_*^{-1}n},\qquad
C_n=P_*^{-1}-\frac{P_*^{-1}nn^\top P_*^{-1}}{n^\top P_*^{-1}n}.
$$
The concave area multiplier has the linear upper support $M_*(P)=\tfrac12\langle J_*(n)\operatorname{tr}(C_n P)\rangle$. To verify it, take any orthonormal tangent frame $U$ at the point. The derivative of $\sqrt{\det(U^\top P U)}$ at $P_*$ involves $U(U^\top P_*U)^{-1}U^\top=C_n$. Concavity and positive homogeneity then give the stated global linear upper support. The normal factor $h_n(P)=1/(n^\top P^{-1}n)$ has the linear upper support $w_n^\top P w_n$, by minimization over $w\cdot n=1$. Both supports agree with their functions at $P_*$.

With $\tau_n=\sqrt{h_n(P_*)/\theta(P_*)}$, the single linear expression
$$
\tfrac12\big[\tau_n M_*(P)+\tau_n^{-1} w_n^\top P w_n\big]
$$
majorizes $\sqrt{\theta(P)h_n(P)}$ for all positive $P$ and agrees with it at $P_*$. Multiplying by each true $c$ from the preceding section and comparing with $v^\top P v$ preserves both signs of the contact test. Including $P_*$ itself among the area dictionary vertices also makes the lower area interpolation exact at the chosen phase. These supports permit finite updates about a physically changed world.


## A continuously thick affine movie with a lower fixed-target peak

The physical search on the certified all-knot torus accepted a dyadic time-dependent matrix field. Its initial squared scale is $0.9954523518681526$ to the displayed precision. The nonnegative control coefficients give $(b+d_t)I\preceq P_t\preceq(b+2d_t)I$ on every time interval. Hence $\lambda_{\min}(P_t)/\sqrt{\lambda_{\max}(P_t)}\ge\sqrt b$. The affine reach estimate transfers the entire old tube to the required radius of the changed initial section. The new initial diameter is at most $2.582792535$. The two material lower bounds exceed $0.3023983319D_0$ and $0.5706819683D_0$, and the unregistered image displacement exceeds $0.1880487983$ in world length.

On the same 1,416 times and 6,484 material points, the lower and upper relative errors against the same frozen tensor went from $(0.32155833692,0.32192910434)$ to $(0.31877618940,0.31877617802)$. All ten attempted fields were evaluated. The two marked-coordinate ranges changed from $(0.1011928957,0.0249624177)$ to $(0.0983468402,0.0251145122)$. The second range increased. The quantitative energy obstruction above applies to the whole positive cone. These finite spectra and the all-time tube have different quantifiers.

The [saved nonnegative coefficients and exact denominator](https://github.com/Rogerhu12/math-research-public/actions/runs/48747064430/artifacts/16508050412) have archive SHA-256 `6b5907bf04ece40faca8febff8551ab6855def298712acfe4a4484d72be97f3c`. The separate two-world quarter step uses this measured initial scale as one candidate and permits both signs of anisotropy after exact area normalization.


## Three coordinate functions and a variable initial section

The [earlier coordinate-profile construction](R940-independent-increasing-world-coordinates-give-an-exact-linear-full-metric-and-convex-two-sided-normal-bounds-on-a-closed-torus.md) gives the Gram matrix and the normal formula. Here the close-chord remainder uses only derivatives along that chord, and the physical calculation also varies the initial section.

Let $p_i(x,t)=1+c_i(x,t)$ be three positive squared slopes with $|c_i|\leq\delta<1$. Define $\psi_i(x,t)=\int_0^x\sqrt{p_i(z,t)}\,dz$. The ambient spatial map $\Psi=(\psi_1,\psi_2,\psi_3)$ is a global diffeomorphism when the $c_i$ are compactly supported in their scalar arguments. For the raw world $X$ with positive spatially constant scale $s(t)$, the changed material Gram matrix is exactly $s(t)^2\sum_i p_i(X_i,t)\,dX_i\otimes dX_i$. This expression is affine in all three coefficient fields. In particular the two inequalities against $(1\pm\epsilon)G'_0$ are affine for fixed $\epsilon$, including the variables of the true initial world itself. If $b_0=\max(1,\sup_{x,i}p_i(x,0))$, the changed initial diameter is at most $\sqrt{b_0}D_0$. One search permits $b_0$ to exceed one. All accepted spectra and both signed endpoint tests use the actual new initial fields, and the radius tests use the initial diameter bound of the same candidate.

Here are finite sufficient curvature and chord inequalities used to select genuine world steps. All derivatives and normals in these formulas belong to the unscaled raw world. Write $r$ for the desired radius divided by $s(t)$ and $\eta_i$ for an upper bound on $|p_i'|$. At a material point $x$, let $n$ be its unit normal, put $B=\sum n_i^2c_i(x_i,t)$ and choose an old unit tangent vector $e$. Write $A=\sum e_i^2 c_i(x_i,t)$ and let $k$ be the signed normal curvature in this direction. A sufficient test for both focal signs is
$$
r\left|k+\tfrac12\sum_i n_i e_i^2p_i'(x_i,t)\right|
+\frac{r\delta}{2(1-\delta)}\sum_i |n_i|e_i^2\eta_i
\le 1+A-\tfrac12 B-\tfrac12\delta|A|.
$$
Indeed the changed normal is proportional to $(n_i/\sqrt{p_i})_i$. The true signed numerator uses $p_i'/p_i$. Its error from the affine numerator is bounded by the displayed remainder. The positive denominator satisfies $(1+A)\sqrt{\sum n_i^2/p_i}\ge(1+A)(1-B/2)$ by convexity.

For a chord $d=y-x$ with $D=|d|^2>0$ let $\bar c_i=\int_0^1c_i(x_i+u d_i,t)\,du$, $A_d=\sum_i d_i^2\bar c_i$ and
$$
E=\frac{\delta}{8(1-\delta)}\sum_i |d_i|^3\eta_i.
$$
Writing $a_i=\sqrt{p_i}$, the mean-square identity and the range variance bound give
$$
D+A_d-|\Psi(y)-\Psi(x)|^2
=\sum_i d_i^2\operatorname{Var}(a_i)
\le\sum_i\frac{d_i^2\operatorname{Var}(p_i)}{4(1-\delta)}
\le E.
$$
Integration along each coordinate line gives a sufficient test for both ordinary normal balls
$$
\begin{aligned}
r\left|2n\cdot d+\sum_i n_i d_i(\bar c_i-c_i(x_i,t))\right|
+\frac{r\delta}{2(1-\delta)}\sum_i |n_i|d_i^2\eta_i
\ \le\ D+A_d-\tfrac12 DB-\tfrac12\delta|A_d|-(1+\delta/2)E .
\end{aligned}
$$
To see the numerator estimate, the exact correction to $2n\cdot d$ is $\sum n_i d_i^2\int_0^1(1-u)p_i'/\sqrt{p_i(x_i)p_i(x_i+ud_i)}\,du$. Replacing the reciprocal factor by one gives exactly the mean difference in the display. For the actual cubic profiles the direction calculation sharpens these bounds. If $E_i(z)$ is the positive quadratic spline whose coefficients bound the adjacent cubic coefficient differences divided by knot spacing, then $|p_i'(z)|\le E_i(z)$. The focal remainder uses $E_i(x_i)$. The chord normal remainder uses $2\int_0^1(1-u)E_i(x_i+ud_i)\,du$ in place of $\eta_i$. The variance bound uses $\int_0^1 E_i(x_i+ud_i)\,du$, since the range of $p_i$ on that segment is at most $|d_i|$ times this mean. These local bounds allow a steep profile at a distant coordinate value. Both bounds have equality with the old geometric expressions at the zero update. For a cubic cardinal basis the segment means are integrals of cubics obtained by splitting at every true spline break. The finite tests enter a direction computation. Continuous coverage, both actual endpoint signs, image motion and the full material spectra are evaluated on the resulting world.


### Several nonorthogonal spatial directions

Let $a_j$ be fixed unit vectors and $\Psi(x)=x+\sum_j a_jh_j(a_j\cdot x)$. Write $f_j=h_j'$ and $E_x=\sum_j f_j(a_j\cdot x)a_ja_j^T$. For $\sum_j\|f_j\|_\infty a_ja_j^T\preceq\delta I$ with $\delta<1$, the derivative $I+E_x$ is everywhere positive definite and $\Psi$ is a global diffeomorphism. In fact $\Psi$ is strongly monotone, proper and locally invertible. When $f_j\le0$ initially, its initial diameter cannot increase.

Take an old unit normal $n$, unit tangent $e$ and signed normal curvature $k$. Put $A=e^TE_xe$, $B=n^TE_xn$. The new focal inequality has denominator $|(I+E_x)e|^2 |(I+E_x)^{-1}n|$. The two factors admit the lower bounds $1+2A$ and $1-B$. Consequently an affine sufficient test for the desired radius $r$ is
$$
r\left|k+\sum_j f_j'(a_j\cdot x)(n\cdot a_j)(e\cdot a_j)^2\right|
+\frac{r\delta}{1-\delta}\sum_j |f'_j(a_j\cdot x)|(e\cdot a_j)^2
\le1+2A-B-2\delta|A|.
$$
This follows by expanding the exact normal as $(I+E_x)^{-1}n$ before unit normalization. Absolute values of linear coefficient forms can be bounded using auxiliary variables.

For each oriented chord $d=y-x$ with $D=|d|^2>0$, let $\bar f_j=\int_0^1 f_j(a_j\cdot(x+ud))\,du$, $g_j=\bar f_j-f_j(a_j\cdot x)$ and $A_d=\sum\bar f_j(a_j\cdot d)^2$. The exact new chord is $(I+\bar E)d$. Its pairing with the unnormalized inverse normal is $n\cdot d+n^T(I+E_x)^{-1}(\bar E-E_x)d$. Both ball signs therefore follow from
$$
2r\left|n\cdot d+\sum_jg_j(n\cdot a_j)(a_j\cdot d)\right|
+\frac{2r\delta}{1-\delta}\sum_j|g_j|\,|a_j\cdot d|
\le D+2A_d-DB-2\delta|A_d|.
$$
In particular even the error term is $O(D)$ near the diagonal. These formulas supply convex finite constraints together with the ordinary Schur upper Gram window and the tangent lower Gram window. At the original map each displayed inequality recovers the original radius test at that point and direction.


## A single smooth common metric fitted together with a second world change

Write $Y_t$ for the attained continuously thick affine torus. Let $A_j$ be the spatial matrices $I+ee^T$ and $2I-ee^T$ for unit directions $e$. Use nonnegative, linearly interpolated coefficients with zero coefficients at both ends. For $D_t=\sum_jc_j(t)A_j$ and $d_t=\sum_jc_j(t)$ the next physical field is $(I+D_t)^{1/2}Y_t$. Its smallest squared stretch is at least $1+d_t$, its largest squared stretch at most $1+2d_t$. Therefore the whole normal tube is at least as large as the certified tube of $Y_t$. Both endpoint images, their labeled points and the initial diameter stay exactly the same.

Choose a static periodic cubic tensor $H(q)=\sum_{\nu}B_\nu(q)H_\nu$ in the material coordinates, with positive dyadic symmetric control matrices and a nonnegative partition of unity. This gives one globally $C^2$ positive metric. For fixed $\epsilon$, both Loewner inequalities are linear simultaneously in all $H_\nu$ and in all physical $c_j$. The program separates violated eigenvector inequalities, checks each rounded control by exact integer principal minors and re-evaluates each retained proposal on the full sampled time and material grid. It also prices the unchanged world against the new metric and the changed world against the earlier fixed metric. This distinguishes the contribution of the static tensor from that of the second world change. The chosen spatial coefficients define the metric on the entire material torus independently of the evaluation grid.


### Allowing a sequence of affine changes or an anisotropic initial map

More generally let the old equal-area movie have an absolute certified reach $R=C/10$, and let $d$ be any true old initial chord. Suppose the new time-dependent affine maps use the sufficient transfer bound $\sigma_{\min}(L_t)^2/\sigma_{\max}(L_t)\ge D_{\rm new}/C$ in every phase. The same argument applies to a composition when the product of the individual transfer factors has this lower bound. Put $c=C/d$ and divide every map by $D_{\rm new}/C$. The resulting minimum stretch $s_t$ is at least the singular-value ratio $K_t$. The initial chord gives $s_0\le c$, so $K_0\le c$ and the initial area multiplier is at most $c^4$. With $u=(1+\epsilon)/(1-\epsilon)$ a common metric gives area ratio at most $u$ at each time. The old areas are equal. The time-$t$ area multiplier is at least $s_t^2$, hence $K_t\le c^2\sqrt u$. Comparing the two marked Dirichlet energies through the proposed common metric gives $\rho\le K_0 K_t u\le c^3u^{3/2}$. In particular the error is at least $(\rho^{2/3}-c^2)/(\rho^{2/3}+c^2)$. If the initial map is a similarity and every layer transfers reach relative to its own exact initial similarity factor, the normalized initial map is the identity and $c$ can be replaced by one. For the measured original all-knot ratio this gives error greater than $0.03396119$ for any number of such layers. A calculation using the actual directional focal and remote chord tests can admit other maps.


## Directional continuous tests for a physical affine output

At a raw quintic point $x$ write $D\Phi_b=O/w$ for its pole-free conformal map, with $O$ orthogonal, $n$ the raw unit normal and $h=2n\cdot(|b|^2x-b)$. For world map $L\Phi_b$, $P=L^\top L$ and $N=On$, put $\eta^2=1+N^\top(P^{-1}-I)N$. For the two signs the focal matrices, up to the positive factor $w^2$, are exactly
$$
T^\top\!\left[I+O^\top(P-I)O\pm\frac{rh}{\eta}I\right]T
\ \pm\ \frac{rw}{\eta}\,\mathrm{II}_{\rm raw}.
$$
Here the columns of $T$ are the two raw tangents. The formula follows from the affine inverse-transpose normal and the conformal curvature transformation. On each space-time box an interval enclosure of each signed ambient matrix can be used in the existing covariant Bernstein Gram support, provided that matrix is positive definite on the box. At any fixed point, the inequality is just $(T-T_*)^\top M(T-T_*)\succeq0$ for the same $M$ in every control contribution. The direct interval expression can also be used without this auxiliary positivity test. The post-affine positions and derivatives enter the remote double-normal equations. For the near-path test a conservative raw length threshold is $\pi r_{\rm low}\inf w/\sup\|L\|$. The actual required radius has a separate upper bound for the focal matrices and remote chord lengths. For equal-area normalization the additional area multiplier is between $\sqrt{\lambda_1(P)\lambda_2(P)}$ and $\sqrt{\lambda_2(P)\lambda_3(P)}$, with increasing ordered eigenvalues. These bounds can multiply the stored directed area enclosures of the original world. Each returned new world needs its own results from these directional tests.

[Physical calculation](../scripts/r940_certify_the_complete_reach_of_the_actual_equal_area_affine_image_of_the_two_world_quarter_torus.py).


## Two transverse spatial displacements with exact normal numerators

Let $a$ be a fixed unit vector and let $B(s,t)$ be a vector-valued cubic-spline primitive in $a^\perp$. The world map $\Psi_t(x)=x+B(a\cdot x,t)$ is globally invertible, has determinant one and inverse $x\mapsto x-B(a\cdot x,t)$. For a tangent unit $e$, old unit normal $n$, signed normal curvature $k$, and $u=a\cdot x$, the new unnormalized normal is $m=n-a(n\cdot B'(u))$. The curvature radius test in this direction has signed numerator $w=r[k+(n\cdot B''(u))(a\cdot e)^2]$. For an oriented chord $d=y-x$, the signed numerator divided by its old squared length is
$$
w=\frac{2r}{|d|^2}\,n\cdot\{d+B(a\cdot y)-B(u)-(a\cdot d)B'(u)\}.
$$
Both numerators are affine in the two transverse functions. Set $U=1-(n\cdot a)(n\cdot B'(u))$. For curvature put $V=1+2(a\cdot e)(e\cdot B'(u))$; for the chord put $V=1+2d\cdot[B(a\cdot y)-B(u)]/|d|^2$. Positive $U,V$ bound below the true normal length and the squared tangent or chord length relative to its old value. Both signs of the radius test follow from $1+|w|\le2\sqrt{UV}$ because $(1+|w|)^2\ge4|w|$.

Choose $0=r_0<r_1<\cdots<r_m=\infty$ with an interior knot at one. Impose both linear inequalities
$$
1\pm w\le \frac{2r_jr_{j+1}U+2V}{r_j+r_{j+1}}
$$
for each adjacent pair, with the limiting expressions at zero and infinity. For the interval containing $\sqrt{V/U}$ the right side is at most $2\sqrt{UV}$ by the sign of $(\sqrt{V/U}-r_j)(\sqrt{V/U}-r_{j+1})$. The endpoints of the ratio grid force $U,V>0$. The minimum of these affine upper allowances agrees with $2\sqrt{UV}$ at $U=V$ and at every finite tested ratio. Thus every feasible original point survives the finite window, and refining this ratio mesh converges to the geometric-mean test. For the actual first phase, the oscillation of $B$ is bounded by its total variation. If $B'=\sum c_i\mathcal B_i$ in nonnegative cubic basis functions of integral $h$, this is at most $h\sum_i |c_i|$. This gives an initial diameter allowance and can leave the first surface free. The terminal labeled points and the two diameter-witness points are evaluated on the complete physical shear by directed arithmetic.

[Physical calculation](../scripts/r940_choose_two_independent_transverse_world_shear_profiles_on_the_actual_returned_nonorthogonal_torus.py).


## Full-period and continuous geometry checks on the combined quarter step

The actual quarter interpolation changes the upper frozen-tensor error to $0.32165256324$, while its five marked period matrices at knots $0,164,315,327,332$ force common metric error greater than $0.0524763479650$ for every registration homotopic to the identity. The corresponding period-center upper bound is $0.05248471518$. The original whole-knot world's lower bound was $0.05091732706$. Thus the improved registered maximum and the worsened conformal comparison measure different features of this new world.

At the quarter world's own initial diameter bound $2.588620650831$, all separated double-normal tests passed on all 332 time intervals. Both focal signs passed throughout 330 intervals. In intervals 0 and 1 there were 10,675 unresolved focal ancestors. The [restricted continuous verifier](../scripts/r940_finish_only_the_remaining_full_time_normal_cells_of_the_changed_two_world_quarter_step_torus.py) uses only their saved addresses and repeats the associated near-path and remote tests at the two refined radii. The directed endpoint material-motion lower bounds are $0.3075676420642D_0$ and $0.5758743844901D_0$, with absolute unmarked motion greater than $0.1886118605119$. The portable integer field, original area bounds and unresolved addresses are in artifact 16510219091, ZIP SHA-256 `7ec7a71e0a0067921e60f00e0befd9036839a4ef6eb3cc45d6fc3fde904f6727`.

At 1,363 times and 6,484 material points the nine full area-normalized affine proposals had peak error at least $0.36583905474$ on the same fixed tensor, compared with the quarter baseline $0.32165256324$. The original line search sent only full steps already below the baseline to the fractional-step loop. No fraction of these nine directions was evaluated. Their physical coefficients remain available in artifact 16511177922, ZIP SHA-256 `3636d60aaacb78f62ecf597bfd50e17f437800e9dd91d6c2a443dbd5f5566d1f`. The retained physical world is the original quarter step.

For a fixed nonzero physical direction, let $m,M$ be the minimum and maximum eigenvalues against the held tensor across the full comparison grid. Its best single squared similarity is $b=2/(m+M)$, with ordinary relative error $(M-m)/(M+m)$. This choice also applies to the unchanged physical family. The [signed fractional comparison](../scripts/r940_test_all_untried_signed_fractions_of_the_saved_equal_area_torus_affinities_with_the_best_single_scale.py) uses the saved integer directions with both signs, and records the unchanged optimal-scale comparison on the same sites. For $P=I+hD$ its directional area multiplier is the surface average of $\sqrt{1+h(\operatorname{tr}D-n^\top Dn)+h^2 n^\top\operatorname{cof}(D)n}$. The finite area sums and the material spectra are both evaluated at the retained physical parameter, with independent times for any new winner.


At a point let $T$ be the two physical tangent rows after whitening by the frozen comparison tensor. Write $z=Ta$. If $z\ne0$, the material unit direction $(-z_2,z_1)/|z|$ has unchanged world tangent $u=(-z_2T_1+z_1T_2)/|z|$ under every shear with this axis. The perpendicular material direction always has world height derivative $|z|$. Its horizontal projection can be freely chosen by the two coefficients of $B'$ at this point. Taking that projection orthogonal to $u$ with length $\sqrt{\max(0,1-|z|^2)}$ proves the exact point relaxation
$$
\inf_{B'\perp a}\|G_{\mathrm{new}}-I\|_{\mathrm{op}}
=\max\!\left(\left||u|^2-1\right|,\ (|z|^2-1)_+\right).
$$
When $z=0$, both tangents are unchanged. For fixed error bounds the resulting necessary inequalities are linear in the axis projector $aa^\top$ after multiplying by $|z|^2$. They can screen many rational spatial axes at the actual frozen-tensor stations before fitting an integrable single pair of profiles. Spatially distinct feet at the same axial coordinate must share the same $B'$, and the continuous physical checks still have to be performed.

The exact area multiplier on the physical tangent plane is $|m|=\sqrt{1-2(a\cdot n)(B'\cdot n)+(B'\cdot n)^2}$. As a function of the two components of $B'$ it is convex. For a finite shear, the ordinary supporting inequality gives $1-(a\cdot n)(B'\cdot n)\le |m|$, while $\sqrt{1+x}\le1+x/2$ gives an upper bound $1-(a\cdot n)(B'\cdot n)+(B'\cdot n)^2/2$. The two area bounds agree to first order at zero.

## The complete normal tube of the two-world quarter step

The remaining 10,500 focal ancestors in interval 0 were settled in 167,980 visits. The 175 in interval 1 were settled in 175 visits. The separate near-path and global remote chord tests in these two intervals took 227,011 and 248,057 pair visits respectively. Zero focal or pair cells remain. Together with the first pass this proves that the complete new 332-interval world is embedded throughout, with reach at least one tenth of its own initial diameter, both signed material motions greater than $0.3075676420642D_0$ and $0.5758743844901D_0$, and unmarked motion greater than $0.1886118605119$ in absolute length. The changed integer world and material registration are the ones identified in the previous section. The [correlated two-interval calculation](../scripts/r940_finish_only_the_remaining_full_time_normal_cells_of_the_changed_two_world_quarter_step_torus.py) used an upper raw initial cage of $2.564444168592$ for the last focal tests and a separate lower radius for the near-path exclusion.

On the independent full-time comparison grid, the two frozen-tensor peaks changed from $(0.32155833692,0.32192910434)$ to $(0.32100628923,0.32165256324)$. When each world instead uses its own initial induced metric the two peaks changed from $(0.46841425263,0.89297746236)$ to $(0.46752818706,0.89275712814)$. The quarter world's directed marked-energy ratio for knots 0 and 315 is strictly between $1.1107652518274$ and $1.1107721330785$. It still excludes refinement to the common metric target by any identity-homotopic re-registration of this world.

## Approximating smooth boundary motions with transverse shears and one scale

Let $F_t$ be a smooth material isotopy of a connected closed, oriented embedded surface in $\mathbb R^3$. Let $V(t)>0$ be its enclosed volume, $s(t)=(V(t)/V(0))^{1/3}$ and $Y_t=F_t/s(t)$. After this one positive similarity the moving boundary has constant volume. Its full prescribed velocity $W=\partial_tY$ has zero normal flux. In particular the flux of an unrestricted boundary velocity can always be removed by a dilation, since $\int_S x\cdot N\,dA=3V$.

Here is a compactly supported divergence-free extension that prescribes the tangential velocity as well. On $S=Y_t(M)$ write $W=T+fN$. Choose a one-form $\alpha_0$ with $d_S\alpha_0=f\,dA$, possible because $S$ is connected and $\int_S f\,dA=0$. It may be chosen smoothly in $t$ by solving the zero-mean scalar Poisson equation on the moving metric. In signed tube coordinates $(p,z)$ take the one-form
$$
\alpha=\chi(z)\big(\pi^*\alpha_0-z\,\pi^*(\iota_TdA)\big),
$$
where $\chi$ is one near zero and supported in a common tube. Define the ambient vector field $U$ by $\iota_U d{\rm vol}=d\alpha$, extending by zero outside the tube. It is divergence-free. At $z=0$ the two-form on the right is $f\,dA-dz\wedge\iota_TdA$, exactly the contraction by $T+fN$. The ambient flow therefore carries every initial material point along its prescribed $Y_t$ trajectory.

Place the entire space-time support inside one cube, extend periodically and truncate the spatial Fourier series of $U$ symmetrically. The real cosine and sine coefficient vectors of every nonzero mode $k$ are perpendicular to $k$. The exact flow for one such frozen mode $a\cos(k\cdot x)$ during a step of length $h$ is $x\mapsto x+ha\cos(k\cdot x)$, and the sine and translation modes have the same property. Each factor is a global volume-preserving diffeomorphism of $\mathbb R^3$. For a fixed smooth Fourier truncation the composition of these flows has one-step $C^2$ error $O(h^2)+h\,\omega(h)$ against its time-dependent flow, by differentiating the composition twice on a compact set; $\omega$ is the time modulus of the field in $C^2$. The finite uniform $C^3$ bound controls propagation of the two-jet error. Gronwall's inequality and then Fourier convergence in $C^3$ give arbitrarily accurate $C^0_tC^2_p$ approximation on the material surface, starting with the actual $F_0$. Use partial durations in each time step to obtain a continuous movie and apply the original scalar $s(t)$. A sine or cosine profile can in turn be approximated on the compact range of $k\cdot x$ by the primitive of a cubic spline; the missing constant is a translation. Arbitrarily fine spatial and time bases are required for this density statement.

For a composed layer with unit input direction $a$ and transverse vector profile $B$, put $u=a\cdot X$. Its outgoing two-jet has $X'_i=X_i+B' u_i$ and $X'_{ij}=X_{ij}+B' u_{ij}+B''u_i u_j$. Differentiating these expressions produces the loads for both transverse components through every layer, including the $B'''$ term from changing the preceding position. This provides a physical search space starting from a thick torus and propagating material positions, the marked-energy loads, and the curvature and contact loads through the same map. The approximation statement assumes a smooth material isotopy. On an individual finite candidate the spectrum, reach relative to its actual initial diameter and material-motion inequalities must still be established. An approximation to an exact movie only preserves inequalities having sufficient strict margin.

## Dilation with both signed endpoint witnesses

Fix the static metric and a continuous embedded movie. Write $m_t,M_t$ for the minimum and maximum eigenvalues of its metric relative to the static metric over the complete material surface. Let $D$ be a chosen initial diameter upper bound and $R_t$ an available continuous radius lower bound. Assume $c_0\le1$, where $c_t=D/(10R_t)$. Seek a positive time-dependent physical scale $\lambda_t$, with $\lambda_0$ also free. The sufficient tube inequalities for the rescaled physical movie are exactly $\lambda_t/\lambda_0\ge c_t$. When the unscaled movie already meets the radius requirement, one can instead use $c_t=1$ with the true initial diameter and preserve the proven tube without repeating a single geometric cell.

Let $\gamma=\lambda_1/\lambda_0$. In units of the original initial scale a centered weighted material witness for one orientation component has squared displacement $A+Bz^2-2Tz$, where the known endpoint scale ratio is enclosed by $0<s_l\le z/\gamma\le s_u$. The allowed $\gamma$ for a lower bound $d$ are precisely those for which $[\gamma s_l,\gamma s_u]$ misses the open negative set of $A+Bz^2-2Tz-d^2$. For $B>0$ this set is empty or the interval between its two distinct real roots. If the roots are $p<q$, the allowed positive ratios have $\gamma s_u\le p$ or $\gamma s_l\ge q$. For $B=0$ use the zero set of the remaining affine polynomial. Apply both orientation tests and intersect with the terminal diameter lower test for the unmarked motion. Each surviving interval $[a,b]$ is tested separately. An open endpoint is attained only when the desired strict inequality holds; alternatively give the witnesses a positive margin before applying the closed-window formula.

Set $a'=\max(a,c_1)$; discard a window if $a'>b$. For the remaining window set
$$
U=\max\{1/m_0,\,1/(b^2m_1)\},\qquad
V=\max\{M_0,\,\sup_t c_t^2M_t,\,(a')^2M_1\}.
$$
For $b=\infty$ the second term of $U$ is zero. The least ordinary two-sided error on this window is
$$
\max\left\{\sup_t\frac{M_t-m_t}{M_t+m_t},\
\frac{UV-1}{UV+1}\right\}.
$$
Take the minimum over all surviving windows. Indeed the pointwise squared scale bounds are $L_t=(1-\varepsilon)/m_t$ and $H_t=(1+\varepsilon)/M_t$. The initial square must lie in $[L_0,H_0]$, must not exceed $\inf_t H_t/c_t^2$, and must belong to $[L_1/b^2,H_1/(a')^2]$. This intersection is nonempty exactly when $(1-\varepsilon)U\le(1+\varepsilon)/V$. Choose the endpoint squares in their respective windows, and clip their linear interpolation into $[\max(L_t,c_t^2\lambda_0^2),H_t]$. This produces a single continuous positive scale that attains the selected endpoints. The statement is exact for the specified tube and witness inequalities. Sampled eigenvalue extrema give a sampled optimization, whereas a continuous proof of the metric error uses entire-surface extrema. Positive dilation leaves both marked Dirichlet energies of a two-dimensional surface unchanged.

## An accepted signed fraction after all nine full steps failed

On the same two-world quarter torus, all 135 newly tested signed fractions of the saved nine directions and the pure-similarity baseline use the same frozen spatial tensor. Their optimal single world dilation was evaluated from both spectrum endpoints. One quarter of direction 8 had maximum relative error $0.318934203978$ against $0.321225626348$ for the best pure similarity. On the independent comparison its peak was $0.317318582094$ against $0.320507420282$. Its uniform squared scale was approximately $0.9978294300145$. This is a genuinely non-similar, area-normalized affine world curve.

The directed initial diameter is at most $2.585809733535$. The two motion bounds exceed $0.30641158D_0$ and $0.57412955D_0$, and the unmarked displacement exceeds $0.18029608$. At 724 times and 9,695 physical points the focal and two signed ball ratios were $0.995167481$, $0.975883598$, $0.989219840$. Across all physical knots one marked coordinate range improved from $0.104599672$ to $0.103097804$, while the other rose from $0.025726034$ to $0.027806497$. The old whole-movie tube applies directly on any interval where both matrix endpoints are scalar, since the area normalization cancels that scalar exactly and the common dilation scales the initial diameter and tube together. Non-scalar intervals require the actual signed covariant and remote-normal checks. The defining matrix ticks, scale and coefficients are in run 48766127955, artifact SHA-256 `2626f2460e7dabce51aa00502d09a664d4301c9f4dde2439fca055f3f25a8ea4`.

### Continuous geometry of the area-normalized quarter affinity

All 332 time slabs pass the remote chord test for the retained field with frozen peak $0.318934204$. The signed focal matrices still have 1844030 open addresses in slabs $[0,36)$, 1239 in $[180,216)$ and 172316 in $[324,332)$. The other groups close. The 2017585 open addresses are available in archive SHA-256 `d5383f78c666588873da7c706d67e234c66fb7e2eeb1810de6d60f836e4340f8` (48779918536).

On the separate positive-affine all-knot torus, four distinct retained nonorthogonal potential directions were repriced with a directed quaternion bound on both endpoint signs. The $1/16$ step in the selected fourth-index direction gives lower/upper deviations $0.3166407511,0.3199187841$ on the held comparison, compared with $0.3187761894,0.3201809766$ at its input. The actual Hodge coordinate ranges both decrease, from $0.0999601533,0.0250649374$ to $0.0965075435,0.0239117780$. This changed world's initial diameter is at most $2.582792535$, the two material bounds exceed $0.30798707$ and $0.57629668$ times that bound, and its image displacement exceeds $0.19126577$. On 466 times and 5910 points its focal and contact ratios are $0.998533176,0.953781006,0.990084766$. The coordinates are in artifact SHA-256 `fcd6756a9f32b44d24d313ff437002955b0d94b59759646da51936f62899ee12` (48776532784).

### Normal second moments for the equal-area factor

Write $P=LL^\top$ for the physical affinity and let $n$ be the normal before that affinity. Its area ratio satisfies
$$
\theta=\frac{1}{A}\int\sqrt{n^\top\operatorname{cof}(P)n}\,dA
\le\sqrt{\operatorname{tr}(\operatorname{cof}(P)M)},\qquad
M=\frac{1}{A}\int nn^\top\,dA.
$$
The square root is concave and $\operatorname{tr}M=1$. One can subtract a scalar multiple of the identity from the cofactor when evaluating this trace and add the scalar afterwards. The physical squared normalization is $1/\theta$. Hence the raw focal radius is multiplied by $\sqrt\theta$. For each unresolved slab, subdivide corresponding spatial rectangles of both endpoint Bernstein nets. Their positions and tangents cover the convex time blend. Transform the raw area and normal by the Möbius map. Integrate interval bounds on the mass and the six symmetric quadratic moments over the complete surface, divide by its positive mass interval and use the smaller of this upper bound and the one from the two largest eigenvalues of $P$. Shared prefixes of saved subdivision addresses reconstruct precisely the same original patches as independent descent.

If the postchange at section $i$ has tangent singular-value ratio at most $k_i$, then Dirichlet minimization gives $H_i/k_i\preceq H'_i\preceq k_i H_i$ for the marked energy matrices. Hence a true pairwise generalized eigenvalue lower bound $\rho$ transfers to $\rho'=\rho/(k_i k_j)$. Scalar area normalization and isotopies of the material registration preserve these energies. For each coordinate-profile layer the required $k_i$ follows from the actual extrema of the squared-slope coefficients and their zero extension. Two rotated layers have a bound given by the product of their bounds. A new marked pair with $\rho'>1$ forces a common relative metric error of at least $(\rho'-1)/(\rho'+1)$ throughout that isotopy class.

For the actual qualifying fractional affinity (row 134), sections 164 and 0 have marked energy ratio greater than $1.1013398773183$. The bound uses the exact affine matrix at each selected time. If $m$ bounds the spectral norm of $P-I$ by symmetric row sums, then its tangent length distortion is at most $\sqrt{(1+m)/(1-m)}$. Minimizing the pulled-back Dirichlet energies yields a common-metric error larger than $0.04822631427$ under every continuous isotopic registration. The normal-moment calculation resolved 12 of the 15 remaining slabs. The open focal descendants number 4,492,031 in slab 1, 877,899 in slab 3 and 1,705,966 in slab 4; all remote pairs were already excluded. Full thickness for this affinity remains unproved. The exact interval data are in artifact SHA-256 `1a7be0304eb5b7d426279f58bf22e81c8116e9f2b4d6610f483723175089f50a` (48794079146).

### A transverse shear after the thirteen-direction world field

For $Y(X)=X+u(a\cdot X)$ with $u\cdot a=0$, $\det DY=1$ and $a\cdot Y=a\cdot X$. At a fixed material foot the length of the tangent in the height-level direction is unchanged. The squared norm of the height covector is also a lower bound on the largest relative eigenvalue of the new Gram. Of 44 rational axes, the eight best axes on the working grid were checked over 1,396 times and 6,484 sites on the retained thirteen-direction world. Their smallest invariant error was $0.31141665284$. The 48 full transverse shear proposals from these eight directions had rough error at least $0.42629854800$ against the fixed reference tensor. The starting error was $0.31991878401$. This comparison leaves positive fractional gains and compositions open. The integer fields and frames are recoverable from run 48787290527, artifact SHA-256 `7e03cc9b94e4146938b818dda6853c068962b1b27fe0b4c82bc4e71f7e077aa3`.

For the earlier one-input shear, the axis invariant used in the numerical shortlist is sharp at each regular foot when its one derivative vector is free. Write $z=Ta$ and choose an orthonormal basis in the whitened material plane with first vector perpendicular to $z$. The first tangent $v$ is unchanged and belongs to $a^\perp$. The second tangent can be chosen arbitrarily on the affine plane $w\cdot a=|z|$. Set $w=|z|a+c(a\times v/|v|)$ with $c^2=\max(0,1-|z|^2)$. This makes the Gram diagonal with eigenvalues $|v|^2$ and $\max(1,|z|^2)$. Its least attainable error is exactly $\max(\bigl||v|^2-1\bigr|,|z|^2-1)$. When $z=0$ the entire tangent is fixed. A common derivative vector along a level of $a\cdot X$ and a single integrable profile impose additional constraints.


### Two input coordinates for an ambient shear

Let $a$ be a fixed unit spatial vector, let $E$ have an orthonormal basis of $a^\perp$ as rows, and put $Y=X+a f(EX)$. The two projected coordinates stay fixed, so the inverse subtracts the same $a f$ and the ambient determinant is one. The frozen material metric defines the whitening of the two rows of $T=dX$. Put $J=TE^\top$, $K=JJ^\top$, $v_0=Ta$ and $v=v_0+J\nabla f(EX)$. The new whitened Gram is $K+vv^\top$. For a prescribed error $\varepsilon$, the upper constraint is exactly the positive semidefinite constraint
$$\begin{pmatrix}(1+\varepsilon)I-K &v\\v^\top &1\end{pmatrix}\succeq0.$$
If $(1-\varepsilon)I-K$ has eigenvalues $l>0$ and $-m<0$, the lower constraint, on either chosen sign $s$, is exactly
$$s v_1\ \ge\sqrt{l+(l/m)v_2^2}.$$
Here the indices refer to those two principal axes. For $m=0$ the two requirements are $v_2=0$ and $s v_1\ge\sqrt l$. Two positive eigenvalues exclude the station, and two nonpositive eigenvalues impose no lower constraint. A sign fixed by the base world gives one connected convex sheet. These statements follow by taking the two principal minors and determinant. They concern one fixed physical scale.

For an old unit normal $n$, let $\nu=a\cdot n$ and $N=n-\nu E^\top\nabla f$. This is the actual unnormalized normal in the transformed frame. The true focal numerator is
$$N\cdot Y_{vv}=n\cdot X_{vv}+\nu\,\nabla^2 f[EX_v,EX_v].$$
For $d=X(q)-X(p)$ the true two-point numerator is $n(p)\cdot d+\nu(p)[f(EX(q))-f(EX(p))-\nabla f(EX(p))\cdot Ed]$. Each is affine in every coefficient of a smooth planar spline. Both signed radius tests admit a finite convex inner bound. Let $D$ be the old squared tangent or chord length. Bound the new normal length below by $U=n\cdot N$ and the new squared length divided by $D$ below by its affine tangent $V$ at the base field. Write $c$ for either signed new numerator times $r/D$ (focal) or $2r/D$ (chord). On $U,V>0$ the cone $1+c\le 2\sqrt{UV}$ suffices because $(1+c)^2/4\ge c$ whenever $c>0$. It is exact to first order at an active baseline constraint. All material sites share the same planar potential, including sites on different sheets of the spatial projection.

Eigenvalue interlacing gives an axis test independent of the planar potential. The largest eigenvalue $\mu_2$ of $K$ must lie in $[1-\varepsilon,1+\varepsilon]$. If $J$ is invertible this condition is also sufficient at one foot with a free planar gradient. Choose $v$ parallel to the eigenvector of the smaller eigenvalue and lift that eigenvalue into the interval. At a rank-one projected foot the component $v_1$ in $\ker J^\top$ is fixed, while $v_2$ is free. Setting $v_2=0$ maximizes the smaller new eigenvalue and minimizes the larger one, as follows from the fixed Gram determinant $\mu_2 v_1^2$ and the trace. The exact attainable pointwise error there is $\max(|\mu_2-1|,|v_1^2-1|)$. These one-foot statements do not independently assign different gradients to sheets at a common planar point.

The pointwise sign is measured in a chosen principal frame. A continuous global potential must satisfy the selected signs at every foot of a connected component. Selecting the signs from the current physical tangent is one search choice when the base itself fails the trial tolerance. The numerical test always recomputes both eigenvalues of the actual integrable field. The finite-radius tests extend the scalar-height construction in [the complete-cap calculation](R940-a-monotone-vertical-change-of-a-complete-cap-has-exact-affine-Gram-and-convex-finite-focal-constraints.md) to potentials defined on the shared projection plane.

The same planar field admits convex finite controls on the complete period matrix. At any reference field $f_*$ use its true unit normal $\eta$ as the supporting plane to the new area. The original unnormalized normal $n_0=X_1\times X_2$ gives the affine lower area $j_f=\eta\cdot[n_0-(a\cdot n_0)E^\top\nabla f]$. Wherever $j_f>0$, the integral of $(T_f^\top Q)^\top(T_f^\top Q)/j_f$ is matrix convex in the planar spline coefficients for each fixed test matrix field $Q$. The primal harmonic coframe and the complementary divergence-free flux of $f_*$ give upper bounds for the period matrix and its inverse, respectively. The area support has equality and matching derivative at $f_*$. The true period matrices in the numerical test are calculated independently of these bounds. Finite quadrature gives finite rows; a continuum certificate needs directed integration.


### The Gauss map gives a uniform component of area for post-affine estimates

Let a closed connected orientable embedded surface of genus $g$ have two-sided reach at least $r>0$ and outward Gauss map $N$. With $d\sigma$ the usual area measure on the unit sphere, every Borel set satisfies
$$
 N_*dA\ \ge\ (g+1)r^2\,d\sigma .
$$
Indeed, for every regular value $v$ of the Gauss map there is a global maximum of $v\cdot X$ with outward normal $v$. The second fundamental form there is semidefinite and the regular-value hypothesis makes its determinant strictly positive. The signed preimage count is $\deg N=1-g$. There are consequently at least $g+1$ distinct preimages at each regular value. The critical values have spherical measure zero. The area formula and $|K|\le r^{-2}$ give the displayed measure inequality, including surfaces with parabolic patches.

For a physical row transformation $X\mapsto XL$ let $P=LL^\top$ and $C=\operatorname{cof} P$. The area multiplier is $\Theta=\int\sqrt{n^\top Cn}\,d(N_*dA/A)$. Put $\eta=4\pi(g+1)r^2/A$, and take verified eigenvalue bounds $0<l\le\lambda_{\min}(C)$ and $u\ge\lambda_{\max}(C)$. The isotropic spherical mean of $n^\top Cn$ is $\operatorname{tr}C/3$. Applying the secant and Jensen bounds for the square root to the uniform part yields
$$
 (1-\eta)\sqrt l+\eta\frac{\operatorname{tr}C/3+\sqrt{lu}}{\sqrt l+\sqrt u}
 \ \le\ \Theta\ \le\
 (1-\eta)\sqrt u+\eta\sqrt{\operatorname{tr}C/3}.
$$
Any proved smaller $\eta$ is valid. On an exactly area-normalized torus with $r\ge D_0/10$, if its unscaled initial diameter is at least $D_{\rm raw}$ and its unscaled initial area at most $A_{\rm raw}$, one may use $\eta=8\pi D_{\rm raw}^2/(100 A_{\rm raw})$ for every phase. This uses the one original proved world carrying that reach and area. The final post-affine body uses its own Cholesky field, initial diameter, and normal contacts.

