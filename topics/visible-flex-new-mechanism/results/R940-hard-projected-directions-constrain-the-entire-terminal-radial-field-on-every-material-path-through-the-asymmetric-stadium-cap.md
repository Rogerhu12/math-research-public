# Hard spherical directions bound the squared radius throughout the terminal stadium cap

The metric $g$ is the original strongcut stadium metric with belt parameter $.18$. We take the terminal hard negative-curvature collar at phase $.95$ and material shift $.32$. Each radial candidate below uses the same material domain, including the complete upper cap. The squared radial distance is $f=|Y|^2/2$ and $r=\sqrt{2f}$. In the numerical comparisons the metric tolerance is $\epsilon=10^{-6}$.

## A hard-to-hard path uses only first derivatives of the radial field

Let $U=Y/r$. For any material curve $c$ and any $\epsilon$-relative realization of $g$, differentiation gives
$$
\left|(U\circ c)'\right|^2
 =\frac{|dY(c')|^2-dr(c')^2}{r^2}
 \le \frac{(1+\epsilon)g(c',c')-dr(c')^2}{r^2}.
$$
If both ends lie in the hard collar, their directions are fixed. The spherical distance between these prescribed directions is at most the integral of the square root of the right side along *every* such material path. Thus one sufficiently short path rules out the specified scalar independently of the reconstruction of its two angular coordinates. The exact pointwise and path inequalities require neither positive support nor a graphical cap.

At positive support a closed embedded realization projects bijectively to the sphere if its radial projection is a degree-one covering. Consider any simple material circle with cap side $D$. For $\lambda=1-|dr|_g^2>\epsilon$ its angular area is bracketed by
$$
A_-=\int_D\frac{\sqrt{(1-\epsilon)(\lambda-\epsilon)}}{r^2}\,dA_g,\qquad
A_+=\int_D\frac{\sqrt{(1+\epsilon)(\lambda+\epsilon)}}{r^2}\,dA_g.
$$
These follow from the two quadratic-form bounds on $g_Y-dr^2$. Its perimeter is at most $L_+=\oint\sqrt{1+\epsilon-(Tr)^2}\,ds_g$, with $T$ the $g$-unit tangent. The spherical isoperimetric inequality gives $L_+^2\ge \min A(4\pi-A)$ on $[A_-,A_+]\cap[0,4\pi]$. All four sampled terminal fields below passed this perimeter test on the 273 circles. The least computed margins were $1.1941,.2415,.2547,.2507$.

## Directional path and rectangular curvature measurements on four retained fields

The domain graph contains original material meridians, circular arcs on the return, and corresponding meridians and parallels all the way to the last regular cap latitude at $\alpha=\pi/2-.002$. It includes the additional true transition samples on each selected upper meridian. A shortest graph path supplies an explicit material route. Its cost is a quadrature of the curve integral and the archive contains the route and all hard-pair prices. The finest grid uses 64 original hard directions shared exactly by the stored material grids. The spherical lower bound is evaluated using the actual shifted hard jets.

For each of 256 true return rectangles we also measured $\int(1-K_\gamma)dA_\gamma$, where $\gamma=(g-dr^2)/r^2$. In addition to the area this uses the four oriented geodesic-curvature integrals and the four exterior angles. With $(s,y)$ positively oriented, let $\alpha$ be the $\gamma$ angle between the positive coordinate velocities. The signed corner contribution after subtracting $2\pi$ is $-\alpha_{\rm lower,left}+\alpha_{\rm lower,right}-\alpha_{\rm upper,right}+\alpha_{\rm upper,left}$. In forming each residual we subtract the initial-field control evaluated with the same quadrature. Its largest uncorrected cell residual decreased from $.000896$ to $.000225$ to $.0000481$ on the three grids.

| Terminal radial field | Sum of absolute signed defects on 256 rectangles | Shortest-path deficit for its worst hard pair | Pairs over the angular bound out of 2016 |
| --- | ---: | ---: | ---: |
| Original scalar from the upper placement | 35.0021 | .78463 | 907 |
| Narrow aperture correction | 10.7391 | 1.17752 | 972 |
| Wide aperture correction | 34.0204 | 1.52061 | 895 |
| Nested circle correction | 18.4202 | 1.24225 | 1049 |

For the nested scalar the finest worst pair comprised opposite hard labels 0 and 32. Its exact-direction numerical separation is $3.0003692776$ radians and the path cost is $1.758124043$. Coarser grids on the same pair gave $1.887439$ and $1.750225$. On the finest grid the rectangular signed sum is $-.0013730$ even though the sum of absolute contributions is $18.4202$. The largest cell difference between direct integration of the scalar Gauss defect and the contour computation was $.012736$. These are finite tests on the specified radial fields. Rigorous continuum exclusions would require directed bounds on the lengths, scalar values and hard directions of the selected paths.

Run 47713642973, job 146284836641, stored the three-grid comparisons in artifact 16014601340, 176276 bytes, SHA-256 `637d1ff8b4f7f184ae1550cee85e64e2ef57ea1dc058121db86501d4a874e6b8`.

[Four scalar fields, their specified material paths and rectangular Gauss–Bonnet checks](../scripts/r940_check_the_regional_spherical_area_and_the_intrinsic_angular_distance_between_actual_hard_marks_on_four_terminal_radial_fields.py)

## Change the scalar using actual path derivatives and upper convexity

For fixed material velocity $v$ define $N=\sqrt{2f(1+\epsilon)g(v,v)-df(v)^2}$. The angular path integrand is $N/(2f)$. Its partial derivatives in the value and directional derivative of $f$ are $(1+\epsilon)g(v,v)/(2fN)-2N/(2f)^2$ and $-df(v)/(2fN)$. We summed those loads on 224 actual material curves, preserving all additional cap transition samples. A centered perturbation of the complete field checked the 224 derivatives to $2.94\,10^{-9}$.

In the original orthonormal material frame, positive support gives $b=(\nabla_g^2 f-g)/w$. The convexity sign proved for this complete upper cap therefore requires $\nabla_g^2 f\preceq g$ on that cap. We included this as an active spectral penalty along with the two-sided curvature window and a sampled lower support of $.955$. The free scalar space includes the regular hard-mask basis and five cap modes obtained from the genuine original Cartesian field, tapered on the return. In particular it can change the squared radius of the whole upper cap by a translation.

At the twelfth iterate the maximum training path deficit decreased from $1.17150$ to $.92521$ and the greatest positive virtual cap curvature from $3.92837$ to $1.89335$. The final independent search over 64 hard labels found a new path from label 31 to label 62, with angular separation $2.98263444$ and estimated cost $2.04141321$. The new maximum deficit is $.94122123$, with 970 pairs over the bound. The position-trace reconstruction has maximum Gram error $2.127225$ and maximum curvature $12.26587$. The full hard-trace map has maximum Gram error $2.168458$, maximum curvature $36.23903$, minimum support $.724742$ and smallest sampled chart Jacobian $.00192714$. The corresponding two receiver diameters are $7.512297$ and $4.170063$ and the vertical width is $.571565$. The rolling tests still have negative gaps. These updates restore positive sampled angular orientation to the full-trace map while leaving large metric and curvature defects.

Run 47714503897, job 146287529152, saved the complete changed field, routes and two physical realizations in artifact 16013949111, 113453364 bytes, SHA-256 `f7b7660b81e62bd061f2f7b85b6571cf64187882ca7bef29db53d4e363e24b60`.

[True angular-path loads, convexity branch and both physical fields](../scripts/r940_change_one_whole_terminal_radial_field_to_restore_geodesic_angular_distances_under_the_convex_branch_of_the_actual_stadium_cap.py)

## An initial material chain gives an unconditional terminal polar radius below $4.02$

This estimate applies to an arbitrary terminal embedding with the prescribed hard waist and relative metric tolerance $10^{-6}$. The true spatial position of the polar material point is unknown. The derivation uses the proved initial reach $.955$ and the definition of the actual strongcut cap. It requires no selected terminal scalar, upper-cap pose or radial support.

Write $R=.996$, $B=3.72$, $h=B+R=4.716$, $b=1+22/65=87/65$, $t=3.692$ and $z_*=.211$. The initial reference has the following material points, given here in world coordinates:
$$
p_\pm=(0,0,\pm b),\quad
Q_\pm=(0,1.34,\pm b),\quad
T_\pm=(0,t,\pm b),\quad
D_\pm=(0,h,\pm z_*),\quad P=(0,h,0).
$$
The first two $p$ are antipodal waist labels. The segments $Q_\pm T_\pm$ and $D_\pm P$ are straight pieces of the actual initial surface. To check the first claim on the underlying core, take $x=0,\ z=\pm(b-R)$. The stadium gauge equals one, the second cylindrical gauge is at most $t^2/B^2<1-10^{-5}$, and the planar cutting functional is at most $(t+.2(b-R))/3.77<1-.002$. The $R$-offset therefore moves only the $z$ coordinate. For the second segment use core $x=0,\ y=B,\ |z|\le z_*$. The cylindrical gauge now equals one, while $z_*^2/(b-R)^2<1-10^{-5}$ and $(B+.2z_*)/3.77<1-.002$. Its offset moves only the $y$ coordinate. Both pieces lie outside the smoothing transitions with strict slack.

For a submanifold of reach at least $r_0$, endpoints with Euclidean chord $d<2r_0$ have complete intrinsic distance at most $2r_0\arcsin(d/(2r_0))$. Apply this with $r_0=.955$ to $p_\pm Q_\pm$ and $T_\pm D_\pm$. Their intrinsic distances are strictly less than $1.4853$ and $1.763$, respectively. These estimates use only chains in the complete material sphere. They hold even if the shortest curve leaves the upper cap. In particular
$$
d_{g_0}(p_\pm,P)<1.4853+(3.692-1.34)+1.763+.211=5.8113.
$$
All numbers in this inequality admit rational checks. Writing $c=1.91$, the increasing sine on this interval satisfies $\sin x\ge x-x^3/6+x^5/120-x^7/5040$. Substituting $x=1.4853/c$ and $1.763/c$ gives $c\sin(1.4853/c)>1.34$ and
$$
[c\sin(1.763/c)]^2>(4.716-3.692)^2+(87/65-.211)^2 .
$$

At the terminal time the same material waist points are true spatial opposites $H$ and $-H$ about the original waist center. The arclength shift $.32$ preserves the half-period central inversion. Before the shift the weak initial axis has terminal axial radius $b+.95(A-b)$, with $A=1+22\prod_{j=2,4,\dots,64}j/(j+1)$. The axial derivative at the extremum vanishes and the waist curvature is at most one. The axial loss under the shift is at most $.32^2/2$, hence $|H|>4.2022$. If $Y$ is the terminal position of $P$, both distances $|Y\pm H|$ are at most $5.8113\sqrt{1000001/999999}$. Adding their squares proves
$$
|Y|^2<5.8113^2\frac{1000001}{999999}-4.2022^2<4.02^2.
$$

The reported polar radii of the narrow, wide, nested and path-adjusted scalar fields are $5.2824333$, $5.4069535$, $5.2651554$ and $4.4522552$. Any exact field prescribing one of these values requires a change of at least $1.26243$, $1.38695$, $1.24515$ or $.43225$, respectively, just at the pole. The original upper-placement scalar at $3.0627556$ passes this particular bound. A general completion can change the whole positive cap and its polar radius.

[The original capped body and all active smoothing branches](../scripts/r940_evaluate_the_complete_asymmetric_plane_cut_stadium_caps_with_physical_six_jets_and_two_regular_material_charts.py)


## Control of the material path quadrature

Reusing the same coordinate-line integration for **ordinary initial arclength** exposed an error that affects the interpretation of the preceding numerical angular paths. At the true initial polar point, the resulting estimated intrinsic length falls below the known initial Euclidean chord by $.59030$ on one comparison grid and $.62864$ on the finer grid. Over all graph sites the worst corresponding discrepancy is $.87398$ and $.99255$, respectively. The added transition samples on selected meridians do not supply upper error bounds across all thin cut regions. Consequently the finite angular deficits and the fitted model's reduction of them describe those discrete quadratures. They do not establish a true angular distance violation on any of the plotted paths. In particular, the first unknown-position relaxation's infeasible labels are withdrawn as geometric exclusions.

A separate graph used the initial reach to replace each length by $2r_0\arcsin((|\Delta X_0|+2\delta)/(2r_0))$, conditional on the stated position allowance $\delta$ for each genuine material label. The first 6856-point graph admitted all 122 individual unknown-position relaxations. A missing import stopped that first run after these checks and before the remaining graph and integrated-area calculation. The rigorous polar bound $4.02$ above uses two explicit analytic chains and rational sine bounds. The numerical path integration is absent from its proof.

Run 47716449832, job 146293734697, archived the initial control and the signed dual rows in artifact 16016080860, 39523 bytes, SHA-256 `bfe0d117b18ae1d885f3f8c3ac18a0fcd4a8ecbfd2e0b9b4dc3b17e2e8a56bab`.

[Original points, hard terminal controls and the path audit](../scripts/r940_check_the_initial_and_prescribed_hard_controls_then_extract_weighted_obstructions_for_free_terminal_stadium_positions.py)


## A shorter initial route and the terminal polar radius

The prescribed initial return gives a stronger upper bound on the same two paths, without evaluating the narrow cap-transition charts. Write its original embedding as $Y(s,y)=X(s,j(y))+(y-j(y))e_y$, with $V=X_v$ and $u=j'$. At the waist $V(s,0)=e_y$. With the original clock, $j^2\le .20464$, and its rising and falling branches satisfy $0\le u\le1$ and $-1\le u\le0$, respectively. For the polynomial part this follows by differentiating $q'^2-4q$, where $q=j^2$, using $q''\le2$ and symmetry about the maximum. The final taper has $u=-(1-z)^2(1+2z)$ for $0\le z\le1$.

On the whole interval $0\le j\le\sqrt{.20464}$ the original characteristic comparison gives $|V_j|=|n|<.795$. Indeed $|n|=2d pq/(p+q)\le dM(j)$ with $d=.18$, $M_0=4.14$ and
$$
 M(j)=\frac{M_0\cosh(dj)}{\sqrt{1-M_0^2\sinh^2(dj)}}.
$$
The maximum of $dM$ on this interval is below $.795$. Thus $|V-e_y|\le .795j$. Since both vectors are unit, the exact speed satisfies
$$
 |Y_y|^2=1+(u^2-u)|V-e_y|^2.
$$
The rising branch has speed at most one. On the falling branch $u^2-u\le-2u$ and $\sqrt{1+x}\le1+x/2$. Integrating the excess speed by changing variable to $j$ gives
$$
 L(p_\pm,Q_\pm)
 \le 1.34+.795^2\int_{\rm falling}(-j')j^2\,dy
 =1.34+\frac{.795^2}{3}(\sqrt{.20464})^3<1.35959 .
$$

The actual shifted terminal length of the weak radius improves as well. At terminal phase $.95$, the angular radius of curvature from the unshifted extremum is
$$
 \rho(\theta)=1+1.1\cos^{64}\theta+20.9\sin^{64}\theta
 \ge 2.1-35.2\theta^2 \qquad(0\le\theta\le .2).
$$
This follows from $\cos\theta\ge1-\theta^2/2$ and Bernoulli's inequality. Integration gives $s(.2)>.32$ and $s(\theta)\ge1.63\theta$ throughout the arc. The axial loss over the material shift is at most $\int_0^{.32}s/1.63\,ds=.32^2/(2\cdot1.63)$. The gain in the orthogonal coordinate is at least $.32(1-.2^2/2)$. Consequently both opposite shifted labels have radius
$$
 |H|\ge\sqrt{\left[b+.95(A-b)-\frac{.32^2}{2(1.63)}\right]^2+(.32\cdot.98)^2}>4.2336 .
$$
Keeping the previously certified $Q_\pm T_\pm D_\pm P$ pieces gives $L(p_\pm,P)<1.35959+2.352+1.763+.211=5.68559$. Their two common-metric ball inequalities yield the strictly geometric bound
$$
 |Y(P)|^2<5.68559^2\,\frac{1000001}{999999}-4.2336^2<3.796^2 .
$$
The same material polar point is constrained for every completion of the given hard data. The four previously excluded prescribed radii are separated from this bound by more than $1.48643$, $1.61095$, $1.46915$ and $.65625$ respectively. Its value $3.0627556$ in the original radial input remains below the bound.

[Full initial characteristic comparison for the stronger stadium return](R940-weighted-angular-derivatives-continue-the-whole-stadium-cauchy-belt-until-an-explicit-amplitude-bound.md)


## Recovered endpoints and one joint matrix for unknown positions and normals

Two new complete-surface intrinsic graphs include the 64 negative-belt rim labels, the corresponding 64 true waist labels, the proved polar paths above and the actual cap and return labels. Their sizes are 7,269 and 16,504 vertices, with 552,928 and 1,995,446 directed edges. All 122 free-position relaxations passed on each graph. Their outer pole-radius estimates are $3.612987$ and $3.623700$. These numbers use a $10^{-4}$ initial position allowance for the sampled coordinates. The proof of $3.796$ in the preceding section is independent of that allowance. The stellar-area necessary lower estimates are $1.08627$ and $1.05030$ against the hard solid angle $5.43110$. Some distant points in the fine graph have no finite route, and contribute zero to its lower-area estimate.

For independent fixed-radius tests, let $L_{ij}$ be a true intrinsic upper on the original metric, let $\lambda=\sqrt{1000001/999999}$, and write $Y_i=r_iU_i$. The identity
$$
 |Y_i-Y_j|^2=(r_i-r_j)^2+4r_ir_j\sin^2(\angle(U_i,U_j)/2)
$$
bounds the turning of the true radial directions on each edge. For a radius uncertainty $\delta_r$ replace $|r_i-r_j|$ by $(|r_i-r_j|-2\delta_r)_+$ and each denominator radius by $r_i-\delta_r$. If the resulting squared difference exceeds $\lambda^2L_{ij}^2$, that edge fails directly. Otherwise summing the resulting angular upper bounds along a true material chain bounds the separation of its two fixed hard directions. The current test uses $\delta_r=10^{-5}$ and deducts a further $3\cdot10^{-7}$ from the excess for the measured hard directions.

All five candidate fields passed the individual edge radius-difference inequalities. They each exceeded at least one chain bound. The table gives the largest measured excess in radians. Only endpoint radii, initial spatial chord-chain bounds and hard directions enter these tests.

| Prescribed field | 7,269-point graph | 16,504-point graph |
|---|---:|---:|
| Original | .220315 | .219861 |
| Narrow | .079549 | .082277 |
| Wide | .137893 | .139329 |
| Nested | .153749 | .159873 |
| Path-adjusted | .141611 | .143307 |

For the original scalar, the fine graph uses 62 vertices. Its measured hard separation is $2.816094296$, while the accumulated upper is $2.596232545$. The chains and their material labels are archived. Applying those numerical values as rigorous exclusions requires validating the initial coordinates and true hard directions to the quoted accuracy.

A separate test releases both positions and normals at 14 material sites, and fixes 192 true hard samples. It introduces one Gram matrix for the three fixed spatial axes, the 14 free positions and the 14 unit normals. For $D_{ij}=|Y_j-Y_i|^2$ and $\Delta_{ij}=Y_j-Y_i$, the ordinary rolling balls and the opposite signed centers give
$$
 D_{ij}\ge 2r|\Delta_{ij}\cdot N_i|,\qquad
 D_{ij}\ge 2r|\Delta_{ij}\cdot N_j|,\qquad
 D_{ij}\ge r^2|N_i-N_j|^2+2r|\Delta_{ij}\cdot(N_i+N_j)|.
$$
These inequalities are affine after writing each sign separately. Intrinsic path bounds, initial chord lower bounds, and the normal turning bound $\angle(N_i,N_j)\le\lambda L_{ij}/r$ are included. The two initial controls and the four terminal tests, including an optional $.955$ radial-support bound, had feasible positive semidefinite matrices. All six had numerical rank 31. On the fine terminal graph the maximum squared length outside the three fixed world axes was $2.071$ without the support constraint and $2.080$ with it. The physical three-dimensional realization and the continuum metric are still open.

Run 47717083936, job 146295784243, saved both original graphs, predecessors, all hard constraints and all 122 free sites in artifact 16015972572, 21380939 bytes, SHA-256 `6d7d62f5574260f5aa7fff41a4f4ce5317a711d611907fc26dd2c70299e8d6f1`. Run 47717372400 saved the five endpoint tests in artifact 16015319535, 1899803 bytes, SHA-256 `f2b4c638f75903046a0453ebf9587d89141f06d7a86b1ee68ad7e2dff4cbdda2`, and the joint matrices in artifact 16015911688, 40562 bytes, SHA-256 `958880bc45bb754695de0cc15a3c5fd9ef5e7840bd25e56015c41dd2b34a7c28`.

[Recoverable initial graphs](../scripts/r940_bound_true_initial_material_distances_by_spatial_chains_of_short_chords_before_testing_the_unknown_terminal_stadium_cap_positions.py) · [Endpoint angular bounds and joint free-space matrices](../scripts/r940_constrain_the_direction_change_of_every_candidate_radius_and_the_joint_gram_matrix_of_free_stadium_cap_points_and_normals.py)


## Outward validation of all ten endpoint chains

The two graphs selected ten chains. A separate check reconstructs their actual material parameters, enclosures of both true hard directions and intrinsic length uppers for every edge. The hypotheses on the five candidate inputs are explicit. At each listed material station the terminal radius must agree with its archived prescription to within $10^{-5}$. This is enough to exclude each of the five prescriptions. A new radial function may change those values.

On the positive cap the original stadium angle is enclosed by the residual of the exact Fourier arclength primitive, since the derivative of that primitive is at least one. The original convex scaling is bracketed on either side of its level one. The analytic convex normal then encloses the true offset point on the regular cap, both transition families and the Cartesian polar chart. On the controlled return, put $P(j)=\cosh(.18j)$. In the orthonormal Fermi frame,
$$
 Y_s=P(j)E,\qquad Y_y=uV+(1-u)e_y,\qquad
 |V_j|\le .795,\qquad E_j=mN,\qquad |m|\le .18 .
$$
At the waist $V=e_y$ and $N\cdot e_y=E\cdot e_y=0$. The resulting bounds include $|N\cdot e_y|\le .795j$ and $|E\cdot e_y|\le .18\cdot .795j^2/2$. Hence $|g_{sy}|\le P(j)\,.18\cdot .795j^2$, using $|1-u|\le2$. The previous speed estimate controls $g_{yy}$. Every straight material segment in $(s,y)$ is bounded on twelve subintervals. Independent spatial enclosures also give
$$
 |Y(s,y)-\Gamma_0(s)-y e_y|\le .795j^2/2 .
$$
The code takes the smaller valid upper among this spatial short-chord estimate, the direct return path where applicable, and routes through actual points on the common cap interface. Thus the result does not require a $10^{-4}$ accuracy assertion for a stored return position.

At a terminal hard endpoint of height parameter $.30$, the true position differs from $\Gamma_{.95}(s+.32)+.30e_y$ by at most $.795\cdot.30^2/2$. An outward arcsine bound transfers that spatial error to the two radial directions. At the waist the true Fourier primitive gives the directions directly. The two independent 144-bit calculations give the following lower margins, rounded down.

| Archived radii | Coarser route | Finer route |
|---|---:|---:|
| Original | $.1732964$ | $.1693320$ |
| Narrow | $.0490876$ | $.0500746$ |
| Wide | $.0936279$ | $.0901114$ |
| Nested | $.1278876$ | $.1304158$ |
| Path-adjusted | $.1105525$ | $.1091484$ |

In particular the 62-station original route has true endpoint angle greater than $2.79918821$, whereas all admissible turns on that route sum to less than $2.62985613$. For this input the obstruction occurs despite its polar radius satisfying the bound $3.796$. The constraints involve values at multiple interior material points.

Run 47718821331, job 146301367974, saved all ten station lists, prescribed radii, edge uppers and endpoint comparisons in artifact 16016492383, 39385 bytes, SHA-256 `15bad2640196d4d8aa65fdd9073e26a3c46ebfdfb263d97b8e3999a51fefd941`.

[Outward reconstruction of the actual cap points, return paths and true hard directions](../scripts/r940_validate_the_material_coordinates_of_spatial_stadium_chains_and_their_prescribed_terminal_radii.py)
