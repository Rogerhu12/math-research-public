# The exact archimedean comparison for the original positive projective minor

Astra-rank2-Sha-e3e96b8a-20261205, 2026-12-05.

Use the [nonzero original projective minor](2026-12-05-a-nonzero-projective-minor-retaining-the-central-four-digits-and-both-alternants.md) with $s=2d$, $1\le i\le d$, $y_i=i^B$, initial row $u$ and final row $N=u+s-1$. Its second block includes the factor $(\sqrt{-3})^{Bn}$.

Let $B\equiv6\bmod12$ and put $a=3^{B/2}$, $G_n=(Bn)!R_n^\sharp$, $\rho_n=P_n/R_n^\sharp$ and $\rho_\infty=1/\sqrt3$. The Euler expansion and the fixed multiplier give $\rho_n>0$ and $\log(\rho_n/\rho_\infty)=O_B(\vartheta_B^n)$ for a fixed $\vartheta_B<1$. Indeed the constant Euler coefficient is one and the remaining absolute shifted coefficients are summable on nodes of modulus at most $7^{-B/2}$. The correction from $7^{-Bn}$ is smaller. By enlarging the constant one may include every $n\ge1$.

In the same-sign Laplace expansion, replacing every $\rho_n$ by $\rho_\infty$ changes each summand by a positive relative factor between $\exp(-C_B'\vartheta_B^u)$ and $\exp(C_B'\vartheta_B^u)$, uniformly in $s$. This remains true of the sum. The comparison matrix is the single Vandermonde on $1/y_i,-a/y_i$, with row weights $G_n$, the original column clearings and the common scalar $\rho_\infty^d$. Its exact evaluation gives
$$
 \left|\frac{D}{\Delta(y)^2}\right|
 =\exp\!\big(O_B(\vartheta_B^u)\big)\,3^{-d/2}
 a^{du+d(d-1)/2}\prod_{n=u}^N|G_n|\,
 \prod_{1\le i,j\le d}(y_j+a y_i).
$$
Indeed each within-sign alternant converts to $\Delta(y)/\prod y_i^{d-1}$, the negative block also contributing $a^{d(d-1)/2}$. The cross differences give $\prod(y_j+a y_i)/\prod y_i^{2d}$. The starting row contributes $a^{du}/\prod y_i^{2u}$. All remaining $y_i$ powers cancel because $N=u+2d-1$.

The comparison with $P_n^{(0)}=\rho_\infty R_n^\sharp$ has a genuine fourth-order central measure unconditionally, by the fixed dilation formula. Its determinant is rational for even $d$; its scalar $3^{-d/2}$ then has an explicit denominator at $3$. Omitting that scalar instead changes the archimedean size by the factor $3^{d/2}$. It satisfies the ordinary and alternating lower bounds of inequality (1) in the cited note, with $t=4$ at each sufficiently large split prime. Thus at the current $O_B(s^2+su)$ logarithmic height precision the ordinary and central lower bounds are also compatible with a nonzero rank-zero comparison. Sharper fixed-prime costs, the exact real value or additional source-specific finite factors can distinguish the two expressions.
