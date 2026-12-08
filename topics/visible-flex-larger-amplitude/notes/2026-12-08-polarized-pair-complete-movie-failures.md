# Polarized endpoint movie attempts and the signed material branch

These computations use the one fully specified R1425 endpoint word in c3_polarized_movie_case.js, with its original six profile parameters, bracket and bending amplitude. They were completed before the R1428 exact-path obstruction. The independent interior rows are numerical diagnostics.

From computations/reverse_6b811939 run node c3_polarized_higher_case.js high, rotated, linear, arc or protected as separate commands. The earlier four-node and 17-phase run is node c3_polarized_movie_case.js. The six new pure modules and their Git blob identities are listed below. The additional parent c3_polarized_pair.js is a0af91383b8f7479ae70ad83d1bcf9d66c33d1ea. The other existing parents and their imports are resolved from the same source directory. No saved optimizer weights enter the cold commands.

| Pure source | Blob |
| --- | --- |
| c3_polarized_movie_six.js | cbe2abbb7b95a261fb494b9f7fad9223b2138924 |
| c3_polarized_midpoint.js | f6dd7c37467c4a4cf2217cbd01541b60e17ce26d |
| c3_polarized_movie_case.js | 6f6d684853c1acd287b77dbfca1cbe6389b674cc |
| c3_polarized_higher_fit.js | fd70c3cca5d1cd0258b7b058cacb2805742a5488 |
| c3_polarized_higher_geometry.js | 1354d34e7994bc17d91c5afed66fbeea3ee40530 |
| c3_polarized_higher_case.js | 758fe63ed4fac32d012d21b568e1816f0e5edfa4 |

The 14-interval seed used an 88-variable sixfold midpoint and three 154-variable threefold interior solves, with 10 and 11 Newton iterations respectively as upper bounds. The 17-phase test gave a largest relative Gram deviation of about 0.2451 and a largest sampled curvature times initial diameter of 10.4433.

The higher run first lifted the seed without changing its spline shape, then fitted the 275-variable even midpoint for up to 12 iterations. Its trained Gram deviation was 0.04625 and curvature times initial diameter about 9.806. Seven distinct 500-variable phase fits followed in the order 5, 7, 3, 1, 6, 4, 2, at u=cos(i*pi/16). Each had 58 radial divisions per source block, 28 angles and at most 10 accepted steps. The six Fourier harmonics were 3, 6, 9, 12, 15 and 18. The independent 33-phase interpolation test used 140 radial divisions and 72 angles. Maximum relative Gram error was 0.2881774543 at 11/32, and maximum curvature times the initial diameter was about 12.53927 at 5/32. The actual signed-branch diagnostic exposed a switch: at phases 8/32, 10/32, 12/32 and 14/32 the Euclidean distances between the two marked meridional section values were about 0.755, 0.719, 0.00118 and 0.00139, respectively.

The rotated midpoint used 500 angular/radial coefficients and one free south-pole height. The involution interchanges the endpoints with a rotated mirror axis, allowing a threefold midpoint. Two complete independent 14-step solves on a 64-by-32 source grid started at odd amplitudes 0.42 and 0.72. The terminal trained (Gram error, curvature times diameter) pairs were (0.05655, 9.9621) and (0.05351, 10.01664).

The protected run prescribed the signed projection of the two true marked meridional section values on their endpoint difference. Each update enforced this linear row. The four angular harmonics, 21 radial spline intervals and one free pole height gave 253 controls. For each of ten material amplitudes 0.9 through 0.0, the 64-by-28 fit allowed up to 12 iterations and was checked on 116-by-60 independent nodes with curvature multiplied by the rigorous diameter upper bound 3.8. For 0.9, 0.8, 0.7 and 0.6, the Gram errors were respectively 0.02233, 0.03834, 0.04591 and 0.05203. The curvature products were 7.54, 8.239, 9.825 and 9.803. For 0.5 through 0.0 the pairs were (0.05851,10.339), (0.06283,10.397), (0.09392,10.263), (0.06526,11.563), (0.06238,11.281) and (0.06062,11.318). All ten input stages returned naturally. The latter six optimized words failed the dense curvature check. The next input used its explicitly checked fallback where permitted.

The independent three infinitesimal fits used 14, 20 and 28 radial spline intervals and successively included harmonics through 12, 15 and 18. The normalized sup strains were 0.18293, 0.14724 and 0.10402, and RMS strains were 0.04875, 0.03979 and 0.02936. The circumferential arclength-shift test used 160 radial divisions, 84 angles, 192 integration cells per period and 17 phases. Its whole-band Gram deviation was about 0.31883.

The numerical budgets above test finite approximations. R1428 separately proves that no exact common-metric path connects these particular marked endpoints through continuous C² immersions. It uses a pointwise signature contradiction at positive curvature and does not exclude all movies with only a C⁰ relative metric tolerance.


## Complete source closure on main

All eight new sources are retained in the same directory: the pair engine and its original search/audit entry, the sixfold movie geometry and midpoint fit, the four-node movie entry, and the higher fit, geometry and entry modules. Existing parents `c3_transfer.js`, `quadfast.js` and `c3_active_cold.js` remain unchanged. The root read all eight new sources, checked their syntax and every directly required local source against the current tree, including the dynamically loaded `quadfast` source.

The independent-parameter pair search entry preserves its original first110 and second150 candidate budgets and its own earlier fixed audit word. Those earlier searches are distinct from the selected R1425 word used by the movie entry. Run `node c3_polarized_pair_case.js search` and `node c3_polarized_pair_case.js second` for those exact cold searches; the default entry keeps its original three audits at80×32,160×64,256×96. No resulting array, selected optimizer coefficients or fitted state is stored as a reproduction input.

The complete numerical return above is the executing agent's receipt. The root's new check is a source/closure review, not a claim to have rerun these long, already completed numerical budgets. The independent root certificates for the actual endpoint theorem and the exact-path obstruction remain R1425 and R1428. These failed interior diagnostic families are not a new fixed-input convergence certificate and cannot revive the excluded exact path.
