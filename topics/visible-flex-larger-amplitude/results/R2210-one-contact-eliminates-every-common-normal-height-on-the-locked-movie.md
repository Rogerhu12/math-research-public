# R2210. Eliminate common normal heights at one true material point

**Proved.** On the exact R2151 movie $P$ take any common spatial height $f$, $|f|\le .00008$, on the moving unit normals. Suppose the initial graph has the smoothness and reach in R2206. The relative metric error of $Y_t=P_t+f n_t$ against its own induced initial metric exceeds $2.066\cdot10^{-9}$. One common material change preserves this bound. A search with transported heights therefore also needs independent moving corrections.

Use one actual R2179 shoulder point $(x,q)=(1.4348079551843502,.05354101898385395)$. Interpret both decimals and the first time as their nearest binary64 values.

|Time|Tangent in shoulder coordinates|
|---|---|
|.015225383132953851|$(1,0)$|
|1|$(1,-1/4)$|
|1|$(1,0)$|

For each row compute the first and second forms $a,b$ with normal parallel to $P_x\times P_q$, and $c=ba^{-1}b$. Contract $a_t-a_0,-2(b_t-b_0),c_t-c_0$ with the tangent twice and divide by the initial squared tangent length. Write $r,l,q'$ for the resulting columns and $w=l\times q'$. Exact elimination of both powers of $f$ as in [R2206](R2206-common-normal-heights-and-the-curvature-cost-of-smoothing.md) gives
$$
 \sup_t\|Y_t^*e-Y_0^*e\|_{Y_0^*e}\ge\frac{|w\cdot r|}{1.002\|w\|_1}.
$$
The directed lower bound before division by 1.002 is $20703691/10^{16}$. Reversing the continuous normal leaves the absolute quotient unchanged.

[price.py](../scripts/r2210/price.py) prints the computation for the R2162 environment. The floating search only proposes rows. At 320 bits evaluate the exact physical Hermite polynomial through two derivatives, plus the R2151 Chebyshev expansions after six endpoint repairs and exact time interpolation. The columns and the determinant ratio use Arb. The latter interval is centered at $2.07036922213312108954\ldots\cdot10^{-9}$ with radius below $6\cdot10^{-91}$. [Run 48905616235](https://github.com/Rogerhu12/math-research-public/actions/runs/48905616235), ZIP 16585144362, SHA-256 `0b9b070a7c037040ce182d883235c575bab6c638660dace10a7dbe6cb5daef61`.
