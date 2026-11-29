# Fourth complete Hermite Jacobian, full QR, and Newton direction at λ = 0.512

At the fourth M48 Newton assignment, the complete **249,013 × 249,013** Jacobian, its full QR decomposition, and the solution against the original residual all returned. The literal state has SHA-256 `f21b2bb9fe9449e36d73b9068608a5b2d8cdb2472779d288c69882f90b7ba71a`. Its original five-point Lobatto RMS is 0.6860485414221666, with design tolerance `2e-7`.

## Reconstruction from the original partial derivatives

The interrupted full stage had stored all original nodal and midpoint derivatives, all 193 complete boundary rows and the first 704 complete collocation intervals. The recovered assembly copied those rows and used the original SciPy Hermite formulas and all 48 parameter derivatives for the other 1,012 intervals. The producer's parameter update at a Hermite midpoint is in-place. The reconstruction used the native parameter block directly for every completed interval and applied the update once for the untouched suffix. In the interrupted next 16-interval group the old left matrix had been stored while the right and parameter blocks were still zero. The producer performs its parameter update after storing the right matrix.

For verification, every entry in the first and last completed 16-interval blocks matched recomputation exactly, including the parameter block evaluated with the already updated midpoint derivatives. Every entry in the interrupted left block also matched exactly. All completed interval column indices and all endpoint column indices passed comparison. Each row went through SciPy exact-zero elimination once. The assembly finished in 7.579898283991497 seconds with peak resident size 135420 KiB.

| Full compact operator | Result |
| --- | --- |
| Shape / nonzero coefficients | 249013 × 249013 / 78606304 |
| data SHA-256 | `8e407b2057ec1a7860589469b974be9bcf2f09e3904a7ecd7dd8880a1b6d16a0` |
| indices SHA-256 | `699d1dece2abd7f8f79c8cdd02b7e0b904fc8a7b3ac53e4311759da93136c5d1` |
| indptr SHA-256 | `ea4a4e06f64a55fba28fb98095785662bd1a4ac07065e61da56abe668ff133f7` |
| Manifest / candidate SHA-256 | `f3e0d5c9b9e26a1863ba8bb62360f8a6a1e4ea5a9ba1264cd0212e0fceeff870` / `f19b5cc5206108a43c5385bcb00d3c5b976c443fbd94fc6f248475bc1fbec69c` |

The numerical coefficients changed from the third Jacobian. Its nonzero pattern and stored index order are identical. The fourth QR reader independently rehashed all three arrays before using this operator.

## Full factor and direction

All 1,715 balanced elimination pairs and the endpoint LU returned in 16.391199120000238 seconds with peak resident size 80460 KiB. The matrix infinity norm is 507083.22782871866. The packed endpoint LU has SHA-256 `b1d36ad6f92bf0ad9e9d9cd2e841e709aab7fbb2090592df10012db33970a50c`. The factor receipt has SHA-256 `00311d1301ceb55c3754f93b99b27f8ce48ee16fb03a21e46bed25b17e7f95e7`.

The original residual and trial-matching physical RHS fields were restored using all node, state and parameter fingerprints. The fourth full solve used two refinement passes and returned in 27.215834878006717 seconds with peak resident size 250152 KiB.

| Quantity | Value |
| --- | ---: |
| Maximum absolute original equation residual | 0.013115318603895145 |
| Maximum absolute fourth Newton direction | 230978.17294504246 |
| Original affine-invariant squared direction norm | 79329949637.41457 |
| Normwise backward error | 5.398074521332061e-25 |
| Componentwise backward error | 1.0 |

The residual SHA-256 is `113931b714b9e0f31716a9a8239d9b8de254c07cfdd5c233d7fa2db02250b0d9`. The direction SHA-256 is `5023f451e3a32248c3db0a94facf2bc82b0848350d9a266393d4d99f93490574`. The full direction archive has SHA-256 `a64ef1816c6295e7f0567c47c09a61a1a1575e990b07942494ed091bdd0d8ef9`. The componentwise backward error precludes a componentwise inverse-quality inference from the small normwise result. Step acceptance requires the original physical-domain and strict cost tests. The highest strictly accepted BVP at this point remains λ = 0.256.

The ordinary execution root contains the completed operator in `f9f458c8-M48-fourth-finished-J-b`, the complete factor in `f9f458c8-M48-fourth-QR-pairs`, and the direction in `f9f458c8-M48-fourth-Newton/base`.
