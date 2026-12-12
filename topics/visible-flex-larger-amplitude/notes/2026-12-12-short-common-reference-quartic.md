# A physical quartic between two of the thirteen accurate positions

**Numerical evidence.** On $I=[.697,.703125]$ use the R2698 initial metric $g'$ without refitting it. The same sequence of actual Cartesian maps now crosses the $.01$ ppb threshold at all sampled interior times. The values below are maxima in ppb rounded up on nine radial probes per cell and eleven extra times $u=(j+\mathrm{shift})/11$, $j=0,\ldots,10$. The same shift is used on the radial grid. All three trials retain both full endpoints of R2754.

Shift|Linear correction|Quadratic|Quartic
---:|---:|---:|---:
.317|217.344|4.63484|.003667
.863|216.740|4.61233|.003681

At the three inserted quartic nodes the measured maximum on both grids was below $.003645$ ppb. These tests alone do not bound the continuum.

**Exact reconstruction.** Let $P$ be R2151. Use the binary64 endpoints $a,b$ and $t=(1-u)a+ub$. Let $A,B$ be the differences of the R2754 endpoint positions from $P$ at their times. Each has the three original B layers, the $(434,284,83)$ field and the $(1229,768,92)$ endpoint increment. Put
$$
 Q_h=P(t)+(1-u)A+uB+\sum_{i=1}^{h-1} L_{h,i}(u) Z_{8i/h},\qquad h=1,2,4 .
$$
Use true Lagrange cardinal functions on $(1-\cos(i\pi/h))/2$. The three Cartesian spline arrays $Z_4,Z_2,Z_6$ use the finest knots. They are displacements from the **same linear correction**, with no change to the time law of $P$. Solve each on seven radial probes at shift .5. The spatial matching equations give strong spatial $C^2$ continuity. The geometry and metric tests below are outstanding.

[Program and inputs](https://github.com/Rogerhu12/math-research-public/blob/5d847a490b027ba9324996179544bdc327b5dbc9/.github/workflows/larger-6b811939-true-high-order-at-a-moving-interior-pair.yml) · [Public run 48990229199](https://github.com/Rogerhu12/math-research-public/actions/runs/48990229199), part 0. Archive 16628415426. SHA-256 in order for ZIP, coupled-state.npz and coupled-report.json are

```
c47e95156480e741d0e453ee40b5b930bd92caf3df0812e891e75063f4eaf2fd
abd5e28eebcb2d8ea76000458e4230e949315fb8ffd4ac193c1570de98cd10f1
9c1e2dc220bec6edc56e60a748fe14a81021ec75b42acff67e3526503ea7708f
```

**Sufficient tests for the real interval.** Compare the signed full spatial forms on $N+1$ cosine nodes, allowing a binary time with error below $10^{-13}$ in $u$. For $Q_2$ take $N=24$ and multiplier $10^8$. For $Q_4$ take $N=40$ and $160\cdot10^9$. Passing would give true maxima below $39$ and $.00934$ ppb respectively.

Indeed by R2618 on this specific interval the degree-ten background tangent approximation costs at most $1.002\cdot10^{-13}$ on $g'$-unit vectors, by R2818. Squaring after addition of the correction yields degree at most 20. The nodal cost in ppb is below $.000201$ by the norm bound from the signed tests. An error $\delta$ in $u$ moves the cosine angle by at most $\pi\sqrt{|\delta|}$ by the cosine difference identity. R2558 therefore gives extension factors below $3.87$ and $1.41426$ using $\sec(20(\pi/(2N)+10^{-6}))$. Returning to true tangents costs below $.000201$ ppb again. The resulting bounds are $3.87(10+.000201)+.000201$ and $1.41426(.00625+.000201)+.000201$. Full-sphere negative witnesses for the preceding degrees at $100,2$ ppb would then separate both successive maxima.

The secants fit R2798. A sufficient test for the three new interior vectors is to bound their respective position, shoulder differential and regular disk differential norms by $(.000125,.00328,.000028)/\sqrt{8}$ each, by the cosine cardinal estimate R2694. In that event the same focal reduction applies and the R2898 paths can be spliced to the new positions directly at the two endpoints. Strict global lower witnesses on pieces 8 and 13 are unaffected.
