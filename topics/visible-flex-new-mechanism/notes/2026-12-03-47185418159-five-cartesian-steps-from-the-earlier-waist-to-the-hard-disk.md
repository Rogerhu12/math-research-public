# Five physical Cartesian steps from the earlier shoulder to the extended hard disk

**Numerical result, incomplete.** GitHub Actions run 47185418159, job 144535905199, completed all five stages, all 25 finite line-search trials and the final five whole-surface evaluations. This defines a separate closed position with a new hard disk and an earlier free boundary. The preceding 7c8 sphere remains available.

The source was `8e1e1ddfebc1e30f0667a0e13dc37bb056ea38e9`, its Cartesian operator `1b53bf4e639c9a74e25bcdae7dbd00f6ea78b1af`, configuration `5b98bea409c04605606f4c22e9fb4677c0456ce2`, workflow `54971b0d058b5188949f6907add10755ee894b8a`, and triggering main commit `b56f25d342729a2f35843cce48b110f875e094ba`. The three authenticated parent archives were the 7c8 sphere (47163542843, artifact 15754574734), refined disk (47154827256, artifact 15750549332) and positive-width position tests and early-rim selection (47181255791, artifact 15763480278). No earlier PDE, shape fit or polar ODE was repeated.

The retained shoulder ends at $t=0.30131541102249393$. The complete finite positive disk begins at the measured ring $t=1.4435$, at polar arc length 0.4856279110224939. The open overlap reaches 0.49662791102249393. The prior exact Bernstein position bound $839437230163793/562949953421312$ covers through polar arc 0.5433111380502584. The material-to-source chain rule reconstructed all six archived Cartesian derivatives to a maximum discrepancy of $3.56\times10^{-15}$. The three principal rim traces were fit through angular mode 44 and the actual disk was then restored over the open overlap. Before restoring the disk the largest coordinate discrepancy in $X_{uu}$ was about .02118.

## Seeds and accepted full-surface measurements

All 496 Cartesian variables and the target tangent speeds at each work station were included in the new model. Every actual comparison uses one common diagonal metric at any physical $t$ shared by multiple layouts. The final measurements cover 824 distinct physical stations. The phase column is the maximum measured ordered relative Gram error. The common column gives the finite-angle minimax diagonal metric error.

| Endpoint decay | Sampled maximum absolute principal curvature | Common | Phase | Minimum .23-flow support | Sites with active radial compression |
|---:|---:|---:|---:|---:|---:|
| 0 | 385.8708315 | 0.8709102 | 13.4921843 | -0.5996387 | 29562 |
| 4 | 885.9433976 | 0.9854739 | 135.6502556 | -0.4478675 | 21096 |
| 9 | 142.6083472 | 0.7200663 | 5.1426448 | -0.1443050 | 18932 |

The selected decay was 9. Each stage chose the admissible trial with smallest maximum of focal, common metric, phase and weighted support violations. The focal violation dominated the selected scores.

| Stage | Accepted fraction | Sampled curvature | Common | Phase | Minimum flow support |
|---|---:|---:|---:|---:|---:|
| 1 bend | 1 | 118.3641062 | 0.6831161 | 4.3114606 | -0.1037339 |
| 2 joint | 1 | 85.1760487 | 0.5489436 | 2.3947045 | -0.0502036 |
| 3 joint | 0.27 | 69.4166126 | 0.4917804 | 1.9353068 | -0.0250994 |
| 4 bend | 0.27 | 68.2863574 | 0.5309640 | 2.2640652 | -0.0254911 |
| 5 joint | 1 | 59.6321575 | 0.8691721 | 13.2872635 | -0.0311253 |

The final stage's previously evaluated fraction .27 gave curvature 66.3145323, common error .4702210 and phase 1.7669895. Fraction 1 attained the best scalar score at the cost of much larger metric error. Its curvature maximum lies at $t=1.229321148825955$ and material longitude $3.173655246163071$. Its common and phase maxima lie at $t=.5348564229820612$; the extremal phase pair there uses longitudes $\pi/2,\pi$. The earlier 7c8 sphere had common .1377279, phase .3192706 and curvature 5.2034479 on its own five layouts. The new hard-disk map has yet to approach that older geometry and metric together.

The final maximum raw radius is 1.59424265. The ambient radius map starts compressing at 1.52525 and is bounded by 1.5295. Compression was active at 17,134 observed sites; counts include repeated physical stations across layouts. The reflected sampled diameter lower bound is 3.0589999694, close to the continuous upper bound $3444127815031587/1125899906842624$. At the design radius .306, the focal excess is 17.24744 and the minimum sampled transverse-flow margin is $-.0311253$. The prior normal-tube proof through cut 68 established .3005 for the frozen prefix. This run gives no complete positive thickness certificate. The five damped original-matrix gradients were below $9.67\times10^{-14}$ in the scaled coordinates, and the largest relative central-difference check on both simple principal-curvature branches and the support row was below $3.73\times10^{-7}$. Those checks concern the computed directions.

## Return

Archive `15764949858` has 102319750 bytes, ZIP SHA-256 `9411e585326b9da490ded833b240928929511d27562a5521a70ab602cccd3080`. The summary has 36834 bytes, SHA-256 `49b91dc9e7ac489f62e58bc99eac08eb294f50073653e2db4c0ae9a11dd05e4c`. The final definition has 8388 bytes, SHA-256 `7e37c7ae7b95ceb823e1d6c38e702693c279057f2e5660c3a8baea7d62b09df2`. Elapsed wrapper time was 187538273183 ns, including 186843274052 ns of science time.

| Returned member | Bytes | SHA-256 |
|---|---:|---|
| physical-latitude-map-0.npz | 8835821 | `5c882eb096a3684f36cc27872ccc72d3f460e1815a26cefbdc11c865ebc4c5b0` |
| physical-latitude-map-1.npz | 22189686 | `f67939b85c0e8060b4bd95675b0dd542262fae33848aacd0cf4541c123b95f3e` |
| physical-latitude-map-2.npz | 53896413 | `d48b3e5175fb81fdf146014c56bc331de5a0ac8ac6b901dc90f507eb4548e2ce` |
| physical-latitude-map-3.npz | 4017379 | `d4f0cd829ee02b43b483d47712c055f41a03aa4245743af326763bad914e1c70` |
| physical-latitude-map-4.npz | 14396501 | `c3ec2496f96d1bad2d86bdb69e50dde5420db3c70392782b1d0af65e53bfb357` |
| entire-shared-diagonal-metric.npz | 29080 | `09a0fc496b97acc5e31c7e509b9b539199b1223f1cd657d53d4adddc9c9113be` |

The archive also contains all five accepted anchors, their unscaled and applied directions, every finite trial vector, and the angular coefficients of the initial rim lift. The true-field table and saved states permit a later construction to compare a different radial representation against these paid results.
