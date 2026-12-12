# R2305 — A short integral polynomial for the complete two-type denominator at all depths

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-short-integral-polynomial-for-the-complete-two-type-denominator-at-all-depths.md)。以下保留全部证明正文。

# A short integral polynomial for the complete two-type denominator at all depths

For $n>0$ divisible by six, $p\ge5$, put
$$
       e_p=p-\chi_{-3}(p),\qquad
       \gamma_p=\begin{cases}(p-1)^2& p\equiv1\bmod3,\\
                                p^2-1& p\equiv2\bmod3 .
                       \end{cases}
$$
Write $\mathcal V(X^iY^j)=B_iB_j$, where $B_1=-1/2$, and extend by linearity. We construct a single rational number $b_n=\mathcal V(P_n)$ with the following properties, where $t=v_p n$:
$$
 \begin{array}{rl}
    b_n=\gamma_p/p^2+O(p^{t-1}) &\text{if }e_p\mid n,\\
    b_n\in p^{t-1}\mathbf Z_p  &\text{if }e_p\nmid n .
 \end{array}                                                       \tag{1}
$$
The polynomial $P_n\in\mathbf Z[X,Y]$ is given by products and one truncation using only divisors of $2n$. Its total degree is $O(n\log\log(3n))$, with average $O(X)$ for $n\le X$, and the logarithm of its coefficient sum in absolute value is $O(n\log\log(3n))$. Before expanding the norm powers it is one angular monomial of weight $2n$ and its conjugate, with the same radial polynomial. Thus the [double Bernoulli test](../notes/2026-12-12-a-bernoulli-difference-for-all-ordinary-centers-and-the-separated-dilations-of-the-original-theta-section.md) can use almost linear indices at **every** weight, and (1) controls the nonprincipal poles even at primes dividing $n$.

Let $D_n$ denote the ordinary reduced denominator of $b_n/n$, dropping $2,3$. Then
$$
       \boxed{\quad \frac{D_n}{\operatorname{rad}D_n}
                       =\prod_{p\ge5,\ e_p\mid n} p^{1+v_p n} .\quad}       \tag{2}
$$
In particular a separate extraction of the part of $n$ supported on a computed list of primes is unnecessary. Below we give a denominator for the actual two-type first-coefficient valuations and an elementary degree lower bound for the underlying angular average.

## One polynomial approximating the inverse norm

Write $\delta^2=-3$, $A=X+\delta Y$, $\bar A=X-\delta Y$, $T=A\bar A=X^2+3Y^2$. For $d\ge2$ an integer let $\lambda_d$ be the greatest nonnegative integer with $d^{\lambda_d}\mid 2n$. Form
$$
 \begin{split}
 H(T)={}&(1-T^{2n})^3
 \prod_{\substack{e\mid 2n\\e\ge6}}(1-T^{e-2})^{3+\lambda_{e-1}}
 \prod_{\substack{d\mid n\\ d\ge5}}(1-T^{d-1})^{3+\lambda_d},\\
 Q(T)={}&1-H(T)\big[H(T)^{-1}\big]_{<2n},\\
 P_n(X,Y)={}&\frac{A^{2n}+\bar A^{2n}}2\,\frac{Q(T)}{T^n}.
                                                                    \tag{3}
 \end{split}
$$
The bracket retains powers of degree strictly below $2n$ in the expansion at zero. The constant term of $H$ is one. Thus $Q$ has integer coefficients and is divisible by $T^{2n}$. The apparent denominator in (3) cancels, leaving a factor $T^n$, and the conjugate average has integral coefficients. The last product in $H$ pays for the second line of (1) at primes dividing $n$.

We first prove (1) when $p\mid n$ or $e_p\mid 2n$. This includes all principal cases. Partition the Volkenborn average according to the two residues $a,b\bmod p$ and substitute
$$
                X=a+pU,\qquad Y=b+pV .
$$
The sum of the resulting $\mathcal V_{U,V}$ averages divided by $p^2$ equals $\mathcal V_{X,Y}$ on the original polynomial, by the power sum definition of Bernoulli numbers. All $p$-adic calculations below may be made in the unramified coefficient ring containing $\delta$. On a residue disk with norm zero modulo $p$, the factor $T^n$ makes the entire integral polynomial divisible coefficientwise by $p^n$. Since a two-variable Bernoulli evaluation loses at most two powers of $p$ by von Staudt–Clausen, this disk contributes zero modulo $p^{t+1}$ **before** division by $p^2$. Here $n\ge t+3$ for the indicated $n,p$.

On a disk with unit norm, $H(T)$ is divisible coefficientwise by $p^{t+3}$. Indeed $T^{p-1}=1\bmod p$ there. When $p\mid n$, use the factor $d=p$ of the last product. At an inert prime with $p+1\mid 2n$ use $e=p+1$ in the first product after the initial cube. At a split prime with $p-1\mid 2n$, $T^{2n}-1$ itself is divisible by $p^{t+1}$ by raising a polynomial congruent to one modulo $p$ to a multiple of $p^t$. The cube suffices. Thus $P_n$ on this disk can be replaced, modulo $p^{t+1}$ after averaging, by
$$
                        \tfrac12\left((A/\bar A)^n+
                                           (\bar A/A)^n\right).    \tag{4}
$$
In fact $1-Q$ is divisible coefficientwise by $p^{t+3}$ and the inverse norm here has an integral restricted power series in $U,V$. Evaluation of restricted series by Bernoulli moments converges and loses at most two digits. This proves the replacement without using Volkenborn integration across the zeros of a denominator.

For clarity on the precision of (4), expand about the constant units $A_0,\bar A_0$ in this disk. In either quotient power, every term of total degree $j\ge1$ from the product of two binomial expansions has coefficient valuation at least $j+t-\lfloor\log_p j\rfloor$. Indeed choose a positive index $i$ in one of the two expansions and use $v_p\binom{\pm n}{i}\ge t-v_pi$. The other binomial coefficient is integral. For total degree $j$, the loss from Bernoulli moments is at most $\lfloor j/(p-1)\rfloor$, since every factor with a pole requires a positive multiple of $p-1$. For $p\ge5$
$$
         j-\lfloor\log_p j\rfloor-\lfloor j/(p-1)\rfloor\ge1.
$$
For example $\lfloor\log_p j\rfloor\le(j-1)/(p-1)$. Hence only the constant contributes modulo $p^{t+1}$, and in that constant we may replace the two units by their Teichmüller representatives, since $p^t\mid n$.

In the split case the unit residues give two independent nonzero linear coordinates. Their ratio runs uniformly over $\mathbf F_p^\times$. In the inert case $A_0$ runs over $\mathbf F_{p^2}^\times$ and $\bar A_0=A_0^p$ on residues, so the ratio runs uniformly over the norm-one group. Thus the sum of the two Teichmüller powers averaged as in (4) is $\gamma_p$ if $e_p\mid n$ and zero otherwise. This proves (1) under the stated temporary condition.

For a remaining prime $t=0$ and $e_p\nmid 2n$. The residue of $p^2\mathcal V(P_n)$ is the sum of $P_n$ over $\mathbf F_p^2$, by $pB_i\equiv\sum_{x\in\mathbf F_p}x^i\bmod p$. Each of the two conjugate terms in (3) has zero sum. Indeed multiply by the norm-one group of order $e_p$ in the quadratic residue algebra. It acts by bijections on the summation set, leaves $T$ fixed, and multiplies the two terms by the characters of powers $2n$ and $-2n$, both nontrivial. This proves the remaining assertion of (1). Formula (2) follows since the principal denominator exponent of $b_n/n$ is $2+t$ and the others are at most one.

## Size and a necessary degree

The degree of $H$ is $O(\sigma_1(2n))$ where $\sigma_1$ is the sum of the positive divisors. The contribution of each multiplicity up through four is clear. Extra multiplicities only arise for $d$ or $e-1$ at most $\sqrt{2n}$ and are $O(\log(2n))$ each. Their total extra degree is $O(\sqrt n\,\tau(2n)\log(2n))=O(n)$ by the elementary divisor bound, where $\tau$ counts divisors. The usual estimate $\sigma_1(m)\ll m\log\log(3m)$ also follows by bounding $\sigma_1(m)/m$ by the Euler product of $(1-1/l)^{-1}$ over prime divisors. Up to $\log(3m)$ use Mertens' product bound, above it use the bound $\log_2 m$ on the number of factors. Since $\sum_{m\le 2X}\sigma_1(m)=O(X^2)$ this gives the mean bound as well.

Put $h=\deg H$. The coefficient norm of $H$ is at most $2^h$. The sum of coefficients of the truncated inverse is at most $2^{2n+h}$ by evaluating the series with nonnegative coefficients at $1/2$. The polynomial in (3) therefore has total degree at most $2(h+2n)$ and coefficient norm at most $\exp(O(h+n))$, by expansion of $A$ and $T$. In particular the ordinary logarithmic height of $b_n$ is $O(n\log n\log\log(3n))$. For this last assertion the archimedean Bernoulli bounds up through degree $M$ cost $O(M\log(2M))$ in the logarithm. The common denominator divides the square of the product of primes up to $M+1$.

For any integral two-variable polynomial producing (1) by double Bernoulli evaluation at a weight with a principal $p$, its degree must be at least $2(p-1)$. This follows since at a pole of order two some monomial must have both indices positive multiples of $p-1$. At $n=p-1$ for split primes and $n=p+1$ for inert primes this is at least $2n-4$. These weights are divisible by six, so a uniform sublinear bound is impossible for this type of polynomial.

## Reading the original finite primaries

Take the nonzero progression for the genuine rational theta ratio $q_n=c_n/v_n$ of [the adjacent denominators](../notes/2026-12-12-genuine-adjacent-denominators-their-exact-primewise-slopes-and-a-common-two-window-test.md). Drop the fixed excluded factors in (2), writing $U_n$ for the resulting integer. Then
$$
   \operatorname{den}\left(\frac{\operatorname{num}(q_n)}{U_n^2}\right)
       =\prod_{\substack{p\ \mathrm{retained}\\ e_p\mid n}}
                          p^{(1+v_p n-t_p)_+},                      \tag{5}
$$
where $t_p$ is the valuation of the original central first coefficient with infinity allowed. Indeed at a displayed prime the ratio is integral with valuation at least $1+t$, and up to the cutoff $2+2t$ its valuation is $1+t+t_p$ truncated at that cutoff by the original integral expansion. The numerator has exactly the same valuation there. Outside this set there is no denominator in the left hand side. By (1), the same $b_n$ may also replace the large-index double trace in the [two-type translation test](../notes/2026-12-12-the-common-translation-ideal-of-the-genuine-bernoulli-table-and-its-exact-local-periods.md), retaining its principal part at the marked primes. The unit precision in that test is exactly the one in (1).

Thus (5) detects precisely both kinds of central first coefficients once the weight runs deeply enough. Showing that its reduced denominators involve infinitely many different primes still requires arithmetic information on the actual $q_n$.
