# Two hard labels on the positive-exit disk rule out its quarter-phase motion on any thick closed surface

Consider the complete $C=.25,d=.13,P_{\\rm end}=2.23$ positive-exit polar disk and the proposed material motion $F_t(s,u)=R_{-t}F(s,u+t)$ through $t=\\pi/4$. No choice of receiving cap, connecting surface or rigid placement of the moving upper disk leads to a closed $C^2$ sphere with reach at least $D_0/10$ and common metric to one part per million. Both labels used in the obstruction belong to the **upper rim**. A simultaneous rigid displacement in any frame preserves all the chord lengths below.

## Two enclosed positions and a diameter bootstrap

The half-turn symmetry sends $(X_h,z,N_h,N_z)$ at $u$ to $(-X_h,z,-N_h,N_z)$ at $u+\\pi$. This follows from the two-harmonic curvature data, the radial transport and the rotated initial frames. Use the enclosed true boundary station $P=35680/16000$. At $u=\\pi/4$, the certified center of $X$, multiplied by $10^8$, is $(114411290,85210165,17492190)$ with Euclidean error at most $164911$ in those units. The enclosed normal has center $(31955582,-92705533,-19609309)$ and error at most $97629$. At $u=\\pi/2$ the position center is $(0,30779110,112074970)$ with error at most $182235$.

Take $X_d,N_d$ at the diagonal and $X_a$ at the axis. These three strict inequalities are integer norm comparisons against the enclosed quantities,

$$
|(X_d)_h|>1.40,\\qquad |(X_d\\pm .28N_d)_h|>1.33,\\qquad |(X_a)_h|<.32 .
$$

The initial diameter exceeds $2.80$ by the diagonal antipodes, so reach would exceed $.28$. The corresponding two inward balls are contained in the bounded domain. Their centers span a horizontal chord exceeding $2(1.33)$, by either sign of the actual outward normal on the given disk. Adding the two radii gives $D_0>3.22$. The common comparison radius $r=.32$ therefore applies to every completion, even when the receiver is changed or removed.

## The same two material labels at the terminal time

Use $u=\\pi/2,3\\pi/2$. Their initial chord is less than $.64=2r$. The reach–metric-distortion inequality gives initial intrinsic separation less than $\\pi r$. Their terminal chord is the length between the diagonal antipodes $u=3\\pi/4,7\\pi/4$. The reflection symmetries of the original disk make this the same as the diagonal $\\pi/4$ chord, which exceeds $2.80$. More explicitly, reflection across the $y,z$ coordinate plane interchanges $\\pi/4$ and $3\\pi/4$, preserves height and horizontal norm, and follows from $\\cos(2(\\pi-u))=\\cos(2u)$ with the reflected moving polar frame.

Even with relative metric error $10^{-6}$ in both frames, the terminal distance is at most $1.000002$ times the initial intrinsic distance. Hence it is less than $1.000002\\pi(.32)<1.006$, contradicting the terminal chord. This argument also rules out any time sufficiently near $\\pi/4$ by continuity. The obstruction concerns these precise donor data and material motion.

The [integer checker](../scripts/r940_certify_two_anisotropic_hard_rim_chords_that_rule_out_every_completion_of_the_positive_exit_polar_disk.py) used no new ODE integration. Source commit `0eccef230b6686d1df2c940583cc939d3c32b67b`, blob `5d7fefe7959e68c99f5a2350bc84ab75ceb33820`. Its only scientific input was the validated [world-coordinate enclosure](../scripts/r940_transport_the_large_mixed_type_disk_into_directed_world_coordinate_balls.py) from run `47746445254`, original artifact `16028133488`, 206,604 bytes, SHA-256 `e4fcd019020a7d0169822c74bf8c80695e320371d6ffa92ed4721c569a1f7919`. The two-point check ran as `47747526091`, job `146392635613`, artifact `16028442898`, 612 bytes, SHA-256 `171354e11a45424d923beac6adfc95193c2b249cac136f3420832e0e0af74f58`.

## Independent lower-receiver diagnostics before the upper-only obstruction

For a pair $P,Q$ with normals $N_P,N_Q$ there is a sufficient test for surviving the earlier two-end pursuit test using free curves with space curvature bounded by $1/r$. For a unit $e$, even the least favorable initial tangent in the plane normal to $N_P$ can be rotated to $+e$ at curvature $1/r$ with maximal backward displacement at most $r(1-|e\\cdot N_P|)$. The other endpoint can rotate toward $-e$. Their projection therefore stays separated by more than $2r$ whenever

$$
\\max_{\\sigma,\\eta=\\pm1}|P-Q+r(\\sigma N_P+\\eta N_Q)|>4r.
$$

This statement supplies a comparison pair of free curvature-bounded trajectories for each prescribed pair of tangents. It does not realize them simultaneously as geodesics of a common surface. For fixed upper $P,N_P$ and the whole lower disk, the square of the left-hand side is the maximum of two quadratic powers after taking the maximum lower normal sign. Minimizing this convex maximum over $|Q_h|\\le a$ reduces to convex weights on the two quadratics and projecting their weighted horizontal center onto the closed disk.

For $a=.35,H=-2,r=.43$, the minimum clearance over all 66,048 sampled upper stations and the **entire** lower disk was $+.06634376$. The largest numerical primal–dual gap was $5.33\\cdot10^{-15}$. The figure is a sampled upper field with a continuum lower disk. Run `47745892454`, job `146387486993`, artifact `16027647421`, 983,616 bytes, SHA-256 `ebbf609347a6e16b66b50dbcb5092e2574178b1e72b799afbbd14c9d61f0b221`, contains the full arrays of [two-end minimax bounds](../scripts/r940_test_two_ended_curvature_pursuit_for_every_lower_disk_point_against_the_actual_positive_exit_upper_disk.py). The upper-only proof above explains how these lower-receiver diagnostics can pass while the full completion fails.

Three offset-core candidates in run `47746620205` used actual offset radius $.434$, two ruled faces and all three signed edge-normal fans. On independent angular/radial meshes their inside-ball diameters were $4.08695$, $4.09611$ and $4.15610$. They suffered orientation reversals, opposite-ball penetrations and thousands of disjoint-vertex triangle intersections. Their weak boundary paths measured $1.23992$, $1.25473$ and $1.25052$, while the corresponding terminal chord to the lower disk was $2.42897$. The [three-dimensional core source](../scripts/r940_build_an_actual_forward_shoulder_ledge_and_conical_receiving_core_for_the_positive_exit_polar_disk.py) preserves the three complete five-piece data sets in artifacts `16028735640,16028176720,16028710193`.

Six further [signed unit-speed collars](../scripts/r940_continue_the_positive_exit_rim_by_signed_unit_speed_darboux_meridians_and_price_every_actual_prefix_against_the_receiving_disk.py) matched the upper six jets on the independent 128-azimuth mesh to $1.18\\cdot10^{-11}$. All six held the sampled collar curvature below $2.166$ and passed the measured dynamic distance-to-lower-disk necessary bound over the whole $1.20$ length. The actual inside-ball diameter already exceeded $4.45$ and opposite-ball penetration exceeded $.086$ by length $.20$ for each candidate. All frame and true reconstructed-normal fields remain in run `47747126211`. These free geometry trials were stopped once the independent two-label obstruction became available.
