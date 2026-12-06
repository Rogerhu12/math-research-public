# Curvature on every measured contact transition

The continuous physical family is defined by configuration `3a153db089c398311cd9c44112db3901dfd3af3c` and evaluator `63645934e2fdf9b36d811b51d84c7716604af238`. The initial surface and its induced reference metric are fixed. The preceding two-neighborhood computation is recorded in [the paired-contact report](R940-inverting-the-two-actual-contact-neighborhoods-reveals-larger-spindle-curvatures-and-joint-physical-endpoint-maps-reduce-them.md).

Run 47634830251, job 146035432613, used scientific source `0fdcef0a0c33e1f46c9be7cd083e8a59123b9c66`, configuration `3a2ce32a1a39d657bd2ad1d78e9e1e1543546056`, and trigger `da9395481859f04128a842084941ae645657b245`. Elapsed execution including import was 399.438503940 seconds. Artifact 15980959560 contains 28134469 bytes, SHA-256 `b35d00e8a999d22fbef4eeb07c05c5ac717106603048e6600a74a978c9f69ba4`.

At each active translation, rotation, or dilation the incident surface was evaluated after all preceding fields. A tangent-plane section proposed source parameters near successive ellipsoidal radii. A second evaluation corrected the shell radius using the true material tangent and the physical ellipsoid. A periodic independent grid, the previously saved inverse neighborhoods, and the new source points were retained separately. A hit is a material point within 0.025 of the requested normalized radius.

| Anchor | Operators hit | First proposals | Corrected proposals | Unique full comparison points | Minimum hits per operator | Signed principal curvature range |
|---|---:|---:|---:|---:|---:|---:|
| 3 | 103 of 103 | 30,456 | 18,220 | 64,458 | 162 | [−3.8388739045, 4.7387210475] |
| 8 | 41 of 41 | 13,284 | 8,558 | 43,728 | 278 | [−2.9869591747, 3.3610788689] |

Fourteen spatially separated witnesses per anchor were traced through the parent evaluators at their original bare material coordinates. At anchor 3 the largest sampled positive curvature occurs at approximately `(0.185857826182, 5.95214978538)`. It was 4.7348202911 before the 103 late contact operations and 4.7387210475 afterwards. On these same fourteen points the upper extreme moved from 2.5459006881 to 4.8019672479 inside the older eight two-dimensional graph evaluator `20c477b2021e50dddfb862dfeea7b6720781d47c`. Another older block, `d3802de602c19885608ce4bf465a26debdfd8ce0`, moved the fourteen-point lower extreme from −2.8841135065 to −3.6685959673. These extrema summarize a common set of fourteen material points. The complete pointwise history in the artifact distinguishes changes of the maximizing point.

At anchor 8 the largest measured positive curvature occurs at approximately `(0.067639570607, 1.370355142439)`. At that same point the two principal curvatures changed from (0.5342224407, 2.9098978543) to (0.8363146751, 3.3610788689) across the 41 recent operators. The maximum absolute difference in the independent witness replay was 3.157e−10 at anchor 3 and 1.948e−12 at anchor 8. Both anchors still exceed the curvature allowed by the proved initial diameter lower bound.

The artifact retains both corrected and uncorrected true six-jets, their incident six-jets, the material coordinates, all 28 histories, and a rational bound for the first and second spatial derivatives on each of 16 shells of every individual map. The curvature ranges in the table are measured extrema. Bounds on an individual ambient map still require the original surface jets and the preceding maps to prove a curvature bound on the continuous surface.
