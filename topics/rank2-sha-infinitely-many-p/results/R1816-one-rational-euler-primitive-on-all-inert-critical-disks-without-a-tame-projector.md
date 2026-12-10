# R1816 — One rational Euler primitive on all inert critical disks without a tame projector

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-one-rational-euler-primitive-on-all-inert-critical-disks-without-a-tame-projector.md)。以下保留全部证明正文。

# One rational Euler primitive on all inert critical disks without a tame projector

Let $H(T)=\sum h_{2k}T^k/k!$ for the original coefficient-$225$ theta section, and $I=(T\,d/dT)^{-1}$ on series with constant term zero. Take a fixed integer $d>0$ large enough that the positive complex radius $R$ of $H(dT)$ is strictly less than one. Enlarge the fixed finite exceptional set $S$ to include the prime divisors of $d$ and the small primes of the two angular interpolations. For each inert $q\notin S$ put
$$
         V_q f(T)= f(T^{q^2}/q^{q-1}),\qquad
         E_q=1+(q^{-1}+q^{-3})V_q+q^{-4}V_q^2 .
$$
The single rational series considered here is
$$
            F(T)=\left(\prod_{\substack{q\notin S\\ q\ {\rm inert}}}
                               ^{\rm increasing}E_q\right) I^2 H(dT).       \tag{1}
$$
The smaller primes stand on the left in composition; the substitutions for distinct primes need not commute. Each coefficient involves finitely many primes, since a nonidentity term at $q$ multiplies the index by $q^2$ or $q^4$. No angular filter is used at any stage.

For a positive integer $k$ define the fixed positive integer
$$
 D(k)=
    \prod_{\substack{p\notin S\\p\ {\rm split}}}
           p^{\,v_p(k!)+2v_p(k)}
    \prod_{\substack{p\notin S\\p\ {\rm inert}}}
           p^{\lfloor k/(p+1)\rfloor+6{\bf1}_{p\mid k}},
       \qquad c_k=D(k)[T^k]F(T).
$$
At each good split prime all the $c_k$ are integral. At an inert $p\notin S$ the $c_k$ are integral for every $k$ exactly when the usual group $\Sha(E_{225}/\mathbf Q)[p^\infty]$ is infinite. In the finite case their denominator exponents are unbounded. Thus infinitude of finite primary groups along the inert primes is equivalent to the failure of the one rational sequence $(c_k)$ to be integral outside a finite set. Its unscaled analytic series differs from the original second Euler primitive by a function holomorphic on the unit disk after a fixed enlargement of $S$.

## Simultaneous critical estimates

Fix an inert $p$, $s^{p+1}=p$, and measure coefficient valuations after $T=sX$. The [two-step signed returns](../notes/2026-12-10-a-single-rational-heat-germ-with-disjoint-native-and-nonnative-inert-frobenius-spectra.md) show that $H(dsX)$ is integral, and that all coefficients of $E_p I^2H(dT)$ in this coordinate have valuation at least $-6$ in the infinite-primary case. Without any rank hypothesis the coefficient at $k$ has valuation at least $-2v_p(k)-4$: the local operator uses only the indices $k,k/p^2,k/p^4$, has coefficient denominators at most $p^4$, and preserves the critical radius.

A term from a product of operators at primes different from $p$ has a $p$-unit coefficient and takes the form $f(T)\mapsto f(aT^M)$ with $a$ a $p$-unit. Relative to the valuation at the source index $j$, this adds $(M-1)j/(p+1)$ at the output index $Mj$. The coefficient multiplying this substitution is $p$-integral, which suffices even when the sum $q^{-1}+q^{-3}$ is not a unit. If $M$ contains a nonidentity factor from a prime $q>p$, it is at least $q^2$ and the added amount is at least $j$. This pays the loss $2v_p(j)$ of $I^2H(dT)$, since $j\ge2v_p(j)$. Consequently every nonidentity inner term, over primes greater than $p$, is already integral on the $p$-critical disk. Applying $E_p$ to those terms costs at most four powers of $p$. The identity inner term is covered by the signed return. Every outer factor, at $q<p$, preserves any resulting lower bound. If $p\nmid k$ then the nonidentity part of $E_p$ cannot occur, and the input index also has valuation zero. In the infinite-primary case the coefficient at every $k$ therefore has valuation at least $-6{\bf1}_{p\mid k}$ after scaling. Since the coefficient in $T$ is rational, taking the floor of $k/(p+1)$ gives the stated integer correction.

Suppose now the usual $p$-primary group is finite and take $k=((p+1)/2)p^{2h}$. No inner $q>p$ can occur at these indices. With the identity outer term the coefficient of $E_p I^2H(dT)$ has valuation $-2h+O_p(1)$ by the native $+p^2$ term of the signed return. Every nonidentity outer term has $M>1$ dividing $(p+1)/2$ and its source index is $j=k/M$. There are finitely many choices independent of $h$. The added $(M-1)j/(p+1)$ grows exponentially in $h$, whereas the unconditional loss on the source coefficient is at most $2v_p(j)+4$. Thus none of those terms changes the leading valuation for large $h$. In $c_k$ the floor changes this valuation by less than one and the radical correction adds six. The remaining valuations tend to minus infinity.

At a split prime no local operator appears in (1). Its unit moments give $v_p(h_{2j})\ge0$, and all substitution coefficients are $p$-integral. An input at $j\mid k$ costs at most $v_p(j!)+2v_p(j)$, bounded by $v_p(k!)+2v_p(k)$. This proves the split assertion and the all-prime equivalence.

## The complex error and the size of the integer scale

For each fixed $0<r_0<1$, the terms of (1) other than the identity are holomorphic on $|T|\le r_0$ when the omitted small primes are chosen so that $q^{1-q}<R$ for all retained $q$. Indeed every argument after the first nonidentity substitution has absolute value at most $q^{1-q}r_0^{q^2}$, with all later substitutions further contracting on the unit disk. To bound the sum uniformly, expand into words. If $M=\prod q^{2a_q}$ with $a_q\in\{1,2\}$, the word is unique, all its scalar multipliers have absolute value at most one for $q>2$, and its argument has absolute value at most $r_0^M$. The input vanishes to positive order; all nonidentity arguments stay in a fixed smaller disk of convergence, so the sum over $M>1$ is absolutely locally uniform. Hence $F-I^2H(dT)$ is holomorphic for $|T|<1$. This comparison uses the genuine coefficients and the positive real constants in $V_q$.

The size of $D(k)$ relative to the factorial has a fixed linear rate,
$$
 \log D(k)=\log(k!)
      +k\sum_{\substack{p\notin S\\p\ {\rm inert}}}
                      \left(\frac1{p+1}-\frac1{p-1}\right)\log p
      -k\sum_{p\in S}\frac{\log p}{p-1}
      +O_S(\sqrt k\log^2(2k)).
$$
The two radical contributions are $O(\log(2k))$. The remaining estimate is the floor comparison with Legendre's formula in [the ordinary denominator calculation](../notes/2026-12-10-the-exact-ordinary-common-denominator-of-the-first-euler-primitive-of-the-integerized-squared-hermite-sequence.md), restricted to the inert primes. This estimate and the analytic comparison describe the size of the fixed object. They do not establish which inert primes have an unbounded denominator.
