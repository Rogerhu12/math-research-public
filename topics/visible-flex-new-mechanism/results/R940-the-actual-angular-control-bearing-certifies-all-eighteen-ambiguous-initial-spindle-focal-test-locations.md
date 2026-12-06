# All eighteen selected initial focal determinants are strictly positive

For the corrected initial physical spindle with sufficient test radius (r=0.356055), directed interval arithmetic now proves strict positivity of the signed focal determinant at all eighteen locations previously selected from the unresolved cover. The weakest new lower endpoint among the sixteen newly resolved locations is 0.0016285574600997275. A separate calculation covers rectangles of positive parameter area. Eighteen point bounds alone leave the extent of each certified neighbourhood undetermined.

## Locating the interval overestimate

An earlier direct inversion of the biquintic native shoulder at eighteen locations certified two determinants and left sixteen ambiguous. Run 47629250003, job 146017719343, evaluated the stopped native donor and the frozen periodic polynomial at the same exact angular argument. It evaluated 422 frozen polynomials, 48 stopped traces and ten axis traces, with 58 distinct native inversions and 236 cache hits. Sixteen determinants remained ambiguous. At height row 184, sector 5815, the directed interval was [−0.0025040261491900933, 0.002011956255326249]. The frozen-source calculation is archived in artifact 15978324377, 2616 bytes, SHA-256 `f1dfc509999f7dd72d4b6f7a4004429a9f2a430db00ced939024366eb6a1c31f`.

The final compact Cartesian displacement of the initial spindle uses a cubic periodic angular spline. Its earlier interval evaluator retained a whole angular subcell even at a single certified physical location. For each candidate angular arc with starting unit direction `(c,s)` and given horizontal point `(x,y)`, the new evaluator encloses the angular offset from its sine, `u=(c y−s x)/hypot(x,y)`, on the positive-cosine branch. The first thirteen positive terms through degree 25 of the arcsine power series give the lower bound. Adding `u^27/(1−u²)` gives an upper bound. Both are multiplied by the actual angular scale. Directed de Casteljau evaluation of the cubic and its first two angular derivatives then encloses the displacement and its derivative controls on the resulting argument interval. The other coordinate is evaluated with the existing directed radial controls. The code propagates these enclosures through the same remaining physical maps and intersects the new determinant interval with the earlier enclosure of the same material point.

| Height row / angular sector | Earlier determinant interval | Determinant at its actual bearing |
|---|---|---|
| 180 / 1729 | [−0.000175052, 0.004572263] | [0.00399242117386, 0.00399242154674] |
| 183 / 5817 | [−0.002463106, 0.002119777] | [0.00170005109547, 0.00170005175515] |
| 184 / 5815 | [−0.002504027, 0.002011957] | [0.00162855746009, 0.00162855814807] |
| 522 / 3110 | [−0.002728021, 0.004064336] | [0.00350873221690, 0.00350878018511] |

Run 47629834207, job 146019584630, used source `3cb2785109047992c5e439c8aa2626b773a06df2` and trigger `300853faeff2eb493f3f8a24872e539029d95206`. Its 16 evaluations proved 16 positive determinants in 122.815085483 seconds including imports. Artifact 15979337466 has 8088 bytes and SHA-256 `e03b4aeb07c5e280cbae66dd53d4f6ab0c70785c847e571cde2575fb46e2a9fd`. The artifact retains each old and new determinant interval and the directed widths through every subsequent map.

The preceding cell certificate resolved 662214 subdivided rectangles. Its outstanding partition contains 391838 child rectangles and 229 parent rectangles. These cells have different sizes. The point computation above leaves that partition intact. The initial global rolling radius, time-dependent tube and simultaneous material metric condition still require separate proofs.

## Whole rectangles at the actual Cartesian bearing

The next computation used the same initial embedding and tested the signed curvature pencils at radius (0.356055) across every remaining height–angle rectangle. Within each candidate angular control segment of the last Cartesian deformation, a directed positive series bounds the actual bearing. De Casteljau evaluation and the convex hull of the cubic controls provide intersecting enclosures for the field and its required derivatives. This retains the coupling between position and the final angular spline segment throughout each rectangle.

| Partition examined | Examined | Strictly certified | Left for refinement |
|---|---:|---:|---:|
| Previous mixed-resolution remainder | 392067 | 47318 | 344749 |
| Four children of each remaining rectangle | 1378996 | 837428 | 541568 |

The certificate covers **63.07840563850455% of the incoming parameter area**. Area here is height times the fraction of one complete normal-angle turn. The exact unresolved parameter area is `3059458096862935143639827152982817913/8166776806102523123120990578362437074944`. The smallest lower endpoint on the subdivided generation was −0.06081663342089989. No cell had a negative upper bound at the sufficient radius or at the smaller radius used by the necessary test. The full initial focal bound remains open.

Run [47630502824](https://github.com/Rogerhu12/math-research-public/actions/runs/47630502824), job `146021710059`, took 1703.491851997 seconds. Its source blob is `20b3ed2f8bc6a88ec876157a052b02d0b5ffcb05`. Artifact `15980373285` has 94286 bytes and SHA-256 `90628d059ee4bd0b99482603f3e82d5116648716060147cb169e4d1ec8eea3c6`. The member `remaining-mixed-resolution-initial-focal-cells-after-physical-Cartesian-bearing.json` enumerates all 541568 unresolved rectangles for continuation.

## Half-knot inverse enclosures on five stopped native sections

[47633965382](https://github.com/Rogerhu12/math-research-public/actions/runs/47633965382), job 146032662426, uses source 8a1c2a6fbef8eec65dca1d060451884937070a22 and trigger ccd37e3cce78af00565335b19274054470a79f98. Each of the five stopped sections was evaluated at 4096 fixed physical normal angles. The updated signed errors at the original knots intersect the prior enclosures. The added half knots and the two endpoint representations of the signed forcing constrain each new open angular arc. The maximum absolute interval widths at the five stations ranged from 2.385e−11 to 1.234e−9 for the support values and from 2.393e−11 to 1.244e−9 for their angular slopes.

Of the 541568 incoming rectangles, 191 pass without subdivision. The other 541377 generate 2165508 children. The signed physical curvature tests certify 1526901 children and leave 638607 at this finer resolution. They certify 70.30134907394% of the incoming remainder measured by its actual parameter area. The exact remaining parameter area is 4845961495553969283797427857522900689 / 43556142965880123323311949751266331066368. The count of rectangles with a proved necessary violation is zero. The 638607 unresolved children still require proof. All previously certified parts refer to this same initial body.

The saved five-station tables and remaining rectangle identifiers are in artifact 15982785747, 1050534 bytes, SHA-256 614ed12a3a169031915eb376e55d17c32be76c4ad2ae25f9a751940e9a1ee592. The outer execution took 2082.617446556 seconds.
