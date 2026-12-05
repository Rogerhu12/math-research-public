# Changing the complete polar surface with the normal forces of its marked boundary energies

Run 47454591463 used the complete spatial annulus, the two material coordinates and the radial metric saved by [run 47452158160](2026-12-05-47452158160-two-harmonic-area-fields-and-a-radial-conformal-search-on-the-complete-polar-surface.md). The new spatial directions reduced the observed maximum curvature, both signed ball penetrations, and the boundary energy obstruction on both independent layouts. The maximum relative metric error **increased**, from .149101/.148835 to .151251/.151468.

The radius-.36 tests still exhibit intersections. The measured metric errors are more than five orders of magnitude above the requested tolerance. The results describe two numerical samplings of one complete, recoverable field.

## Physical and intrinsic measurements

| Independent test | 56,277 stations | 69,715 stations |
|---|---:|---:|
| Relative Gram eigenvalue interval | [.86799384, 1.15125083] | [.86817355, 1.15146763] |
| Maximum absolute principal curvature, before → after | 3.327024 → 3.267350 | 3.333116 → 3.293216 |
| First ball penetration, before → after | .01351991 → .01108187 | .01348227 → .01107243 |
| Opposite ball penetration, before → after | .00293002 → .00217600 | .00292895 → .00217636 |
| Sampled diameter including the reflected half | 3.58591735 | 3.58592957 |
| Minimum material coordinate Jacobian | .82999922 | .83003423 |
| Physical area | 12.02917057 | 12.03215649 |
| Maximum spatial displacement from the incoming surface | .02379937 | .02378718 |
| Maximum change of the radial material coordinate | .01245969 | .01245719 |
| Maximum change of the angular material coordinate | .01706033 | .01706660 |
| Tolerance inferred from the independent finite two-boundary forms, all radial metrics and terminal phases, before → after | .03142503 → .02751558 | .03147369 → .02766756 |
| Corresponding single-boundary tolerance | .02505396 | .02520741 |
| Signed lower-bound reading from the lower boundary's second harmonic | .01822488 | .01848195 |

The last three readings use finite trial functions and numerical integration. A continuum lower bound would require directed energy integrals or a certified transfer. The metric retained its conformal modulus 1.7868057829 and reference area 12.02774588. The independent spatial maxima of curvature occurred at the two material coordinates (.169365, .273774) and (.987195, 4.457513). Both layouts and the data for each site remain available separately.

## Directions and rejected steps

The physical variation used 36 new compact normal displacement fields whose centers came from the spatial forces of the harmonic response. On the two layouts, respectively, the fractions of absolute force on the free part of the annulus for the first four boundary tests were (.82119, .82402, .81498, .81815) and (.82169, .82414, .81508, .81791). The constrained hard collar ended at coordinate .10974807. The change included both material coordinates. A centered difference gave errors of $4.72\,10^{-11}$ in the multi-mode response derivative, $6.04\,10^{-13}$ in the mixed area derivatives, $3.25\,10^{-13}$ in the lower-shoulder flux derivative and $3.15\,10^{-11}$ in the relative log-eigenvalue derivative.

Of the 40 directions, 31 produced an accepted change. Counting from zero, directions 0, 4, 9, 14 and 15 reached the full comparison and were rejected. At directions 33, 34, 35 and 37, all six amplitudes exceeded the sufficient global bound for the derivative of the material-coordinate correction. In the full comparisons the joint merit rejected 17 trials, the curvature guard 11 and the metric guard 5. A trial could trigger multiple guards. The four rejections at the global derivative bound identify a limitation of this material parameterization. They give no exclusion of other positive angular coordinates on the same surface.

## Reproduction

- Run [47454591463](https://github.com/Rogerhu12/math-research-public/actions/runs/47454591463), job 145464722126, attempt 1. Trigger `c1e847c3d301fa483ec0ee0fb0a6c3eb49df579e`, solver blob `cee60a2db39caf5e8d61656a652b3b6a5cb4691a`, configuration blob `b9e7d7267ed9077b0f59408f915fdf87fd965b83`, workflow blob `597fd686113b7311c71f63281facecd77fddec82`. The recorded scientific interval was 1,595,707,178,337 ns.
- Artifact 15906165552, 46,120,583 bytes, SHA-256 `b4f30516f64bd576f05ee0c11bdf6d4f2fb823579e92871d510e33143b7a93f1`. The 651,748-byte JSON receipt has SHA-256 `10ee5c76d694199bc0d3165f33f8ba586a604ac8cd81508887335899b36788d8`. The preceding archive 15903347793 contains the separate reference metric definition.
- `complete-hadamard-polar-world-on-the-capacity-selected-metric.npz`, 9745 bytes, SHA-256 `51054f3f6883ac210b2490547288931e6b9acaf771bb3b059b2215ddf94f666b`.
- `registered-polar-physical-normal-loads-and-free-supports.npz`, 2947982 bytes, SHA-256 `1fc66b82f22f79e7f0cca7d6dde8e6a22be1a9927b326ea7108d843c93761226`.
- `physical-hadamard-polar-annulus-and-both-registered-labels-0.npz`, 18597386 bytes, SHA-256 `5b3a49ad39b14187c41b5e3f3f6139de0abe629a507619eba16aaddfccea21c5`.
- `mixed-physical-capacity-areas-and-two-rim-matrices-0.npz`, 288736 bytes, SHA-256 `7a22c7788de72e7c1a643830057ca14c469e068d562d31476bbd528c4514012e`.
- `physical-hadamard-polar-annulus-and-both-registered-labels-1.npz`, 23821838 bytes, SHA-256 `5d6fbd3906ccd91af9ef6b3e715ddc3f99f4912d93c4b1bf3405a5f7460a1cad`.
- `mixed-physical-capacity-areas-and-two-rim-matrices-1.npz`, 317907 bytes, SHA-256 `df5480ed786e6e246e01c68ae6713abb347b6e0d47ebc83d50f063a1f94181da`.

The parameter archive records how to reconstruct the surface and both material coordinates. Each independent spatial archive contains the complete six Cartesian jets. The two separate boundary archives retain both response forms and the harmonic trial fields. These files permit a new angular registration or spatial variation without repeating the 40 directions.
