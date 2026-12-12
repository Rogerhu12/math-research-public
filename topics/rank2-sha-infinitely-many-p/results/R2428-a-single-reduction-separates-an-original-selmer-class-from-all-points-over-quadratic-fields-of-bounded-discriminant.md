# R2428 — A single reduction separates an original Selmer class from all points over quadratic fields of bounded discriminant

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-single-reduction-separates-an-original-selmer-class-from-all-points-over-quadratic-fields-of-bounded-discriminant.md)。以下保留全部证明正文。

# A single reduction separates an original Selmer class from all points over quadratic fields of bounded discriminant

Let $E:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. Fix a finite nonempty set $P$ of sufficiently large study primes of either CM type, exponents $m_p\ge1$, $N=\prod_{p\in P}p^{m_p}$, and classes $y_p\in\operatorname{Sel}_{p^{m_p}}(E/\mathbf Q)$. Write $p^{a_p}$ for the order of the image of $y_p$ in the usual $\Sha(E/\mathbf Q)$. At any good rational $\ell\nmid N$ the local finite Kummer images give one tuple
$$
                           z_\ell\in E(\mathbf F_\ell)/N E(\mathbf F_\ell)
$$
by the primary decomposition. A point of $E$ over a number field of degree at most two realizes this reduction if there is a degree-one place over $\ell$ at which its reduction represents $z_\ell$. Rational points are allowed with field discriminant one.

The least possible absolute field discriminant of a quadratic or rational point realizing $z_\ell$ is bounded uniformly in $\ell$ exactly when every $a_p=0$. It suffices to test only rational $\ell$ split in $K$. When some $a_p>0$, for every $B$ there are infinitely many single rational $\ell$ where none of the points over *any* quadratic field of absolute discriminant at most $B$ realizes the reduction. Nevertheless at every finite list of places one genuine imaginary quadratic point can realize all the reductions at degree-one places simultaneously.

Here is a conditional density with no upper bound on the number of quadratic fields or study primes. Let $L$ be the compositum of $K$ and all quadratic fields of absolute discriminant at most $B$. Require $\ell$ to split completely in $L$, in $L(E[N])$ and in the field of all $N$-division points of $E(L)$. This is a single finite Galois splitting condition over $\mathbf Q$. Among these rational primes, the exact relative density where $z_\ell$ has local primary order precisely $p^{a_p}$ at *every* study prime is
$$
                             \prod_{\substack{p\in P\\a_p>0}}(1-p^{-2})
                                       \ \ge\ \frac1{\zeta(2)}.           \tag{1}
$$
All $E(L)$-points reduce to zero in the displayed Kummer quotient on this phase. The bound in (1) concerns relative density; the density of the splitting phase itself can decrease with $B$ and $N$.

For related earlier results on positive-density detection in completed Selmer groups and finite subschemes see [Stoll, Finite descent obstructions and rational points on curves, Section 3](https://arxiv.org/abs/math/0606465). The competing points here comprise entire Mordell–Weil groups over all fields in a discriminant range, and the orders and the two-coordinate density are specified.

## Restricting the class and all the point groups

Write $D=L(E[N])$. The fields $L$ and $D$ are finite and Galois over $\mathbf Q$. The degree $[L:\mathbf Q]$ is a power of two. Restriction preserves the order of every odd-primary usual class, since corestriction times restriction is multiplication by that degree. This assertion works on the usual groups themselves before taking any local evaluations.

Over $L$ all endomorphisms from $\mathcal O_K$ act on $E$. At a split study prime choose both coefficient slots $R=\mathbf Z/p^{m_p}$ separately, with coefficient $V$ a free rank-one module in each slot. At an inert study prime use the whole $R=O_p/p^{m_p}O_p$, again with $V$ free of rank one. In each chosen slot let $W$ be the subgroup of $H^1(L,V)$ given by the slot of the Kummer image of $E(L)$, and let $S=W+R\,y$ for the slot $y$ of the restricted $y_p$. Then
$$
                                S/W\simeq R/p^{a_p}R.                   \tag{2}
$$
At a split prime the two usual components have the same order by conjugation, since the original class is rational and $L$ is stable under conjugation. Their maximum order is preserved by restriction, hence is $p^{a_p}$ on each slot. At an inert prime there is one unramified integer ring, and the order of the generator of a cyclic $R$-module gives exactly its length as in (2).

Over $K$ the full joint division field has independent full scalar factors on the two split slots and on the one inert slot at all study primes. This follows from the full connected inertia and unramifiedness of the other factors, as in [R2392](../notes/2026-12-12-exact-rational-prime-support-and-reduction-order-cost-for-detecting-every-strict-cm-class.md) and [R2416](../notes/2026-12-12-both-ordinary-and-supersingular-primes-in-one-quadratic-different-and-the-full-unramified-affine-field-tree-over-unramified-coefficients.md). Since $L/K$ is multiquadratic, $\operatorname{Gal}(D/L)$ contains the squares of this entire product. In each slot it therefore contains a central scalar differing from $1$ by a unit, and at split $p$ one can apply such a scalar independently to either slot. In the inert case the squares of the Teichmüller units still contain a generator of the unramified integer ring as a $\mathbf Z_p$-algebra: the squares of $\mathbf F_{p^2}^\times$ have order $(p^2-1)/2>p-1$ and contain an element outside $\mathbf F_p$. Lift it and use reduction and Nakayama. These facts apply for the indicated large $p$ at arbitrary depth.

Restriction from $L$ to $D$ is injective on every $S$ by the central scalar lemma and inflation-restriction. Cut out over $D$ the evaluations of all the restricted $S$. Its translation group in each slot is the whole $\operatorname{Hom}_R(S,V)$: restriction injectivity gives zero annihilator, the scalar group makes the evaluation image an $R$-submodule, and finite duality over $R$ gives surjectivity. One can check the duality directly on cyclic summands of a finite module over the principal finite local ring. Across different primes the primary parts separate. At a split $p$ the two projections separate using an independently chosen square scalar on one slot, since subtracting the identity there gives a unit on that slot and zero on the other. Thus all slots occur independently.

The joint field cut out by the subgroups $W$ is exactly the field generated over $D$ by the $N$-division points of $E(L)$. It is finite by Mordell–Weil and normal over $\mathbf Q$ since the whole point group is used. All the $S$ taken together are also stable under $\mathbf Q$-conjugation: each is generated by the appropriate slot of a rational class and all points, and conjugation exchanges split slots. In the splitting fiber for the $W$, the remaining translation group is the product of
$$
          \operatorname{Hom}_R(S/W,V)\simeq p^{m_p-a_p}V
$$
over all slots. This is the annihilator of $W$ in the full evaluation group just proved. Evaluating on a generator as in (2) realizes each value in the indicated subgroup exactly uniformly. Chebotarev applies at rational primes; the orders in (1) are invariant under all scalar, basis and conjugation choices. At split $p$, the two independent $\mathbf Z/p^{a_p}$ coordinates have order jointly $p^{a_p}$ with probability $1-p^{-2}$ for $a_p>0$. At inert $p$ the single unramified quadratic coordinate has residue cardinality $p^2$, giving the same probability. This proves (1). The identification with $E(\mathbf F_\ell)/p^{m_p}$ is the good prime-to-$\ell$ Kummer calculation. If all $a_p=0$, use the Chinese remainder theorem on $E(\mathbf Q)/N$ to choose one rational point realizing every local tuple. If some $a_p>0$, (1) excludes every point from every quadratic subfield of $L$ at the chosen $\ell$, since all these points are $N$-divisible on reduction there.

## An explicit quadratic point for each finite local request

Let $\mathcal T$ be a nonempty finite set of good odd rational primes away from $N$ and $2,3,5$, and choose any actual representatives $P_\ell\in E(\mathbf F_\ell)$ of the desired local tuples. Write $M=\prod_{\ell\in\mathcal T}\ell$ and let $C$ be the product of the $\ell$ with $P_\ell$ the point at infinity, using $C=1$ when this set is empty. We find a rational integer $A$ and take
$$
              P=\left(\frac{A}{C^2},\,\frac{\sqrt{A^3+225C^6}}{C^3}\right).
$$
For $\ell\mid C$ impose $A=1\bmod\ell$. The radicand is then a local square unit and the point reduces to infinity. For $P_\ell=(x_\ell,y_\ell)$ with $y_\ell\ne0$ impose $A=C^2x_\ell\bmod\ell$. The radicand is a nonzero square modulo $\ell$, with root of the desired sign $C^3y_\ell$. At each remaining finite point $y_\ell=0$, impose $A=C^2x_\ell\bmod\ell$ and lift that residue modulo $\ell^3$ so that
$$
                           A^3+225C^6=\ell^2\bmod\ell^3.
$$
The derivative $3A^2$ is a unit at these good primes. The resulting radicand is an actual local square with root reducing to zero. These conditions are independent by the Chinese remainder theorem, of combined modulus at most $M^3$. Take a sufficiently negative representative $A$ such that $A^3+225C^6<0$, with $|A|\ll M^3$; a single interval of that length beyond $-10C^2$ suffices after adjustment by the modulus. The field of the square root is genuinely imaginary quadratic, its discriminant has absolute value $\ll_E M^9$, and it splits at every requested prime. Choose the degree-one place giving the desired sign separately at each $\ell$. This proves the finite simultaneous approximation claim, also for specified actual points rather than just their Kummer classes.

For the complete inverse-limit Selmer group a rational-point approximation at a finite level may depend on that level. An integral class having nonzero image in the Tate module of the usual group has a finite level with positive $a_p$, to which the unbounded discriminant conclusion applies. A class coming from the completed Mordell–Weil group has rational representatives at every fixed finite level. Obtaining a uniform bounded-discriminant property for all the integral classes at infinitely many study primes would therefore address the original finiteness problem; finite local interpolation alone does not provide it.
