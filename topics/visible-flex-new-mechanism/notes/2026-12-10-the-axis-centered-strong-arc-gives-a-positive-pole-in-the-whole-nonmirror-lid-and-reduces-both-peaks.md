# Coaxial curvature centers change both independent maxima on the signed disk

Use the [free full spatial disk](../scripts/r940_solve_the_full_periodic_nonmirror_disk_in_actual_material_with_a_free_spatial_pole_and_signed_jacobi_law.py) with the [new physical input and schedule](../computations/20261210-actual-axis-centered-strong-arcs-on-the-entire-nonmirror-signed-disk.json), run 48620323951. The actual mouth from run 48618952778 has period 6.79794034009, terminal C=1.08626486643, C′=.03779286641. The material-angle evaluation has 131072 nodes. The initial position and inward angular derivative discrepancies against the transported frame are below 3.80e−10 and 3.11e−8.

|steps|working spectral maximum|independent spectral maximum|independent focal ratio|independent maximum radius|
|--|--:|--:|--:|--:|
|45|.10255563|.10291433|1.15532856|1.49731741|
|40 more|.09175871|.09198807|1.03895622|1.48055069|
|44 more|.08777146|.08784536|1.01513574|1.47516457|

In the first two stages the previous [nonmirror disk](2026-12-10-the-single-seat-whole-disk-with-free-center-and-tilt-ends-up-near-the-axis-with-a-negative-polar-determinant.md) used the same training schedule but a different physical input. The last stage increases the focal and size prices. It retains horizontal pole displacement below 7e−7 and gives pole height 1.46128063, polar focal ratio .93855609 and radial length 2.05624340. Both principal curvatures at the pole are now positive. The fitted radial target still takes negative values down to −1.85023. The 661504 independent sites give minimum area .94256659, minimum flow .12175687 and peak locations (.86174564,.27654797) for the metric and (.99148284,3.20438999) for the focal ratio. Both peaks are outside the required range. There is no all-time rolling or fixed-target convergence claim.

Artifact 16442580997, nonsymmetric-physical-2.npz SHA256 c8645b47b7984cda066b9af45913de7533ba8e695bfe00f79b2f66d996892736.
