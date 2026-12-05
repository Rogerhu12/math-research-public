# The corrected spindle sphere retains certified endpoint motion

**Proved for the complete corrected endpoint images.** The surface and the material maps in run 47495688726 satisfy
\[
 D_0<7.127096816,\qquad D_1>8.445166512,\qquad
 \delta_E>0.659034848,\qquad \delta_{\rm mat}>2.288903163.
\]
Both displacements use the same final time and include reflections in the rigid registration. The margin of the material displacement over \(0.3D_0\) exceeds 0.150774119. All times have a positive material Jacobian greater than 0.940193838. These assertions use the explicit map and its complete caps. Their proof is independent of any assumed reach. The radius 0.716 exceeds one tenth of the certified initial diameter.

## Transfer to the actual correction

The exact inputs are the dyadic coefficients of the physical corrections in `normal-fields.npz` and the selected registration in `used-labels.npz`. The base map is `movie-0.npz` in run 47494659686. Its directed whole-endpoint diameter enclosures and marked pole bound were registered in [the preceding certificate](R939-the-entire-explicit-spindle-movie-has-a-rigorous-initial-diameter-and-simultaneous-material-and-unmarked-endpoint-motion-without-a-tube-assumption.md).

For one normal correction, let \(z=((s-s_0)/w_s)^2+2(1-\cos(u-u_0))/w_u^2\). Cauchy–Schwarz and \(\sin^2 v\le2(1-\cos v)\) bound the squared linear form by \(z[(L_s w_s)^2+(L_u w_u)^2]\). On its positive support, \(z(1-z)^4\le (1/5)(4/5)^4\). Multiply this by half the norm of the saved normal, the absolute coefficient, and the time window. The directed sums are less than 0.000292784244 and 0.000721458797 at the two ends. Every support stays in the complement of both prescribed open polar disks. The two designated pole positions are unchanged. Subtracting or adding twice these errors to the old diameter bounds proves the new bounds on \(D_1,D_0\). The Hausdorff distance under every rigid motion is at least half their diameter difference. The fixed pole pair proves the material bound.

The radial and angular scalar changes are clamped cubic splines with a quintic polar cutoff. At the temporal midpoint only the three central time controls have nonzero weights, namely \(1/6,2/3,1/6\). Subtracting this weighted control from each gives uniform bounds at all times from the partition of unity. Consecutive radial control differences with the clamped knot denominators bound the radial derivative of the first scalar. The derivative of the cutoff adds at most \(1.875/0.35\) times the maximum absolute control, with the stored binary width used in the calculation. Periodic cubic control differences multiplied by the number of angular sectors divided by \(2\pi\) bound the angular derivative of the second scalar. With exact free coefficients and uniform mathematical knots in the exact interval, the two bounds are 0.052927342 and 0.007263245. The two factors are increasing, periodic with degree one in angle, and fixed near either pole. Their product gives the stated global determinant bound. Hence they preserve each endpoint image.

## How a short path can certify both ordered balls

Let a closed regular immersed surface have \(|\kappa_i|\le B\), with \(0<Br\le1\). Two points are joined by an intrinsic length-minimizing geodesic of length \(s\). Each signed radius-\(r\) open tangent ball at the first point excludes the second whenever
\[
 s\le L_*=(2\pi-2\arcsin(Br))/B .
\]
Indeed let \(C=X(0)\pm rN(0)\) and \(f=(|X(\gamma)-C|^2-r^2)/2\). With unit-speed parametrization, \(f(0)=f'(0)=0\) and the surface curvature bound gives \(|(X\circ\gamma)''|\le B\). Young's inequality gives \(f''+B^2f\ge(1-B^2r^2)/2\). The sine kernel for this scalar inequality is nonnegative until \(s=\pi/B\). For \(\pi/B\le s\le L_*\), the tangent at the midpoint has dot product with each other unit tangent at least \(\cos(B|t-s/2|)\), since the total turning between them is at most \(B|t-s/2|\le\pi\). Integrating yields a chord of length at least \(2\sin(Bs/2)/B\ge2r\), enough for both balls. Any actual path length upper bound can be used to bound the minimizing length. This argument requires a global curvature bound or a separate guarantee for the minimizing segment.

## Measured short paths and measured curvature

On each of nineteen time slices the code joined a 69-ring, 46-angle mesh, including two single pole vertices, by monotone radial, angular and diagonal material paths. At each edge it evaluated the two derivatives of the physical position and integrated its speed by three-point Gauss quadrature. Dijkstra's algorithm then selected short paths through that graph. These are finite numerical comparisons. Their extension to all coordinate pairs and all intermediate times requires directed length, chord and curvature bounds.

| Maximum chord tested | Total pairs | Largest measured path | Above 2.856594809 |
| --- | ---: | ---: | ---: |
| 1.432 | 8,064,586 | 1.780034 | 0 |
| 1.497 | 8,840,937 | 1.851696 | 0 |
| 1.562 | 9,681,572 | 9.487677 | 56 |

The threshold is \(L_*\) evaluated at \(B=1.325,r=0.716\). The 56 cases in the widest test all occur at the initial time. They describe far-apart material regions whose Euclidean separation is already greater than \(2r\). Twelve bounded three-variable searches on the actual field gave a largest observed absolute curvature of 1.305572, near \((t,s,u)=(0.99993,-6.16604,1.89248)\). This is a lower estimate of the global maximum. The complete normal tube and the one-part-per-million common metric are open.

## Reproduction

Run `47496928525`, job `145602019102`, trigger `926acd63660b59506902c4f4123666a365df80ca`. Program `scripts/r939_certify_both_corrected_spindle_endpoints_and_measure_intrinsic_paths_for_every_spatially_close_mesh_pair.py`, blob `de7300b421598a4bb895218b5f76c5a1a1de6add`. The prior physical entry blob is `98f6ec914e3bca7ad591148e00220900827b4c94`. Configuration `computations/registered-corrected-spindle-endpoint-certificate-and-all-near-pair-material-paths-20261205.json`, SHA-256 `9fffa0bedf865297839b11f6ac7807cd6622ab79ce69c576197d45604de07663`. The two input archives `15922350606` and `15922961998` have the hashes registered in the preceding [physical run](../notes/2026-12-05-47495688726-two-local-changes-reduce-the-physical-bending-of-the-complete-spindle-movie-and-a-positive-material-fit-leaves-a-fourteen-percent-metric-gap.md). Output archive `15922822579` contains 4123 bytes, SHA-256 `af70eaa9833339ee2e3207e50a52ac4801be8144532c18a4341b08b0e1195e3f`. The 21686-byte summary has SHA-256 `db21ded379a68bf5561da6adf6121259935e7f773bc914e23ca8d60472853f18`. Measured entry duration including imports was 49.506213101 seconds.
