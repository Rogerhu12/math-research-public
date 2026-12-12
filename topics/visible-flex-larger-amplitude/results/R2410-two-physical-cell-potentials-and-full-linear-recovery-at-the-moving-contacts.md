# R2410. Two physical cell potentials and full linear recovery at the moving contacts

Use the two R2406 potentials on the **finite** odd residual in R2399, before any cubic truncation. At each annulus use exactly its three slow labels (core contact, taper contact, and a fixed interior label), its least winding-distance factor and the same moving physical frame and target. Project after whitening, about $(\pi/2,\pi/2)$ in the two inverse labels.

Use centered $\cos(jx+ky)$ with $|j|,|k|\le m$, once per sign pair, for each potential. If $u,v$ are the two normalized diagonal readings and $c$ the angle cosine, write $x=|u+v|/2,y=|u-v|/2$. For $x(1-c^2)\ge yc^2$ the minimum spectral price is $x+y$, otherwise it is $\sqrt{x^2/c^2+y^2/(1-c^2)}$. Indeed the test in R2406 first permits equality at the larger absolute reading if the other can be obtained with the orthogonal eigenvalue in the same interval. Otherwise the mixed intervals just touch, both eigenvalues are active and opposite. Diagonalizing in the bisector frame then gives the square root. Use powers 4,12,32,80 and up to 95 L-BFGS iterations each on $25^2,41^2$ grids, nested checks at $75^2,123^2$. The pointwise mixed term uses R2406 at $1.000002$ times the checked price plus $5\cdot10^{-15}$ ppb. Invert the removable part by the two periodic primitives of R2346, including the normal scalar and physical tangent pair.

Full strength, finer pair of grids, ppb. Each block is raw odd peak, mixed completion at degrees 0,6,9, then degree 9 with the **unmodified** even part added back. All maxima are over the three labels and the phase grid.

|time|narrow raw|0|6|9|both|wide raw|0|6|9|both|
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
|0.0078125|5.463364|4.013294|3.792635|3.793280|3.808727|1.377394|0.619439|0.608265|0.609287|0.610889|
|0.0625|0.021654|0.009019|0.008304|0.008286|0.011383|0.021560|0.008697|0.007917|0.007894|0.016228|
|0.1875|1.050181|0.699719|0.687475|0.688835|0.689593|0.052660|0.035065|0.032401|0.032385|0.057405|
|0.375|1.495623|0.571011|0.524933|0.524706|0.525182|0.555187|0.378037|0.356114|0.356807|0.357767|
|0.51953125|0.024833|0.016460|0.012797|0.012744|0.028306|0.024472|0.014833|0.010439|0.010409|0.042699|
|0.8125|1.160674|0.478253|0.407439|0.406705|0.406843|0.352290|0.221996|0.099311|0.098270|0.102922|
|1|2.846745|0.828549|0.398832|0.396257|0.405061|0.811081|0.225927|0.070808|0.070009|0.080027|

At .375 the narrow odd price compares with the .4593 dual reading in R2399. At .0625 both odd peaks clear .01 ppb but neither combined reading does. The largest back substitution error in the finer phase grids, including the separate .12 strength runs, is below $1.23\cdot10^{-13}$ ppb. The physical normal corrector reaches $4.72\cdot10^{-9}$ in position units. This check substitutes into the frozen linear operator. The finite gradient square, derivatives of the slow frame and simultaneous selection across the annulus remain to be included. The price here is measured relative to R2399's tapered target. The target itself still has an error against the fixed metric.

Public run [48934761208](https://github.com/Rogerhu12/math-research-public/actions/runs/48934761208) at 6248e791fedbf75402eddf32b9acadc2c7648456, .github/workflows/larger-6b811939-primal-physical-recovery.yml. The primal-fit-i.json SHA-256 values in clock order are

```
12bd2eab9fbf7da8b11a02654f5bd4b39a028a4b1739f0cc7a5b9e6724234398
62e68c21f39c13ef788ba2086b56fcaca45bb5fb8b99207d71850b562ca56dde
a2dad0943348ae62cc8de8037dbcd0a874db6fec84e20be861d01f89a55a148c
40527275565917f0db1ca1fd60b08a132ce067a26492065045f5046eb69c2435
10d3c101293a2e96ca5bb0c3e4f8cd0a0f7ba41fcb61cb812d052acb8c70af4e
3de05edd7a14bdaa88ecec8cb563d7b4eaf9f993ef1bb99aa5c4dc62d368a675
c3e6deda4c084f2d77064048d4b594baba5c741aedbaf61ec86aa35c5fa110a3
```
