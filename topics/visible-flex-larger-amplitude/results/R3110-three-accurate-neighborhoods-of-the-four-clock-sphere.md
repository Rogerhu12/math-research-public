# R3110. Three fitted positions with accurate neighborhoods on the four-clock sphere

Take $g^*$ of R3002 and all three fourth-level positions at the stored $1/3,17/48,31/48$. They occur simultaneously in a motion satisfying all the R3102 geometry and the **same whole-time bound of 196.4 ppb**. Moreover, one can keep the exact R3006 position increments in closed neighborhoods of all three clocks with peak below $.0095$ ppb there. On those same neighborhoods and with those same increments the R3002 third levels have peak above $.025$ ppb at each time. The neighborhoods are specified by a jet test below. No substantial time width or control of the entire intervening arc at tolerance is asserted.

**New insertion.** At $e=17/48$ take the R3002 difference $Z_4(e)-Y_R(e)$ exactly as in R3102, including the negative rational interior of piece 8. On the R2958 change partition, upper bounds in millionths are

Chart | Cells | Position | Radial | Regular angular | Hessian terms
---|---:|---:|---:|---:|---:
Shoulder | 1234 | .763 | 4.068 | 23.145 | 455, 1289
Disk | 812 | .044 | 5.745 | .468 | 4855, 7352

In particular use $p=.000024$ and $q=.01221$ as differential and Hessian bounds. The new support is disjoint from all existing ones and is within the R3102 embedding allowances. By the B lower stretch $.22477$ the derivative difference on a unit B direction is below $.000107$. Thus its squared variance coefficient is below $11.45$ ppb, within the previously paid 200. With R3002 and R3006 the frozen segment metrics exceed $.999999g$, so take $r=.000108$ in R3102. The R2710 computation on the changed endpoint with $k=3.02378$ gives stretch above $.20821,.81784$ and margins above $.000960,.5111$ on $1234,815$ cells respectively. Now $kp^2+rq+600r^2<.000009$. This is covered even after disk conversion. The R3102 segment argument and jet allowance therefore apply throughout the fourth support, counting zero.

**Live motion at the fitted clocks.** For each positive center $e$ write $m$ for the maximum over the two regular frames and the whole sphere of the first and second spatial jet differences of $Y_R(t)$ from $Y_R(e)$ in Euclidean array norm. In the positive cutoffs use
$$
 s(t)=\min\{1,\,2(1-10^6|t-e|)_+,\,2(1-10^{11}m)_+\}.
$$
All active times still have $m\le10^{-11}$ as needed in R3010 and R3102. Indeed only the change of $Y_R$ from the frozen segment and the $.12$ ppb full-change estimate require this bound. Neither needs $m$ divided by $1-s$. At zero leave the old cutoff unchanged.

Take the closed connected component containing $e$ of
$$
 |t-e|\le 5\cdot10^{-7},\qquad m\le3.8\cdot10^{-13}.
$$
It contains a neighborhood by spatial $C^2$ continuity. Here $s=1$ and $\psi_s$ is the identity. Thus at level four the actual position is $Z_4(e)+Y_R(t)-Y_R(e)$. On any $g^*$-unit tangent the increment in its differential has length at most $3.8\cdot10^{-13}/.22476$ by R3102. For level four add this to the upper speed $\sqrt{1+10^{-9}/166}$ and subtract it from the corresponding lower speed, then square. The error is below $.0095$ ppb. At level three start with the R3002 violating unit direction for $1/35$ ppb. Even changing the speed toward one by that amount of differential increment leaves more than $.025$ ppb in squared speed. This comparison of actual maps requires no grid between clocks. The geometric claim here concerns the fourth-level movie.

[Run 49043718471 source](https://github.com/Rogerhu12/math-research-public/commit/c5c35870d86509967c104a9527e084a6eed7ac68) part 4 and [Run 49031574024 source](https://github.com/Rogerhu12/math-research-public/commit/c644edca7bd8c1e6fdac824c0376eb15487bb289) parts 6–7. Report SHA-256 in order

```
d49c20992c021535b4a3d6139a63511e1991122795984d762c5e59b1e6eb045a
a17d713c8019ca3d0f250acbb3191bcbb3654bb88e6dca04b712ac07a43aefe3
5e67f70484a8e427621383c084c67efb5b52a2e8204242bef56a5a21abef3072
```
