# Two complete moving polar disks with a common metric of changing curvature

Run [47568777125](https://github.com/Rogerhu12/math-research-public/actions/runs/47568777125), job 145826527793, evaluated four complete spindle families on five layouts and certified the two entire polar pieces for two choices of profile. For either selected profile the two polar disks have one fixed, nonconstant-curvature metric throughout the motion. Each disk contains an open positive-curvature region, two parabolic arcs and open negative-curvature wings. The ordered normal-ball inequalities hold at radius 0.723 on both complete disks and across them, for every time. The strip joining those disks still exceeds the curvature and metric tolerances.

## The new material metric

Write S for the archived cap scale and (η,v) for the usual latitude and unwrapped longitude of the material unit sphere, with the cap cut out by cos(η)cos(v)≥cos(β). Throughout each motion these coordinates retain their material labels. The two caps have the same warp function a. Set Q(t)=0 for t≤0, Q(t)=10t³−15t⁴+6t⁵ on [0,1], and Q(t)=1 for t≥1. Take the even function determined by

$$a(0)=1,\qquad a'(0)=0,\qquad a''(η)=-\cos η+C Q((|η|-c)/w).$$

Use the helicoidal immersion (Z+p v, r sin(φ+v/h), r cos(φ+v/h)) up to a translation and rigid rotation, with A=S a, r=h sqrt(A²−p²), and j=sqrt(S²−r′²). The actual primitives have Z′=r j/(h A) and φ′=−p h Z′/r². Direct multiplication gives the complete tensor S²(dη²+a² dv²). The two first forms agree across every material point and time, including the parabolic arcs. The extrinsic parameters h and p change while this one profile stays fixed. The construction selects the physical pole and oriented tangent frame of the specified hard pose. It removes the previous time-dependent shift of the intrinsic pole. The new full reference for each complete family is its actual induced initial metric.

In the orthonormal frame of this tensor, put ℓ=p/S, m=sqrt(a²(1−h²a′²)−ℓ²)/(h a²), n=ℓ/(h a²). For the implemented normal the two diagonal entries of S times the second fundamental form are (a″/a−n²)/m and −m, and the off-diagonal entry is n. Their determinant yields K=−a″/(S² a). The sign change is unique on each positive and negative latitude half because a″ increases strictly with |η|. The signed branch of n enters the off-diagonal entry. The spectral bound depends only on its square.

## Full-disk certification

The source takes 128 directed latitude intervals and 20 directed h intervals, enclosing the entire interpolating pitch interval on each. The taper and its two primitives are monotone in positive latitude. The radicands in both meridian equations stay positive. The bound on the unwrapped spatial azimuth is below π on each side of zero. Equality of two image points therefore fixes a single azimuth and the strictly monotone coordinate Z−phφ fixes η. This proves disk embedding including the polar coordinate origin.

For F=cosη cosv, the ηη entry of its Hessian is −F. After division by F² the determinant in the coordinate frame is 1+a a′ tanη−[(tanη+a′/a)tan v]², bounded positively on the whole disk. This makes its boundary locally strictly convex in the disk metric. Length minimizers on the compact disk, between boundary or interior points, are geodesics in its interior apart from their endpoints. If λ=max(a/cosη), a material radial spherical segment from the pole has true length at most L=Sβλ. Every two disk points can therefore be joined by a minimizing geodesic of length at most 2L. The signed normal-ball Green inequality applies since 2BL<π and B·0.723<1 for both disks of each passing design. For the cross-disk pairs the containing radius of each signed center about its own pole is M_B(L) from [the polar support proof](R939-wider-helicoidal-spindle-continuations-reduce-the-bending-on-five-layouts-and-a-polar-support-bound-separates-the-enlarged-collars.md). All points of the other disk lie within L of its pole. The pole chord is at least 2.54599835 at all times.

| Profile (c,w,C) | Upper bounds for the two principal-curvature magnitudes, by disk | Lower bound for −K where \(|η|>c+w\), both disks | Upper bound for max(M_i+L_j+0.723) |
|---|---|---:|---:|
| (0.552,0.028,1.12) | 1.298404 and 1.210473 | 0.337515 on the certified full outer bins | 2.451724 |
| (0.545,0.035,1.20) | 1.239558 and 1.182139 | 0.432256 on the certified full outer bins | 2.446720 |

The magnitudes in the third column use those bins whose lower endpoint exceeds c+w. The open negative wing itself begins at the root of a″. The third tested profile returned an upper curvature enclosure of 1.388738 on its first disk; the prescribed certificate did not pass. The procedure skipped its full bridge construction.

## Whole material sphere and finite geometric read

At time zero the old and new polar primitives first differ at |η|=c. Since the initial pitch vanishes, bounds for the radial change and axial change follow by integrating the warp twice. They are at most S h C(β−c)²/2 and S h² sinβ C(β−c)²/(2 sqrt(1−h²sin²β)) respectively. Their combined norm is below 0.003823 on each complete hard disk of the two selected profiles. The amplitude of the actual initial substitution is one there. Outside the hard regions it vanishes whenever its input displacement exceeds 0.021 and otherwise has magnitude at most that displacement. Thus the initial diameter of the complete new image is below 7.179842998+2(0.021)=7.221842998. Its two prescribed pole chords still give material motion above 2.3770008, and the terminal diameter is at least 7.30. The rigid-quotient Hausdorff distance is greater than 0.0390785 from the diameter difference. These statements use the actual pole labels and image diameters and do not require a tube for the joining bridge.

| Profile | Join interval | Full relative metric error | Maximum curvature | Initial maximum curvature | Signed ball excess |
|---|---|---:|---:|---:|---:|
| 0 | [0.12,0.60] | 0.2650602 | 7.06626 | 4.02570 | 0.066216 |
| 0 | [0.24,1.16] | 0.2290552 | 7.06626 | 4.01475 | 0.041928 |
| 1 | [0.12,0.60] | 0.2555951 | 11.78747 | 5.85269 | 0.127734 |
| 1 | [0.24,1.16] | 0.2870016 | 11.78747 | 5.85269 | 0.127723 |

Each entry aggregates all five archived layouts. Maximum hard-disk relative errors in the numerical evaluation were below 3.34e−15. The core and transition are genuine physical surfaces measured against the induced initial metric of that candidate; the finite failures do not affect the polar certificate. An ordinary interpolation throughout the negative wing again gives substantial bending on the initial bridge. An exact substantial-width continuation from the wing must carry its common metric and meet the rest of the sphere.

## Recovery

The single push was da9cb2b289a8f45e7a8695be2680b8d1b3b92f26. The [source](../scripts/r939_carry_one_actual_metric_across_positive_and_negative_curvature_wings_in_both_moving_helicoidal_caps_and_restore_the_whole_bridge.py) is blob 1f9a320f0c4f4ab6c18a5d0fec85401a1158f606; the [configuration](../computations/whole-helicoidal-caps-with-an-exact-signed-curvature-metric-and-an-actual-closed-bridge-20261205.json) has SHA-256 5e1d93f7ec171f52c76fc92d1e346c7743e1f592eda51d50b45b0bbf9c40ae14. Artifact 15953197662 has 127057127 bytes and SHA-256 f54f1c37adb75130570ec110548990da84697031e52c47f68ed3995aeddf5b0b. The 27794-byte summary has SHA-256 c23aca9180a613cdc02a7311fd8c9589384976f355c6f5972b51a74cf38dcd56. The artifact contains both passing disk certificates, all four families' five-layout measurements and the selected family's five complete `positive-and-negative-donor-spindle-*.npz` fields. Numerical primitives use finite Gaussian quadrature; the directed cap bounds use the analytic primitives as their mathematical definition.
