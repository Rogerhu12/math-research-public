# Three original closed waist fields directly measured on the equator

The 1547 field at the complete 796a metric has $\delta_{\rm mat}/D>.056406581120$. Six equator labels suffice even when rigid registration includes reflection. The [original position replay](https://github.com/Rogerhu12/math-research-public/actions/runs/46537888322/job/142268577715) reconstructed its field coefficients, field archive, target coefficients and target archive with all four original SHA-256 values. The complete continuous Gram bound, normal tube, diameter and positive image distance for this field are those of [R410](../results/R410-fixed-796a-waist-strict-refinement.md).

The six materials have equator angles $j\pi/3$, $0\le j<6$. For each triple $I$ among the six, at the two endpoint phases compute the radius
$$
r_I(X)^2=\tfrac19\sum_{i<j\in I}\lVert X_i-X_j\rVert^2
          =\tfrac13\sum_{i\in I}\lVert X_i-\bar X_I\rVert^2.
$$
For any translation and any orthogonal linear transformation $A$, centering is an orthogonal projection on triples in the RMS norm. The triangle inequality gives $|r_I(Y)-r_I(X)|\le\max_{i\in I}|Y_i-A X_i|$, where the same estimate holds after adding any translation to $A X_i$. The largest of the twenty certified radius differences therefore lower-bounds the full labeled motion against all Euclidean transformations. The [material consumer](../scripts/3f95_short_waist_material_rigid_witness.py) evaluated the six points with rational de Boor weights and interval coordinates, including the exact dyadic coefficients of the indicated archive. In every row the certified triangle lower bound equals the emitted orthogonal lower bound as a rational number.

| Original field / target | Certified material-motion lower bound | Original diameter upper bound | Strict ratio lower bound |
|---|---:|---:|---:|
| R400, 473d / e72f | $26028242299996028609297/125000000000000000000000$ | 3.689775 | .056433234655 |
| R400 second sequence, 43e5 / 796a | $52056484599992056744303/250000000000000000000000$ | 3.690204 | .056426674080 |
| R410, 1547 / 796a | $208152524560967424106239/10^{24}$ | 3.690217 | .056406581120 |

The warm intermediate labeled R406 by the new command was 43e5 / 796a. Its four actual hashes match the second R400 sequence and the warm parent specified in R410. R406's separate db3b / 04b6 field retains the bound established in [R431](../results/R431-registered-material-motion-of-four-fixed-metric-waists.md). That pair did not occur in this replay.

For a future complete position $Y$ start with the 1547 row. Suppose the changes of all six equator points at initial and final time are at most $\eta_0$ and $\eta_1$, respectively, allowing an independent rigid frame for each comparison. The same six points give $\delta_{\rm mat}(Y)\ge208152524560967424106239/10^{24}-\eta_0-\eta_1$. In particular $\eta_0+\eta_1\le.023$ and a future independently proved $D\le3.70$ give a ratio exceeding $.0500412228$. This test permits motion of the entire inner wall, loss of threefold symmetry and changes to the remaining material points. Alternatively the triangle formula can be evaluated on the successor's own endpoint labels.

The frozen workflow was `5fc2875101d34fe008530edf1c7177d54cc7cc0d`, the position producers used tree `8f8b860e7158eb6816fb7bb905f89090819f41d4`, and the [driver](../scripts/3f95_r262_waist_material_archives.py) had SHA-256 `e82a85ab116fdfd4fad9974ae9f2ea4c311213e8239ba9e198f1c43f1975f4f8`. Its material consumer had SHA-256 `6e0f8dc8273f41cd27c7b0bca7f596e7acb5f8dd9ebd4997c0d34c822d7fa0f5`. The SHA-256 of the three scientific JSON lines beginning at the first opening brace, in log order with one LF after each line, is `67f109b10633693d1ea8d6517cfd1bdd6e10dac7d48dd5200cd4380cdd84c887`.
