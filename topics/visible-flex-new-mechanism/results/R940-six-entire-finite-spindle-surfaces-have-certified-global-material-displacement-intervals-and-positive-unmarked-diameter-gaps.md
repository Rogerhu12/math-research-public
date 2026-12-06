# Directed material and unmarked distances for six finite closed-surface coefficient vectors

**Proved for the stored spatial definitions.** Each frozen-time field is evaluated as a global quintic B-spline in the material variable y = sin²(q), with the stored binary coefficients and knot values, and the seven specified angular frequencies. These checks use the actual material coordinates of the initial sphere. Every measured field is compared with the same reference of aspect .62. No metric or principal-curvature estimate is transferred to these bounds.

The marked lower bound uses an entire orbit of the three material reflections. At one material point the difference of the vectors of absolute Cartesian coordinates is a lower bound after any common rigid registration of the images. For the upper bound, the identity alignment is admissible. The B-spline control rows on every positive knot span are converted to their six Bernstein controls by the polar form at the two span ends, then subdivided into four equal pieces. All powers of sin(q) and cos(q) are bounded on that same piece. Trigonometric interval arithmetic covers 48 closed angular intervals on the quadrant and reflection covers the sphere. This gives a global supremum upper bound even at the poles and at a radial seam.

For the unmarked lower bound, central symmetry puts both Y and −Y on the measured image. Its diameter is at least 2|Y|. The reference diameter is at most 5.103547962 by the preceding directed geometry calculation. Therefore every translation and orthogonal transformation has Hausdorff distance at least |Y|−5.103547962/2. Selection of a promising material point uses the archived float mesh, followed by a fresh directed evaluation at the exact binary values of its sine latitude and angular parameter. Only the final directed bounds enter the claims. The strict lower bounds on Hausdorff displacement do not imply an embedding, a full normal tube, a common metric along time, or the required marked amplitude.

| Prescribed amplitude | Lower bound for the complete marked distance | Upper bound for the complete marked distance | Lower bound for the unmarked Hausdorff distance |
|---:|---:|---:|---:|
| 0.05 | 0.050101 | 0.050134 | 0.010585 |
| 0.1 | 0.100416 | 0.100483 | 0.020513 |
| 0.2 | 0.201667 | 0.201820 | 0.038674 |
| 0.35 | 0.351951 | 0.353041 | 0.061959 |
| 0.55 | 0.566513 | 0.571721 | 0.086036 |
| 0.8 | 0.890601 | 0.899204 | 0.123366 |

The original diameter exceeds 5.10, as witnessed by the true opposite cap points at height ±1.6. Its required material displacement exceeds 1.530. The global upper bounds in the table strictly exclude all six actual surfaces at their prescribed end times. At .80, the unmarked Hausdorff gap nevertheless exceeds .123366. Both the positive geometric change and the failure of the material amplitude hold independently of the mesh results for curvature and metric.

The input archive was 15960226851, 7681902 bytes, SHA-256 `6e05795b36c9f92fc6e5a37781f99f3a7b9a578b98bc4f299200656089ad4987`. Its six individual coefficient files were checked against their stored lengths and hashes. The verifier ran directed ball arithmetic at 180-bit precision, using 56 reevaluated marked pairs per field and the full radial and angular Bernstein cover for each upper bound. Run 47588174118, job 145888036793, archive 15961975035, 764 bytes, SHA-256 `ad5035d5e4d6f0cbe0ece45b0dcde7c4746e106af65c51d02a86b19884cca385`. The archive contains the directed numbers and the exact rational material coordinates used as witnesses.

[Directed verifier](../scripts/r939_enclose_the_global_displacement_and_certify_an_antipodal_unmarked_chord_of_each_three_mirror_finite_closed_spindle.py) · [Checked input files](../computations/three-mirror-bounds-from-six-finite-closed-spindles-20261206.json) · [Eight-point rigid-registration proof](R939-three-fixed-orthogonal-material-reflections-make-the-supremum-spatial-displacement-the-exact-rigid-invariant-material-distance.md) · [Reference diameter lower bound](R939-the-length-of-the-inward-parallel-waist-limits-the-two-marked-diameters-of-a-thick-reflection-symmetric-spindle-at-finite-metric-tolerance.md)
