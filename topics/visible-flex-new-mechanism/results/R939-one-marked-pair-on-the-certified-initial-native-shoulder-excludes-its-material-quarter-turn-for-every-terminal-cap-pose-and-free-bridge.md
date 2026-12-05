# A pair on the retained shoulder excludes its material quarter turn for every terminal cap pose

**已证明并已计算。** Fix the [closed initial spindle with exactly common width jets](R939-the-initial-wide-spindle-with-exactly-common-radial-jets-is-a-closed-embedded-sphere-of-diameter-below-2.967861-and-reach-at-least-point-2979.md). Put $u_j=2\pi j/48$ on its retained native material ring 23. There is a path on the actual initial surface from mark 15 to mark 33 of length at most $1236289587/536870912$. Suppose a later realization sends these two marks to the retained physical native ring at $u_{15}+\pi/2$ and $u_{33}+\pi/2$, up to a common Euclidean isometry. Their spatial distance is at least $2.330602359222331$. If the metrics of both realizations are within relative error $\epsilon$ of a single metric $g$, then
$$
 \epsilon>.01201395338.
$$
The statement allows every terminal cap, cap pose and free bridge. It uses just the two prescribed later shoulder marks, so the later reach does not enter this obstruction.

## The two endpoints and the initial path

At the initial state the marked positions are the native biquintic at row 23 and angular nodes 300 and 660 of its 960-node full period. At the terminal state the same material points occupy nodes 540 and 900. These four positions are the original saved Cartesian nodal positions. The construction evaluates the cap, native shoulder, and all intermediate vertices on the analytic receiver and the rational shared-jet widths of the stated initial surface. The two hemispheres meet along the original straight waist. It uses the 24 equal intervals of the free center height for path vertices, with 48 bearings per row. The native inverse succeeded at each of its 3,600 requested points. The largest coordinate-box width among 3,168 vertices was below $.000006335$. The graph contains 170,096 eligible undirected edges. Its marked upper-cost table contains 36,864 entries.

For an edge with enclosed true chord length $d<2r$, choose $r=19/64<.2979$, the proved reach of the initial surface. The chord comparison gives an actual surface path of length at most $2r\arcsin(d/(2r))$. For $x=d/(2r)$ the verifier bounds $\arcsin(x)/x$ by its first ten Taylor terms plus $c_{10}x^{20}/(1-x^2)$, where $c_j=\binom{2j}{j}/(4^j(2j+1))$. It rounds each resulting length up to a multiple of $2^{-30}$. The table verifies the predecessor edge and integer cost at every visited vertex. A separate replay recovered the following particular chain and verified each of its sixteen charges with rational arithmetic. It uses an integer square-root ceiling for each complete Euclidean chord box.

| From vertex | To vertex | Upper length numerator over $2^{30}$ |
| ---: | ---: | ---: |
| 111 | 209 | 233447900 |
| 209 | 306 | 161550704 |
| 306 | 403 | 117100982 |
| 403 | 500 | 133778765 |
| 500 | 549 | 159031138 |
| 549 | 550 | 108932746 |
| 550 | 551 | 135547329 |
| 551 | 552 | 186900023 |
| 552 | 553 | 186900023 |
| 553 | 554 | 135547329 |
| 554 | 555 | 108932746 |
| 555 | 508 | 159031138 |
| 508 | 413 | 133778765 |
| 413 | 318 | 117100982 |
| 318 | 223 | 161550704 |
| 223 | 129 | 233447900 |
| **Total** | | **2472579174** |

Thus $U=2472579174/2^{30}<2.302768802270294$. With $d_1$ the terminal mark distance and $I_0,I_1$ the two actual induced metrics,
$$
 d_1\le \operatorname{Len}_{I_1}(\gamma)
 \le\sqrt{\frac{1+\epsilon}{1-\epsilon}}\,\operatorname{Len}_{I_0}(\gamma)
 \le\sqrt{\frac{1+\epsilon}{1-\epsilon}}\,U .
$$
Here $\gamma$ is the material path of the initial witness. This proves $\epsilon\ge(d_1^2-U^2)/(d_1^2+U^2)>.01201395338$. For common metric fixed equal to $I_0$, the necessary lower bound strengthens to $(d_1/U)^2-1$. The ten shifts $j\cdot2\pi/48$ with $j\in\{10,11,12,13,14,34,35,36,37,38\}$ all have an analogous mark-pair obstruction. The respective positive lower bounds for $j=10,11,12,13,14$ exceed $.00442373,.00863807,.01201395,.00863807,.00442373$. The opposite shifts give the same rounded lower bounds. Consequently a continuous uniform material phase on this same physical native ring, starting at zero and meeting the one-part-per-million requirement, has its real lift strictly between $-5\pi/12$ and $5\pi/12$. This last statement assumes the uniform phase model throughout the motion.

## Separate test between a shoulder mark and a cap mark

The initial path from shoulder mark 36 to cap mark 26 visits vertices 132, 227, 418, 705, 944, 1135, 1278, 1325, 1370. The successive upper numerators over $2^{30}$ are 151118087, 141850755, 175324422, 151298766, 179991364, 247346863, 333729229, 327425009. Their sum gives $U'=1708084495/2^{30}<1.590777649544180$. At the round terminal disk with $S=1.10$, cut $.83$, the native and disk phases both advance by $\pi/2$. The disk convention uses the material angle $u-\pi/2+\pi t/2$, followed by the original spatial quarter rotation and the terminal physical yaw $-.25$. For this placement the horizontal distance of the pair is at least $1.594656117659070$. Hence every vertical cap placement forces $\epsilon>.00243512353$ independently of the later reach.

For the version with endpoint tangent planes, let $w$ be a unit projection direction and $a_i=\arcsin|N_i\cdot w|$ at each endpoint. When the later curvature is bounded by $1/r$, the projection loss at an endpoint over a half length $U/2$ is at least $r(b_i-\sin b_i)$, $b_i=\min(a_i,U/(2r))$. The full allowed projection is an increasing function of $U$, since each half contributes at most one half to the derivative of the subtracted loss. The computation uses $r=147/512<1.44/5$, justified by the two initial poles at heights $\pm1.44$ and the required reach $D_0/10$. For the later path length it takes the upper bound $1.000002\,U'$, which exceeds the required factor for $\epsilon=10^{-6}$. The selected directions for the same pair give $H\ge.73714630$ and $H\le-.12000332$. The first two distance tests give the same incompatibility without requiring this tangent calculation.

Workflow 47539884277, job 145735535068, used 13.172 scientific seconds. Archive 15940583936 has 163,508 bytes and SHA-256 `1eeddb33625667340c3d0f17e53c7d9d2bf7d8325099ca07a3676d176d22b169`. The true vertex boxes have SHA-256 `436f719e3e30cb5a1237a43d86949c6b2e862605b115e60869c88ddf46e68580`; the integer marked path table has SHA-256 `d43a19ebed8317403417983b90a4ec37cdf464e2b965ae4d3e857e32e0bef926`. [True vertices](../scripts/r939_enclose_actual_path_vertices_on_the_certified_common_jet_initial_spindle_and_its_two_marked_hard_rims.py) · [Path and endpoint-plane verifier](../scripts/r939_bound_marked_hard_rim_distances_on_the_certified_shared_jet_initial_sphere_and_test_later_cap_heights_using_both_endpoint_tangent_planes.py)

Workflow 47540455900, job 145737323542, checked the full 48 sampled changes of the lower material marking against that table. Archive 15941266851 has 4,117 bytes and SHA-256 `91216b700080f530d8a6e142522bb07087f4f5429dc74c21e95f103d3529dde5`. Earlier trigger 47540364482 stopped at workflow parsing and ran no science. Workflow 47540756714, job 145738253938, extracted the two specified paths and checked all 24 edge bounds as exact rational inequalities. Archive 15941346831 has 1,312 bytes and SHA-256 `f7df828910fc31368e81b2c2a62d9eafcb5cbc416dff233fa725976d110e6892`. [Rigid pose and lower phase test](../scripts/r939_test_every_sampled_waist_phase_and_arbitrary_rigid_terminal_round_cap_poses_against_the_verified_initial_hard_rim_paths.py) · [Exact edge replay](../scripts/r939_extract_the_two_exact_integer_path_witnesses_between_fixed_material_points_of_the_certified_initial_spindle.py)
