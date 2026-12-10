# Moving the free arcs to avoid an interphase shortcut

Numerical evidence. The [script](../scripts/r940_physical_repair_of_the_four_normal_ball_gaps_on_a_closed_material_ribbon.cjs) and [parameters](../computations/20261210-a-rolling-return-whose-remote-labels-avoid-the-four-normal-ball-shortcut.json) for run 48674804938 use the same lower-level [integration script](../scripts/r940_close_the_actual_flat_material_strip_around_the_scaled_moving_roll_by_changing_rulings.cjs) as the [first rolled circuit](./2026-12-10-a-real-flat-return-can-pass-the-local-tube-sample-and-still-force-a-cross-time-shortcut.md). The reduced closures have period 24 and preserve the original scaled roll. The last 18 controls move the rulings, and the first 18 change the integrated physical turning.

For points of relative displacement $d$, unit normals $n,m$ and trial radius $R$, the largest distance between the two signed centers at one point and the two at the other has square
$$
 |d|^2+2R\max_{\sigma=\pm1}(R(1+\sigma n\cdot m)+|d\cdot(n+\sigma m)|).
$$
A distance at least $4R$ precludes a common point in all four open $2R$ balls. This is a sufficient test for avoiding this particular shortcut, with no converse assumed. For material separations at least 4.35 in the flat periodic coordinates, activate offending pairs on the return and against the roll. Freeze maximizing signs during the local solve, use $R=.931$ with .007 extra distance, and remeasure on the actual new material positions. The ordinary opposite-side contacts, focus and terminal frame have separate residuals.

The active solves treat 29, 2 and 2 nonnegative phases at the three levels. At the last level with 225 signed phases, measured closure norm is at most $3.12\cdot10^{-14}$, return curvature peaks at 1.054474, and the least reported opposite-center radius is .939932. One nonnegative phase, $t=.2457142857$, still misses the stronger guard. Its sampled pair at $(17.470558,.055)$ and $(7.098452,-.055)$ gives 3.721888 versus 3.724 required. A different material sampling gives 3.718304 for the least recorded remote configuration in its distance range. The method is sensitive to site choice.

For the independent shorter-radius $R=.928$ check across 76 phases, 454 material points produce 728211 tested comparisons with valid four-ball path bounds, maximum alternate chord divided by that bound .882369. The former large violation is absent from these samples. The initial open diameter sample is 8.00828 and the inner-center requirement is 9.19501. This is neither a sufficient closure test on the missing surface nor a continuous tube estimate. Nothing infers a bound at untested points from the ratio.

Generated outputs, run artifact 16468023383 with SHA-256 d23ec19e4b0c85d1e8bc8e8e35e5f62bb568ae5a71ba2f32229b7b4204faecc8. Individual JSON files by SHA-256

- `before.json` 735b6175876d053b1e37270276664524cb88ef502c6f4a73a0785f95f9f1f080
- `wall-0.json` c14dfd5c004f2a0ab8279e4c90de1565ec2779ec51434f936762dbd9c32dca4d
- `wall-1.json` 46ffd244d85a3f3e88e2f5a7a8e1789457267d055dabac232ffec1ec0f4c0e5b
- `wall-2.json` 3d1f00413d9f418d7d373d29e2756ca2ff771fb5efe29a8079423f2331d8cf1a
