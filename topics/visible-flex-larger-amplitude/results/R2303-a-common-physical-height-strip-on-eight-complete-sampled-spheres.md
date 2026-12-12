# R2303. A common physical height strip on eight complete sampled spheres

**Numerical result.** The open height interval $.073<z<.323$ survives the same whole-sphere screen at eight positive times on the finest of three independent material grids. At each observed point within that interval the actual K is below $-.05$ and both physically unit asymptotic directions satisfy $|dz(v)|>.05$. The table gives the largest surviving band at each time in this screen. The final column is the smaller of the two signed products $dx(v)dz(v)$ over the long native-material ring sampled with $K<-.03$.

| Time | Padded height interval ($K<-.05$) | Lowest signed product on $[.262153,1.548275]$ |
|---|---|---:|
| 0.01953125 | $(0.072358,0.410367)$ | 0.1179811 |
| 0.015225383132953851 | $(0.072358,0.410489)$ | 0.1155866 |
| 0.0234375 | $(0.072358,0.410253)$ | 0.1201818 |
| 0.125 | $(0.072359,0.406549)$ | 0.1877361 |
| 0.2730435313490123 | $(0.072359,0.398550)$ | 0.3263391 |
| 0.51953125 | $(0.072360,0.378942)$ | 0.4765334 |
| 0.7566990905482439 | $(0.072360,0.353911)$ | 0.1930960 |
| 1 | $(0.072360,0.323562)$ | 0.0498844 |

**What was checked.** Reconstruct the true R2151 fine position and its second fundamental form. On both shoulder and regularized disk charts, diagonalize the second form relative to the fixed reference frame and normalize each resulting null tangent with the actual moving Gram. On $(149+111)\times131$, $(261+193)\times223$, and $(389+279)\times317$ grids mark every cell incident to a vertex failing either curvature or directional threshold. Remove the entire interval spanned by that bad cell's four corner heights, expanded at each end by $30\%$ of its range and $10^{-12}$. Include the reflected lower hemisphere before taking the complementary height intervals. The independent material-ring test keeps rows where every longitude passes the curvature and signed-product thresholds. These finite-grid screens locate possible supports for $P-\chi(z)e_z$ and $P-\chi(x)e_z$. R2299 gives a directed whole-material theorem for the latter at two times.

[Immutable program](https://github.com/Rogerhu12/math-research-public/blob/e2ef9216645f12cd51000aadb3f8b2b850a90c94/.github/workflows/larger-6b811939-global-height-and-material-ring-gaps.yml) · [Run 48915605174](https://github.com/Rogerhu12/math-research-public/actions/runs/48915605174). SHA-256 of the uncompressed time JSONs in table order:

```
cb7037e124058b7740145f5e8b46366a2ed7382d407c1732900f5b6dec2001cd
79f05a5d51a60c98df35049211851b4ed452ef7b61e13438280885b52816ca4e
602acc8c42e467156c7e39f45745ea0302d706892106e49d084c0f3e1d0ba763
b3b645be651cb08a5a093e247185a9ff0774066f00299a13ef2fc8605105426a
d0f469ae400f56f2a2af32c47d61689d618bca7a932fb2e2ac68a953f95e76cb
1cde26a66fe77c332af948a6f792196108c19e3096edfcfe582ec799e2854a32
b8edabdef67c15ab8b60ccca188d43513db8cb99d5951b6aa4ff97dc98231d84
d8778d2c8d0c198bc26978f219487219470ab3c6411630fa06a8be45f31f63f3
```
