# Five reference patches change the physical spindle, while independent curvature witnesses expose the limits of the preceding correction

**Two official runs completed.** On the compactly corrected movie from 47514090612, both material points independently supplied from an earlier underlying surface now pass the selected curvature threshold. A nearby off-grid point still has curvature 1.403669823. On a subsequent physical movie with five partial rigid-reference patch corrections, nine design layouts have maximum metric error 0.110364903, and a tenth layout gives 0.110450829. Its measured curvature 1.397111200 exceeds \(1/.716\). Neither physical movie has a certified complete tube at the selected radius.

## Two independent witnesses on the corrected input

Run 47514951918, job 145658302711, evaluated the actual material two-jets at the two requested terminal labels. Removing the saved compact correction at the same evaluation provided the preceding geometry. The quantities below are the absolute values of the most negative principal curvature.

| Terminal material coordinates \((s,u)\) | Before 475140 correction | After correction |
|---|---:|---:|
| \((-6.162056758850331,1.0009750225586223)\) | 1.411770560 | 1.383674311 |
| \((-6.16320959575,.983856420814)\) | 1.410748516 | 1.380747762 |

Five new \(43\times57\) physical grids cover \(-6.200\le s\le-6.112\), \(.77\le u\le1.21\), at times .85, .91, .95, .98 and 1. Two continuous-variable numerical searches used 100 and 142 function evaluations. On the corrected input the larger reported value is 1.403669823359289 at \((t,s,u)=(.9999999999999996,-6.159833126832108,1.1092277510376412)\); its fixed material-metric discrepancy is only .064840628. The other is 1.395142194 at \((1,-6.157160876563124,.7964344288476635)\). These are physical evaluations, with no claim that the search located the exact maximum. The first point shows why repair of the original two witnesses cannot certify a whole neighborhood. The ninth-layout corrections keep their earlier diameter and displacement estimates.

## Actual physical insertion of reference patches

Run 47514795529, job 145657844089, restored all nine corrected physical worlds and their fixed material maps. It evaluated complete two-jets of the actual physical middle reference at the transported material labels. Each candidate patch was rigidly aligned at its true material centre. Its spatial cutoff uses the squared difference between the actual maps, and all first and second derivatives of both material coordinates enter the physical jets. The reference is the same induced middle metric of 47509175263.

Six material supports were selected from the actual strain peaks. Their final amplitudes in the single physical sphere were .010, .024, 0, .004, .024, .010. The supports are disjoint; the full physical trial accepted their combination at scale one. None of the chosen amplitudes is one. The exact-core statement for a full copy is a separate mathematical construction, not a zero-error claim for these partial fields.

| Layout group | Before, worst relative metric error | After | Before, largest absolute curvature | After |
|---|---:|---:|---:|---:|
| Nine complete design fields | .1104598421 | .1103649027 | 1.3794121481 | 1.3911725963 |
| New tenth field, 19 times | .1104508292 | .1104508292 | 1.4020926239 | 1.3971111995 |

All ten measured opposed-ball excesses are negative at .716. The first nine and tenth changes in the table concern the same patched movie. The nearby 1.403669823 witness in the previous section concerns the pre-patch movie. Its value cannot be transferred to these new surfaces without evaluating them at that material label.

**Complete endpoint bounds.** All weights are below .024001 and the support cutoffs require position mismatches below .0025 initially and .05 finally. Disjointness bounds the actual movements by .0000600025 and .00120005. From the preceding directed endpoint bounds this gives \(D_0<7.151915029\), \(D_1>8.191918021\), and simultaneous unmarked-image displacement \(\delta_E>.52000149\). The two marked poles remain untouched and give \(\delta_{\rm mat}>2.288903162\). No reach assumption enters these endpoint estimates.

## Receipts

| Run | Scientific time | Source blob | Output archive |
|---|---:|---|---|
| 47514795529 | 142.730 s | `575130f18738753fd8dde2e712810dd0d12daa61` | 15930568942, 457,819,447 bytes, SHA-256 `29e2b723b0d504cd1e2cd6a478f58bd4b854e95d7f0f0bc5e1261b421648c1b1` |
| 47514951918 | 7.701 s | `aa0f3459cb55990889d0cd5ed5df4a88f02e8505` | 15929514280, 2,205,361 bytes, SHA-256 `1d390a5e31194441aacaec2a0597e070fa2f7de407b432fceea8265fed3318e3` |

The first configuration SHA-256 is `46e4cac8fe5af8d2bed707d50a043eddf7582e761b113cd03e2cb6487ba3e95c`, its saved summary is `5b6a20d14844b1236783d7892f7069eccd8656e62537da9f21ea308f74c04c16`. The second configuration is `caf4cd3fabf3a5502ba5c7bdaba0e6d37ba01b3180db44809fbfca4213408e75`, its summary is `7c0f545a894688e857b2eeea204f42a92cf245774143be25ea46471bb5e1207a`. The first archive retains all ten worlds and the rotations, centres, and selected patch weights. The second retains all newly evaluated original labels, actual two-jets, transported reference coordinates, and the signed principal curvatures before and after the compact corrections.

[Patch construction](../results/R939-rigid-copies-of-one-actual-reference-patch-can-be-inserted-throughout-a-moving-sphere-with-explicit-diameter-and-material-metric-errors.md) · [Nine-layout input](../notes/2026-12-05-47514090612-two-compact-spatial-corrections-repair-the-eighth-spindle-focal-peak-and-a-ninth-layout-tests-the-same-fixed-metric.md) · [Patch run](https://github.com/Rogerhu12/math-research-public/actions/runs/47514795529) · [Independent focal neighborhood](https://github.com/Rogerhu12/math-research-public/actions/runs/47514951918)
