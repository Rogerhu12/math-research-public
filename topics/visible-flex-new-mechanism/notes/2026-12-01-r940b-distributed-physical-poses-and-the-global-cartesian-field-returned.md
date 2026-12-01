# B0 returned two finite local-pose trials on the closed sphere

Public run [46685847468, job 142779491239](https://github.com/Rogerhu12/math-research-public/actions/runs/46685847468/job/142779491239) finished on 2026-12-01 at 16:36:50 UTC on commit `63621cbb12d5c2b45fde5eed1682bb3df9bbcebb`. The rigid local poses use a common quaternion hemisphere, smooth spherical material weights and a complete Cartesian correction. The selected source and the separate broad proposal were restored from run 46667418507. This run accepted zero new physical updates and zero new material maps.

| Actual path on the union of the three rules | Gram error | Maximum $\tau|\kappa|$ | Worst signed ball violation | Material lower / sampled initial $D$ |
| --- | ---: | ---: | ---: | ---: |
| Retained path | 0.05061596345711861 | 1.3272543454859824 | -1.7557951674187822e-13 | 0.008243104945876734 |
| Bank 0, free step 0.025 | 0.050614883004776345 | 1.3273873622329868 | -1.7558918699305117e-13 | 0.00824283303608337 |
| Bank 9, broad transport | 156.3124819905891 | 14845180035.67542 | 1.0501186479557887 | 0.5264912001828248 |

The free step lowered the sampled Gram error slightly and raised the curvature peak. The broad trial increased the measured material witness while producing large metric, curvature and ball violations. Both trial coefficients are preserved in [artifact 15511442020](https://github.com/Rogerhu12/math-research-public/actions/runs/46685847468/artifacts/15511442020), 271778 bytes, SHA256 `f2180bc4461adc9a271cc6754220f9ecdbf266294bbb2158e44a34ead3e3aadc`. New exclusive scientific time was 1,993,177,785,312 ns. Full-time and full-surface bounds, and a positive unlabelled image gap, remain open.
