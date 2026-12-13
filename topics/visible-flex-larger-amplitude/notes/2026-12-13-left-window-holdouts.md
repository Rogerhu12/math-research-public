# Which neighboring physical clocks interpolate well on the left of .697?

This numerical test keeps the R2698 initial map and its metric $g'$, with the same thirteen positive positions and final displacement. Write $u=.622$, $v=.697$ as binary64 numbers interpreted exactly, and $t_j=v-(v-u)j/32$. Use the R2151 world map $P(t)$, the two R2698 maps $Y_u,Y_v$ and the final clamped quintic spatial basis $A$ with 553104 free entries. The first thirteen clocks $j=0,\ldots,12$ are from [the direct physical solve](https://github.com/Rogerhu12/math-research-public/actions/runs/49052038536/job/150883139901), artifact 16654577993. The archive contains correction vectors $Z_j$ with $Z_0=0$. Its ZIP, report and NPZ SHA-256 are

    64efc784c4977722895dd25803e818b8e263b893d4b5466ea192a41f5e8e9717
    0229914e12ca34a85c804bd7c23776ec799f72a98231e9291328975c099a1dfc
    9f155450d00df3b9b35a0984797927f92ac9ff5f0fd54319fd38cded9a367ac4

For each $p,d$ with $0\le p\le12-d$ and $4\le d\le8$, let $L_{p,d}$ interpolate the $Z_j$ on the integer stencil $p,\ldots,p+d$. On any subinterval $[a,b]\subset[p,p+d]$ the candidate position is
$$
 F(x)=P(t_x)+\frac{x}{32}(Y_u-P(u))+
 \left(1-\frac{x}{32}\right)(Y_v-P(v))+A L_{p,d}(x).
$$
The $x$ coordinate runs backward in time. Adjacent intervals sharing an integer endpoint match in actual positions there, since both evaluate to the same stored vector. All tests concern the spectral norm of the relative Gram difference against $g'$, in ppb.

## Initial search

[First workflow](https://github.com/Rogerhu12/math-research-public/commit/28945508ab504e8952dadc1484de5797dd235270), [run 49064123164](https://github.com/Rogerhu12/math-research-public/actions/runs/49064123164). The search finished before an error in the independent check. A loop reused the initial displacement variable for an interval list. When constructing the new reference grid the program tried to index that list with the basis indices. Discard this run as a source of held grid results.

For each consecutive pair the search used the seven degree-six Lobatto points and two shifted spatial grids. Each grid includes the boundaries. The numbers of interior points on the two radial axes and the angular axis are $(99,66,72)$ and $(163,104,93)$, with shifts $(s,1-s,s)$ for $s=.427,.819$ respectively. Background jets were interpolated at 17 Lobatto points over $[0,12]$. This step was numerical and has no remainder certificate. The following are the smallest peak values found separately on each grid over every eligible stencil, rounded to six decimals.

Interval in $x$ | Shift .427 | Shift .819 | Best $(p,d)$ on both
---|---:|---:|---
$[10,11]$ | .085060 | .097303 | $(4,8)$
$[11,12]$ | .539523 | .573438 | $(4,8)$

Thus neither last interval survived the $.01$ screening threshold in this family. The test permits no inference about all possible interpolations between the same endpoints. Using the maximum of the two grid prices and minimizing piece count before peak cost gave two candidates reaching clocks 9 and 10.

Clock intervals | Successive stencils $(p,d)$ | Screened peak
---|---|---:
$[0,1],[1,9]$ | $(0,5),(1,8)$ | .007996
$[0,2],[2,10]$ | $(0,5),(2,8)$ | .009581

## Independent grids

[Corrected workflow](https://github.com/Rogerhu12/math-research-public/commit/69f047e086dfa3ee498a43c40e63c7e4d0a68593), [run 49066803554](https://github.com/Rogerhu12/math-research-public/actions/runs/49066803554). The reference displacement is bound at definition of the frame constructor. The program measures the physical anchor errors directly. For each selected interval it interpolates the relative Gram tensor at 33 Lobatto points and converts to Bernstein controls on each half step. This is a second numerical screen. The spatial labels have the independent phase shifts $.317$ and $.863$ with six samples per radial cell plus boundaries and inherited knots.

There were 2420294 labels in each held set after removing repeated chart boundary rows from the count. The table gives strict upper roundings of the computed maximum in ppb over all half-step Bernstein controls.

Interval | Stencil $(p,d)$ | Phase .317 | Phase .863
---|---|---:|---:
$[0,1]$ | $(0,5)$ | .009900 | .009914
$[1,9]$ | $(1,8)$ | .007583 | .007919
$[0,2]$ | $(0,5)$ | .009900 | .009914
$[2,10]$ | $(2,8)$ | .010176 | .010292

Thus the first two rows together survive both independent screens. In the last row the final half-step alone exceeds $.01$ ppb on each grid, with values between $.010175,.010176$ and $.010291,.010292$. At clock 10 the direct position still costs below $.008009$ ppb on both grids, and at clock 11 below $.009015$. The clock 12 position exceeds $.01014$ on both. The failure of one Bernstein upper test does not give a lower bound on the true continuous peak.

The horizontal half-distance of the same material marks increases, in this reverse ordering, from $.90174684$ at clock 0 to $.91574727$ at clock 9 and $.91730764$ at clock 10, rounded to eight decimal places. A further three-piece candidate joins the first two rows to the restriction of the last row to $[9,10]$. The two corrections agree at 9 because both stencils contain the same physical map there. One may therefore test this last interval independently and keep the shorter continuation if needed.

The cumulative report SHA-256 after phases $.317$ and $.863$, respectively, are

    642ef295bf6cd4252e53e67d77983e87759dc9afcdd1e6908bcfc363983f4eca
    8ae536ef638de3b811e35724c8b094904b861c3e7d9853cdcaa53afb7636a2b1

A complete continuation requires checks over the entire material domain with controlled time remainders, reach and both attachments. The two search grids and two independent grids alone do not provide those checks.
