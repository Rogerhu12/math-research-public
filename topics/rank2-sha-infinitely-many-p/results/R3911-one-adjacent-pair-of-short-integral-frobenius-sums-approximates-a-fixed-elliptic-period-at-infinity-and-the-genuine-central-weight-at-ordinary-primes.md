# R3911 — One adjacent pair of short integral Frobenius sums approximates a fixed elliptic period at infinity and the genuine central weight at ordinary primes

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-adjacent-pair-of-short-integral-frobenius-sums-approximates-a-fixed-elliptic-period-at-infinity-and-the-genuine-central-weight-at-ordinary-primes.md)。以下保留全部证明正文。

# One adjacent pair of short integral Frobenius sums approximates a fixed elliptic period at infinity and the genuine central weight at ordinary primes

Let $E,G,J_w$ be the original curve, untranslated source and rational derivatives in the invariant additive coordinate. Write $\rho=|\Omega|/90$ for the radius of its nearest complex pole, in the real period marking used in the [rational adjacent-weight window](../notes/2026-12-13-one-rational-window-converges-to-the-actual-quadratic-central-coefficient-at-every-ordinary-prime-and-has-an-explicit-real-harmonic-limit.md). Choose the same fixed integers $c,D>0$ as in the [short ordinary Frobenius sum](../notes/2026-12-14-a-radius-one-sum-of-short-genuine-frobenius-traces-with-the-exact-polynomial-denominator-exponent-of-the-original-central-orders.md), so $K_w=cD^wJ_w$ is integral. There are constants $C,c_1>0$ such that for all sufficiently large split $p$ and all $a\ge1$ an explicit rational $R_{p,a}$ satisfies
$$
 \begin{split}
 \min\{v_p(R_{p,a}),4a\}
       &=\min\{v_pJ_{(p-1)p^a},4a\},\\
 |R_{p,a}-\rho^6|&\le C e^{-c_1ap},\\
 h(R_{p,a})&\le C ap\log(2ap).
 \end{split}                                                        \tag{1}
$$
The inputs of the two projective coordinates are ordinary integers on a single interval of adjacent original weights bounded by $C ap$. They share the Frobenius multipliers and the interpolation coefficients. In particular their height does not require a product of separate moving reference denominators. The truncation below keeps the height bound uniform when $a$ is much larger than $p$.

## Positive trace weights

Put $r=2a$, $l=4a+6$, $b=r+l-1$, $B=b+8a+2$, $T=p^a$, and $s_j=j(p-1)$ for $r\le j\le b$. Enlarge the fixed cutoff so $T>b$. Define
$$
 M_j=\pi^{B-j}+\bar\pi^{B-j}+3p^{\lceil(B-j)/2\rceil},
 \qquad P(s)=\prod_{i=1}^6(s+i).
$$
All $M_j$ are positive rational integers. They satisfy $M_j\ge p^{(B-j)/2}$, $M_j\le5p^{(B-j+1)/2}$, and at the mark where $\pi$ has positive valuation they agree with $\bar\pi^{B-j}$ modulo $p^{4a}$. These simultaneous estimates keep complex cancellation of the two Frobenius eigenvalues out of the archimedean denominator.

Let $A_j(t)=\prod_{r\le i\le b,\ i\ne j}(t-i)/(j-i)$. Write $B_j(t)$ for its Taylor polynomial of degree four at $t=0$. Set
$$
 U=\sum_{j=r}^b B_j(T)M_jP(s_j)K_{s_j},
 \qquad V=\sum_{j=r}^b B_j(T)M_jK_{s_j+6},
 \qquad R_{p,a}=D^6U/V .                                           \tag{2}
$$
A common multiplier $\operatorname{lcm}(1,\ldots,b)^4$ makes these two sums integral. Indeed $A_j(0)$ is an integer and $A_j(t)/A_j(0)=\prod_{i\ne j}(1-t/i)$.

## Accuracy at the mark

The denominators of every coefficient of $A_j(t)$ divide $(l-1)!$, since $(j-r)!(b-j)!\mid(l-1)!$. Hence
$$
      v_p(A_j(T)-B_j(T))\ge5a-v_p((4a+5)!)\ge4a
$$
for all the indicated $p,a$. Both evaluations are $p$-integral. To this precision we may therefore use the full Lagrange coefficients and just the unit-root term of $M_j$.

As in the short Frobenius sum, let $v$ be the physical unit period and use the bounded measure scaled by $c$. Then $W(x)=(Dvx)^{p-1}/\bar\pi$ belongs to $1+p\mathcal O_p$ throughout $\mathbf Z_p^\times$. All the weights here exceed $4a$, so the true Euler correction is $1\bmod p^{4a}$. Interpolation at $T$ of the values $W(x)^j$ is exact modulo $p^{4a}$. The same holds for $P(s_j)W(x)^j$: for each term of degree less than $4a$ in $W(x)-1$, its coefficient is a polynomial in $j$ of degree at most $6+4a-1=l-1$. Integration gives, with $n=(p-1)T$,
$$
    U\equiv \bar\pi^{B-T}P(n)K_n,\qquad
    V\equiv \bar\pi^{B-T}K_{n+6}\pmod{p^{4a}}.
$$
The denominator is a unit since the unit moments at $n+6$ and $6$ agree modulo $p$ in the physical marking, and $J_6$ is a fixed nonzero number. Also $P(n)$ is a unit. This proves the first line of (1).

## Complex comparison and height

Uniformly over the indicated labels,
$$
           |B_j(T)|\asymp |A_j(0)| T^4.
$$
In fact the elementary symmetric functions through degree four in $(1/i)_{r\le i\le b,\ i\ne j}$ are bounded above, and the fourth one is bounded below by a positive absolute constant. For the latter use $\binom{l-1}{4}/b^4$ and $l=4a+6$, $b=6a+5$. The degree-four term therefore dominates at $T\ge p$ after the fixed cutoff. Moreover
$$
             |A_{b-h}(0)/A_b(0)|=\frac b{b-h}\binom{l-1}{h}.
$$
The dominant old-pole expansion in the linked adjacent-weight window gives, on the occupied sixfold weights,
$$
  |K_w|\asymp w!(D/\rho)^w,\qquad
       D^6 P(w)K_w/K_{w+6}=\rho^6+O(e^{-c_2w})
$$
for some fixed $c_2>0$. Comparing every term in $V$ with the top term at $b$, its absolute ratio for $h\ge1$ is at most
$$
    C\sqrt p\,\binom{l-1}{h}p^{h/2}
                     \left(\frac C{ap}\right)^{h(p-1)} .
$$
The sum of these bounds is less than $1/2$ uniformly on increasing the fixed cutoff. Thus the total variation of the signed reference weights divided by $|V|$ is bounded, and (2) is their normalized average of the displayed adjacent ratios. All $w\ge2a(p-1)$, proving the second line of (1).

Finally $|A_j(0)|\le e^{Ca}$ by integer Lagrange interpolation at zero with $r,b=O(a)$ and $l\asymp a$ (equivalently, use the product of two binomial coefficients). The common multiplier above has log size $O(a)$, the $T^4$ factor and the traces each cost $O(a\log p)$, and the largest factorial of an input costs $O(ap\log(2ap))$. This proves the projective height bound. At one fixed prime the marked budget in (1) is $4a\log p$; the height estimate does not force a nonzero original quadratic coefficient.
