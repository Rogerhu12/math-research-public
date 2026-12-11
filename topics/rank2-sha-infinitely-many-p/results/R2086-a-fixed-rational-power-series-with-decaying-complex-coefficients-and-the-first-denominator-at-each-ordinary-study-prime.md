# R2086 — A fixed rational power series with decaying complex coefficients and the first denominator at each ordinary study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-fixed-rational-power-series-with-decaying-complex-coefficients-and-the-first-denominator-at-each-ordinary-study-prime.md)。以下保留全部证明正文。

# A fixed rational power series with decaying complex coefficients and the first denominator at each ordinary study prime

Let $K=\mathbf Q(\lambda)$, $\lambda=\sqrt{-3}$, and let $A:y^2=x^3+225$. Use the primary marking $\mathfrak p=(\pi)$ on the fixed ray $\pi\equiv1\bmod720\mathcal O_K$, and the opposite embedding for the ordinary unit root $u_B$ of $B:y^2=x^3+2025$. Every rational prime on this ray is split in $K$. As usual we omit the fixed finite exceptions in the original integral theta and point comparisons.

The input is the single sequence $G_n$ for all positive integers from [the two multiplicative differences, (1)–(2)](../notes/2026-12-11-two-multiplicative-differences-of-one-global-sequence-at-every-index-and-the-complete-ordinary-symbol.md). More precisely, use the sequence called $G_n$ there, the second multiplicative Möbius transform of the squared norm-one quaternionic product $Q_n$. It satisfies $G_n\bar G_n=1$, $G_1=1$, and is a unit at both primes above every prime of our ray even when $p\nmid n$. For $p\nmid m$, $r\ge1$, its exact formula at the direction prime is
$$
 G_{p^r m}\equiv Z_{p^r}^{12(\mu*\mu*a^*)(m)}\pmod{\mathfrak p^r},
 \qquad a^*(1)=1.                                                     \tag{1}
$$
Here $*$ denotes Dirichlet convolution and $Z_{p^r}\in(\mathbf Z/p^r)^\times$ is the unstarred physical product, with the common fixed table denominator of that construction. In particular (1) uses the full image-line sum at imprimitive indices. The repeated-prime ordinary shell gives
$$
 \ell_{p,r}(Z_{p^r}):=\frac{\log_p(Z_{p^r})}{\log_p(1+p)}
    \equiv u_B^{\,r}\Lambda_p^*\pmod {p^{r-1}},                        \tag{2}
$$
where the logarithm is taken after any lift and the formula includes the rational $u_B^{-r}$ in stabilizing the signed table. See [the repeated-prime shell, (1), (6), (8)](../notes/2026-12-11-the-repeated-prime-shell-at-its-own-study-prime-and-the-integral-ordinary-point-quotient.md). A common enlargement of the original table denominators changes the two sides of the logarithmic reading by the same fixed factor. Retain one such choice throughout. By [the exact split-prime equivalence and height, (1), (7)](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md), $t_p=v_p(\Lambda_p^*)$ is finite exactly when $\Sha(A/\mathbf Q)[p^\infty]$ is finite. Set $t_p=\infty$ when the scalar vanishes.

## One rational series for all these primes

Choose any fixed positive integer $b$. For all $n\ge1$ define
$$
 e(n)=\operatorname{lcm}_{l\mid n,\ l\ {\rm prime}}(l-1),\quad e(1)=1,
 \qquad M_n=\prod_{d\mid n}G_d^{e(d)},\qquad
 B_n=\frac{M_n-M_n^{-1}}{2b\lambda}.
$$
The same numbers for every study prime define two rational power series
$$
 P_b(X)=\exp\left(\sum_{n\ge1}\frac{B_n}{n}X^n\right)
                  =\sum_{n\ge0}a_nX^n,\qquad P_b(X)^{-1}.
$$
Both have constant one. Write $\eta=1/(b\sqrt3)$. In the usual complex embedding, for every $n\ge1$ the absolute value of the coefficient in **each** series is at most
$$
       [X^n](1-X)^{-\eta}
           =\frac{\eta(\eta+1)\cdots(\eta+n-1)}{n!}
           =O_b(n^{-1+\eta}).                                         \tag{3}
$$
Indeed conjugation sends $M_n$ to $M_n^{-1}$ and $\lambda$ to $-\lambda$, so $B_n$ is rational. Since $|M_n|=1$, $|B_n|\le\eta$. Exponentiating the series of absolute coefficient bounds gives (3), for both signs of $B_n$.

For each sufficiently large prime on the fixed ray, the coefficients of $P_b$ have the following exact denominator test. If $t_p=\infty$, all coefficients of $P_b$ and $P_b^{-1}$ are $p$-integral. If $t_p<\infty$, their first index of negative $p$-adic valuation is the same number
$$
                      N=p^{t_p+2}.                                     \tag{4}
$$
The valuation in both cases at this index is exactly $-1$. In particular the intersection of the denominator support of either rational series with the strong ordinary ray is precisely the set of primes there having finite **usual** primary. No hypothesis on the behavior at any other study prime occurs in this test. In (4) one can also read $t_p$ as $\frac12\log_p|\Sha(A/\mathbf Q)[p^\infty]|+v_p(H)$ with the precise compact mixed point height of the exact split-prime equivalence. The extra Euler and fixed scale factors in the linear comparison of $\Lambda_p^*$ and $A_p$ are units at the primes under consideration.

## The primitive failure and the integral lower coefficients

For $n=p^r m$ with $p\nmid m$, divisor cancellation gives
$$
 \frac{M_{p^r m}}{M_{p^{r-1}m}}
              =\prod_{d\mid m}G_{p^r d}^{e(p^r d)}.                    \tag{5}
$$
Each exponent is divisible by $p-1$. By (1) and (2), if $r\le t_p+1$, including the case $t_p=\infty$, every factor on the right is one modulo $\mathfrak p^r$. Thus $M_n\equiv M_{n/p}\bmod\mathfrak p^r$ at every such index, independently of the cofactor. For $p\nmid 6b$ the actual rational difference satisfies
$$
 B_n-B_{n/p}
      =\frac{M_n-M_{n/p}}{2b\lambda}
                  \left(1+(M_n M_{n/p})^{-1}\right),                  \tag{6}
$$
so is divisible by $p^r$. All $B_i$, including those at indices prime to $p$, lie in $\mathbf Z_p$ because (1)'s construction makes every $M_i$ a unit there.

When $t=t_p<\infty$, take $r=t+2$ and $m=1$. Here (5) is just $G_{p^r}^{p-1}$ and (1) has exponent exactly twelve. Formula (2) shows that $Z_{p^r}^{12(p-1)}-1$ has valuation $t+1$ modulo $p^r$. This uses $v_p\log(1+p)=1$ and the isometric property of logarithm on $1+p\mathbf Z_p$. Each $M_{p^j}$ reduces to one modulo $\mathfrak p$ since $G_1=1$ and the remaining pure-power exponents are $p-1$. Thus the last factor in (6) is a unit at the index $N=p^r$, including when $t=0$. We have proved precisely
$$
 v_p(B_N-B_{N/p})=r-1,\qquad
 \frac{B_N-B_{N/p}}{p^{r-1}}\equiv
       \frac{12(p-1)}{b\,\lambda_{\mathfrak p}}\,
         u_B^r\frac{\Lambda_p^*}{p^t}\pmod p.                         \tag{7}
$$
Here $\lambda_{\mathfrak p}$ uses the direction component in (1), while $u_B$ has the opposite marking in (2). Both live in the rational residue field. To see the residue in (7), divide (6) by $p^{r-1}$, use $M_{N/p}\equiv1$, $\log(1+p)/p\equiv1$, and $\log(Z^{12(p-1)})=12(p-1)\log_p Z$. This separates the algebraic conjugation used to obtain the rational $B_n$ from the chosen unit root.

For the coefficient calculation put $F=P_b$, $D=F(X)^p/F(X^p)$, and $J=\log D$. Then
$$
 [X^n]J=
 \begin{cases}
 pB_n/n,&p\nmid n,\\
 p(B_n-B_{n/p})/n,&p\mid n .
 \end{cases}                                                         \tag{8}
$$
Before $N$ all these coefficients lie in $p\mathbf Z_p$. Exponentiation shows that every positive coefficient of $D$ before $N$ lies there as well, since $v_p(p^k/k!)\ge1$ for $k\ge1$. If $N$ occurs, $[X^N]D\equiv[X^N]J\bmod p$, a unit by (7); the other contributions use only the earlier $p$-integral multiples of $p$.

Here is the integral induction, also valid with no last index. Suppose all $a_i$ with $i<n$ are integral, and write $F_{<n}$ for their polynomial including the constant one. The coefficient in degree $n$ of $F_{<n}(X)^p-F_{<n}(X^p)$ lies in $p\mathbf Z_p$, by Frobenius on the rational residue field. Replacing $F_{<n}$ by $F$ adds exactly $p a_n$ in this degree. On the other hand the same difference $F^p-F(X^p)=F(X^p)(D-1)$ has degree-$n$ coefficient congruent to $[X^n]D$ modulo $p$ as long as all earlier positive coefficients of $D$ are divisible by $p$. It follows that the induction preserves integrality at every $n<N$. At $N$, $p a_N$ is integral and reduces precisely to (7), so $v_p(a_N)=-1$. For the inverse the sign of $J$ is reversed, giving the opposite residue and the same index. This proves (4) and the full test even for zero primitive input.

## The denominators at other places

There is also a rational sequence that isolates the other denominator cost at each index before exponentiation. Set
$$
 L_n=\frac1n\sum_{d\mid n}\mu(d)B_{n/d},\qquad
 D_n=\operatorname{lcm}_{d\mid n}\operatorname{den}(B_d),
$$
with $\operatorname{den}(0)=1$. At every prime on the ray outside the fixed exclusions $D_n$ is a unit, for all $n$. When $p^r\Vert n$ the numerator $nL_n$ groups as the sum over $d\mid n/p^r$ of $\mu(d)(B_{n/d}-B_{n/(pd)})$. Thus the same divisibilities and the same first obstruction (7) hold for $L_n$ as for $a_n$ at every study prime; at the first bad denominator $p L_{p^r}\equiv p a_{p^r}\bmod p$.

For $l\nmid6b$ split in $K$ and a chosen place $\mathfrak l\mid l$, write $v_{\mathfrak l}(l)=1$. The cost at this prime is exactly
$$
                   v_l(D_n)=\max_{d\mid n}|v_{\mathfrak l}(M_d)|.       \tag{9}
$$
In fact if $v_{\mathfrak l}(M_d)\ne0$ the two terms in $M_d-M_d^{-1}$ have distinct valuations and the smaller is $-|v_{\mathfrak l}(M_d)|$. If the valuation is zero the difference is integral. At inert places every $M_d$ is a unit by its norm-one identity. Formula (9) concerns the explicit cleared input. Additional cancellations between the different terms of $L_n$ are possible.

In particular take any $n$ supported on sufficiently large primes of the ray for which the usual primary is infinite. Every prime power in $n$ divides the integer $D_n n L_n$, so $D_n L_n\in\mathbf Z$. When $L_n\ne0$ the archimedean bound gives the necessary global denominator budget
$$
                  D_n\ge \frac{n}{\eta\,2^{\omega(n)}} .               \tag{10}
$$
The valuations on the right of (9) arise from the genuine external divisors of the full global theta products. The finite old table and the complex estimate (3) provide no uniform upper estimate of the strength needed in (10). The equivalence (4) supplies a fixed rational-coefficient formulation on the strong split ray and a first-digit scale. Nonvanishing at infinitely many study primes remains open.
