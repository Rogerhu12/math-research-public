# Five tilted geodesics on the fixed wide annulus and explicit paths for eight further offsets

The two registered hard rims and the selected wide radius produce five verified nonzero Clairaut roots. Thirteen angle offsets were examined. None of the evaluated chord, endpoint-turn or joint frame-and-position witnesses gave a positive lower excess. The eight larger offsets have explicit comparison paths and retain unresolved through roots. The physical annulus, its metric error and its normal tube remain open.

## Physical inputs

The 31,916-byte `retained-two-physical-meridians-and-radius.npz` from run 47260691546 has SHA-256 `6c0c6be9149ac10b0fda50b9c0c0894b831c16995907d88dbe0519371a6ac954`. Each saved planar Bézier curve is read in its own true normalized arclength. Its signed curvature is used in the stored radial law, with the common physical length and the stored left value and derivative. The earlier failure to embed those two planar curves as hard mirror meridians does not change this prescribed scalar radius. The current computation uses the two full end circles. It assumes neither planar curve as an interior spatial mirror.

The registered finite Fourier end traces come from the 69,443-byte `registered-cylindrical-boundaries-and-original-spectrum.npz` at `a01768ffbbd5f55f910788fc5ebc0cf820b7c883942055a3c2a7c5a73e0814ca`. The original hard-end archive is the 228,745-byte `hard-radius-at-the-original-two-turning-curves.npz` at `fd36893fbaa6747f800d323d0ae85a16894c828bbdcc2886b2135a4bd3bcdb56`. At the 960 original angular labels the maximum distances between the finite primary and the raw donor for position, radial and angular tangent respectively are $(4.397\,10^{-11},2.214\,10^{-11},2.933\,10^{-7})$ on the left and $(9.392\,10^{-16},1.392\,10^{-15},1.881\,10^{-13})$ on the right, rounding upwards. These are grid comparisons. Application to a separately defined smooth donor requires a validated transfer of its registered endpoints and tangents.

The pole height is 1.4665345030849481. The conditional fixed-pole bound $H\ge1.46$ gives $D\ge2.92$ and hence the necessary upper bound $B=250/73$ on the shape-operator norm for a putative reach of at least $D/10$. Reflection in the registered vertical mirror sends each positive angle offset to its negative with the starting label reflected.

The final 6,156-cell directed clock is `directed-physical-wide-clock-6144.npz`, 140,467 bytes, SHA-256 `092c6d4112145386c0a7d1575a87d342606aa14282828d7cb1535bb2258e8bfe`. It encloses $p$ in [0.460372, 1.249599], the right-end $p$ in [0.460372, 0.483963], the right-end slope in [-0.936315, -0.913134], and $K$ in [-4.828289, 2.517842]. Cells 1200 through the reported 3847 boundary identify the common positive-curvature interval used by the two possible normal signs. The two generating arclength enclosures are [1.557085, 1.557086] and [1.557085, 1.557086]. All underlying endpoint digits are in the receipts.

## Offset results

One index unit is $2\pi/960$. The two frames in a comparison use the original label on the first boundary and the displaced label on the second boundary. At every offset the finite floating search considered the full set of 960 starting labels. The displayed directed turn and frame intervals apply to selected labels and directions. For $\varepsilon=10^{-6}$, a positive lower bound for the actual chord minus $\sqrt{1+\varepsilon}$ times an admissible path length excludes the registered endpoint geometry. The endpoint-turn and frame comparisons use the exact metric. A through geodesic need not minimize distance for its length to give an admissible path.

| Offset | Clairaut constant | Through length | Comparison path length | Path chord excess lower bound | Endpoint-turn excess | Joint frame excess, negative sign | Joint frame excess, positive sign |
|---:|---|---|---|---:|---|---|---|
| 1 | [0.003298, 0.003435] | [1.557095, 1.557098] | [1.560098, 1.560253] | -0.198863 | [-0.118596, -0.118594] | [-1.944125, -1.869481] | [-1.196098, -1.117772] |
| 40 | [0.129741, 0.135125] | [1.573495, 1.575702] | [1.600993, 1.609682] | -0.230239 | [-0.128156, -0.125949] | [-1.955053, -1.780205] | [-1.336495, -1.157256] |
| 80 | [0.247088, 0.257380] | [1.620703, 1.630303] | [1.629965, 1.644261] | -0.209850 | [-0.150069, -0.140469] | [-2.261767, -1.813192] | [-1.701972, -1.239019] |
| 120 | [0.342606, 0.357116] | [1.692713, 1.718290] | [1.700685, 1.733859] | -0.209125 | [-0.168487, -0.142911] | [-3.026733, -1.944930] | [-2.298590, -1.250738] |
| 160 | [0.410890, 0.428996] | [1.778864, 1.842246] | [1.788966, 1.838590] | -0.200643 | [-0.183011, -0.119629] | [-3.782240, -2.664618] | [-2.856064, -1.631241] |
| 200 | — | — | [1.909492, 1.965291] | -0.211914 | — | — | — |
| 240 | — | — | [2.030017, 2.091992] | -0.238222 | — | — | — |
| 280 | — | — | [2.150542, 2.218693] | -0.290949 | — | — | — |
| 320 | — | — | [2.271067, 2.345394] | -0.375865 | — | — | — |
| 360 | — | — | [2.391592, 2.472095] | -0.492404 | — | — | — |
| 400 | — | — | [2.512117, 2.598796] | -0.632746 | — | — | — |
| 440 | — | — | [2.632643, 2.725497] | -0.781463 | — | — | — |
| 480 | — | — | [2.753168, 2.852199] | -0.918945 | — | — | — |

The through-chord test on the five enclosed geodesics had its greatest lower endpoint at offset 120, [-0.193556, -0.167979]. The lower bounds for the composite paths were greatest at offset 1, about −0.198863. Neither legal normal sign was excluded. An unbracketed root or a nonpositive test leaves the hypothesis undecided.

## Four official runs and saved work

1. Run 47284309297 generated 396 actual cells at depth 11 and inspected all 13 offsets. Two angle enclosures failed and eleven brackets remained unresolved. The run exited before the spatial witnesses.
2. Run 47284912712 generated 1,548 finer cells at depth 13. It verified the first root status. Double conversion of an already serialized angle interval raised an exception before a complete endpoint comparison could be saved.
3. Run 47285403492 generated 6,156 actual cells at depth 15 and saved the directed clock. It completed the first four complete spatial comparisons, ten shared fixed-route enclosures and the fifth root, length and comparison path. A NaN from a wide witness interval prevented the fifth complete row from being serialized. The last atomic summary still reads `enter` and the process exit code was 1.
4. Run 47286038960 restored that clock file and its saved routes, reused the four completed rows and consumed the saved fifth root. It evaluated the missing fifth spatial witnesses with coordinatewise nonnegative norm bounds and an upper bound for the reference variance, then evaluated the eight outstanding offsets. Its checkpoint contains nine new rows, including the fifth offset. No old curve or radius integration, profile optimization or world fit was repeated in the restorative run. This last job exited with code 0 and the receipt records no nonfinite output fields.

| Official run / job | Exit | Scientific ns | Outer ns | Summary bytes and SHA-256 |
|---|---:|---:|---:|---|
| [47284309297 / 144877190790](https://github.com/Rogerhu12/math-research-public/actions/runs/47284309297/job/144877190790) | 1 | 1702436381 | 2428850000 | 4302, `5dbda4f689e69062dcd371f2b10d5d1f2e893f95a58a25dd4aa1346be58965c7` |
| [47284912712 / 144879137261](https://github.com/Rogerhu12/math-research-public/actions/runs/47284912712/job/144879137261) | 1 | 6675024992 | 7387493952 | 5041, `50b791b9e8c730da4ed0480fb65f13d6b67a6d27bbe83bb5aa61997791bcaa4c` |
| [47285403492 / 144880769220](https://github.com/Rogerhu12/math-research-public/actions/runs/47285403492/job/144880769220) | 1 | 18464916717 | 19047447236 | 13291, `3c75104517d98997cad7e89d8ab501b2700b9cbf8ad3629974f5562248189094` |
| [47286038960 / 144882825655](https://github.com/Rogerhu12/math-research-public/actions/runs/47286038960/job/144882825655) | 0 | 1065951725 | 1565899549 | 15394, `e28d8640c965044a01524ca5268e2e1def19489759b0902c4d07e4d0c4f6ce65` |

| Run | Trigger commit | Configuration SHA-256 | Artifact ID, ZIP bytes and SHA-256 |
|---|---|---|---|
| 47284309297 | `08474d9eb7042c2c997135d8a6110cd18a576724` | `6d2704b5d89dcf45d3e53977cb08b2369caaf31ca13cf9278404fd61f41d8989` | 15817775255, 3690, `8bc0f02bf97b641ab056f9a6478fd89ea6b7fb2d9d17f65e9167d916906e5496` |
| 47284912712 | `320faaa0bd4630b5e4d40339bb5a56645aa2a1e6` | `b8544ab7d28b58ba87741245b9aeb9110954cf6178e87446ea521be9fb22970e` | 15816768976, 4726, `5e43377099e857fb1a4678b4c29b8e05796a7e27ae4b9d5857e347d2f0eba282` |
| 47285403492 | `29d661d1b45202779bdb438d1e6b79924a98503e` | `df2738d529c8c60c2357f54a55f8e4e40639270049aff312b98b58c4337ad766` | 15817442218, 146815, `aadafadd70dc54399c039f0586a1e5c1d7fda8aeba3e4a34a05ae3c3d2189e9c` |
| 47286038960 | `a3a3913bdf6f02a61791a792295941eec3a9b5f4` | `a336c4180637952d9bfd69d7300745c9347d2899eb019035d404819425dc8ee0` | 15817697110, 8638, `48b17010388a4160854fbe1bf01f12102bd66b8dfda7bbdfe31179f44f1815d9` |

The final reader is blob `5ed0d92b2e107365583a7d4f6e477058dbf5deb7`. The monotone bracket operator is `82a96e0316b62fc6b9cce9e69002473b434596e7`, the spatial comparisons are `20e1c78b9e7031c0e110472a143bc96fbd5733e7`, and the physical clock enclosure is `6698e57cec1e1fcb54dff784df591b1e822a4fd4`. The final configuration blob is `3353dc1406ccc9ca429ed0315c4b9ed6aad9bf32`.
