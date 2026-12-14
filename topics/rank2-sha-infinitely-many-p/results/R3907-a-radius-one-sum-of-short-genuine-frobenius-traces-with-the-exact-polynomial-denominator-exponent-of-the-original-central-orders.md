# R3907 — A radius-one sum of short genuine Frobenius traces with the exact polynomial denominator exponent of the original central orders

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-radius-one-sum-of-short-genuine-frobenius-traces-with-the-exact-polynomial-denominator-exponent-of-the-original-central-orders.md)。以下保留全部证明正文。

# A radius-one sum of short genuine Frobenius traces with the exact polynomial denominator exponent of the original central orders

Keep the untranslated source $G$, its derivatives $J_w$, and the ordinary central order $d_p$ from the [entire correction to the fourth Euler primitive](../notes/2026-12-14-a-fourth-euler-primitive-of-the-untranslated-source-with-its-exact-usual-primary-denominator-primes-and-an-entire-correction.md). There is an ordinary power series $H(X)=\sum_{n\ge1}h_nX^n\in\mathbf Q[[X]]$ of radius one with the following properties. Formula (1) below uses only genuine rational integer Frobenius traces of exponent $O(\log n)$ and original derivatives of weight at most $(4+o(1))\sqrt n$. It involves no rounding of moments or local residues.

Let $D_N$ be the least positive common denominator up to $N$. Outside a fixed finite set $S$ the exact denominator primes are the split $p$ with $d_p<4$. In fact
$$
 \begin{split}
 \lim_{N\to\infty}\frac{\log D_N}{\log N}
       &=\sum_{\substack{p\notin S\ {\rm split}\\ d_p<4}}(4-d_p)
                       \quad\text{in }[0,\infty],\\
 \log D_N&=O(\sqrt N),\qquad
 \limsup_{n\to\infty}\frac{\log^+|h_n|}{\sqrt n\log n}=2 .
 \end{split}
$$
The unit circle is an unconditional natural boundary. Thus the distinction between finitely and infinitely many ordinary successes appears in polynomial versus superpolynomial growth of the common denominator, even though both alternatives satisfy the subexponential-denominator hypothesis of the Pólya–Carlson criterion. The integer-sized contributions at weights $n=p(p-1)$ are retained in the growth assertion.

## The integer inputs and the trace sum

Choose fixed positive integers $D,c$ so $K_j=cD^jJ_j\in\mathbf Z$ for all $j$. In $w=x^{-1/2}$ the function is rational in $w^6$ and regular at zero, and the invariant derivation is, up to sign, $\sqrt{1+225w^6}\,d/dw$. After $w\mapsto Dw$ one can make both the square root and $cG(Dw)$ integral power series, so iteration of the integral derivation gives the assertion. Omit the divisors of $cD$, small primes through $13$, and the fixed exceptional primes of the original interpolation. The normalization replaces the physical period $v$ by $Dv$ and scales the integral measure by $c$. In particular $(Dv)^{p-1}\equiv\bar\pi\bmod p$ in the mark with $\pi$ of positive valuation.

For each split $p\notin S$ with $p^a\Vert n$ and $p-1\mid n$, put
$$
 T=n/(p-1),\quad r=\lceil4a/(p-1)\rceil,\quad b=r+4a-1,\quad B=b+4a.
$$
Let $A_j(T)$ be the integral Lagrange coefficients for evaluation at $T$ from the consecutive integers $r,\ldots,b$. Their integrality follows from Newton interpolation on equally spaced integer nodes. We have $T\ge p^a>b$. Define
$$
 h_n=\sum_{\substack{p^a\Vert n,\ p\notin S\ {\rm split}\\p-1\mid n}}
        p^{-4a}\sum_{j=r}^b A_j(T)
        \big(\pi^{B-j}+\bar\pi^{B-j}\big)K_{j(p-1)}.                 \tag{1}
$$
If there is no such $p$, the sum is zero. The CM generators are those of the original elliptic curve, and interchanging their marks leaves the formula unchanged. Each summand has denominator supported only at its own rational prime.

## The original weight to full required precision

At the marked place above $p$, the inner sum in (1) is congruent to $\bar\pi^{B-T}K_n$ modulo $p^{4a}$. Indeed $B-j\ge4a$ removes the positive-valuation half. All displayed input weights are at least $4a$, so the original unit-restriction Euler corrections may be dropped to this precision, both at the nodes and at $n$. After a common unit, the powers to interpolate in the integral against the original unit measure are $W(x)^j$ where
$$
                   W(x)=(Dvx)^{p-1}/\bar\pi\in1+p\mathcal O_p
                   \qquad(x\in\mathbf Z_p^\times).
$$
The integer polynomial $Z^T-\sum_{j=r}^b A_j(T)Z^j$ is divisible by $(Z-1)^{4a}$ in $\mathbf Z[Z]$, since its first $4a$ binomial coefficients at $1$ vanish by interpolation. This proves the congruence. In particular the denominator exponent of $h_n$ at this prime is exactly
$$
                         \max(0,4a-v_pJ_n).                           \tag{2}
$$
The other terms of (1) are integral there.

On the central branch $v_pJ_n\ge d_p(1+a)$ when $d_p$ is finite; if the series is zero so are its positive unit moments. For fixed $p$ with $d_p<4$, take $n=(p-1)p^a$. For all sufficiently large $a$ one has $v_pJ_n=d_p(a+1)+v_p([X^{d_p}]C_p)$. Consequently $v_pD_N\log p=(4-d_p)\log N+O_p(1)$ in that case, and otherwise $v_pD_N=0$. Summation over the finite success set, or the lower bound from any finite subset of an infinite one, proves the first limit. Each possible denominator prime satisfies $p(p-1)\le N$ and contributes at most $4\log N$. The prime counting upper bound gives $\log D_N=O(\sqrt N)$ unconditionally.

## Sharp complex growth and the boundary

All weights in (1) satisfy
$$
           j(p-1)\le4a(p-1)+4a\le4ap .
$$
Along $n\to\infty$ their maximum is at most $(4+o(1))\sqrt n$. For $a=1$ use $p(p-1)\le n$. For $a\ge2$ use $p^a(p-1)\le n$; $ap/\sqrt{p^a(p-1)}$ tends to zero as $p$ or $a$ tends to infinity. Bounded $p,a$ contribute bounded weights. Each trace costs $O(a\log p)=O(\log n)$ in logarithmic size, and $\log^+|A_j(T)|=O((\log n)^2)$ by the product formula for the interpolation weight. Since $|K_w|\le w! C^{w+1}$, this proves the upper bound $2$ in the stated limsup.

Take $n=p(p-1)$ with $p\notin S$ split. Its $p$ term has $r=1,b=4$, and its last weight is $4(p-1)$. Its coefficient before division by $p^4$ is a nonzero integer: $A_4(p)=\binom{p-1}{3}$ and $\pi^4+\bar\pi^4$ is a marked unit. All other weights in this $p$ term are at most $3(p-1)$. For $q\ne p$ one has $q^a\mid p-1$. If $a=1$, $q\le(p-1)/2$ and its weights are at most $2p$; if $a\ge2$, they are $O(\sqrt p\log p)$. Along the occupied sixfold weights the original nearest old pole orbit gives $\log|K_w|=w\log w+O(w)$, with a fixed nonzero leading residue, as in the [original rational window and dominant pole calculation](../notes/2026-12-13-one-rational-window-converges-to-the-actual-quadratic-central-coefficient-at-every-ordinary-prime-and-has-an-explicit-real-harmonic-limit.md). The unique highest term therefore dominates all others. This gives $\log|h_{p(p-1)}|=4p\log p+O(p)$ and proves the sharp limsup.

It follows that $H$ has radius one and is not rational: coefficients of a rational function of radius one have at most polynomial growth. Its rational coefficients have subexponential common denominators. The Pólya–Carlson criterion of Bell, Gunn, Nguyen and Saunders, Theorem 1.2 with empty exceptional set, now gives the natural boundary. [Primary source](https://arxiv.org/abs/2206.00862)
