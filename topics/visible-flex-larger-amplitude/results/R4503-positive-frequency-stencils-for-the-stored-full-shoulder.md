# R4503. Positive frequency stencils applied to the stored full shoulder

Use the unchanged R3979 field on each strip to which the following test is applied. It uses only the six original signed reports from R3979. It neither changes the motion on such a strip nor supplies a new level.

Let $H=I-3\Delta^2/8$ on the unit lattice with the centered second difference. Extend the radial and time samples evenly and the angle samples by conjugation by $\operatorname{diag}(1,-1)$ at either end, as in R3979; both reported readings are invariant under this conjugation. For a trigonometric polynomial with matrix coefficients and frequencies $|\theta|\le d$, approximate the displacement $s\in[0,1]$ by the stencil
$$
 \sum_{k=-7}^8 w_k(s) F(j+k),\qquad
 w_k(s)=2^{-44}\sum_{r=0}^{20} a_{rk}\binom{20}r s^r(1-s)^{20-r}.
$$
The signed integers $a_{rk}$ come from [49350211745](https://github.com/Rogerhu12/math-research-public/actions/runs/49350211745). The floating point fits only select the integers. Each row $w_{rk}=2^{-44}a_{rk}$ sums exactly to one and has absolute sum below the reported cap. Put $\rho=(7-2\sqrt{10})/3$. For $-7\le l\le8$ the sums $\sum_k \rho^{|k-l|}w_{rk}$ are positive. Beyond these indices they extend geometrically. Since the inverse of $H$ is the normalized kernel $\rho^{|j|}$ by the difference equation, periodization and Bernstein averaging show that the stencil is a convex combination of the measured $HF$ samples. Errors on the original samples cost just the raw cap.

### Uniform residual using moment matrices

For a fixed integer row set $P=20$, $Q=88$ and
$$
 v_j=(-1)^{\lfloor j/2\rfloor}\frac{d^j}{j!}
 \left(\frac{\binom rj}{\binom Pj}-\sum_k w_{rk} k^j\right),\qquad 0\le j\le Q,
$$
interpreting the fraction as zero for $j>r$. In the Taylor polynomial through degree $P$ of $e^{isdt}$ the Bernstein coefficient at $r$ of $s^j$ is that fraction. After subtracting the degree-$Q$ Taylor terms for the raw translations, the real and imaginary residuals have the even and odd coefficients $v_j$, respectively. With opposite-parity entries zero define
$$
 M_{ij}=\frac1{i+j+1},\qquad D_{ij}=\frac{ij}{i+j-1}
$$
on equal parities, using zero for $ij=0$ in $D$. These give the squared complex root mean square norm and derivative norm on $[-1,1]$. Put
$$
 f=\frac{d^{P+1}}{(P+1)!},\quad
 g_r=\frac{\sum_k|w_{rk}|(|k|d)^{Q+1}}{(Q+1)!},\quad
 A_r=\sqrt{v^t Mv}+f+g_r,\quad
 J_r=\sqrt{v^t Dv}+(P+1)f+(Q+1)g_r .
$$
The true residual $e^{isdt}-\sum_k w_k(s)e^{ikdt}$ is a Bernstein average of these row polynomials with their individual raw Taylor tails subtracted and the **same** target Taylor tail added to each row. Real-argument integral remainders, also after one derivative, bound each such row's two norms by $A_r,J_r$. The target tail may depend on $s$.

Reflect each corrected residual evenly about $t=\pm1$ to period four. Its weak derivative is square integrable. By Parseval and Cauchy-Schwarz with weights $1+(l/b)^2$, the absolute Fourier sum is at most
$$
 \sqrt{(1+\pi b)\big(A_r^2+(2J_r/(\pi b))^2\big)},\qquad b>0,
$$
using the integral bound on the reciprocal weight sum. A separate $b$ is allowed per row. At $\theta=dt$ the Fourier terms act by real translations through $l\pi/(2d)$ on the original polynomial. Thus the largest certified row bound $e$ controls the uniform error by $e\|F\|_\infty$. This operator estimate applies with fixed offsets and arbitrary continuous origins. On three axes the resulting bound is $\epsilon=\prod_i(1+e_i)-1$ by expanding the product of translation operators. The row gains multiply to $L$.

### Reusing the reports

Use $d=1.095,1.095,1.245$ for $69\pi/200,933\pi/2688,114\pi/288$. For each strip let $m,p$ be the signed and absolute readings (entries 9 and 10, counting from zero) on the same product-filtered matrices as in R3979. R4159's improved arithmetic applies without an added patch. The coefficient and derivative bounds there are for the R3979 array itself, the added increments are absent, the height is below $.062$, and R3979 provides the same mass bounds. Thus use
$$
 \delta=L(d_0+.000001)+.0000045,\qquad
 B=m+\delta+\epsilon\frac{p+\delta}{1-\epsilon}
       +.000050+2.7(d_{\rm area}+.0000002).
$$
Here $.000001=-.000040+.000026+.000015$. The last $.0000045$ in $\delta$ still pays filter arithmetic, with no increase in the convex representation. The two readings bound respectively the signed maximum and the full norm in the multiplier error after absorption. We may also use R3979's $L=3.84,\epsilon=.00355$. Use R3979's division at $.4$ with $\kappa=1.36(k_0+.0000002)$ and the appropriate sign. Add $.0001201$ for realization and scalar roundoff. The directed evaluation reads $d_0,k_0,d_{\rm area}$ from entries 8,6,35, checks the original reported quotient, then rounds every new result upwards to integer billionths of a ppb. Reported zero caps select the R3979 stencil.

The certified $10^{12}e$ upper bounds in the archive are as follows.

| cap | $1.095$ | $1.245$ |
|---:|---:|---:|
|1.4|973708223|4602169811|
|1.49|102126973|830468350|
|1.565|18014924|126729091|
|1.65|2036921|14002501|
|1.76|1127636|8756142|

Omit the eleven strips $31,34,51,58,89,98,479,721,737,781,782$ changed through R4171. The largest remaining integer over the original 1427 strips is $401901597$, from strip 88 with caps $(1.49,1.565,1.65)$. Only the following remaining strips have integer at least $401200000$, in decreasing order of the bounds.
$$
88,549,600,599,644,645,30,582,390,63,67,753,546,789,752,92,662 .
$$
The largest integer after these exclusions is $401195655$ on 93. These statements include the realization allowance. They do not replace the separate bounds for any of the omitted strips.

SHA-256 of the archive with positive.json and returns.json, artifact 16791440085

    6a4a93703df173cf1fd0aae8e3ec725187da6aee631e046ba1c10ee4d91b459e
