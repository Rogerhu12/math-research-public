# A first complete six-chart position on the 216-element retained waist

The retained strip has coefficient SHA-256 `9ac327348a5202ed7e4d8b4f9da5cd5fdc16b34e10a05f955d6578b3f2ce2b3e`. It consists of the first 216 original Hermite intervals of field `0794feadba4ff5329b44aac1698a2b74bee83e206838422fbf2ca7a612591f1e`. Its last knot is binary64 `.5564285714285715`. In the independent 1024-angle evaluation the original material four-point displacement witness remains approximately .193. The complete initial diameter and curvature must both be measured anew after attaching the complementary surface.

The complementary field uses the actual Cartesian value and first two radial derivatives of the last retained Fourier row, evaluated at the requested angle. Each end is normalized by the radius or height of the reference meridian. A quintic Hermite interpolation in meridian arclength transports the two sets of endpoint jets across six charts. The two derivative contributions are multiplied by Gaussians of widths .70 and .48. At an endpoint the derivative contribution of each order retains its two prescribed jets. The additional inner-waist release is the scalar (1-\sin^4(\pi s/S)), which equals one with vanishing first two derivatives at both outer cut boundaries. The four original vertical markers are evaluated on their own material discs. The outer half-band and its central inversion share the prescribed equator two-jet.

On this closed seed the first solve adds 91 Cartesian position coefficients, with value and first two derivatives zero at the two cut boundaries. The trial set includes cosine/sine Cartesian harmonics through order four in the cylindrical frame, global and near-end radial modes, and regularized joint signed metric, signed curvature and width prices. Each accepted step recomputes all three nonlinear quantities. The 96-angle training mesh accepted ten steps. With the larger independent 128-angle mesh and 77 radial divisions per curved chart their endpoint results were:

| Complete complementary position | Relative Gram peak | Maximum absolute curvature | Twice largest position norm |
|---|---:|---:|---:|
| Joined seed | .3150479785406703 | 2.59809510649243 | 3.841000911465803 |
| Tenth accepted position | .12871015625368426 | 2.5921876754007713 | 3.8285416778405326 |

The raw little-endian 91 coefficient vector has SHA-256 `47f3848177d91a1b8fc7a259481f022927cb90bba45ce986fc2fe59c3e8e47ab`. On another 103,552 sites across the actual band and all six complementary charts, the tenth position has curvature peak 2.592368332451799, twice-norm peak 3.828519619569624, and cylindrical radius above .42581649. At each of those sites we checked the endpoints and all stationary values on the entire normal offset segment of radius .384. With reference cylinder radius .875 the smallest observed signed offset support was .03034072292911494. A separate 108-point test on all four marker discs at each of phases 0, .273 and \(\pi/2\) gave maximum curvatures .108595, .177818 and .142187. The least observed absolute vertical component of the normal was .9992638. The end-to-end change in one distance between the four labelled marker centers was .14810837701353874.

These are sampled observations of this complete physical position. The retained band has its own error record. A proof of the whole closed surface's metric error, curvature, diameter and normal-tube injectivity is still required. The obstruction in R442 applies to the longer 224-interval parent at its original cut.

## Reproduction

Use the fixed 216-piece producer at `4668dcb21deb4bbf88b00eb0622263d1099a185c`, the physical complement at `40ad3e51f30afbab299837c8ccdc6e9d80d4e10e`, the metric/curvature exchange at `af2e11baaa2098da776ad77f300f339bbf75b33a`, and the first-stage driver at `e17994b50050d90d7218142530d0a6f2d99dc551`. From the topic directory run:

```
node scripts/3f95_short_waist_d2_fixed_prefix_positions.cjs --save
node scripts/3f95_short_waist_d2_prefix_mark_observe.cjs waist-prefix-91.f64le 4 12
```

The full normal-segment observation is `scripts/3f95_short_waist_d2_prefix_offset_observe.cjs::report` at `49d7a0675c6b49e800ff4cc711bada0403a0aacf`. Call it with the same actual prefix, 91 coefficients and the position driver's `section(body)` extended with `radius=.384, angles=128, junctions=80, flatSamples=25, offset=.417, radialOffset=.27, m=4, kr=12, phase=0`. The degree and the spatial continuum remain outside that finite check.
