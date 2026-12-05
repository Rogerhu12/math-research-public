# R2 — Sharp reciprocal-weighted moment threshold for the actual cycle orders

**Proved intermediate result.** Refines the ordinary fractional-moment upper bound in [93e06dda R6](../../Astra-ShaPair-93e06dda-20261205/results/R6-fractional-moments-and-vanishing-primary-counting-exponent.md) by a critical-series equivalence, not by another sufficient sparsity exponent. No divergent series for the original curves is proved here.

Let $\mathcal Q$ be the good inert auxiliary primes $q\equiv3\bmod4$, $n_q=(q-1)/2$, and $h_q=\operatorname{ord} C_q$ for the **original** absolute cycle. Put
$$L(X)=\sum_{q\in\mathcal Q,\ q\le X}q^{-1},\qquad
\mathbb E_X^{\log} f=L(X)^{-1}\sum_{q\in\mathcal Q,\ q\le X}\frac{f(q)}q.$$
In particular $L(X)\sim \tfrac12\log\log X$. Fix the finite exception set $E_0$ of R5. Let $Z$ be the eligible odd primes where at least one original usual primary group is zero. For every $0<\alpha<1$ the following sharp dichotomy holds:
$$
\begin{array}{ll}
\sum_{p\in Z}p^{\alpha-1}<\infty &\Longrightarrow \sup_{X\text{ large}}\mathbb E_X^{\log} h_q^\alpha<\infty,\\
\sum_{p\in Z}p^{\alpha-1}=\infty &\Longrightarrow \mathbb E_X^{\log} h_q^\alpha\longrightarrow+\infty.
\end{array}
$$
Thus the reciprocal-weighted fractional moment is unbounded **if and only if** this exact series diverges. Unlike R6's natural-mean sufficient estimate, the upper bound here requires no power-saving counting exponent, and the lower bound uses the true original unit events, not independent random substitutes.

There is also a finer two-sided product estimate retaining the actual finite nonzero primary lengths. Set
$$A_p=\min_{d=137,219} v_p|\Sha(E_d/\mathbf Q)[p^\infty]|$$
for eligible $p$, with $+\infty$ for infinite groups. Define
$$
b_p=\frac{p^{-A_p}(p^\alpha-1)}{(p-1)(1-p^{\alpha-1})}
$$
with $p^{-\infty}=0$. Remove the fixed exceptions from $h_q$ to form $h'_q$. If $\prod_p(1+b_p)$ is finite, then
$$
\prod_{p\notin E_0}(1+r_p b_p)
\le \liminf_X\mathbb E_X^{\log}(h'_q)^\alpha
\le \limsup_X\mathbb E_X^{\log}(h'_q)^\alpha
\le \prod_{p\notin E_0}(1+b_p),                 \tag{1}
$$
where $r_p$ can be taken as the probability of the sufficient form event of this session's R1 on one fixed minimizing color, and $r_p=0$ when $A_p=\infty$. In particular $r_p\ge1-2/(p-1)$ whenever $A_p<\infty$. The ratio of the lower and upper products is bounded below by a strictly positive constant depending only on $\alpha$ and the fixed eligible-prime exclusions, not the unknown $A_p$. These are bounds, not an assertion that the full local distribution or its mean is exactly that of the sufficient event.

## 1. A uniform reciprocal progression estimate

For any odd $m\ge1$, $m\mid n_q$ is exactly the reduced residue class $q\equiv1+2m\bmod4m$ among inert $q$. The fixed-modulus prime number theorem followed by partial summation gives
$$\lim_{X\to\infty}\mathbb E_X^{\log}\mathbf1_{m\mid n_q}=\frac1{\phi(m)}.$$
The useful stronger feature is the uniform upper bound, valid even for $m$ near $X$:
$$\sum_{\substack{q\in\mathcal Q,\ q\le X\\m\mid n_q}}\frac1q
\ll\frac{1+\log\log X}{\phi(m)}.                        \tag{2}$$
Indeed up to $8m$ there are at most two terms of the indicated progression, each at least $2m+1$, costing $O(1/m)$. Beyond $8m$ apply Brun–Titchmarsh with modulus $4m$, giving counting function $\ll t/(\phi(m)\log(t/(4m)))$. Partial summation from $8m$ to $X$ costs the endpoint term and the integral of $1/(t\log(t/(4m)))$; the latter is at most $O(1+\log\log X)$. When $X<8m$ just use the first bound. Excluding finitely many bad auxiliaries only improves the upper bound. Dividing (2) by $L(X)$ gives a uniform majorant $C/\phi(m)$ for sufficiently large $X$.

Consequently for a nonnegative function $g$ on odd integers,
$$\mathbb E_X^{\log}\sum_{m\mid n_q}g(m)\ \longrightarrow\
\sum_{m\ {\rm odd}}\frac{g(m)}{\phi(m)}                   \tag{3}$$
as an extended real limit. If the series is finite, use dominated convergence with (2); if infinite, finite partial sums give arbitrarily large lower limits. No uniform prime number theorem for growing moduli is assumed.

## 2. True upper bound and the critical series

The original ground usual Fitting bound of R6 gives $v_p h_q\le (v_p n_q-A_p)_+$ at eligible primes, including $A_p=\infty$. For $p\in E_0$ use the elementary $v_p h_q\le v_p n_q$. Define a multiplicative function $F$ on odd integers by $F(p^j)=p^{\alpha(j-u_p)_+}$ with $u_p=A_p$ for eligible $p$, $u_p=0$ at odd exceptions, and $F(p^j)=1$ when $u_p=\infty$. Then $h_q^\alpha\le F(n_q)$. The divisor convolution $g=F*\mu$ is nonnegative and
$$
g(p^j)=0\ (j\le u_p),\qquad
g(p^j)=(p^\alpha-1)p^{\alpha(j-u_p-1)}\ (j>u_p).
$$
All positive powers have zero coefficient if $u_p=\infty$. Thus the Euler product in (3) has local factor
$$
1+\sum_{j>u_p}\frac{g(p^j)}{\phi(p^j)}
=1+\frac{p^{-u_p}(p^\alpha-1)}{(p-1)(1-p^{\alpha-1})}.    \tag{4}
$$
For a finite nonzero usual primary group the length is at least 2, by the nondegenerate alternating Cassels–Tate form used in R6. Therefore $u_p\ge2$ at every eligible finite nonzero minimum; those local increments are $O_\alpha(p^{\alpha-3})$ and summable. The infinite minima have zero increments. The increments for $p\in Z$ are asymptotic to $p^{\alpha-1}$. Fixed exceptional factors are finite since $\alpha<1$. This proves convergence exactly at the stated critical series, and (3) proves the upper bound including its critical borderline. For $h'_q$ omit the exceptional factors, giving the upper bound of (1).

## 3. Actual unit events supply the converse

For eligible $p\in Z$, let $E_p(q)$ be the original unit event, that is, $p\mid n_q$ and $v_p(h_q)=v_p(n_q)$. By R7 its relative density among $q\in\mathcal Q$ is
$$w_p=\frac{1-p^{-k_p}}{p-1},\qquad k_p=\#\{d:\Sha(E_d/\mathbf Q)[p^\infty]=0\}.$$
For a finite set of eligible primes, joint occurrence has density the product of these probabilities, by CRT and R7's conditional independence. Fixed-set natural density gives the same reciprocal density by partial summation. Let $H_F=\prod_{p\in F}p^{\mathbf1_{E_p(q)}}$ for finite $F\subset Z$. Then $H_F\mid h_q$ pointwise and expanding its $\alpha$-power gives
$$\lim_X\mathbb E_X^{\log}H_F^\alpha=\prod_{p\in F}(1+(p^\alpha-1)w_p).$$
Here $1/p\le w_p\le1/(p-1)$ for $k_p\ge1$. The product over $Z$ diverges precisely when the critical series diverges. Since $F$ can be taken arbitrarily large *before* taking $X\to\infty$, the true reciprocal mean of $h_q^\alpha$ then tends to infinity. This direction does not need R1's new nonunit event at all.

## 4. Refined true lower product including finite nonzero primary groups

For eligible $p$ with finite $A_p$, fix once and for all a color attaining it. On an exact depth $j=v_p n_q>A_p$, use the actual sufficient event of R1; its conditional probability $r_p$ is independent of $j$. At depth zero or $j\le A_p$ set the following variable to 1. Otherwise let $Y_p(q)=p^{\alpha(j-A_p)}$ on the sufficient event, and $Y_p(q)=1$ off it. By R1 and the ground upper bound, $Y_p(q)\le p^{\alpha v_p h_q}$. For infinite minima take $Y_p=1$.

Fix finite $F$ of eligible primes and a depth cutoff $J$. Replace $Y_p-1$ by zero for $j>J$ (not by an unproved estimate at moving depths). Fixed exact depth $j\ge1$ has relative density $1/\phi(p^j)-1/\phi(p^{j+1})=p^{-j}$ in $\mathcal Q$. For any finite subset and fixed positive depths, CRT and R7 give product probabilities for the sufficient events; this is precisely R1's full-form density input. Expanding the product of truncated variables therefore gives an exact reciprocal mean limit
$$
\prod_{p\in F}\left(1+r_p\sum_{A_p<j\le J}p^{-j}(p^{\alpha(j-A_p)}-1)\right).
$$
Every truncation is pointwise at most $(h'_q)^\alpha$. First take the lower limit as $X$ grows, then $J\to\infty$ and then finite sets $F$ increasing. The geometric sum is exactly $b_p$ of (1). This proves the lower bound. For a convergent upper product the ratio is bounded below: for sufficiently large eligible primes
$$0\le \log(1+b_p)-\log(1+r_p b_p)
\le (1-r_p)b_p\ll_\alpha p^{\alpha-2},$$
whose sum is finite independently of $A_p$. Any finitely many remaining eligible primes cost at most their upper factors with $A_p=0$. If the upper product diverges, the same comparison of finite products or §3 proves divergence. In no step is a simultaneous Frobenius prescription at infinitely many primes used.

## Scope

This establishes a sharp limitation on the reciprocal-moment route. Merely infinitely many successful finite primary groups (even infinitely many zero primary groups on a sufficiently sparse set) does not force the critical series to diverge. The equivalence is an actual distribution theorem for the old $C_q$ and the usual Kummer groups, but it is not an independent lower bound for the unknown set $Z$. Neither original goal follows without a new across-prime nonvanishing argument. The ordinary unweighted prime average is not claimed to satisfy this same critical converse bound: (2) is specific to reciprocal weighting.
