# R4028. Joint exterior bounds with the actual pressure middle knot

Use R3732 at $s=1$. On the entire closed pieces $34,38,33,20$, respectively, the price in ppb is below $.308,.482,.494,.474$. Use [49272258025](https://github.com/Rogerhu12/math-research-public/actions/runs/49272258025), first the even strips in the displayed order and then the odd strips. There are 446 of each parity per piece, with $92,720,N=8d_{14}$ intervals in radial cosine, quadrant angle and time cosine.

Use R3968's frame and arithmetic. MIXED_PLAN and MIXED_RESULT permit $(a,b_0,b,c_0,m)=(1.9,.02,.008,.002,4.67)$ and the $.001$ allowance. The frame checks have $v_j$ below the R4024 choices. The initial defect is below $.022$ by R3968 with raw bound $.01343$ and 92 radial intervals. Use the R3972 and R3454 signed B bounds $b_i=.303,.129,.303,.693$.

In angle use R3968's cubic including both one-sided filters at the pressure breaks. In time do the same at the middle node, since the pressure law has a separate cubic on each side. At that node use the true exterior value on B but on pressure apply the ghost rule to the **price**, keeping all its signs including both squares. Indeed the final block approaching the middle in each direction has at least four samples, with one additional background sample beyond the knot. At the two full time ends use ordinary reflection.

Take $A$ to bound the 16 columns after the three raw readings, now with $H_{3/8}$ in radius. The pairwise maxima give
$$
 A=(.257045,.429856,.438980,.409395),\qquad N=(120,128,128,128).
$$
At fixed target time and angle apply R3968 to $B+WP_*W^t$ using R4024. At radial nodes the arithmetic error for the interpolant in time and angle is below
$$
 a=1.25^2(.001)+1.65^2(.00014m^2+.000001).
$$
In radius the resulting exact-data interpolant is within $e=1.25^2(.000002)$ of degree 37 by R3459 since $P_*$ has radial degree 12. Apply R3138 at ten consecutive radial nodes. Its interpolant on the measured data lies in the convex hull of the tested arrays because the radial filter commutes with both other interpolations. Its original data row has absolute sum below $1.566$ by R3979. This gives
$$
 \frac{A+1.566(a+e)}{1-(63/262144)(37\pi/92)^{10}}+e.
$$

Add R3968's two-axis error for B with $\pi/4$ replacing $2\pi/7$ and $b_i$ replacing $.303$. For the pressure interpolate first in angle and then in time. With $c_i,d_i$ respectively the displayed angle and time costs of R4024 before the factor $1.022/1.01$, add
$$
 \frac{1.022}{1.01}c_i+2.65(.00024)m^2+
 1.65\frac{(\pi/N)^4}{24}\left(\frac{1.022}{1.01}d_i+11^4(.005)m^2\right)+.000127m^2 .
$$
The last term restores the actual transfer. Divide by $.978(1-2.2\cdot10^{-9})$. For instance $a<.00989$, the radial denominator exceeds $.997$, the two-axis B costs are below $.0066,.0029,.0066,.0149$ and the four pressure additions below $.0174$ each. Off the support the shoulder cost is below $.053$ by R3976 and disk cost below $.128$ by R3972.

SHA-256

    683cb7d96a99d23df4c7aa39db058174ae69baf85737644d150e7af02c6f1497
    37b8658ace23b695508333c84737cfaf68f54ef79483e0760b09ce2f37d3937c
    5690659b1d7d43daff34aaa96c541fbbb79c0454bd3990649facce51736328cb
    d2628a831f8673cace2f03ed903ec138dc9e6bc86785441dbde47243e217808d
    8a91b4afd9fa4df36935002548bae49a5cfedc3ec4fc5ca28302009a79adc5f5
    c95851b5920cc858bbf3be60b45c5684c1dfe0e8f0a42013cdd5fdcd253d6df8
    8027616919d54e53ca6b163625c504dfedb35d1e711932893be553db3e3318f4
    f2d3a95aabd8ec4e68453fb631d6fc05c4113374637156983c19a48622e54742
