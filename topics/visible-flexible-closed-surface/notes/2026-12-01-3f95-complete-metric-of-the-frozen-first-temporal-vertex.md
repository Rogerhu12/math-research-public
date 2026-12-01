# Freezing the first temporal coefficient group gives a certified whole-time closed refinement

The complete R395 material metric is fixed. Keep material registration `235212138d4118d52ebd5a16e8451cad025401c1a4245dfc244e37627de2805e`, the native closed body, and every spatial contribution through `7b60020dd3cb66f93c9c81f8f55557f82fa4c9f1b7904a1b23ebcc98b40e6d8e`. Adopt the 1,365 actual coefficients of the first time vertex, `94dc7e90453f5ccb82510b70a8eae3349d3f7e4f7580dcb326836864b24668d1`, at **every** body-frame phase. This defines a closed family on all six charts for physical time \(0\le h\le\pi/2\). The azimuth in the original material labels is \(\theta=\xi+h\). The physical rotation acts on the completed body and the four height markers act in their prescribed material locations. This family has a uniform relative Gram error **less than 0.02293**. Its direct parent has an actual point with error greater than 0.02304406014345.

## Identities and bounds

The carrier archive is `9b4b9f4598111ea926595237eb8dfba1568c75bc85faee5353de68fb8aba2a08`. The new construction always selects row zero, with 40 radial spans and 11 angular modes. The other two coefficient vectors in the carrier enter the identity check only. The archived vertex-zero forest `e34e6c0ba56419a98d291e68d513da603a1f535c4ff1adf70503a74dcc0f2c6c` paid all three normalized radial units, of total integer mass 15576890575604482885591488987660288 at scale \(2^{112}\), with both generalized spectral signs and the complete material circles. Its upper bound is binary64 `0.0229`. The independent signed Volterra inclusion audit `9b26efbd` validates the original reference enclosures at their actual resolutions. The registered meridian singular-value bound used in `d417c6a9133f6bf6a3f422c06671b99559cc3138cf48754bd6b732cfbf410ce4` exceeds 0.98034279. We use the weaker bound 0.98.

Here is a transfer using only the original **marked** vertex bound. At a fixed body parameter and a fixed vector of unit length for the pulled-back unmarked reference, write \(J_0\) and \(J_h\) for the two physical vectors after removing the common rigid rotation. Let \(w_0,w_h\) be the fixed-reference marker covectors evaluated in those two comparisons. The unmarked physical and reference parts are identical at the two evaluations. The differences consist solely of marker covectors. The four true mark disks are disjoint on either sheet. Their induced reference corrections are the rank-one squares \(w_i^2\), since the reference surface is planar on the disks. The phase-dependent chart and marker placement formulas are those of `3f95_short_waist_d2_physical_phase_marks.cjs`.

For \(p=1+k/12\), \(1\le k\le4\), and disk variable \(b\in[0,1]\), the actual planar norm of the marker differential is
\[
\frac{1}{15000} b^{p-1/2}(1-b)^5 |p-(p+6)b|.
\]
The factor follows from the physical amplitude \(10^{-7}\) and radius 0.003. The verifier divides the unit interval into 1,024 closed rational cells per exponent. It bounds the twelfth power on each cell with integer arithmetic, taking the upper endpoint for the positive power of \(b\), the lower endpoint for the factor \(1-b\), and the larger of the two endpoint magnitudes for the affine factor. All 4,096 comparisons give \(\gamma=7\times10^{-6}\) as a strict upper bound. Thus \(|w_i|\le\gamma\) and \(|J_h-J_0|\le2\gamma/0.98\). The physical marker can occur on either sheet and this estimate covers both signs.

Put \(e=0.022901\), \(s=\gamma/0.98\). The vertex receipt gives \(|J_0|\le\sqrt{(1+e)(1+\gamma^2)}<253/250\). The difference of the two physical squared norms is at most \(4s(253/250)+4s^2\). The two reference marker squares differ by at most \(\gamma^2\). The initial error against the unmarked unit direction is at most \(e(1+\gamma^2)\). Dividing by the final reference norm squared, which is at least one, yields the whole-time upper bound
\[
 e+(1+e)\gamma^2+4s(253/250)+4s^2 < 2293/100000.
\]
The supplied integer comparison allows one more \(\gamma^2\) and still passes. Its actual numerator and denominator were 13763681231998069937250 and 600250000000000000000000. Strict comparison with the direct-parent lower bound gives a complete fixed-metric improvement. The earlier direct-parent lower bound belonging to `187b` is unused.

A sharper transfer of the original vertex threshold is available when every paid leaf uses the radial-only localized marker charge. That implementation bounds both the native and registered marker support by complete radial intervals and uses a gradient estimate uniform over every azimuth, sign and phase. Its code paths are `3f95_short_waist_d2_localized_mark_certificate.cjs::setup/check` and `3f95_short_waist_d2_separated_chart_marker.cjs::allowance`. The conservative 0.02293 conclusion above is independent of this per-leaf provenance.

The opposite equatorial labels giving the R443 absolute material witness are preserved. The registration is the identity there and each new cardinal cubic and its first two derivatives vanish at that outer equator. The resulting absolute all-\(O(3)\) material lower bound is at least 0.193000000006670. A diameter upper bound, reach-to-diameter ratio, endpoint-image separation and mesh delivery for this selected family require its own evidence. The original independently varying three-vertex path has two uncompleted vertex forests. Its whole-time bound remains open.

## Reproduction

The constructor and independent marker bound are in `scripts/3f95_short_waist_d2_frozen_first_temporal_vertex.cjs`, commit `0a6c649a04ce5bd9d7b388554811a70a452b6f65`. Without arguments it checks all 4,096 rational boxes and the final upper bound. With the four optional paths it additionally binds the exact native body, registration, complete ancestry, all three carrier rows, first coefficient group and two original receipt byte strings.

```sh
node scripts/3f95_short_waist_d2_frozen_first_temporal_vertex.cjs
node scripts/3f95_short_waist_d2_frozen_first_temporal_vertex.cjs FIELD_DIRECTORY THREE_VERTEX_MANIFEST ORIGINAL_VERTEX_ZERO_RECEIPT ORIGINAL_VARIANCE_RECEIPT
```
