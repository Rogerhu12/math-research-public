# R4064. Material basis errors on the actual five exterior graphs

Use R3924 on pieces 20,33,38,42,61. Take all R3800 radial strips through the end knot $3.1616$, splitting both at the old support edge and at each knot of the material radius. Use R4048's labels and degree 16 in radius, 18 in angle. Discard the three fixed zero columns at the outer end of the material radius. This also allows the rounded terminal argument to fall just outside the support. The maximum absolute control before scaling is below $5.13$ by R3924's MATERIAL_COEFF prints.

In [49300297400](https://github.com/Rogerhu12/math-research-public/actions/runs/49300297400) use Arb at 640 bits. Compare the actual sampled binary64 rows, before any even or odd folding, with the exact value and first derivative rows on the target Lobatto grids. For the angle take equal sectors. For radius use the exact stored knots. On the degree-zero span $i$ start with unity at $i$. When reaching degree $d$ distribute the previous coefficient at $j$ between $j,j-1$ by factors $f,1-f$ with $f=(x-t_j)/(t_{j+d}-t_j)$. Differentiate this rule simultaneously. The spans are determined by the whole subinterval or the equal angular index. At shared endpoints the two relevant value and derivative rows agree.

The row sums of absolute discrepancies for either variable are below $10^{-11}$ on values and $10^{-8}$ on derivatives. Folding and discarding columns do not increase these estimates. Exact basis rows have absolute sums one on values and at most $1540$ on derivatives by the ordinary B-spline difference rule. Hence even allowing 1000 binary64 roundings per path including the two contractions and the linear time weights, the error in any component of a value or derivative, in nanounits, is below $3\cdot10^{-10},2\cdot10^{-7}$ respectively. For instance on a derivative use $5.13(10^{-8}+1541(10^{-11})+1541(1000)2^{-52})$.

For time compare the actual pressure rows with R3740's exact cubic formula on each material subinterval at Lobatto degrees 13 through 32, by solving the second derivative equations over balls. The pairs of numbers of pressure and material intervals are $(4,8),(4,16),(8,16)$ and the supplementary cases $(4,4),(8,8)$. The maximum row error is below $10^{-12}$. The graph weights use just a rescaled cosine with argument displacement below $10^{-15}$ in the unit interval. As in R3800 these tests are for the specified binary64 operations, with identical coefficient arrays.

SHA-256

    444403876acc9362ee252c322a6c1b5aed82a731acc7168f3e75de7d4fd7f707
