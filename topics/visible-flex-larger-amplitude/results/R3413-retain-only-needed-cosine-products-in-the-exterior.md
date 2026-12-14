# R3413. Retain only needed cosine products in the exterior test

On the R3389 motion the true peak on all pieces except 13 is below $.9445$ ppb. In particular the whole-motion peak occurs on the surviving middle shoulder, away from the two attachments.

[Run 49232039686](https://github.com/Rogerhu12/math-research-public/actions/runs/49232039686). On each of the fifteen R3325 pieces and a fixed unit material tangent use R2618's degree-$e=d_{13}$ approximation $A_e=\sum_{i=0}^e c_iT_i$ for the physical tangent of R2151. Here subscripts on $A$ denote degrees. Use the actual stored upper bound $D_j$ in R2618's report for the degree-$j$ remainder, before choosing thresholds. These numbers apply to either reference since the coordinate length is below 5 for either. In particular
$$
 |c_i|\le D_{i-1}/2.06,\qquad i\ge1,
$$
because each component contribution to $c_i$ is charged in $D_{i-1}$ with the factor $2.06$ and an extra denominator ratio at least one.

**B contribution.** For $e+8\le p\le2e$, retain all frequencies through $p$ in the squared length of $A_e+U$ with R3325's $U$. All terms involving $U$ remain since it has degree eight. By $2T_iT_j=T_{i+j}+T_{|i-j|}$ the omitted price in ppb is at most
$$
 b_p-.000201=\frac{10^9}{2(2.06)^2}
 \sum_{\substack{1\le i,j\le e\\ i+j>p}}D_{i-1}D_{j-1}.
$$
For the R3325 spatial value $m$ at the nodes take the minimum of $\sec(p\pi/(8e))(m+b_p)+b_p$ over these $p$, separately on every radial cell. This includes the original position approximation allowance in both directions.

**Transfer.** Replace $A_9$ in the precision-indexed notation of R3325 by the degree-$q$ approximation, $8\le q\le e$, at a cost $2\cdot10^9(2.1\cdot10^{-6})D_q$ ppb against the true tangent in each direction. Use R3325's original spatial value with its unrounded secant product. The resulting degree at most $q+8$ uses the factor $\sec((q+8)\pi/(2N))$ there. Minimize over $q$. Combine these two estimates by R3325.

Results in ppb on 965 cells per shoulder. Cell indices start at zero. The maximum over the fifteen shoulders is below $.905932$.

Piece | Maximizing cell | $p$ | $q$ | Upper price
---:|---:|---:|---:|---:
0 | 452 | 36 | 19 | .213028
1 | 562 | 18 | 8 | .118843
2 | 461 | 21 | 9 | .102679
6 | 0 | 34 | 18 | .696005
7 | 0 | 22 | 9 | .569762
10 | 53 | 23 | 9 | .844456
11 | 53 | 32 | 17 | .855123
12 | 176 | 28 | 13 | .705995
17 | 193 | 22 | 9 | .834207
18 | 206 | 26 | 13 | .888628
19 | 206 | 34 | 18 | .884304
20 | 98 | 26 | 11 | .667815
22 | 40 | 16 | 8 | .905932
23 | 40 | 34 | 17 | .786776
24 | 273 | 31 | 15 | .639757

Report SHA-256

    a9dc451877d9c5f67938829d570269c07f8728c53e0998f3068057454713edce

Use R3409 on 9, R3349 on the other shoulders and disks, and R3317's live support inequality with this new limit. This also supplies R3345's right attachment. R3405 exceeds the exterior ceiling, and R3341, R3345, R3369 and R3389 exclude all the attachments and accurate intervals. The remaining disk bound on 13 is in R3389.
