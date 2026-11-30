# The 44th physical step on the original R937 metric

The main branch started at physical step 43. A positive meridional reparameterization at scale 0.35 reduced the two fixed-material latitude errors from 1.04044840 and 1.03988794 to 0.67319244 and 0.67362865. Its lower bound on the radial derivative was $1726206865919346007865/2191178048051515424768$. This operation changed the material correspondence and preserved the image. One subsequent Cartesian step, with trust parameter 0.004 and line scale $1/64$, gave the following maximum relative Gram errors.

| Material sampling rule | Entering 43 | Outgoing 44 |
| --- | ---: | ---: |
| Original grid, 1,566 points | 0.62946935 | 0.62834624 |
| Original grid, 2,442 points | 0.63091283 | 0.62945551 |
| Original grid, 3,440 points | 0.63049347 | 0.62922657 |
| Fixed latitudes, 48 angles | 1.04044840 | 0.65244134 |
| Fixed latitudes, 73 angles | 1.03988794 | 0.65322740 |

The two fixed-latitude peaks remain at material radius $t=0.051875$. There the radial ratios are 1.65231015 and 1.65317652, while the angular ratios are 1.00100250 and 1.00090630. On the original grids the worst locations moved into the bridge, at $t=0.30050130$, 0.34772668 and 0.41106210. The smaller generalized eigenvalues there are 0.37165376, 0.37054449 and 0.37077343. The radial diagonal ratios are 0.8364, 0.8156 and 0.8008 and the angular diagonal ratios 0.9844, 1.0163 and 1.0246. Consequently a correction to the inner radial stretch alone would leave substantial shear in the central bridge.

The tested geometry score of the physical step went from −0.03263093 to −0.03834968. The relative metric tolerance, full reach and continuous all-time conditions remain open. The independently evolved physical state 42 has its own coefficients. Public run 46376790934, job 141706081787, on commit `512513173ef948f41ef5f4725a9380f93d616874`, ran from 07:50:14 to 08:17:57 UTC on November 30. The numerical step ran from 07:50:51 to 08:17:53. The output has 42,808 bytes and SHA-256 `f50baea74d79cbfdeb28aed422d0f0a3363107f2d12c851d3f969f8d774db3ff`. [Run and original files](https://github.com/Rogerhu12/math-research-public/actions/runs/46376790934/artifacts/15358202834)
