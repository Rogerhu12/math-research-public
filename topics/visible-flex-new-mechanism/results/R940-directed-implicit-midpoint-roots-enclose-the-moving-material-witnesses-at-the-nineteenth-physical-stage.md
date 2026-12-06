# Directed Cartesian position enclosures after the implicit spindle flows

Run 47653829048, job 146095610148, transported all sixteen previously enclosed source positions to stage 19 of the original positive-time physical movie. It used the saved order of cap-relative operations and the signed coefficients of each two-dimensional midpoint displacement. The coefficient bounds on the actual angular B-splines enclose both the displacement and its first derivative on each relevant radial and periodic span.

| Anchor | Points | Newly applied stages | Nonzero implicit steps | Directed scalar root contractions | Largest coordinate deviation from the separately saved floating-point position |
|---|---:|---|---:|---:|---:|
| Terminal | 5 | 21, 20, 19 | 45 | 182 | (5.400\times10^{-9}) |
| Middle, time 0.4297180823948236 | 11 | 19 | 44 | 161 | (2.792\times10^{-7}) |

Each midpoint solves the scalar equation \(a=h f(X+ea/2)\) on its displacement range. The range follows from the maximum absolute coefficient and the compact bounds on the gates. Substitution and interval derivative contraction then narrow the bracket while retaining the exact solution. The root residual and (1-|h|\,\|D_e f\|_\infty/2>0) give an independent one-dimensional enclosure. The terminal calculation also included 80 horizontal/vertical axis operations. Four localized steps were active at the middle anchor.

These bounds concern stage 19. The remaining earlier stages still enter the actual final coordinates and any rigorous four-point reach test. This calculation changes no physical control and supplies no global reach or common-metric certificate.

The [source](../scripts/r940_enclose_the_actual_implicit_midpoint_and_guarded_spatial_flows_on_the_sixteen_traced_spindle_material_points.py) has blob `b3f51c31ec4f3bcc00d23a8579a5d70a69e46f13`. The [input](../computations/registered-guarded-middle-and-terminal-spindle-midpoint-contractions-on-the-actual-transferred-position-boxes-20261206.json) has blob `2f44c3345989e2fcd4f1732fa66a3c43a46418e4`. Artifact 15989916057 has 3,397 bytes and SHA-256 `055384debbb3c3414bb326a35baec2d4b3ee34eed36c5d42c3377f8d1be27599`. The measured duration including imports was 10.212051572 seconds.
