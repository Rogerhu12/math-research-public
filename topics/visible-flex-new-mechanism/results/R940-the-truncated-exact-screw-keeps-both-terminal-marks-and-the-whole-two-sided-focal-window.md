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

## Every ordered pair of opposite centers on the complete initial strip

At \(h=0\) the inward and outward centers have signed cylindrical coordinates
\[
 r_\pm=j\pm R z'/\sqrt K,\quad Z_\pm=Z\mp Rj'/\sqrt K,\quad \varphi=s+L(w).
\]
For each of the two possible opposite orderings, the squared center distance is
\[
 (r_1-r_2)^2+(Z_1-Z_2)^2+2r_1r_2(1-\cos\delta),\qquad
 \delta=s_2-s_1+L(w_2)-L(w_1).
\]
Both radial factors are positive. For two latitude cells take the lift of their midpoint parameters at circular distance at most half a period, and retain that lift for the entire cell pair. On the whole complete extension the metric in coordinates \((s+L,w)\) is \(j^2d(s+L)^2+K\,dw^2\). The straight path has length at most \(\sqrt{j_{\max}^2\delta^2+K_{\max}|\Delta w|^2}\). If this is below .905, the complete-extension short-path theorem guarantees both opposite-center distances at least 1.81. Removing those values of \(\delta\) leaves at most two closed angle intervals. Their cosine maxima, together with the boxes for the actual signed radii and heights, give a lower bound that retains **both independent longitudinal feet**, including the strip edges.

The [directed pair calculation](../scripts/r940_separate_all_oppositely_signed_initial_centers_of_the_shortened_screw.js) certified \(j_{\max}<3.704337306,\ K_{\max}<3.310454598\). It visited 433450 rectangles, with 3490 accepted by the short-path test and 213499 by the two strict distance comparisons. The greatest bisection depth was 16. No rectangle remained. Independent replay reproduced all counts. Each opposite-order test implies the corresponding ordinary surface-foot ball test by the triangle inequality. Noncoincidence for distinct material points in the short-path part follows from the bounded-curvature chord estimate, and in the remaining part from strict opposite-center separation. Consequently the **whole initial positive-width strip** is embedded and satisfies all these single- and double-center conditions at \(R=.905\). This result applies to its initial pose. A closed surface and all intermediate poses still require separate verification. [Short-path separation on a complete extension](R940-short-intrinsic-paths-on-the-complete-curvature-controlled-extension-separate-opposite-signed-ball-centers.md)

## The two complete end strips at radius .905

The focal cover holds on the complete pitch interval at the larger comparison radius \(r_*=.95\). The eight groups take 68, 114, 544, 702578, 20752, 560, 64 and 64 visits with zero remaining boxes.

At positive pitch a simultaneous screw motion reduces the two longitude coordinates to \(\Delta s\in[-.18,.18]\). Include both endpoint values explicitly. At a global minimum both derivatives with respect to the periodic latitude variables vanish. For a longitude-interior minimum the derivative in \(\Delta s\) vanishes too. The checker applies this to ordinary point separation, both signs of each ordered foot-to-center distance and both orderings of opposite centers. Short intrinsic paths use the complete-extension theorem at .95. The remaining boxes use the true squared distance and its derivative inequalities.

| Latitude cells | Quadrature cells per latitude | Longitude bins | Boxes inspected | Remaining |
|---:|---:|---:|---:|---:|
| 320 | 64 | 8 | 513600 | 6832 |
| 640 | 112 | 16 | 40148 | 19 |
| 1280 | 144 | 32 | 76 | 0 |

Each unresolved interior box receives four latitude children and two longitude children. Each longitude endpoint remains fixed. The seven-condition mask passes down each unresolved comparison. Consequently the **complete terminal strip**, including its two boundary circles, is embedded, satisfies both ordered surface-normal ball inequalities at .905 and has every pair of opposite centers separated by at least 1.81. The preceding section established the same properties at the initial pose. Both terminal macro bounds therefore hold on the same surface as the full two-foot estimate. A closed completion still needs the intervening pitches, all many-foot constraints, its own initial diameter and a common full metric. [Full-width terminal replay](../scripts/r940_certify_the_full_width_terminal_normal_balls_of_the_truncated_screw.js)

Running the same checker on the **closed pitch interval \([1.55499,1.555]\)** replaces each time-dependent coefficient by its full interval enclosure before testing the spatial boxes. The three levels inspect 513600, 40300 and 88 boxes. They leave 6858, 21 and zero, respectively. Thus the complete terminal two-foot result has an explicit positive time width. The intrinsic path bound uses the same global .95 curvature price. The replay option is `--time-neighborhood`. The remaining pitch slabs have their own [all-time cover run](https://github.com/Rogerhu12/math-research-public/actions/runs/49038794144).

## The entire positive-width strip throughout every pitch

The full native calculation returned **32 of 32 closed pitch blocks, zero unresolved cases and certified time fraction one**. The same material strip \(|s|\le.09,\ w\bmod4\pi\) is embedded for every \(0\le h\le1.555\). At radius .905 every ordered point-to-normal-center distance is at least .905 and both assignments of opposite signed centers have distance at least 1.810. These statements include both longitudinal endpoints and every circle angle. The exact common first form, the initial inward-center diameter bound \(<7.225533<8(.905)\), and the two terminal marked bounds \(>2.72262647,\ >2.90471514\) belong to this same strip.

| Pitch bisection depth | Time subintervals tested | Spatial pair boxes inspected | Comparisons requiring children |
|---:|---:|---:|---:|
| 0 | 32 | 893952 | 237432 |
| 1 | 64 | 1899456 | 540479 |
| 2 | 128 | 5995664 | 1016617 |
| 3 | 256 | 2033234 | 1237405 |
| 4 | 512 | 13632096 | 667308 |
| 5 | 1024 | 1334616 | 243167 |
| 6 | 2048 | 2082760 | 860 |
| 7 | 134 | 1720 | 0 |

The last column counts surviving pair boxes with at least one remaining condition. The total visit count is **27,873,498**. The checker first reduces the simultaneous screw symmetry to \(\Delta s\in[-.18,.18]\). It includes the two fixed endpoints in addition to the longitude bins. When a pair is subdivided, both material latitude cells split and an interior longitude bin splits by the indicated integer factor. A fixed longitude endpoint remains fixed. The child inherits the mask of comparisons still unproved on the parent. Time intervals are closed outward-rounded dyadic intervals inside their coarse block. On acceptance their exact dyadic weights sum to one in each block. The .95 curvature certificate on the fully extended immersion supplies the short-intrinsic-path branch at every one of those times.

The surface has boundary. A closed completion would still have to carry the same fixed metric across the added material, satisfy all joint constraints from its interior and exterior balls including contacts with the added material, and meet the diameter test on its own initial closed image. In particular, seven pairwise tests on this strip do not suffice to construct its complement. This full-time enclosure replaces the previously open intervening-pitch test for the retained strip.

Run **49038794144**, job **150839949809**, artifact **16646117305**, ZIP SHA-256 **7bb2f96ca8861348e238d7c143983f681ca0bfaa70bafbd5b69859ad83838563**. [Pinned physical parameters](https://github.com/Rogerhu12/math-research-public/blob/7078e3f67ed02658e9ad58d545fddc0942f7f96b/topics/visible-flex-new-mechanism/computations/20261212-closed-longitudinal-ball-tests-throughout-the-truncated-screw.json) · [Native computation](https://github.com/Rogerhu12/math-research-public/actions/runs/49038794144)

An independent review matched the pinned material width, both physical radii, the original meridian and the native artifact. All 32 distinct coarse time sectors report complete coverage and zero pending boxes. On refinement the latitude and longitudinal children cover their closed parent, with the two extreme longitudinal faces kept; the two smaller time intervals inherit only still-unresolved mask bits. The visit counts sum to 27,873,498.
