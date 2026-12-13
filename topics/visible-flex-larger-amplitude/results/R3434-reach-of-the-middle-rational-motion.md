# R3434. Reach of the whole rational 38-piece motion

**Proved.** In R3418 add $V_R$ of R2866. All continuous convex interpolations of $V,V_R$ with weight depending only on time have reach $>.3307$ throughout. Thus the last true drop in R3050, from $>321.785$ to $<31$ ppb, also has the full geometric checks. These are the physical B maps without any clock cuts.

Only 12 and 21 change. The endpoints and secants agree. R2858 applies to $V_R$, and R3418 to $V$. Both use R2694 with the common knot part, and convex combinations of their interior columns obey the larger of the R2794 and R2858 position and first derivative bounds in each component. These fit the same R2694 allowances and give the embedding and focal reduction throughout. At every point $dV_R-dV$ has chart Frobenius norm below $.000401$ on the shoulder and $.0000052$ on the disk by the following test. Both fields obey the same pole conditions. 

Use R3178's polynomial curvature computation and the R2826 difference test. Take R2858 parts 4,5 and weight row 2. With Lobatto cardinals $L^d_i$ and $D=\sum w_i L^{32}_i$, convert
$$
 (D,(w_iL^{32}_i)_{1:31},(-DL^8_i)_{1:7})
$$
to degree 40 Bernstein rows on successive order-32 node intervals, bisecting until the first entry exceeds $.00010$ and the remaining absolute row sum is below 8210 times it. Divide through by the first entry. Applied to the two lists of interior fields in this order, the convex hull bounds the **difference** from the actual octic. It therefore also prices each fractional change after adjoining the zero row.

Piece | Rows | Denominator above | Normalized coefficient sum below | Shoulder margin | Disk margin
---|---:|---:|---:|---:|---:
12 | 1312 | .000734 | 476 | .0001289 | .4348
21 | 1353 | .001371 | 3557 | .0002667 | .3165

Use the full radial and Fourier absolute sums for the difference, counting the mixed Hessian twice in the squared norm. The 640-bit ratios are exported within relative $2^{-52}$ plus absolute $2^{-120}$. Each of the 38 inputs has coefficient sum below 100 per jet entry. Thus even $100(3557)2^{-46}$ per entry for the contraction and exports, combined over at most 18 entries in quadrature, fits the $1.2\cdot10^{-7}$ addition. Inflate the positive norm sums by $1+10^{-8}$. Subtract the R2826 fee on each of the $1044+669$ spatial cells in addition to R3178's three interpolation errors and $6\cdot10^{-6}$ reserve. The unperturbed stretch bounds exceed $.2099,.81764$ in chart order. Neither denominator floor in the code is active at acceptance. The displayed margins remain for both signs at $3.02378$.

[Run 49131883119](https://github.com/Rogerhu12/math-research-public/actions/runs/49131883119) and [source](https://github.com/Rogerhu12/math-research-public/commit/33e37f43437683dd2dfbf5db4ece2f56bd8b02fa). Report SHA-256 in piece order, shoulder before disk

```
f41123e10fd71234d6625b75d65b765fa5ecad3d017f92a15ed33def3a02ed7a
525d240fe44312e67f2fcf92a8e0ee616a19cf61cf7ba570981e8535d939aede
48b3198ba6c94f9b39e17504a8d3cfe7e3f60a16f5b686d6ad6df34d31d7ffdc
f2aa94f5afc427d35e769bbf142696c193b53b759ca03c5379f7756d2be8ac2d
```
