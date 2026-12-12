# The transverse gap between two exact Hu faces constrains their shared rigid placement

The unchanged near and far faces of the first widened Hu elbow already violate the radius requirement. Moving the far face gives a new complete transverse section on the full longitudinal strip. Both transition bands now need their own curvature correction.

## A shared translation tested from intrinsic and extrinsic data

Use the [exact open screw patch](./R940-the-positive-side-of-the-Hu-elbow-has-an-exact-variable-pitch-immersion-and-a-single-normal-tube-across-both-parabolic-meridians.md) on the far face and the evolving cylindrical patch on the near one. The material coordinates are longitudinal arclength `s∈[−.4,.4]` and the original closed meridian arclength `v`. The target metric is `J(v)² ds²+dv²`. Both rigid faces have that metric. Rotate the far face about the second world axis and add the single translation `h e₂`. All stations and both feet share this same translation.

A positive-going geodesic across one transition has conserved `J² ds/dl=P`. For a pair of endpoint material stations solve for its longitudinal displacement by integrating `P/(J√(J²−P²))` in `v`. The length integral has integrand `J/√(J²−P²)`. This fixes both tangent directions `T₀,T₁` using the actual oriented endpoint derivatives. Any exact realization with reach at least `R=.270259` must satisfy, for every unit spatial direction `e`,

\[
 e\cdot(X_1-X_0+h e_2)\le
 \int_0^L\cos\max\{0,\angle(e,T_0)-l/R,\angle(e,T_1)-(L-l)/R\}\,dl .
\]

The speed is one and the spatial acceleration of a material geodesic is bounded by the normal curvature. The endpoint tangents must themselves have spherical distance at most `L/R`. Before any transition is filled, the two ordered normal feet on each pair of rigid faces also require

\[
 |d+h e_2|^2\;\ge\;2R\,|N\cdot(d+h e_2)|.
\]

Each covector gives a half-line and each foot excludes at most two open intervals on the same translation axis. Their finite intersection uses the actual circles and open screw jets. [Reproducible window calculation](../scripts/r940_intersect_geodesic_endpoint_tangent_windows_and_both_oriented_far_feet_for_one_Hu_elbow_pose.js)

For a first trial the immutable far band began after 91% of each curved meridian. Its terminal pitch and yaw were both .12. When the shift was zero, a rigid near/far ordered pair had ordinary contact ratio above 1.4559. Later full-strip changes of the transition alone cannot repair that pair. After seven physical Cartesian corrections, degree elevation, and two further fits of the oriented principal rates, one actual full-time candidate still showed a peak contact ratio of 1.46168, a focal ratio of 1.26402 and metric error .43178 on an independent mesh. This measurement used eleven times, thirteen longitudinal stations, 129 periodic meridian stations and 30,917,172 ordered noncoincident pairs.

A second physical movie keeps a thinner but positive-width curved part on each side of the far straight face, starting after 97% of the curved meridian. Its pitch, yaw and translation are

\[
 p=.55t,\qquad \gamma=-.3t,\qquad h=-.27t-.09\sin(\pi t).
\]

With thirteen stations on each boundary, 196 support directions and sixteen sampled far meridians, the surviving translation intervals at the five times are as follows. Endpoints below are rounded values from numerical quadrature, not certified enclosures.

| time | lower | upper | installed |
|---|---:|---:|---:|
| 0 | −.32649 | .02692 | 0 |
| .25 | −.34613 | −.09190 | −.13114 |
| .50 | −.35219 | −.20098 | −.225 |
| .75 | −.36319 | −.25255 | −.26614 |
| 1 | −.32003 | −.21808 | −.27 |

A subsequent test using a constrained geodesic gives a [rigorous 30 ppm obstruction for this pitch and yaw](./R940-a-short-geodesic-in-the-actual-Hu-elbow-rules-out-the-two-terminal-face-poses-even-at-thirty-ppm.md). The two vertical directions that give the obstruction were absent from the five-time finite window above.

## Physical return across both transitions

The near seed sweeps the actual original meridian along the longitudinal cylinder with curvature `(1−t)k`. The far formula is extended separately along each open ramp and rotated and translated as above. Across the ramp the position interpolates these two actual spatial maps with `q³(10−15q+6q²)`, where `q` is the local material fraction. Its first two derivatives vanish at both seam endpoints. To this position add a vector-valued Bernstein polynomial, with its first and last three meridian control rows zero. The lower ramp receives the reflected field at `−s`. This gives a literal spatially C² periodic meridian for every time and the original field at zero. It fixes each face and its full two-jet throughout the motion. The surfaces have two longitudinal boundary circles; no exterior capping is implicit.

The first correction on this new geometry uses degree seven longitudinally and thirteen transversely, with all three world components free. At the terminal pose it reduced the sampled spectral defect from 1.55 to .233, though the separate focal audit still gave 2.36. With the correction ramped over the actual movie, the same independent full-strip window gave .35258 for the three-Gram error, 2.45427 for the focal ratio and 2.24850 for the ordered contacts. The worst contact this time is within the lower transition near the near face, so internal two-jet freedom can move it. These finite errors remain above the required common-metric and reach windows. [Physical position, two-jet corrector and time audit](../scripts/r940_join_the_two_actual_Hu_elbow_faces_by_full_Cartesian_ramps_and_release_their_common_rigid_pose.js)

## Full-time correction using both ordered ordinary feet

The next field keeps the new placement and adds two independent world displacements on each ramp with time weights `t` and `4t(1−t)`. Their transverse coefficients are still clamped through order two. All tests differentiate this one literal position. For `d=X_q−X_p`, unit normal `n_p`, and signed rate `k=2R n_p·d/|d|²`, its directional derivative is

\[
 Dk=\frac{2R\,Dn_p\cdot d+(2R n_p-2k d)\cdot(DX_q-DX_p)}{|d|²}.
\]

In computing `Dn_p·d`, take the material coefficients of the tangential projection of `d` and contract the corresponding first derivatives of the displacement with the negative of the true normal. Both positions contribute, including when one foot lies on the other side of the periodic join. Central spatial-control perturbations at the active simple eigenvalues and ordered contacts gave relative derivative discrepancies below 6×10⁻¹¹ for each of the three types (Gram, focal and ordinary).

The endpoint predictor had degree eight by fifteen. Twelve accepted simultaneous updates at training and offset time stations were followed by a separate 13-time check with 145 meridian stations, 15 longitudinal positions, and 61,469,850 actual ordered pairs. This gave full spectral error .53723925, focal ratio 1.43880393 and ordinary ratio 1.42743058; the smallest observed relative area was .68626730. The ordinary peak occurred at the midpoint of the motion between meridian coordinates 1.62864 and 1.60784, and the focal peak at the terminal time. This improvement in the two contact errors costs metric accuracy. [Physical time update with the two-foot derivative and full check](../scripts/r940_correct_two_full_time_dependent_world_fields_against_every_metric_principal_rate_and_both_ordered_Hu_ramp_feet.js)

### A directed obstruction on the two unchanged faces

For the first terminal pose with pitch and yaw both .12 and zero shift, take the **midpoint of the far straight meridian face** at longitudinal material station `s=−4/15`. Take the near straight point `(−2/5,0,.032)`. At the far midpoint the two integrated meridian primitives are exactly zero by their normalization. Write `S=sin(ωs)`, `C=cos(ωs)`, `c=cos(.12)`, `b=sin(.12)`. The far position and a true unit far normal are

\[
 P=(crS+bps,\ 1/k-rC,\ -brS+cps),\qquad N=(-cS,\ C,\ bS).
\]

Here `r=√(J_F²−p²)/ω`. The established far-face bound gives `2.60<J_F<2.842`. Substitution in the stationary equation at .002 gives a positive left-minus-right value throughout the established parameter range `1.901<C_0<1.923`, so the root is in `[0,.002]`. The companion program uses outward binary intervals, Taylor degree 18 with the uniform nineteenth-order remainder, and eighty subintervals for `J_F`. It gives

\[
    2R|N\cdot(P-(-2/5,0,.032))|/|P-(-2/5,0,.032)|^2>1.3990 .
\]

Consequently any completed closed extension retaining these two physical points and the far tangent plane violates reach `R`, independently of how the transition, longitudinal ends and outer caps are filled. The 1.4559 value above uses a different sampled far point. This enclosure concerns the preceding fixed pose; the moving placement has different points.

## Zero yaw, and an exact transverse length equation

Use far pitch `p(t)=0.8t`, zero yaw, shift `−0.406t−0.095 sin(πt)`, and cut fraction .985. These are different far-face positions from the excluded terminal pose. The finite two-face tests on 33 times and 17 longitudinal stations left a translation-window margin .02693. With the two actual time-dependent Cartesian fields installed, 25 accepted physical updates gave the [saved 540 coefficients](../computations/20261212-hu-zero-yaw-physical-time-ramp-fields.json). An independent scan at 13 times and 15 longitudinal stations measured a relative three-Gram maximum .33548936, principal focal ratio 1.17696984, and maximum ordinary-foot ratio 1.18284352 in 77,682,540 ordered pairs. The least area ratio at these sites was .7092711. The focal and ordinary witnesses both occur at half time.

Here is one way to pay the transverse Gram entry through an entire moving ramp. Let $u$ be initial arclength from the near face to the far face, $0\le u\le W$. At fixed longitudinal coordinate $s$ and time, let $C$ interpolate linearly between the two true endpoint positions of a returned field $F$. Set $B=\chi(u)(F-C)$, where $\chi$ has zero first two jets at either end and equals one on the interior plateau. Define
\[
  L(s,\lambda)=\int_0^W |F_u+\lambda B_u|\,du.
\]
This is convex in $\lambda$. Whenever $L(-1)<W<L(b)$, the upper crossing is unique; if the speed and the length derivative $L_\lambda$ are positive there, it depends smoothly on the data. Here the positivity of the speed means at every point of that fiber. The root gives $X=F+\lambda(s)B$ and the change of parameter $v=\theta(s,u)=\int_0^u |X_u|\,du$. Its inverse yields $G_{vv}=1$ identically on each such fiber. The two remaining entries at $(s,v)$ are $G_{sv}=X_s\cdot T-\theta_s$ and $G_{ss}=|X_s-\theta_s T|^2$, with $T=X_u/|X_u|$; the required axial target is evaluated at the registered coordinate $v$. Because the true endpoint tangents have unit speed, the transverse speed derivative vanishes on both physical faces, and the total fiber length is constant, the chart matches the identity through its two-jet on both seams.

For the saved zero-yaw field we used a quintic smoothstep taper over 23 percent of each end of each ramp. On 126 fibers (both ramps, seven times, nine longitudinal stations) the largest $L(-1)/W$ was .833422, the smallest $L_\lambda/W$ at the computed root .477071, and the smallest sampled speed .853603. The maximum closure or longitudinal endpoint derivative residual was $2.11\times10^{-15}$. A centered check of the *physical* first and second longitudinal jets had relative discrepancy below $2.0\times10^{-9}$. These are finite floating-point checks. The fully registered field gave a sampled three-Gram peak .652243, focal ratio 3.64762, and ordinary ratio 2.20659 on 5,438,790 ordered comparisons. Full transverse length closure alone costs too much curvature for this taper on this field. The earlier 25-step physical coefficients remain the source for further repair. [Exact differentiated length and physical Cartesian evaluation](../scripts/r940_close_the_actual_Hu_transverse_arclength_on_both_full_moving_ramps_and_restore_its_material_coordinate.js)


### A positive meridian chart on the attained zero-yaw field

On either ramp use the oriented distance $u$ from its near seam. With $\sigma=\pm1$ selecting the ramp, set $\theta=u+d_t(\sigma s,u)$ and keep $s$ fixed. The displacement is a Bernstein polynomial of degrees 7 and 12 in the two spatial variables. Its time coefficients are $ta+4t(1-t)b$. The first and last three transverse rows vanish identically, so position and both spatial derivative orders match the adjoining unaltered faces. The two free time shapes use 112 scalar coefficients. The initial chart is the identity.

For every time and point, $\theta_u$ is a convex combination of its tensor-product Bernstein coefficients. The three time rows for the displacement coefficients are $0,a/2+2b,a$. Taking all transverse coefficient differences as exact binary rationals and using $W>6/5$ gives $\theta_u\ge0.421252917712$. The chart is an orientation-preserving diffeomorphism of each closed ramp, with the same physical images at every time.

For these coefficients the full relative three-Gram peak on 31,785 independently evaluated stations went from .335489355227 to .327399852921. Evaluation used $F_s-(\theta_s/\theta_u)F_u$, $F_u/\theta_u$ and the **initial** longitudinal weight at $\theta$. The least sampled derivative was .9701980. Focal and ordinary-foot violations of the physical image persist. A centrally differenced check of the three active spectral rows was within $1.5\cdot10^{-11}$. [Literal chart coefficients](../computations/20261212-hu-zero-yaw-positive-meridian-registration.json) · [Physical metric, exact coefficient bound and independent sampling](../scripts/r940_fit_a_strictly_positive_full_Hu_meridian_registration_to_the_changed_zero_yaw_world.js)
