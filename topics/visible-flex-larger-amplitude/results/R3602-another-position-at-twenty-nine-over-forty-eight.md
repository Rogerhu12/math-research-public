# R3602. An accurate position at twenty-nine over forty-eight

On the fixed R3526 initial sphere add the binary64 clock $a=29/48$ to the last three motions of R3594. These levels have fourteen prescribed accurate positive times, each with a relative open neighborhood of whole-sphere price below $.01$ ppb. Keep the accurate arc $[.622,5/8]$, all twelve levels and eleven strict whole-motion decreases of R3574, the endpoint maps and both displacements.

## The physical position

Let $Z_a$ be the R3306 position at the left endpoint of R3595. Add the two fields
$$
 A_{92}\,\mathrm{sol}+10^{-11}A_{112}\,z .
$$
Here both fields use the same native radial knots as the fourth layer of $Z_a$, with dimensions $(1229,768,92)$ and $(1229,768,112)$. Read sol and z from coupled-state.npz in artifact 16709115539 of [49190526897](https://github.com/Rogerhu12/math-research-public/actions/runs/49190526897). They are increments to the original fourth map. The reference remains row zero of 16698317823.

[49193568098](https://github.com/Rogerhu12/math-research-public/actions/runs/49193568098) uses raw_layers and the R3506 integer-convolution proof with all charges unchanged. Both signs at multiplier $100100000000$ pass every cell. [49193568811](https://github.com/Rogerhu12/math-research-public/actions/runs/49193568811) tests both curvature signs at $3.02378$.

Chart | Gram cells | Gram margin | Focal cells | Stretch | Focal margin
---|---:|---:|---:|---:|---:
Shoulder | 1836 | .000004595 | 1234 | .218008 | .00107944
Disk | 1190 | .000326404 | 815 | .817844 | .45626589

Thus the new position has price below $1/100.1$ ppb. The two-field increment has position norm below $7.38\cdot10^{-9}$. Its regular derivative columns are bounded by $(9.083\cdot10^{-8},4.717\cdot10^{-7})$ on the shoulder and $(2.697\cdot10^{-6},4.144\cdot10^{-7})$ on the disk. The sum of its two Hessian charges is below $.00218$.

## Direct connections

R3595 bounds the old position relative to R2151 by $.000102$ in position and $.000990,.002658$ in regular differential norm. By convexity the entire chord to the new position has the enlarged bounds $.000103,.000991,.002662$. Divide by the R2694 singular values $.22777,.86250$. The normal distance is below $.0044$, and its support surplus exceeds
$$
 .11476-.000103-(1.987947+2\cdot.3308)\,.0044>.10 .
$$
Thus embedding and the focal reduction hold throughout.

Use R3542 with $p=2.8\cdot10^{-6}$, $q=.00218$, $b=.20$ and $h=1000$. The old endpoint is covered by R3595. Its Hessian bound and the new endpoint's coordinate-mass bounds of R3506 are smaller than this $h$. The signed loss is at most
$$
 (2(3.02378)p^2+2pq/b+3h(p/b)^2)/8<8.2\cdot10^{-8}.
$$
Increasing the curvature constant to $3.0238$ covers this loss at stretch $.20$. Reach therefore exceeds $.3307$ on the direct chord.

Combining the derivative columns in quadrature and using $.22477,.79$ gives $\|d\Delta X\|_{g_B}<3.5\cdot10^{-6}$. At fraction $s$ toward the new map the Gram identity gives the price bound
$$
 \frac{(1-s)(.01+1/39.2)+s/100.1+.01225s(1-s)}
 {1-10^{-9}/39.2}<.03858\quad\hbox{ppb}.
$$
Insert the outward and return chord at the common old position, using R3430's clock prescription on a small interval about $a$. R3306 and R3595 identify the same old endpoint in these three levels. The insertion misses every other prescribed time and the accurate arc, and retains every old range. Its price is below their peaks, whose witnesses in R3574 are unchanged. Hence all eleven comparisons persist. Continuity and the strict endpoint bound give the claimed accurate neighborhood.

SHA-256 of the fit state, two Gram reports and two final geometry reports, in chart order

    8bd62995d7f5cec273d163ff77e326008c98c6ef8dea46830fa9582184e72130
    11e11aba8b617dc485a8a66c287a0bb8907a749d2eed5e7c3a944971e76f8180
    e0afeb64727ab45e09a18acc4b324e06712fdac0352224b5fe3fd26d5bbeb135
    aa9c3bfc03986ff7141a05d8323a3a608cae368a849c8de0f31cae9382660c57
    72f17c0467beee2d52261bbe5ac45575ac80f4a0bb49bdad4ded44963d42c928
