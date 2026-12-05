# Three integrable Cartesian projections reduce the metric error of the spindle movie against one frozen midpoint

The relative metric error on the independent 25-frame layout fell from 0.26090122 to 0.16519790 against the same midpoint immersion throughout. In the original material coordinates the initial and final endpoint errors are 0.16269444 and 0.16519790. The midpoint error is within $4.45\,10^{-16}$. The new Cartesian positions move by as much as 0.13720 from the previous candidate. All three layouts keep both sampled point-to-normal-ball defects negative at radius 0.743.

At every point let $P=dX_t$, let $LL^T$ be the frozen induced metric at $t=1/2$, and set $F=PL^{-T}$. The pointwise rotation with orthonormal columns is $F(F^TF)^{-1/2}$. Each global solve projects the difference between those columns and $F$ onto differentials of periodic Cartesian positions. The norm includes an area weight from the frozen metric, a weight on the measured metric error, a mass term and a covariant second-derivative penalty calculated with the six derivatives of the actual moving immersion. Cubic time basis differences vanish at the midpoint. The field vanishes with its first two derivatives on both polar disks.

| Stage | Cartesian controls | Relative linear residual | Accepted field | Amplitude |
| --- | ---: | ---: | --- | ---: |
| 1 | 2,880 | 1.21e−15 | Full projection | 0.5 |
| 2 | 5,040 | 1.43e−15 | Projection split into 30 pieces, subject to geometry and metric conditions | 0.5 |
| 3 | 6,336 | 1.75e−15 | Projection split into 30 pieces, subject to geometry and metric conditions | 0.5 |

Each solve used the 32 noncentral frame instances in the two complete training layouts. Both proposed fields were evaluated at six distinct amplitudes, for 36 finite evaluations across the three stages. Each projected coefficient array was saved before any geometry or isolated-pole evaluation. Each constrained proposal and accepted field was saved separately. The input archive retained the original evaluation recovered from the [partial run](./2026-12-05-47492415741-the-first-fixed-midpoint-projection-stops-at-two-isolated-pole-constraints-after-solving-the-first-spatial-system.md).

| Layout | Relative Gram peak | Largest measured absolute principal curvature | Sampled initial and final diameters | Two point-to-ball defects at radius 0.743 |
| --- | ---: | ---: | --- | --- |
| First | 0.16304231 | 1.23537861 | 7.175415, 8.435916 | −4.28e−7, −1.18e−7 |
| Second | 0.16411667 | 1.23891014 | 7.174765, 8.437461 | −3.52e−8, −2.92e−9 |
| Independent, 25 times | 0.16519790 | 1.27316230 | 7.175380, 8.435670 | −3.89e−7, −3.22e−8 |

The independent extreme relative eigenvalues were 0.83730556 and 1.16519790. The common spherical metric on the two hard polar disks agrees to $4.30\,10^{-14}$. The midpoint metric arrays agree with their saved inputs on every layout. Under the two assumptions of true initial reach at least $D_0/10$ and location of each measured vertex within 0.001 of its true counterpart, the hard-cap anchored mesh bound on the independent layout gives $D_0<7.209113$, $\delta_E>0.612278$ and $\delta_{\rm mat}>2.2869029$. The latter exceeds $0.3D_0$ by more than 0.124169. Proving the reach on all points and throughout the motion, and reducing the fixed-metric error to the required tolerance, remain open.

Run 47492608690, job 145588540289, attempt 1, trigger `bd2fe640719ef3d9595e240402e425a5978f1e59`. The [driver](../scripts/r939_project_all_saved_spindle_frames_at_the_frozen_midpoint_and_evaluate_separate_pole_constraints.py) has blob `1c5d4ab4de944a02e8e9f7253cbd821623530715` and the [Cartesian projection](../scripts/r939_project_the_true_rotated_differentials_of_a_thick_spindle_movie_onto_integrable_cartesian_sphere_changes.py) has blob `1bca9bef57c3400504adcc72a7464aa8fae63421`. [Configuration](../computations/registered-complete-time-spindle-projection-with-distinct-pole-constraints-and-saved-direction-20261205.json) SHA-256 `ba236e96b1f84dd8aaef600e1cb5d50717fdc9f2822044b0e2f5852d19f5a2bd`. Wall time including import 285.107732723 s. Summary 90,826 bytes, SHA-256 `a30ee122cc19efc403f5ab6631fc3757aa0a511e0bd269c1ec23e1b30354051a`. Artifact 15921791134, 86,078,702 bytes, SHA-256 `3f46bbab5717148beb7725adbc9de1e33545918717732f5d16226a60f8aeedb8`. Its three final archives include the complete six Cartesian arrays, both physical poles and normals, original material and time coordinates, and the unchanged midpoint reference on each layout.
