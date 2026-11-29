# Fourth-Jacobian line search and a closer original R87 continuation step

The original fourth-Jacobian line search at λ = 0.512 returned its fifth nonlinear Newton assignment at `α = 2^-11 = 0.00048828125`. Exponents 0 through 9 violated the Frenet domain during the nodal RHS. At exponent 10, every node, midpoint, and positive off-midpoint sample passed. The negative off-midpoint group encountered Frenet margin `-5.210874706974107e-05`. At exponent 11, all original domain evaluations returned and the original strict affine-invariant cost test passed.

| Original quantity | Before trial | Accepted trial |
| --- | ---: | ---: |
| Squared direction norm using the fourth Jacobian | 79329949637.41457 | 79252487081.72636 |
| Maximum absolute equation residual | 0.013115318603895145 | 0.013123340910522531 |
| Full 1,716-interval maximum Lobatto RMS | 0.6860485414221666 | 0.6857524969613447 |

The strict upper cost was 79314455506.626. The trial solve used all 1,715 QR pairs and two refinements. Its normwise backward error was 9.0179263992954e-25 and its componentwise backward error was 1.0. The worst RMS interval is still `[0.119375,0.12]`; 24 intervals meet the one-insertion criterion and 1,686 meet the two-insertion criterion. The original RMS tolerance is `2e-7`. The latest full field has SHA-256 `caf95f7a007c35041c053f35a101c5ed33f8d337bfd34618a6ae29bbba1748a3`, the decision `9437d9d5825651aef85f7210ae7719973900ac080f2a4cc11e78815da8c9632f`, and the complete interval RMS array `1706c243cf715ee906a2e2ebfe184dc2375fc684980cbffe47c49c82ce55ac85`. The field is retained at `f9f458c8-M48-fourth-Newton/trial-11/iterate.npz`. Replay its full RMS with `resume_f9f458c8_mesh.py CANDIDATE LINE_SEARCH OUTPUT --accepted-trial 11`.

The last two complete assignments used step lengths `2^-13` and `2^-11`. Together they moved the maximum RMS from 0.6861225666429959 to 0.6857524969613447. This motivated continuing from the last strictly accepted λ = 0.256 field on a closer target while preserving the λ = 0.512 unaccepted nonlinear state and factor.

The original cross-mode predictor returned an unaccepted M48 initializer at λ = 0.32. Its two sources are the actual strict λ = 0.128/M24 and λ = 0.256/M48 BVPs. Their physical profiles, full source hashes, geometry, frozen angular chart, metric/boundary gates and q = warp = 0.012 agree. The left source was lifted to M48 in its own physical core and common radial coordinates. All six reference-jet comparisons passed at 101 radial and 4,640 angular points, with maximum discrepancy 4.669540497562317e-15 and radius discrepancy zero. The source grid union has 1,717 nodes and the secant multiplier is 0.5. The full initializer has SHA-256 `21d9eb398322ceb04a14115155bcda60264f6443861877edb0003474e816067b` and its predictor report `fea973ad4b357ce1e8c04cb4c929e44bb71c3084359a747c5a1eb462eb23b81a`. The ordinary full M48 design stage started from that field with all original tolerance and metric checks.
