# The interrupted perspective run selected a physical seed before its first saved linear direction

**数值记录（原中断任务的实存部分及只读回执）。** 这些读数不提供合格完整闭族。

Run [47192228131](https://github.com/Rogerhu12/math-research-public/actions/runs/47192228131), job 144560536658, completed the five prescribed whole-surface seed measurements. The saved selection is **seed 4**, with donor amplitude $0.48$ and radial transition coordinates $0.50$ and $1.31$. Its Cartesian spatial and donor weights are in `whole-donor-seed-4.npz`. The original checkpoint contains zero completed linear stages, zero saved linear directions, zero line-search trials and zero accepted line-search steps. The five seed measurements precede that count.

## Measurements on the five physical layouts

The common error and worst ordered phase error use the original producer's common metric comparison and physical material samples. The curvature column is the largest sampled absolute principal curvature. The flow column is the minimum sampled transverse-flow margin. The diameter column is a lower bound from actual opposite points on the same reflected object. All five seeds inherit the continuous upper diameter $6868847718148713/2251799813685248$ proved for the admissible bounded control nets. No sampled upper curvature or reach certificate follows from this table.

| Seed | Left, right, amplitude | Common error | Ordered phase error | Curvature | Flow margin | Sampled diameter lower bound | Merit |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Bounded parent | original controls | 0.585278967 | 2.822501496 | 8.795838750 | 0.067473614 | 2.946121165 | 2.001296076 |
| 0 | 0.48, 1.2, 1 | 0.431511426 | 1.518100609 | 13.637671988 | 0.067473614 | 3.009627716 | 2.014618290 |
| 1 | 0.65, 1.34, 1 | 0.340602862 | 1.033073524 | 10.674858218 | 0.067473614 | 3.039385353 | 1.648559333 |
| 2 | 0.82, 1.42, 1 | 0.340597181 | 1.033047392 | 13.451127624 | 0.067481012 | 3.043072179 | 1.921337268 |
| 3 | 0.65, 1.39, 0.72 | 0.341790499 | 1.038546235 | 10.062599706 | 0.067473614 | 2.979821262 | 1.579829537 |
| 4 | 0.5, 1.31, 0.48 | 0.470508148 | 1.777018812 | 8.740901142 | 0.067473614 | 2.946121132 | 1.565685820 |

The recorded choice minimizes the observed merit among candidates whose curvature does not exceed the bounded parent's peak. Seeds 1 and 3 had lower common and ordered phase errors than seed 4, with curvatures $10.6748582$ and $10.0625997$. Seed 4 qualified on curvature and lowered the parent's merit. Its curvature maximum moved from the parent's $t=0.3476577055$ to $t=1.4216344575$ on layout 2, at the stored pair of angular labels $(1.6944028677,1.6853335590)$. Its common and ordered phase maxima both occur at $t=0.7111436226$. Its remaining curvature alone exceeds the thickness allowance implied by its sampled diameter, since $8.74090\times2.94612>10$.

## Recorded work and archive identity

The scientific step began around 20:06:22 UTC. The runner reported cancellation at 21:41:11.796 UTC without a scientific completion receipt. It then uploaded six files successfully. The last saved inner timer was **43,620,990,857 ns**. It includes the five seed measurements, the five-layout parent check and the curvature decomposition of the selected seed. The elapsed wall time from step launch to cancellation was about 94 minutes 49 seconds. The available records cannot assign the remaining elapsed time between construction of the first working matrix and the solver. The code appends the first completed stage only after its solver call returns. In particular, the interruption supplies no linear infeasibility result.

The official artifact is `15776867973`, 54,101 bytes, SHA-256 `1784a0f496dc6dd29984597c50325f6491049e215b1173e4e74591a33e563ff2`. Read-only run [47210772060](https://github.com/Rogerhu12/math-research-public/actions/runs/47210772060), job 144627252065, checked the original ZIP bytes, all six member identities and each saved seed reference against the checkpoint. Its byte read and extraction took 447,972,274 ns. This run performed no scientific solves or physical trials. The original summary status is `entered` and its `selected_physical_seed` is 4.

| Original member | Bytes | SHA-256 |
| --- | ---: | --- |
| summary.json | 9390 | `a60fa7cd8954b0718b058f6afe5d4700e3983120d45bfe6eff70d4543899a12e` |
| whole-donor-seed-0.npz | 10166 | `3146ec44c155f0a2333f1d77643857c4e41d3ded8ce737903188264974562040` |
| whole-donor-seed-1.npz | 9701 | `d477934b85e3f2e1090f0c89b42247967c111b4fc992be916dd976ac3f1d4ae4` |
| whole-donor-seed-2.npz | 9241 | `422aac15ee8620ba275afc11d589335e7d2144341dfc15f689adcb46a35f80e7` |
| whole-donor-seed-3.npz | 11546 | `7b448593030e88217ae06fcc79961b2d19a8c7564a1fb6c5d5261e56996f9ac4` |
| whole-donor-seed-4.npz | 11545 | `218d128ccf5af7e45b55494fba3067c61d959973aee1dd7ebf59abe4961aca72` |

The bounded input state was `b225d157e80b18b2d5d17774e5cb5626862cb854bffeb4871851b11fcef58654`. The original main source blob was `3c8f5f194dca18991e1b06ee7739263cade01809`, configuration blob `77518eeea1bae5b969dc7aaedd6b04db78d226cd`, workflow blob `7dd9b5cfeca1b9018fb9ca347e56a9f1f01eb6be` and trigger `e745c6720ecd0db6fecf5f84bfe271877eafe1d3`. The archive supplies the control state from which to reconstruct the five physical layouts. It contains no separately saved terminal position tables. The single-angle-clock and variable-collar continuation pins that exact state and checks its six Cartesian jets by two evaluation paths on every layout before changing any control.
