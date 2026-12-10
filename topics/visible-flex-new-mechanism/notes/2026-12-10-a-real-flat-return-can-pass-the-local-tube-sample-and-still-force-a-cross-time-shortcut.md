# A closed material strip with an interphase shortcut

Numerical evidence from the [script](../scripts/r940_close_the_actual_flat_material_strip_around_the_scaled_moving_roll_by_changing_rulings.cjs) and [parameters](../computations/20261210-changing-rulings-on-the-full-twenty-four-unit-annulus-around-the-tilted-roll.json) for run 48674777831, implementing the [scaled roll and free return](../results/R940-a-scaled-roll-with-two-large-material-witnesses-and-a-six-condition-developable-return.md). The mean-curvature controls on the eighteen curved portions refer to the centerline coefficient $k$, not the surface mean curvature. The integrated frame uses the exact turning primitive and eight Gauss nodes on a transition. The six endpoint equations use a damped minimum-norm correction. All tests below are discrete, including those after interpolation.

| stage | phases including reflected returns | maximum position and frame norm of error | peak absolute curvature on return | least reported opposite-center radius |
|---|---:|---:|---:|---:|
| smoothed | 57 | 2.48e−14 | 1.14009 | .71207 |
| contact fit | 57 | 2.13e−14 | 1.04146 | .94293 |
| first interpolation | 113 | 2.34e−14 | 1.40041 | .71797 |
| refit | 113 | 2.34e−14 | 1.07161 | .93371 |
| second interpolation | 225 | 2.34e−14 | 1.07866 | .92725 |
| second refit | 225 | 2.34e−14 | 1.07161 | .93371 |

Here the opposite-center test compares the two differently signed normal-ball centers for both assignments of signs on sampled return-return and return-roll pairs. Some close pairs are skipped and no lower bound on reach follows. For $R=.928$ the sampled **lower** requirement on initial diameter from inner centers separated by the largest sampled distance plus $2R$ is 9.19651, as compared with 7.95159 from bare marked positions. The middle open diameter already reaches 10.58123. Only the initial diameter is used for normalization.

The [four-ball projection test](../results/R940-four-normal-balls-and-a-projected-bisector-exclude-every-closure-of-the-fifteen-edge-roll.md) detects a problem even though the last row looks favorable. Use 77 phases and two labels with $v=0$, $u=-4.59+24i/108$, $i=100,50$. The sampled short configuration is phase index 26 in the compressed list starting at zero, with chord 2.04329884. At the reported point $(-2.4933627974,-.2119511607,-.5667256740)$ the code finds the upper path estimate 2.64008413 against a sampled alternate chord 4.90828539. The comparison ratio is 1.85914. This numerical test uses $R=.928$ and a trial projection point and has no interval margin certificate. It motivates physically moving the return inside the closure solve. It does not exclude all returns and uses no purported solution on the missing caps.

Generated outputs, run artifact 16469316839 with SHA-256 1edb0498ef3c6226038f4817732d57ba9bdef455c19a7806ce35afa828913290. Individual JSON files by SHA-256

- `smoothed.json` 430979f0470d920e489f282a0dc7f07f36391e860f13bcba5ab8444ddad876e6
- `active.json` c37eebeba3e0cf2a8b5ac0643cc0fbbd304ad5bf95d051deb97263691898c08b
- `resolved-0.json` f5c80d121c348d140092ebc6695c2f8058ba2912e003d1e16c314032a81d9f1f
- `resolved-1.json` 4ff644f607e97d5cd645f2726d65ed3d8ba323b17bdf180e585cb43aeb63db32
