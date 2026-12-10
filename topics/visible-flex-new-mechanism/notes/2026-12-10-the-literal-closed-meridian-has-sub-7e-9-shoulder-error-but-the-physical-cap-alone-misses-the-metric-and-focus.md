# From the literal waist through the shoulder to the signed Cartesian lid

For the [jointly fitted actual meridian](2026-12-10-a-coupled-meridian-update-buys-real-gram-reduction-at-the-cost-of-an-interior-focal-maximum-near-the-outlet.md), apply the [literal seam construction](../results/R940-a-single-literal-C2-closed-reference-from-the-propagated-waist-and-the-signed-polar-lift-without-an-FFT-seam.md) using [this evaluator](../scripts/r940_check_the_six_literal_derivatives_from_the_exact_arc_across_two_developments_to_the_whole_physical_lid.py) and [these parameters](../computations/20261210-one-hermite-realization-of-the-circular-core-and-the-reoptimized-complete-meridian.json), run 48619333373. The fixed data use 4096 source angles, length .2131052944167244, C₀=1.0586139845322429 and first cell .08791488093923949. Use the common parity-projected angular basis, a quintic Hermite interpolant of position in physical arclength, and initial circular waist discrepancy cutoff at .66 times the first cell. The two tests change evaluation sites, not the input or approximation.

|quantity|4096 angles, 3 inner sites per shoulder interval|8192 angles, 7 inner sites|
|--|--:|--:|
|shoulder evaluations on a quarter|341325|1362585|
|shoulder spectral defect|6.00035e−9|6.74472e−9|
|shoulder focal ratio at .295|.968218|.968222|
|actual lid evaluations|41463|235587|
|lid spectral defect|.08830736|.08835429|
|lid focal ratio|1.020008|1.015987|

The second set gives shoulder/lid minimum area ratios .99999999706/.93402569, minimum weighted flows .240523/.136545, maximum position radii 1.445628/1.467565. Independent evaluation of the six common jets at the terminal ring differs by at most 1.587e−9, largest in the second longitudinal derivative. The metric scale gap is below 7e−16. This is rounding in the representation with exact endpoint identities. The exact-arc correction before tapering has maximum second angular derivative 1.613e−7 on the finer angular set.

These are direct derivatives of the joined position. They concern the reference upper quarter from the circular cylinder edge through the two pieces to the pole, reflected in the design. They are not uniform enclosures or fixed-parameter convergence. In particular the grids are not nested; retain the larger 1.02019752 from the earlier test. The lid needs its own spatial correction near (.99592323,.76531459) and its largest Gram peak near (.96043408,.10982535). The complete time motion and global normal tube are not certified by this test.
