# Continuous angular subdivision on the remaining 241 rim rectangles

On the same fixed smooth nonreal initial sphere, a nested angular calculation resolves 113 further original rectangles for the hard-disk length test. There are 128 original rectangles containing 25,071 undecided final subrectangles. The finest subrectangles have angular half-width one turn divided by 32,768 in each material label.

## Continuous control

Start with the [twelve complementary-cap potentials](R940-twelve-independently-verified-volume-potentials-leave-241-continuous-rim-pair-cells-on-the-smooth-nonreal-cap.md) and the two preceding potentials. Split each remaining original rectangle into sixteen congruent rectangles. Enclose the true rim positions at each new center by linearly interpolating the original registered positions, adding the actual angular second-derivative remainder and all coordinate rounding errors. Check that each resulting endpoint ball lies inside the allocated volume complex. Evaluate each integer potential with exact barycentric weights. Correct its values with its full three-dimensional slope bound at the uncertain endpoints.

For the moving end labels at every refined center, use all 129 registered common phase shifts and the uniform second-derivative chord envelope between adjacent phases. The change of either label within its cell costs at most its boundary arclength, on the free initial cap and in the moving chord estimate. All angular constants use the rational upper bound π < 355/113.

| Subdivision | Tested subrectangles | Certified in this round | Undecided | Distinct unresolved original rectangles |
| --- | ---: | ---: | ---: | ---: |
| Four intervals per angular coordinate | 3,856 | 1,854 | 2,002 | 149 |
| Four further intervals per coordinate on the unresolved subrectangles | 32,032 | 6,961 | 25,071 | 128 |

At the finer stage the largest uncovered distance budget was 373,757 lattice units or less than 0.05704 in world length. This is a gap between a lower certificate and an upper certificate. No violating curve follows from it.

## Reproduction

The new program is `scripts/r940_refine_only_the_unresolved_material_rim_rectangles_and_certify_the_true_free_cap_prices_through_all_phases.py`, blob `cf5b4aae5afd47f264aa8afaf1bfee7f93f8d0fc`; config blob `20d9d94d3774d824904d27aee4d136e9ddd82b17`. Actions run **47780764682**, job **146498910839**, attempt 1, trigger `dd5a3f921d8ec8a1c38eb7f0bc46b20c6d90a497`. Scientific time 2.191807695 s. Artifact **16042636065**, 258,341 bytes, SHA-256 `09a66de2bfcc1371af4ad988a69421bf2a78da93886a6d6f18e51ced2cd8e6bf`, contains every refined label pair with both directed prices and its status.
