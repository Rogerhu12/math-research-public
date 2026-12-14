# Whole-disk trials on the moving spindle and its true initial metric

The material coordinates are the longitude (s) and latitude (v). The fixed data contain the equatorial marks (s=\pm\arccos(-.157)), and the last true spindle coefficient is .66. The comparison tensor is free in the first position trials and is induced by the fitted actual initial radial sphere in the radial trials. The evaluation covers the entire returning disk and both poles. The numbers below are independent finer-grid diagnostics, not interval upper bounds. None reaches the common-metric threshold.

| Physical or scalar trial | Source commit and native run | Finer-grid observation at full time range |
|---|---|---|
| Two physical position functions and two material coordinates, congruent polar caps | `30e088b0af49`, 49285939105 | Best of the two final branches has maximum sampled relative Gram error .64974. |
| Three Cartesian physical components throughout the polar caps, inclined patch through `v=1.025` | `1bed69aaa2de`, 49286844682 | A final branch has .40216 sampled Gram error. |
| Three Cartesian components, continuation with the hard patch terminating at `v=.64` | `48b82e4d1572`, 49287577993 | .32380 sampled Gram error and focal ratio 5.646 in the moderate branch. Both equatorial marks remain hard. |
| One physical radial scale and a full sphere of varying directions, compared with the actual initial radial metric | `bb38fe66ad03`, 49288200971 | .68123 and .44130 sampled Gram error for hard heights 1.025 and .64. |
| Squared-radius scalar, free initial radial field, positive angular metric at the checked points | `4a7c30ca0d64`, 49289475952 | At the final time, weighted RMS 2.38037 (full inclined height), .856637 (height .64). The least checked squared supports there were .25692 and .31568. The denominator in these two quoted RMS values is the actual one. |

The required scalar RMS is at most (5.8\times10^{-7}) throughout the continuous movie by the [whole-sphere recovery estimate](../results/R940-an-RMS-squared-radius-test-without-antipodal-symmetry-recovers-the-whole-physical-spindle-sphere.md). The global metric estimate uses a single original metric. The actual curvature and volume of the reconstructed physical embeddings have separate tests in that result. The candidate values above do not certify a positive error floor.