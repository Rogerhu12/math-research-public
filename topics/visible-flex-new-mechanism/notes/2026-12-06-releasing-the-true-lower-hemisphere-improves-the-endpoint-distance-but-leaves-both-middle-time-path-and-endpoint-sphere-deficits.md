# The moving lower hemisphere and the full initial material path table

The larger intrinsic distance deficit in the single-component initial hemisphere skin suggests releasing the lower sphere as a whole. The initial reference here is precisely mode 0 of [the finite half-scale skin](../results/R940-prescribed-interior-and-exterior-ball-centers-give-an-explicit-skin-with-exact-hard-contact-and-a-variance-price-for-every-free-normal.md), with 9424 vertices, genus zero in this mesh, and normal-radius minimum about .78557. The lower sphere has radius 1.22 and the upper positive-exit disk has scale 2.72 and height 6.42. At time $t$ the lower material position is $O+t b+1.22\exp(t[\omega]_\times)v$. Its bare positions and both normal offsets move together. Four independent Sobol starts were followed by a five-candidate then active-row Powell optimization of $(b,\omega)$. All nine held frames interpolate the attained final pose along the stated spatial motion.

The finite path table is the original closed triangle-edge distance plus both small nearest-vertex distances, for actual hard points. The correction factor on these two distances is 1.1. This is a diagnostic on the sampled geometry. Its entries have no asserted rigorous upper-bound relation to the intrinsic metric of a smooth exact interpolant. Future upper-to-lower chords pay against the same original material indices. Bare future distances between the entire sampled upper disk and the continuous lower hemisphere must also exceed $2r$ at $r=.98$, since every original upper/lower material distance exceeds $\pi r$. The other six sphere orders and nearest directions use the actual rotated hemisphere. Full-orthogonal marked lower bounds use nine true material marks, centered weighted cross-covariance, and a single optimized probability vector.

| Pose search | End chord minus path | Worst of 9 times | Worst bare/sphere margin | End marked lower bound | End forced diameter lower |
|---|---:|---:|---:|---:|---:|
| 0 | 0.60558 | 1.08938 | -0.60561 | 3.56839 | 7.71106 |
| 1 | 0.61426 | 1.20848 | -0.57898 | 3.56717 | 7.56374 |
| 2 | 0.64398 | 1.13244 | -0.69701 | 3.57982 | 7.81081 |
| 3 | 0.61927 | 1.17103 | -0.61934 | 3.56370 | 7.94446 |

The original fixed lower sphere gave an endpoint price +3.41931 on the coarser fit. All four released poses leave positive path deficits and negative geometric margins. The best endpoint improvement calls for moving the original pole approximately three units upward. The marked lower bound remains substantial after this motion. The four searches do not exclude an arbitrary six-dimensional trajectory or an independently changed initial form.

Source `scripts/r940_move_the_true_lower_hemisphere_with_its_polar_material_mark_against_the_registered_upper_disk_and_the_whole_initial_skin_distance_matrix.py`, `3ff62aaca434a0ac740a310eace6e11024dfe02f/a688fa27986cd4a59b95b7dc2f736d8fd4fc7fd7`. Trigger `e4abaa4903ae4ef0996f49479bcecbc98f454537`, run `47670105564`. Each artifact contains the complete held material path matrix, upper and lower original material fields, nine poses, marked weights and selected active rows.

| Artifact | Bytes | SHA256 |
|---|---:|---|
| 15996217228 | 1967537 | 0f5f3795f2f797d1375e2dcd891e24d45c9616c02f9ffe0a86228c1fc731caeb |
| 15996112515 | 1967625 | c35c10c2cd628730151b57333475a4ce78e68ed895e846e0a24e85f1a314716e |
| 15996052065 | 1967511 | dd60b3c2f746f290a0bdb15516e4807520ddbfa6525e8b20bf4960f2600b2b62 |
| 15995609594 | 1967591 | 70fa211bf5a89394420ddad36fc6e3d82d283b17d20f0848e6155ceb9450f2fb |