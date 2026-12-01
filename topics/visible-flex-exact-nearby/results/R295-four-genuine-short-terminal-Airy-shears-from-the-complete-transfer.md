# The four true short-terminal Airy shears through the entire original positive reference interval

On the original selected member and natural labels $j=97,98,99,100$, the genuine terminal reference of R271 has the following signed intervals for $\beta_j=b_j/a_j$. Each printed endpoint is rounded outwards from the stored exact dyadics.

| $j$ | Lower | Upper |
|---:|---:|---:|
|97|.00091087929965|.00091087951103|
|98|.00090454031277|.00090454052270|
|99|.00089830837034|.00089830857885|
|100|.00089218060989|.00089218081700|

Each exact interval has width below $2.12\,10^{-10}$ and is contained in that label's R271 interval. The same real shear enters the negative exponential branch by conjugacy. These are the coefficients of the genuine differential reference. The independent physical exterior Robin solve, the true cut-based cap height and both waist means still belong to the physical problem.

## Propagate the original full potential from the root to the short terminal

Write $n=4j$, $k=n^{-2/3}$, $L=1/2000$, and $x=T/L$. The exact rescaled reference obeys
$$
 Y''=Q(x)Y,\qquad Q(x)=L^3n^2 x-L^2 V_n(Lx).
$$
Here and in the transfer below a prime on $Y$ differentiates $x$. The original received complex common-potential budget at $H=1/6000$ covers the complete $T$ disk of radius $R_0=7/10000$. On it $|V_n|<276$ and $|\partial_T^2V_n|<3830956$, uniformly on the original member and its qualified parameter enclosure. The new calculation reads that original 27645-byte receipt and its last true potential branch. It evaluates the 13 signed coefficients of $V_n(Lx)$ through order 12 by the original reversion at the **individual** $j$, using the admitted intrinsic and two finite background rows with all their angular coefficients and means. The original helper returns $V_n(Rx)$, $R=1/32768$, so coefficient $i$ is multiplied by $(L/R)^i$. For every $i\ge13$ Cauchy's estimate for the actual second derivative gives
$$
   |[x^i]V_n(Lx)|\le\frac{3830956 L^2}{i(i-1)}(L/R_0)^{i-2}.
$$
This estimate also applies to both signs of each coefficient. There is no assumption that the finite Taylor polynomial equals the true potential on the terminal interval.

Construct the two fundamental solutions $F,G$ with root pairs $(1,0),(0,1)$. For either one its Taylor coefficients satisfy
$$
 (m+1)(m+2)y_{m+2}=\sum_{i=0}^m [x^i]Q\ y_{m-i}.
$$
Use this recurrence through degree $N-1=175$, with all 13 signed potential coefficients and all needed remaining interval coefficients. Let $\rho=4/3$. On $|x|\le\rho$, $L\rho<R_0$ and $L^3(400)^2\rho+276L^2<1$. The row-sum of the first-order system is at most one. Along the straight complex segment, its integrated bound gives $\max(|Y|,|Y'|)\le e^\rho$ for both initial columns. The exact omitted Taylor terms in each value and first derivative at $x=1$ consequently cost at most
$$
 e^\rho\frac{\rho^{-N}}{1-1/\rho},\qquad
 e^\rho\rho^{-N}\left[\frac{N}{1-1/\rho}+\frac{1/\rho}{(1-1/\rho)^2}\right].
$$
Every coefficient possibly used before these whole tails is evaluated by directed Arb arithmetic.

At $x=1$ the original terminal data are $(A(h),h A'(h))$, $h=L/k$, $A={\rm Ai}$, $B={\rm Bi}$, with Airy derivatives taken in their own argument. The fundamental determinant equals one identically because $Y''=QY$ has no first derivative. At the root the unscaled value and the Airy-argument derivative are therefore
$$
 z=G'(1)A(h)-G(1)hA'(h),\qquad
 e=[-F'(1)A(h)+F(1)h A'(h)]/h.
$$
Thus $a=\pi(B'_0z-B_0 e)>0$, $b=\pi(A_0 e-A'_0 z)$ by the genuine Airy Wronskian, and $\beta_j=b/a$. No midpoint inverse, finite-band surrogate or independent growing-ray estimate enters this ratio.

The source `astra-fa7bea82-positive-joined-terminal-shear.py` has SHA256 9dafe03a3006856ca172bc052c89ef23078cc71dc3e440295b09e000d41772b9. Its two arguments are the R271 signed receipt and its new output filename. The original 112 root inputs are verified through the R288 receiver and optionally supplied by its immutable local original-byte cache. The original complex-potential receipt is `notes/common_radial_potential_budget_ci/run-43685624307-1/execution.json`, SHA256 d4c48d613cad95a3ad67ccb965acc2e76dc4e7786634a6234850667607ea08e9. The successful 256-bit Arb execution saved the four exact outward $2^{-88}$ interval endpoints in `positive-input/r292-sharp-shear.json`, 341 bytes, SHA256 0b492a336953aa053a2cd842870ea1ea6ac327bad4e1f67df28596f9d6bb5046. Its 480-byte stdout is `positive-input/r292-sharp-shear.txt`, SHA256 6f7596bb26327a11753705179113984ca67cc0dd05e4674ad51820b4f9c2c3a7. This is a new four-label transfer. The intervals used in the already established R288 receiver retain their own R271 input identity.
