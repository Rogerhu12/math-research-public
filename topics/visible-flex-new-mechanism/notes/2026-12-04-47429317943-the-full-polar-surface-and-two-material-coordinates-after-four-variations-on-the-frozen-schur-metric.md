# One accepted physical and material variation on the frozen lower-cap metric

The complete annulus of height $H=1.65$ still misses the metric and reach targets. A simultaneous change of the spatial position and the two material coordinates reduced the largest guarded relative metric error from 0.188611 to 0.186667. The final independent grids give 0.185027 and 0.184720. Both grids find the deeper intersection of a radius-0.36 tangent ball between two interior annulus points, separated by about 0.4 in the working radial coordinate.

## Frozen input and computation

The complete position and two material coordinates come from run 47424084543. The single reference metric comes from run 47427846604, object SHA-256 `6f1735952787217068cceacdd71ebbb781af4c143675a7be5751d810740cb668`. The reference and both hard poses stayed fixed throughout. The position columns included sixteen local normal displacements in the two principal directions at eight sites. After one accepted amplitude of 0.24, three different proposals at the same retained position produced no accepted amplitudes. The four direction digests are recorded in the JSON summary. Each proposal had three tested amplitudes.

| Independent reading | First grid | Second grid |
| --- | ---: | ---: |
| Smallest relative metric eigenvalue | 0.814973 | 0.815280 |
| Largest relative metric eigenvalue | 1.179074 | 1.179074 |
| Largest absolute spatial principal curvature | 4.348497 | 4.367511 |
| Largest absolute difference of actual and target Gaussian curvature | 8.652426 | 8.594718 |
| Largest measured positive-zone wrong-sign bend | 2.056632 | 1.645873 |
| Lower error forced by shear with these fixed labels and diagonal metric scalings | 0.171491 | 0.171689 |
| Maximum inward ball penetration at radius 0.36 | 0.062009 | 0.062044 |
| Maximum outward ball penetration at radius 0.36 | 0.017176 | 0.017337 |
| Minimum horizontal support | 0.071880 | 0.071786 |
| Minimum height–azimuth coordinate determinant | 0.097094 | 0.096927 |
| Maximum distance from the origin | 1.790024 | 1.789983 |

On the finer grid, the inward contact has working coordinates $(0.8076923076923077,2.094381762297)$ and $(0.3974358974358974,1.959846477895973)$, with chord 0.59350726. The outward contact starts at $(0.139,1.02322258117355)$ and ends at $(0.325531,1.0053583560116)$, with chord 0.30638660. The two independent radial chord deficits on the fine grid are 0.024989 and 0.023720. The guarded peak curvature fell from 4.411393 to 4.333869, and the guarded Gaussian curvature discrepancy from 9.164502 to 8.674916. The fine-grid peak curvature occurs at $(0.432128,5.355108103514755)$.

All six spatial derivatives were obtained from one saved position, and all six material derivatives from its composition with the inverse chart. The maximum numerical error when pulling the six entries back again is below $9\times10^{-15}$. Two derivative checks gave $9.40\times10^{-9}$ and $2.80\times10^{-9}$ as upper roundings. At the independent left opening the six maximum differences are $2.67\times10^{-13},4.05\times10^{-12},1.10\times10^{-9},1.72\times10^{-9},1.55\times10^{-8},8.05\times10^{-6}$. At the right opening every entry differs by less than $4.0\times10^{-10}$. These values measure the finite stored input and the independent opening evaluations. Uniform transfer to the analytic shoulder requires a separate estimate.

## Reproduction

The first invocation, run 47428894484, selected and saved all sixteen directions before a NumPy advanced-indexing shape error interrupted construction of the first derivative matrix. It solved zero directions and tested zero amplitudes. The restart changes that indexing order and reloads all sixteen saved directions. Its input summary is 4,160 bytes, SHA-256 `482b9dfa8eefd8d2defa12eae9d4eab1e4a7df453d4918298a901050e6ed676b`.

| Component | Git blob |
| --- | --- |
| Pullback and frozen radial derivatives | `214efe5255bb18d639677c700df93a019b10e66d` |
| Principal-direction spatial basis | `e3b2ef2bb285f97e6ddfaff8e6c02dc3cba9eea7` |
| Complete physical and material update | `22c7a36d01dfa7a82db8c87cfe3d93cda82abdb6` |
| Restart input | `1aa94931d2090f8ea62a4e262fa52e2b477d1656` |
| Workflow | `00c6cdbfc08310c24a6a9fcdd5d001565642ca35` |

Run 47429317943, job 145378114257, head `33a50d1677035de911569fe655be2913439db117`. The measured numerical section took 249.692190967 seconds. The outer invocation took 250.293962974 seconds including imports. Artifact 15891602372 is 38,749,569 bytes, SHA-256 `09c0849e7b34b3729894b29803088b887c3b973058a376c897b0cb17281e64db`.

| Archived file | Bytes | SHA-256 |
| --- | ---: | --- |
| Complete surface and material coordinates, grid 0 | 16,987,275 | `2644e924058b408c9e226551ec03b4caca449aac33c957ffd100c10cb27c99e9` |
| Complete surface and material coordinates, grid 1 | 21,788,620 | `5bac7cb7cfef257a1bd56a7ca3495353472353cdfd1e10e42fc50bdfd2abe4cd` |
| Numerical summary | 33,837 | `6c6cf32625249c8549136f126270e19c09e3f2e481a9f16e26ad03309813be2a` |

Both NPZ files include the defining coefficients, working and material coordinates, complete six-entry spatial and material fields, measured normals and their source identity. The measured contacts and the metric error prevent this position from serving as a successful carrier. The horizontal-radius existence result for the true half-length shoulder and lowered cap is a separate geometric construction.
