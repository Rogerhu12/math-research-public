# Releasing the other wide sections reduces the inner-ball penetration and exposes a narrow curvature peak

Official run 47370513086 and job 145171818993 completed at 8303325dd7a344915c6be39f4f9711705a4e1df0. The receiving disk has $H=1.45$, $S=1.14$, cut $.52$, and $h=.998$ in its original orientation. This starts from the third complete nonconvex graph in run 47368410984. The fixed shoulder and polar strips extend over .0018 on each material end. A clamped quintic radial spline with 8 free rows and 5 even azimuth modes changes the radius in physical height. Two scalar amplitudes restore both marked mirror arclengths to the same adjustable length. A further independent scalar releases the nonmirror part of the former all-azimuth amplitude. The derivatives used for curvature, both moving ends of a normal-ball pair, and a registered finite path are all derivatives of this one spatial map.

There were eight new finite LPs, 32 new line-search trials and eight accepted spatial steps. The four family bounds concern principal curvature, signed normal-ball penetration, finite registered paths and radius about the origin. The combined physical position, first derivative and covariant second derivative were scaled on each work grid, component by component in its induced orthonormal frame. The seed's six-component return mismatch was 0.000e+0, and using the new mirror quadrature at zero controls changed the sampled six-component field by at most 1.230e-9. All 36 old physical proposals and the three old complete measurements were retained from their archive.

| Step | Actual fraction | Trust scale | Monitor scaled curvature | Monitor inner penetration | Monitor worst path ratio |
| --- | ---: | ---: | ---: | ---: | ---: |
| 1 | 1 | 0.208333 | 1.4633332 | 0.02915041 | 0.99184727 |
| 2 | 0.67 | 0.117191 | 1.3990125 | 0.02369309 | 0.99114361 |
| 3 | 0.67 | 0.169223 | 1.3330668 | 0.01773218 | 0.99671153 |
| 4 | 1 | 0.251433 | 1.1949551 | 0.01264650 | 0.99926935 |
| 5 | 0.15 | 0.192106 | 1.1826777 | 0.00900974 | 0.99958882 |
| 6 | 0.35 | 0.358009 | 1.1498310 | 0.00735107 | 1.00008900 |
| 7 | 0.35 | 0.595193 | 1.0987359 | 0.00163137 | 0.99897182 |
| 8 | 0.35 | 0.285861 | 1.0722277 | 0.00114554 | 0.99854650 |

The two physical meridians measured 1.379128469959458 and 1.3791284699594588. The off-mirror physical section lengths span 1.32905663 to 1.40190099 on the finer independent grid. Keeping only the two mirror equalities brought the inner normal-ball penetration at radius .30049 from .04603390 on the seed to .00118514. At radius .29 the new penetration is .00077561. The maximum outer penetration was within $2.3\times10^{-16}$ on both finite clouds. The finer origin radius was 1.48803605. The 84-offset registered check found an upper chain length 1.45462759 for shift 74/84 against a necessary 1.46796653 at the requested reach, which gives a relative tolerance floor .00912796 for this finite witness, subject to its registered endpoints and the floating-point evaluation.

| Independent chart | Peak absolute principal curvature | Peak coordinates | Minimum area density | Material latitude Gram diagnostic | Material phase diagnostic |
| --- | ---: | --- | ---: | ---: | ---: |
| Physical 1 | 3.573748054 | 0.605633803, 2.912193558 | 0.826740 | — | — |
| Physical 2 | 5.469764515 | 0.061224490, 4.716870370 | 0.824277 | — | — |
| Material 1 | 3.565830083 | 0.175086957, 2.921954350 | 0.744823 | 1.01189750 | 2.60087381 |
| Material 2 | 3.573494625 | 0.529305882, 6.012124766 | 0.685624 | 1.13056530 | 2.72838879 |

The finer physical chart sees a narrow lower-rim peak at fraction .06122449 and physical azimuth 4.71687037. This is the largest of the four complete readings. The two material charts have minimum positive sampled Jacobians 0.5902899 and 0.5600549. Their largest discrepancy across all twelve original hard join checks is 1.5188e-13. These are numerical readings of the fixed analytic chart with its reconstructed finite Fourier lower donor. Continuous tube certification and a common rotational metric remain open.

The worker recorded 53807203097 ns for the scientific interval and 54658954321 ns for the outer subprocess. Summary 59613 bytes, SHA-256 `b8fa74fe5eb5f738be6d0c9a2d525c6e0c65d6db626993689f16afad25752a45`. Whole artifact 15859241130, 2400145 bytes, SHA-256 `4a8ae4a5ade2dbd46b7d28922aff5222cbb5666c27b67df37239267b5271d1fd`.

- r938_preserve_the_two_registered_mirror_lengths_while_releasing_the_other_nonconvex_wide_sections.py — Git blob `0df0bcdac86277ee00462266d906aa68d65abaf5`.
- r938_exchange_physical_curvature_short_registered_paths_and_two_moving_balls_on_the_mirror_length_manifold.py — Git blob `9d08ec8834f64a367f08fa423ff3bb0ac6f15fa7`.
- r938_fit_the_actual_nonconvex_wide_world_with_just_two_equal_mirror_meridians_and_test_all_registered_offsets.py — Git blob `2676dd1c0374cff6345dd63fd09442315e595588`.
- fit-the-nonconvex-wide-world-on-its-two-true-mirror-length-equations-20261204.json — Git blob `3d328798e28f7cdf2cc91ff4e3158057294bdf44`.
- visible-r938-release-nonmirror-wide-sections-20261204.yml — Git blob `453aad38ad11bfd2e08fc1b34f6abb8262f26b46`.
- wide-two-mirror-physical-controls-0.npz — 845 bytes, SHA-256 `9b9b0b1e5c6e75b49d24c3ff5109a126db3958d6e17292fef41b3e90ea0922cb`.
- wide-two-mirror-physical-controls-1.npz — 1058 bytes, SHA-256 `350595d53d8dc9f980baad2f737aa1518ea7260948426eb7e6f6f46f2480e935`.
- wide-two-mirror-physical-controls-2.npz — 1112 bytes, SHA-256 `a73666ecb6800a44bd990ffafdec5fe8fc4f50f5a9633246a3b0b56aa4441cdb`.
- wide-two-mirror-physical-controls-3.npz — 1160 bytes, SHA-256 `5af8396db15035f55bc10cb706f5cc7b74c285d01fdbb77791c57b5f2eb43d60`.
- wide-two-mirror-physical-controls-4.npz — 1182 bytes, SHA-256 `570a023925eac5a94667581d24840e087dd3eb54f15e592f8e300068e2f48418`.
- wide-two-mirror-physical-controls-5.npz — 1200 bytes, SHA-256 `df7425a05b710cb672a231fa03f0c733b7408afefae467d0ed5cff198da4556d`.
- wide-two-mirror-physical-controls-6.npz — 1244 bytes, SHA-256 `a7db2ca335f97e4b071a8b912c1c8356ddb20e1826a3da15af4b2c8f599a3f0d`.
- wide-two-mirror-physical-controls-7.npz — 1187 bytes, SHA-256 `fe9a972ea7dc24cc3ceef677e8fe17ed13f2eabd29fc21c539e9ee7c6dffaddd`.
- wide-two-mirror-physical-0.npz — 770726 bytes, SHA-256 `17d5868a3a2b7956fb1142c9d8651e13453d5901b29810c1c634c9d509cbc0d6`.
- wide-two-mirror-physical-1.npz — 1366821 bytes, SHA-256 `551cac7e22687a4cd8198060e10e078e0f957c8ca8815d0b197a672d741ae36a`.
- wide-two-mirror-material-0.npz — 111896 bytes, SHA-256 `b8d939fc219ba8b38a0895a4f537358b2704d94c5cba7d7339c1ad78487d0f3c`.
- wide-two-mirror-material-1.npz — 225679 bytes, SHA-256 `47e818ccb893703ca14cb5d991bd24c002a7888080b14c855ca8a57bf3f0660e`.
