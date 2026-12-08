# Marked period energy and total area on the eleventh moving torus

The complete moving torus after eleven accepted physical and material updates has a measured pairwise logarithmic Gram discrepancy of 0.52713710. Three independent periodic finite-element layouts resolve an area drift of about 0.84 percent and a marked harmonic period energy drift of about 1.04 percent. These discrepancies persist after removing its Fourier material reparametrizations. Source and parent are in [the five-step physical receipt](2026-12-08-five-fine-focal-steps-on-the-regular-torus-reduce-the-whole-pair-spectrum-and-increase-the-marked-displacement.md).

For each physical time take the registered degree-one period coordinates of the original smooth torus on the unit parameter square. Solve both variational harmonic equations using periodic linear triangles, one pinned potential value and three area quadrature points per triangle. The matrix of energies of the two resulting one-forms is intrinsic to the periods. In a smooth harmonic chart on a two-dimensional torus its determinant is one. The reported determinants also test finite-element convergence. Inverting the true piecewise affine potential on its periodic cover gives the world positions and the new material Gram matrices. The translation fixes the original marked parameter (1/8,0) in the chart through the motion.

| Mesh | Times | Largest pair log of period energy | Whole area log range | Smallest chart Jacobian | Largest material log after registration | Pointwise area density log range |
|---|---:|---:|---:|---:|---:|---:|
| 48 × 32 | 15 | .01021167 | .00839910 | .614785 | .843804 | .738549 |
| 96 × 64 | 29 | .01036079 | .00839755 | .612249 | .765466 | .668829 |
| 144 × 96 | 57 | .01038886 | .00839745 | .611270 | .638235 | .597808 |

On the last mesh total area ranges from 232.99769437 to 234.96251909. The terminal material displacement from the two retained material marks is at least 2.88060123 by half the absolute change of their chord. All finite charts successfully inverted. The maximum system residual was 1.27e-15. The logarithmic pair is computed with the full 2 by 2 tensors at actual paired material coordinates. Positive triangle determinants and the finite collection of grids support this diagnostic. A directed bound on the continuum discretization error would be needed to turn the numerical period gap into a theorem about this exact surface.

The full nonlinear source is [the periodic Hodge evaluation](../scripts/r940_evaluate_the_marked_period_and_harmonic_registration_of_the_complete_eleventh_nonplanar_torus.py). Run 47979077047, job 147183705238, artifact 16130808981 has 1,271,259 bytes and SHA256 b510251508a456baba6a9ae822d38204902fd9ed13ac023e65bce7c7088a27be. The NPZ preserves the actual period matrices and areas at every measured time and the independent inverse material coordinates, full Gram matrices and world positions at both ends in all three layouts.
