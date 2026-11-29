# Two completed geometric covers and a measured physical continuation

The completed public run was `46322137247`, jobs `141532444813` (pairs) and `141532444994` (turning). The input commit was `5af0b0dd23a22f59e9a9294c05d53b8d9f246e72`, workflow `22f08e169aa9661502bd922953a79d3a20ba26fa`. Both jobs regenerated the full `5db6aaf166a1e43c03b1afde8d0e62847ca426b552fdb4a8ddf53a554fd67d90` inlet. Their two immutable targets differ from the R368/R369 target.

## Geometry of the two actual 96-span fitted fields

| Case | Pairs | Turning |
|---|---|---|
| Frozen target | `62eabbfcd016381b674b153533fcc02f152a2925734613baa148cad80261edc5` | `0db13be6cb37b1e140481b32b25a5a56ac9d07942fb86de52dd4f4d00f45ae52` |
| Actual 96-span field | `0f85cb34f401b396c9322db52e4006ef47459e8be40091dc283eedcfdd11e0a0` | `096cf77b4372336e3b6af942c7eb7362bc53f485de9997bab8ddeb331cb176ae` |
| Directed packet | `c180c003f043eb3539ab78d845521fefb3998dcf1ee59dc4092e13f37125fe1d` | `5543ccb34e7fa7d434a0aeb4f3100bdbad1153bdb7182a48c8958f1d4344db8c` |
| Complete geometry receipt | `bbe067ff1c2f32511ca3e7c769cb908315845a3633abd9fa36ea71d745e4e7f8` | `8db35cfa40847125bf867c7be9f2a6a85544397f98c438521b422926f50c72ea` |
| Accepted closed cells | 4,732,928 | 1,066,496 |
| Area lower | .0837540 | .0995382 |
| Positive toroidal support lower | .1379369 | .1656153 |
| Position norm upper | 1.703279 | 1.684991 |
| Mixed arm-to-bridge upper | 3.635051 | 3.619060 |
| Positive Sylvester minimum lower | $8.6241\,10^{-8}$ | $4.3277\,10^{-7}$ |
| Offset comparison upper | .034334 | .035033 |

The pairs proof inherited $2394/2560$ radial units. The following $5120,10240,20480$ levels accepted $224,169,94$ rows, respectively, leaving none. The turning proof inherited $2528/2560$ units and accepted all $64$ remaining children on the $5120$ level. The signed Sylvester tests give $|\kappa|<8.65$ everywhere on each fitted return. The R365 construction then gives a closed moving family for each fit with all-time reach at least $.115$, $D\le3.759$, held ratio $>.22137$ and Euclidean quotient ratio $>.06480$. These certificates refer to the two 96-span fields identified in the table.

## A new physical position on the actual pairs target

At fixed target `62eabbfcd016381b674b153533fcc02f152a2925734613baa148cad80261edc5`, the actual local starting field was `210b6cdeceaa2a1dbbea9dee90330e7400e16041d0869dadca48aad44f7252ed`. The three true selected fields were `8eb651fe238a5ce68212da388825d0b2f8138f971bcec4ccb0f8651c60c3c5d0`, `856ada4ee06bf4d47e2e3c2db0cc152d0350b700c147e9aabfd6640614335c2d`, and finally `7c7a907bc3642c84e068869517d03c0c87a128c18bc606deb4921ccc88d539d9`. The last coefficient hash is `9c28943ce9b990c72607bfac91a53f9616787fc696b7ea1821874d175a766d0f`, and its final six-grid and three-integral receipt is `e3f5503f911c5fb10fde520d18b1b9095983ca3f5447d5e6f0d483061d97b541`. The selection retained factor $1$. All six material sample sets were the original ones.

| Material observer | Stage 2 | Stage 3 |
|---|---:|---:|
| parent training | 0.00083595906 | 0.00081373456 |
| child training | 0.00083203093 | 0.00080892083 |
| original common | 0.00083233358 | 0.00079846519 |
| independent full circle | 0.00084098990 | 0.00081508138 |
| dense matched circles | 0.00083730906 | 0.00079987145 |
| holdout | 0.00084649708 | 0.00081371345 |

The selected stage-3 position had largest sampled absolute curvature $8.471110291$ and minimum sampled support $>.1489665$. The three nonlinear integral estimates were independently reevaluated on the final selected coefficient, with a $257\times145$ Simpson product. Relative area minus one changed from $2.589614271\,10^{-5}$ to $1.838206663\,10^{-5}$. The radial Dirichlet upper estimate changed from $-9.766358125\,10^{-6}$ to $-6.738264097\,10^{-6}$ relative to the target capacity, and the flux lower estimate from $-9.805407496\,10^{-6}$ to $-6.776236990\,10^{-6}$. The genuine Jacobian directional finite-difference discrepancy was $1.005\,10^{-12}$. The 513-node physical clock used speeds in $[.1842604303,3.6658820793]$ and normalized integral $1.1914257124$.

Three nonlinear changes were accepted. The fixed fractional one-step requirements for the integral proposals subsequently led to infeasible linear programs in the actual small trust regions. The selected third position has finite-grid metric, geometry and integral evidence. A complete continuous geometric or Gram proof for that position, and precision $10^{-6}$, remain open. The first table contains the complete geometry of its earlier 96-span ancestor and the independently reconstructed turning field.
