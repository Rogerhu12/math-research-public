# R3134. Replace both obstructing B knots and six other positions without losing the five global drops

**Fixed physical B input.** Take all six paths of R2874 and prescribe the R2718 fourth positions at the stored times
$$
 .015225383132953851,\ .622,\ .697,\ .703125,\ .776,\ .856,\ .972,\ 1.
$$
All are original first-grid knots. The first six new positions cost below $.01$ ppb, including **both** positions obstructing pure interpolation in R3107. The final two cost below $.025$ but above $.01$ ppb. The new paths satisfy all five strict peak comparisons of R2874 on the whole sphere and all times. The peaks of the first five are unchanged exactly. The last lies in $(3.10349449,16.2)$ ppb. All are continuous into spatial $C^2$ and embedded with the R2694 displacements. Degrees one and sixteen and the rational path have reach $>.3307$ over $[0,1]$. For the other three the new portions have this bound. The early levels can exceed one ppm.

**Definition.** For each old path $Y$ write $D_i$ for the prescribed map minus $Y(t_i)$ and $m_i(t)$ for the maximum of the uniform differences of the first and second jets of $Y$ from that time in the R2830 regular frames. Add $\sum_i s_i D_i$ with
$$
 s_i=L_i(t)(1-10^4|t-t_i|)_+(1-10^{12}m_i(t))_+,
$$
where $L_i$ is the piecewise linear hat on the first grid. Only one term can be active. The old secant coefficient of the corresponding first-grid displacement is precisely $L_i$. Thus subtracting $s_i$ from that coefficient leaves a nonnegative coefficient, and the third-grid displacement enters with weight $s_i$ along with the fourth increment. The interior budgets of R2742 and R2874 are unchanged. R2694 gives the geometry reduction.

**Static tests.** For each $D_i$ subtract the first-grid position increment from the sum of the third and native fourth increments. R2818 on $784+520$ cells gives the following upper bounds, using the quadrature of the first columns for $p$ and addition of the last two Hessian charges for $q$. The units for $p$ are millionths.

Times | Shoulder $p$ | Disk $p$ | Both $q$
---|---:|---:|---:
First, .972, 1 | 1.50 | 15.60 | .0081
.697, .703125 | 23.90 | 10.32 | .0073
.622, .776, .856 | 17.30 | 10.75 | .0076

R2734 and R2766 give the first row of positions at $k=3.02378$. For the five others both R2710 signed tests pass on $1234+815$ cells each with singular values above $.21738,.81784$ and margins above $.000136,.0953$ on the shoulder and disk respectively.

**Metric.** All clock maps before replacement belong to $Y_R$, so they cost below 16.2 ppb. On each support the tangent on a $g_B$-unit direction changes from its knot value by less than $5\cdot10^{-12}$ by R2159 and R2506. Thus the old price is below 16.22 ppb there, and that of $Y(t)+D_i$ is below $.04$. By the table $\|dD_i\|_{g_B}<.000121$. With $M$ the actual old peak, the squared chord identity bounds the corrected price on the support by
$$
 (1-s_i)\min(M,16.22)+.04s_i+14.65s_i(1-s_i).
$$
This is below 16.2 for the rational level, using $M<16.2$. At all earlier levels $M>125.586$ by R2874 and is attained off the supports, proving equality of the peaks. The last lower witness at $.63012809$ from R3107 is also unaffected.

**Curvature.** At every frozen knot the common old map satisfies the two signs at $k$ by the individual R3006 piece tests, irrespective of the intervening time law. Start from the fourth position for the jet bounds. The R2710 mass tests allow 26 and 151 on its tested jets before undoing the disk scaling of at most $(17/16)^2$. By the static tests and the table the frozen segment therefore allows $b=.20,h=400$ in R2830. Its signed loss is bounded by
$$
 (2kp^2+2pq/b+3h(p/b)^2)/8 < .00000242
$$
using $p=.000024,q=.0081$. The active change from frozen jets costs below $3\cdot10^{-8}$ as in R3082. Raising $k$ by $.00010$ suffices at stretch above $.199$. Apply R3098 and R3006 outside the supports for the stated global tube bounds.

[Run 49060829450 source](https://github.com/Rogerhu12/math-research-public/commit/14600ae994636429450846de94dceb9343d38d0c), parts 0–1. Use indices $(5,6,0,4,12)$ and $(7,8,3)$ of the stored B table. Report SHA-256

```
9ca85e20767e8272d1c7e5f97035c345143f5af8922426ead574e62691e55041
50cce7754312e1c59410c3470fe81d5a1fc2cca47063acfc93ef9d17334603a1
```
