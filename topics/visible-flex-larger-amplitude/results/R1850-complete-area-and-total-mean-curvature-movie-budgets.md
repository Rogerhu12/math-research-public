# R1850. Two complete whole-movie budgets with area and total mean curvature

## Retained physical input and added equations

Both words start from the exact completed R1842 word 1 state. Its file prolonged-whole-film.npz has 125618 bytes and SHA256 29cd43aef081663089a5642b2e59ee4d91fff5828d46a287ec3639b33c9e29e4. The physical meridian spline, angular orders through 8, seven time coefficients and 17 training times are unchanged.

For the actual position jets U=F_y, V=F_q and B=F_yy, C=F_yq, D=F_qq, use the same outward normal N=(V cross U)/sqrt(EG-f²). The two integrated quantities are area A and signed total mean curvature I=integral H dA. They use the actual moving surface.

For each quantity, subtract one from its ratio to the mean over the 17 training times. The new objective adds the sum of the squared ratios with weights 30 and 100 for words 0 and 1. The derivative includes variation of the mean itself. These are finite-dimensional constraints on this cubic-time family. No additional conservation claim for every merely continuous strong-C² path is used.

The new quadrature has eight Gauss nodes per meridian interval and 96 angles. It includes the true profile breakpoints and extra polar intervals. The three position-gradient contractions differentiate the actual area and mean-curvature integrands. The added 34 residual rows are retained as a low-rank update of the original spatial band system. Cholesky and the Woodbury identity solve that complete damped Gauss–Newton system.

The principal-curvature penalty is differentiated through its active generalized principal direction. The formula has no division by sqrt(H²-K). The inherited value still evaluates sqrt(max(H²-K,0)+1e-18). This small regularization has not been presented as an exact nonsmooth spectral calculation.

## Preflight history and all original budgets

The first preflight run 48727092990 failed before optimization. A central finite difference disagreed with the selected principal-curvature derivative. A second preflight run 48728006566 had an incorrect acceptance guard and was stopped before any accepted step. Both complete pairs of artifacts remain retained.

The final preflight checks decreasing increments and the two one-sided differences. For word 0, the central discrepancies at increments 1e-5, 1e-6 and 1e-7 are .006693633710941133, .00019989204294003707 and .000003158507227780244. The selected derivative is -.0033388748978344825. For word 1, the final discrepancy is .000003155339049591699 and the selected derivative is -.0232770356620211. Both final predictions lie between the corresponding one-sided values within the stated tolerance.

The refinement substantially reduces the discrepancy. These observations do not establish that the coarse discrepancy was caused by an active-branch singularity. No fitting step was repeated during these preflight repairs.

Each original budget then completes all 48 accepted steps. Every accepted step saves a checkpoint and its completed count. The original physical trust limits remain .15 for position change and .25 for the relative first derivative.

| word | initial new objective | final objective | accepted steps | last damping | last physical position step | last relative derivative step |
|---|---|---|---|---|---|---|
| 0 | .04971316583250333 | .04727232006006696 | 48 | .4590946091005472 | .0000015607693233831987 | .00002736087369489359 |
| 1 | .050830064151488726 | .046850420915635405 | 48 | .0012666190695012547 | .00045648929486807627 | .0032063127885834306 |

These objectives include different weights. Their values are not a comparison of a common objective between the two words.

## Independent actual-surface checks

The independent surface grid has seven samples per refined meridian interval, 44 additional polar latitudes, 192 angles and 65 cosine-spaced times. The integral check uses 12 Gauss nodes and 192 angles. The exact complete arrays and every accepted step remain in the native artifacts.

The three entry errors are normalized by E0, sqrt(E0 G0), and G0 of the actual initial surface of the same word. The operator error uses its complete initial Gram matrix. The support column is N dot diag(1,1,1/2)(F-.32N), inherited from the original ellipsoidal tube sufficient condition. The radius is the actual distance from the central origin. All entries are sampled diagnostics.

| word | time | meridian | mixed | angular | operator | maximum absolute principal curvature | support | radius | marked half chord |
|---|---|---|---|---|---|---|---|---|---|
| 0 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 3.378837275303189 | 0.0002147695484486789 | 1.5959296164043537 | 1.323273210833047 |
| 0 | 0.49999999999999994 | 0.003727378038815396 | 0.0015596549792490223 | 0.0036900602400033672 | 0.0037342825409356194 | 3.1343254764541526 | 0.507222028447529 | 1.6741098152432343 | 1.0027179331255414 |
| 0 | 1.0 | 0.004502675506065905 | 0.002254113953624638 | 0.004946449530883381 | 0.004992253145259108 | 3.2330882483493335 | 0.10138434380963451 | 1.7165221853323231 | 0.6777052396503436 |
| 1 | 0.0 | 0.0 | 0.0 | 0.0 | 0.0 | 3.3968953787414735 | 0.00023162103309082305 | 1.5959496475825645 | 1.3232750408505598 |
| 1 | 0.49999999999999994 | 0.003716690830210174 | 0.0015386048418525714 | 0.003650005647563504 | 0.0037183426210044674 | 3.139022809780262 | 0.5069915283939395 | 1.6757344229707736 | 1.0028889532310963 |
| 1 | 1.0 | 0.0044217783701499406 | 0.002244981843850292 | 0.004923170045265264 | 0.004966710861838902 | 3.2009596347333016 | 0.10354556200195442 | 1.71812722761796 | 0.6777043387149814 |

The initial Gram error is zero by definition. The half-time operator discrepancies remain .0037342825409356194 and .0037183426210044674. The initial sampled maximum curvatures increase to 3.378837275303189 and 3.3968953787414735. The endpoint and intermediate values do not supply the required tube or one-part-per-million common metric.

| word | time | area | signed total mean curvature |
|---|---|---|---|
| 0 | 0 | 26.849890587375874 | -19.726893560725127 |
| 0 | .5 | 26.848649784836695 | -19.73144319012872 |
| 0 | 1 | 26.84981488742254 | -19.726797860203583 |
| 1 | 0 | 26.88610492028188 | -19.739677372538424 |
| 1 | .5 | 26.883914588770313 | -19.742334991705118 |
| 1 | 1 | 26.88600319009963 | -19.73966378095359 |

The integral constraints remain visibly nonconstant on the independent quadrature. Their small endpoint differences do not establish constancy throughout the movie. Both full spatial metrics are still design variables, so this result also supplies no frozen-metric convergence sequence.

## Immutable source and complete outputs

The [full producer](../scripts/r1850-integral-balanced-whole-film.py) retains the exact inherited source and state checks. The workflow is .github/workflows/larger-6b811939-integral-balanced-whole-movie.yml with blob 0b5dd75d983d2ef00262045841dfd08ce3a9b662. The [completed native run](https://github.com/Rogerhu12/math-research-public/actions/runs/48728518257) is triggered by commit 62fabc1ac57abeb31fb0af82fec2478b994922a4.

| word | job | artifact | ZIP bytes | ZIP SHA256 |
|---|---|---|---|---|
| 0 | 149791880258 | 16496470549 | 285648 | 685e4d92c549da636c38cb086bdf210dbfd487eaaa0b48d40326ca175b62b440 |
| 1 | 149791880645 | 16495749616 | 285598 | af5db0d6357798296770b296e3a5ec10272d92f3a9b2e7c14470c5ac2b558581 |

The artifact names are larger-integral-balanced-whole-movie-WORD-48728518257. The final file integral-balanced-whole-film.npz contains case, knots, tknots, controls, history, readings, y, times, length, weight and integrals. The checkpoint integral-balance-checkpoint.npz additionally identifies the completed step.

| word | final bytes | final SHA256 |
|---|---|---|
| 0 | 126797 | 80070a8a1be703bb37fe2c6124dcc11dc98141a3b8aee1eed29e46f4fefb4c27 |
| 1 | 126791 | 2cb4758dc490e1c6eefefe6935dca46ea55f742cc6381c887e0f5b06110de3b5 |

The earlier failed preflight inputs and outputs are preserved as follows. Each name uses larger-integral-balanced-whole-movie-WORD-RUN.

| run | word | artifact | ZIP bytes | ZIP SHA256 |
|---|---|---|---|---|
| 48727092990 | 0 | 16491389834 | 41861 | d6b34171fa668606b53fa48e9d7eb6be0e0213ca5a04b5b637c666622726ad40 |
| 48727092990 | 1 | 16493190375 | 41860 | 9c917da6ee6a66442fa76e6c7a259491ed79d87ea2c93c6829f09e5c684a6ecb |
| 48728006566 | 0 | 16492991735 | 42023 | 99a12af08f51faf03fcc620c45fbdd8601434de2db58a4d311010f2632877773 |
| 48728006566 | 1 | 16492859501 | 42024 | 2b0622ec4463cb07aa815f2a280c78f074d3bff7658501f721f698198ae51101 |

Both original optimization budgets are now fully accounted for. Any continuation starts from the corresponding retained 48-step state. A different representation or physical input must be identified explicitly and must pay its own complete-surface checks. This result remains a failed common-metric and thickness experiment.
