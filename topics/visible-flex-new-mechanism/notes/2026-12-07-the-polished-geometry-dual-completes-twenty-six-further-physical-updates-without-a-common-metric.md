# The polished geometry dual completes twenty-six further physical updates

The original continuation [47797963016](https://github.com/Rogerhu12/math-research-public/actions/runs/47797963016), job 146556410100, completed in 1423.14857072 seconds. It resumed the saved four-update independent-time field, retained every completed material-map state and derivative audit, and performed **26 new accepted physical updates** with 1,627 Krylov iterations. It did not repeat the previous eleven nine-control updates or the previous four independent-time updates.

The small nonnegative geometry dual was resolved by direct support Gram solves and nonnegative coordinate minimizations. All 26 accepted directions passed the original raw linear inequalities with maximum positive violation zero. Each accepted state also passed the reconstructed nonlinear work and held geometry gates.

| Quantity on all 5,008 held points and 65 actual times | Before this continuation | Final retained state |
| --- | ---: | ---: |
| Maximum relative Gram error against the differentiated current mean | 1.8445933674452695 | 1.7772081454201794 |
| Relative Gram RMS | 0.2848211054998047 | 0.2758555069198358 |
| Maximum absolute principal curvature | 2.309188456173788 | 2.309461957369666 |
| Initial point diameter | 4.298964944309163 | 4.283089599511132 |
| Initial inside-ball diameter | 4.300296750917977 | 4.284319741011314 |
| Intermediate marker departure from the seed | 0.054852274680427894 | 0.07541847442246292 |

The work set grew from 1,617 to 1,625 points through three genuinely new held-point refinements: [3480,3604]; [1298,2724,3805]; [1211,2432,3406]. The final rejected direction remained feasible on that work set, but every registered step fraction violated held curvature. At fraction 1/256 the dimensionless held violation was 0.00006083714494620196. The registered three-refinement budget had been used. This is a finite search stopping condition, not a proof of an empty feasible tangent cone or an impossible family.

The initial and final eight marker positions remained fixed during this entire run. The current mean metric is still variable, the Gram error is far above one ppm, and the calculation supplies neither a continuous reach certificate nor an unmarked-motion proof.

## Preserved original data

Source commit 36261a8de7475247f7f3594c716db41f9964aece, blob b1947549bc28236168e80b55c81e4a87f8d9f8b8. The unique triggering configuration is commit 56b3707910dd4ab79e78099ac118c45e3385d910, blob 53a0b39fc301307e178343b90c69e9c0325a6f2a.

Artifact **16051458757**, **70,216,862 bytes**, SHA-256 **965f3efbc90918a9250b7a0d2b96008affc4da7ef0818ae0d4ed34ecae589b88**, contains the final actual field, every accepted update and rejected trial, the reused audit, and the original receipt. The retained final member is `final-actual-independent-time-family.npz`; its companion history is `actual-independent-time-constrained-steps.json`. No accepted physical update needs to be reconstructed.

The [machine-readable original result](../computations/20261207-original-polished-geometry-dual-family-result.json) records the exact held values, added point identities and the final line search. The next formulation removes the sixteen fixed endpoint positions and instead constrains two global weighted orthogonal Procrustes minima. That changes the admissible family while retaining this actual field as its starting state.
