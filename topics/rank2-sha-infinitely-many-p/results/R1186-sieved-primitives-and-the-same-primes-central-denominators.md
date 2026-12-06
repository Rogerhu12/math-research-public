# R1186 — Large primitive denominators that can only occur at the same prime's original central weight

Let $S$ be the actual degree-$34$ section on $E_{17}$ from R295, $U=7S$, $h_m(F)=F^{(m)}(0)$ and $E=z\partial_z$. Then $h_m(U)\in\mathbf Z$ and vanishes unless $6\mid m$. Indeed the integral Weierstrass model has Hurwitz-integral sigma by the published Onishi theorem used in R1149, and R1149's integral theta/Toda jets, or the group parameter derivative computation there, give integral raw physical coefficients after clearing $7$. A direct Hurwitz verification is given below.

For an integer $K\ge3$, let $P_K=\prod_{\ell<K,\ \ell\ \mathrm{prime}}\ell$. For $\varepsilon=+1,-1$ use the following two actual Euler primitives with fixed Fourier coefficient filters:
$$
 h_m(G_{K,\varepsilon})=
 \begin{cases}
 h_m(U)/(m+\varepsilon)^2,& 6\mid m,\ m>0,\ (m+\varepsilon,P_K)=1,\\
 0,&\text{otherwise}.
 \end{cases}                                                   \tag{1}
$$
Thus $(E+\varepsilon)^2 G_{K,\varepsilon}$ is the original $U$ with its indicated periodic coefficient filter. The operator is well defined also for $\varepsilon=-1$, since the index $1$ vanishes. The filter is a finite linear combination of $U(\zeta^jz)$, $\zeta^{P_K}=1$, by the ordinary finite Fourier transform of the indicator on $\mathbf Z/P_K$. It can also be viewed in the one starting physical frame by acting on its rational coefficients. Its modulus is fixed before $N$ varies and can grow with $K$.

Let $L_K(N)$ be the least common multiple of the reduced denominators of all coefficients $h_m(G_{K,\varepsilon})$, $m\le N$, in both signs, with denominator one for zero. At $p>17$ put $\chi_p=(\frac{-3}{p})$ and $d_p=p-\chi_p$. Define the Chebyshev sum of the identifiable first-layer witnesses by
$$
  T_K(N)=\sum_{\substack{p>\max(K,17),\ d_p\le N\\
                           v_p(h_{d_p}(S))=1}}\log p .
$$
Then
$$
  0\le \log L_K(N)-T_K(N)
       \le 2\sum_{p\le(N+1)/K}\left\lfloor\log_p(N+1)\right\rfloor\log p
               +O_K(\log N)
       \le (2/K+o_K(1))N.                                    \tag{2}
$$
More sharply, for all sufficiently large $N$ and every prime $p>(N+1)/K$ the exact exponent in $L_K(N)$ is one precisely if $d_p\le N$ and the displayed original valuation is one. It is zero otherwise. A prime in this upper range can therefore appear only at its own actual central weight and certifies finiteness for its own usual $\Sha(E_{17}/\mathbf Q)[p^\infty]$. The same direct assertion holds for the reduced denominator at a single $m$, with $p>(m+1)/K$, once $m$ is sufficiently large.

## Integer clearings and the two local first layers

For the raw integrality used above one may write each term of $U$ as an integer multiple of $\sigma^{34-2j}(\sigma^2x)^j$, $2\le j\le14$. With $\sigma(0)=0$, $\sigma'(0)=1$, the exact identity $\sigma^2x=(\sigma')^2-\sigma\sigma''$ follows from $D^2\log\sigma=-x$. Both differentiation and multiplication preserve the integral Hurwitz series, proving the claim from sigma integrality alone. This also fixes the single constant clearing across all $m$.

At a split prime $p>17$ one has $d_p=p-1$. R295 gives an integral Amice measure with unit period $\Omega_p$. Its principal unit mass is zero. At $m=p-1$, its unit moment is the value of the original integral Mellin series $G_p(T)$ at $T=(1+p)^{p-1}-1$ of valuation one. The nonunit contribution to the moment has valuation at least $p-1$. Thus $v_p(h_{p-1}(S))\ge1$. If it is one, $G'_p(0)$ is a unit and R295 proves finiteness of the usual primary group. If that group is infinite, the actual principal Mellin series has at least a double zero, hence $v_p(h_{p-1}(S))\ge2$.

At an inert prime $p>17$, $d_p=p+1$. R301 gives $s_{p+1}=[z^{p+1}]S\in\mathbf Z_p$, so $v_p(h_{p+1}(S))\ge1$, with equality precisely when $s_{p+1}$ is a unit. R301 (24) and the same-period Selmer comparison R303 give finiteness in this case. If the primary group is infinite then the original first derivative $J'_p(0)$ vanishes, so $s_{p+1}$ is divisible by $p$ and $v_p(h_{p+1}(S))\ge2$. These tests use the first sufficient local digit; neither finiteness implication is asserted to be necessary.

## Exact support and cumulative estimates

Every prime in $T_K(N)$ occurs to at least the first power in the lcm: choose $m=d_p$ and $\varepsilon=\chi_p$. The prime $m+\varepsilon=p$ is coprime to $P_K$. The underlying integer $h_{d_p}(U)$ has exact valuation one. This also proves the left inequality in (2) even when $p\le (N+1)/K$.

Conversely suppose $p>(N+1)/K$ divides a denominator at $m\le N$. Then $p\mid m+\varepsilon$ and $m+\varepsilon=kp$, where $1\le k<K$. If $k>1$ it has a prime divisor $\ell<K$, so the coefficient is zero by (1). Thus $k=1$. For all sufficiently large $N$ one has $p>\max(K,17)$. A positive sixth weight with $m+1=p$ forces $p\equiv1\bmod6$ and $m=p-1$; one with $m-1=p$ forces $p\equiv5\bmod6$ and $m=p+1$. The preceding local calculation yields exactly the indicated exponent in either sign. In particular one cannot encounter a power $p^j$, $j>1$, in the denominator at a large noncentral weight.

At a prime below the threshold, raw integrality bounds its total lcm exponent by $2\lfloor\log_p(N+1)\rfloor$, a maximum over all weights and not a sum. Possible bounded primes at initial $N$ contribute at most $O_K(\log N)$ if one wishes to use a single displayed bound. The prime-first-power sum is $\vartheta((N+1)/K)$ and the total contribution of all exponent levels $j\ge2$ is $O(\sqrt N\log N)$, by summing $\vartheta((N+1)^{1/j})$ or by the elementary prime count bound. The prime number theorem proves the second inequality of (2).

Write $\overline\delta_1=\limsup_{N\to\infty}T_K(N)/N$ and similarly with liminf. These numbers are independent of fixed $K$. The squeeze in (2) shows
$$
 \lim_{K\to\infty}\limsup_{N\to\infty}\frac{\log L_K(N)}N
       =\overline\delta_1,\qquad
 \lim_{K\to\infty}\liminf_{N\to\infty}\frac{\log L_K(N)}N
       =\underline\delta_1.                                   \tag{3}
$$
Moreover, an actual large divisor $p>(m+1)/K$ for unbounded $m$ already proves the infinitude asked for, even at zero density. A growth bound $\limsup_N\log L_K(N)/N>2/K$ for one $K$ would suffice by (2). The finite-exception whole-infinite hypothesis implies $\limsup_N\log L_K(N)/N\le2/K$ for every fixed $K$.

## Gevrey order and the obstacle to a linear differential criterion

These filters do not introduce products of jets. By Cauchy's estimate from $|S(z)|\le C e^{\gamma|z|^2}$, $|h_m(U)|\le C'(2\gamma)^{m/2}\sqrt{m!}(m+1)^{1/4}$. The same upper bound holds for the filtered derivatives in (1), with the extra explicitly displayed $(m+\varepsilon)^{-2}$. It is uniform in $K$. Every $K$ has an allowed arithmetic progression of sixth weights (for example multiples of $6P_K$). R1171's positive coefficient-energy mean on that progression shows a subsequence with $|h_m(U)|\gg (2\gamma)^{m/2}\sqrt{m!}$. Thus the projected source and its Euler primitives still have the actual original order two and type $\gamma$ as entire functions, with raw factorial exponent $1/2$. The angular conductor and the number of rotated sections can depend on $K$.

In fact these Euler primitives cannot be placed as components of a finite linear differential system over $\mathbf C(z)$. If $G_{K,\varepsilon}$ were D-finite then $U_K=(E+\varepsilon)^2 G_{K,\varepsilon}$ would be D-finite. Its ordinary Taylor sequence would be P-recursive, as would its termwise product with its complex conjugate and $m!/(2\gamma)^m$. The latter sequence is exactly $7^2 B_m(S)\mathbf1_{(m+\varepsilon,P_K)=1}$, where $B_m(S)=|h_m(S)|^2/((2\gamma)^m m!)$. P-recursive sequences are closed under Hadamard products: their finite-dimensional shift spans over $\mathbf C(m)$ tensor to give such a span for the product. Their ordinary generating functions are D-finite, and any germ with positive convergence radius satisfying a linear differential equation with polynomial coefficients has analytic continuation locally along paths away from the finitely many zeros of the leading coefficient.

Here that ordinary generating function has radius one and its whole unit circle is a natural boundary. Indeed the supported positive sequence has positive Cesàro mean, giving radius at most one, while the coefficient bound above gives radius at least one. Fix one good ordinary CM rotation $\lambda=\pi/\bar\pi$ of R1171, for instance its genuine $p=13$ with $\pi=-\Gamma$. Its powers are all distinct and dense on the unit circle, by the unequal valuations of its numerator and denominator at the split ideals. On every allowed progresssion of sixth weights, R1171 gives nonzero Fourier coefficient of the energy at $\lambda^j$ for every $j\ge1$, namely its positive mass times the same nonzero power of $1/\pi$ or its conjugate. Combining the finitely many allowed congruences does not cancel it. More explicitly, expand the filter on the modulus $\operatorname{lcm}(6,P_K)$. A root-of-unity multiple of $\lambda^j$ is commensurable with the original Eisenstein lattice only when that root lies in $\mu_6$, since the commensurator consists of complex scalars in $K^\times$. On a retained sixth-weight class each of these six phases is one. The surviving Fourier mass is therefore the same nonzero coefficient times a positive rational density. Abel summation therefore gives a nonzero limit for $(1-r)\sum_m B_m(S)\mathbf1_{(m+\varepsilon,P_K)=1}(r\lambda^j)^m$ as $r\uparrow1$. Each point $\lambda^j$ is a singular point, proving the natural boundary and the asserted failure of D-finiteness.

Equation (2) has accounted for every possible large denominator by an actual prime at its own original weight. The remaining growth lower bound is arithmetic. The linear global-nilpotence and Galochkin criteria for D-finite functions cannot be applied to these primitives.


The complete criterion at every fixed central depth, including its actual inert factorial clearing at composite labels, is proved in the [all-depth supplement](R1186-supplement-all-central-depths.md). It does not infer a positive denominator growth rate from order or type.
