# R3150. Centering two signed errors on the four-position motion

**Proved.** Use the fixed R3002 initial surface and metric of R3118. The whole-time all-direction bound $196.4$ ppb can be replaced by **$81.96$ ppb**. Keep the same four maps at $1/3,17/48,31/48,.972$ and their R3118 neighborhoods, including the strict peak comparisons there. The path is continuous into spatial $C^2$ through embeddings on $[0,1]$, with reach $>.3307>.1D^*_0$, $\delta_{\rm mat}>.6628$ and $\delta_E>.06450$. This is an upper bound on a modified movie. Convergence on the intervening times is open.

## The signed normal term

Use $Y=Y_R$, $g$, $s$, $A_s$, $g_s$ of R3102 with R3110 and R3118. Here $W=A_1-A_0$ denotes the **sum** of the two initial changes made to B. Use the R3058 choice of normal and scalar projection, with $h$ the minimum of 1 and the widths on the R3102 initial focal partitions. Its distance regularity proof applies literally. The initial frequency after the two changes is at most 165 before rotation of the disk tensors, orders after clearing disk divisions are below 200, the inverse stretch is below 5 and the Hessian bound 180 follows from the jet masses below with the disk factor $(17/16)^2$. All these bounds are on the initial sphere. Thus for $\epsilon=2^{-90}h$ we have $|N-n|<10\epsilon$ and $\|DN-S\|<10^{-9}$ with $S$ the distance Hessian there.

Use the matrix $J$ of R3074 for this $W$, so that its quotient on a unit direction is $T=-2\cdot10^9(n\cdot W)v^TSv$. The following are bounds on all cells, including both ends of each cell. The two price columns have already been enlarged by the interpolation test.

Chart | Cells | Stretch above | Lower price above | Upper price below
---|---:|---:|---:|---:
Shoulder | 892 | .22986 | -70.112 | 67.476
Disk | 602 | .81666 | -4.411 | 5.712

Use [Run 49063227730 source](https://github.com/Rogerhu12/math-research-public/commit/c36a74394539ce8d4a7af05d640edc435b28ca3a), parts 0–1 and [Run 49072166743 source](https://github.com/Rogerhu12/math-research-public/commit/c343a21810037bc72104c6bb721bd3abaf58b8be), part 0. Report SHA-256 in this order

    e667e3facac531008169fbd6836208c9d9ad2b27e4596d3f668b07c8e2f5cb53
    b8c3d88beddc048529387a97aaca74fe2a1f1dc0fadcf0290bc015a16ad4bbfe
    c46947bebb6056074bb56bb58e7772632ed311d4dda6adf2192073fd49e29d54

The first run uses the two ordinary matrix inequalities of R3074 with $w_0$ capped at 29.76 by R3102, absolute multipliers below 181 and the same tensor interpolation, replacing $.0001$ by $.001$ in its enlargement. The disk scaling applies to both matrices by congruence. For the extra addition in $10^9W$, the second run bounds the separate coefficient masses by 21 per component on every identical cell. Thus rounding before and during the addition costs less than $10^{-10}$. As in R3074 the masses for the differential, Hessian and each component of the summed change are below 25, 150 and 1000. Use its evaluation errors $10^{-10},10^{-9},10^{-8}$ respectively and normal error $10^{-8}$, also when replacing the retained arrays by true jets. The Gram change costs less than $10^{-5}$ at multiplier 181. In $J$ the leading normal error is at most $4(29.761)(151)10^{-8}$, and the direct changes in the other two factors cost less than $4\cdot10^{-6}$. Doubling these allowances to cover both nodes and return to true arrays leaves room in $.001$ for the two-by-two arithmetic. Hence
$$
 -70.12<T<67.48 .
$$

Put $\alpha=1-s$ and $d=29.76\cdot10^{-9}$. In the R3058 scalar-root calculation take $\|dW\|_{g_s}<.00000261$ from the zero row in R3102, using $g_s>(1-4.001\cdot10^{-7})g$. The normal discrepancy on the search segment is less than $.00000261+3.024(3d)+10\epsilon<3\cdot10^{-6}$. Thus
$$
 |\nu-\alpha n\cdot W|\le1.512d^2+.00000261d+2\cdot10^{-11}d<10^{-13},\qquad
 |\beta|<3.1\cdot10^{-6}.
$$
Using the same output differential, the squared-length remainder after $\alpha T$ is below $.012$ ppb, since
$$
 2(3.024)10^{-13}+4d\,10^{-9}+(2d\cdot3.025)^2+
 (3.1\cdot10^{-6})^2+20\epsilon(3.1\cdot10^{-6})<1.2\cdot10^{-11}.
$$
The projection has the same regularity and degree-one property as in R3030.

## Center the variance too

For each active support use $Y(t)+sD_i$ before the label change. Its Gram difference from $g_s$ is the convex combination of the two end differences **plus**
$$
 s\alpha\big((dW)^TdW-(dD_i)^TdD_i\big).
$$
In ppb on $g$-unit directions the coefficient in parentheses is in $[-200,1/150]$ by R3102, R3110 and R3118. The two end differences cost at most $12.19$ by R3166 and $.12$ by the live cutoff bounds in those three papers. Off the supports use $s=0$.

After projection multiply the position by the positive dilation with squared scale
$$
 1+10^{-9}\alpha(1.32+100s).
$$
This centers the signed transport interval and shifts the signed variance interval into $[-100,100.007]$. Converting the preprojection error to $g_s$ costs less than $.001$ ppb by R3102. The products of the three relative factors cost less than $.001$ ppb in total since the separate absolute changes are below 215, 71 and 27 ppb respectively. Including the root error gives the full bound
$$
 (12.19+68.80)(1-s)+.12s+100.007s(1-s)+.03<81.96
$$
by completing the square. At $s=1$ the projection and dilation are identities. This includes zero and each of the four closed neighborhoods. Elsewhere the enlargement preserves the tube bound, and at time one the scale differs from one by less than $10^{-9}$. Using the original positional bounds with the symmetry center at zero this costs less than $10^{-8}$ in each displacement. The R3102 losses $.000846+5d$ plus this cost still give the stated inequalities from R2151.
