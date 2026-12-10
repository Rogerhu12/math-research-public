# R1614 — Exact inert factorial content and the collective cost of the reference

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-exact-inert-factorial-content-of-the-original-theta-jets-and-the-collective-cost-of-the-six-step-reference.md)。以下保留全部证明正文。

# The exact inert factorial content of the original theta jets and the collective cost of the six-step reference

Write $h_n=D^nC(0)$ for the Néron derivatives of the fixed degree-90 section $C=\sigma^{90}P_{225}(x^3)$ on $y^2=x^3+1$. They are rational integers by [the integral sigma estimate](../notes/2026-12-10-a-rational-matrix-for-both-reductions-and-the-growth-of-its-arithmetic-rows.md) together with Ônishi's integrality theorem and $x\sigma^2=(\sigma')^2-\sigma\sigma''$. In particular $h_6=35\cdot6!$. Fix a finite set $S$ containing the exceptions to the original ordinary and inert interpolation formulas and all primes at most 13. Localization and gcd below always disregard $S$. Write $\chi(q)=1$ or $-1$ according as $q$ splits or is inert in $\mathbf Q(\sqrt{-3})$.

Define an explicit integer depending only on the index,
$$
 m_q(n)=\left\lfloor\frac{n}{q+1}\right\rfloor,\qquad
 D(n)=\prod_{\substack{q\notin S\\ \chi(q)=-1}}
        q^{\,v_q(n!/(q m_q(n))!)},\qquad v_n=h_n/D(n).               \tag{1}
$$
The product is finite. We give the integral proof, the exact common content after deleting arbitrarily long prefixes, and a uniform bound for the cost of restoring the factor at the shift by six.

## Every inert residue class of the fixed section

For an inert $q\notin S$ put $Q=q+1$. The [corrected unary sigma expansion](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md) gives a curvature scalar $c_q$ of valuation $-1$ and
$$
 W_i=[z^i]\exp(-c_qz^Q)C(z),\qquad
                  v_q(W_i)\ge-\lfloor i/(5(q-1))\rfloor .
$$
For every $0\le r<Q$ form
$$
 M_{q,r}(X)=\sum_{l\ge0}(X)_l c_q^{-l}W_{r+Ql},\qquad
 (X)_l=X(X-1)\cdots(X-l+1).
$$
This restricted power series is integral with reduction the constant $W_r$. In fact, for $l\ge1$ the coefficients of the summand have valuation at least $l-\lfloor(r+Ql)/(5(q-1))\rfloor$, which is positive and tends to infinity. Also $W_r=h_r/r!$ is integral by the bound with $i=r$. Coefficient comparison after multiplication by $\exp(c_qz^Q)$ gives
$$
 h_{Qm+r}=(Qm+r)!\,c_q^m M_{q,r}(m)/m!,\qquad
      v_q(v_{Qm+r})=v_q M_{q,r}(m) .                                \tag{2}
$$
The valuation identity uses $v_q((qm)!)=m+v_q(m!)$. All $v_n$ are therefore integers. If $r<q$ and $q\nmid h_r$, (2) identifies the full $q$-part of $h_{Qm+r}$ with the $q$-part of $D(Qm+r)$ at every $m\ge0$. In particular this is unconditional for $r=6$ at every retained inert prime.

For reference, with $c_S=\sum_{\chi(q)=-1,\ q\notin S}\log(q)/(q^2-1)$, the explicit factor in (1) satisfies
$$
                         \log D(n)=c_S n+O(\sqrt n\log(2n)).          \tag{3}
$$
For $q\le\sqrt n$ apply Legendre's digit formula separately at $n$ and $qm_q(n)$: their difference is $n/(q^2-1)+O(1+\log(n+1)/\log q)$. The rounding error in $(n-qm_q(n))/(q-1)$ is bounded. For $q>\sqrt n$, the exponent is $\lfloor n/q\rfloor-\lfloor n/(q+1)\rfloor$. If it is one, some $i\le\sqrt n$ satisfies $q=\lfloor n/i\rfloor$. There are at most $\sqrt n$ such primes. The omitted tail of $c_Sn$ is $O(\sqrt n\log(2n))$ even on summing over all integers.

## Exact content on an infinite stride and a two-value unit ideal

Fix integers $N\ge1$ and $a\ge0$ such that some $h_{Nj+a}$ is nonzero. For any $J\ge0$,
$$
                  (v_{Nj+a}:j\ge J)=(v_{Nj+a}:j\ge0)
                        \quad\hbox{in }\mathbf Z[1/S].               \tag{4}
$$
Indeed, for each inert $q$ and each fixed nonzero value on the right, write $Nj+a=Qm+r$. Increase $j$ along a progression keeping $r$ fixed and taking $m'\to m$ $q$-adically. Continuity in (2) recurs the exact valuation. At a split $q$ put $\alpha=\pi/\bar\pi$ and retain the true Euler scalar $\kappa$, unit Igusa period $\Omega$ and unit-ball measure $\nu$. At positive $n$ the unit moment is $(1-\kappa\alpha^n)\Omega^nh_n$, where both factors multiplying $h_n$ are units. Increase the index $j$ along a progression with $Nj'+a\equiv Nj+a\bmod(q-1)q^l$ and $l\to\infty$. On units the powers then converge uniformly to $x^{Nj+a}$, recurring the valuation of the chosen nonzero moment. The $n=0$ value is zero and does not affect any gcd. Since (1) has no split factors, this proves (4).

For $a=6$ the ideal in (4) is the unit ideal for **every** $N,J$, since the value at $j=0$ is $35\cdot6!$ and its prime factors lie in $S$. One can obtain this ideal with two actual values. Choose $j_0\ge J$ such that $A=v_{Nj_0+6}\ne0$. For all $q\mid A$ outside $S$ require
$$
                  j_1\equiv0\pmod{(q-\chi(q))/\gcd(N,q-\chi(q))}.    \tag{5}
$$
At inert $q$ the index $Nj_1+6$ has residue six modulo $q+1$, so (2) gives a unit. At split $q$ its original unit moment reduces to the unit sixth moment. Thus $A$ and $v_{Nj_1+6}$ are coprime outside $S$. To ensure the second value itself is nonzero one can impose the same condition at any further fixed good split prime. Take $j_1\ge J$ any multiple meeting these finite conditions. This proves a joint denominator ideal statement for the true sixth-derivative reference, without a bound on the Archimedean size of its Bézout coefficients.

There is also an exact asymptotic for the unnormalized tail gcd on the native progression. If $6\mid N$ let $g_N(J)$ be the positive gcd of $h_{Nj}$ for $j\ge J$, with its $S$-parts removed. Then
$$
                      \lim_{J\to\infty}\frac{\log g_N(J)}{NJ}=c_S.   \tag{6}
$$
Take a fixed positive multiple $a$ of $N$ with $h_a\ne0$, which exists by the [complex order on every fixed progression](../notes/2026-12-10-a-rational-matrix-for-both-reductions-and-the-growth-of-its-arithmetic-rows.md). Split contributions are constant in $J$ by recurrence of valuations above, and are supported on the prime factors of $h_a$. For each fixed inert $q$, (1) gives the lower bound $\liminf_J v_q(g_N(J))/(NJ)\ge1/(q^2-1)$ by Legendre's estimate, uniformly as the index tends to infinity. For the upper bound at any of the finitely many $q\le a+N$ or $q\mid h_a$, write $a=Qm_0+r$ and choose $m$ in a fixed congruence class modulo $Nq^l$ through $m_0$. Continuity keeps the residual valuation fixed for sufficiently large fixed $l$, while $n=Qm+r$ may be chosen between $NJ$ and $NJ+O_{N,q}(1)$.

For all other inert $q$, choose $m$ a multiple of $N$ so that $n=a+(q+1)m$ is the first such index at least $X=NJ$ (take $X>a$). The residual is a unit by (2), and $n<X+N(q+1)$. If $q>2\sqrt X$ and $J$ is sufficiently large depending on $a,N$, then $m+a<q$. The interval $(qm,n]$ contains no multiple of $q$ and the valuation is zero. At $q\le2\sqrt X$ the resulting bound for the gcd exponent is $X/(q^2-1)+O_N(1+\log(2X)/\log q)$. The total error in this upper bound is $o_N(X)$. For the lower bound sum the fixed-prime liminf over any finite set of retained inert primes and then enlarge the set. This proves (6).

## Restoring six steps costs only logarithmically in the stride

For $N\ge1$ and $m\ge1$, let $L_{N,m}$ be the least common multiple of the absolute numerators and denominators, in lowest terms, of
$$
                      D(Nj+6)/D(Nj),\qquad 1\le j\le2m .
$$
There is an absolute constant $C$ with
$$
          \limsup_{m\to\infty}\frac{\log L_{N,m}}m\le C\log(2N).     \tag{7}
$$
The limit is taken for each fixed $N$, with the constant uniform in $N$. For every retained inert $q$, the exponent difference from (1) is exactly
$$
 v_q((n+1)\cdots(n+6))
    -\sum_{\substack{1\le s\le6\\q+1\mid n+s}}(1+v_q(n+s)).
$$
There is at most one summand in this sum. The first term includes $v_q(n+s)$ at its index. Thus a denominator is squarefree, supported at primes with $q+1\mid n+s$ for some $s$, and the numerator divides $(n+1)\cdots(n+6)$. The maximum exponent in the lcm at any $q\le m$ is bounded by $\lfloor\log(2Nm+6)/\log q\rfloor$ for all large $m$ with fixed $N$. These primes contribute $O(m)+o_N(m)$ by the Chebyshev estimate and the $o_N(m)$ contribution of prime powers of exponent at least two.

Above $m$ all exponents are at most one for sufficiently large $m$. A contributing $q$ must satisfy
$$
                l(q+\epsilon)=Nj+s,\quad
        1\le s\le6,\quad\epsilon\in\{0,1\},\quad 1\le l\le3N .
$$
Write $g=\gcd(l,N)$. It divides $s$. For fixed $l,s,\epsilon$ the prime is in a single class modulo $N/g$ and is at most $(2Nm+6)/l$. A nonunit class contributes nothing for large $m$. For a unit class the prime number theorem in this fixed progression bounds its total logarithmic weight divided by $m$, in the limsup, by $2N/(l\varphi(N/g))$. Summing is legitimate since $N$ is fixed before the limsup. For each $g\mid s$, $g\mid N$, the resulting sum is bounded by an absolute constant times
$$
 \frac{M}{\varphi(M)}
       \sum_{\substack{1\le t\le3M\\(t,M)=1}}\frac1t,\qquad M=N/g.
$$
This is $O(\log(2M))$ uniformly. To see this take $\delta=1/\log(3M)$ and bound the sum by $e\zeta(1+\delta)\prod_{\ell\mid M}(1-\ell^{-1-\delta})$. The ratio of the product to $\varphi(M)/M$ is at most $\exp(\delta\sum_{\ell\mid M}\log(\ell)/(\ell-1))\le\exp(\delta\log M)$. There are only a fixed number of choices of $s,\epsilon$ and $g\mid s$. This proves (7).

For the actual numerical ratio $h_{Nj}/h_{Nj+6}$ the remaining factor after extracting $v_{Nj}/v_{Nj+6}$ is the reciprocal of the ratio in (7). In an $m$-row determinant with all used sums $j$ in $[1,2m]$, clearing this known multiplier in either direction entrywise costs at most $m\log L_{N,m}=O(m^2\log(2N))+o_N(m^2)$. This concerns the common denominator cost of the multipliers, not equality of the two determinants up to a scalar. Equations (4) and (5) remove all common prime factors from the residual reference sequence outside $S$. They do not yet provide a simultaneous change of basis in a single Hankel determinant with small coefficients, or an upper bound on all the individual residual denominators. The usual-primary infinitude question remains open.
