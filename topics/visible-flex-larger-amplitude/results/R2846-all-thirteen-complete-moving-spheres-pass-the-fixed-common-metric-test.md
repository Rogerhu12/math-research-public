# R2846. All thirteen complete moving spheres pass the fixed common metric test

For **one actual path** of embedded closed spheres, namely R2798 with the R2698 initial position and metric, all thirteen selected positive-time spheres now satisfy
$$
 (1-10^{-11})g'<(dX'_t)^TdX'_t<(1+10^{-11})g'
$$
everywhere. The times in order are
$$
 .015225383132953851,\quad81/256,\quad133/256,\quad
 .622,\ .697,\ .703125,\ .735,\ .776,\ .856,\ .916,\ .951,\ .972,\ 1 .
$$
Use stored binary64 labels. R2754, R2786 and R2810 give eleven. The two missing positions are both in CommonFine part 6. Verify equality of the stored initial change with R2646 row 1. Rebuild the actual R2606 fields with their extra $(1229,768,92)$ Cartesian corrections. Apply the two R2786 signed integer convolution tests at multiplier $10^{11}$ using the R2594 reserves. All cells passed, with the following strict margin bounds.

Clock|1278 shoulder cells|834 disk cells
---:|---:|---:
.735|.00002193|.0037502
.951|.00001467|.0168461

The comparison concerns the complete sphere at each listed clock, including seam and pole limits. No intervening time bound at this tolerance follows. In particular R2802 still requires changes to the tested intermediate positions on this very input.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/964fd9ccd45e3c6e1f8832ae1383b2c0f1e70c58/.github/workflows/larger-6b811939-one-new-reference-for-thirteen-full-fine-spheres.yml) · [Public run 48963611880](https://github.com/Rogerhu12/math-research-public/actions/runs/48963611880) part 6 and [Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/7b161953fec5fb58dd4b5b93e2ee16e3aeb0fb8f/.github/workflows/larger-6b811939-whole-material-sphere-on-the-common-initial-perturbation-otherthree.yml) · [Public run 48973788400](https://github.com/Rogerhu12/math-research-public/actions/runs/48973788400) parts 4–7. First row lists part, coupled-state.npz SHA-256, artifact ID and ZIP SHA-256. The next four are coupled-report.json SHA-256 in table order.

```
6 706b0542e88e12350744f28dce648041725f2454a9a9087079a66815d621d677 16616381490 80c972d371ccd76980eeb68c59c550fec6bddde79afdc5323ed28b0f665b1edf
59c97b05cda1aac555d102f0b74fedd5568b8110ef1ef3d08ccfb84e64ef2369
012ac863eb01888735641b94fcce94f4ba6d93fcdcdbc47a11f237e75b3cc92f
776939630e3f3e1bed30bf83417b64b41c854bd67dbc5fe20dc2219b4a905ae0
bffbb20895c1d594ccd6f5a9162265fcaccf85e58f2abc98258828beeb7a2230
```
