# A complete R395 refinement retaining the three temporal groups

Use the original R395 metric, the closed spatial ancestry through `7b60`, and the original material registration `235212138d4118d52ebd5a16e8451cad025401c1a4245dfc244e37627de2805e`. The three coefficient rows are those of `9b4b9f4598111ea926595237eb8dfba1568c75bc85faee5353de68fb8aba2a08`. Let \(c(h)\) denote their original piecewise S5 interpolation and let \(c_0=c(0)\). Define the added Cartesian group across the complete meridian by the exact expression
\[
 c_s(h)=c_0+\frac{3}{2048}\big(c(h)-c_0\big),\qquad 0\le h\le\pi/2.
\]
This is a new physical family with a fixed specified temporal amplitude. The original three time slots occur with their original distinct coefficient arrays. All preceding physical groups, the actual material map, the two reflected halves, the stationary markers and their reference metric are those of the closed parent. Each time polynomial has its original endpoint first and second derivative conditions.

**The whole fixed-metric Gram error of this family is less than 0.02303.** Its direct static parent `7b60020dd3cb66f93c9c81f8f55557f82fa4c9f1b7904a1b23ebcc98b40e6d8e` has a true point with error greater than 0.02304406014345. This compares two complete families on all material points and physical times. The original three-row field at amplitude one still has two outstanding vertex certificates.

## Proof

The first-row field with the independent temporal displacement held at \(c_0\) has a complete marked Gram upper bound of 0.02293. The separate proof uses the original complete vertex-zero receipt and all four actual marker profiles. [Frozen first vertex](2026-12-01-3f95-complete-metric-of-the-frozen-first-temporal-vertex.md)

The original consecutive-row derivative certificate has SHA-256 `d417c6a9133f6bf6a3f422c06671b99559cc3138cf48754bd6b732cfbf410ce4`. Its two penalties are less than 0.000113 and 0.000038 respectively. The consumer `3f95_short_waist_d2_temporal_gram_variance.cjs` bounds the maximum squared Frobenius norm of the difference of the two actual derivative columns in the unmarked orthonormal frame. It then divides by four times the squared lower bound on the singular value of the original registration. This bounds one quarter of the squared derivative difference in the target frame. Adding the positive semidefinite reference marker term cannot reduce the squared length of the test direction. World rotations preserve the column norms. The change in the physical marker vanishes when comparing these two families at the same time and material point.

Thus at every material point the normalized operator norm of the first consecutive difference is less than 0.0213, and that of the second less than 0.0124. S5 is increasing from zero to one. On the first time interval the deviation from the first row is at most the first bound, and on the second it is at most the sum. The scaled first derivative consequently differs from that of the frozen body by at most \(\eta=(3/2048)(0.0337)\). This estimate also holds where the material registration moves points. No comparison of differently registered time slices is needed.

For each marked unit reference vector, the frozen physical tangent has length below \(253/250\). Directly expanding the squared norm of the perturbed tangent gives
\[
 \varepsilon_s < 0.02293 + 2(253/250)\eta +\eta^2 < 0.02303 .
\]
The last expression before rounding out is the rational 241486189521025000000/10485760000000000000000. All integer comparisons, including the 4,096 marker boxes in the frozen-field estimate, were run. The 3/2048 is part of the physical definition. The group evaluator encloses that expression directly and introduces no new rounded coefficient archive.

The outer equatorial row is unchanged, since every added physical cubic vanishes there with its first two derivatives and the material registration there is the identity. The same labeled opposite-chord argument gives absolute all-\(O(3)\) material separation at least 0.193000000006670. This argument does not supply the diameter, normal injectivity radius or separation of the endpoint images for this particular family. Its own certification of those quantities and mesh export remain open.

The source is `scripts/3f95_short_waist_d2_scaled_independent_time_family.cjs`, commit `6ecdd55ea1407ea60bebec71551c73f684306535`. With no arguments it verifies the scalar and marker estimates. Supplying the field directory, temporal manifest, vertex-zero receipt and variance receipt also verifies their complete identities.
