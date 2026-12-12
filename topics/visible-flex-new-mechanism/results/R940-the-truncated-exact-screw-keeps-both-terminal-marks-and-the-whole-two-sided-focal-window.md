# The shortened screw at a common rolling radius .905

Keep the complete first changed meridian, longitudinal material interval \([-.09,.09]\), and its exact common intrinsic metric. Use the physical pitch interval \(0\le h\le1.555\), and choose \(R=.905\). This endpoint is earlier than the independently certified five-foot obstruction at \(h=1.565\). The following tests all use this one choice of meridian, interval, and radius.

| Directed calculation | Result | Threshold |
|---|---:|---:|
| Diameter of all initial inward centers in the selected orientation | \(<7.22553271283\) | \(8R=7.24\) |
| Diameter of the initial open strip | \(<7.43004614928\) | The diameter of a closed completion must be priced separately |
| Marked displacement after minimizing over proper rigid motions | \(>2.7226264729\) | \(3R=2.715\) |
| Marked displacement after minimizing over improper rigid motions | \(>2.9047151489\) | \(3R=2.715\) |
| Full local curvatures | \(-1/R<\kappa_i<1/R\) at every pitch and material foot | Both focal signs |

The first two quantities use 2048 interval boxes around the complete material period, with the two independent longitudinal feet optimized over their entire width. At zero pitch the physical height is available in closed form. This avoids an integration error in the initial center diameter. Both terminal displacement bounds use 131136 meridian integration cells and the original five- and six-point probability distributions. They apply at the same terminal pitch. If a closed realization containing the strip could maintain this marked motion with initial diameter at most \(10R\), both bounds would exceed three tenths of that diameter.

The focal computation covers the whole continuous pitch interval and one full material period. It verifies strict concavity in the turning bracket and excludes competing maximizers outside the bracket, then uses the curvature polynomial with its double zero at the moving turning station. The eight groups of angular panels required 66, 94, 432, 216002, 8460, 384, 64 and 64 recursive visits, with zero unresolved boxes. Translating along the screw coordinate is a rigid motion at each pitch, so this check includes all longitudinal positions. The original two endpoint distributions and the current geometry coefficient tuple are explicitly bound by the [replay script](../scripts/r940_price_the_two_marks_the_initial_center_diameter_and_both_focal_signs_of_the_truncated_screw.js).

The initial-center inequality is necessary for a closed completion. The focal bound controls local normal curvature; remote two-foot constraints, compatibility of the two signed center sets, existence of a closed filling, and its own initial diameter are separate. The earlier two-pitch exclusion applies at 1.565 and 1.579. It does not reach the 1.555 endpoint studied here. [Five physical centers](R940-the-two-signed-center-sets-have-an-optimal-gradient-extension-and-their-second-moments-constrain-every-closed-tube.md#five-physical-centers-already-exclude-the-earlier-pitch-1565) · [First changed meridian](R940-a-changed-screw-meridian-fits-its-initial-inward-rolling-balls-below-the-closed-diameter-budget.md)
