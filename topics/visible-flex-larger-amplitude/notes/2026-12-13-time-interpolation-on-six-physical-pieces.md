# R3247. Time interpolation fitted to the actual B metric on six intervals

**Numerical test.** On each interval retain $Y_R$ and the original $g_B$. Reuse the high-frequency position fields of R3099 and the second band of run 49060595962 on 13. Fit only the time coefficients of the already solved physical fields. Here are upper roundings in ppb of the actual nonlinear peaks from both spatial checks together. The last three columns give the cumulative updates after one, three and four fits at each time.

Piece | Fields | Time order | Original | One | Three | Four
---|---:|---:|---:|---:|---:|---:
13 | 119 | 72 | 3.10280 | .81094 | .70427 | .64306
9 | 16 | 32 | 1.19388 | .37803 | .37803 | .39770
8 | 32 | 56 | 1.19334 | .41704 | .37803 | .41534
4 | 16 | 32 | 1.83533 | .38919 | .54263 | .61842
3 | 16 | 32 | 1.73958 | .30442 | .49059 | .51455
5 | 16 | 32 | 1.31426 | .19706 | .33182 | .36418

The two fourth-fit peaks on 13 are below $.643059,.640353$. Both are at $u=.5335337843199014$, far from the earlier pressure near the left endpoint. The joint check of the third fit on 8 and 9 peaks at their unaltered common end. On the early pieces 3 through 5 extra weighting worsens both independent checks. These are sampled comparisons.

**Actual fields and clocks.** On every piece take all nonzero increments of both stages on the $(180,123,66)$ space of R3099. On 13 also take all 63 interior first increments on $(256,164,73)$ from artifact 16657377487 and its second increments at indices $1,\ldots,12,52,\ldots,63$. Use the exact stored arrays ix for their order. Call these Cartesian fields $Z_j$. On 8 and 13 use the corresponding R2686 denominator $D$ and take the saved binary64 abscissae $u_i$ from the phase $n\theta-2\arg q(e^{i\theta})=i\pi$ with $u=(1-\cos\theta)/2$. Elsewhere use $D=1$ and ordinary cosine nodes of order $n$ from the table. At each such node choose a row $a_i$. Add to $Y_R$ the actual position
$$
 \sum_j\left[\sum_i L_i(u)D(u_i)a_{ij}\right]Z_j/D(u),
$$
where the $L_i$ are ordinary Lagrange polynomials for this list.

For the initial row $v$ take the first increments on each band with the R3179 cubic weights and zero coefficients on second increments. Use these endpoint rows rounded to integers. At interior nodes start with $a=v$. Write $r$ for the current Gram error in the orthonormal B frame, in ppb, and $J$ for its differential in the $Z_j$ directions. At each sample $h$ take
$$
 w_h=\min\left(45,\big(1+|r_h|^2/(\operatorname{mean}|r|^2+10^{-20})\big)^p\right)
$$
and normalize $\sum_h w_h^2=1$. Minimize $\sum_h w_h^2|r_h+J_h b|^2+.004^2|a+b-v|^2$, replace $a$ by $a+b$, and recompute. Use $p=0,.26,.42,.55$ in that order.

Fit on 15502 sites of the $(3,.431,197)$ grid of the original $(164,107)$ radial mesh, subsampled by the rule in the source. Check on that mesh with $(4,.261,239)$ and $(5,.907,267)$, including boundaries, using the odd nodes at double phase order, all ordinary cosine nodes at order $n$, the first and last four interior cosine nodes of order 128, and $(i+\mathrm{shift})/9$ for $0\le i<9$. On 13 include also the former witness at physical time $.63012809$.

[Run](https://github.com/Rogerhu12/math-research-public/actions/runs/49074872585), [source](https://github.com/Rogerhu12/math-research-public/commit/8a71ba4c71f4381b76f8a7e0a64a040ecff14903), artifact 16665398600. State and held report SHA-256

    a5cc0af3a346e71c4884d0bbad0373bdd3abf43f9c03124fd58e5d175ccbd263
    4b1f811c51d9988ceda43af6523d76a2d94dc79c4cda97f72cf2c0bd4331380f
