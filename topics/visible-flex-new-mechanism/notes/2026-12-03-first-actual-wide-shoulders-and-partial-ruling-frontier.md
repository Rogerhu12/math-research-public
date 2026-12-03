# First actual wider shoulders and the separate partial ruling frontier

Root read the official logs of [run 46996961065](https://github.com/Rogerhu12/math-research-public/actions/runs/46996961065), job 143878863654. Source blob `7ece65733333e920acd91244b340c20304437a7e`, source SHA-256 `f38d688daa1b0f913608849ec9b92867895a2d1d72b092e6d0ca75ea00d24d96`, checkout `fa117c57177c94156cb054c8510f5e623bef33fb`. This evaluates two new width-0.06 physical shoulders on the already proved closed surface; it does not repeat the width-0.03 shape.

| New profile | Sampled principal-curvature peak | Inverse peak / protected diameter lower | True-address peak label (s,u) | State SHA-256 |
|---|---:|---:|---|---|
| quintic | 8.489031229334872 | 0.06385741266692897 | (0.9669365511395548,-0.0375) | `16c0eca4b9b99388881e43676ae2ed44ff39d1add150d80bc8549c8f2bcb494c` |
| flat to all orders | 9.214740550519922 | 0.05882830529867692 | (0.8811467763955609,-0.041590909090909095) | `cdea0fe47186d9d5fdd300f9d9f97f7f91cfa201b8d8da36f501cfb72dc46d52` |

Both use 72 longitudinal stations and 11 transverse stations per side, with the protected rows retained. The maximum true-column height is 0.0038656736119143855 and the minimum sampled area density is 0.9976097768035895. The common seam-only minimum ordered normal-radius sample is 0.2638832233228723, ratio 0.14304781538830005 to this run's independently certified protected diameter lower `584615230801278690470840582263/316912650057057350374175801344`. Thus the old width-0.03 seam obstruction has not reappeared in these new seam samples, but this is not a directed global lower bound for reach. Both profiles still have sampled curvature inconsistent with the target thickness. The sufficient global normal-ray test returned false; failure of that sufficient test alone is not a geometric exclusion.

The wider existence and diameter proof is independent and strict. This run locks the actual source summaries `036b25bb2157eba739bedc2d528cc5170d68a43de247a645a550f6e0838537ff` and `8adf343032fc4a71349952752478d94bcb91944b8d55abb6cadeb169d57a55c8`, true cloud `2d41d7d918d4fde56076d3cf0e2777ba607b1da60c10bd403883f9b371706732` and actual regular state `4807f06b0eaa938c264ebba95f75776b66cfd30c7a47562384fa3c04ff93abce`. Curvature values above use the returned-cloud spline and floating entropy evaluation. They are not whole-domain interval curvature certificates.

Summary 11464 bytes, SHA-256 `517004079aee15755037173ae70ce08dd0bf201e58ca57f0bf62c594d27c6c0e`; artifact 15667623154, 1109660 bytes, ZIP SHA-256 `85181c36db84f873ddae392ceabb7b9c2ebcb001b6412f945aec050104f08d71`. Outer time 9727091158 ns, contained scientific time 9224316159 ns. The full physical position jets in the actual flat state are the input for the new free-height/material-leaf design; no new Gibbs replay is needed to evaluate those finite directions.

## Separate first corrected-face ruling frontier

[Run 46986267657](https://github.com/Rogerhu12/math-research-public/actions/runs/46986267657), job 143840726000, checkout `855cc754073953ded2682e0abd238e3fc5dca53d`, source SHA-256 `2d89ce86e53f454813d7352ba397f5ded2f38f5c28543b0e4bee78d9a6e8701d`, returned 30387 corrected faces. All 192 visited whole rectangles passed, with zero held and 305 pending. `all_label_column_margins_proved` and `true_graft_vertical_bracket_proved` both remain false; the whole normal tube is injective. The actual frontier SHA-256 is `10ba457c6df8d8b6ff1649252665b842aec3ef9e2761d168cb51c7f26264f0dd`.

Summary 2700 bytes, SHA-256 `eab2c335864475b686d56f4118518513815a7f0919385bcf809e0b894a37dc84`; artifact 15668663377, 229007 bytes, ZIP SHA-256 `6ac1bbfe7c50e5db3a3077866cc29c22c24c4ff2f5083ee689aab4cabfa40e0c`. Outer time 6465796149 ns, contained time 6343304561 ns. This partial frontier is not a complete proof. The separate already published transfer argument proves the whole width-0.06 existence, so this frontier is preserved without repeating the same existence calculation.
