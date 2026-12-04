# The first complete polar fields recover the shoulder seam but move the selected meridians

Two Cartesian disk functions were built on the selected $0.18R$ intrinsic profile and joined to the complete native ruled shoulder. The recorded metric radius agrees exactly with the saved input at the 457 comparison stations. The six spatial seam errors are below $4.45\times10^{-16}$ on all four layouts. Both fields remain immersed at every measured positive-radius point. Neither meets the metric, curvature or normal-ball targets.

## The meridian discrepancy

Integrating a single polynomial velocity on each axis gave a maximum position difference of $1.471\times10^{-8}$ from the stored physical meridians before adding the angular shoulder traces. The endpoint integration errors were below $4.94\times10^{-9}$. The complete angular extension used a separate radial width for each shoulder frequency group. At a mirror, large contributions from different groups can cancel in the full trace. Propagating the groups over different widths loses this cancellation away from the rim.

The resulting complete position differs from the selected axes by up to 0.07037860. The two normalized Gram eigenvalues differ from one by as much as 0.39292321 on the axes. The largest angular derivative of the normalized mixed Gram component is 0.64725540. The axial meridional and transverse curvature discrepancies reach 1.88921810 and 2.59611365. Both fields now have sampled four-column frame excess $+0.06129284$ on the modified axes. These measurements do not undo the earlier tests on the original saved axes. [Passing original finite frame tests](2026-12-04-47347997729-three-radii-and-their-closed-meridians-pass-both-independent-quarter-frame-tests-at-one-pole-height.md)

## Full spatial measurements

| Field and layout | Peak relative Gram error | Minimum Gram eigenvalue | Peak absolute principal curvature | Sampled diameter lower bound | Positive and negative normal-ball defects at $H/5$ |
| --- | ---: | ---: | ---: | ---: | --- |
| 0, 0 | 0.9481560 | 0.1127000 | 73.403675 | 2.6265813 | 0.0208035, 0.0614407 |
| 0, 1 | 0.9490590 | 0.1123137 | 73.893432 | 2.6259387 | 0.0208422, 0.0618511 |
| 1, 0 | 0.6979435 | 0.3020565 | 18.132626 | 2.6134294 | 0.0058122, 0.0541722 |
| 1, 1 | 0.6981254 | 0.3018746 | 18.148701 | 2.6131828 | 0.0069030, 0.0547221 |

For the second field on the finer layout the metric peak occurs at $s=0.83159562$, $u=5.52328064$. Its curvature peak occurs at $s=0.87132642$, $u=0.44261884$. The positive and negative reflected ball defects are both positive. This sampled diameter belongs to the actual erroneous full field. The original meridians have their own independent diameter and curvature requirement.

The complete position was defined by integrating a single Bernstein velocity on each mirror, restoring the three complete native radial traces and taking the two exact primitives of one continuous interpolant in log radius for each transverse acceleration. The integration table contained 1222 radial points. The native shoulder spectral reference used 2048 primary samples. The remainder uses the original native angular functions at every requested label. Independent layouts evaluate the same finite disk function per field.

## Records

Run 47350201938, job 145100319098, trigger `b37a30db8ea0e2dc8dc79e3ac90b23dd6d043688`. Core, entry, configuration and workflow Git blobs are `9e7449363d25196e902dff9261523a1b3437cc7c`, `82c04a568f0b39c1a7678e0273975c6ecb30dd0e`, `b0fe9140a2327227644d6ee8c21a0224f8034bc7`, `9e905b4018975da501bd076375ff3bd7510cb115`. The 388693-byte shared primitive object has SHA-256 `748fa42cecf42409010a7929f3c4965957154bf554ef9ce8c30d39a904426ce4`.

| Complete six-jet object | Bytes | SHA-256 |
| --- | ---: | --- |
| `whole-cartesian-polar-surface-and-true-six-jets-0-0.npz` | 2872566 | `a503acff3a08c5b3076499058de1aa41ed405c541475803adb950ebd685ad4e0` |
| `whole-cartesian-polar-surface-and-true-six-jets-0-1.npz` | 6041365 | `37562b77a6ab270aab655f9b674f6cb4cc890d7f93c88b6626d8f363d53afd4a` |
| `whole-cartesian-polar-surface-and-true-six-jets-1-0.npz` | 2869527 | `6989e9098ba210424d5ceaab43b5202e5e70a340f0af3c2a8b6641a66170a65d` |
| `whole-cartesian-polar-surface-and-true-six-jets-1-1.npz` | 6036457 | `21cceee9016772f4349506d1da1ef9b336c044641813d80bdf74e7064c94418c` |

Artifact 15848967366 has size 18213382 bytes and SHA-256 `009635726f3e35a4c378ab4175b0fbb8423050a68d32c07179898f0f95009fb8`. The 8976-byte summary has SHA-256 `47d4013f833b16d9ee3e313bc1c7ca14f926575cb3b2925f07acc33bea9059a3`. The outer time was 10.010252976 s, including imports and the 9.111023684 s inner computation.
