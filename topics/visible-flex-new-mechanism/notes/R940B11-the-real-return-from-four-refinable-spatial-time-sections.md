# R940B11 returns from four spatially independent time sections

The public run [46511613293](https://github.com/Rogerhu12/math-research-public/actions/runs/46511613293), job 142176136264 on commit `f20a3c771c7340ced4de1b7e8541387d3627b9ea`, completed at 21:00:01 UTC on November 30. It read the actual nonconstant trajectory from run 46506474077. Exact subdivision and the endpoint clock changed its time representation. One subsequent update changed the physical trajectory. This branch therefore has one inherited physical update, one new physical update, and zero material map updates. The initial material metric remains the true phase-zero Gram tensor of the same B11 surface.

| Spatial rule | Largest all-time sampled Gram envelope | Largest sampled curvature times $0.1D_{\rm sampled}$ | Maximum ordered ball defect | Both-component material lower | Upper on the selected labels and times |
|---|---:|---:|---:|---:|---:|
| 104 angles, 13,416 labels | 0.003872694206612264 | 0.875195306659014 | $2.36\times10^{-15}$ | 0.008326781635089311 | 0.008330841724555069 |
| Fresh 136 angles, 19,992 labels | 0.00669604399349882 | 0.8679447319252934 | $3.62\times10^{-15}$ | 0.008275214769131855 | 0.008277445135228781 |

Both metric maxima were in the fourth section. The 104-angle maximum was at the upper shoulder $(0.5,0.1015580240516239)$, and the 136-angle maximum was at the lower shoulder $(0.4090909090909091,4.1298545426036055)$. The floating Bernstein envelopes cover the scalar parameter on the measured spatial labels in exact arithmetic. The reported curvature, normal-ball and alignment comparisons sample time as well as space. The maximum measured alignment lower divided by the sampled initial diameter 10.242913910879034 was 0.0008129309401151373 on the first rule and 0.0008078965459567829 on the second. Neither quotient supplies a certified normalized displacement for the complete surface.

The new scientific cost was 114,275,043,917 exclusive ns. The 57,664-byte archive 15423367684 has SHA-256 `82221f658d16b57180cde4c257936cf68aab5175cdac9d27203e88ea54b4a731` and contains the four-section coefficients. The earlier single quadratic departure used 38,356,094,097 exclusive ns in its own run.
