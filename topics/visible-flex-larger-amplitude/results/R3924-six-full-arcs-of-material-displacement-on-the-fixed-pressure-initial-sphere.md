# R3924. Six full arcs of material displacement on the fixed pressure initial sphere

Apply R3948 with $H=0$ to the R3732 final motion. On arcs $38,20,33$ use [49248349312](https://github.com/Rogerhu12/math-research-public/actions/runs/49248349312) parts $4,1,2$ respectively. On arcs $42,61,36$ use [49252921037](https://github.com/Rogerhu12/math-research-public/actions/runs/49252921037) parts $3,2,1$ respectively. Use exterior.npz, arrays controls, with the stated arc numbers. Each row is the three R3844 fields $(V^x,V^q,h)$, without any added height, in units of $10^{-9}$. Use straight interpolation between rows at the times ts, starting and ending at zero. These are eighths on the first three arcs and sixteenths on the next two, with the twenty ts of the last source on 36. On all other arcs including the frozen joins use zero fields. Keep the pressure initial sphere, material labels and the full time domain fixed.

[49267778056](https://github.com/Rogerhu12/math-research-public/actions/runs/49267778056) uses R4131's spatial Bernstein extraction and derivative bounds on every row separately, with the same arithmetic. Since the fields are linearly interpolated the same bounds hold throughout, including any common attenuation $s\in[0,1]$. In R3948 notation take
$$
 b=3.95\cdot10^{-10},\qquad a=9.8\cdot10^{-9},\qquad
 (|h|,|dh|,|D^2h|)\le(3.62\cdot10^{-9},2.92\cdot10^{-7},.0000407).
$$

Apply R3868's radial test using field numbers $3,4,5,6,7$ on the first five arcs respectively. This overpays velocity terms since the material composition is taken **after** the graph and does not change the curvature test. On 38,20,33,42 the reserves exceed $.0008889,.0002353,.0003750,.0002505$ respectively. On 36 use R3524 with R3868's patch charge, leaving more than $.00112$ before the field. Deduct less than $.000059$ by R3844. On 61 the only strip below $.00000336$ in the radial estimate is strip zero. [49269230769](https://github.com/Rogerhu12/math-research-public/actions/runs/49269230769) repeats R3868 on this strip with all 17 rows by the same spatial extraction. This gives a reserve above $.00002144$. The resulting reserves exceed the curvature cost of R3948 everywhere.

Use the same difference smoothing on the graphs before the material inverses, with one sufficiently small radius throughout. Global embedding and reach follow as in R3868, since at most $4\cdot10^{-9}$ in position and $3.4\cdot10^{-7}$ in differential are added before composition. The inverses preserve the images, and the motion endpoints and all join positions are exactly preserved. Thus the original amplitude, reach and fixed metric remain available.

For the entire sphere-time supremum $m$ of R3948, whenever $m\le1$ the true price satisfies
$$
 |E-m|<.00018\ \text{ppb}.
$$
Indeed its absolute matrix remainder before smoothing is less than $7.3\cdot10^{-15}$ and the metric change below $.0000045$ relatively, giving the stated strict bound after division by $.21^2$ and arbitrary small smoothing. With no hypothesis on $m$ one still has $m<335$ by
$$
 m\le.974+10^9\left(
 2(8b+3a)/.21
 +2(3.0238)(1+10^{-9})\|h\|_\infty
 +\|dh\|_\infty^2/.21^2\right).
$$
This uses the tangent expression for the Lie derivative in R3892. Thus the true price is below 336 ppb even by triangle estimates. A sharper price and any new strict drop require a joint test of the signed residuals.

SHA-256 of the six input arrays in the order above and the radial and local reports

    5bbaebf431abb3ef4f3087fcf2438958311ae97e03d0c0ac41396e065271ddf3
    d090b54c532ab67657e761d7961548cf9f73a9284c1fff4dce5ce299db130ad2
    fc2e9d437671fdfba5966c32ad6eabab560a3eadaf9d7d116f8ecfd4e9c6c0b3
    c460a68622a2c4b80cf68fc43e72dcb80f15d9abfb51a7d91024f51a259cf176
    6b321674117e9422be7b4bd6c7f9947e57f1f29e4c70087f21cc7eaf40c26252
    137e19c5fb8fb46c6dc878d2c80b28c990d4ba74f5809a2a002b0e0f42837f53
    b9c804a09942e4d022372908ab57e20a169a3b96021f5f6178c7b7bb88a35dd3
    55f26543c6c49622be63fe1f8d9437d1dcbb10a48592976d4469ee9886f62141
