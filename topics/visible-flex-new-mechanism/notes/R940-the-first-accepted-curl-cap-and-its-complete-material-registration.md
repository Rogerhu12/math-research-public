# The first accepted curl cap and its complete material registration

**Numerical evidence.** Run 48734473914 continues the saved actual Gauss cap with the relative norm $Q/W-1$ and the actual angular-curl density. It accepts the first full stage and saves its physical and potential coefficients. The subsequent stage stopped when its normal matrix could not be factorized.

The retained first stage has maximum sampled relative norm error 0.08381170113727587, maximum sampled focal quantity 1.0105849014322112 and initial sampled enclosing radius 1.4661342381325764. Its common targets are $A=1.8143471955786532$ and $S=2.7851805822614697$.

The later stage had accepted additional cost reductions before the factorization failure, but it had not written another coefficient array. Those unsaved iterates are unavailable. The successor therefore reads the actual saved first-stage array. It uses corrected endpoint evaluation, a normalized damped linear solve and atomic saving after every accepted physical step.

## Saved accepted physical cap

Artifact 16497025079 from run 48734473914 has archive SHA-256

`03cbce6b394e82abe66c0f33352258303cf16547f77713cfd8f6b4e8b822a085`.

Its file `support-curl-0.npz` has SHA-256

`2cde563e9a2e42fd044e4b53c162227964161607d358712b1fb18ca84f059c88`.

The [source](../scripts/r940_solve_the_actual_horizontal_cap_with_a_direct_material_angle_curl.py) and [continuation parameters](../computations/20261211-actual-horizontal-curl-and-relative-norm-continuation.json) specify the complete physical family and shared integral correction.

## Endpoint and derivative evaluation

The [stable endpoint formulas](../results/R940-stable-evaluation-and-complete-common-area-derivatives-near-the-actual-cap-pole.md) evaluate the same potential and profile polynomials directly in their small endpoint quantities.

Run 48738177739 tests the actual saved cap. For finite-difference step $10^{-7}$, the relative derivative discrepancies are $1.175\cdot10^{-9}$ in curl and $4.511\cdot10^{-9}$ in the relative norm. At step $10^{-8}$ the full residual derivative discrepancy is $3.738\cdot10^{-10}$. The maximum change between the old and stable evaluations of the potential's fixed coefficient arrays is below $1.57\cdot10^{-12}$, and for its common-area coefficient below $1.03\cdot10^{-12}$.

The separate round-cap check gives relative spectrum error below $8.71\cdot10^{-14}$ after the orthonormal-coframe eigenvalue calculation. Earlier synthetic-test startups failed before evaluating the saved physical cap because a local test variable shadowed the height array. The corrected test and the actual-cap derivative test both completed.

## Independently reconstructed full spectrum

Run 48738160387 integrates the exact waist clock and angular one-form on the saved cap, with 16 and 32 subdivisions of each physical spline interval. Both derivatives of the regular pole correction are included.

| Time | Maximum complete relative spectrum at the finer level | Minimum corrected oriented Jacobian |
| --- | --- | --- |
| 0 | 4.905591355342105 | 0.4042564347419069 |
| 1/2 | 0.44353582096438093 | 0.849994778580854 |
| 1 | 0.6124136117143805 | 0.7948002569721409 |

The finer sampled clocks are positively oriented. Their full relative metric errors remain large. The norm equation and the local curl residual have therefore not yet supplied the requested metric bound.

Across these times, the two signed curl primitives differ by at most $7.911\cdot10^{-6}$, and their radial angle primitives by at most $7.197\cdot10^{-8}$. These are numerical integration comparisons without a certified remainder.

Artifact 16496814068 has archive SHA-256

`713e97e9addc05752b641236ddbd828c58a43d769e16b779053467afc2e37c09`.

Its saved material-chart files have SHA-256 values

| File | SHA-256 |
| --- | --- |
| `actual-angle-0.npz` | `f4f25b671af1ee69c6cf910613d147d2365631df8be1577729e7786ea562ab37` |
| `actual-angle-1.npz` | `4ed0520921648d417b6c5d19f3fd98110ca4ef2e155dbf275106948aa962920a` |
| `actual-angle-2.npz` | `8b69185393c499899282de878f5cfef5b1c989b51c164c08ca5f3d690184275b` |

The continuing solve includes the observed full-metric extrema. A further direct objective uses all three reconstructed orthonormal Gram components and their integrated physical derivatives. The completion requirement continues to apply to one fixed metric on the entire closed time family.
