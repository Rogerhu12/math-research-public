# R2309 — Linear weight precision for the entire two-type band and a sharp sampling bound

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-linear-weight-precision-for-the-entire-two-type-band-and-a-sharp-sampling-bound.md)。以下保留全部证明正文。

# Linear weight precision for the entire two-type band and a sharp sampling bound

Let $C=s_{225}$ and $V=a_{5625}/a_{5625}(0)$ be the two actual sections on the original additive coordinate. Use a fixed positive integer $D$ clearing both sets of Hurwitz denominators and put
$$
                c_n=D C^{(n)}(0),\qquad v_n=D V^{(n)}(0).
$$
The fixed exclusions in the [two-type positive-weight comparison](../notes/2026-12-12-a-positive-holder-quotient-of-original-weights-for-both-usual-primary-sets-and-two-weight-recovery-of-the-central-order.md) include the primes dividing $D$. Let $\chi=\chi_{-3}$, $e_a=a-\chi(a)$, and for a retained prime let $F_p(T)$ be the integral principal series for the ratio, with $F_p(0)=0$. Put $t_p=v_p(F_p'(0))$ with infinity allowed. The whole usual $\Sha(E_{225}/\mathbf Q)[p^\infty]$ is finite exactly when $t_p$ is finite.

**Theorem.** For every sufficiently large integer $X$ and **every** integer $M\ge1$, there is an explicit sum $S_{X,M}$ of nonnegative rational squares such that
$$
           \boxed{\quad \operatorname{den}(S_{X,M})^{1/2}
                           =\prod_{X<p\le2X}p^{(M-t_p)_+} .\quad}   \tag{1}
$$
Its inputs are integral derivatives $c_n,v_n$ and elementary integer coefficients. The maximum weight is at most
$$
                   (2X+1)M\left(1+O(1/X)\right)                    \tag{2}
$$
uniformly at unbounded depth. Only $O(XM)$ derivatives are used. In particular the sample window has **linear** size in the number of digits, even when the first coefficient valuation is much larger than the prime. For $M+1<X$ the weights at $a$ are exactly
$$
                       e_a,2e_a,\ldots,M e_a .
$$
This is a joint interpolation statement. The [single-weight construction](../notes/2026-12-12-an-exact-dyadic-denominator-from-positive-original-theta-derivatives-at-the-minimum-two-type-weights.md) needs the weight $e_pp^{M-1}$ for its full depth. We also show that the largest weight here is optimal to relative error $O(1/X)$ among determinations from arbitrary integral series by positive principal samples, and exactly optimal below $M+1<X$.

## The elementary window

For integers $l\ge1$ write $b(l)=\lceil l/(X-1)\rceil$. Choose $L$ least with
$$
        L-\lfloor\log_X(L+b(L))\rfloor\ge M,\qquad
        B=b(L),\qquad H=\operatorname{lcm}(1,\ldots,B+L-1).
$$
The expression on the left starts at one and increases by zero or one, so equality holds. Existence follows from logarithmic growth of the subtracted term. Since $\lfloor\log_X(L+B)\rfloor\le 2L/(X-1)$ by $X^k\ge1+k(X-1)$, we have $L\le M(1+2/(X-3))$ and $B-1<L/(X-1)$. This gives (2) for the window $\mathcal R=\{B,\ldots,B+L-1\}$. When $M+1<X$ we have $L=M$, $B=1$.

Put $\eta=\sum_{i=B}^{B+L-1}1/i$. Define rational numbers $d_h$ by
$$
             (1+Z)^{-B}\big(\eta+\log(1+Z)\big)=\sum_{h\ge0} d_h Z^h.
$$
We have $d_L=0$. Indeed the coefficient of the logarithmic part is the negative derivative with respect to $B$ of $(-1)^L\binom{B+L-1}{L}$, which cancels the constant part. Thus with integer $w_r$ we may write
$$
             W(Y)=H Y^B\sum_{h=0}^{L-1}d_h(Y-1)^h
                            =\sum_{r\in\mathcal R}w_r Y^r.          \tag{3}
$$
The integrality follows because $H$ clears both the harmonic sum and the logarithm coefficients in this range. The constant $\eta$ will be removed by the zero mass. This saves one positive sample even in the shifted window.

## The simultaneous precision statement

For each prime $X<p\le2X$ write $h_p=v_p(H)$ and $q_n=c_n/v_n$ at the principal multiples. Then
$$
    \sum_{r\in\mathcal R} w_r q_{r e_p}
           \equiv H (\log u_p^{e_p})F_p'(0)\pmod {p^{h_p+M+1}} .    \tag{4}
$$
Here $u_p=1+p$ in the ordinary coordinate and $u_p=(1+p\sqrt{-3})/(1-p\sqrt{-3})$ in the inert coordinate, so $v_p(\log u_p^{e_p})=1$. At an inert prime the congruence is taken in the unramified coefficient ring. In particular the left side is rational with valuation $h_p+1+t_p$ when $t_p<M$ and at least $h_p+1+M$ otherwise.

In fact the principal interpolation of the positive-weight comparison gives
$$
 q_{r e_p}=F_p(u_p^{r e_p}-1)
 \begin{cases}
    1+O(p^{r e_p})&\text{ordinary},\\
    1&\text{inert}.
 \end{cases}
$$
Since $F_p(0)=0$, the error from (3) is divisible by $p^{1+B(X-1)}$, which suffices because $B(X-1)\ge L\ge M+h_p$. This is the reason for shifting the window at large depths.

To interpolate, write $F_p(T)=\sum_{i\ge0} f_i T^i$ with integral coefficients. Equivalently use the bounded functional $\mu$ on continuous functions on $\mathbf Z_p$ that sends $\binom{x}{i}$ to $f_i$ in Mahler expansion. Then $\mu(1)=0$, $\mu(x)=F_p'(0)$, and $\mu((1+T)^x)=F_p(T)$ for $v_pT>0$. For $Y=(u_p^{e_p})^x$, the omitted terms in $W(Y)/H$ relative to $\eta+\log Y$ start at $h=L+1$. Each has valuation at least
$$
      h-\max\{h_p,\lfloor\log_p h\rfloor\}
      \ \ge\ L+1-\lfloor\log_X(L+B)\rfloor=M+1.
$$
Indeed the bound for $d_h$ follows by the product expansion with integral binomial coefficients, and $h-\lfloor\log_p h\rfloor$ is nondecreasing. Applying the bounded functional to this uniform estimate proves (4). The same proof needs no assumption about lower bounds for the first coefficient.

## An integral expression on every integer of the band

For integers $X<a\le2X$ prime to six define
$$
 \begin{aligned}
    h(a)&=\max\{s\ge0:a^s\le B+L-1\},\\
    b_a(r)&=\frac{1-\chi(a)}2
       \sum_{i\ge1}\left(
            \left\lfloor\frac{(a+1)r}{a^i}\right\rfloor
                -\left\lfloor\frac{a r}{a^i}\right\rfloor\right),\\
    m_a&=M+1+h(a)+\sum_{r\in\mathcal R} b_a(r),\\
    A_a&=\sum_{r\in\mathcal R} w_r\, c_{r e_a}
                       \prod_{s\in\mathcal R,\ s\ne r} v_{s e_a}.
 \end{aligned}
$$
In particular $A_a$ is an integer even on the composite indices, with no division by a potentially vanishing reference. For $a=p$ prime one has $h(a)=h_p$ and
$$
                 v_p(v_{r e_p})=b_p(r).
$$
For ordinary reduction this is the unit reference. In inert reduction the [inert factorial computation](../notes/2026-12-12-an-exact-dyadic-denominator-from-positive-original-theta-derivatives-at-the-minimum-two-type-weights.md) gives
$$
 v_p(((p+1)r)!)-r-v_p(r!)
       =v_p(((p+1)r)!)-v_p((pr)!),
$$
which equals the floor sum without any restriction on carries. Thus the factors used to remove the ratios in (4) are paid for exactly.

Set
$$
  S_{X,M}=\sum_{\substack{X<a\le2X\\(a,6)=1}}
         \left(A_a\left(\frac{(a-1)!}{a}\right)^{m_a}\right)^2.    \tag{5}
$$
Every composite term is integral by divisibility of $(a-1)!$ by $a$ for composite $a>4$. Each prime term has denominator supported only at that prime. By (4) its reduced denominator is exactly $p^{2(M-t_p)_+}$. Addition cannot change the pole of the unique term having it, proving (1). One can also sum the unsquared expressions to obtain the square root of the denominator directly.

## A lower bound that allows arbitrary processing of the samples

Suppose one is given principal samples of an unknown integral series of zero constant, even with Euler multipliers known, and must determine $(M-v_p F'(0))_+$. For a given finite set $\mathcal A$ of distinct positive indices $r$, put $\alpha_r=u_p^{r e_p}-1$. The polynomial
$$
                      T\prod_{r\in\mathcal A}(T-\alpha_r)
$$
is integral over the local coefficient ring, vanishes at the sample arguments, and has first coefficient of valuation $\sum_{r\in\mathcal A}(1+v_p r)$. Consequently one needs
$$
       \sum_{r\in\mathcal A}(1+v_p r)\ \ge\ M,\qquad
       R+v_p(R!)\ge M\quad\text{for } R=\max\mathcal A.            \tag{6}
$$
This can be tested against the series $T^2$ and its sum with the polynomial, so even nonvanishing of the series is harmless. The bound also applies to adaptive samples along the branch for $T^2$. It concerns unrestricted integral series in the indicated coefficient ring. Extra global relations of the specific theta derivatives are outside that lower-bound model.

Thus $R\ge(1-1/p)M$, and $R\ge M$ for $M<p$ since any smaller $R$ would have $v_p(R!)=0$. The window in (3) has the asserted uniform relative optimality for this model. For the arithmetic problem, as $M$ varies, the prime support of (1) is exactly the set of finite whole usual primaries in the band. To obtain infinitude it remains to prove that (5) is nonintegral at some depth in unbounded bands.
