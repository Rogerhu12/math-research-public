# Actions certificate for the second complete old theta row

The finite exact identities used in the [complete five-adic construction](2026-12-08-the-five-adic-old-vector-and-the-six-sigma-factors-for-the-second-rank-two-curve.md) were checked in the public GitHub Actions runner. This certificate records a reproducible verification of those identities. It does not assert infinitely many nonzero physical prime-index coefficients.

## Fixed inputs and execution

- Source commit: `0b07f16d3c712423a0f4dc533485098aa8df9f5d`; source blob: `3f9a2cdece80992bdef32068e3902b72106d9fcc`.
- Source SHA-256: `7fde27ff311c421e5727445dfa2c4ee232ef8eaa6b7da7167fd700e61f48b037`.
- Script: [check_five_adic_old_theta_rows.py](../scripts/check_five_adic_old_theta_rows.py), blob `c656c2ef068fa763fbe54e809d16affe60cd44b9`, SHA-256 `867e165e65c546503df08f26d0a03b72b8c122dff4df0832b5721d04a2b2bcf6`.
- Workflow: `.github/workflows/rank2-five-adic-old-theta-rows.yml`, committed in `714f26106d98e9528bc57266beb58c7f3e3385be` after the script commit `2a26f6b18b0363dd3fd5d43697671f4a8b9b9025`. The workflow uses a partial sparse checkout of the two input files.
- Successful [Actions run 48044825749](https://github.com/Rogerhu12/math-research-public/actions/runs/48044825749), [job 147403157143](https://github.com/Rogerhu12/math-research-public/actions/runs/48044825749/job/147403157143). The check ran on 2026-12-08 at 10:56:59 UTC with CPython 3.12.16 and SymPy 1.13.3.
- Canonical output SHA-256: `f99275739f781fb7cf705fd811baff0076090295010938abbdc3affd139d2606`. The workflow log contains the canonical output and its hash; reproducible output files are not duplicated here.

## Identities checked

The calculation takes place in exact rational and cyclotomic arithmetic. The five-adic two-dimensional matrix has trace and determinant both one. Its required eigenvector has the recorded slope in the fifteenth cyclotomic field, so that the selected cubic orientation is checked independently of a numerical eigensolver.

For the reference polynomial, the computation verifies its degree five, values −512 and 124416 at 0 and −4, and the entire order-three translate sum. For the two degree-120 rows it verifies polynomial degrees 20 and 19, with respective leading coefficients 1 and 35. It also verifies the complete three-rotation extraction of the target, with the exact conversion factor `1/55296` from the unnormalized translated expression.

The six division factors have norms 1, 16, 25, 36, 21 and 21. Their linear terms multiply to −2520, giving the target normalization 35 after the factor −1/72 in its sigma product. These checks retain all factors of the original old vector, rather than testing only leading terms or the zero divisor.

The hand proof gives the analytic translation identities, the local representation-theoretic identification, and the physical interpolation of the prime-index coefficient. The Actions check verifies the finite exact algebra in that proof. Neither the check nor the finitely many already certified study primes proves the still required nonvanishing at infinitely many distinct study primes.
