# A smooth common material chart for both Enneper separator receivers

Status: completed fixed numerical budgets; neither receiver attained the complete target.

The two full R2019 separator meshes were read at their saved endpoints. The original triangular optimizations were not repeated. Each complementary disk was mapped by its fixed increasing boundary clock and a positive graph Laplacian into one material parameter disk. The input mesh counts were 18055 and 26103. On the short and wide meshes the largest rim-clock discrepancies were respectively $8.00\times10^{-15}$ and $6.47\times10^{-15}$, with zero oppositely oriented triangles in the material chart. Their minimum absolute triangle areas were $3.9003\times10^{-8}$ and $2.3278\times10^{-8}$.

The fitted positions use smooth Cartesian Gaussian functions which vanish with their first two jets at the moving material rim. A physical extension carries the rim two-jet. All three coordinates and the initial reference shape participate. The family has five Bernstein time coefficients per spatial coefficient. The objective computes all three first-form entries from the same position, eliminates the shared pointwise form by averaging, and includes curvature, both signed ball-centre distances and initial radius. Seven phases entered optimization and thirteen entered the denser independent checks. The separate four-point check differentiates positions at two step sizes. These computations concern finite samples.

| Quantity on the thirteen-phase grid | Short | Wide |
|---|---:|---:|
| Initial maximum absolute three normalized entries | 6.217, 1.539, 2.196 | 3.890, 2.108, 2.664 |
| Final maximum absolute three normalized entries | 4.796, 2.070, 3.474 | 3.698, 2.200, 2.512 |
| Final crown relative Gram error | $6.279\times10^{-8}$ | $3.762\times10^{-7}$ |
| Final maximum absolute free principal curvature | $2.644\times10^5$ | $2.607\times10^7$ |
| Final minimum reported normalized area | .01817 | .002096 |
| Final initial bounding radius | 2.56965 | 2.55254 |
| Final signed-ball penetration | .477972 | .476858 |

The two budgets allowed 36 and 54 L-BFGS iterations. The short word reached the relative reduction stopping condition in 22 iterations and the subsequent line search stopped abnormally without an accepted update. The wide word took 36 and 31 iterations. At the finer of the two independent position-difference steps the four-point tests returned three maxima $(2.0492,.7647,2.8527)$ and $(2.5942,1.3873,2.1584)$. The complement still fails the required common first form and tube. The material chart alone supplies no quantitative shape certificate.

## Reproduction

Native run 48799854652, short job 150034663992 and wide job 150034663549. The complete 10960-byte literal `smooth.py` and its existing crown dependency are recoverable from the here-documents of `.github/workflows/larger-6b811939-smooth-material-enneper-separator.yml` at the recorded run. Producer SHA-256 `d1cce6a4bbb06e04dcfbcd516c9a57fedf4b36a9c409d3cc610263788c3230f7`. The workflow reads the two registered R2019 output artifacts and supplies all environment variables, package versions, collocation grids and budgets.

| Output | Bytes | SHA-256 |
|---|---:|---|
| short smooth.json | 2545 | cd1b97afda01e03da008e0fe96591733052b99e2002076509fcaaedd8f4138ac |
| short smooth.npz | 7601 | 679db6cb87de6f38af2fd7ba0c26d2ab9962b09494651c306bb8a5fbbfe10324 |
| wide smooth.json | 2585 | 172a429dc0e57e37bff7397ae0eb9ff02fef77346ae509c86746e938d237df12 |
| wide smooth.npz | 11878 | dc4115d3f30afa5c4a7bfe0ddf290b5026e8f3d3f0951605bb3fa925946d1ca4 |

The two complete workflow archives are 13407 and 17895 bytes, SHA-256 `21175e6459ddf08cd0b551e9f6c49b543daef45091832d18849a9aa3bf21f36b` and `b2bc038a7319280cf9c4afc05d5ed8e75cd6f8a03a883f22a54888e74fc0880a`.
