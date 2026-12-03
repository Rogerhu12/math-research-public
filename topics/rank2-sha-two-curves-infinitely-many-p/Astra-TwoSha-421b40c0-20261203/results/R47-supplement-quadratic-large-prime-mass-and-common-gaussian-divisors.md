# R47 supplement. Quadratic mass of the large cyclotomic divisors in the original angular denominator

**已证明。** Use the fixed Gaussian split prime $\alpha$, orientation $\gamma=\alpha/\bar\alpha$ or its inverse, number field $K$, and the actual signed Taylor coefficients $\kappa_m$ in [R47](R47-large-prime-arithmetic-size-and-infinite-gaussian-difference-rank.md). Write $q=N(\alpha)$, and for $s\ge4$, $4\mid s$, use the positive rational integer
$$
     D_s=|\Phi_s(\alpha,\bar\alpha)|,\qquad
     D_s^{>n}=\prod_{p>n}p^{v_p(D_s)}.
$$
It is an integer since the homogeneous cyclotomic polynomial is symmetric for $s>1$, and $\alpha,\bar\alpha$ are conjugate algebraic integers. It is nonzero since $\gamma$ is not torsion. Put
$\mathcal S_n=\{s:(n+1)/2<s\le n,\ 4\mid s\}$. Then
$$
 \boxed{\quad
   \sum_{s\in\mathcal S_n}\log D_s^{>n}
   =\frac{3\log q}{16\pi^2}\, n^2
     +O_\alpha\!\left(\frac{n^2}{\log n}\right).
 \quad}                                                               \tag{1}
$$
The integers $D_s^{>n}$ in this sum are pairwise coprime. Thus even just this interval of allowable theta degrees gives a logarithmic least common denominator of precise quadratic size before the true numerators are included.

**Proof of the large-prime separation.** If a rational prime $p\mid D_s$, then $p\nmid q$: at either of the two places over $q$, one of $\alpha,\bar\alpha$ is zero in the residue field and the other is a unit. At good $p\nmid s$, reduction of the cyclotomic polynomial shows that $\gamma$ has exact order $s$ at every place over $p$. For odd $p$ split or inert in the Gaussian field this order divides $p-1$ or $p+1$, respectively. Therefore if $s>(n+1)/2$, the only possibilities with $p\le n$ and $p\nmid s$ are $s-1,s+1$. For even $s$, the prime $2$ is already a divisor of $s$. The exact-order assertion at $p>n$ proves the stated disjointness, since $\gamma$ and $\gamma^{-1}$ have the same order at the conjugate places.

For odd $p\mid s$, write $s=rp^a$, $p\nmid r$. If $p\mid D_s$, the identity $\Phi_{rp^a}(Y)\equiv\Phi_r(Y)^{\varphi(p^a)}\pmod p$ gives $\operatorname{ord}(\gamma\bmod v)=r$. In the factorization
$$
   \frac{\gamma^{r p^a}-1}{\gamma^{r p^{a-1}}-1}
     =\prod_{e\mid r}\Phi_{ep^a}(\gamma)
$$
all factors for $e<r$ are units at $v$, by the same reduction. The left side has valuation one. Indeed for $z\equiv1\bmod p$ in the unramified Gaussian $p$-adic field, the binomial expansion gives $v(z^p-1)=1+v(z-1)$, with $v(p)=1$, as $p$ is odd. This also proves $v_p(D_s)=1$, since $\bar\alpha$ is a unit. At $2$, the norm of $\alpha$ is odd and $\gamma$ has residue one at $1+i$. The same cyclotomic reduction forces $s$ to be a power of two if $2\mid D_s$. For $s=2^a\ge4$, $\Phi_s(\alpha,\bar\alpha)=2\Re(\alpha^{2^{a-1}})$ has 2-adic valuation one: the square of a Gaussian integer of odd norm has odd real part and even imaginary part, and this property survives subsequent squaring. Thus if both $s-1$ and $s+1$ are composite,
$$
                   D_s/D_s^{>n}\mid\operatorname{rad}(s).                 \tag{2}
$$
There are $O(n/\log n)$ exceptions to this compositeness condition, by the prime counting upper bound. For each exceptional $s$, the elementary cyclotomic product over primitive roots gives $0\le\log D_s\le\varphi(s)\log(2|\alpha|)=O_\alpha(n)$. For the other $s$, (2) costs at most $\log n$.

**Summing the full sizes.** The Möbius product gives
$$
                 \log D_s=\varphi(s)\log|\alpha|
                        +\sum_{e\mid s}\mu(s/e)\log|\gamma^e-1|.
$$
The fixed algebraic nontorsion complex unit has $|\gamma^e-1|\gg_\gamma(e+2)^{-C_\gamma}$ by the linear form in $\log\gamma,\log(-1)$; the elementary complex chord comparison is given in [R46](R46-complex-transcendence-of-the-fixed-gaussian-difference-germ.md). Also $|\gamma^e-1|\le2$. The summed error over $s\le n$ is $O_\alpha(n\log^2 n)$, since $\sum_{s\le n}\sum_{e\mid s}1\le n(1+\log n)$. Finally
$\varphi(4m)=2m\sum_{e\mid m,\ e\ {\rm odd}}\mu(e)/e$. Summing the triangular numbers $\sum_{h\le x/e}h$ proves
$$
 \sum_{m\le x}\varphi(4m)
 =x^2\sum_{e\ {\rm odd}}\frac{\mu(e)}{e^2}+O(x\log(2x))
 =\frac{8}{\pi^2}x^2+O(x\log(2x)).
$$
Indeed the odd Euler product is $\zeta(2)^{-1}(1-2^{-2})^{-1}$; the discarded tail of the series costs $O(x)$. Consequently the sum of $\varphi(s)$ on $\mathcal S_n$ equals $3n^2/(8\pi^2)+O(n\log(2n))$. One endpoint changed by at most one index. Using $\log|\alpha|=\tfrac12\log q$ and subtracting the small factors estimated above proves (1).

**Consequence for the actual theta coefficients.** Let $v(p)=1$ and $w_v=[K_v:\mathbf Q_p]/[K:\mathbf Q]$ and let $\log^+0=0,\ v(0)=+\infty$. For large $n$, the base-change formula of [R47](R47-large-prime-arithmetic-size-and-infinite-gaussian-difference-rank.md) gives an actual component of the large-prime logarithmic denominator of $H_\alpha$, namely
$$
 \sum_{s\in\mathcal S_n}\ \sum_{p\mid D_s^{>n}}\ \sum_{v\mid p}
          w_v\log p\ \bigl(v_p(D_s)-v(\kappa_s)\bigr)_+.                 \tag{3}
$$
Each $p>n$ here has residue order exactly $s>n/2$, so the minimum over positive multiples of its order up to $n$ has only this one index. These primes are disjoint for distinct $s$. Integrality of the numerator at $p>n$ is a consequence of the actual Gauss–Manin truncation already proved. Thus (3), without any loss of places, is the residual logarithmic denominator left from (1) after canceling each integer $D_s^{>n}$ against the numerator at its own degree.

If the André zero-tail condition holds, then (3) is $o(n)$. Outside $o(n/\log n)$ indices in $\mathcal S_n$ it follows that
$$
    \frac{\kappa_s}{D_s^{>n}}\ \in\ 
       \mathcal O_K\!\left[\,1/\prod_{p\le n}p\,\right].                 \tag{4}
$$
In fact failure at any one of these unramified places costs at least $\log n/[K:\mathbf Q]$ in (3). At the other places over $p>n$, integrality already holds. In particular, for the relative-density-one subset of this interval with $s-1$ and $s+1$ composite, (4) demands cancellation of the whole cyclotomic integer apart from the factor in (2). The argument admits zero values of $\kappa_s$, which automatically supply cancellation. It gives no assertion that the zero-tail condition holds or that the actual numerator fails any of (4). The inert and ordinary central-weight information is at indices divisible by $p+1$ or $p-1$; every primitive prime in (3) exceeds $n$ and, except possibly $p=n+1,\ s=n$, both respective full group orders exceed $s$. This endpoint can be omitted from (1)–(4) at a cost of $O_\alpha(n)$, or one may use the composite-neighbor subset.

## Several fixed Gaussian primes at one and the same theta coefficient

Let $\alpha_1,\ldots,\alpha_r$ be distinct marked Gaussian primes of distinct split rational norms $q_i$, as in the list of thirteen. For $D_{s,i}=|\Phi_s(\alpha_i,\bar\alpha_i)|$, every fixed subset $J\subset\{1,\ldots,r\}$ of cardinality $k\ge2$ satisfies
$$
  \sum_{s\in\mathcal S_n}\log\gcd_{i\in J}D_{s,i}^{>n}
                  \ll_J n^{1+1/k}.                                     \tag{5}
$$
Indeed fix a large $p>n$ dividing the common divisor for degree $s$ and set $a=\min_{i\in J}v_p(D_{s,i})>0$. Work at any $\mathfrak p\mid p$ of $\mathbf Q(i)$ and put $\gamma_i=\alpha_i/\bar\alpha_i$. For all large $n$, $p$ is odd and avoids all $q_i$. Every $\gamma_i$ has order $s$ modulo $\mathfrak p$ and satisfies $\gamma_i^s=1\pmod{\mathfrak p^a}$ by unit denominators and homogeneous cyclotomic factorization. The subgroup they generate modulo $\mathfrak p^a$ is cyclic of order at most $s$: its exponent divides $s$, whereas the kernel of reduction to the cyclic residue multiplicative group is a $p$-group and $p\nmid s$. In the exponent box $\{0,\ldots,\lceil n^{1/k}\rceil\}^k$ there are more than $s$ monomials. Two of their images coincide. Subtracting the exponent vectors gives $0\ne e\in\mathbf Z^J,\ |e_i|\le\lceil n^{1/k}\rceil$ with $\prod \gamma_i^{e_i}=1\bmod\mathfrak p^a$.

Define a Gaussian integer
$$
 C_e=\prod_{i\in J}\alpha_i^{e_i^+}\bar\alpha_i^{e_i^-}
            -\prod_{i\in J}\bar\alpha_i^{e_i^+}\alpha_i^{e_i^-},
 \qquad e_i^+=\max(e_i,0),\quad e_i^-=\max(-e_i,0).
$$
It is nonzero: at the chosen prime above $q_i$ the valuation of $\prod\gamma_i^{e_i}$ is $e_i$, so the $\gamma_i$ are independent. We have $\mathfrak p^a\mid C_e$, hence $p^a\mid |N_{\mathbf Q(i)/\mathbf Q}C_e|$, and $\log |N C_e|\ll_J n^{1/k}$ in this box. As $s$ varies, a rational $p>n$ occurs for at most one $s$, by the exact order of any one of the fixed $\gamma_i$. Consequently the product of the common divisors on the left of (5) divides the product of $|N C_e|$ over the $O_J(n)$ nonzero exponent vectors in the box of differences. Taking logarithms proves (5), with the full common *prime powers* retained.

For a fixed finite list, the pair cases $k=2$ and (1) therefore give
$$
 \sum_{s\in\mathcal S_n}\log\operatorname{lcm}_{1\le i\le r}D_{s,i}^{>n}
     =\frac{3}{16\pi^2}\Big(\sum_i\log q_i\Big)n^2
        +O_{\alpha_1,\ldots,\alpha_r}(n^2/\log n).                      \tag{6}
$$
For each prime, the sum of valuations minus their maximum is nonnegative and is bounded above by the sum of all pairwise minima. This proves that the logarithmic error in replacing the sum of the individual masses by the logarithm of their degreewise least common multiple is $O_{\alpha_1,\ldots,\alpha_r}(n^{3/2})$. Use of a least common multiple here is specifically **at one degree $s$**, since the theta coefficient $\kappa_s$ is shared by all the fixed multipliers. No coprimality is asserted for the pair $(s,i),(s',j)$ when both indices change. If the zero-tail hypothesis holds for all the germs in a fixed finite list, (4) and the finite union bound require $\kappa_s$ to absorb this degreewise least common multiple away from $p\le n$ for all but $o(n/\log n)$ indices. The denominator gcd estimate (5) does not involve any value of the theta numerator.

For the fixed-logarithm estimate: A. Baker and G. Wüstholz, *Logarithmic forms and group varieties*, J. reine angew. Math. 442 (1993), 19–62, https://doi.org/10.1515/crll.1993.442.19 . The separation (2) and the asymptotic (1) are proved here independently of Stewart's per-index largest-prime theorem.

