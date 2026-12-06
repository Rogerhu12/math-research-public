# Two actual asymmetric bridges to the long cylinder fail their full geometric check

**Status: numerical evidence for two specified complete initial surfaces, not an obstruction to all bridges.** These are new physical annuli on the retained outer positive-exit disk, their actual reflected copies, and the already certified receiver with radius .55, offset (d_y=1.70), and vertical half-height .30. They are not a shared-metric family.

## The actual fields and geometry

The old positive disk was restored from immutable artifact 15989847976 (ZIP SHA-256 e63e4bd0b00362f8cd0e231a720e884543a6f0773030a4fd1f7eac87195fd8d6); no old ODE or whole-disk pair certificate was rerun. The material ordering of every hard normal is the corrected order: take the last frame column first and then select the angular labels. The receiver top is at (z=-.8214752+.30), with a clockwise material angle and material outward derivative (-e_z).

Each bridge is a quintic Hermite interpolation of its two genuine endpoint two-jets plus 108 free physical coefficients. Its whole position, first and second derivatives, unit normal, induced metric, and shape operator are evaluated together. The objective uses both ordinary signed-ball orders and the opposite order on the entire hard-plus-free reflected surface. Its diameter penalty uses the actual convex hull of the inside ball centers, with the common radius added back. It does not impose a larger centered enclosing-ball requirement.

The two distinct new seeds have material lengths 3.2 and 4.2 and opposite initial bend signs. The solver used 25 by 64 free labels and at most 120 actual least-squares evaluations. Independent output evaluation used 81 by 192 free labels, every one of the 74,496 retained disk labels, the entire sampled receiver and their reflections: 195,840 actual physical points in each complete output.

| Seed | Working maximum absolute curvature | Independent maximum absolute curvature | Independent ordinary gaps | Independent opposite gap | Independent inside-ball hull diameter |
|---|---:|---:|---|---:|---:|
| (L=3.2), sign +1 | 27.804514 | 4477.137933 | −.408857854, −.408995823 | −.817778953 | 4.914726663 |
| (L=4.2), sign −1 | 27.667876 | 2326.144312 | −.408381586, −.408200542 | −.818121386 | 4.844436885 |

The requested normal radius was .410, so even the working curvature values were far outside its reciprocal bound. Both exact new coefficient sets are therefore rejected as candidate initial surfaces. The much larger independent curvatures reveal narrow folds that the working grid did not resolve; a working score alone would have understated the failure. The second seed also crosses below the reflection plane (minimum upper height −1.3586815). These facts are not extrapolated to an arbitrary annulus or to the new translation-surface donor.

The analytic physical-direction checks compared position, normal, eigenvalue and area derivatives against centered differences on regular labels. The maximum normalized errors were (6.51\cdot10^{-7}) and (2.40\cdot10^{-8}), respectively. The least-squares solver stopped at its evaluation limit for both seeds. No claim of converged geometry, a common metric, continuous reach, or an exact solution follows.

## Reproducibility and retained output

- Source commit c901fdbbc4c72f19cff2cac8161b656747f9056d, blob 1e5b109273e2dda36fc89814e47062c53fee25d5: [actual annulus source](../scripts/r940_construct_actual_asymmetric_two_jet_annuli_from_the_positive_exit_disk_to_the_offset_reflection_equator.py).
- Configuration commit 55759f428bfe363f53d034727f86421f4d97e73e, blob dcbf5c7902f7ec5b8f734e9ff0d39708f4d5f00d: [parameters](../computations/20261206-actual-asymmetric-bridges-to-the-longer-offset-cylindrical-equator.json).
- Trigger 46e6454d639726bafa49fc46d225d7eb35d6f314; run 47667340371, job 146138245515. Scientific runtime 137.118373642 s.
- Source SHA-256 940e4640a8e56ce404face59b5ab6f758df9dcc15feed45736272fbae17a4724.
- Artifact 15994847857, 24,979,342 bytes; ZIP SHA-256 57c7878b53b4b87f626bb089b1d0bd3aeaf5e6cad5342e01f7314b92c2cd7dc0.
- Each output retains the full six derivative fields, correctly ordered outward normals, actual metric, coefficients, hard fields and accepted-step history. The new arrays remain in the reproducible artifact, not in Git.

The next actual donor uses a finite Bianchi translation bending with a complete flat outer annulus and four planar open seats. Its material labels are fixed; its actual shape changes. The present two failures are recorded so their physical optimization is not repeated.
