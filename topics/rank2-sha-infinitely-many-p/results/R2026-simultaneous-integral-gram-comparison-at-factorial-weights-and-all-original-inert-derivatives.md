# R2026 — Simultaneous Gram comparison at factorial weights and the original inert derivatives

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-simultaneous-integral-gram-comparison-at-factorial-weights-and-all-original-inert-derivatives.md)。以下保留全部证明正文。

# Simultaneous Gram comparison at factorial weights and the original inert derivatives

Put $n_J=J!$ for positive integers $J\ge3$ and $X_n=[q]P_n H_{1,n}$ for the original coefficient in the one CM packet. The same sequence of algebraic numbers
$$
                         Y_J=\frac{n_J+1}{n_J}\,X_{n_J}
$$
tends to zero at the given complex place. At every fixed sufficiently large inert prime $p$ it converges instead to the explicitly normalized original value
$$
              \lim_{J\to\infty} Y_J
          =\frac{2D_* p}{\delta(p+1) B_p}\,N_p(0).                   \tag{1}
$$
The local value is nonzero precisely when the usual primary group is finite, by the established signed spherical Newton criterion. All limits in (1) use the same exponents, without forcing a separate subsequence at each place. Moreover the denominator comparison used to prove (1) is uniform for every sufficiently large inert $p\le J-1$ at once. The comparison includes arbitrarily many internal carries in the base-$p$ addition determining the factorial ratio.

Write $r=p+1$, $c_p=(p-1)!$, $d=n_J/r$, $m=v_p(d)=v_p(n_J)\ge1$, $G_0=\sum_s|w_s|^2$ and $B_p=p[z^r]90\log(\sigma/z)$. Because $p+1\le J$, $d$ is an integer. Let $A_p(d)=p^d\mathcal G_{rd}/((rd)!(B_p\bar B_p)^d)$ as in [the common overconvergent Gram kernel](../notes/2026-12-11-one-overconvergent-kernel-and-arbitrarily-long-consecutive-carries-in-the-original-marked-gram.md). Then the uniform estimate is
$$
             \frac{A_p(d)}{c_p^d\binom{n_J+1}{d}}
                         \equiv G_0\pmod {p^{m+1}}.                  \tag{2}
$$
In particular the ratio is a unit, regardless of the valuation of the binomial. We give the details since dividing a mere first-digit Gram congruence by this binomial would lose the assertion.

## A bound for every summand of the ratio

Write $R_a=[u^a]R_p(u)$ for the actual kernel, with $R_0=G_0$ and $v_p(R_a)\ge a/4$. The left hand side of (2) is exactly
$$
                      \sum_{a=0}^d R_a\,
          \frac{d(d-1)\cdots(d-a+1)}
               {(pd+2)(pd+3)\cdots(pd+a+1)}.                        \tag{3}
$$
For $1\le a\le p^m$ the valuation of the falling factorial is $m+v_p((a-1)!)$. In the denominator one has $a+1<p^{m+1}$ and $p^{m+1}\mid pd$, so its valuation is exactly $v_p((a+1)!)$. Thus the ratio in this range has valuation $m-v_p(a(a+1))$. For all $a>0$ and $p\ge17$, $a/4>v_p(a(a+1))$: when a factor is divisible by $p$ use $a\ge p-1$ and $\log_p(a+1)<a/4$, and at smaller indices the valuation is zero. The integral unramified valuations give the desired bound $m+1$ on every summand.

For $p^m<a<p^{m+1}-1$ the denominator has the same valuation as before, while the numerator has valuation at least $v_p(a!)$ by the integer $\binom da$. The loss is at most $v_p(a+1)\le m$. Since $p^m/4>2m$ for $p\ge17$, the bound remains $m+1$.

Finally suppose $a\ge p^{m+1}-1$. For an arbitrary block of $a$ consecutive positive integers at most $\lfloor a/p^k\rfloor+1$ are divisible by $p^k$. The largest integer in the denominator of (3) is at most $n_J+1$. Subtracting the $v_p(a!)$ supplied by the numerator leaves loss at most $\lfloor\log_p(n_J+1)\rfloor$. Uniformly in $17\le p<J$ we have $p^{m+1}>J^2/4$. Indeed for $t=\lfloor J/p\rfloor$ one has $m\ge t$ and $p^{m+1}/J^2>p^{t-1}/(t+1)^2\ge1/4$. As $\log_p(n_J+1)=O(J\log J)$ uniformly here, and $m\le J/(p-1)$, for one absolute starting $J$ we have $a/4>\log_p(n_J+1)+m$. This proves (2) simultaneously. The finitely many old exceptions are as in the common-kernel proof.

## The original local value and the global numerator

Recall the exact identities
$$
 L_p(d)=c_p^dU_p(d)\binom{rd}{d},\qquad
 X_n=\frac{D_*}{\delta}\frac{L_p(d)\,(p/B_p)d\,N_p(d)\,\overline M_S(d)}
                                {A_p(d)}.
$$
The block factorial factor $U_p$ has $U_p(0)=1$ and is Gauss integral on $|d|_p\le p^{1/3}$. In particular $U_p(d)\equiv1\bmod p^{m+1}$ since its positive-degree coefficients are in $p\mathcal O_p$. Using $\binom{rd}{d}/\binom{rd+1}{d}=(pd+1)/(rd+1)$ in (2) gives
$$
 \frac{(n+1)L_p(d)}{A_p(d)}\equiv G_0^{-1}\pmod{p^{m+1}} .
$$
Thus $v_p(X_n)=1+m+v_p(N_p(d))$ for all the inert primes under consideration, since $\overline M_S(d)\equiv\bar S(0)\bmod p$ and $S(0)=2G_0$ is a unit there. For fixed $p$ we have $d\to0$ in $\mathbf Z_p$. The unary restricted power series give $N_p(d)\to N_p(0)$ and $M_S(d)\to S(0)$. Substitution proves (1). In the complex embedding, the [quaternionic bound for the same individual unitary normalization](../notes/2026-12-11-quaternionic-amplification-of-the-complex-size-of-the-same-integral-marked-cm-projection.md) gives $X_n=O_\epsilon(n^{-1/3+\epsilon})$; one may apply its same amplifier to this individual packet. Even the uniform bound together with normalization by an additional positive archimedean power would not replace the required local identification. The stated unscaled bound implies $Y_J\to0$ in the complex embedding.

If all but finitely many usual primary groups are infinite, the original signed criterion gives $N_p(0)=0$ at every sufficiently large inert $p$. The integral series then satisfies $v_p(N_p(d))\ge m$. Consequently
$$
 v_p(X_{J!})\ge1+2v_p(J!)\qquad
   (p\hbox{ sufficiently large and inert},\ p\le J-1).
$$
Summing gives at least $(1+o(1))\log(J!)$ in the logarithm of the genuine numerator, counting these rational prime valuations once. Indeed $\sum_{p\le J,\ p\ {\rm inert}}v_p(J!)\log p=(1/2+o(1))J\log J$ by the prime number theorem in the two classes modulo 3 and partial summation; higher prime powers, the floors and finitely many exclusions cost $O(J)+o(J\log J)$. Every studied coefficient is nonzero in characteristic zero at these weights by [the fixed ordinary-19 theorem](../notes/2026-12-11-the-two-actual-unary-curvatures-and-nonzero-individual-first-coefficients-on-simultaneous-inert-weights.md) and the native unit of $M_S(d)$ at any one admissible inert place. This lower bound concerns the same nonzero numbers as (1), and so is compatible with their small complex size through other denominator primes. No bound on the latter follows from convergence at each fixed place.
