# R1709 — One common set of slopes for simultaneous nonzero primitive split traces at every depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-simultaneous-primitive-split-traces-at-all-depths-with-one-common-exceptional-set-of-slopes.md)。以下保留全部证明正文。

# Simultaneous primitive split traces at all depths with one common exceptional set of slopes

Keep $F=\mathbf Q(\sqrt{-11})$, $E:y^2=x^3+225$, $S=\operatorname{Sel}_p(E/\mathbf Q)$, $d=n+2=\dim S$, and the [first actual split moment and its Pfaffian](../notes/2026-12-10-a-primitive-pfaffian-divides-the-first-actual-split-moment-and-bounds-the-original-residual-dimension.md)
$$
         Y=A P,\qquad h=\deg Y=n+1+e\le(p-1)/2,\qquad e=\deg A .
$$
Take any minimum split character $\chi$ of order $p$, so $Y(\chi)\ne0$. Fix $B\ge2$. Use any degree-$p^B$ split direction $\Delta$ with support disjoint from that of $\chi$, full order at every prime of its support and acyclic residual representation at these primes. Assume only that its reduction $\delta$ to degree $p$ satisfies $P(\delta)\ne0$. Existence, with arbitrary prescribed nonzero first row on $S$, is proved below.

For $2\le a\le B$ put $m=p^a$, $b=p^{a-1}$, and use the order-$m$ character
$$
                         \Delta\bmod m + u b\chi,\qquad u\in k=\mathbf F_p .
$$
Write $D_{a,u}$ for its field, $\sigma$ for its generator with character one, $z=\sigma-1$, $H_{a,u}$ for the primitive kernel of the trace to its order-$b$ subfield and $\mathcal O_a=\mathbf Z_p[\zeta_{p^a}]$. Let $R_{a,u}$ be the actual Heegner trace on the support of the character, and $Q_{a,u}=(\sigma^b-1)R_{a,u}\in H_{a,u}(F)^\wedge_p$.

There is **one set** of at most $e$ exceptions in $k^\times$ outside which each nonzero slope satisfies, simultaneously for every $a=2,\ldots,B$,
$$
  Q_{a,u}\ne0,\qquad
  \operatorname{ord}_z Q_{a,u}\le n+1+e b,\qquad
  \operatorname{rank}_{\mathcal O_a}H_{a,u}(F)^\wedge_p=1,\qquad
  \Sha(H_{a,u}/F)[p^\infty]\simeq
              (\mathcal O_a/z)^2\oplus(\mathcal O_a/z^2)^n.          \tag{1}
$$
In fact the orders for all nonexceptional slopes are identical at each fixed depth, with an exact minimum formula below. When $e=0$ these orders equal $n+1$ and $u=0$ is included, giving a pure deep tower. For $u\ne0$ the shallow component is placed at the highest digit at each depth. Its mixed fields at successive depths are not nested.

## Deep characters with given first row

Restrict the split prescriptions to fresh primes splitting in the two quadratic fields with Frobenius $-1$ on $E[p^B]$. The same first rows and the same mixed quadratic variations are still available at residual level. In the [first prescription](../notes/2026-12-10-arbitrary-ordinary-selmer-functionals-as-second-lift-obstructions-at-acyclic-split-conductors.md) one can prescribe the entire row on $S_B$ lifting the chosen row on $S=S_B[p]$ by injectivity of $\mathbf Z/p^B$ over itself. The compatibility follows by including the first coefficient and projecting the second. For the [mixed variation](../notes/2026-12-10-the-alternating-quadratic-obstruction-on-every-split-hyperplane-and-its-full-normal-variation.md), choose the old prime directions also split at the fixed places. Over $FK(E[p])$ with $K$ the CM field, the higher CM division extension has trivial scalar weight, is abelian and is unramified at the old good auxiliary primes. Every nontrivial combination of old characters ramifies at one of them. Thus the old characters and the prescribed scalar lift can be imposed together, the vector and radical translations being separated by weights one and two. The commutators used there preserve the higher scalar prescription since the CM division extension over $FK$ is abelian. All the fresh directions obtained this way can be lifted to order $p^B$.

Fix a nonzero row and start with one prime realizing it. On the affine space obtained by adding directions with zero row the quadratic form on the fixed hyperplane has surjective derivative there after finitely many additions. Its image is Zariski dense in all alternating forms on that hyperplane by smoothness at the starting point. At least one maximal Pfaffian is a nonzero polynomial of degree at most $n<p$ in these variables, hence is nonzero somewhere over $k$. Lift its nonzero character coordinates to units at depth $B$, omitting zero coordinates. This gives $\Delta$. The same argument shows that for fixed nonzero row, all the attainable $P(\delta)$ span its entire kernel. Indeed for every proper subspace a nonzero linear functional annihilating that subspace tests the Pfaffian vector nontrivially on some alternating form with any specified radical line outside it, and the same degree bound applies.

## A two-variable point calculation

Use $D$ for the compositum of the order-$p$ and order-$p^B$ fields of $\chi,\Delta$. Choose corresponding generators $\tau,\nu$ with character one, acting trivially in the opposite factor. Let $U$ be the full combined conductor trace to $D$, and work in the vector space $M=E(D)/p$. The polynomial
$$
 \mathcal R(s,t)=\sum_{\alpha=0}^{p-1}\sum_{j=0}^{p^B-1}
                (1+s)^\alpha(1+t)^j\,\tau^\alpha\nu^j U
       =\sum V_{ij}s^it^j
              \quad\text{in }M[s,t]/(s^p,t^{p^B})                  \tag{2}
$$
has no terms of total degree below $h$. Its homogeneous part of degree $h$ is $Y(s\chi+t\delta)$ after multiplying by one nonzero scalar and embedding its values by restriction and Kummer in $M$. Indeed below $p$ the coefficients first trace down to the degree-$p$ quotient of the deep direction, since the binomials depend only on the exponents modulo $p$. All moments of lower degrees vanish by [the induced Kummer argument](../notes/2026-12-10-the-first-nonzero-split-moment-as-a-single-polynomial-on-all-tame-directions.md). At degree $h$ the change of variables between exponential and binomial coordinates has identity linear term. The normalization uses just the product of omitted Euler augmentations for the full support and the common convention of inversion. Restriction is injective by absence of residual invariants, and Kummer is injective as well. In particular the vanishing of each homogeneous coefficient can be checked this way.

Let $r$ be the order at zero in $s$ of $Y(s\chi+\delta)$. Since $P(\delta)\ne0$ and $A(\chi)\ne0$, it is the order of $A(s\chi+\delta)$ and $0\le r\le e$. Thus $V_{r,h-r}\ne0$. For each $a$ define
$$
                 m_a=\min_{V_{ij}\ne0}(i b+j).
$$
Then $m_a\le rb+h-r\le eb+n+1<(p-1)b$. All pairs attaining the minimum have $i\le r$ since $b>h$. The coefficient of $T^{m_a}$ in
$$
            \mathcal R((1+T^b)^u-1,T)\pmod {T^{p^a}}
$$
is the nonzero vector polynomial $\sum_{i b+j=m_a} V_{ij} u^i$, and every lower coefficient vanishes. Let $i_a^-, i_a^+$ be the least and greatest $i$ contributing at this minimum. There are at most $i_a^+-i_a^-$ exceptional nonzero $u$, by factoring out $u^{i_a^-}$ and applying a scalar functional nonzero on the remaining polynomial. For increasing $b$ the minimizing slopes satisfy $i_{a+1}^+\le i_a^-$ by adding the two minimizing inequalities. Thus the total number of exceptional nonzero $u$ over all depths is at most $r-i_B^-$. When $r=0$ the leading polynomial is constant at every depth, so zero also works. In particular if $e=0$, all total degrees in (2) are at least $h$ and $V_{0,h}\ne0$, giving $m_a=h=n+1$.

## Actual primitive order and usual groups

The substituted polynomial is the cyclic sum
$$
             \sum_{j=0}^{p^a-1}(1+T)^j\sigma^j R_{a,u}
                       \quad\bmod(p,T^{p^a})
$$
after inclusion in $M$, with the Euler operators for any dropped conductors. This follows by grouping terms, since $(1+T)^{p^a}=1$ modulo the indicated ideal. Every dropped factor acts by a unit of the local cyclic group algebra, so it does not change the first nonzero degree. For a nonexceptional slope this first degree $m_a$ means that the cyclic submodule of $R_{a,u}$ modulo $p$ has length $p^a-m_a$. Indeed the coefficient at index $j$ acts by the binomial moment operator which is $z^{p^a-1-j}$ times a unit in $k[z]/z^{p^a}$. This follows by taking the divided derivative of $1+X+\cdots+X^{p^a-1}=(X-1)^{p^a-1}$ over $k$, and multiplying by $X^j$. Field inclusions are $p$-saturated by absence of $p$-torsion. Applying $\sigma^b-1=z^b$ modulo $p$ now gives length $(p-1)b-m_a$ in the saturated primitive kernel. This is positive, and the ramification degree of its coefficient DVR is $(p-1)b$. Thus the exact primitive order is $m_a$.

Finally for $1\le j\le3$ the finite $z^j$ coefficient in the primitive kernel has precisely the twist $\exp(t\delta)$ on $V\otimes k[t]/t^j$. Indeed the primitive lattice on the permutation coordinates is generated by $\sigma^b-1$ and has annihilator $\Phi_{p^a}(\sigma)$. Modulo $z^j$ the twisted action factors through the degree-$p$ quotient, and logarithmic coordinates give the displayed twist. The finite conditions are flat at $p$ by unramified integral descent, unramified at good places off the conductor, and automatic at the acyclic places, including every shallow ramified place. This is also the small torsion comparison in [the primitive layer calculation](../notes/2026-12-10-the-primitive-layers-and-the-cyclic-integral-mordell-weil-lattice-in-deep-ring-class-fields-of-the-original-curve.md) with acyclic conductors. As $P(\delta)\ne0$, the first row is nonzero and the quadratic form has radical one on its kernel. The dimensions liftable through the first three levels are $d+1,d-1,1$. The nonzero primitive point fills the last line, proving the rank and usual group in (1) by the elementary-divisor argument of the split differential theorem.
