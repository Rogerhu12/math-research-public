# Five completed finite-path budgets on two different torus inputs

**Status.** Numerical diagnostics of the complete prescribed budgets. The pre-bent polar graph has two known exact endpoints. Its finite intermediate ansatz missed the common metric. The three newly designed closed tori missed both the requested four Jacobi returns and the registered finite metric. These observations apply to the frozen choices below.

## The actual pre-bent graph

Use the [original two-mode source](../scripts/20261210-gqrz-periodic/polar_resonance.py) by Git blob `4e776e0a657ed42cd43f32b61bba65f8a08c323c` (6648 B, SHA256 `90f5cc95243df3b790d085a1f6a52ce3e0d537962a78f4bcf9aaa4c383b7c5cd`). Interior angles are modes 3 and 6, relative amplitude $7/20$. In the archived program the scale is $R\sqrt{C/\mathrm{slack}}/12$, the copy separation is $3/2$ and the two positions are $F\pm (5/4)V$ on the fixed pre-bent metric. No phase changes this input. The nine phases are $j/8$, $0\le j\le8$. The two training grids are $28\times40$ and $42\times60$, with separate larger world evaluations. Each of the seven intermediate heights has its own nine-step budget.

The original complex horizontal primitive in [the first source](../scripts/r1554/polar_prebent_original.py) lost the imaginary component in SciPy's real cumulative Simpson implementation. The first run returned a spurious endpoint Gram discrepancy near .83017. Its world geometry is invalid. The source and its original return remain identified below. The [corrected source](../scripts/r1554/polar_prebent_checked.py) integrates the two real components separately, checks both known endpoint positions, and archives the actual fitted coefficients. The operator, physical constants, phase grid and original budgets are otherwise unchanged.

| Phase | Corrected coarse whole-band three-Gram discrepancy | Corrected finer discrepancy |
|---:|---:|---:|
|0|$9.45\,10^{-8}$|$1.84\,10^{-8}$|
|1/8|.051237|.048819|
|2/8|.234344|.202731|
|3/8|outside positive projected-metric domain|.594319|
|4/8|1.103271|1.103270|
|5/8|outside positive projected-metric domain|.692747|
|6/8|outside positive projected-metric domain|.202342|
|7/8|.051026|.048624|
|1|$9.45\,10^{-8}$|$1.84\,10^{-8}$|

The finer endpoint horizontal-position discrepancy is below $1.64\,10^{-10}$. The sampled initial principal curvature exceeds 9.1548. The initial body contains the outer graph rims with horizontal diameter $2R>4.85$. Thus even the initial principal-radius budget $10/D_0$ is missed by the sampled geometry, independently of the seven intermediate discrepancies. No interpolation of these numbers supplies a continuous solution.

| Source Git object | Original native run and job | Actual UTC read of main | Original scalar JSON | Original ZIP artifact |
|---|---|---|---|---|
|`77d0b357dbe27659cccac55e64cd0ab78ebfcbcc`, 7776 B|48474698774 / 148907290420|04:48:19 at `66dbc22f5cc6b83dab24c1e5e06a0b42e455fa27`|4690 B, `092869b74561a668f58d3ceee647faaabdf084df3d5e4fbaa0fd7b06c0680bf3`|16367286768, `043f733b8c93a3645c05bbc0318ace4311e3f9ec5ab421a751ed10de2d7373a1`|
|`c161f8653fddd2a717c2d6ca5bbcb851d8883d9c`, 8232 B|48474967583 / 148908179295|04:50:30 at `4d50c99610f297cd5969a1f3e67423e5bf64c317`|16576 B, `1c3573c1c0fc13974dad4d52b1c2467ab2f2f7b9117932f58d6314541436d9aa`|16366283874, `121dcbb797fca4a743320d8d000deef8346bb08d66cd2715e29e1c0ae4250b9e`|

Source SHA256 values in table order are `7860504b5d467e3a7910b87ad7e69e2d6361e98b71c3faf10ec2c475cdab1033` and `13b004474277d79a2b807f55a0d820100fb87acfbdb6c2901297e9a8c0b284bf`. Both runs used the global-spectrum workflow outside this topic, and all three README comparisons were empty. The corrected workflow is immutable at `797d0e897e336fd22266a3650f5116ae618a6fba`.

## Opposite angular phases on three genuinely closed physical tori

The [literal algorithm](../scripts/r1554/dual_meridian_four_returns.py), 11872 B, Git `b5f2211003d9d99175f73ada5e184712c5f153de`, SHA256 `e9c97d2c4eac3b387cf26b88b545928cfa1ee16c6aad315e2e56139f0f074592`, uses the fixed R1367 cosine meridian and the sibling R938 whole-period Hodge solver. The original [native control and dependency restoration](https://github.com/Rogerhu12/math-research-public/blob/43e05c8043053736eeb49d03846c8adc6decd6f8/.github/workflows/larger-6b811939-dual-meridian-hodge.yml) verifies both inputs by Git hash. The meridian input is `44f354b2cd146b3acb377ffd5e6aa4ebf9d5370e`, 2216 B, SHA256 `c4c18bda7349b065cc51c1a0d66bfb48f2373edeaa4465043e5b6bf3b2ab642c`. The Hodge input is `57d58c460e5bef05e8957bcd69c88c3d61dcace7`, 26208 B, SHA256 `bcd707e102b12b6615ed96e6baacef29da644bcd51d3d9a206a87bbc0ccf186e`. The three files restore under the names specified in the workflow; the solver uses NumPy 2.2.6 and SciPy 1.15.3.

Each word pairs mode 2 with one of modes 3, 4, 5. Ten true meridian cosine amplitudes are shared across all four projective Dirichlet conditions, from two modes times two height-monotone halves. Two independent initial seeds get 70 function evaluations each, using the true return and geometry penalties on the same design. The lower-budget returns use 193 Runge–Kutta steps. The selected physical word independently checks the same four returns at 769 steps. The chosen functions retain longitudinal Fourier indices through 38, defining a smooth periodic world even when the attempted exact Jacobi field fails to close. At each of the two physical amplitudes the two angular phases are opposite. Both $97^2$ and $129^2$ grids evaluate the same frozen word on all nine phases. For the Hodge registration the program solves for independent periodic flat charts, includes both harmonic periods and the pointwise density, and takes both generalized Gram eigenvalues on $41^2$ common labels. The phase-zero comparison uses the actual amplitude-specific starting world. The displayed diameter is the undeformed meridian sample used only to define physical amplitude, not a certified whole starting diameter.

| Second mode | Evaluations for each seed | Max absolute finer return, selected four | Diameter scale | Max nine-phase finer Gram at .08 / .28 | Max sampled material lower at .28 |
|---:|---:|---:|---:|---:|---:|
|3|14, 17|.197481|4.870257|.428765 / 4.582702|.369402|
|4|13, 13|.160853|4.863847|.783846 / 7.158707|.369727|
|5|14, 23|.137312|4.805293|1.088482 / 10.278071|.289854|

All jobs in run 48483417916 completed; three-rule diffs were empty at `43e05c8043053736eeb49d03846c8adc6decd6f8`. No four exact returns, registered isometry, certified unmarked difference or quantitative signed tube follows. These words are separate from the R1367 physical instance. The complete physical coefficients are in each original JSON and NPZ as applicable.

| Second mode / job / UTC read | JSON bytes and SHA256 | Fixed NPZ SHA256 | Original ZIP ID and SHA256 |
|---|---|---|---|
|3 / 148936338343 / 05:56:57|20736, `a3b0e641d0d70aeba54f8101521eb5ddff0b8404b56dfeb9274714ba4e1bebbd`|`49ef56d8f129dc87c6a6af56167dca294ff3eb049b0e0dee14801a32341af708`|16371323268, `d0633482a24dc7b639934a41f333406300ce9ed0b7361c282ecf36848102195c`|
|4 / 148936338408 / 05:56:59|21038, `7d98bdc5c62e9c3842bf703c02a536a622835be34a6de6c1b4a60f7524d39dc1`|`6f6e4c47d8fb8965c04147d938fb482642a5850e7e8e2bb2b2230eb9c011bb83`|16370878939, `a1f7a2db7350543e96dfd99f2fc265a8a3e28fa0ef9d1833b387cf7f51ab7d46`|
|5 / 148936338031 / 05:56:57|20699, `39a763c253ad824fab61181ba5f4d6f2022984d22ee147da26ff92ab564e0fd3`|`ee8856effe05a159077d5767f1f33cc3a0de82e6264be0d34aa1785e97167f8c`|16371980172, `929067bc29b60bafcd0f06cb727f2bc85f943a957c487b3adfb7a2f9e2c9b3c2`|

The remaining global problem requires a genuinely different fixed input or a convergent solution of its complete equations. The terminal hardware and standalone low-mode fits cannot supply intermediate isometry.
