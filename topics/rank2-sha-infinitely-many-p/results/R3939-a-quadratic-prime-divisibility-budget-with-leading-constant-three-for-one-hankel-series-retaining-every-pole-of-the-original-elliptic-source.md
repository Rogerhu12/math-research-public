# R3939 — A quadratic prime divisibility budget with leading constant three for one Hankel series retaining every pole of the original elliptic source

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-quadratic-prime-divisibility-budget-with-leading-constant-three-for-one-hankel-series-retaining-every-pole-of-the-original-elliptic-source.md)。以下保留全部证明正文。

# A quadratic prime divisibility budget with leading constant three for one Hankel series retaining every pole of the original elliptic source

Use $a_k=cD^{6k}G^{(6k)}(0)/(6k)!$ for the original, untranslated elliptic function on $y^2=x^3+225$, with the fixed integers and finite bad set of the [single shifted row](../notes/2026-12-14-one-positive-integer-from-the-original-elliptic-hankel-matrix-and-the-exact-moving-prime-factor-of-its-shifted-last-row.md). Fix $s\ge1$. Let $b(w)$ be the part of $w!$ supported on the retained split primes. Make a single rational sequence, independent of the central orders and of the matrix size,
$$
 e_k=\frac{a_k}{(6k+1)^4}-
    \frac{1}{b(6k)}\left\lfloor
              b(6k)\frac{a_k}{(6k+1)^4}+\frac12\right\rfloor,\qquad
 y_k=a_k+e_k,\qquad
 H_n=\det(y_{i+j+s})_{0\le i,j<n}.                                      \tag{1}
$$
The rounded rational is a reference term. The numerator of the first term is always the original derivative. The modification contributes an entire function in the sixfold variable, so the new series has exactly the polar parts of the original meromorphic series. In particular $H_n\ne0$ for unbounded $n$.

For every sufficiently large ordinary $p=6t+1$ such that
$$
             m=t-s-n+1,\qquad 1\le m<n,\qquad d=n-m ,
$$
one has
$$
 p^{2d}H_n\equiv (-1)^{d(d-1)/2}
                     (a_t/p^2)^d H_m\pmod p.                           \tag{2}
$$
If $v_p(a_t)\ge3$, then $v_p(H_n)\ge-d$ and
$$
 p^dH_n\equiv (-1)^{d(d-1)/2}
                     (a_t/p^3)^d H_m\pmod p.                           \tag{3}
$$
If $v_p(a_t)\ge4$, then $v_p(H_n)\ge1-d$. In particular when $H_m$ is a unit the pole order of the genuine common determinant distinguishes $v_p(a_t)=2$, $v_p(a_t)=3$, and $v_p(a_t)\ge4$. These are digits of the actual weight $p-1$ moment. Its valuation is at least four when the original central order is at least four; conversely, the valuation of this single weight need not determine the characteristic-zero order.

For all $n$ the positive integer $I_n$ in (4) below has $\log I_n=O_s(n^2)$. If all sufficiently large ordinary primes have central order at least four, then
$$
                    \log I_n\ge(3+o(1))n^2 .
$$
The cost here comes from the original depth-two failure at every prime in the interval. A single row of the same local test gave only linear logarithmic divisibility. The upper bound here has an unspecified constant; no strict inequality against three is proved.

## The growing number of original entries at one prime

The original interpolation gives $v_p(a_t)\ge2$, with equality exactly when the original quadratic central coefficient is a unit. It gives $v_p(a_t)\ge4$ under an order-at-least-four center. The original Euler correction at weight $p-1$ has valuation at least $p-1$. These statements and the geometric normalization are recalled in the single-row calculation.

Indices $k=i+j+s<t$ give $p$-integral entries of (1). For $k=t$, $p\nmid b(6t)$ and $(6t+1)^4=p^4$, so $y_t-a_t/p^4$ is integral. For $k>t$ all three terms defining $y_k$ have pole order at most one: $6k<2p$, $p\nmid6k+1$, and $v_p b(6k)\le1$. Thus possible poles occur only in the square $i,j\ge m$. In that square the line $i+j=t-s$ consists of its reverse diagonal. Every matching using all $d$ slots at or above this line must use the line itself, by comparing sums of row and column indices. The remaining principal corner is the same $H_m$ computed before choosing $p$; all its entries are integral.

To attain pole order $2d$ every reverse-diagonal element must supply its double pole. Expansion proves (2). If these elements have only possible simple poles, the same forced matching proves (3). If they are integral the remaining possible poles require $i,j\ge m+1$, hence there are at most $d-1$. This last bound holds regardless of the cofactor.

## Quadratic global height with all rows modified

Put $b_i=b(6i)$, $T_n=\prod_{i<n}b_i^2$, and use the common entry scaler $E_n$ of the single-row calculation, increasing the fixed lcm exponent by two if necessary. Then $E_n b_i b_j y_{i+j+s}$ is an integer. The additional denominator $b(6(i+j+s))$ divides $b_i b_j$ times the $(6s+1)$-st power of $\operatorname{lcm}(1,\ldots,12n+6s+6)$, by the binomial carry and the fixed shift. Write $M_n=E_n^n T_n$, with $\log E_n=O_s(n)$. For the error entries the very same factorial gives
$$
       |b_i b_j e_{i+j+s}|
          \le \frac{b_i b_j}{2 b(6(i+j+s))}\le\frac12 .
$$
Also $\log b(6k)=3k\log k+O(k+1)$, so $\sum e_kX^k$ is entire. The unchanged polar parts show that the shifted series of $y_k$ is not rational. The leading-minor recurrence argument in the single-row note then gives the asserted unbounded nonzero indices.

For clarity, every minor of the scaled original matrix $(b_i b_j a_{i+j+s})_{0\le i,j<n}$ has absolute value at most $\exp(O_s(n^2))$, uniformly over **both** index sets and their size $h\le n$. Use its pole expansion $a_{i+j+s}=\sum_l c_l\lambda_l^{i+j}$ where $\sum|c_l|<\infty$ and $|\lambda_l|\le C l^{-3}$. In a Cauchy–Binet summand with $l_1<\cdots<l_h$, expansion of either alternant bounds its modulus by
$$
 h! C_1^{\sum_{i\in I}i}
 n^{-3\sum_{i\in I} i}
 \exp\left(3n\sum_{j=1}^{h}\log(n/j)\right)
$$
for its index set $I$, taking $C_1\ge\max(1,C)$. Indeed $|\lambda_{l_j}|^{i}\le C_1^i n^{-3i}(n/j)^{3n}$ for every $0\le i<n$. The displayed exponential is $\exp(O(n^2))$, even when $h$ varies. The same estimate on the other side and absolute summation over pole tuples absorb both scalings because $b_i\le n^{3i}\exp(O(i+1))$. The error minors, with entries bounded by $1/2$, cost at most $n!$. Expanding a determinant of the sum into complementary minors now gives $|T_nH_n|\le\exp(O_s(n^2))$. Hence $|M_nH_n|$ has the same bound.

Let $\mathcal J_n$ consist of all the tested primes. They exceed $6(n-1)$ so $T_n$ is a unit at each of them. Define
$$
 I_n=
 \frac{(M_n H_n)^2+(M_n/T_n)^2}
 {\displaystyle\prod_{p\in\mathcal J_n}p^{\,2(v_p M_n-2d)}} .          \tag{4}
$$
The lcm exponent in $E_n$ makes all exponents nonnegative. Formula (2) gives integrality. The second square guarantees strict positivity and has valuation $4d$ after stripping at its own prime. When $H_m$ is a unit, (2) and (3) give $v_p(I_n)=0$ if $v_p(a_t)=2$ and $v_p(I_n)=2d$ if $v_p(a_t)=3$. Whenever $v_p(a_t)\ge4$ one has $v_p(I_n)\ge2(d+1)$, with no condition on $H_m$.

Finally $p=6(n+m+s-1)+1$ runs through the split residue class in the interval with endpoints $6n+O_s(1)$ and $12n+O_s(1)$. Partial summation and the prime number theorem modulo six give
$$
  \sum_{p\in\mathcal J_n}2(d+1)\log p
    =\frac12\int_{6n}^{12n}2(2n-x/6)\,dx+o(n^2)
    =3n^2+o(n^2).
$$
This proves the lower bound. For each nonzero $H_m$ its scaled numerator has logarithm $O_s(m^2+1)$ by the same proof, so the short-window cofactor-exception bound $O_s(L^2/X)$ from the single-row calculation applies here too.

The auxiliary square in (4) already contributes $4d$ at every tested prime after stripping. Its positive integer size alone gives $\log I_n\ge(6+o(1))n^2$ without a central hypothesis. On the unbounded subsequence $H_n\ne0$ the first square alone after the same stripping is a positive integer retaining the native lower bound $(3+o(1))n^2$ under the order-four hypothesis. Any strict upper comparison must use this unpadded integer or a different arithmetic comparison.
