# A different receiver: a nonplanar material waist

Instead of the fourfold **metric** in [R1597](../results/R1597-the-diagonal-mirror-obstruction-on-a-full-fourfold-metric.md) or the horizontal material mirror of [R1592](../results/R1592-whole-waist-and-collar-exclusions-for-twelve-physical-metrics.md), here one varies the rotational metric in the design and seeks a true finite receiver with a **spatial** seam. The intended quarter rotation combined with a horizontal reflection takes north to south. The intended label witness is alternating height, cf. [R1364](../results/R1364-exact-six-mark-displacement-of-a-mixed-spatial-waist.md). These are static receiver searches. Varying the meridian during the design does not give a common-metric film.

Use the rim test of R940, *A quarter turn admits a nonplanar joining curve*. In the inverse curvature mass variables in the [physical search](2026-12-10-r1592-whole-waist-and-free-receivers.md), the angular, mixed and meridional curvatures in the orthonormal frame are
$$
 \chi/p,\qquad \chi y/p,\qquad \chi(\lambda p+y^2/p).
$$
On the rim keep only multiples of four in the cosine series for $p$ and only indices $4j+2$ in the sine series for $y$. The material angle derivative with respect to the mass angle is $p/\bar p$; when positive it carries each quarter interval to a quarter interval. Thus the two normal curvatures are quarter periodic and the mixed entry is quarter antiperiodic in the true material angles too. The nonlinear control $W$ is the waist sine-two coefficient of $y$.

From the pole develop the two vertical mirror meridians in physical arclength with
$$
 \beta'=\chi\lambda p,\qquad R'=\cos\beta,\qquad Z'=\sin\beta,
 \qquad (\beta,R,Z)(0)=(0,0,0),
$$
where $Z$ is downward distance. The diagnostic $\Delta$ is the absolute difference of terminal depths. Check terminal radius difference and the sum of terminal angles minus $\pi$ separately. Center the depths at their terminal average and put $D_a$ equal to twice the largest norm sampled along either developed meridian. This is a design scale only; neither a complete diameter bound nor an audit of the whole position map is inferred from it.

## Original budgets

Python 3.12, numpy 2.2.6, scipy 1.15.3. [Initial designs](../scripts/r1597/inputs.py), SPATIAL_COST 0–5, five seeds each with three successive allocations (90 returns), prepare the odd mode-two shooting branch. [Nonlinear problem](../scripts/r1597/receiver.py), ROTATORY_DISK 0–5, takes the corresponding parent archive as parent.zip, in order seeds 2,0,3,3,3,2 at allocation 11. To use locally regenerated archives, replace the transport byte counts and ZIP checksums in the receiver. Both the full angular equations and the physical meridians enter the design. The direct attempts start at $W=.021$. Words 2 and 5 failed that first Newton correction. The others advanced through $J=8,12,16$; the last saved designs and their separate finer radial and angular checks follow. The error column is the larger pointwise defect of the two first order mass equations, not a Gram error.

|word|$W$|$\Delta$|$D_a$|$\Delta/D_a$|radius mismatch|angle mismatch|held error|held min p|held max curvature magnitude|
|---|---|---|---|---|---|---|---|---|---|
|0|0.686119|0.241193|2.63396|0.0915705|0.000287919|-0.000839372|1.74044|0.150250|8.41505|
|1|0.707385|0.246196|2.66605|0.0923446|-0.00305677|0.00588871|11.7689|-0.0922552|472.695|
|3|0.737203|0.263164|2.75531|0.0955116|0.00362653|-0.00238951|11.4049|-0.162266|10945.9|
|4|0.739808|0.261681|2.72880|0.0958959|-0.00231477|0.00177792|9.14674|0.0256240|45.2873|

Two held grids already see negative inverse curvature. Even word 0 with positive sampled inverse curvature has large equation defect, poor height gain and excessive curvature cost. None gives a valid closed receiver. Failure of this allocation is not a general bound on other nonplanar solutions.

## External numerical data

Run 48558974395; words in increasing order.

search.json (SHA-256):

- 0: aa97216083099351a3fdff63e95254f709631410502f50ed89b7e13e5a1d1028
- 1: 02b9c4c3cb6d249cd70c20c56a8f9872b86f0f3687c6b1d9eae1c2c8dd8e9a21
- 2: 227d4b4876d08251da1cfc3c932d538cd78c4b29628ac98b535259e3e6210b77
- 3: e40b17929d6d4b8f03e346c6b2f4cdc4bebae96a371bb4650e93abf5487bd905
- 4: 904ed15a2c25fbe45602a690d7e1b7c3095cf72b9f016abfec003dee929cc996
- 5: 76583c281d2720ab9399cbcbea5b7428a8559fe27afcb6a3fbfa7d156fac9932

selected.npz (SHA-256):

- 0: 650ee117324970e57990522ef0a3df73ff61426fc670e44e641b7962d3ac58c9
- 1: 483058f4f94ee53d15bd1d2858a68784b594d6177d2c37a6fdb591683401e96f
- 2: 6db55763c63155508922e4cc8895b7d2c100cb12c77605c51c224c5746d920b1
- 3: 934bf778341ee0462fc2e2ec96a6c294a52d84a39558a630a15f27b7d460ca3a
- 4: 608b4145c5f0625b791abb22be8c48931edc3bae4f21b5f260922ffa2c1d8664
- 5: 2a69780a167d30f4a7244ed5feca12c939599b17533d19a12239d2a71e34854e

Run 48559697395; words in increasing order.

design.json (SHA-256):

- 0: 7a1334ac4bd074adb92dd85ca2bd3edd3281eb3617447620d4df598dc67687e9
- 1: 42c0ddccfc1cd73691ff954bcba37aaeaf65aa3fe025899a75b60cd8d5b2ede2
- 2: no output
- 3: 4b44ef95a68d88feda3c61d5954f35a4c5d7638ee7de34ce9ffc486c93bbb89b
- 4: 7095e25332860aa5ad7d0e7d35b08aa22007ba1a068ce8e387d25be7e448d6c0
- 5: no output

design.npz (SHA-256):

- 0: 48fea62f7fa00ef328ebbed80814af14a26ee76bb9b1ac0b59dae8843c39efb5
- 1: 011c0abac4a339141c1674fb8122e34a10df59b0e1b78f4843f5df2e9fa9fb24
- 2: no output
- 3: e533f9e5b7638f8f15784cb05ef46d3bf92a4191a9a2c1f36fac1d9eb2c7e830
- 4: 5ab4028b3b20151eba5c678e7624484bc43009a4e175ee46d666ee5d19bf4b2a
- 5: no output

