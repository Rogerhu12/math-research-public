# Independent lower-boundary fields with a free interior polar seam

Run 47560292470, job 145799755548, solves the actual scalar problem after filling the spherical upper material disk of both the 475273 reference and the eight-step 475560 terminal. The quadrature for the already recorded annular physical metrics is retained. Neither an upper-circle correspondence nor a condition on its boundary values is imposed in comparing the surfaces. The lower material rim and its selected side are prescribed.

The complete continuous linear finite element field on the annulus attaches to its exact P1 upper trace harmonic extension across the spherical cap. At the lower edge an artificial flat collar has genuine Fourier values on its exterior circle and polygonal nodal values on its interior circle. The exact nonzero-mode forms use the disk symbol and the coth strip correction for the primal and the tanh correction for a free stream. The exponential tail has an explicit upper bound; the stated floating-point values still need directed physical quadrature and matrix arithmetic for a strict exclusion.

Four independent traces are imposed on each object. A second global variational solve supplies a conforming stream trial, whose rotated gradient is divergence-free and whose period vanishes on the capped surface. One nodal value fixes its additive constant. All 16 new linear systems have a new, free upper trace. The already paid two-rim potential and stream systems and original geometry were not recomputed. The science used 3.773539271 seconds and the full entry took 4.283291783 seconds.

| Grid | Flat collar width | Initial-to-terminal ordered necessity ratio | Opposite ordered necessity ratio |
|---|---:|---:|---:|
| Coarse | .001 | 1.021352388 | 1.021348540 |
| Coarse | .002 | 1.021354194 | 1.021351826 |
| Fine | .001 | 1.024039490 | 1.024038151 |
| Fine | .002 | 1.024032260 | 1.024032293 |

The two entries are the larger first-harmonic ratios in the two directions. The width-.001 fine result rises from the earlier restricted 1.02281646 to 1.02403949 when all seam values are released. The allowed common-metric energy factor would be at most 1.000002000002 at one part per million. The largest values come from opposite ends of the first Fourier pair in the two directions. A spatial update needs to improve the true physical energies on both branches, allowing for their possible exchange. At all four settings the nodal primal and stream residuals are below 1e−9. The stored terminal stress pairs with an actual variation of its metric at the original quadrature and annihilates a conformal rescaling pointwise to within 6e−20.

All trial potentials, streams, two-sided energy matrices, selected trace, and full quadrature stresses are in artifact 15949062768, 12,783,023 bytes, SHA-256 `cf176d63f6a3d9379ed5e7e44941a0f4873bb55bd19990d4aad38c96820a603f`. These are diagnostics for the original measured physical pair. The separately resealed initial shape needs a new physical energy integration before these values can describe its film.

[Complete free-seam solver](../scripts/r939_solve_the_complete_scalar_energy_on_one_filled_spindle_with_exact_spherical_cap_and_virtual_strip_boundary_operators.py) · [Domain and trace theorem](../results/R939-filling-one-true-spherical-polar-disk-tests-a-moving-surface-without-preserving-that-material-rim.md).
