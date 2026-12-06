# The first receiving cylinder can be removed from the oblique meridian candidate

Use the [radius-two oblique sector and prescribed heading paths](R940-two-complete-fixed-length-mirror-meridians-and-one-separated-positively-curved-round-disk-exist-through-the-entire-translation-disk-motion.md). Retain the two material translation disks, their common rectifying annulus, the complete round sector, and the four top, bottom and side meridians. There is no additional receiving cylinder in this candidate. Cross-comparisons between retained old components inherit their earlier proofs.

At \(\lambda=1\), in each meridian plane take the two specified spare dwell lengths and solve for the remaining three in the exact columns \((1,\cos h_i,\sin h_i)\). The associated matrix is invertible. The corrected dwell lengths and the signed-center clearance are positive. To extend this particular initial choice in phase, solve the same three-column system with the same two spare lengths in its relative neighborhood. Join the resulting durations to the already constructed continuous section by a continuous cutoff equal to one near the initial phase. At each phase the two points being combined solve the same three exact affine equations. The positivity and signed-center clearance inequalities are themselves affine in the dwell durations. The combined solution retains the endpoint, common meridian lengths, and the stated inequalities. The common normalized material arclength coordinates give continuity in the spatial \(C^2\) topology.

For each smooth turn and each straight dwell the initial calculation encloses the true point at the midpoint of every normalized subinterval. Arclength bounds its distance from every other point of that subinterval by half its physical length. The resulting boxes are compared in both positive meridian planes and with the reflected halves, the complete original disk and sleeve, the three full helical pieces, and the full spherical sector. The independent receiver appears only in a separate discarded-placement diagnostic. No pair containing it is used in the new diameter witness or in the new visibility lower bound.

At \(\lambda=.02\), the two opposite true side points of the original outer rim are separated by twice its true side ordinate. This lower bound for the terminal diameter is independent of any new cap interior. For compact sets \(A,B\) and every Euclidean isometry \(Q\), \(|\operatorname{diam}A-\operatorname{diam}B|\le2d_H(QA,B)\); this gives the stated lower bound for the unmarked displacement of the currently specified pieces. It gives the same lower bound for a completed surface if the additional initial pieces satisfy the same initial diameter budget. The original four material points on the translation disks and their reflected copies provide their earlier marked lower bound independently of any receiver.

The outer spherical sector and wires specify an incomplete cap. Attaching two disks along disjoint closed intervals on one boundary of the rectifying annulus leaves two boundary circles. The projected cap would fill the entire width-\(.15\) rim; another circle consisting of the two complementary disk arcs and unused return arcs remains. Future completions must verify their own initial diameter, all signed rolling balls and one common metric on the added surface.

The directed endpoint and distance calculations yield
\[
9.3685961062 < D_0\le9.9047031,\qquad D_1>11.0626302442,
\qquad \delta_E>.5789635721.
\]
The four unchanged hard material points give \(\delta_{\rm mat}>2.982138\), hence \(\delta_{\rm mat}-.3D_0>.01072706\). A sufficient rolling radius for this diameter budget is .991. With the independent receiver restored in its old placement, the new directed estimate gives \(D_0>10.93611951\).

| Initial pair | Directed distance upper bound |
|---|---:|
| Original disks to complete top or side rail | 9.590079 / 9.794989 |
| Original hard sleeve to top or side rail | 8.942719 / 8.602073 |
| Whole sector to either rail | 7.219827 |
| Opposite top, perpendicular, opposite side rails | 9.398918 / 7.188673 / 7.014984 |
| Three entire helical sections to top rail | 8.573119 / 8.724179 / 7.087910 |
| Three entire helical sections to side rail | 7.489729 / 8.005202 / 7.276980 |

The exact pointwise bounds for the original pieces and round sector carry over from the earlier proof. The new estimates use 290 top subarcs and 240 side subarcs. For a signed-coordinate interval containing zero, its square is enclosed by squaring the nonnegative lower and upper bounds on the absolute value. The initial upper bound remains the earlier conservative upper bound after all new pairs are checked.

## Reproduction

- Initial exact duration solutions, full proof source [r940_certify_the_entire_initial_diameter_and_the_terminal_unmarked_displacement_of_the_four_complete_oblique_cap_meridians_after_removing_the_separate_receiver.py](../scripts/r940_certify_the_entire_initial_diameter_and_the_terminal_unmarked_displacement_of_the_four_complete_oblique_cap_meridians_after_removing_the_separate_receiver.py), blob 9449365de72a6483bc1233c33d5a692d33eb05e1, configuration 5deee435cfeda683c2fab35451cc1b5f2de2c60b. Run 47698238716, job 146236052768. It computed the two strict initial solutions and their clearance bounds before encountering an indeterminate interval power at zero during a distance comparison.
- [Remaining directed distance comparisons](../scripts/r940_complete_the_receiver_free_oblique_meridian_diameter_from_the_two_saved_duration_enclosures_with_directed_squares_at_zero.py), source 0941b2cacafce1654b7c1c99630d7f16bd492305, configuration 7ca5f8f99013305c16cb1028151910cb71b1f210, trigger 673a2a71bf79b3811be72db5245b204291061b12. Run 47698427208, job 146236649467, 5.651856041 s including import, artifact 16007724625, 7,087 bytes, SHA-256 cde2f87d0ee3c0e81f8a8b98ef30c708e97149597aa2f1b8fdf565bc9fb69f45. It restores the two proven duration enclosures and forms no new endpoint system.
