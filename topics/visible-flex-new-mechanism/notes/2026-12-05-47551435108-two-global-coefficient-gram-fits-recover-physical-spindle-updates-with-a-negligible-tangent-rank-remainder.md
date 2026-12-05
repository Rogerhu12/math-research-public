# Two global coefficient Gram fits recover physical spindle updates with a negligible tangent-rank remainder

**Numerical result.** Two accepted changes of the actual helical spindle reduced the maximum relative error across its five layouts from 0.21623436 to 0.20774793 and then to 0.20025251. All material points and all times of each change used the same 22 vector coefficients. The true initial induced metric and both exact open helical caps were retained. The largest final measured principal curvature is 1.848282. At radius 0.716 the largest opposed-ball excess is 0.024026. The geometry and the metric remain outside the requested budgets.

Each stage used one positive semidefinite matrix of order 25. The first three coordinates are the fixed ambient frame. In 1,517 and 1,510 material-time samples respectively, two three-dimensional Lorentz cones per sample bound the entire relative quadratic form of the lifted tensor. They were assembled together with first-order focal and contact rows. These last rows served to select physical trials. Only the subsequent nonlinear measurements represent curvature and ball behavior on the resulting three-dimensional surface.

Three rank pressures were solved on each stage. Over all six solves, the largest measured tangent eigenvalue of the lost term B-transpose (Q minus CC-transpose) B in reference units was 1.095e−9. The most negative measured value was −7.66e−11, within the floating solve tolerance. The two stages used 9,764 and 9,722 conic rows. Each solve completed in 22–24 interior-point iterations and 0.323–0.354 seconds of reported solver time. This instance gives little positive lost tensor to convert into new normal displacements. The loss calculation does not certify a rank in exact arithmetic. [Global coefficient and recovery formulas](../results/R939-one-global-spacetime-coefficient-gram-matrix-measures-the-exact-three-dimensional-recovery-loss-and-gives-physical-normal-graph-corrections.md)

The three coefficient choices at each stage were evaluated on all five actual time-dependent surfaces at amplitudes 1, 0.53, 0.26 and 0.10. The first stage accepted the last rank-pressure model at 0.53. The second accepted the middle rank-pressure model at full amplitude. The final peaks are as follows.

| Layout | Relative Gram error | Maximum unsigned principal curvature | Opposed-ball excess |
| ---: | ---: | ---: | ---: |
| 0 | 0.198279 | 1.848281 | 0.0236385 |
| 1 | 0.199873 | 1.799907 | 0.0226021 |
| 2 | 0.199265 | 1.653021 | 0.0240259 |
| 3 | 0.200253 | 1.769391 | 0.0229226 |
| 4 | 0.199216 | 1.801061 | 0.0225173 |

All five layouts were read during amplitude selection; three contributed to the conic assembly. No independent unseen-layout claim follows. Fixed initial positions and fixed complete open collars preserve the parent diameter and its two pole-chord displacement witnesses. [Parent motion](../notes/2026-12-05-47550666230-four-helical-spindle-cap-motions-preserve-the-exact-open-disk-metric-and-three-whole-surface-updates-reduce-the-measured-error.md)

Run 47551435108, job 145771807416, trigger afeca0f198cbf16e52b76d72077f174594f7841b, source f5a62868c2b3599c43f17fd53e056a9f89507412, configuration SHA256 241bd0b0879f48d9c5c819e97dd93f879cfc8d65cb18eb74a9d6a65a54ab3520. Artifact 15946520616 has 383528221 bytes, SHA256 068eefb049cffeeabb3b6830b0b80111c128f325f7f7efbabd42ac14a9c33d7f. It holds both complete constraint matrices, all six lifted primal and dual fields, their actual rank residuals, both accepted sets of five worlds, and the final states. [Source](../scripts/r939_lift_all_spatial_and_temporal_spindle_coefficients_into_one_gram_cone_and_recover_the_actual_three_dimensional_fixed_metric_field.py) [Configuration](../computations/one-spacetime-gram-lift-on-the-actual-helical-spindle-worlds-20261205.json)
