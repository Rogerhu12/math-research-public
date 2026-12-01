# Twelve coupled wall corrections on the registered moving annulus

The reference is `b11c4e1a0ca9513c389399c3e9faf554dd618ed09c8dbaa8ca9eb32c718d78db`. The full six-chart parent is `17ff3fa312de03b08860ea84d8565be47effcd031951ea97939edacdc0da5472`. Its five curvature repairs give physical `c4631de35de4249dc6db3e975b241b938cee4a22079452fab5cb9b87a9351455`, from archive `6eeeaf9460d5d3826cce5c015b9ae47f6e2f38d4f1c222202a0402d5ca6acfa1`. All fields here use the literal six spline time controls, eight angular frequencies, all three world components and 38 nonuniform meridian spans. The reference and the original R449 cuff motion are common.

The independent C463 observation completed all 114 chart-phase records. The two unchanged charts reuse their original SHA-bound records and the other four were evaluated anew. At 3,191,886 actual points the maximum relative Gram error was 0.00946339872190045, on chart 5 near the equator at the final phase. The maximum absolute principal curvature was 2.761835893786582. The minimum principal curvature with the orientation selected on the positive-target-curvature region was −0.1019488240. The maximum curvature margin deficit was 0.1022683981. A separate rational calculation evaluates the two endpoint displacement splines at each material witness by exact de Boor recursion and encloses the sines and cosines. The resulting absolute lower bound for material displacement after arbitrary Euclidean registration is 0.185771608606075.

The exchange starts with all coefficients of C463. It retains 221,742 earlier samples and adds 17,622 sites in 19 temporal slices around observed extrema of curvature, Gram and signed branch. The 37 slice objects include coincident temporal endpoints on different spatial sets. The site radii are measured in normalized meridian arclength. The provisional maximum Gram budget is 0.010735269916733549. The 405 signed curvature, branch and metric rows are recomputed on the current nonzero position at every step. The bound on the provisional budget and the measured curvature/branch merit determine acceptance. The code saves each accepted literal field and its SHA before replacing its current checkpoint.

At step 12 the actual physical field is `d6d2c51c23cdb530d053703ac8596f5e01c86cbabc1fff5ec68358c7a6e212db`. Its archive is `9b4b7ca8ca41f250b4c8e620b990b6edcff00f544d84c938fb646b23f0afcb66`. On the joint sites it has maximum absolute principal curvature 2.739149813230098, orientation margin deficit 0.04781756552403677, Gram 0.009737431252077404 and sampled material witness 0.1858266383826832. These twelve steps target the curvature merit. The earlier independent grid supplies the exchange centers and its values for C463 do not bound the later position. Whole-surface reach, a continuous orientation check and convergence at the reference remain open for the child.

With `P` equal to the two previous outer archives in their original order, run

```bash
python 3f95_strong_waist_repaired_return_observer.py F105 EXTERIOR C463 OLD_17ff_ROWS C463_ROWS P1 P2
python 3f95_strong_waist_repaired_return_material.py EXTERIOR P1 P2 C463
python 3f95_strong_waist_return_observer_exchange.py F105 EXTERIOR C463 C463_ROWS CACHE NEW_DIRECTORY P1 P2 --steps 12
```

The exact endpoint witness and the independent six-chart observation perform different measurements. The recorded dense maxima have finite spatial and temporal resolution.
