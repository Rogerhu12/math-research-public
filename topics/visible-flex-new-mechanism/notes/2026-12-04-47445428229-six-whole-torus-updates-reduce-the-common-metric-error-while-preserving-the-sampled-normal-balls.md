# Six whole-torus updates reduce the common-metric error while preserving the sampled normal balls

**Measured outcome.** The initial thick racetrack family has two shared material metric coefficients and a certified whole-domain relative error below $.563$. Six joint adjustments of its Cartesian positions and one common metric were accepted. On two independent layouts over ten times the largest relative errors were $.547446$ and $.547457$. The smallest relative metric eigenvalues stayed above $.4525$ on both layouts. The complete adjusted family still fails the metric requirement. Its sampled two-sided normal-ball tests at $.441$ and the analytic tube certificate of the original comparison have different scopes.

## Physical and material calculation

The initial image and the later images all moved. The 198 coefficients comprise 171 Cartesian controls and 27 common-metric controls. The Cartesian corrections are measured in the local radial, azimuthal and vertical directions at the actual world longitude. They use 19 periodic meridian/longitude waves and three time coefficients $1,\tau,1-\tau^2$. The first two material derivatives include the derivative of this moving cylindrical frame. The relative common metric can vary in all three entries on nine material functions. It is independent of time for a given choice of the coefficients. The initial run includes both signs of the azimuthal waves, both complete material periods, and the six work times $-1,-.5,0,.5,.9,1$; no axisymmetric reduction is applied to the modified positions.

Each step built a distinct damped least-squares direction from the selected material cells, tested all six full amplitudes and evaluated both principal curvatures and signed normal balls. The accepted multipliers were $.4,.2,.2,.04,.2,.04$ in order. The working strain decreased from $.56231030$ to $.54736$. The original analytic comparison's material change is $1.4069572$ on the four stated marks. The modified family gave $1.3243104$ on the same four marks and common later time $.9$ using the singular values of the two half-chord matrices. Paired points on each material circle have their own source and target coordinates. Translation cancels in each half-chord and the single orthogonal registration acts on both.

| independent output | layout 1 | layout 2 |
|---|---:|---:|
| Base meridian and world-angle count, before adding thin transition stations | $81\times37$ | $119\times57$ |
| Maximal absolute relative eigenvalue error over ten times | .54744593 | .54745725 |
| Minimum relative metric eigenvalue | .45255407 | .45254275 |
| Maximum absolute principal curvature | 2.06001740 | 2.06026194 |
| Largest of both signed ball penetrations at $.441$ | $-3.65\,10^{-8}$ | $-1.98\,10^{-7}$ |
| Initial diameter lower bound | 4.26922799 | 4.27223081 |
| Common-time material displacement lower bound on the four points | 1.32431042 | 1.32431042 |

Both layouts added points independently through the short axial windows and the rounded cap junctions. The ten times were $-1,-.8,-.5,-.15,0,.28,.5,.73,.9,1$. The reported diameter of the selected initial surface is a lower bound from finitely many pairs. Its continuous diameter upper bound, global reach and unmarked displacement would require additional estimates. The exact budget for the original comparison is $D<4.394$, reach $\ge .535$, and a common later frame with $\delta_{\rm mat}>1.405$ and $\delta_E>.031$. For that same original pair a short axial initial path and a later spatial chord force metric error $>.36$, even after all other labels and the reference are released. A successful successor must change those distances or their marked correspondence substantially. [Analytic comparison and the obstruction](../results/R938-two-balanced-twists-on-a-rounded-racetrack-torus-preserve-both-material-diagonals-through-a-thick-large-motion.md).

## Reproduction

[Official job](https://github.com/Rogerhu12/math-research-public/actions/runs/47445428229/job/145433551046) · [Coefficient artifact](https://github.com/Rogerhu12/math-research-public/actions/runs/47445428229/artifacts/15897679956) · [Source](../scripts/r938_correct_the_complete_counter_rotating_racetrack_torus_and_one_metric_in_both_true_material_directions.py) · [Frozen configuration](../computations/registered-thick-racetrack-torus-both-material-diagonals-and-free-periodic-world-20261204.json).

Trigger 2be8d4501f6b505bbd75f8ff4f7dd819a04343c3, source 203f2dc786306503b1381ef8f2c149297321c8b0 and configuration SHA-256 9274482bfb77d557d94b7dc90c37cabad9596842e71afd09d00fa2de7362c2e0. The 8,435-byte artifact has SHA-256 1e1246d3e1d054dfe22965db4215718e4fc6ade3152bf57d80fb9fe8d575e964. Its 29,112-byte summary has SHA-256 fb10e09260f9e769c97007c1c926103fe9a6ea71129d76f134394aaa0d6bdeb8. The outer runtime including import was 10.626720842 seconds. The coefficient file, the frozen source, and the true material and temporal basis definitions recover every frame.
