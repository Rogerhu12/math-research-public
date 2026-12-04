# Complete physical refinement on the selected hard-compatible spindle metric

**已取得两套完整数值读数。** Starting from the two archived reads of the same world surface, a single addition in the three physical coordinates lowered both measured Gram defects from over $.3768$ to $.286214$ or less on the [frozen metric](R938-a-new-hard-compatible-spindle-metric-clears-both-true-diagonal-obstructions-before-the-next-whole-shape-step.md). The maximum measured curvature fell below $6.039$, and both sampled normal-ball penetrations decreased on each holding grid. The current position still violates the desired reach budget even using just the polar diameter lower bound.

## The same world position on both original charts

The retained material coordinates, the two endpoint jet functions, the metric definition `62777038c4accc6a25a8f57e6adb60521aff23dea62c9709b198e964ed26ed77`, and $H=1.219982696097145$ are fixed. A 294-parameter addition evaluates the same clamped quintic radial spline times angular Fourier functions in the original material $(t,u)$ of each saved map. All six position derivatives are obtained by differentiating this one addition. The three omitted control rows on each end make its position, radial derivative and second radial derivative, including the required angular derivatives, vanish there.

At each working site, the two normalized material tangents were projected to an orthonormal pair by their polar decomposition. The Gauss-compatible target curvature matrix uses the measured principal directions in the target tangent coordinates and samples eigenvalues with product $K$ and magnitude at most $5/H$. The five target columns consist of two tangent vectors and three covariant Hessian vectors. Each update also includes signed rolling constraints differentiated in the actual moving position and normal, including a moving target when applicable. The integrated field is compared in world space before acceptance. The Gauss-compatible targets do not assert that the new integrated field already realizes them exactly.

| Holding grid | Gram, start to end | Maximum $|\kappa|$, start to end | Negative-side ball penetration | Positive-side ball penetration |
|---|---|---|---|---|
| $218\times173$ | $.3769133\to.2862133$ | $6.547013\to6.038609$ | $.093177\to.073747$ | $.014057\to.012903$ |
| $234\times218$ | $.3768349\to.2862134$ | $6.548330\to6.038943$ | $.093733\to.073605$ | $.014165\to.013329$ |

Both holding grids returned zero maximum change for each of the six hard-rim traces at both ends. The minimum measured positive area ratio rose from $.8058$ to above $.8514$. Each reported centered radius was $H$ including the two poles. The product of maximum measured curvature with the polar diameter $2H$ was $14.733998$ and $14.734812$ on the two meshes. The curvature maximum on the second mesh is at original $(t,u)=(.03135576,5.56416830)$, whereas its metric maximum occurs at $(.43471010,.44172513)$. Curvature, distance, and ball results here concern this actual finite scientific read. A proof of the 10-percent thickness and a convergent whole-surface construction remain open.

## Paid work and objects

[Run 47279638151](https://github.com/Rogerhu12/math-research-public/actions/runs/47279638151), [job 144861789943](https://github.com/Rogerhu12/math-research-public/actions/runs/47279638151/job/144861789943), head `1f13499e593355c9dae3ce735d9fafaa735e960b`. The four new projected least-squares directions used 830, 994, 847, and 1005 material sites and 110 coupled extra rows each. Of twenty complete two-mesh trials the selected step fractions were $.58,.65,.08,.38$. The accepted controls and all four direction vectors are saved. The outer time was 25.910052177 s, including 25.164997581 s of inner program time. Previous optimization steps and hard-donor solves were not repeated.

| Member | Bytes | SHA-256 |
|---|---:|---|
| `complete-projected-spindle-on-its-fixed-metric-0.npz` | 7524702 | `8553d929dadcdc287e913180edaa31f2d6bb7be89828ebac853e3b35a35d759b` |
| `complete-projected-spindle-on-its-fixed-metric-1.npz` | 10355531 | `1c36a5c053844b1f9582872138e0d8e0446de40e81df3189e95b378e1dcee5ad` |
| `physical-projection-parameters.npz` | 5141 | `4fc3056e4b556b9059aa2b0d7578a750012135e941ab753b6cdb3cb6b9c6e5fd` |
| `summary.json` | 109469 | `82ded56cdb4f8847f52557be5fde3848b612bdd528ab321cbac05e9f08b73296` |

Artifact `15814284077` has 17,745,753 bytes and SHA-256 `4691a75ba9d2dde72b778bd4d4fee84df4821fd7cb331cc882a020af0f787f0a`. The physical kernel is `9a80f9daad3d63d090d5812b20d9dc7f6f38c0ee`, the entry is `5658b134e0cc918e616ec551ced2543127b32942`, the configuration is `899864cdb49b8e05b8295f413da4b6a50a67f37e`, and the workflow is `bad19b6570c4528ca23f2da3feffc4b678fc70c0`.
