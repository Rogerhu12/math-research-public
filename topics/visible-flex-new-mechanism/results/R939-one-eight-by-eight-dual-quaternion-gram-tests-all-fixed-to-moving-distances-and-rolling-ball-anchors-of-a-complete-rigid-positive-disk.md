# One eight-dimensional Gram matrix for all fixed-to-moving positions and normal balls

**Proved necessary.** Let moving anchors $p_i$ and their oriented unit normals $m_i$ lie on one rigid body. Fixed world points $y_j$ have oriented normals $n_j$. Identify spatial vectors with pure quaternions. For a proper rotation represented by $|q|=1$ and a translation $b$, set $d=bq/2$, $z=(q,d)$. Quaternion multiplication gives
\[
  (qp_i+2d-y_jq)\bar q=Qp_i+b-y_j .
\]
Let $A_{ij}=[R(p_i)-L(y_j),\;2I_4]$, where $R,L$ multiply a quaternion on the right and left, respectively. Then
\[
 |Qp_i+b-y_j|^2=\langle A_{ij}^{\mathsf T}A_{ij},Z\rangle,\qquad
 Z=zz^{\mathsf T}\succeq0,\quad
 \operatorname{tr}Z_{qq}=1,\quad\operatorname{tr}Z_{qd}=0.
\]
The last equality records that $b$ is pure. Conversely these constraints with $\operatorname{rank}Z=1$ recover a proper rigid motion: choose either unit-quaternion lift and take $b=2d\bar q$. A squared-distance interval consequently gives two linear bounds on the same matrix. Testing $p_i\pm r m_i$ against $y_j$, or $p_i$ against $y_j\pm r n_j$, gives both orders and signs of the point versus touching-ball test. Opposite-side centers give the lower bound $4r^2$ with $p_i\pm r m_i$ and $y_j\mp r n_j$. An upper cap compared to a fixed reflection of a lower point is handled by reflecting the fixed point and fixed normal before the test. A different condition involving two simultaneously moving caps is checked separately on each reconstructed actual pose.

Dropping rank one gives a semidefinite necessary condition with only eight rows, independent of the number of anchors. If the origins in the two bodies are shifted by $p_0,y_0$, the dual translation becomes $T=Qp_0+b-y_0$. A single prescribed upper distance $U_{ij}$ implies $|T|\le U_{ij}+|p_i-p_0|+|y_j-y_0|$. Rank one therefore bounds each $d$ component by half the smallest available upper total. These necessary box bounds and the Gram diagonal bounds can be retained in the relaxation.

### The actual new inner polar disk

At $t=1/2$ and $t=1$ the entire portion $x\ge.618609756097561$ of the fixed repaired material metric is proposed as one rigid disk. The test uses upper and lower sampled material distances, the moving tilted normal centers, and the two reflected orientations. The initial upper-distance graph uses a previously certified reach value; the necessary terminal radius is $.2875$. Actual designs are additionally checked at $.29628$. Two independent 42-round solves used rank-one and anchor separations. A candidate is extracted from the spectral directions and translation cross block, then polished on the actual six-dimensional rotation and translation manifold. Both complete physical annuli were reconstructed after pose selection, including their inherited shoulder and positive cap fields.

| Time | Last distance/ball rows | Last PSD cuts | Numerical minimum common slack | Last minimum Gram eigenvalue | Minimum cross-cap ordered clearance in the actual design | Complete actual squared stretches |
|---|---:|---:|---:|---:|---:|---|
| 0.5 | 3712 | 155 | 0.006552 | -0.007667 | 0.672410 | [0.413588, 1.842981] |
| 1 | 2752 | 170 | 0.379814 | -0.412089 | 0.527432 | [0.044720, 6.625567] |

The direct squared-distance identity agrees to $1.78\cdot10^{-15}$ on the two rank-one replays. The terminal candidate takes rotation vector $(-.005408,-.154618,-.002817)$ and translation $(.360832,-.005420,-.114688)$. Comparing the two genuinely moving reflected caps gives minimum sampled chord $.949535$ and positive ordered ball clearance. Different fixed-to-moving pairs violate the terminal upper-distance and opposite-center tests. The complete sampled surface has principal curvatures $[-38.1074,29.5704]$, and its two sampled rolling-ball penetrations reach $.293154$ and $.277984$. The floating optimization and positive slacks are numerical information. A strict exclusion of all poses requires a verified dual witness including the actual geometric data errors.

[Source](../scripts/r939_select_six_degree_rigid_poses_of_the_complete_positive_disk_by_a_joint_dual_quaternion_distance_and_normal_ball_gram_and_restore_the_actual_mixed_bridge.py) and [configuration](../computations/select_real_full_spatial_poses_for_the_inner_positive_disk_from_the_joint_dual_quaternion_distance_and_rolling_ball_relaxation_20261205.json). Run [47584412389](https://github.com/Rogerhu12/math-research-public/actions/runs/47584412389), job 145875993392, exit 0, elapsed 19.264715821 s. Artifact 15959608274, 2777082 bytes, SHA-256 `a75215e6dae056d7680d980c8ddb55774bbefef45939f5607e55cc1eecf89e1c`. Summary 13623 bytes, SHA-256 `8004b23d29dc7618a980e2d8862a03e4e9fecad5f0508b930ae39a56cf1509c2`. The rank relaxation, actual pose, physical two-jet surface, and real two-cap test are archived separately at each time.
