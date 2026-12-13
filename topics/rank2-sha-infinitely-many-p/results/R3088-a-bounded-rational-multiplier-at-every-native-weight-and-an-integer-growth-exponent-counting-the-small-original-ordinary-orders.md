# R3088 — A bounded rational multiplier at every native weight and an integer growth exponent counting the small original ordinary orders

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-bounded-rational-multiplier-at-every-native-weight-and-an-integer-growth-exponent-counting-the-small-original-ordinary-orders.md)。以下保留全部证明正文。

# A bounded rational multiplier at every native weight and an integer growth exponent counting the small original ordinary orders

Use $E:y^2=x^3+225$, $K=\mathbf Q(\delta)$, $\delta^2=-3$, and the fixed original $G$ with Néron differential and additive uniformizer $z$. For $6\mid n$, $n>0$, put
$$
             a_n=[z^n]G,\qquad b_n=n!a_n/\delta.
$$
These $b_n$ are rational and integral outside one fixed finite set $S$. Indeed the original marked function is integral in the Néron coordinate at every sufficiently large good prime. Repeated invariant differentiation preserves integrality there. The [fixed ordinary comparison](../notes/2026-12-09-two-fixed-integrality-tests-at-all-ordinary-primes-and-the-inert-radii-of-the-marked-elliptic-function.md) gives rationality after division by $\delta$ and the explicit $a_n=(90/\Omega)^{n+1}L(\bar\psi^{n+1},n+1)$. Enlarge $S$ for the ordinary Euler comparison and rank-two bound. Let $\mathcal P$ be the good split rational primes outside $S$, or any specified subset of these primes.

Fix arbitrary positive integer thresholds $B(p)$ on $\mathcal P$; $B(p)=1$ suffices. At each **original native weight** form
$$
 d_n=\prod_{\substack{p\in\mathcal P,\ p-1\mid n\\v_p(n)\ge B(p)}}p^{4v_p(n)},
 \qquad W_n=2-\frac1{d_n},\qquad h_n=W_n b_n.
                                                                    \tag{1}
$$
The rule selects only divisors of $n$. It has the uniform bounds
$$
            d_n\mid n^4,\qquad 1\le W_n<2,\qquad h_{\rm Weil}(W_n)
                     \le4\log n+\log2.
$$
Thus even the individual rational multiplier has logarithmic height at the original index. Compared with retaining the full fourth power of a Bernoulli value, the native derivative $b_n$ incurs no additional factorial growth, uniformly at **every** weight. This denominator selection only claims an interpolation test through the genuine $b_n$; the sequence $W_n$ itself need not be a bounded Mellin measure.

Write $s_p=\operatorname{ord}_{X=0} C_p(X)\ge2$ for the characteristic-zero order of the original one-sided measure. A prime $p\in\mathcal P$ occurs in a reduced denominator of an $h_n$ if and only if $s_p\le3$. No prime outside $\mathcal P\cup S$ occurs. For $N\ge6$ let $L_N$ be the prime-to-$S$ part of the least common multiple of the reduced denominators of the $h_n$ for $6\mid n\le N$. Then the genuine global limit is
$$
              \lim_{N\to\infty}\frac{\log L_N}{\log N}
                =\sum_{\substack{p\in\mathcal P\\s_p\le3}}(4-s_p)
                  \quad\in\mathbf Z_{\ge0}\cup\{+\infty\}.            \tag{2}
$$
The result is independent of all the thresholds. Divergence of the left hand side would prove finiteness of the entire usual primary at infinitely many different ordinary primes of this fixed rank-two curve. In particular a single polynomial bound on $L_N$ is equivalent to having only finitely many primes passing this characteristic-zero test. No estimate here decides which alternative occurs.

## Local orders and their uniformity in the prime-to-$p$ part of the weight

The classical Bernoulli factor $B_n/n$ has pole of $p$-adic order $1+v_p(n)$ when $p-1\mid n$ and is integral otherwise, for odd $p$. This is the von Staudt–Clausen and Kummer input of the [earlier Bernoulli sum](../notes/2026-12-10-one-bernoulli-sum-detecting-the-ordinary-study-primes-in-the-split-class-seven-modulo-twelve.md). Formula (1) discards all numerators, activates only at positive $p$-adic weight depth, and subtracts one from the single pole order before the fourth power. This last step gives the divisibility $d_n\mid n^4$. The arithmetic selector in (1) directly admits all ordinary places.

For $p-1\mid n$, the unit restriction of the actual $n$th additive moment agrees, up to $p$-adic units, with $b_n$. Explicitly its extra factors are the $n$th power of the ordinary period, the fixed coordinate scalar, and $1-\pi^{n+1}/p$ with $v_p(\pi)=1$. Hence
$$
               v_p(b_n)=v_p(C_p((1+p)^n-1)).
$$
In particular $s_p\ge4$ implies $v_p(b_n)\ge4(1+v_p(n))$. At an active prime $v_p(W_n)=-4v_p(n)$ exactly. At an inactive prime $W_n$ is integral. If $s_p\le3$, write $C_p(X)=X^{s_p} U_p(X)$ with $c_p=v_p(U_p(0))<\infty$. For every $k=v_p(n)$ sufficiently large in terms of $p$, $U_p((1+p)^n-1)$ has valuation $c_p$, because its distance from $U_p(0)$ has valuation at least $1+k$. Uniformly in all $n$ with $p-1\mid n$ at this depth,
$$
          v_p(h_n)= (s_p-4)k+s_p+c_p \qquad (k\ge B(p)).              \tag{3}
$$
Taking $n=(p-1)p^k$, which is a native multiple of six, shows unbounded negative valuation for $s_p=2,3$. The rank-two ordinary corank bound $2+\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]\le s_p$, and parity of the corank, give the claim about the entire usual primary. The criterion only detects $s_p\le3$.

For such a fixed $p$, (3) gives
$$
        v_p(L_N)=(4-s_p)\log_p N+O_p(1).
$$
Indeed the specified weights $(p-1)p^k\le N$ give the lower estimate, and every other active weight has $k\le\log_p N$. The finitely many small possible $k$ contribute bounded denominator exponents, since $b_n$ is integral. Summing over a finite set of detecting primes proves (2) when their set is finite. If their set is infinite, every finite subset supplies this same lower bound term by term, proving divergence. Other primes do not contribute.

## Complex radius and collective denominator cost

At the native weights the unscaled coefficients satisfy $|a_n|^{1/n}\to90/|\Omega|$ by the displayed Hecke value formula and its absolutely convergent Euler product. Thus
$$
              \sum_{6\mid n,\ n>0} W_na_n z^n
$$
has exactly the original positive complex convergence radius, with its coefficient at each index between one and two times the original absolute value. Its Hurwitz coefficients, after the fixed division by $\delta$, are exactly the tested $h_n$. No change of native differential or reindexing is used.

If a smaller total cost for the auxiliary multipliers is wanted, the threshold can delay the first involvement of each $p$ as much as desired. For any nondecreasing function $J(N)\to\infty$, choose the thresholds so that at most $J(N)$ primes have $(p-1)p^{B(p)}\le N$, by enumerating the selected primes and delaying the $i$th one until $J(N)\ge i$. At every index up to $N$ the largest exponent in their auxiliary common denominator for a fixed active prime is at most $4\log_p N$. Therefore
$$
                \log\operatorname{lcm}_{6\mid n\le N} d_n
                                  \le 4J(N)\log N.
$$
This does not change the exact limit (2), including divergence when infinitely many primes pass. The elementary fixed choice $B(p)=1$ already gives individual divisibility by $n^4$ and confines the active primes through $N$ to $p\le\sqrt N+1$.
