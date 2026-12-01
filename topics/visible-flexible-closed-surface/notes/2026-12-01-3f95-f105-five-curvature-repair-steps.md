# Five complete outer-wall curvature corrections on the fixed b11c metric

Starting from the actual closed f105 return `17ff3fa312de03b08860ea84d8565be47effcd031951ea97939edacdc0da5472`, a single physical displacement on the two connected outer walls crosses their common equator. It vanishes through its second jet at both retained cuffs. There are 38 nonuniform meridian spans, 17 real angular basis functions, six cubic temporal basis functions and three world coordinates, giving 11,322 coefficients. The position includes every coefficient through the entire parameter interval. Its full material metric remains `b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db`.

The 18-time fit used 221,742 complete derivative samples. At each of five iterations 234 physical contact rows entered the pricing problem. They cover both signs of the generalized metric and principal-curvature eigenvalues and the retained positive-Gaussian-curvature orientation. On each candidate the actual nonlinear metrics, principal curvatures, orientation shortfall, and finite material witness were measured again. The merit combined the curvature excess with the orientation shortfall. The fixed Gram guard was 0.0107352699167.

| Accepted step | Relative Gram maximum | Absolute principal curvature | Orientation shortfall |
| --- | ---: | ---: | ---: |
| Parent | .0092545430 | 2.80066981 | .08020249 |
| 1 | .0093204074 | 2.78639388 | .07707810 |
| 2 | .0093167724 | 2.78070268 | .07515769 |
| 3 | .0092960851 | 2.77647355 | .07302213 |
| 4 | .0093224306 | 2.77180724 | .07037842 |
| 5 | .0094477665 | 2.76035332 | .06190061 |

The final physical field is `c4631de35de4249dc6db3e975b241b938cee4a22079452fab5cb9b87a9351455`, and the control archive SHA-256 is `6eeeaf9460d5d3826cce5c015b9ae47f6e2f38d4f1c222202a0402d5ca6acfa1`. The finite material lower estimate was .18577545194. The decrease in sampled curvature came with an increase in the measured metric peak. The shortfall remains positive. A full continuous normal tube and Gram estimate have yet to be obtained for this new field. The 8276 circle registration belongs to a separate descendant of 17ff.

The defining source is `3f95_strong_waist_return_curvature_repair.py` (SHA-256 `1d5f2ac20cdb332e201e949618bc405b370a949c4a1dbc71ad9895c14bc97ca3`). The low-memory `3f95_strong_waist_return_small_edge.py` streams the full f105 coefficient member, verifies the literal archive and the incoming clamp, and retains the only two radial knot rows needed for this outer solve. Its positional inputs in order are the f105 wing, the 7ea exterior, a new control output, the per-phase evaluation cache directory, and the two previous return archives beginning bacd02ce and c188ef50. The optional phase argument prepares one fixed time at a time. The actual five-step run used the standard coupled command. The separate observer reuses only two inner chart records whose positions and spatial derivatives are identically the previous field, and evaluates the other four charts on the independent original 19-time grid.
