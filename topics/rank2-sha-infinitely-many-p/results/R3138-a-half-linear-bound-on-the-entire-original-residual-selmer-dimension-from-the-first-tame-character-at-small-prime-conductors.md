# R3138 — A half-linear bound on the entire original residual Selmer dimension from the first tame character at small prime conductors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-half-linear-bound-on-the-entire-original-residual-selmer-dimension-from-the-first-tame-character-at-small-prime-conductors.md)。以下保留全部证明正文。

# A half-linear bound on the entire original residual Selmer dimension from the first tame character at small prime conductors

Let $E/\mathbf Q$ be a fixed non-CM elliptic curve. Write $s_p(E)=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$ for the dimension with the usual Kummer conditions. Let $p,q$ be different odd primes, $q$ of good reduction, and suppose $q-1=ph$. Let $K\subset\mathbf Q(\mu_q)$ have degree $p$, put $G=\operatorname{Gal}(K/\mathbf Q)$, let $\chi$ be any faithful character, and let $\pi=\zeta_p-1$. Use $\mathcal O=\mathbf Z_p[\zeta_p]$ with $v_\pi(\pi)=1$. The specialization $M_\chi$ below is the tensor product of the compact dual of the **whole usual** $p^\infty$-Selmer group over $K$ with $\mathcal O$ through $\chi$.

For every sufficiently large $p$, if $L(E,\chi,1)\ne0$, one has
$$
 s_p(E)\ \le\ \dim_{\mathbf F_p}M_\chi/\pi M_\chi
 \ \le\ \operatorname{length}_{\mathcal O}M_\chi
 \ \le\ v_\pi(L_{\rm alg}(E,\chi,1))
 \ \le\ (p-1)\left(\frac12+\frac{\log(C_E h\log(2q))}{\log p}\right).       \tag{1}
$$
In the middle valuation one may replace $\chi$ by its inverse. Use the real-period primitive modular-symbol normalization with a fixed denominator cleared. All faithful evaluations are Galois conjugate and have the same valuation. There is no condition on $a_q$, on $\operatorname{Fr}_p$ in $K$, or on the ordinary or supersingular type of $p$. Both endpoints of (1) concern the first nontrivial tame character at its single prime conductor.

Here is the horizontal consequence, stating the prime-distribution input explicitly. Using Theorem 1.1 of the September 2026 preprint [*The Poisson–Dirichlet law for prime predecessors*](https://github.com/openai/math/tree/main/preprints/The-Poisson-Dirichlet-Law-for-Prime-Predecessors-September-24-2026), for every $\epsilon>0$ the primes $p$ satisfying
$$
                 s_p(E)\le(1/2+\epsilon)(p-1)                          \tag{2}
$$
have positive lower logarithmic density among the primes, in the sense of lower limit of their reciprocal-prime sum up to $Y$ divided by $\log\log Y$. The same set can be required to satisfy (2) simultaneously for any given finite list of non-CM curves. Moreover each retained $p$ can be witnessed by a prime $q$ and one common field $K$ such that the rightmost bound in (1) is at most $(1/2+\epsilon)(p-1)$ for all the curves. Any finite list of fixed rational primes can be required to be inert in $K$. Consequently
$$
 \liminf_{p\to\infty}\max_E\frac{\dim_{\mathbf F_p}\Sha(E/\mathbf Q)[p]
                                    +\operatorname{rank}E(\mathbf Q)}{p-1}
                     \le\frac12,                                      \tag{3}
$$
where the maximum runs over the prescribed list. In particular it applies to the original $389\mathrm a1$. The finite-pair estimate (1) is independent of the prime-predecessor preprint. For the horizontal assertion it suffices that fixed windows of largest prime factors arbitrarily close to exponent one have positive lower dyadic density. No uniformity for windows shrinking with $X$ is used.

## Restriction and specialization

For all sufficiently large $p$, the image of Galois contains $\mathrm{SL}_2(\mathbf Z_p)$ by Serre. The normal subgroup $G_K$ fixes no nonzero vector in $E[p]$. Indeed its fixed space is stable under the full residual image, hence either zero or everything, and the residual image cannot factor through an abelian degree-$p$ group. Thus $E(K)[p^\infty]=0$. The usual $\operatorname{Sel}_p(E/\mathbf Q)$ identifies with the $p$-torsion of the usual $\operatorname{Sel}_{p^\infty}(E/\mathbf Q)$ by the Kummer exact sequences, since $E(\mathbf Q)[p^\infty]=0$. Inflation–restriction and functoriality of the Kummer local conditions embed it in $\operatorname{Sel}_{p^\infty}(E/K)[p]^G$.

Write $M=\operatorname{Sel}_{p^\infty}(E/K)^\vee$ and $R=\mathbf Z_p[G]$. For a generator $g$ of $G$ the dual of $M/(p,g-1)M$ is exactly the last invariant $p$-torsion group. For $M_\chi=M\otimes_{R,\chi}\mathcal O$, reduction modulo $\pi$ gives this same quotient. This proves the first inequality of (1) even when restriction is not surjective on invariant classes.

The weak main conjecture proved in [Bullach–Honnor, Hypothesis (1.2) and Theorem (1.4)(b)](https://dominikbullach.github.io/MazurTate.pdf) gives $\Theta_K^\#\in\operatorname{Fitt}^0_R(M)$, with $\#$ group inversion. The real degree-$p$ field contains no primitive $p$-th root of unity, and $p$ is unramified in $K$. Thus their hypotheses hold for every sufficiently large $p$ independently of $q$. Fitting ideals commute with this specialization. The nonzero primitive character evaluation implies $M_\chi$ is of finite length, and over the discrete valuation ring its zeroth Fitting ideal is $(\pi^{\operatorname{length}M_\chi})$. Membership gives the stated upper bound on length. Each nonzero elementary divisor costs at least one unit of this length, irrespective of its exponent and the original divisible corank. The use of an inclusion suffices. The stronger integral equality at ordinary nonanomalous silent conductors in [R2721](../notes/2026-12-12-the-integral-kato-cofactor-and-the-usual-selmer-determinant-on-the-whole-silent-tame-group-ring.md) is consistent with (1).

## An archimedean bound for the same algebraic integer

Use a fixed positive integer $D_E$ to clear denominators of the real modular symbols $[x]^+$. For $a$ prime to $q$,
$$
                   |D_E[a/q]^+|\le C_E\log(2q).                       \tag{4}
$$
Indeed the convergents of a continued fraction break the path into at most $O(\log(2q))$ unimodular edges. Their integrals modulo the action of $\Gamma_0(N_E)$ belong to the fixed finite set of oriented Manin-symbol integrals. The plus projection preserves the estimate. The same finite decomposition provides the uniform denominator after the real period normalization, using rationality of the plus modular symbol. A fixed choice of modular parametrization or rational scaling changes $C_E$ only.

Choose coordinates $j\in\mathbf Z/p$ for the quotient and set
$$
     A_j=\sum_{a:\,\sigma_a\mapsto j}D_E[a/q]^+,\qquad
     P(X)=\sum_{j=0}^{p-1}A_jX^j .
$$
Each sum contains $h$ terms, so $|A_j|\le C_Eh\log(2q)$. Character interpolation gives the conjugates $P(\zeta_p^b)$, $1\le b<p$, of the primitive algebraic central value, up to the fixed normalization, inversion, and a root of unity according to the character convention. This is the Gauss-sum normalization itself. Parseval and the arithmetic–geometric mean inequality give, with $\overline A=p^{-1}\sum_j A_j$,
$$
 \left|\operatorname{N}_{\mathbf Q(\zeta_p)/\mathbf Q}P(\zeta_p)\right|^{2/(p-1)}
 \le {1\over p-1}\sum_{b=1}^{p-1}|P(\zeta_p^b)|^2
 ={p\over p-1}\sum_j |A_j-\overline A|^2
 \le {p^2\over p-1}(C_E h\log(2q))^2 .
$$
Absorb $(p/(p-1))^{1/2}$ in the constant. The norm on the left before taking its power is a nonzero rational integer. Total ramification and residue degree one give $v_p(\operatorname{N}P(\zeta_p))=v_\pi(P(\zeta_p))$. Combining the two estimates gives the last inequality of (1), including its factor $1/2$.

## Choosing the common pairs and counting the study primes

Fix $7/8<a<b<1$ with $(1-a)/a<\epsilon$. Choose $a$ sufficiently close to $1$ to give a strict margin in that inequality. For primes $X/2<q\le X$, consider
$$
             (q-1)^a<p=P^+(q-1)<(q-1)^b .                            \tag{5}
$$
The preprint's Theorem 1.1 gives a positive proportion in this dyadic interval. More precisely the limiting proportion is $\log(b/a)$, since the distribution function for the largest part of $\operatorname{PD}(1)$ on $(1/2,1)$ is $1+\log t$. Subtracting the two cumulative prime counts gives the same interval law on $(X/2,X]$. Exclude the finitely many bad $q$ of the listed curves. We have $h\le(q-1)^{1-a}$ and $\log p\ge a\log(q-1)$. Thus the rightmost coefficient of $p-1$ in (1) is at most $1/2+(1-a)/a+o(1)$ uniformly on these pairs.

All the order-$p$ twists for each fixed curve at every sufficiently large $q$ in (5) have nonzero central value by [Chinta, *Analytic ranks of elliptic curves over cyclotomic fields*, Theorem 3](https://doi.org/10.1515/crll.2002.021). The index of the order-$p$ character in the full cyclic character group is $(q-1)/p<q^{1-a}$ with $1-a<1/8$. Taking the maximum of finitely many thresholds permits the full list. The newer [Shekhar–Singh–Singh, Theorem 1.2](https://arxiv.org/html/2612.16888v1) allows $7/10<a$, as used for a different rank obstruction in [R2838](../notes/2026-12-13-pure-prime-power-subfields-of-the-adelic-torsion-field-and-a-two-layer-bound-for-weil-chatelet-capitulation.md). The published Chinta range suffices for (2). Its prime-conductor analytic rank bound gives the same implication directly. A single zero would, by Galois equivariance, give at least $p-1$ central zeros over $\mathbf Q(\mu_q)$, exceeding $O_{E,\delta}(q^{7/8+\delta})$ for $0<\delta<a-7/8$.

Fix also a rational prime $l$ at which inertness is desired. A sufficiently large $q$ differs from $l$. The Frobenius of $l$ could fail to generate $G$ only by being the identity, in which case its order modulo $q$ divides $h$. Such $q$ divides at least one $l^j-1$ for $1\le j\le X^{1-a}$. The logarithm of the product of these positive integers is $O_l(X^{2(1-a)})$, so it accounts for $O_l(X^{2(1-a)}/\log X)$ primes in the interval. Since $a>1/2$, a finite union of these exclusions preserves the positive proportion.

Let $\mathcal P$ be the set of study primes possessing one of these witnesses for the chosen list, window and inertness conditions. Each $p$ in a pair counted at scale $X$ contributes at most
$$
               \pi(X;p,1)\ll_b {X\over p\log X}
$$
possible $q$, by the Brun–Titchmarsh inequality and $p\le X^b$. Consequently for a constant $c_{a,b}>0$ and all sufficiently large $X$,
$$
            \sum_{\substack{(X/3)^a<p<X^b\\p\in\mathcal P}} {1\over p}
                     \ge c_{a,b}.                                     \tag{6}
$$
Choose $B>b/a$ and take $\log X_j=B^j$. The windows in (6) are eventually disjoint. The number of complete windows below $Y$ is $\log\log Y/\log B+O(1)$, yielding the asserted positive lower prime logarithmic density. Kummer theory over $\mathbf Q$ gives $s_p(E)=\operatorname{rank}E(\mathbf Q)+\dim\Sha(E/\mathbf Q)[p]$ outside the finite torsion primes, proving (3).

The absolute estimate controls the Selmer dimension using a single prime conductor chosen independently of that dimension. [R3134](../notes/2026-12-13-exact-character-valuations-for-prescribed-finite-primary-growth-on-one-abelian-field-with-the-original-mordell-weil-group.md) computes exact valuations on conductors selected using a basis of the original Selmer group. A bounded value on the right of (1), for instance $2$ on the rank-two curve, would give a different conclusion. The bound proved here grows linearly in $p$ and allows a positive divisible corank.
