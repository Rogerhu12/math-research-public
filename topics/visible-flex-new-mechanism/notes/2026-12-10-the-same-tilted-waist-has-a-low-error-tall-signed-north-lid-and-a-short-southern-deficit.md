# Both disks at the constant-geodesic-curvature spatial waist

Numerical evidence. [Integrate the spatial waist](../scripts/r940_construct_a_spatial_tilted_single_waist_with_constant_geodesic_curvature_and_one_pole_passing_three_boundary_degrees.py) and [solve the physical cap in Cartesian coordinates](../scripts/r940_lift_the_two_positive_winding_mouth_and_its_reverse_side_to_separate_signed_physical_disks_with_a_common_first_ring.py) with [north parameters](../computations/20261210-both-disks-at-the-actual-nonplanar-quarter-with-three-correct-winding-numbers.json) in run 48643427647 and [south parameters](../computations/20261210-physical-south-lift-of-the-real-tilted-mouth-with-the-north-support-constraint.json) in run 48643448237. Both use the same $K=0$ ring with $C=1.07255140198$ and $C'=+.12334341123$ toward the north. Flip physical height and reverse the transverse tangent and $C'$ for the southern chart. The actual long and short intercepts are 1.455971606 and .571471606. Use 16384 angular values in the seam interpolation. The discrepancies for the three angular starting jets $X_x,X_{xx},X_{xb}$ at the north sites are at most 1.40e−11, 2.93e−8 and 4.77e−6 respectively. These are Fourier seam approximations with no exact tail correction yet. Each optimization has 1851 free variables. The 139929 independent northern sites in the final pass include the immediate seam region and points near the pole.

|side and stage|independent spectral peak|focal ratio at .2948|polar height magnitude|true fitted radial length|sampled disk diameter|
|--|--:|--:|--:|--:|--:|
|north 0|.02378356|1.138032|2.335975|2.962407|2.921361|
|north 1|.02306172|.979527|2.319765|2.949884|2.920585|
|south 0|.75557698|1.396395|.654278|1.592592|2.913311|
|south 1|.75699937|1.273484|.638628|1.599843|2.913456|

The north peak at $(y,x+1)=(.082356,.484375)$ is off the two mirrors. The focal maximum moves to $(.0008976,.763671875)$. The minimum signed dimensionless principal curvature there or elsewhere in the independent test is −.97952689. This is a signed cap. Two point-cloud contact radii on 5986 sites are .31973 and .31115. On the short side one is only .225064. The endpoints alone require diameter at least 2.95839354, above $.8845/.3$. Thus the two separate solves cannot be combined unchanged. All gates, including the full common metric, must be paid on one physical object. A positive degree of the first-jet trace on the input does not imply a positive lid.

The last members tilted-physical-chart-1.npz have SHA256 e16a0261f606c52295364a8cb142239389cad7d7cc8afb9431aaef87de54e90d (north, artifact 16454366744) and c0856d4f6dfc415d8d7c8b187b649dcdc5151aab632d85cd9f82cb554583c80b (south, artifact 16456340565).
