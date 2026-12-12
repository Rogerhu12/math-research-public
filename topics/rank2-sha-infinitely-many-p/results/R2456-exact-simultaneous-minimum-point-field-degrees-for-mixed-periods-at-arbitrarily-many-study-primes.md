# R2456 — Exact simultaneous minimum point-field degrees for mixed periods at arbitrarily many study primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-exact-simultaneous-minimum-point-field-degrees-for-mixed-periods-at-arbitrarily-many-study-primes.md)。以下保留全部证明正文。

# Exact simultaneous minimum point-field degrees for mixed periods at arbitrarily many study primes

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$. Take a finite set $P$ of sufficiently large study primes of either reduction type, integers $m_p\ge1$, and $y_p\in\operatorname{Sel}_{p^{m_p}}(E/\mathbf Q)$. Write $p^{a_p}$ for the order of its usual class $x_p$. Put $N=\prod p^{a_p}$ and $M=\prod p^{m_p}$. At each good prime of absolute residue degree one of a number field $L/K$, prime to $M$, the tuple has one realization if some $E(L)$-point reduces modulo $M$ to the prescribed tuple. The point may depend freely on the place. Call $L$ a realizing field if this is possible on a prime-ideal density-one set of such places.

**Theorem.** Among **all odd-degree extensions $L/K$**, including nonnormal fields of unbounded normal-closure degree, the minimum realization degree is exactly $N$. In fact any such field realizes the tuple precisely when it splits every $x_p$. Every favorable field then has $N\mid[L:K]$ and one global $L$-point accounts for the whole tuple.

For arbitrary even or odd degrees the same minimum is exactly $N$ in each of these cases:

* $N$ is squarefree, with no separation assumption on its prime divisors.
* Every $a_p\le2$, and $\gcd(N,p+1)=1$ for each inert $p$ with $a_p=2$. In particular this holds for any finite set of study primes in $(X,2X]$ for an integer $X\ge2$.

Every realizing field of degree exactly $N$ in either assertion is an actual simultaneous splitting field. There exists a fixed infinite set of study primes containing infinitely many of both reduction types such that the second assertion holds for all its finite subsets. These results concern all the original classes in any such tuple.

## The full finite dual over an odd-degree field

More generally, let $n=[L:K]$ and assume $p-1\nmid n$ at each included split $p$ and $p+1\nmid n$ at each included inert $p$. All these assumptions hold for odd $n$. Put $D=L(E[M])$ and $F=K(E[M])$. The abelian $\Delta=\operatorname{Gal}(F/K)$ is the full product of the indicated CM scalar groups by independent full connected inertia (see [R2392](../notes/2026-12-12-exact-rational-prime-support-and-reduction-order-cost-for-detecting-every-strict-cm-class.md) and [R2416](../notes/2026-12-12-both-ordinary-and-supersingular-primes-in-one-quadratic-different-and-the-full-unramified-affine-field-tree-over-unramified-coefficients.md)). The subgroup $H=\operatorname{Gal}(D/L)$ fixes $F\cap L$ in $F$ and has index dividing $n$. Since $\Delta$ is abelian, $H$ contains all $n$th powers in $\Delta$, independently on each factor.

For a split component this gives a unit different from $1$ modulo $p$ acting on just that component. For an inert component the $n$th powers of the residue-field units contain an element outside $\mathbf F_p^\times$, since their projective group before taking powers has order $p+1$. A lift of such a unit generates $\mathcal O_{K,p}/p^{m_p}$ as a $\mathbf Z/p^{m_p}$-algebra, by reduction and Nakayama. These are central actions of $H$. Restriction $H^1(L,V)\to H^1(D,V)$ is therefore injective on each coefficient component $V$ by inflation-restriction and the central-scalar lemma.

For completeness take the full finite Selmer module over $L$ on each of these slots, written $S_p$ (one copy per split component), and write $W_p$ for the corresponding submodule of actual point classes. On $G_D$ the joint evaluation image on a single slot has zero annihilator by the restriction injection. It is a module over the appropriate ring, automatically on a split slot and by the generating scalar above on an inert one, since the marked classes are classes over $L$. Duality for the finite principal ideal coefficient ring gives the full dual into $V$. Images of different primary parts separate as additive groups. At split $p$ the scalar differing from one on exactly one slot separates the two components as well. Thus over $J=D([M]^{-1}E(L))$ the evaluations are precisely the product of the full slotwise duals of $S_p/W_p$.

In particular the exponent of an individual projected evaluation is its actual usual order after restriction to $L$, for every slot. If an order is nontrivial, some positive density of primes of $L$ splitting in $J$ give a nonzero original reduction with all actual point reductions zero. If all components vanish in the usual group, Kummer supplies an $L$-point modulo each $p^{m_p}$; Chinese remaindering on $E(L)/M E(L)$ gives a single point. This proves the realization equivalence. The stronger simultaneous maximal-order relative proportions on the splitting phase are the products of $1-p^{-1}$ for each nonzero split slot and $1-p^{-2}$ for each nonzero inert slot. The two split restricted orders may differ over nonnormal $L$.

Transfer from $L$ to $K$ now gives $N\mid n$ in the stated odd-degree case. The mixed usual class $x=\sum_{p\in P}x_p$ over $K$ has period $N$, since restriction from $\mathbf Q$ to $K$ preserves odd-primary orders. It is locally soluble. Cassels's period-index equality and genus-one Riemann–Roch give one closed point of degree exactly $N$ on its torsor as in [R2444](../notes/2026-12-12-the-ordinary-original-period-is-the-exact-minimum-degree-of-a-placewise-point-realization.md). Its field splits each $x_p$ by the primary decomposition. This attains the degree simultaneously.

## The degree cost of a missing factor at an inert prime

Now allow arbitrary $n$. For each $p$, realization implies that the original $y_p$ vanishes on $G_{L(E[p^{m_p}],[p^{m_p}]^{-1}E(L))}$. Otherwise Chebotarev over $L$ produces positive-density nonzero reductions while all actual points reduce to zero. At split $p$ the one-coordinate test [R2444](../notes/2026-12-12-the-ordinary-original-period-is-the-exact-minimum-degree-of-a-placewise-point-realization.md) always gives $p^{a_p}\mid n$ by transfer, without requiring prime-to-$p$ base change.

At inert $p$ with $a_p>0$, one must have $p\mid n$. Otherwise the genuine cyclic projective intersection theorem [R2448](../notes/2026-12-12-tracing-every-point-field-to-its-actual-cyclic-projective-division-intersection.md), including the rank-zero conclusion of [R2436](../notes/2026-12-12-one-projective-cm-field-at-the-first-layer-controls-the-ambiguity-from-all-prime-to-p-point-fields.md), shows the two-coordinate evaluation is nonzero. This is valid even for a nonnormal field with $p$ dividing its normal-closure degree. This proves $N\mid n$ for squarefree $N$.

Suppose next that each $a_p\le2$. The only possible deficit is an inert $p$ with $a_p=2$ and $v_p(n)=1$. Let $B$ be the set of such primes. At each $p\in B$ the actual full first projective field $T_{p,1}\subset L$, because its absence gives a surviving local order at least $p^{a_p-v_p(n)}$ by [R2440](../notes/2026-12-12-one-ordinary-coordinate-detects-the-full-original-period-after-prime-to-p-base-change-and-the-degree-loss-at-arbitrary-places.md). Its degree over $K$ is $p+1$. By independent CM inertia the fields $T_{p,1}$ for $p\in B$ are jointly linearly disjoint over $K$. Hence
$$
      \frac{N}{\prod_{p\in B}p}\mid n,\qquad
                       \prod_{p\in B}(p+1)\mid n .
$$
Under the specified coprimality assumption the two displayed divisors are coprime. If $B$ is nonempty, their product is strictly larger than $N$; if $B$ is empty then $N\mid n$. Thus in all cases $n\ge N$, with an actual splitting field of that degree already constructed. The numerical lower bound does not assert $N\mid n$ for every even-degree field in the second case. For integer $X$ and odd $p\le2X$, every prime divisor of $p+1$ is at most $(p+1)/2\le X$. This gives the claimed interval of simultaneous study primes.

Finally recursively prescribe each new prime to be $1$ modulo every earlier study prime, larger than twice the last one, and $1$ or $2$ modulo $3$ in alternation. Choose the first prime above the fixed exceptional range and use Dirichlet's theorem in the compatible reduced progression at each step. No earlier study prime divides a later $p+1$, and no later study prime divides an earlier $p+1$. This yields the single infinite set. It imposes no assertion on which of its primes have nonzero usual primary classes. The unknown occurrence of finite entire primary groups for infinitely many study primes is not settled by the minimum degree.
