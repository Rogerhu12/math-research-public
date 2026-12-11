# R1817 — Four small CM multipliers and one bounded generator with all study factors admissible

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-four-small-cm-multipliers-and-one-bounded-generator-with-all-study-factors-admissible.md)。以下保留全部证明正文。

# Four small CM multipliers and one bounded generator with all study factors admissible

Let $K=\mathbf Q(\omega)$ with $\omega^2+\omega+1=0$, $E:y^2=x^3+225$ and $1/5<\eta<1/4$. Put
$$
       (a_1,a_2,a_3,a_4)=(1-\omega,\,2,\,3+\omega,\,3+\bar\omega),
       \qquad
       \mathcal A=\left\{\prod a_i^{e_i}:e_i\ge0,\quad
                                   1\le \sum e_i\le4\right\}.
$$
There are $\gg_\eta X/(\log X)^2$ rational primes $X<q\le2X$ with all of the following properties.

* One has $q\equiv7\bmod36$. The integer $m=(q-1)/6$ is squarefree, has at most four prime factors, and each is at least $X^\eta$.
* At every $p\mid m$ one has $p\nmid\#E(\mathbf F_q)$.
* For **either** choice of $\lambda$ of norm $q$, the residues of $a_i$ generate $G_\lambda=(\mathcal O_K/\lambda)^\times/\mu_6$. A single member of $\mathcal A$ generates it. For the conjugate ideal one can take the conjugate member of the same list.

In particular there is a **fixed** CM endomorphism of degree at most $2401$ which acts transitively on the entire nonzero kernel modulo the six rotations for $\gg X/(\log X)^2$ such primes on an unbounded sequence of dyadic ranges, after choosing an orientation. The four generating maps have degrees at most seven and work on every range in the assertion. The transitivity is on the full marked orbit before selecting any of the varying study factors. There is no assertion about the infinitude of primes with any particular one of the four original generators transitive.

## Sifting the conductor

In the indicated progression $m\equiv1\bmod6$. For squarefree $d$ prime to six the condition $d\mid m$ specifies one reduced residue class of $q$ modulo $36d$. The main term for its prime count in this interval is
$$
    Yg(d),\qquad Y=\frac{\operatorname{Li}(2X)-\operatorname{Li}(X)}{\varphi(36)},
                     \qquad g(d)=1/\varphi(d).
$$
Take $2\eta<\rho<1/2$. The sum of the absolute remainder terms for $d\le X^\rho$ is $O_A(X/(\log X)^A)$ for any fixed $A$, by Bombieri–Vinogradov with the maximum over the reduced classes. The factor $36$ is fixed. On primes above three this is a dimension-one linear sieve, since $g(l)=1/(l-1)$ and the ratio of $1-g(l)$ to $1-1/l$ is $1+O(1/l^2)$. Thus $\prod_{3<l<z}(1-g(l))\asymp1/\log z$ with the usual dimension-one interval bound by Mertens' theorem. Apply the lower linear sieve at $z=X^\eta$, level $X^\rho$. Its parameter $s=\rho/\eta$ is strictly between two and three, so the lower function $2e^\gamma\log(s-1)/s$ is positive. For the precise lower bound with the absolute remainder sum see [the linear sieve, Lemma 2.1](https://arxiv.org/pdf/2608.27323#page=3). This gives the asserted lower count before the extra restrictions.

Five surviving factors, with multiplicity, would give $m\ge X^{5\eta}>X$. To discard square divisors $p^2$ for $p\ge X^\eta$, count even all integers $m$ in the interval. The resulting bound is $O(X^{1-\eta}+\sqrt X)$.

## The simultaneous study-prime restrictions

At a surviving $p\mid m$ suppose $p\mid\#E(\mathbf F_q)$. The arithmetic CM Frobenius $\alpha$ at a prime above $q$ has norm $q$ and $\#E(\mathbf F_q)=N(1-\alpha)$. Thus $\alpha\equiv1\bmod p\mathcal O_K$. In the inert case this is reduction in a field. In the split case one component is one, and the product of the components is $q\equiv1\bmod p$, forcing both to be one. In particular $p\le 1+\sqrt{2X}$ since $\alpha-1$ is nonzero. For this $p$ the number of lattice points in $1+p\mathcal O_K$ of absolute value at most $\sqrt{2X}$ is $O(X/p^2+1)$. Summation costs $O(X^{1-\eta}+\sqrt X)$. This deals with the entire admissibility requirement including the smaller factors.

## Generation on the whole orbit

The four elements are multiplicatively independent even modulo roots of unity. They are supported on distinct prime ideals, of norms $3,4,7,7$. If the image they generate in $G_\lambda$ is proper, its order is at most $m/X^\eta\ll X^{1-\eta}$, since its index has a prime divisor of $m$. Take an integer $L\asymp X^{(1-\eta)/4}$ with $(L+1)^4> X^{1-\eta}$. Among the products with $0\le e_i\le L$ two coincide modulo the six rotations. Hence $\lambda$ divides a nonzero integer of $K$ of the form
$$
 \prod_{i=1}^4 a_i^{\max(v_i,0)}
    -u\prod_{i=1}^4 a_i^{\max(-v_i,0)},\qquad
        0\ne v\in[-L,L]^4\cap\mathbf Z^4,\quad u\in\mu_6 .
$$
Each such integer has logarithmic absolute norm $O(L)$. Summing over all these differences gives $O(L^5/\log X)$ possible prime ideals of norm in the range. Since $5(1-\eta)/4<1$, this discard is negligible. Conjugation permutes the last two elements and changes the first by a unit, so generation also holds on the other side.

For each $p\mid m$ project $G_\lambda$ to its quotient of order $p$. In an additive coordinate the four images give a nonzero linear form $l_p$ on the exponent vector modulo $p$. We show that the small simplex $e_i\ge0$, $\sum e_i\le4$ cannot be covered by the zero sets of these at most four forms, even though the fields vary.

Indeed, for each form, all the simplex vectors it kills have rational span of dimension at most three. Otherwise some $4$ by $4$ determinant of these bounded integer vectors is nonzero, divisible by $p$, and bounded by an absolute constant, impossible for large $X$. Put each of these sets inside a rational linear hyperplane. The product of the corresponding rational linear equations is a nonzero polynomial of degree at most four. It cannot vanish on this simplex. To see this, expand it in the basis $\prod_i\binom{e_i}{b_i}$ with $\sum b_i\le4$. Its coefficient at $b$ is the iterated forward difference of multi-index $b$ at zero, using only simplex values. Vanishing would kill every coefficient. Thus some nonzero simplex vector survives every projection. In a cyclic group this means it gives a generator. Its product has norm at most $7^4$. The fixed-map assertion follows by the finite pigeonhole principle.

This construction provides a family on which every prime divisor of the full order enters [the original simultaneous moment test](../notes/2026-12-10-the-quadratic-marked-orbit-at-an-arbitrary-admissible-split-conductor-and-its-simultaneous-rational-divisors.md). Whether a test fails at arbitrarily large conductors is a separate arithmetic question.
