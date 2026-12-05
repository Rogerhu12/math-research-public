# All observed material times improve jointly, while a third full layout remains worse than the native registration

The physical input remains the six-layout spindle of run 47509175263. The actual middle-frame metric is fixed with definition SHA-256 `c6fda4eee44eca1653e7bcdda439d109634051aad842eec2e7dae159f6e98ada`. Every change below is a material diffeomorphism, equal to the identity on both hard polar open sets. No physical support, cap, shoulder, curvature field, or reference metric changes.

The [preceding direct-spectrum run](2026-12-05-47512110756-the-complete-actual-spectrum-gradient-lowers-the-working-peak-but-a-second-layout-exposes-a-larger-one.md) reduced its first complete layout to .107211 but increased the second to .129792. This continuation promotes both complete layouts and nine dense transition fields to one objective. It optimizes the original nine-node cubic time spline with its middle node fixed at zero. Each exact-time field uses the same interpolation weights in its objective and control gradient. The 17-time and 19-time complete layouts have 6,099 and 7,259 spatial points. The nine dense fields have 5,986 points each in the two polar transition bands. The objective contains 42 nonanchor frame fields. Its 99 compact scalar basis functions act on both material coordinates, giving 1,584 free time-control coefficients.

## The paid transition fields survive the initial failure

Run [47513026085](https://github.com/Rogerhu12/math-research-public/actions/runs/47513026085), job 145652381733, restored the preceding 36 complete fields and 430 actual-reference query files. It evaluated all nine new transition fields, 53,874 points, before an uninitialized zero-amplitude time spline raised `AttributeError`. No objective minimization occurred in that attempt. The dense evaluation took 5,336,028,793 ns; total entry time including import was 5,666,648,421 ns. Artifact 15928634942 preserves all 45 source fields and the retained reference queries: 522,716,632 bytes, SHA-256 `04c9f7925b19794925764b69e2f15098c034b599a0c69333d916f50987d98667`.

The corrected run initializes the spline before the native baseline and restores those nine exact dense fields, checking their times and coordinates. It does not evaluate them again.

## A common native comparison and actual-spectrum objective

The native identity registration has peak errors .11341718456229466, .1138003807698218 and .11287765186507426 on the two complete layouts and the transition fields. The comparison threshold is their native joint peak .1138003807698218, rather than the old candidate's larger .129792 error.

The derivative includes the actual reference tensor's change at the displaced material point. The same smooth maximum, with inverse temperature 256, is applied to both signs of the true relative eigenvalue errors at every included time and point. L-BFGS-B performs 32 iterations and 35 function evaluations, ending at the registered iteration limit. Its best actual joint peak is .11173604142401317 at evaluation 33. It does not certify stationarity or optimality.

| New map amplitude | First complete layout | Second complete layout | Dense polar transitions |
| --- | ---: | ---: | ---: |
| 1 | 0.10879275751825 | 0.11130665276100 | 0.11173604142401 |
| 0.5 | 0.11020800699971 | 0.11189222557019 | 0.11201310738850 |
| 0.25 | 0.11089780118136 | 0.11250156243430 | 0.11244515448652 |
| 0.125 | 0.11186000091483 | 0.11314428928394 | 0.11266134699280 |

The amplitude-one map is selected on these three objective fields. The corresponding sampled Jacobian minima are .9670786126588168, .9671139929949875 and .9997043024234266.

For that same unchanged cubic time family, the existing directed Bernstein calculation covers 23,040 boxes and gives
\[
\det D\chi\ \ge\
\frac{323298833179410336195477092657437986134}{2^{128}}
> .950089880074584.
\]
This certificate covers the complete space and time domain, including exact identity on the polar open sets. Compact support and degree one give a global material diffeomorphism. The certificate concerns the coordinate map; it does not establish the relative metric bound or physical reach.

## The third complete layout still gets worse

A genuinely new layout has 23 times and 8,911 spatial points per time. Its native peak is .1136459034741999; the selected candidate gives .11482362974019078. Its sampled Jacobian remains positive, with minimum .9671429928914512. Thus the restored .129792 defect is reduced, but the accepted optimization fields do not certify uniform improvement over the native registration. No error near the required one part per million has been obtained.

Both image sets at every time are exactly the same as before. The previously proved pole-based material displacement and image diameter witnesses transfer because the map fixes both hard polar open sets. A newly discovered physical curvature defect in this input cannot be repaired by these label changes; the [retained six-jet audit](2026-12-05-47514564477-the-retained-physical-six-jets-expose-a-polar-transition-curvature-peak-already-present-in-the-six-layout-input.md) records that distinct issue.

## Reproducible cost and output

Public run [47513241497](https://github.com/Rogerhu12/math-research-public/actions/runs/47513241497), job 145653030617, attempt 1, trigger `8c7bbe57794aef138ed344acd509a9fde172792f`. The corrected entry blob is `48270f79b2455fe6f99e982b81b7b4754ef6397d`; input SHA-256 is `106c8d0b3ea8301991828550b0da7854fa9d3c6d894c88c8f36f283c1ec26b16`.

The run restores 36 preceding source fields, the nine paid dense fields, 430 actual-reference queries and eight old coordinate equations. It solves no new coordinate equation and repeats none of the old equations. The only new source evaluations are the 23 independent fields, 204,953 points. There are 1,632 new reference six-jet queries, 10,790,760 points, and 73 exact query-cache hits. The resulting archive contains 2,064 reference query files.

Scientific entry time is 627,220,257,543 ns; total time including import is 627,554,865,979 ns. The summary has 394,584 bytes and SHA-256 `8c3a0fe8f52bf6a1792309fec53d22c5805d30a31a2b70170732963264299dfd`. Artifact 15929509257 has 2,599,219,899 bytes and SHA-256 `ce8856acc85b8b047cf2600d98adfef612d3199a474cc66f3f6824a9617f58e6`. It preserves the actual fields, chosen controls, whole-time chart certificates, all amplitude comparisons and the independent check. Their size is recovery data, not a claimed sub-5-MB final validation mesh.
