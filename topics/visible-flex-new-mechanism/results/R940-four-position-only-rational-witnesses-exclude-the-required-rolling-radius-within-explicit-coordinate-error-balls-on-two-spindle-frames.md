# Four position-only witnesses for the necessary rolling radius on two spindle frames

The complete moving input is the one archived at source `63645934e2fdf9b36d811b51d84c7716604af238`, configuration `3a153db089c398311cd9c44112db3901dfd3af3c`, with the static metric from the repaired initial surface. Its previously proved initial diameter lower bound \(D_0>3.55801837\) implies that any successful realization has reach at least \(r=1779/5000=.3558\). The two positive-time anchors below use the independent bare material layout of run 47635064292. Each layout has 27,852 upper positions, augmented with their 27,852 actual reflected partners.

## A finite obstruction that allows independent coordinate errors

Let the reported points be \(p_0,p_1,\ldots,p_m\), and suppose a closed embedded \(C^2\) surface contains points \(y_i\) with \(|y_i-p_i|\le\delta\). Put \(d_i=p_i-p_0\). For reach at least \(r\), both radius-\(r\) normal balls at \(y_0\) give
\[
 |N\cdot(y_i-y_0)|\le |y_i-y_0|^2/(2r)
\]
for a unit \(N\) normal at \(y_0\). This follows by first applying the open-ball inequalities at every smaller normal offset, then passing to \(r\). If \(L_i\) is a rational upper bound on \(|d_i|\), the triangle inequality gives
\[
 |N\cdot d_i|\le b_i=(L_i+2\delta)^2/(2r)+2\delta.
\]
Choose nonnegative rational \(w_i\) of sum one. A necessary condition is
\[
 N^\mathsf{T}\left[\sum_i w_i d_i d_i^\mathsf{T}/b_i^2-I_3\right]N\le0.
\]
A strictly positive-definite bracket therefore excludes every possible normal simultaneously. The finite certificate consists solely of the positions, the weights, the radius and the point uncertainty. Each binary coordinate is read as an exact dyadic. Integer square roots give upper rational \(L_i\), and the three leading principal minors are computed over the rationals. The floating normal and suggested weights only select candidates for this test. The saved positive minors can be checked using the support rows in the certificate.

## Actual finite measurements

| Anchor | Conditional certificates | Largest proved coordinate tolerance | Source ID | Three positive principal minors, rounded for display |
|---|---:|---:|---:|---|
| 3 | 3 | \(1/256000\) | 4148 | 25.80265, 0.65889, 0.00994539 |
| 8 | 1 | \(1/128000\) | 5119 | 411.47408, 6.22558, 2.66859 |

Any successful surface must miss at least one ball about a reported point in each certified set. To use this result as a counterexample for the precise analytic movie, it remains to enclose the source and every listed neighboring point within their specified tolerances. The point sets alone already constitute exact finite geometric exclusions. The searched layouts include the two halves of the free bridge. Positive reach must accommodate every subset of surface points.

A separate double-precision search of the stored positions and oriented normals, restricted to chords of length at least \(10^{-4}\), measured the two maximal signed inverse radii as \(2.8221067081,3.4741079002\) at anchor 3 and \(2.9804127659,3.5597265219\) at anchor 8. The signed maximal penetrations for radius .3558 were \(0.000009214208,0.000784443938\) and \(0.000082038899,0.000027599674\), respectively. Each traversal used 8191 target boxes and compared 3,936,013 or 3,904,428 candidate pairs including seeding. A numeric exhaustive fixture precedes the two searches. The rational point certificates above have no dependency on these extrema being sharp on the continuous surface.

GitHub Actions run 47643220810, job 146062131191, completed in 5.029877509 seconds including import. It used existing point arrays throughout, with zero surface evaluations, geometry fits and PDE solves. The original attempt 47643091591 stopped before science at an incorrect configuration checksum. The corrected workflow commit is `a2a78c5c5febc73cb0ad1d2d20681a48889fc440`, configuration blob `ff92fb022ce3607c19e9dca744eadb4cbb63ce73` and scientific source `9443fa5e176ae58409bf9620f7520cf33a79a5eb`. The oriented-box and Python drivers are `3bf7d9855363f1035222d3a2853be41bc4bb72f1` and `ed8aab2865c4d491aa4be693c2e567535883e450`.

Artifact 15984803031 has 20,428 bytes, SHA256 `7fd9f67a3eb56770a7e0ecf477e5a590da04456960d9bf3ebd23ba4907128cab`. The two files `rational-position-only-rolling-obstructions-on-the-complete-spindle-area-grid-{3,8}.json` contain each material point, its reflection flag and three hexadecimal Cartesian coordinates, all weights, chord norm bounds and exact matrix/minors. The two `both-complete-signed-extrema-of-the-bare-area-grid-{3,8}.json` files record the ordered-pair measurements. All four use the named frozen shape. New physical inputs require their own evaluation.
