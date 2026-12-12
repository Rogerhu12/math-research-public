# R3002. Three strict whole-sphere refinements with room for time interpolation

Use the three stored binary64 clocks of R2974. This time fix the following single new initial surface $X^*$ and $g^*=(X^*)^*e$. In ppb, for the maximum of absolute relative squared-length error over all material points and directions,
$$
 E_3^*(t)>1/35,\qquad 1/280<E_4^*(t)<1/m(t),
 \qquad m(31/48)=m(1/3)=185,\quad m(17/48)=166 .
$$
Thus all three fourth levels have room for a time error exceeding $.0039$ ppb. A bound at other times requires additional control.

**Positions.** Start with the joint R2958 output of run 48982063191 part 0. Keep its B base, knots and $.76$ field w. Take the W and Z arrays after twelve shared steps in [Run 48986202153 source](https://github.com/Rogerhu12/math-research-public/commit/7a5736d9539ba8cabd2b00d72068d9046ca4e1a8) part 0. At zero add w and W to B as in R2958. At a positive clock add the corresponding Z to B for level three. For level four add only the $(1229,768,92)$ Z row from [Run 48998779609 source](https://github.com/Rogerhu12/math-research-public/commit/cc2da5423a7d3a906c59fd4296e87d4de99f0143) parts 0,1,2 in the order $31/48,1/3,17/48$. The archived w and M match the same w and W exactly. The metric is fixed throughout each refinement and across all three. It differs from the R2958 metric.

**Verification.** Apply the R2958 closed-chart proof to $g^*\pm b(g_j-g^*)$, testing both signs for $j=4,b=m(t)10^9$. After the interpolation and $2\cdot10^{-5}$ allowances the minimum margins on all 1278 shoulder and 834 disk cells are respectively above
$$
 (.0000137,.001103),\quad(.0000498,.00553),\quad(.000000349,.03803).
$$
For the lower bounds use the indicated sign and angles of the exact R2958 grid with $b=35\cdot10^9$ on the shoulder at level three and $b=280\cdot10^9$ on the disk at level four. The last column bounds the minimum eigenvalue from above including the rounding allowance.

Clock|Level|Sign|Cell|Local radius|Angle|Bound
---|---:|---|---:|---:|---:|---:
$31/48$|3|−|543|.25|.09817477042468103|−.00168
$1/3$|3|+|613|.75|1.1596894756415448|−.03159
$17/48$|3|−|594|−1|1.0921943209745766|−.05887
$31/48$|4|−|572|1|.7853981633974483|−.09697
$1/3$|4|−|574|−.75|.7976700097005334|−.20175
$17/48$|4|−|574|−.75|.7976700097005334|−.23502

[Run 49016187214 source](https://github.com/Rogerhu12/math-research-public/commit/479e23b5b9fb0715d1af3d71aaca08d73edcb6b2) parts 0–3 and [Run 49026877216 source](https://github.com/Rogerhu12/math-research-public/commit/c3311b75af2579195ef8207760805b773f016fcb) parts 0–1. SHA-256 of the four position states then six chart reports in the cited order

```
237125e4b6bb7cb53a8d131b206e7d60245645b63b14a15543ae726d35c2f060
62e50a65aa247dd6e6457a210e3935a698911e6fdb220d55b85b95ed3887a623
a40bde9f507e460f5ad0b2ac22aace3e602ce85528941fd045500bfb593b69de
7b1d1e5fbe68bb14885745b8b5a651d1988c65d1227ed0dc956fa8be766d8495
426bd41df4781b531540db565e18fc859ec7a6b7acd49b7db129d1b7a72553c5
f4827f2a90fb60738943883d9cf743135197d82e6bd62072ae958c611ee3f2db
5ef3f278c9ddd7770cef4512ef7a902beb1fc892f0ca76881b84c57f84186b6f
be945999b47d4dfcb4a917e4edb081242a061923e18408d8ca27065be8f01442
c481b8820163565aeff476efd8d9f467b90565526c2f6718edeb38145f638c95
83d0b2749477b0fe402d766fadb204c970e6724770b390f127a08b97c26d047d
```
