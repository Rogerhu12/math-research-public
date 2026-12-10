# Full three-component least squares and nine positive static tensors on the certified quarter-step torus

The two computations use the physical quarter-step whose continuous tube and endpoint bounds were closed in commit `80941733ff523fa43e9c317fe36ac008981f9e91`. Its initial diameter is below 2.582101506, its two signed material displacements exceed 0.31006050 and 0.57829039 times that diameter, and its absolute image displacement exceeds 0.20124763249. The directed marked-period test on this physical path already forces a common relative metric error above 0.07652456864 for every registration continuous from the identity.

## Full metric and physical directions

Run `48442755559`, job `148798457724`, used source `9b8b5a109cf6e3650b188359f1eea7b1779a5e30`. It used 94 times, 621 material sites and all 175122 symmetric metric entries to price 40040 world and registration coefficients. The unweighted linearized objective fell from 0.0138757751 to 0.0021240110. The version concentrating more weight near high residuals fell from 0.0294160228 to 0.0025057648. The adjoint checks were below $7.1\times10^{-15}$. Both solves reached their 96-iteration limit.

The subsequent constrained program had 375 variables and 18190 rows. After 25000 iterations its largest violation was $5.633645\times10^{-5}$, above the $10^{-5}$ acceptance bound. The program returned no eligible direction, and the physical line search took zero steps. The finite parent peak and RMS on that job's independent grid were 0.37275723 and 0.11777600. Artifact `16355290141` contains 28807 bytes, SHA-256 `6b650c848717dfa51c874796d4c42562a05bfec1e6caa36d88b81d82153a65b6`.

## Static comparison tensors

Run `48442770053`, job `148798510093`, used source `6627df3814a2513114c073c0bbeaa55b35f7b4b5` and the tensor jet kernel `af7e904ad4dc07838d0d7383dc3e124e6afc7730`. A nonnegative cubic partition weights 63 fixed-frame positive semidefinite additions. The retained positive base fraction is at least three quarters before applying the single constant area factor. Checks of the curvature, harmonic and log-area derivatives had relative or absolute errors below $10^{-9}$ under the recorded normalizations.

Nine updated tensors reached independent evaluation. The baseline peak was 0.35142813 and its largest measured discrepancy from the evolving marked harmonic matrices was 0.11457951. The second update gave 0.35253910 and 0.09736661. The ninth gave 0.38337494 and 0.07848426. Across the same endpoint comparison the sampled maximum normalized absolute curvature went from 0.56852395 to 0.47858108 and the numerical positive curvature integral from 18.23744237 to 17.40080811. No updated tensor improved both the independent peak and the harmonic discrepancy. The selected index is zero. The grids differ between the two jobs, so use each paired comparison on its own samples. Artifact `16354023219` contains 22414 bytes, SHA-256 `dbd4c47b109a59e523158b9401eccf253954e8c5488a83197f394ae2f7039ca0`.
