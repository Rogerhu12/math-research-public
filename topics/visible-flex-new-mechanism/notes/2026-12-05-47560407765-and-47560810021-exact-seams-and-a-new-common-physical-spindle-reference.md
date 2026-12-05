# Exact joins of the fixed spindle input and replacement meridians

The evaluator of the 475273 initial reference reads two dyadic Bernstein meridians from `outer-real-meridians-0.npz`, and checks two more stored periodic Bernstein traces against reconstructed frozen angular sections. The stated quintic interpolation was constructed from nodal jets, but its independently rounded controls govern the actual archived polynomial. Run 47560407765, job 145800122683, compared its physical sided jets as rational numbers. An earlier input audit 47560195695 stopped before comparing a single seam, because five repeated clamped knot intervals have width zero. The completed audit discards only those empty intervals.

| Source | Nonempty spans | Nonzero value, tangent and second derivative jumps | Maximum absolute jumps |
|---|---:|---|---|
| First spatial meridian | 277 | 1, 256, 268 | 2.23e−16, 1.790170, 7.338942 |
| Second spatial meridian | 277 | 2, 255, 264 | 1.12e−16, 1.763498, 6.694168 |
| First frozen angular profile | 2048 | 0, 1301, 1661 | 0, 3.55e−13, 4.73e−10 |
| Second frozen angular profile | 2048 | 0, 1300, 1681 | 0, 3.58e−13, 4.72e−10 |

The periodic cubic primitives on the original native shoulder do have the required reflection inputs at its waist. At the exact radial node zero the angular second-derivative sources are constant and the stored means give vertical position zero, horizontal radial tangent zero, vertical radial acceleration zero, and vertical radial tangent one. Subtracting the constant average source and integrating twice with the prescribed means proves these identities for the full waist. The audit concerns scalar source curves before support blending, radial gauge and further space maps. It distinguishes these source jumps from actual final-surface jumps after a possibly saturating physical gauge.

The second run, 47560810021, job 145801400008, merged the nine positive intervals of width at most `1e-11`. Together they have exact width `3/2251799813685248`. On both axes, one representative per cluster and only the two neighboring regular pieces determine the position, derivative and second derivative attached to that node. A single rational quintic Hermite polynomial uses each resulting pair of endpoint jets. Each frozen angular field has a single common periodic jet.

Both old and new rational partitions are subdivided at every point of their union. The convex hull of the Bernstein differences on each resulting interval bounds each derivative. This compares functions at the same physical height.

| Input curve | Value change over regular intervals | First derivative change | Second derivative change |
|---|---:|---:|---:|
| First meridian | <3.784e−13 | <2.851e−10 | <4.055e−7 |
| Second meridian | <2.981e−13 | <2.249e−10 | <5.037e−7 |
| First frozen angular profile | <3.283e−16 | <8.259e−13 | <1.523e−9 |
| Second frozen angular profile | <3.306e−16 | <7.136e−13 | <1.396e−9 |

On the microscopic intervals the corresponding **value** changes are below 8.78e−17. The first and second derivative comparison costs can be as large as 5.737 and 7.206e17 there. Global comparison of the old surface curvature, reach, metric or its associated PDE trials consequently requires additional analysis. The uniform change of the two scalar widths by itself does not yet quantify the full surface Hausdorff change after transforming the support and native shoulder.

Artifact 15949672664 of the audit is 1,791 bytes, SHA-256 `274dbfb411aefe8e16c6c033c6c09fb55eb7d257e308f63b73a7fbd420e180ff`. The new source definition `rational-shared-hermite-spindle-input.json` has 972,844 bytes, SHA-256 `5cdc2bc6851c22f09c3293934fd40f78e16e621be9c91be70a3e2b5783395313`. It and all rational upper bounds are in artifact 15949139556, 261,352 bytes, SHA-256 `c535461fb143602d63f99c6e9010f270acf8257447cb80479459cb75c89b97b9`. The accepted controls of the old movie remain documented as that older input. The new entire movie uses its own resealed initial physical surface at every time and obtains its reference metric from that same surface.

Source implementations are [the exact seam audit](../scripts/r939_audit_the_exact_dyadic_second_order_joins_and_both_true_reflection_traces_of_the_fixed_spindle_reference.py) and [the exactly compared replacement](../scripts/r939_merge_numerically_coincident_spindle_stations_and_rebuild_single_valued_exact_rational_hermite_traces.py).
