# Twelve curvature corrections on the two middle spindles with positive sampled rolling radii

The common reference is the induced metric of the diameter-bounded, resealed initial sphere (475680). The physical input is the continuous family with coefficients in blob `67f0ba4e2a18acb4064b597508eb774232735544`. Its fourth material layer and all eight strictly positive time anchors are held as previously defined. The two changed anchors have times 0.3594361647896472 and 0.4297180823948236.

Run 47595808759, job 145912404631, accepted six successive finite spatial corrections at each of these two anchors. A correction consists of compact quadratic scalar fields along the stored spatial normal directions. A flattened core keeps a selected ordered contact pair under control. Acceptance uses all six material layouts and sixteen finite cloud-and-sign tests. The scientific driver reported 633.588899386 seconds. The artifact `15964923890` has 1,496,391,970 bytes and SHA-256 `c5c2b892149ba91817b6739f740b4f602a02d822c2d3d52beeceb54e6d10c3d0`. The accepted coefficients are `accepted-contact-safe-full-focal-j-i.npz` for j in {2,3}, i=0,...,5.

| Quantity after six accepted changes | First anchor | Second anchor |
| --- | ---: | ---: |
| Maximum absolute principal curvature over six layouts | 2.839063161 | 2.821955650 |
| Largest local relative metric error over the fourth-layer coarse and fine layouts | .189792832 | .262222736 |
| Largest signed ball penetration over sixteen sampled tests, radius .356055 | −.000002581872 | −.000009942231 |
| Fine material layout's first closed area difference, ppm | −21.577 | −310.825 |
| Fine material layout's second closed area difference, ppm | −32.641 | −444.857 |
| Fine material layout's closed polyhedral area difference, ppm | +24.866 | −310.847 |

The three area comparisons use two numerical area integrations on the physical sphere and one polyhedral area. The spread matters at a target of one part per million. These finite samples also exhibit curvature above the sufficient reciprocal radius at both anchors. Every accepted coefficient and every full spatial jet used for the last decision is retained. The common metric and the all-point rolling-ball inequalities remain open.

The configuration `computations/registered-complete-moving-spindle-with-signed-curvature-corrections-and-ordered-contact-clearance-20261206.json` restores the complete time-dependent family. Its git blob is `33bd58da6db4faefafcb5fa694bdce8d2c3bb3d1`. The adapter appends these twelve stages to the preceding continuous family using the same exact time-anchor and cap-protection conventions. The separate audit configuration compares the restored fields with the actual archived six jets and preserves both endpoints of each selected limiting ball pair.
