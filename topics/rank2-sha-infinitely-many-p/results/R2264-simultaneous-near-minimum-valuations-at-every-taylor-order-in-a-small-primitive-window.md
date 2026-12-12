# R2264 — Simultaneous near-minimum valuations at every Taylor order in a small primitive window

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-simultaneous-near-minimum-valuations-at-every-taylor-order-in-a-small-primitive-window.md)。以下保留全部证明正文。

# Simultaneous near-minimum valuations at every Taylor order in a small primitive window

Use the full original ratios $q_n$ of $s_{225}$ and $a_{5625}/a_{5625}(0)$. A mass-one multiplier on the positive samples has the form $W(n)=\sum_j h_j b_j^n$ with rational bases that are units at the places under consideration, weights integral there and $\sum_j h_j=1$. This multiplier preserves the order of the actual principal center and its first derivative. The [signed logarithmic projector](../notes/2026-12-12-an-exterior-denominator-free-logarithmic-projector-and-the-projective-height-cost-of-multiple-native-zeros.md) and its divisibility statement apply to the resulting window.

Let $\mathcal T_m$ be the retained ordinary and inert primes up to $m$, including the simple witness $19$ for large $m$. Use one of the positive-proportion scales $N=lN_0$ from the [prime-rescaled window](../notes/2026-12-12-prime-rescaling-of-the-actual-windows-and-a-critical-height-upper-bound-for-mass-one-tests.md), for either the factorial or the lcm choice of $N_0$. Write $k_p=1+v_p N$. Choose any integer $T\ge m$. There is a single multiplier $W(n)=\sum_{j=0}^{T}h_j A^{jn}$, where
$$
                  A=1+\prod_{p\in\mathcal T_m}p,\qquad \sum_{j=0}^T h_j=1 ,
$$
with all $h_j$ rational and integral at the test primes, having both of the following properties.

* For every $p\in\mathcal T_m$ write $f_p(z)=F_p(\exp(z\log u_p)-1)$ for the genuine principal ratio and $d_p=\operatorname{ord}_0f_p$. For every $d_p\le t\le T$ the coefficient of $z^t$ in $f_p(z)\sum_j h_j\exp(jz\log A)$ is nonzero. Its valuation lies between the minimum attainable by any allowed local mass-one exponential multiplier and that minimum plus $\lceil\log_p(2T)\rceil$. The original leading coefficient of $f_p$ is preserved exactly.
* The primitive rational vector of $W(aN)q_{aN}$, $1\le a\le m$, has absolute logarithmic projective height at most
$$
 m\sum_{p\in\mathcal T_m}k_p\log p+
 O\left(m^{3/2}\sqrt{\log(2m)}+m+\pi(m)\log(2T)\right).
 \tag{1}
$$
The implied constant is independent of $T$. In particular prescribing all orders up to $T=m+1$ costs only $O(m)$ beyond the earlier interpolation estimate. Even $\log T=O(\sqrt m(\log m)^{3/2})$ stays within its displayed error.

The construction uses the original values $q_{aN}$ in every integer row. The quantified Taylor statement refers to the same multiplier that realizes (1). At an inert place the interpolation at the positive weights is exact, and at an ordinary place the usual factor is a unit equal to one modulo $p^{aN}$. Since $A\equiv1\bmod p$, no tame-coordinate identification for $A$ is needed.

## The minimum in an integral family of translations

Fix a test prime and suppress its subscript. Write $f(z)=\sum_{i\ge d}c_i z^i$ and $L=\log A$, so $v_p L=1$. For $t\ge d$ consider the nonzero polynomial
$$
 P_t(X)=[z^t]f(z)\exp(XLz)
       =\sum_{i=d}^t c_i\frac{L^{t-i}}{(t-i)!}X^{t-i}.
 \tag{2}
$$
It has degree $s=t-d$. Define
$$
            g_t=\min_{0\le a\le s}v_p(P_t(a)),\qquad
            \lambda_t=\min_{d\le i\le t}
                           \{v_p(c_i)+(t-i)-v_p((t-i)!)\}.
$$
Then
$$
        \min_{x\in\mathbf Z_p}v_p(P_t(x))=g_t,\qquad
                 \lambda_t\le g_t\le\lambda_t+v_p(s!).
 \tag{3}
$$
Indeed the Newton coefficients of $p^{-g_t}P_t$ in the basis $\binom{X}{j}$ are the forward differences of its first $s+1$ values and are integral. These binomial polynomials are integer-valued on $\mathbf Z_p$. Multiplication by $s!$ clears their monomial denominators, giving the upper bound in (3). All valuations are integral in the unramified field of the marking.

Any rational $p$-unit base on the given residue progression induces the translation parameter $x=\log\langle b_j\rangle/L\in\mathbf Z_p$, where the residual power is one on the window. The same applies to a local $\mathbf Z_p^\times$-base after taking its principal part. Every integral weighted sum has $t$th coefficient of valuation at least $g_t$. The single mass-one base $A^a$ for an integer $0\le a\le s$ attaining the minimum realizes it. Thus $g_t$ is the actual minimum and supplies a lower bound for corrections even when they have mass zero.

For a bound in terms of the genuine first sample, let $b=v_p(q_{p-\chi_{-3}(p)})$. The [high moment bound](../notes/2026-12-12-almost-periodic-support-of-the-original-taylor-moments-and-an-effective-upper-bound-on-a-missing-interval.md) provides $d\le i\le b$ with $v_p(c_i)\le b$. At all retained places satisfying that bound and $t\ge b$,
$$
 g_t\le t+(b-i)+v_p\left(\frac{(t-d)!}{(t-i)!}\right)
     \le t+(b-i)+\frac{i-d}{p-1}+\log_p(2t).
 \tag{4}
$$
The last inequality counts multiples of each power of $p$ among $i-d$ consecutive integers. Empty intervals cause no loss. The first equality in (3) applies without any estimate on $b$, including at the fixed witness.

## One mass-one choice for all orders

At this $p$ take $H_p=\lceil\log_p(2T)\rceil+1$. Choose residues $h_1,\ldots,h_T$ independently and uniformly modulo $p^{H_p}$ and put $h_0=1-\sum_{j\ge1}h_j$. For a fixed $t$ divide the coefficient $\sum h_jP_t(j)$ by $p^{g_t}$. At least one of its available coefficients is a unit. If all the normalized values $P_t(j)/p^{g_t}$ have the same residue, that residue is nonzero and the sum is a unit for every choice. Otherwise some difference from the $j=0$ value is a unit. Keeping every other coordinate fixed, there is at most one residue of that free coordinate modulo $p^{H_p}$ for which the normalized sum vanishes modulo $p^{H_p}$. This counting bound also holds in the unramified coefficient extension. The union over at most $T$ orders has probability at most $Tp^{-H_p}<1$. Choose one successful tuple at every prime and combine the tuples by the Chinese remainder theorem. This gives integer coefficients of a polynomial $W_0(U)$ with $W_0(1)=1$.

For every $d_p\le t\le T$ the valuation obtained is between $g_{p,t}$ and $g_{p,t}+H_p-1$. Every coefficient change divisible by $p^{H_p}$ keeps this entire list of valuations by (3), independently of $t$. In particular preserving all the valuations costs $H_p$ digits.

## Realizing small integer samples with the same calibration

At each prime use the Gauss valuation $\nu_{p,k_p}$ of the true ratio on the circle of index $k_p$, as in the prime-rescaled window. Set $G_0=\prod_{p\in\mathcal T_m}p^{\nu_{p,k_p}}$ and $z_a=q_{aN}/G_0$. Its local valuation is the nonnegative integer $\Delta_{p,a}$ of that calculation. Write $U_a=A^{aN}$ for $0\le a\le m$. At each prime, $W_0(U_a)$ is a unit congruent to one modulo $p$. Choose integers $y_a>0$ for $1\le a\le m$ in the simultaneous classes
$$
 y_a\equiv z_a W_0(U_a)
       \pmod {p^{H_p+mk_p+v_p(m!)+\Delta_{p,a}}}
                  \qquad(p\in\mathcal T_m).
 \tag{5}
$$
Each may be taken no larger than the product of its moduli. The numbers $y_a/z_a-W_0(U_a)$ are divisible at $p$ by $p^{H_p+mk_p+v_p(m!)}$. Adjoin the value zero at $a=0$ and interpolate these $m+1$ rational differences by a polynomial $V(U)$ of degree at most $m$ on the distinct nodes $U_a$. Its coefficients belong to $p^{H_p}\mathbf Z_p$ at every test place. Indeed
$$
 v_p\left(\prod_{b\ne a}(U_a-U_b)\right)
           =mk_p+v_p(a!(m-a)!)\le mk_p+v_p(m!)
$$
by the exact unit-power valuation, and the numerator of each Lagrange cardinal polynomial is integral. The row at zero gives $V(1)=0$. Taking $W(n)=W_0(A^n)+V(A^n)$ yields rational weights integral at all test places and mass one. On the full window $W(aN)q_{aN}=G_0 y_a$. The preservation just proved applies to the monomial coefficients of $V$ because every such monomial is one of the integral translations in (2).

The primitive projective height is bounded by $\log\max_a y_a$. In (5) the largest row contribution from $\sum_p\Delta_{p,a}\log p$ is $O(m^{3/2}\sqrt{\log(2m)})$ on the positive proportion of scales in the prime-rescaling theorem. The row factorial term summed over $p$ is at most $\log(m!)$. The additional cost satisfies
$$
    \sum_{p\in\mathcal T_m}H_p\log p
        \le 2\sum_{p\in\mathcal T_m}\log p+
                     |\mathcal T_m|\log(2T)=O(m+\pi(m)\log(2T)).
$$
This proves (1).

As a consequence, for this one multiplier every [reciprocal Hankel determinant](../notes/2026-12-12-a-reciprocal-hankel-determinant-of-the-original-weights-and-the-exact-contribution-of-a-multiple-center.md) built from $W(n)q_n$ with $d_p\le D<T$ has the exact deep-scale slope $(d_p-1)(D+1-d_p)$ at the indicated prime. Here the polynomial $W_0+V$ is fixed before the new common scales are deepened. Its native germ has a nonzero coefficient at $D+1$ by construction. Formula (1) concerns the forward integer window used in (5). Filling these Taylor orders is therefore compatible with the critical leading height constant one in the factorial window. A strict saving in that constant, which would imply infinitely many finite usual primary groups by the signed test, remains open.
