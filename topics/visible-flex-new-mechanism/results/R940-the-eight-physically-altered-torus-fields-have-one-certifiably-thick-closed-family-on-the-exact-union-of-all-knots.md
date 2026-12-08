# Global geometry of the changed torus after eight coupled world and period steps

This family uses the physical, material and target coefficients from [eight joint updates](../notes/2026-12-08-three-genuine-fields-move-from-the-proved-spline-torus-and-leave-a-common-metric-residual.md), artifact 16165639229. Its physical correction consists of seven $8\times10\times3$ control arrays with SHA256 **ff7e6c87d9c5994f415f7c046629565be5148b687fee0c50b97b3fbc0529198d** when written as consecutive little-endian binary64 values. Let $Y_t,U_t$ be the two [original $81\times73$ splines](R940-a-positive-whole-time-material-chart-and-an-outward-space-time-focal-test-on-a-complete-spline-torus.md), $V_t$ the new physical correction, and $\chi_t$ the new two-component material correction. Its world family and material maps are
$$
 X_t=Y_t+V_t,\qquad F_t(y)=X_t\bigl(U_t^{-1}(y+\chi_t(y))\bigr).
$$
The following bounds on this particular changed family hold over all material points and every real time:
$$
 D_0\le2.66478,\qquad \operatorname{reach}(F_t(T^2))\ge0.266478,\qquad
 \delta_{\rm mat}>0.30862622D_0,\qquad \delta_E>0.07016445 .
$$
The last number is an absolute world length. For the prescribed material coordinates some tangent requires common relative metric error above **0.37638302445**.

## Exact common refinement and curvature

The original world spline has $81\times73$ spatial intervals and 64 time intervals. The added world spline has $8\times10$ spatial intervals and six time intervals. All knots are rational. Their common refinement has $88\times82$ spatial cells and 68 temporal intervals. Each summand is represented on the same spatial cell by its degree-five blossom at five endpoint arguments. Linear interpolation gives its controls at each common time endpoint. Adding the two resulting Bernstein control nets represents the original mathematical sum exactly. Interval arithmetic encloses its dyadic input values and all rational operations.

The convex hull of every initial Bernstein control contains the entire initial image. A hierarchy over the 259,776 controls bounds their diameter by comparison of each upper squared distance with the lower endpoint of the squared rational test value. A chord between two actual initial knot values also provides a lower bound. This gives
$$
 2.6634355991453988\le D_0\le266478/100000.
$$
At $r=266478/1000000$, the two signed generalized curvature pencils $G\pm rII$ are strictly positive on every common space-time cell. The interval test uses the orthonormal midpoint frame and the finite covariant second-derivative remainder from the [original proof](R940-a-positive-whole-time-material-chart-and-an-outward-space-time-focal-test-on-a-complete-spline-torus.md). It certified **499,097 leaves**, with zero remaining and zero sign violations. Thus every world map is an immersion and $|\kappa_i|<1/r$. [Focal and initial diameter run 48056929403](https://github.com/Rogerhu12/math-research-public/actions/runs/48056929403), job 147444737627, trigger dc4570e761f65e71fde93a0716545e2ae9d64521, [source](../scripts/r940_evaluate_the_exact_common_knot_refinement_of_two_unequal_world_splines_and_their_full_time_focal_pencils.py) 1ecbc31c7cf7a9073c00678331fce2e16df51188. Artifact 16164094254, 14,672 bytes, SHA256 **fed025881f1376653e8e29f47458551aa712b32208d800d46c41a30947cffb9f**.

## Nonlocal normal chords at the new radius

The pair verifier compared the physical correction byte for byte with the preceding focal certificate. Each cell has its own local unit-square coordinates. Joining these coordinates piecewise affinely provides a periodic bi-Lipschitz chart for material routing. The underlying physical surface retains its original $C^4$ coordinates across every knot. Integrating a path composed of the local charts uses each cell's actual derivative, including its width.

For every parameter pair and time the verifier either separates the coordinates by more than $2r$, certifies a nonzero tangential chord component, proves local monotonicity, or constructs a true path of length less than $\pi r$. For the last test compactness supplies a minimizing geodesic between distinct parameter points even while only immersion has been proved. Its positive length $L<\pi r$ and $|\kappa_i|<1/r$ give an initial tangent projection of the chord at least $r\sin(L/r)>0$. Thus none of the surviving short-path pairs can be coincident or double-normal.

The complete calculation visited **38,914,835 hierarchy pairs** and **17,749,123 fine cases**. It detected 589,542 entire short-path blocks. All 68 time intervals closed with **zero unresolved pair regions**. Each slice is consequently an embedding. The signed rolling quotient $|q-p|^2/(2\langle q-p,N_p\rangle)$ can attain a value less than $r$ only at a double-normal chord of length less than $2r$, by the previously proved two-foot stationarity argument. This proves the full two-sided reach bound. [Pair run 48057584659](https://github.com/Rogerhu12/math-research-public/actions/runs/48057584659), job 147446988014, trigger 7853306ee104e40cb47fddc76fa0ca59e4320905, [source](../scripts/r940_screen_all_double_normal_chords_of_the_changed_two_spline_torus_with_intrinsic_paths_on_the_exact_knot_union.py) 8b416e873ffbb8549b28e95aae7a1ac5e3fa32b2. Artifact 16167106000, 14,693 bytes, SHA256 **598879d9feb2f26f08f85c751925cd417e7e401681b0237261c6c15c9eea0387**.

## Registered motion, genuine world change and common-metric requirement

Rational control differences on the new material spline give $\|D\chi_t\|<0.219477$ over the whole time interval. Thus $y\mapsto y+\chi_t(y)$ is a degree-one diffeomorphism. The original map $U_t$ remains the previously certified positive global diffeomorphism. Both time-dependent compositions are continuous in $C^2$. Each control matrix for the new common SPD factor $I+H$ dominates $0.873I$, and so does its entire spline.

For the endpoint material test, $y+\chi_t(y)$ was evaluated exactly at rational labels. A rational inverse residual for $U_t$, combined with its global inverse differential bound below 10, encloses the corresponding physical parameters. Both spatial spline contributions were evaluated there. The error of the rounded three-dimensional positions was below $1.263\times10^{-9}$. Integer-weight centering and four positive rational leading minors of the quaternion matrix bound give the two motion branches after the position error is deducted:
$$
 \delta_+>0.822420997474,\qquad \delta_->1.198962997474 .
$$
They exceed $0.30862622D_0$ and $0.44992944D_0$ respectively. A terminal chord exceeds $2.805108908209$, so even after arbitrary rigid motions the endpoint Hausdorff distance exceeds $(2.805108908209-2.66478)/2>0.07016445$.

At $y=(36319/41000,23319/47000)$ and $v=(-364165147,635834853)/10^9$, the initial-to-terminal ratio $|DF_0v|^2/|DF_1v|^2$ exceeds $2.207096789248$. The calculation differentiates both new spatial splines and the material correction at the same exact rational label. The two inverse residuals are below $1.01\times10^{-29}$. Hence the ordinary relative error against any common metric in this registration exceeds $(2.207096789248-1)/(2.207096789248+1)>0.37638302445$. The earlier unmarked endpoint obstruction concerned two different physical images. The separate seven-step logarithmic Gauss–Newton continuation changes the physical shape again.

[Motion and material derivative run 48057480639](https://github.com/Rogerhu12/math-research-public/actions/runs/48057480639), job 147446633536, trigger dfbe261011684fa7fd48fcce98cfb28c61cb7f95, [source](../scripts/r940_prove_signed_material_motion_and_a_metric_witness_for_the_changed_torus_with_two_spatial_splines_and_two_material_maps.py) ef5f1cc793243934e66da73fa15abd5d2b7ff861. Artifact 16164789059, 811 bytes, SHA256 **0d2b825fae321b80c044fc7f25bb804c9a9690753ae23c3f9bbfba1526d223cd**.
