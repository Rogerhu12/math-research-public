# R183. Actual bilateral volume charges of the continuous 128-column trial at the common true root

At the selected member the archived 128-column degree-seven physical trial has zero root and panel jumps under the shared true-root prescription. The first 33 positive cells and 32 negative cells have now been completely charged, including the full angular output through 320 and true old primitive through 224. The independently verified fixed-height bounds on the unscaled raw waist operator, for input groups $1{:}96$ and $97{:}128$, are respectively $<.689528$ and $<2.184137$ for these root cells alone. These are upper bounds much larger than the available [R155 finite perturbation window](R155-complete-rational-Cayley-waist-Schur.md). The measured within-trial lower bounds below concern source norms for particular columns. Propagation, signs, projections and interaction with other cells intervene before a matrix error can be inferred.

## Original run and full-stream verification

[Original bilateral scientific run 46371777585, attempt 1](https://github.com/Rogerhu12/math-research-public/actions/runs/46371777585) at event c16c706407038abdc61858ccd6b28a7771d3e24e used the true-root source SHA256 4552e13498922eeca98e94525f93c0275ed98e65f448eba2d6619f303422c09f. [First complete read-only transport 46377970917, attempt 1](https://github.com/Rogerhu12/math-research-public/actions/runs/46377970917), job 141709935913, checked main before and after the prescribed pull, both 222ff7b73e843384fa334f51278e45bf4ef84982. The [complete reader](../scripts/fourfold_codazzi_cayley_volume_log_receipt.py) SHA256 is 939557e429faa8c5c5e97525ab1fd47c5780a79a2dafa97037ac117b1d876b9b. Its output contains the full signed terminal records, source/hash provenance, root charges and both cut reconstructions. Its canonical receipt SHA256 is 997c3aabc63285639cde6c25a8daccdfc0391bc4b6ea22cc4475a2bd102d86c2, independently recomputed on the returned original receipt object bytes plus newline. There were zero producer calls.

| Authentic scientific stream | Positive | Negative |
|---|---|---|
| Job | 141690023032 | 141690022805 |
| Original bytes | 1069155 | 1064865 |
| Original stream SHA256 | c71adc8ecfbfe43700a5209d30481bda881f1ca35920e8d5666ba719b41c0864 | 721dff8319ba6a46db29a4242bdb80de14969088a51ae15aece5c2597f9e0047 |
| Scientific terminal SHA256 | e92fcbf8d447d0960d8325c19c15697057e4546a6b489dfa787aa66f85a98ac3 | f09c0ddcad240dfb29c2a69137e26547193d7ca8d9352d20d50108af31532558 |
| Complete cell-chain SHA256 | 1a1c1281b2ef3271f9ab6d325d3a9b26824ad8c69d8398e1b3c0e1673c52fba2 | d1c90cf1c0926e56b2cefced605032d5e45c9ad7c3610bf6ea465efdff282369 |

The [scientific contract](../notes/2026-11-30-cayley-true-root-volume-contract.md), [physical charges](../notes/2026-11-30-bilateral-received-volume-physical-charges.md) and [original true-root implementation](../scripts/fourfold_codazzi_cayley_true_root_volume.py) use physical radii. On the root interval the shared data are $h_*$ and the panel is $P^*=P+L_0(h_*-P(a))/L_0(a)$ with the common actual $a=r_*$, restoring the root value while preserving every other interpolation node. The separate positive bridge is checked too. The read-only receiver verified every ordered row, dyadic $2^{-128}$ upper and lower vector for every one of the 128 inputs in all five bands, compressed/raw SHA, positive physical length, consecutive endpoints and scientific terminal. A row intersecting the unknown root sublength carries lower zero on that piece. Aggregation is positive $L^2(dr)$, negative $L^1(dr)$ of row RMS $H^{1/3}$ upper bounds. Negative lower uses the independently certified radial-average lower, including the zero lower where required. The groups span the same two physical R155 input blocks.

| Source band | Positive 96 upper | Positive 32 upper | Negative 96 upper | Negative 32 upper |
|---|---:|---:|---:|---:|
| Mean | .00002271103 | .000007304082 | .000006214872 | .000002037973 |
| $1{:}64$ | .002991378 | .000007304082 | .000387083 | .000002037973 |
| $65{:}320$ | .003721538 | .018378393 | .000801435 | .006122182 |
| $129{:}320$ | .000022700405 | .018318366 | .000006214807 | .006098547 |
| Full | .004774676 | .018378393 | .000889991 | .006122182 |

For the actual column 128 the measured $129{:}320$ source lower is $>.01391895$ positive and $>.00460967$ negative. The complete source lower in this column is $>.01392214$ and $>.00461287$, respectively. In contrast the positive $1{:}64$ lower is $>.000573635$ on column 64. Thus resolving the cut and matching at the true root did not eliminate angular leakage or eliminate the original low-row source in this trial. The positive strict-collar full-source group bounds are $<.001566125$ and $<.001799367$.

## Read of the root sources and the independent cut

For each input column let $a,b,z$ be the row upper values in $1{:}64,65{:}320$, and mean, and let $t$ be the row lower in $129{:}320$. Here $b\ge t$. In the positive collar the squared source dual uses $81(a^2+b^2)/(64\cdot.83)+.500576^2 z^2/27$. In the positive bulk it uses $(2.88918b)^2+(4.62436a+.84164z)^2$ from [R156](R156-positive-root-mean-charge-and-whole-source-dual.md). Summing with the true cell lengths gives $J^2$. The direct tent source $D$ is the sum with those lengths of $\sqrt{.39^2a^2+.025^2(b^2-t^2)}$. Positive raw $b_{\rm waist}Ih_1$ then costs $7.83(3.877496J+D)$; the same positive bound applies to the normalized physical half-read by the [signed root receiver](R150-finite-actual-negative-root-signed-damping-and-physical-waist.md). For negative row $H^{1/3}$ delivery, the squared weak-source upper used is
$$
 z^2+a^2/17+b^2/67601-(1/67601-1/266257)t^2 .
$$
Orthogonality allows removing precisely the contained positive lower square. Its square root, accumulated in true radial $L^1$ and multiplied by $7.83$, is the negative contribution. All comparisons use the same unrelabelled 128 columns, including the free even mean. Hilbert--Schmidt combination within the declared groups gives

| $b_{\rm waist}Ih_1$ root-source upper | Input 1:96 | Input 97:128 |
|---|---:|---:|
| Positive | .506237121 | 1.605788658 |
| Negative | .000737706 | .000095790 |

Adding the exact pre-rounded positive and negative group charges and dividing by the true $b_{\rm waist}>.73524916$ gives the opening unscaled values. The reader also reconstructed all eight Lagrange cardinal values on the actual positive grid nodes of indices $3200,3232,\ldots,3424$, independently from both scientific terminals. At the fixed interior cut $9/10$ in panel $[3296,3328]$, their sum is one, and the sum of absolute values is $<1.444475$. Applying the archived $9.960383$ nodal even-state upper gives the actual cut-trial bound $T<14.387522$ for this construction. This scalar cut observation alone has no volume approximation implication.

The other radial cells, exact continuous errors of the true positive physical mixed boundary solution, and matched infinite Schur remain open. The selected-height contribution of the actual homogeneous solution is separately controlled by R179. The positive high port on every index $j\ge129$ prescribes zero incoming stable datum for these finite trials, allowing nonzero outgoing state. A higher-dimensional positive collocation proposal must retain that original port, the low prescribed even trace, free independent root mean and terminal physical conditions at once. Forward Cauchy propagation with all higher positive state set to zero would implement a different boundary problem.
