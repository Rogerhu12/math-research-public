# R940B0 retained its physical parent after the local volume rotations and normal shears

Run `46727719789`, job `142930222891`, finished on 2026-12-01 at 20:18:39 UTC on public main `a79d1049ea37d6f9140b5c88f1f6137cd990315b`. Official artifact `15535197208` is 255902 bytes, SHA-256 `1a6f542e4e35d5a65b1a7f2ddcb00ec090f7e385707abffd4d1d96497ea8f21b`. New exclusive scientific time is 2632548224048 ns. The run records zero new spatial and zero new material updates.

| Actual body | Maximum relative Gram error | Maximum curvature times sampled radius | Signed ball defect | Material lower bound / sampled initial diameter |
| --- | ---: | ---: | ---: | ---: |
| Retained parent | .05061596346 | 1.327254345 | −1.7557952e-13 | .0084904212 |
| `branch0_pose0_volume_1.0` | 13.01136596 | 18.38976460 | 1.050092969 | .046609529 |
| `branch0_pose2_starting_true_pose` | 3408.889075 | 2328.670104 | 1.050116729 | .641280331 |

The two proposal rows reached the independent physical reading. The second is the separately saved broad starting pose. Neither improved the returned selection. All three dimensional fields and their native material jets refer to their respective bodies.

The inherited measurements at time zero on grids 0 and 2 give curvature times radius 1.27356506622 at the same tube label `(4.733009708737864,3.213037879897259)`. The conservative interpretation is a sampled curvature violation on the retained initial pose. A small signed ball reading (−1.7630643e-13 on these grids) does not remove it. A repair of this specific failure must change the physical initial pose or its radius scale. The material ratios in the table use a finite displacement lower bound and a sampled initial diameter. No continuous geometric qualification follows from these measurements.
