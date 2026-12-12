# R2726 — Near-full orders after deleting one fixed rational pair and an exact cancellation with positive root number

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-near-full-orders-after-deleting-one-fixed-rational-pair-and-an-exact-cancellation-with-positive-root-number.md)。以下保留全部证明正文。

# Near-full orders after deleting one fixed rational pair and an exact cancellation with positive root number

For an elliptic newform with $L(f,1)=0$, write $\alpha(x)=D[x]^+_f$ for its integral even modular symbol. At a good odd prime $q$ put $C_q=\mathbf F_q^\times/\{\pm1\}$ and
$$
                 T_q=\sum_{a=1}^{q-1}\alpha(a/q)\,(a\otimes a)
                          \quad\text{in }C_q^{\otimes2}.
$$
For a fixed nonzero rational number $t$, denote the contribution of the single sign pair $\pm(t\bmod q)$ by $U_q(t)$, away from primes dividing its numerator or denominator. Thus $U_q(t)=2\alpha((t\bmod q)/q)(t\otimes t)$.

Fix any $M$, $0<\epsilon<1$, and $0<\eta<1$. There is one reduced progression $\mathcal A$ inside $q\equiv-1\bmod M$ and one fixed rational mark $t$ with an exact nonzero integral coefficient on that progression such that
$$
        \min\{\operatorname{ord} U_q(t),\operatorname{ord}(T_q-U_q(t))\}
                              \ \ge\ q^{1-\epsilon}                 \tag{1}
$$
on a subset of upper relative density at least $1-\eta$ among the primes in $\mathcal A$. In the second tensor all the other original terms are retained, unweighted. This holds for $389\mathrm a1$. It also holds on an explicit minus-one progression for a fixed semistable elliptic curve of **positive root number** where the original full tensor is identically zero.

More generally the same mark can be selected after specifying any fixed finite list $V_{1,q},\ldots,V_{b,q}\in C_q^{\otimes2}$, even if the entries vary arbitrarily with $q$. Each of the orders of $V_{j,q}-U_q(t)$ then satisfies the bound simultaneously on the stated subset. The prescription may include $V_{1,q}=0$ and $V_{2,q}=T_q$ to give (1). In fact one can fix the candidate marks and the progression before specifying the list, provided only its length $b$ is fixed. The single mark deduced by finite averaging can depend on that list.

## The same term, without any choice of index orientation

By [R2714](../notes/2026-12-12-independent-integer-values-of-the-original-modular-symbols-at-the-same-rational-marks-in-every-minus-one-progression.md), for any desired $s$ one can choose $s$ distinct rational marks $t_i=(L_*\ell_i)^{-1}$, with distinct prime $\ell_i\nmid L_*$, and a common reduced subprogression $\mathcal A$ on which every integral coefficient at those marks is the same fixed nonzero integer $h$. That proof uses the nonzero real modular period and $\alpha(0)=0$ and applies without an upper bound on the rank. For any partition of a subset of the marks, the ratios to a chosen representative within each class are multiplicatively independent: their valuations at the primes of the nonrepresentatives form a signed identity matrix.

Fix $0<\delta<1/12$ and let $k$ be an integer with $\delta>1/(k+1)$. For relative density one of $q\in\mathcal A$, for **every** prime $p\mid q-1$ with $p>q^\delta$, and for **every** target $v\in C_q^{\otimes2}/p$, at most $k+1$ of the $s$ marks can satisfy
$$
                             U_q(t_i)\equiv v\bmod p.               \tag{2}
$$
Indeed use any surjective index $\lambda:\mathbf F_q^\times\to\mathbf F_p$. Outside the primes dividing $2h$, (2) prescribes a single value for $\lambda(t_i)^2$. The solutions therefore lie in at most two index classes. If there are at least $k+2$ solutions, the ratios within the classes contain a multiplicatively independent fixed list of $k$ ratios, all reducing into the subgroup of $p$th powers of $\mathbf F_q^\times$. Its order is at most $(q-1)/p<q^{1-\delta}$. For each potential list the density of such $q$ is zero. To recall the elementary estimate, for independent fixed $a_1,\ldots,a_k\in\mathbf Q_{>0}$ the small group order at $X/2<q\le X$ forces $q$ to divide the numerator of a nonzero $\prod a_i^{v_i}-1$, with $0<\max |v_i|\ll X^{(1-\delta)/k}$. This follows by placing more than $X^{1-\delta}$ products with nonnegative exponents in the residue group. The product of the absolute numerators for all these possibilities has logarithm $O(X^{(1-\delta)(k+1)/k})=o(X)$. It accounts for $o(X/\log X)$ such primes. There are only finitely many candidate lists and partitions; this argument applies even for targets selected after seeing $q,p$.

## Retaining all other original summands

Fix an upper limit $X$ and average over the rational primes $q\le X$ in $\mathcal A$. For fixed $\delta<1/12$ one has
$$
         \operatorname{mean}\sum_{p\le X^\delta}v_p(q-1)\log p
                                    \le (10\delta+o(1))\log X.       \tag{3}
$$
This is (8) of [R2722](../notes/2026-12-12-polynomial-orders-for-complete-divisor-sums-of-the-original-rank-two-modular-symbols-in-every-minus-one-progression.md), with the same proof on initial intervals. Explicitly Brun–Titchmarsh for the combined residue class at $p^a\le X^{1/3}$ contributes at most $10/\varphi(p^a)$ on average outside the fixed progression modulus. Its prime factors contribute $O(1)$ in total at these powers. For $p^a>X^{1/3}$ and $p\le X^\delta$, the sum of the elementary integer counts $O(X^{2/3}+1)$ with weights $\log p$ is $o(X/\log X)$. Summing the first-power main bounds uses $\sum_{p\le y}(\log p)/p=\log y+O(1)$.

Choose $i$ uniformly among the fixed $s$ marks. For $p>X^\delta$ dividing $q-1$, at any $q$ satisfying (2), the probability that at least one of the $b$ prescribed differences is zero modulo $p$ is at most $b(k+1)/s$. Each nonzero difference modulo $p$ retains the full order factor $p^{v_p(q-1)}$, as the ambient group is cyclic of order $(q-1)/2$. Thus the common missed log weight, charging every small prime and every large prime at which at least one difference has zero coordinate, has mean over $q,i$ at most
$$
                      (10\delta+b(k+1)/s+o(1))\log X.               \tag{4}
$$
The discarded density-zero exceptional $q$ cost at most $\log X$ each. The omitted factor at $2$ is included in the small-prime allowance.

Choose $\delta$ so small and then $s$ so large that the coefficient in (4) is less than $\epsilon\eta/8$. For all sufficiently large $X$, apart from fewer than $\eta$ of the pairs $(i,q)$, we have $q>\sqrt X$ and the common missed log weight is at most $(\epsilon/3)\log X$. The retained product is at least $(q-1)\exp(-(\epsilon/3)\log X)\ge q^{1-\epsilon}$ for such large $q$. Finite averaging in $i$ followed by a subsequence of $X$ proves the upper relative density assertion for one fixed mark. The proof accounts for all index orientations and makes no assumption about the other individual modular symbols.

## A positive-sign curve on which the two large tensors cancel exactly

Consider
$$
                   E_4:\quad y^2+xy=x^3-x^2-79x+289.
$$
It has rank four and conductor $234446=2\cdot117223$; the finite bad places are nonsplit multiplicative at $2$ and split multiplicative at $117223$, giving positive global root number. It is non-CM. For the established rank and local data see [the curve record](https://www.lmfdb.org/EllipticCurve/Q/234446/a/1) and [the rank-four conductor project](https://wstein.org/papers/rank4/index.html). In particular $L(E_4,1)=0$ by the analytic-rank-zero theorem.

For a good prime $q$ and $p\ge11$ dividing $q-1$, the semistable non-CM case of [Bullach–Honnor, (1.4)(a), (1.9)(a)](https://dominikbullach.github.io/MazurTate.pdf) places the Mazur–Tate element of the real conductor-$q$ field in at least the fourth augmentation power over $\mathbf Z_p$. The Mordell–Weil rank alone gives this order bound. The usual real-period normalization may be used, with an integral multiple to clear denominators as above. To see the implication for the tensor directly, put $m=p^{v_p(q-1)}$ and send a generator of the cyclic quotient of order $m$ to $1+X$ in $(\mathbf Z/m)[X]/X^3$. This is well-defined for odd $m$, and the third augmentation power already maps to zero. The linear coefficient plus twice the quadratic coefficient reads the sum of the squares of the indices. Consequently the entire $p$-primary component of $T_q$ vanishes, including all powers of $p$.

For $q\equiv-1\bmod420$ the order $(q-1)/2$ is prime to $2,3,5,7$. Therefore $T_q=0$ at **every** good prime of this progression. Apply (1) to $E_4$ with an arbitrary multiple $M$ of $420$. On the resulting subprogression the two actual tensors in (1) are precisely $U_q(t)$ and $-U_q(t)$. They have near-full order at the stated upper density despite exact cancellation in the whole sum. Since the example has the same root number as the rank-two curve, even sign and the size of sums retaining all but one sign pair do not distinguish the desired original quadratic coefficient.

For this counterexample there is a separate lower bound with natural density one that holds for **every** fixed mark in the constructed menu. For any positive rational $t\ne1$, the preceding small-group estimate with $k=1$ shows that its multiplicative order modulo $q$ exceeds $q^{1/2-\xi}$ on a density-one set for each $\xi>0$. Passing to $C_q$ loses at most a factor of two. Also $(q-1)/\operatorname{rad}(q-1)\le q^\xi$ on a density-one set. To see this, the expected log contribution of powers $p^a$ with $a\ge2$ and $p^a\le X^{1/3}$ is $O(1)$ by the same progression bound and $\sum_p(\log p)/p^2<\infty$. Powers beyond $X^{1/3}$ with $p\le X^{1/12}$ contribute $o(1)$ on average as in (3). The primes $q$ having $p^2\mid q-1$ with $p>X^{1/12}$ form a density-zero set by the elementary square-divisor bound $\sum_{X^{1/12}<p\le\sqrt X} (X/p^2+1)=o(X/\log X)$. Markov's inequality finishes the assertion after deleting $q\le\sqrt X$. In a cyclic group of order $Q$, the passage from $t$ to $t\otimes t$ loses in order at most a factor $Q/\operatorname{rad}(Q)$, as is seen one prime power at a time. Multiplication by the fixed $2h$ loses at most $2|h|$. Thus each of $U_q(t)$ and its exact negative in this example has order $\ge q^{1/2-\epsilon}$ at relative density one, for any $\epsilon>0$.

The single-pair deformation leaves open nonvanishing of the unmodified tensor for any rank-two curve. The even-sign example shows exactly where additional information peculiar to the rank-two situation is needed.
