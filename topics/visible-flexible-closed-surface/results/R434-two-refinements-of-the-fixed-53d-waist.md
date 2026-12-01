# R434. Two strict refinements of the closed waist at the fixed 53d metric

The maximal relative Gram error of the three actual closed moving waists satisfies
\[
 \varepsilon(X_{9a7f})>258.54132\,10^{-6},
 \qquad111.21331\,10^{-6}<\varepsilon(X_{b8ee})<144.92305\,10^{-6},
 \qquad51.02101\,10^{-6}<\varepsilon(X_{c493})<57.99817\,10^{-6}.
\]
The reference, material domain and deformation interval are common to all three inequalities. The final field has reach at least .370, diameter below 3.693036, material displacement above .19597462 under arbitrary Euclidean alignments, and positive image separation after quotienting by all rigid motions. In particular its reach-to-diameter ratio exceeds .10018856 and its material-displacement ratio exceeds .05306598. Its certified lower bound still exceeds the requested one-part-per-million tolerance.

## The material problem

Use the six material charts, four distinct fixed Hölder marks and meridian root of R395. On the active charts the metric is the angular mean of the first form of the literal 32-span, degree-16 reference below, evaluated by finite Fourier products. Its reflection parity gives zero cross term. The field is zero to the required order at the outer edge of its support. The stationary charts and marked collars carry the original fixed metric. The motion at phase \(h\in[0,\pi/3]\) rotates the physical active corrections by \(R_h\) after evaluation at material longitude \(u-h\). The four small marks keep their original material registration. This fixes the metric on the entire closed torus before either refinement.

| Object | Coefficient SHA-256 | NPZ SHA-256 |
| --- | --- | --- |
| Frozen metric reference | `53d87bcba619a254ca6829d006d8f219a007125dc029d15c9ffa7e2d9eb5854d` | `275cc81130e6312f044176f2705f965c6e640debf903c3fa4df701ffc670ebc5` |
| Initial position | `9a7fb01ebd1f18427d123e7e6a05dfbeef7d97c101da88d4fbd0024befd3baf9` | `cf690b89acd456b954fa6902ae4201cf12c27086c5c3272220f82069f4ba71c5` |
| First refinement | `b8ee13149f544c5bc41a88107aab37ac5271ce6c6cd2977c71ebe164949abdfa` | `ba68e5546677384d8cfdad179ab30ce8c7bd27016a2a0f64158218c4b49e43a5` |
| Second refinement | `c493afb3920915cf8ac12add0f7f004e9ab83b4c46a8fe5242f454341a8cba78` | `257f7a85dd4703ed578de58befd22131323b66064c9579db59c2094ff100f77f` |

The first four original producer stages from `8f8b860e7158eb6816fb7bb905f89090819f41d4` produced this local field and frozen reference. Five Gauss–Newton steps in 64 radial spans and 25 angular modes generated the first child. Seven steps at 128 spans and 43 modes, followed by ten coupled normal solves at 128 spans and 49 modes, produced the second child. The full finite operator retains all cross-mode terms. Quintic support bounds its radial block distance by five. The nonlinear search, including its sampled curvature and support tests, is recorded separately in `2026-12-01-3f95-rich-waist-whole-normal-equations-and-parallel-length.md`.

## Certified spectral comparisons

The evaluator bounds the three *signed* Cartesian Gram differences together with their first meridian derivatives. It encloses the actual root and the true material meridian arclength. On each fixed meridian, the differences are finite trigonometric polynomials. The angular Bernstein estimate is applied to the scalar Rayleigh form for each unit vector. The radial mean-value bound extends each angular enclosure to its whole radial cell. The untouched static metric has zero defect. Rotation transfers the full angular estimate to every phase of this particular family.

The original single-point receipt is `original-strict-point.json`. The child receipts are `modal64-whole.json` (SHA-256 `0ecfae76d4aefff93f2aa0e9c3c91fed8e067061c4d2424e318e9300637351b2`) and `direct128-tight.json` (`49ecefda1f90352d72cbca47fc2fca986c12ea728469ba8ffb244e075a7c6ccc`). Each completed forest covers all four active chart units with zero unresolved cells. At 384, 512, 768, 1024, 1536 and 2048 angular nodes the final-field forest evaluated respectively 2056, 1124, 1382, 1198, 158 and 62 radial cells. Its remaining counts were 562, 691, 599, 79, 31 and 0. The lower bound for the first child is larger than the upper bound for the second. Both comparisons therefore use genuine full-domain errors at the same fixed metric.

## Embedded family, reach and material displacement

The final geometry consumer reads the literal final field and reference and recomputes every component of the true position two-jet on the active charts. At 512, 1024, 2048 and 4096 radial subdivisions, the successive forests had 552, 260, 50 and zero unresolved radial rows. The last receipt has SHA-256 `9a80b77f41a7b9fe03f640bf61187bc254c8a37b7257b24ebe9b762f9da1f025`. Both curvature Sylvester tests have margin above .01776557, support exceeds .37045516, the normal-offset comparison is below .06255786, and the squared position norm is below 3.409627012. The squared distance from the actual initial witness to the entire final moving part exceeds .03430428. Its horizontal distance to the unchanged remainder exceeds .56370782. The stationary charts and marks share the exact same attachment two-jets. These are the hypotheses of the R398 degree-one and normal-offset ordering proof on the entire tube of radius .370. The marked centers distinguish the four intrinsic regularity types and form an affine frame, so the strict initial-to-final image distance yields positive \(\delta_E\).

The independent equator evaluation gives the exact lower bound
\[
 \delta_{\rm mat}\ \geq\ 97987313074085558391723/500000000000000000000000.
\]
The RMS radii of a triangle of marked material points bound its best rigid alignment including reflections. The rigid-witness consumer uses the literal field, exact threefold equivariance and outward arithmetic. Its receipt has SHA-256 `affb9e3bb3efd4c3160fa3860511161eaff6c1a5b842f28c3785286d235f12db`.

## Three physical meshes

The ASCII meshes evaluate the final field at phases 0, \(\pi/6\) and \(\pi/3\), including all four marks. Each has 6120 distinct vertices, 18360 edges and 12240 faces. The exact-decimal verifier checks consistent orientation, positive facet transversality and one regular ray intersection. Each surface is an embedded polyhedral torus.

| Phase | Bytes | STL SHA-256 |
| --- | ---: | --- |
| 0 | 3617413 | `89ed9ee5dd872dbb1aeb7cb9a490011d0d1f60249fdd5d98bcc87c3a0e30c7b8` |
| π/6 | 3623624 | `d4144989a8677ca359b00b2be3988c891847636a0347ff671a2159d3580d5281` |
| π/3 | 3624779 | `d0f603fc3bb64639fd3f1ddae582e257cf14e86eb01eea9f3e898943c5f26a48` |

The deliverable includes the literal reference and physical arrays, the source and commands for all three certificate types, the original producer and solver receipts, the three mesh files and the mesh verifier's output. The exact coupled native solver is archived at `ecd7aca77e894d9ce647ff7a9ce4e3cc3fdc5a6a`.

## Independent geometry of the first refinement

The same complete two-jet geometry consumer was applied to the literal first child `b8ee13149f544c5bc41a88107aab37ac5271ce6c6cd2977c71ebe164949abdfa` and the frozen 53d reference. Successive radial subdivisions at 512, 1024 and 2048 left 552, 252 and zero unresolved radial rows. Thus the first refinement has its own complete radius-.370 normal-offset certificate as well. The R434 package includes the corresponding receipts and material witness. To reproduce these results, run the verification loop in `REPRODUCE.md` with `positions/modal64.npz`.
