# R3312 — Asymptotically all primitive denominator weight at a specified CM order is simple and the other original point has unbounded residual order

**状态：已证明（以文内引用的 sharp higher abc 定理为输入的推论；单列该外部依赖）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-asymptotically-all-primitive-denominator-weight-at-a-specified-cm-order-is-simple-and-the-other-original-point-has-unbounded-residual-order.md)。以下保留全部证明正文。

# Asymptotically all primitive denominator weight at a specified CM order is simple and the other original point has unbounded residual order

Let $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and $\mathcal O=\mathbf Z[\omega]$. Fix independent rational points $P,Q$ on $A$. Write $t=N\mathfrak a$ and $\varphi_K(\mathfrak a)=|(\mathcal O/\mathfrak a)^\times|$ for an integral ideal $\mathfrak a=(\alpha)$. There is a nondecreasing function $H(t)\to\infty$, depending on the points, with the following property. In the sum below use the good places $v\nmid30$ of $K$ for which
$$
  \operatorname{Ann}_{\mathcal O}(\bar P)=\mathfrak a,\qquad
  d_v([\alpha]P)=1,\qquad
             \operatorname{ord}([\alpha]\bar Q)>H(t).
$$
The depth $d_v$ is the integral formal depth, and the last order is the additive order. Uniformly over the ideals as $t\to\infty$,
$$
       \frac12\sum_v\log Nv=\varphi_K(\mathfrak a)\widehat h(P)+o(t).     \tag{1}
$$
Changing generators of $\mathfrak a$ leaves the conditions unchanged. The last order is the additive order of the coset of $\bar Q$ modulo $\mathcal O\bar P$ in $A(k_v)$ once $v$ has residue characteristic prime to $t$.

In particular, fix any finite abelian extension $J/K$. For every sufficiently large $X$, there are $\gg_{P,Q,J}\log X$ distinct rational primes $p\le X$ which split completely in its normal closure over $\mathbf Q$, are good ordinary, and have the original **specified** rational point $P$ locally primitive. These primes can be chosen so that the order of the reduction of the other original point $Q$ modulo $\mathcal O\bar P$ tends to infinity. There is also a single prime-selection family for every sufficiently high dyadic depth. Fix an odd ideal $\mathfrak d\ne\overline{\mathfrak d}$ which includes the odd conductor of $J$ and of its conjugate. With $\mathfrak a=(2^k)\mathfrak d$, the primes in (1) satisfy, for all large $k$,
$$
       v_2(\operatorname{ord}\bar P)=k,\qquad
       p\le\exp(C\,4^k),\qquad p/4^k\longrightarrow\infty.              \tag{2}
$$
The full simple weight is asymptotic to $\frac34\,4^k\varphi_K(\mathfrak d)\widehat h(P)$ at each such $k$, in the normalization of (1). Here the same points $P,Q$ and the same odd modulus are used at every depth.

## Exact primitive support

[Marco Streng, *Divisibility sequences for elliptic curves with complex multiplication* (2008), Theorem 3.21, Lemma 3.23 and the ensuing Möbius computation](https://msp.org/ant/2008/2-2/ant-v2-n2-p04-s.pdf#page=23), give the denominator weight of the primitive part at $\mathfrak a$, with full multiplicities:
$$
 \frac12\sum_{\operatorname{Ann}_{\mathcal O}(\bar P)=\mathfrak a}
              d_v([\alpha]P)\log Nv
        =\varphi_K(\mathfrak a)\widehat h(P)+o(t).                        \tag{3}
$$
Here only good places outside $30$ are included. For sufficiently large $t$ every fixed omitted place has already had its first occurrence. To see the normalizations, ideal-divisor Möbius inversion on the denominator isolates first occurrence; Streng bounds the additional depth at previously occurring places before inversion. The term for each divisor $\mathfrak b$ has main term $N\mathfrak b\,\widehat h(P)$ with prime weights divided by $[K:\mathbf Q]=2$. This normalization follows from $h(x(B))=2\widehat h(B)+O_A(1)$ and the pole order $2d_v(B)$. Inverting $N\mathfrak b$ gives $\varphi_K(\mathfrak a)$. The archimedean error from Streng's Proposition 3.20 is polylogarithmic in $t$ before summing over the $t^{o(1)}$ divisors. The finite local corrections have the same required $o(t)$ bound. First occurrence coincides at a good place with the ideal annihilator, since $\mathcal O$ is principal.

For $B=[\alpha]P$, the [three-coordinate estimate for repeated denominator primes](../notes/2026-12-13-a-uniform-two-point-denominator-gcd-bound-on-the-original-cm-curve-from-the-independently-checked-four-term-height-inequality.md) bounds the contribution of depths at least two by $O(\eta\widehat h(B))+O_{\eta,A,K}(1)$ for every $\eta>0$. Indeed $d\le2(d-1)$ for $d\ge2$. Since $\widehat h(B)=t\widehat h(P)$, the entire loss is $o(t)$, uniformly in the ideal.

The points $P,Q$ are independent over $\mathcal O$. A CM relation over $K$ and its conjugate give two integer relations on $P,Q$ by taking the real and imaginary coefficients, so both CM coefficients vanish. In particular, for each fixed integer $m\ge1$ and fixed nonzero $(c,d)\in\mathcal O^2$, the point $[c]P+[md]Q$ is nontorsion. Apply the [uniform two-point gcd inequality with its finite-rank exceptional-set description](../notes/2026-12-13-a-uniform-two-point-denominator-gcd-bound-on-the-original-cm-curve-from-the-independently-checked-four-term-height-inequality.md) to
$$
                           ([\alpha]P,[m\alpha]Q).
$$
Each exceptional affine CM line $[c]R+[d]S=C$ meets these pairs at only finitely many $\alpha$: two different solutions would annihilate the nontorsion point $[c]P+[md]Q$ by a nonzero CM endomorphism. The same exclusion applies to isolated exceptional points. Thus, letting the tolerance tend to zero for fixed $m$,
$$
                      \mathcal G_K([\alpha]P,[m\alpha]Q)=o_m(t)          \tag{4}
$$
uniformly as $N(\alpha)=t\to\infty$. A good place from (3) at which $[m\alpha]\bar Q=0$ contributes at least its truncated weight to (4). After the removal of repeated depths, that is its entire contribution. For each $j\ge1$ apply (4) with $m=j!$. Outside the removed weight the order of $[\alpha]\bar Q$ exceeds $j$. Choose increasing thresholds $T_j$ so that the lost normalized weight for $m=j!$ is at most $t/j$ for all $t\ge T_j$, and let $H(t)$ increase by one at each threshold. This proves (1).

Outside a fixed finite set of primes one also has $p\nmid\#A(\mathbf F_p)$: the group contains the rational three-torsion and for large $p$ its Hasse interval contains only one multiple of $p$, namely $p$. Since $P$ is rational, its reduction has order prime to $p$, so $p\nmid t$ whenever its annihilator is $\mathfrak a$. The full geometric kernel of $[\alpha]$ has size $t$ at this good prime. Its subgroup $\mathcal O\bar P$ already has size $t$, hence is the entire kernel. This proves the interpretation of the last order in the theorem.

## The rational primes

If $\mathfrak a\ne\overline{\mathfrak a}$, a prime ideal of $K$ in (1) must lie over a split rational prime. At an inert prime the arithmetic Frobenius fixes $\bar P$ and conjugates its CM endomorphisms, so the annihilator is invariant. At a split unramified place the CM Frobenius generator $\psi(v)$ satisfies $\psi(v)-1\in\mathfrak a$. If a fixed ideal $\mathfrak d_0$ divides $\mathfrak a$, the rational prime splits completely in both the desired field $J$ and its conjugate whenever their conductors divide $\mathfrak d_0$. Since $d_v([\alpha]P)=1$, the rational reading $p^{-1}\log_A([\#A(\mathbf F_p)]P)$ is a unit. For this last point take the additive reduction order $r$: both $r$ and $N\mathfrak a$ are prime to $p$, and the change from $[\alpha]P$ to $[N\mathfrak a]P$, then to $[r]P$ and to $[\#A(\mathbf F_p)]P$, preserves formal depth. The endomorphism $[\bar\alpha]$ in the first step has unit differential. Moreover every prime in (1) satisfies $\log p\ll_{P,A}t$ by the height of $x([\alpha]P)$.

Among ideals of norm at most $T$ divisible by a fixed $\mathfrak d_0$, a positive proportion satisfy $\varphi_K(\mathfrak a)/N\mathfrak a\ge c_{\mathfrak d_0}>0$. Indeed their average of $\sum_{\mathfrak l\mid\mathfrak a}1/N\mathfrak l$ is bounded: the primes dividing $\mathfrak d_0$ have bounded contribution, and the remaining part is bounded using the $O_K(Y)$ upper bound for the number of integral ideals of norm at most $Y$ and $\sum_{\mathfrak l}(N\mathfrak l)^{-2}<\infty$. The total number of multiples is asymptotic to a positive constant times $T$ by imaginary quadratic lattice counting. Apply Markov's inequality and $-\log(1-1/N\mathfrak l)\le2/N\mathfrak l$. Conjugation-invariant ideals in this field have the form $(n)$ or $(n)\sqrt{-3}\,\mathcal O$ and contribute $O(\sqrt T)$ more exceptions. Hence $\gg T$ distinct ideals give positive weight in (1) at large $T$. One rational prime accounts for at most two of these ideals, by its two marks. Taking $T$ a sufficiently small constant times $\log X$ gives the stated count; bounded $t$ contributes only finitely many primes, so the quotient order can be taken to tend to infinity.

For (2), the ideals $(2^k)\mathfrak d$ are asymmetric, and $2$ is inert in $K$. The additive exponent of the two-primary part of $\mathcal O/(2^k\mathfrak d)$ is $2^k$. The additive order of the generating point $\bar P$ has that same two-part. Formula (1) gives the asserted weight with $\varphi_K((2^k))=\frac34\,4^k$. Finally the subgroup of $A(\mathbf F_p)$ generated by $\mathcal O\bar P$ and $\bar Q$ has order at least $4^kN\mathfrak d\, H(4^kN\mathfrak d)$. Hasse's bound proves the last limit in (2), uniformly among the retained primes.

Even at exact order $2^k$ the full reduction group can have larger two-primary exponent. The growing order of the coset of $\bar Q$ leaves its odd part unrestricted. In particular (1) does not select the nonidentity Frobenius on the two halves. For a comparison with the distinct question of primitive divisors inert in prescribed quadratic extensions, see [Patrick Ingram, *A quantitative primitive divisor result for points on elliptic curves* (2009), §6](https://jtnb.centre-mersenne.org/item/10.5802/jtnb.691.pdf#page=21).
