# R1565. Original fixed and joint folded-sphere computations

The initial quartic perturbation, complete folded profile, material coordinates and exact moving disks are given in the [geometric proof](../results/R1565-a-folded-thick-sphere-and-the-tangent-angle-obstruction-at-two-exact-disks.md). The first computation keeps the initial metric fixed throughout its fit. Each joint computation changes the initial annulus by one common displacement, whose derivatives enter the three metric differences linearly after fixing each phase displacement. The disk values and both boundary jets are held by the continuation ansatz.

The [literal Python source](../scripts/r1565/folded_barrel_gram.py) is 13058 bytes, Git blob e8eb03e93093d47d65fc6142ef9f5095b9b002d8. The original [native workflow](https://github.com/Rogerhu12/math-research-public/blob/2a6d076ab487b3433cac6b041ea3f8745c8c06e4/.github/workflows/larger-6b811939-folded-barrel-gram.yml) uses Python 3.12, NumPy 2.2.6, SciPy 1.15.3 and single-threaded numerical libraries. Set SCIENCE_INPUT to the row label and run the source to obtain folded-return.json. All jobs in [run 48501047890](https://github.com/Rogerhu12/math-research-public/actions/runs/48501047890) completed. Each job pulled 580786ae69067cb1dac31807bfc864cee09a313d and checked the three governing READMEs. Read times were 08:03:38Z, 08:03:36Z and 08:03:37Z for the three rows below on 2026-12-10.

|Input|Job|Artifact|JSON bytes|SHA-256 of original JSON|
|---|---:|---:|---:|---|
|fixed|148995160362|16380793465|8956|c16c87deffc9119780495ae9ef8fd880061352dab8f313cf64df6585fe63b25b|
|joint|148995160355|16380497699|12107|3059e5c88fbfa84619b4266e3bafc9ed891137b9227343864a155d8a154d4680|
|joint-time|148995160009|16379918886|15632|04b6fcc2100c76a1722c33b3e2d5bb246aed896f539dd03e6cf65bd0d641901d|

The physical inputs use epsilon=1e-5, round radius .32, smoothing coefficient .0005, neck radius .39 and disk parameter p=1-.9h. In the literal order (common ridge, angular order, time order, subdivisions, angular samples, refined spatial basis) the three settings are (0,3,2,8,20,false), (.20,3,2,9,22,true), (.26,4,3,10,24,true). Training uses five interior/terminal phases per horizon and at most twenty residual evaluations in each least-squares step. The preserved code fixes every horizon, alternating step, basis, stopping tolerance and initial value. Two independent grids use (15,40) uniform and (18,48) cosine sampling. Both evaluate nine phases, including the initial and terminal worlds. Four of these phases also evaluate ordered normal chords.

|Input|Terminal max of all three relative Gram errors, uniform / cosine|Terminal sampled separated normal-chord ratio, uniform / cosine|
|---|---:|---:|
|fixed|.533616 / .532300|.019257 / .018587|
|joint|.402052 / .403406|.019891 / .018736|
|joint-time|.405243 / .406415|.019290 / .019154|

At the first held positive phase h=.0625 the maximum relative Gram error already exceeds .0275 in every fit. At intermediate phases the two folded halves approach each other. The common displacement in the two joint inputs changes the initial body itself. Their initial sampled maximum curvatures reach 16.41 and 17.13 on the held grids. The strict reach bound for the specified uncorrected sphere applies only to that original sphere. The sampled normal-chord diagnostics give individual violating candidates at the computed positions. Whole-surface curvature and reach certificates would require the continuous geometry.

The final hard poses on the fixed initial metric were separately ruled out by the material meridian and its two constrained endpoint tangents in the proof. The two changed initial metrics failed numerically on the preserved inputs. A different physical relative disk motion or an initial annulus with a genuinely longer high meridian is needed before further continuation.
