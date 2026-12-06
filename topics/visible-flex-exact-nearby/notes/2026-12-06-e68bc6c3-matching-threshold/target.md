# An enclosure of the entire frozen threshold target using small certified inputs

Use the material mean convention of [R481](../../results/R481-a-positive-scalar-threshold-identity-for-the-complete-frozen-seam.md). Its boundary formula defines $V_*(x)$ even a little beyond $M$. The [integer source](target.mjs) consumes the original 384 dyadic mixed input and the original seventeen [outward donor intervals](../2026-12-05-a95a6ced-negative-rim-circular-moments.md), including the mean. The [receipt](target.json) has one closed interval per threshold $k/2000$, $0\le k\le431$. Its scale is $10^{12}$. Between consecutive thresholds interpolate the two upper bounds linearly. For a lower bound interpolate the lower bounds and subtract $.000000030$. This includes every point of the true interval $0\le x\le M<.215333462055$.

Write $A_j$ for the true donor moments, $m_j$ and $e_j$ for the midpoint and outward radius of their input enclosures, $w_0=1$ and $w_j=2$ for $j>0$. Set $C_{16}=\sum_{j=0}^{16}w_jm_j\cos(2j\theta)$. The genuine denominator bound $-v>1.24047084$ gives $0<C_*<.807$. Thus $\|C_*\|_2^2\le.807 A_0$, and orthogonality gives
$$
 \|C_*-C_{16}\|_2^2\le .807(m_0+e_0)-
 \sum_{j=0}^{16}w_j\big[(|m_j|-e_j)^2-e_j^2\big]<.247^2 .
$$
The exact coefficient sums also give $\|C_{16}\|_\infty<.863$, $\|C_{16}'\|_\infty<.880$, $\|C_{16}''\|_\infty<12.545$. No high-mode curvature shape assumption is used.

Use the exact trial $Q_c$ normalized to zero at the first axis by integrating the 384 sine coefficients with $a_c=1.149811934814815$. Its distance to the true $Q$ in supremum norm is $<.00000001824$ by R407's complete oscillation budget $.00000001823609$ and the R422 radius bracket. The difference from using $a_*$ in the trial is bounded by $2|a_c^2-a_*^2|\sum|b_j|/(2j)$; the source checks the scaled coefficient sum below $.2$. In particular $Q_c\ge0$ by R481's strict sign on the trial derivative. The full R407 slope bounds and the 384 first- and second-derivative errors give $|Q_c'|<.237$, $|Q_c''|<1.15$. For any of the grid thresholds write $f=(x-Q_c)_+^2$ and $t=(x-Q_c)_+^3$. Then
$$
 0\le f<.216^2,\quad |f'|\le2(.216)(.237),\quad
 \|f''\|_\infty<.620,\quad\|t''\|_\infty<.240,\quad
 \|(C_{16}f)''\|_\infty<1.330.
$$
First derivatives are continuous at crossing and the stated second derivatives are weak bounds.

On the material quadrant take $N=8192$ equal closed cells of width $h=\pi/(2N)$. The trapezoidal nodes at both ends have half weight. At scale $D=10^{24}$ the R481 integer Taylor/rotation enclosure gives the cosine table to $20N/D$ in absolute value. Each of the scaled primitive coefficients is truncated with error at most $1/D$. Their total absolute sum is $<.2$; rounding the final primitive sum costs $1/D$. Consequently at every node its stored value differs from the exact $Q_c$ by $<(2\cdot384+1+.2\cdot20N)/D<10^{-18}$. Stored primitive nodes are checked in strictly increasing order. At threshold $x$ let $f_i=(x-\widehat Q_i)_+^2$ and let $p_j$ be its computed discrete material cosine moments. A prefix sum of powers of the stored $\widehat Q_i$ times cosines computes all $p_j$ and the discrete second moment of $f_i$ by exact integer binomial expansions. Relative to the exact cosine table the error in each $p_j$ is at most $.216^2(20N)/D+1/D<10^{-20}$. Put $p=\sum w_jp_j\cos(2j\theta)$. Discrete trapezoidal orthogonality on the quadrant is exact for the cosines through frequency 32. Hence
$$
 \|f_i-p(\theta_i)\|_{2,N}^2\le
 \langle f_i^2\rangle_N-\sum w_jp_j^2+10^{-18}.
$$
Indeed the correction is bounded by $2\sum w_j|p_j|10^{-20}<10^{-18}$. Linear interpolation of the residual nodal values has continuous normalized $L^2$ norm no greater than their discrete norm by convexity of the square on each cell. The remaining interpolation cost for the exact test is at most $h^2(.620+\sum w_j(2j)^2|p_j|)/8$, plus $10^{-18}$ for the primitive-node rounding. The source uses an outward integer square root and obtains $\|f-p\|_2<.000007702781$ at every grid threshold.

The center for the curvature integral is $\sum w_j m_jp_j$. Its certificate pays four errors: $\sum w_j e_j|p_j|$ for the known coefficients, $.247\|f-p\|_2$ for the full residual, the composite trapezoid cost $1.330h^2/12$ for $C_{16}f$, and the cost $.807(.432)(.00000001824)$ for replacing the complete $Q$. This follows by expanding $\langle C_* f\rangle$ using $(C_*-C_{16})(f-p)$, $(C_*-C_{16})p$ and $C_{16}f$. In the last term the discrete trapezoidal value differs from the displayed center by less than $10^{-14}$ using the coefficient and node errors. For the cubic drift mean charge $.240h^2/12+.141(.00000001824)+10^{-14}$. The fixed values of the two geometric prefactors $a_c/2$ and $(.567094228142415/a_c)/6$ cost a further $10^{-14}$ on the whole range by the R422 root brackets and the positive-part bounds. All other integer center truncations in the source cost fewer than twenty units of $10^{-24}$ and are covered by those margins. The maximum knot radius is below $.000001115411$.

Finally $0\le V_*''(x)\le1.15 A_0+.5(.216)<.96$ in the weak sense throughout the grid range. This gives the claimed one-sided linear interpolation rule with cost $.96/(8\cdot2000^2)=.000000030$. Thus the actual target is enclosed at every scalar threshold including both true material axes. No regeneration of the negative PDE or access to its former large angular fields is required.
