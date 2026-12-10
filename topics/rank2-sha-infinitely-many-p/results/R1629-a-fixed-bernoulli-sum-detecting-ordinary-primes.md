# R1629 — A fixed Bernoulli sum detecting ordinary primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-one-bernoulli-sum-detecting-the-ordinary-study-primes-in-the-split-class-seven-modulo-twelve.md)。以下保留全部证明正文。

# One Bernoulli sum detecting the ordinary study primes in the split class seven modulo twelve

Use the fixed rational degree-ninety theta section $C=s_{225}$ and its Néron derivatives $h_n=C^{(n)}(0)$, in the integral normalization of the [physical Hermite comparison](R1585-the-exact-second-difference-lattice-of-the-original-ordinary-logarithm.md). Clearing a fixed rational normalization only changes the fixed set $S$. Write $\delta=\sqrt{-3}$, and let $B_n$ be the ordinary Bernoulli numbers with $B_1=-1/2$. Form the following *explicit single rational number* at each cutoff:
$$
 D_n=h_n\left((1+\delta^n)\frac{B_n}{n}\right)^2
       \quad(n\equiv6\bmod12),\qquad
                       S_N=\sum_{\substack{1\le n\le N\\n\equiv6(12)}}D_n .
                                                               \tag{1}
$$
All exponents are even. The sequence only uses the actual Hermite coefficients, a rational geometric progression and ordinary Bernoulli numbers.

Away from the fixed exceptional set the union over $N$ of the prime supports of the reduced denominators of $S_N$ is exactly
$$
  \{p\equiv7\bmod12:\ \Sha(E_{225}/\mathbf Q)[p^\infty]
                                      \ \text{is finite}\}.       \tag{2}
$$
At any one of these primes, for $N=(p-1)p^j$ and all sufficiently large $j$, its exponent in the denominator is $j+1-s_p$, with $s_p$ the valuation of the genuine linear Iwasawa coefficient in (4) below. For all ordinary primes $N/3+1<p\le N+1$ in this class simultaneously, there is only one possible term contributing to the denominator, namely $D_{p-1}$. These statements retain actual cancellations within the single sum. The exponent $s_p$ in this note is used only for this Iwasawa coefficient.

## Removing all nonnative primes

For $p>3$, $v_p(B_n)=-1$ when $p-1\mid n$ by von Staudt–Clausen. When $p-1\nmid n$, $B_n/n$ is $p$-integral. For the latter fact choose an integer $a$ prime to $p$ with $a^n-1$ a unit and use
$$
              B_n=\lim_{h\to\infty}p^{-h}\sum_{x=0}^{p^h-1}x^n.
$$
This follows by the Bernoulli polynomial formula. Multiplication by $a$ permutes the residues, and replacing $ax$ by its representative modulo $p^h$ changes its $n$th power by a multiple of $n p^h$ in $\mathbf Z_p$ for sufficiently large $h$, by the binomial theorem. Therefore $(a^n-1)B_n/n$ is integral, which proves the assertion without a condition $p\nmid n$.

Suppose $p-1\mid n$ and $n\equiv6\bmod12$. Then $v_2(n)=1$, so $k=n/(p-1)$ is odd and $p\equiv3\bmod4$. Euler's criterion gives $(-3)^{(p-1)/2}\equiv\chi_K(p)\bmod p$, where $K=\mathbf Q(\sqrt{-3})$. If $p$ is inert, lifting the exponent in $1+((-3)^{(p-1)/2})^k$ gives valuation at least $1+v_p(k)=1+v_p(n)$. This removes the whole denominator, including its higher digits. If $p$ is split the same factor is $2\bmod p$. Consequently the only possible primes in $\operatorname{den}D_n$ outside $S$ are the split primes $p\equiv7\bmod12$ with $p-1\mid n$. Their precise exponents are
$$
               \big(2+2v_p(n)-v_p(h_n)\big)_+.                   \tag{3}
$$
An exact zero of $h_n$ gives denominator one.

## Distinguishing the whole usual primary group

At such a split $p$ let $F_p(T)\in\mathbf Z_p^{\rm nr,\wedge}[[T]]$ be the unit-measure Mellin transform on the trivial tame branch in the Néron ordinary comparison. Its mass is zero. At positive $p-1\mid n$,
$$
       v_p(h_n)=v_p\big(F_p((1+p)^n-1)\big),\qquad
                          v_p((1+p)^n-1)=1+v_p(n).                \tag{4}
$$
Indeed the true corrections are the Igusa period $\Omega_p^n$, a unit, and $1-(\eta_C/a)(\pi/a)^n$, also a unit since $\pi$ is the connected prime and $n>0$. A unit change in the choice of the principal generator has no effect on the asserted valuations. By the original ordinary comparison the whole usual primary group is finite exactly when $F_p'(0)\ne0$.

If $F_p'(0)=0$, the integral series is divisible by $T^2$. Every number (3) at this $p$ is therefore zero, for every $n$. If $F_p'(0)\ne0$ put $s_p=v_p(F_p'(0))$. For $1+v_p(n)>s_p$ the first term in (4) has strictly smaller valuation than the rest. Then (3) is $(1+v_p(n)-s_p)_+$. At indices with $1+v_p(n)\le s_p$, it is bounded by $2s_p$ using integrality of $h_n$.

Now let $N=(p-1)p^j$, which belongs to the index class in (1). Among positive multiples of $p-1$ up to $N$, only $N$ itself has $p$-valuation $j$. For large $j$, its denominator exponent $j+1-s_p$ is greater than $2s_p$, and strictly exceeds that of every other term in (1). Its negative valuation therefore survives in the sum, proving (2) and the claimed exact growth. Also, if $N/3+1<p\le N+1$, the index $p-1$ occurs but its next permitted multiple $3(p-1)$ exceeds $N$. Thus at every such $p$ the denominator exponent in $S_N$ is exactly $(2-v_p(h_{p-1}))_+$. If the set in (2) is finite, the individual denominators satisfy $\operatorname{den}_{S^c}(D_n)\mid c_T n^2$ and the simultaneous sums satisfy $\operatorname{den}_{S^c}(S_N)\mid\prod_{p\in T}p^{2+2\lfloor\log_p N\rfloor}$.

## An analytic expression for the same coefficients

Project $C$ onto the degrees $n\equiv6\bmod12$, and call the resulting entire function $C_6(z)$. Let $\mathcal D=z\,d/dz$ and use its zero-constant double inverse. The exact classical formula $B_n/n!=(-1)^{n/2+1}2\zeta(n)/(2\pi)^n$ yields
$$
 \sum_{n\equiv6(12)}\frac{D_n}{(n!)^3}z^n
 =4\mathcal D^{-2}\sum_{d\ge1}\tau(d)
    \left(C_6\!\left(\frac{z}{4\pi^2d}\right)
       +2C_6\!\left(\frac{\delta z}{4\pi^2d}\right)
       +C_6\!\left(\frac{\delta^2 z}{4\pi^2d}\right)\right).
                                                               \tag{5}
$$
Here $\tau(d)$ counts positive divisors and $\zeta(n)^2=\sum_{d\ge1}\tau(d)d^{-n}$. Normal convergence on compact subsets follows from $C_6(z)=O(z^6)$ at zero and $\sum\tau(d)d^{-6}<\infty$. Thus the rational sum and its entire transform have no choice of local test representatives. The growth of the untransformed Hermite and Bernoulli coefficients still prevents deducing that the union (2) is infinite merely from (5).
