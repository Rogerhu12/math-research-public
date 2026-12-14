# Six true moving intervals at all five spheres share one ppm and the entire tube

**Proved by interval arithmetic.** The original [sixteen-level positions](./R940-all-five-sixteen-level-spheres-pass-one-ppm-on-the-whole-material-domain.md) $F_0,F_9,F_{18},F_{27},F_{36}$ all belong to explicitly specified affine intervals of $C^2$ embeddings. The middle position has two such intervals related by exchange. All six intervals simultaneously satisfy, at every material point and every parameter value,
$$
   (1-10^{-6})g < F^*e < (1+10^{-6})g,\qquad
            \operatorname{reach}(F)\ge .298654>.10000937D_0
$$
for **one smooth common metric** $g$ and the original diameter $D_0<2.98626$. Take the original central position $F_0$ of the first interval as initial. At every noncentral point of the last interval the marked distance exceeds $.3D_0$ and the registered image distance is positive at the same time. This result supplies explicit widths around all five positions. **Connections across the gaps remain open.** Decreasing the input widths is a search for one admissible family and supplies no convergence with the family and target frozen.

## Exact fields

Use the original two geometry files of the [tube verification](./R940-a-second-set-of-five-thick-spheres-from-sixteen-global-corrections.md), SHA-256

- 5942790f92722618220befc2fcbd3d9fac09b523be2e8bd3d369476e1827768a
- cf80568159958aa2f18aeebb2bb4ac0f736d21a25fe82d5809617f6c932f3858

Use the three new directions from [the physical contact calculation](../notes/R940-shared-physical-changes-and-a-continuous-interval-at-the-sixteen-level-ninth-position.md), [run 49232797207](https://github.com/Rogerhu12/math-research-public/actions/runs/49232797207), archive 16724918689 SHA-256 de2747f49744ef6de40b312d136d4f29b68ad3b89f706ceef3edfa9b0678122e. The file `velocity.npy` has SHA-256 43e70a86ca40c33b76615c3705e9d20a7c5e659152b88ee006ed6c63f747c718. Every binary64 entry is used as an exact dyadic rational. The approximation quality of the contact optimizer plays no role.

The new material cubic grids have 56 angular spans per quadrant. From the sorted 344 radial knots of the sixteen-level calculation take indices $0,3,6,\ldots$, include the last point and take the union with the first correction grid and original knots, giving 142 knots. Each of the three rows of the file is a vector of 23603 Cartesian spline coefficients, using the noncentral reflection operator even for the middle direction. The same radial and angular reflection rules as in the old construction give $C^2$ matching at each mirror, including the waist. The last three radial coefficients vanish. Thus on the last span each component is $\rho^3$ times a $C^2$ angular function, with zero Cartesian two-jet at the pole. Here $\rho=1-v$. No changes to the three extra scalar polar coefficients are made.

Let $V_i$ denote these fields in physical units. Use
$$
 F_i+sV_i,\quad i=0,9,18,\qquad |s|\le h=2^{-1},
$$
together with their simultaneous angular and spatial exchanges. Use the exchange of axes $x,y$ and angular reflection $\theta\mapsto\pi/2-\theta$ in the fundamental quadrant, then extend by the mirrors. This supplies the directions at $36,27$ and the second direction through $18$.

## Joint interval test

[Verification source](https://github.com/Rogerhu12/math-research-public/blob/cda82dde6b57939cb5ce5e78fcd12d1e9ab6f419/topics/visible-flex-new-mechanism/scripts/r940_interval_test_for_every_label_through_all_five_actual_spheres.py), [workflow](https://github.com/Rogerhu12/math-research-public/blob/cda82dde6b57939cb5ce5e78fcd12d1e9ab6f419/.github/workflows/physical-parallels-on-the-three-mirror-sphere.yml), [run 49233781954](https://github.com/Rogerhu12/math-research-public/actions/runs/49233781954). The workflow checks out the exact old Gram and tube programs at 5e520b72d99c135b98a11bd85e537f3fa5f49e06 and 2aa86456a8550fcd16de4db25cee884a2bc29048. It restores and verifies all three inputs. It uses the original Arb enclosures at 184 bits including the degree-14 angular Taylor coefficients, polar divisions and the terminal derivative bounds, followed by checked binary interval conversion, outward padding and de Casteljau subdivision. The velocity fields use only cubic polynomials on the common cells. Their elevation to radial degree five uses six interior evaluations with an inverted Bernstein table, just as for the existing corrections.

For any one moving field write the first form, in the regularized frame of the old test, as
$$
    G(s)=G+sL+s^2 H,\quad G=dF^TdF,\quad H=dV^TdV,\quad
                 L=dF^TdV+dV^TdF .
$$
On $[-u,u]$ its three quadratic Bernstein coefficients are
$$
         G-uL+u^2H,\qquad G-u^2H,\qquad G+uL+u^2H .
$$
At every panel the Gram test feeds the middle fixed form as reference and **all eighteen** coefficient differences from it into the old joint comparison, enlarged from five tensors to nineteen. The subtraction is polynomial before interval evaluation. For each radial Bernstein coefficient a trial correction $T$ to the reference coefficient $W$ is checked by both positive definite matrix inequalities
$$
            10^{-6}(W+T)\ \pm\ (D-T)>0
$$
for every difference coefficient $D$, including zero for the reference. The trial search uses floating point. Only the two interval diagonal bounds and the interval determinant decide acceptance. At any fixed material point the nonnegative radial and temporal Bernstein bases now give one strict comparison covering all fields. The trial target is independent of time. This gives local strict feasibility even at knots and in a Cartesian pole chart by the regular frame limits. As in the old proof, extend pointwise choices to neighborhoods, and use a smooth partition of unity and convexity to obtain one global smooth metric.

For the tube, after polar division enclose each regularized position, first and second derivative row by its value at the center plus $[-u,u]$ times its velocity coefficient. Enclose the Gram rows using the quadratic formula, with interval multiplication for the squared time. Use both oriented curvature tests, immersion, positive height derivative and cylindrical support of the [tube argument](./R940-five-one-ppm-spheres-with-a-simultaneous-tenth-diameter-normal-tube.md). In particular the unscaled rolling radius is divided by the common scale before testing, and the larger endpoint of $\rho$ is at the left of every radial block. At the poles the old polar heights and leading terms are unchanged. These are the hypotheses of the [cylindrical criterion](./R940-a-cylindrical-radial-test-for-the-full-normal-tube-without-horizontal-convexity-or-a-bound-on-K-over-c.md) on every pose. No moving position diameter bound is needed, since the center of the first segment is unchanged.

The angular partition uses the common refinement of 1260 angular spans, the sixteen angular corrections and 56 additional spans on the half quadrant. All endpoints are represented using units $\pi/(2\cdot383040)$. Every panel includes three original and three reflected fields simultaneously. The other half follows by the exchanges. A local check first attempts $u=1/2$, then, only if necessary, tests $1/4,1/8,1/16,1/32$. The single final width $h$ uses the largest successful exponent required anywhere. At a panel which passed for a larger $u$, restriction preserves both the Gram and the tube conclusions with the same comparison. No angle-dependent duration is used.

## Reproduction counts

The original jobs suffered runner interruptions. The [recovery workflow](https://github.com/Rogerhu12/math-research-public/blob/48661003f1817d7b4fdfb8d7a4c7e6eb6c55ee1d/.github/workflows/recover-six-moving-intervals.yml) pins the same verifier and inputs, changing only ranges and reporting for smaller jobs. One row uses the completed prefix of the interrupted second original job, as detailed below. All other rows are completed scans with archived reports. There were 954 angular intervals on the half quadrant, 343 radial spans and 327222 initial panels. Every Gram panel and each of its six tube comparisons passed with zero unresolved panels. The totals of accepted subtests across the scans are 378049 and 5746868 respectively. The two depth entries in each column are the largest additional radial and angular depths.

| Angular indices | Job | Metric leaves | Depths | Tube leaves | Depths |
|---|---:|---:|---:|---:|---:|
| [0,80) | [151540272435](https://github.com/Rogerhu12/math-research-public/actions/runs/49256758462/job/151540272435) | 31673 | 5, 9 | 566875 | 10, 5 |
| [80,160) | [151540272595](https://github.com/Rogerhu12/math-research-public/actions/runs/49256758462/job/151540272595) | 35049 | 5, 5 | 1135061 | 9, 3 |
| [160,239) | [151540272167](https://github.com/Rogerhu12/math-research-public/actions/runs/49256758462/job/151540272167) | 34960 | 4, 5 | 990800 | 8, 3 |
| [239,318) | [151540272865](https://github.com/Rogerhu12/math-research-public/actions/runs/49256758462/job/151540272865) | 35100 | 4, 4 | 717041 | 8, 3 |
| [318,578) | [151463650079](https://github.com/Rogerhu12/math-research-public/actions/runs/49233781954/job/151463650079) | 102539 | 6, 5 | 1310012 | 8, 3 |
| [578,636) | [151500128460](https://github.com/Rogerhu12/math-research-public/actions/runs/49244866159/job/151500128460) | 21308 | 3, 2 | 151823 | 6, 1 |
| [636,795) | [151489363714](https://github.com/Rogerhu12/math-research-public/actions/runs/49241649864/job/151489363714) | 59394 | 6, 3 | 413794 | 6, 1 |
| [795,954) | [151489363113](https://github.com/Rogerhu12/math-research-public/actions/runs/49241649864/job/151489363113) | 58026 | 7, 3 | 461462 | 6, 1 |

- Run 49256758462, job 151540272435, commit d531dbbebd9df7d29ad1f726b6061e39e0121f80, archive 16737378058 SHA-256 f4d5b5265b156d7c965f87ac5525e0b79d53cd7e731968038f71d4ce2646723f, certificate.json SHA-256 415d45aa405388f69282b63f02fa78cbb29fb7d89271ec23ce1b2c9416e2fc69.
- Run 49256758462, job 151540272595, commit d531dbbebd9df7d29ad1f726b6061e39e0121f80, archive 16735759947 SHA-256 3494d2fed407831f8e5e2847539fd6c2a6dbc8fe77dee9356a4b569a23c3500a, certificate.json SHA-256 bdd688bed435ffb1f2d62d68e2cb854aeaefedb3b9c77e30abb9a3d35c147556.
- Run 49256758462, job 151540272167, commit d531dbbebd9df7d29ad1f726b6061e39e0121f80, archive 16737948240 SHA-256 aada94f2288f49563bd52b3cf32e10326f710437cc6577806f397a21f366ce00, certificate.json SHA-256 92cbab545f8b5880ec1331b0e1e8d2bb3af25c2c0a6db2d9373ef0bc4941944f.
- Run 49256758462, job 151540272865, commit d531dbbebd9df7d29ad1f726b6061e39e0121f80, archive 16738989183 SHA-256 ec4dcc68537ebbd52231f8c8f64f0f0d42918ffdb5f5723438e583d22921be9d, certificate.json SHA-256 d1a5ef8a6ee3c817716e90a8d3aab62b752bbabb99de28595131e4b464581b78.
- Run 49244866159, job 151500128460, commit c9403e5435cb364d944ded3a3d67611c26f22021, archive 16732705154 SHA-256 31dac3a6252436a5e35ac47d0f5a07ed3a433b2fd0c277b00508ef247b1b0b5a, certificate.json SHA-256 dbaf428e4bfdfd70d49a6676972113931141c0b7d78e9357e37efcc686b5792e.
- Run 49241649864, job 151489363714, commit 48661003f1817d7b4fdfb8d7a4c7e6eb6c55ee1d, archive 16732308023 SHA-256 704cecdc59c8f36fae0098f28fec0fd0d4f5a23f56d51b5960f95c206cec182a, certificate.json SHA-256 4ae69ee25470da58a448ca2929696c30817f0aab91b69b0f667a456a78c5ce4a.
- Run 49241649864, job 151489363113, commit 48661003f1817d7b4fdfb8d7a4c7e6eb6c55ee1d, archive 16735612237 SHA-256 e3b8944afc8a4ef23f89e383b4f2975d1f5e506aff884c2bd765c03fafcfaa20, certificate.json SHA-256 e8b1710878982246a1c00c848864e34b3db78037ada69be714fba0cd71711f0b.

For indices $[318,578)$ the evidence comes from [job 151463650079](https://github.com/Rogerhu12/math-research-public/actions/runs/49233781954/job/151463650079) at cda82dde6b57939cb5ce5e78fcd12d1e9ab6f419. The shutdown occurred after the four TRACE entries below. Each entry is printed **after** all 343 radial spans of the indicated angular interval have been checked. Worker $k$ takes $318+k,322+k,\ldots,574+k$, exactly 65 angular intervals. The failure count is cumulative. Together these entries cover all 260 angular intervals, and nothing after them is assumed from that job.

| Worker | Last index | Gram panels at exponent 1 | Tube tests at exponent 1 | Unresolved | Metric leaves | Tube leaves |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 574 | 22295 | 133770 | 0 | 25773 | 329146 |
| 1 | 575 | 22295 | 133770 | 0 | 25970 | 341621 |
| 2 | 576 | 22295 | 133770 | 0 | 25293 | 316602 |
| 3 | 577 | 22295 | 133770 | 0 | 25503 | 322643 |


The counts by first successful local exponent are

| Exponent | Gram panels | Tube comparisons |
|---:|---:|---:|
| 1 | 327222 | 1963332 |

## Retaining the actual displacement

By the [independent exact intercept calculation](./R940-the-actual-intercept-velocities-move-both-axes-of-all-five-segments.md) each raw horizontal intercept-difference speed is within $10^{-16}$ of the following number in physical units. The table gives conservative lower bounds for the full variation in that intercept difference on the now fixed segments.

| Independent center | Raw speed | Full variation greater than |
|---:|---:|---:|
| 0 | 8e-6 | 0.000007999000000 |
| 9 | 30e-6 | 0.000029999000000 |
| 18 | 40e-6 | 0.000039999000000 |

The first and last segments have disjoint first and second axial ranges within each segment, with both intercept velocities nonzero. Consequently the registered image distance between any two parameters of either segment is bounded below by a positive constant times their difference, by [the two-axis theorem](./R940-two-moving-axes-give-a-uniform-image-distance-on-the-whole-interval.md). The center of the last segment is congruent to the initial image. At every noncentral parameter of the last segment the registered image distance from the original initial surface is therefore positive and the marked distance is greater than $.89644773>.3D_0$. No artificial scaling is used.

The intervals still have to be connected across the gaps. The result does not bound the error on such connections and does not show decay under spatial or temporal refinement with these inputs frozen.
