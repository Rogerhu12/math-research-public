# The original cap-to-waist distance forces a full rolling-ball diameter of clearance at every pose

**已证明。** Use the [closed spindle with shared endpoint jets](R939-the-initial-wide-spindle-with-exactly-common-radial-jets-is-a-closed-embedded-sphere-of-diameter-below-2.967861-and-reach-at-least-point-2979.md) as the initial marked sphere. Its [certified diameter](R939-the-exact-diameter-of-the-certified-initial-spindle-is-realized-by-an-antipodal-pair-on-the-retained-circular-receiver-meridian.md) is greater than $2.9627$, so $r=0.29627$ is strictly below the reach required at every time. Let $A$ be the union of the two retained spherical material disks of angular radius $.83$ (the same bound holds up to $.832$ in the adjoining donor). Let $B$ be the entire material cylinder $|z|\le .01$ at the initial waist.

If both the initial and the new material metrics differ relatively by at most one part per million from any one common positive metric, and the new sphere has the required reach, then
\[
 \operatorname{dist}_{\mathbb R^3}\big(F_t(A),F_t(B)\big)\ \ge\ 2r=0.59254 .
\]
This is a clearance condition on the two whole sets. It applies to every time, arbitrary rigid placements of the two caps and any material parametrizations retaining those hard sets.

Indeed the initial northern donor has
\[
 z=H-Sh(1-\cos\eta\cos(v/h)),\qquad
 S=1.10,\ h=.69,\ H=1.44.
\]
Here $\eta,v$ are latitude and longitude of a point at spherical distance at most $\alpha=.832$ from $(0,0)$. In the metric $d\eta^2+\cos^2\eta\,dv^2$, sending $(\eta,v)$ to $(\eta,v/h)$ has operator norm at most $1/h$. Apply this to the minimizing radial great-circle path in the open hemisphere; its longitude lifts continuously from zero and its transformed length is at most $\alpha/h<\pi$. Consequently $\cos\eta\cos(v/h)\ge\cos(\alpha/h)$. Reflecting gives the southern estimate. Every initial material path from either disk to the waist therefore has length at least
\[
 d_* = H-Sh(1-\cos(\alpha/h))-.01
   > \sqrt{(1+10^{-6})/(1-10^{-6})}\,\pi r .
\]
The numerical implementation uses the stored binary64 values for the original donor and waist heights.

Suppose a pair of their new image points has Euclidean distance $d<2r$. The short-chord reach inequality used in the [two-sided material distance shell](R939-the-contracted-spindle-cannot-advance-even-its-first-marked-waist-circle-by-three-sixteenths-with-two-completely-free-terminal-shoulders.md) gives new intrinsic distance at most $2r\arcsin(d/(2r))<\pi r$. Comparing the lengths of its material pullback in the two metrics gives initial intrinsic distance less than $\sqrt{(1+\varepsilon)/(1-\varepsilon)}\pi r$. This contradicts the initial height separation. More quantitatively, a verified upper bound $d\le d_1<2r$ implies the necessary lower bound
\[
 \varepsilon \ge
 \frac{d_*^2-[2r\arcsin(d_1/(2r))]^2}
 {d_*^2+[2r\arcsin(d_1/(2r))]^2}.
\]
Only the lower bound $r<D_0/10$ was used. No reach or near-isometry assertion for a particular terminal candidate is assumed except as the hypothesis to be tested.

## A vertical pose window for an arbitrary strictly convex terminal waist

Let the terminal cylinder have horizontal convex cross section $K$ with support $h$ and heights $[-b,b]$. For a point $c$ in the horizontal plane define
\[
 m(c)=\min_{\phi}\big(h(\phi)-c\cdot n(\phi)\big).
\]
For $c\in K$, this is the largest radius of a disk centered at $c$ contained in $K$, and hence the distance to its boundary. For $c\notin K$, let $w$ be its nearest point in $K$. The supporting normal $(c-w)/|c-w|$ realizes $-m(c)=|c-w|$; every other normal gives at most that support violation. Therefore $|m(c)|$ is the actual Euclidean distance to the boundary in the plane, with either sign of $m$. For any point on an upper cap placed at $(c,P_z+z_{\rm rel})$ above $b$, the squared distance to the full cylinder is exactly $m(c)^2+(P_z+z_{\rm rel}-b)^2$. Every material point with $|m(c)|<2r$ imposes the lower height bound
\[
 P_z\ge b-z_{\rm rel}+\sqrt{4r^2-m(c)^2}.
\]
In the other direction, any previous upper bound $U$ on the length of a true initial material path from $(x_j,b_j)$ on a rim or waist to the cap mark supplies
\[
 P_z \le b_j-z_{\rm rel}+\sqrt{k^2U^2-|x_j-c|^2},
 \qquad k=\sqrt{(1+\varepsilon)/(1-\varepsilon)}.
\]
A negative radicand excludes that placement. These two inequalities optimize the same height; the first is a constraint from the whole unlabelled waist, the second retains the original material endpoints. Their intersection only checks the constraints included in it.


## Directed endpoint witnesses

Run 47559525847, job 145797317635, recovered the three certified waist fields and all six previously fitted positions. The interval lower bound on $d_*$ is $.9419239652779903$ and the upper bound on $k\pi r$ is $.9307605862391690$. Each displayed pair uses the retained true rim $\alpha=.83$, the integer cap longitude $2\pi j/192$ and the indicated member of the stored 192-point material waist. The waist enclosure and the original screw primitives are evaluated at that same pair. The numbers below round the chord upwards and the metric error downwards.

| Waist, phase | Fit | Waist mark | Cap longitude index | Terminal chord upper | Necessary $\varepsilon$ lower |
|---|---:|---:|---:|---:|---:|
| 0, 0 | 0 | 177 | 160 | 0.4322632 | 0.5816044 |
| 0, 0 | 1 | 95 | 110 | 0.3067082 | 0.7902877 |
| 3, 1/4 | 0 | 9 | 188 | 0.1606204 | 0.9420872 |
| 3, 1/4 | 1 | 113 | 127 | 0.5042536 | 0.4184168 |
| 1, 11/60 | 0 | 176 | 159 | 0.3594604 | 0.7121219 |
| 1, 11/60 | 1 | 170 | 152 | 0.5253789 | 0.3603359 |

For the [all-time embedded example with both changing screw caps](R939-two-moving-spherical-screw-disks-and-the-changing-equal-perimeter-waist-fit-one-ambient-isotopy-of-the-certified-spindle.md), the first row forces this obstruction even though its entire three-piece hard locus passes the two ordered rolling-ball tests at every time and a complete embedded extension has both endpoint displacement bounds. Every free bridge retaining those same hard data and the required reach has the same obstruction. The argument allows different hard data to be tested independently.

The verification took 0.05201 seconds. Artifact 15949725929 contains 964 bytes, SHA-256 `58d3e4fd069cd459c96124450aa8a12b4f8e59d0bda11c1ce6afa92b01a1ce2f`. Its 2,931-byte unmodified summary has SHA-256 `9227b6b03bf84fe631fe59249c22da72b2a5b74bd80b1da85a97883c9fda9cd4`.

[Enclosure source](../scripts/r939_test_the_required_reverse_separation_of_the_entire_changed_waist_and_both_material_screw_disks_of_the_certified_initial_sphere.py) · [Recorded inputs](../computations/check_the_reverse_intrinsic_separation_of_two_moving_true_pitched_disks_and_the_whole_new_waist_20261205.json)


## Eight genuinely changed poses and a full-time certificate at the higher upper cap

Run 47559758354, job 145798080477, changed the physical pole position and its three rotations, the screw pitch and spindle anisotropy, and the intrinsic orientation of the disk. It used each of four terminal equal-perimeter waists whose own certified marked displacement exceeds $.3D_0$. The fitted inequalities combined the old marked path upper bounds, both opposing rim path bounds and a minimum distance to the actual terminal cylinder inflated by $.008$ beyond the necessary lower bound. Eight new fits passed both finite layouts. Their minimum squared margins in order were $.00012087655,.00012005989,.00011633966,.00010565667,.00011597028,.00012090829,.00012010651,.00009971097$. These finite margins pertain to the chosen marks and physical samples. The 11.87513-second search is archived as artifact 15948907802, 10,534 bytes, SHA-256 `c3de96c25272bc50eae451e4dc77eeed1f33b668b15c3d63cb96794097f9039e`.

For the **second new fit of waist 0**, the full terminal pose is $h_1=0.7207907613637304$, $p_1=0.1495716934209226$, $P_1=(0.07990097466620026,0.013873653791327382,1.1317451394350646)$. Use the exact binary64 controls in the [time configuration](../computations/enclose_the_reverse_cap_waist_clearance_and_complete_curvature_of_the_bidirectionally_fitted_screw_disks_20261205.json) for $O_t,Q_t$ and the same straight time interpolation of those poses, starting with the original retained disk. Run 47560114684, job 145799197100, took 0.594340 seconds. It enclosed the **entire time interval and every point of both retained disks**, with 6,488 tested boxes, 6,477 accepted leaves, 22 interval-valued time tables, covered mass exactly one and zero unresolved leaves. On the whole upper disk $z>.60329339684>.01+2(.29628)$ and $|\kappa_i|\le1.70$ with positive discriminant slack $.00951499$. The signed-center height is above $.36438833$. Thus this new hardware satisfies the reverse distance clearance between the two whole material sets for all time. It also has all ordered hard-to-hard tangent-ball inequalities of radius $.29628$, using the cap self-rolling estimate and the true waist cylinder as in the preceding complete construction. The full terminal upper and lower disks lie in radius $1.268772806$ and the full waist in radius $1.344459214$. Artifact 15949472586 contains 146,311 bytes, SHA-256 `96e09bcf8035f5906a93d4e73eedd5d09ef2d4f4d74081b600e168c24e6170c6`.

These same new disks and the genuine moving waist extend to a closed embedded family with $\delta_{\rm mat}>.89020066595$ and $\delta_E>.061399093$ at its endpoint. To see this with the [actual full-space velocity](../scripts/r939_extend_the_equal_perimeter_waist_to_the_two_moving_screw_disks_by_an_ambient_flow_in_their_actual_material_tubes.py), use the cap tube chart through polar angle $1.04$ and signed cylindrical radius $|d|<.26$. For these specific controls $Q_t e_z$ has polar angle less than $.00013$, hence $|\eta|,|v|<1.041$, $\cos\eta>.50$, $|\ell|<.137$, $.689<h<.721$, and $r(\eta)>.36$. Its single-valued azimuth satisfies $|\theta|<2.5$. The extended tube remains above height $.60329-S(1.04-.832)-.26>.11$. Write $V_{\rm rig}(x)=\dot P_t+\dot O_t O_t^T(x-P_t)$. The Eulerian field is
\[
 c(x)V_{\rm rig}(x)+\chi(\omega,d)
       \{\partial_t F_t(\omega,d)-V_{\rm rig}(x)\},\qquad x=F_t(\omega,d)
\]
on the moving tube; only its first term is used outside. Here $c(x)$ is the product of the quintic step from $.018$ to $.59$ in world height and a cutoff equal to one for $|x|\le3$ and zero for $|x|\ge4$. The cap cutoff equals one at material angle $\le.832$, $|d|\le.010$, and vanishes outside the stated tube. The two parts give exactly $\partial_t F_t$ on the retained moving hard neighborhood, which remains above $.59329$ after the permitted $.010$ tube change. Both vanish near the equatorial cylinder. The resulting smooth-in-space $C^2$ velocity, together with its reflected lower field, has a global flow. Applying this after the true changing-waist map gives one continuous motion of the entire sphere. The same $A=1.36$, $B_1=1.42$ terminal radial compression fixes both hard open neighborhoods: the cap derivative estimate in the preceding example still holds with $|\dot h|<.032$, $|\dot\ell|<.137$, and the two terminal hard radii have strict room. The complete free annuli still require their actual common-metric and whole-surface rolling checks. The six strict exclusions above apply only to the six earlier positions.

[Joint pose source](../scripts/r939_fit_both_directions_of_the_intrinsic_hard_distance_comparison_on_the_changing_waists_by_moving_the_entire_spherical_screw_caps.py) · [Full moving-bridge evaluator](../scripts/r939_measure_the_closed_sphere_after_transporting_both_true_pitched_caps_and_their_full_collars_over_the_changed_waist.py)


## The complete free transition on that same fit

Run 47560265186, job 145799669755, recovered the original complete six-jet fields and the four previously saved changing-waist fields. It integrated the Eulerian flow and its two spatial variational equations. The material-tube inverse error was below $4.1\,10^{-16}$, the forward time-velocity difference below $8.0\,10^{-10}$, and the first and second spatial differences of the Eulerian field below $7.6\,10^{-11}$ and $1.40\,10^{-6}$. The calculations used the original material metric of the certified initial surface.

| Layout | Time | Relative squared principal stretches | Signed principal-curvature range | Inward, outward sampled ball penetration |
|---|---:|---|---|---|
| Work, 2,400 points | $1/2$ | $[.24402,2.13776]$ | $[-7.50044,22.99873]$ | $.18620,\ .03692$ |
| Independent, 8,064 points | $1/2$ | $[.22232,2.14788]$ | $[-7.70956,24.00217]$ | $.20045,\ .04606$ |
| Work, 2,400 points | $1$ | $[.07833,3.52601]$ | $[-14.59244,268.06443]$ | $.27967,\ .21380$ |
| Independent, 8,064 points | $1$ | $[.06361,3.53644]$ | $[-15.72253,309.00515]$ | $.29203,\ .21632$ |

The same terminal grid point attained the peak bend before and after the exterior radial compression on each respective layout. The independent terminal cap and waist relative Gram errors were at most $4.19\,10^{-12}$ and $1.64\,10^{-13}$. The two free connecting regions account for the geometric failure of this complete extension. The inequalities proved on the whole three-piece hard union continue to hold, including the reverse clearance. In 24.69633 seconds the calculation saved all four true spatial six-jet arrays in artifact 15950110156 (2,823,731 bytes, SHA-256 `c06c5a6394468c989b8d9f40bf73651cc2fb77b7f1304f6984e47e2086e60613`). Its 6,124-byte summary has SHA-256 `6dad3c77fd70162f1d1aa0f44fdab6e55b0e817b23e6a6569dd302e0a567b250`.
