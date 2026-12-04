# Two complete registered surfaces from the saved joint state

Run [47275576385](https://github.com/Rogerhu12/math-research-public/actions/runs/47275576385), job 144848398004, completed on main `f1de920c79ff0e92778589ca48db058b08cd8205`. It read the final state of run 47274797934, with 240 physical coefficients and 48 material-coordinate coefficients. It verified their equality to the vector recorded after the fourth accepted step. It evaluated eight prespecified original material labels by inversion and two full holding grids of the same surface. In each grid both the world six-jet and its transformation into the specified fixed material coordinates are saved.

For the derivative of the difference between the recovered label map and the identity, in the coordinates $(t/L,\alpha)$ the maximum-row-sum norm on the whole cylinder is bounded by
$$
\frac{20916625080747886582734953590387295}{58153724815590065750192744145354752}<0.360 .
$$
This rational follows from the Bernstein control points of the radial splines and their derivatives, with the exact dyadic coefficients. Hence the endpoint-preserving label map on the strip is injective and descends to a degree-one diffeomorphism of the cylinder. Its smallest sampled Jacobian determinant was 0.8330. The largest seam six-jet error was $4.00\,10^{-15}$. The meridian metric and the hard positions were fixed throughout this calculation.

| Holding grid | Gram spectral error | Absolute curvature | Curvature times the pole distance | Signed ball clearances, negative and positive |
| --- | ---: | ---: | ---: | ---: |
| 218 × 173 | 0.336348262 | 6.54701277 | 15.97448458 | -0.0687096 / -0.0103269 |
| 234 × 218 | 0.336210128 | 6.54832993 | 15.97769841 | -0.0801082 / -0.0117321 |

The maximum absolute normalized $E,F,G$ errors on the finer grid were 0.275417, 0.212803 and 0.122025, and its minimum material area ratio was 0.838109. The covered centered radius was the pole height 1.219982696097145. The principal curvature peak was near physical $t=0.0313590$ on both grids, and both signed normal balls had measured penetrations. Against the previous $0.480$ metric discrepancy and $7.268$ curvature peak, allowing true register changes improved both maximum errors. Increasing the number of samples here gives a second check of the same finite surface. The physical thickness and the prescribed metric tolerance remain unmet.

The continuation used source `86d38c272d8a5f37155e2ba19e3f6602876f1727`, config `285f26727639700d06424d8e344dddcc0bef2c7a` and workflow `a1f1d620469c0e1af6efc7916ebb45e3f9dae5f7`. The receipt reports 180298680925 ns internal and 181076786830 ns external inclusive. No warm solve, direction or trial was repeated. Artifact 15813436214 has 17,691,798 bytes and SHA-256 `cb915472555e5e55724001ae4cedd563659cfcdbb42ea1205261e971f85bca95`.

| Archived object | Bytes | SHA-256 |
| --- | ---: | --- |
| new-spindle-world-and-material-0.npz | 7517330 | `41c2d0c4d8e7dd531ceb404034c58c34fb48307824a78913c34abb9fc3290bfc` |
| new-spindle-world-and-material-1.npz | 10347217 | `82e79875c905934924c50f13f18c75d5dc193ed3766b8527230dc560f74aaca3` |
| summary.json | 11615 | `4f9951a46278bf6a7bd2aa6f3197ecbec7fbe291dd4786d68307710d8d33d00f` |
