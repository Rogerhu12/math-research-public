# Release the intercepts using a nonaxial full material orbit

The [position solver](../scripts/r940_change_the_waist_intercepts_while_retaining_a_whole_interior_three_coordinate_material_mark.py) restores the [previous actual disk](2026-12-10-smooth-two-sided-penalties-on-the-complete-long-shoulder-improve-the-area-but-miss-a-second-waist-focus.md) with **its stored knots**. Use [the mesh, parent and two settings](../computations/20261210-eight-material-marks-and-the-long-waist-amplitude.json). Allow the waist radius to move, constrain the [three-coordinate orbit](../results/R940-one-octant-orbit-certifies-the-entire-three-coordinate-quarter-displacement-for-both-rigid-components.md) at $(.92575,.1804293078075219)$, and change every layer of the physical disk. At this mark the initial discrepancy is .82406472. After 25 and 36 physical steps the independent results are:

| steps accumulated | interior | waist | spectral peak | .295 focal ratio | radius |
|---:|---:|---:|---:|---:|---:|
| 25 | .88490989 | .91549866 | .08401473 | 1.02174848 | 1.464733 |
| 61 | .88518823 | .91648101 | .07550026 | .98182038 | 1.464450 |

Both interior vectors lie in the same octant. The maximum sampled discrepancy still occurs at the waist. The last independent support minimum is .116470, spectral RMS .025505. The [cubic tests](../results/R940-the-signed-waist-forces-vanishing-smooth-radial-jets-and-the-actual-long-shoulder-has-incompatible-cubic-terms-at-both-ends.md) give waist −45.095917 with a weak arc of curvature −.160736, pole −.560429 versus required −1.347445. Thus the actual physical jets and this literal metric remain incompatible, even though focal, weighted support, size and two amplitude checks passed their samples. The joint position state whole-octant-interior-1.npz in artifact 16419455826 has SHA256 5fb413b0479580856b02548ff78fc5f1d3b63a28837121db4fdcbea423a69949.
