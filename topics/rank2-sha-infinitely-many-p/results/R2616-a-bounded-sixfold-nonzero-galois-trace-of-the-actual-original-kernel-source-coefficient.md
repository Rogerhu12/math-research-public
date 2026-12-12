# R2616 — A bounded sixfold nonzero Galois trace of the actual original-kernel source coefficient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-bounded-sixfold-nonzero-galois-trace-of-the-actual-original-kernel-source-coefficient.md)。以下保留全部证明正文。

# A bounded sixfold nonzero Galois trace of the actual original-kernel source coefficient

Fix the Eisenstein curve $y^2=x^3+225$, its field $K=\mathbf Q(\omega)$, the two independent rational source points of [R2612](../notes/2026-12-12-the-exact-old-eisenstein-function-and-its-robert-smoothing-in-a-nonzero-two-source-center.md), and either the exact old $G$ or its complete old $(11)$-smoothing in that note. For each sufficiently large study $p$ one can take a single test from its finite list and infinitely many depths for which the **normalized two-source determinant** is represented, up to a fixed unit basis factor, by one algebraic number $a_p\ne0$. It belongs to a finite abelian $M_p/K$ of degree **prime to $p$**. Its valuations at the study orientation are zero for the chosen test, and all its $M_p/K$-conjugates are integral there.

There exist six actual conjugates, repetitions allowed, such that the following scalar belongs to $K$ and is nonzero:
$$
            T_p=\operatorname {Tr}_{M_p/K}
                    \left(\prod_{i=1}^6\sigma_i(a_p)\right).
 \tag{1}
$$
The number of factors is uniform in $p$, the torsion orders and the moving field degree. It can be reduced to two or three under the character-support conditions below. One has the unconditional upper bounds
$$
 v_{\mathfrak p}(T_p)\ll p\quad(p\text{ ordinary}),\qquad
 v_{(p)}(T_p)\ll p^2/\log p\quad(p\text{ inert})
$$
with fixed implicit constants. In particular at each $p$ the same scalar is detectable at all sufficiently deep levels in the chosen phase. This is a diagonal trace of conjugates of the actual two-source coefficient, of degree six in that coefficient. No claim that it equals the unshifted quadratic angular coefficient is made.

## The moving fields have prime-to-study degree

At an ordinary $p=\pi\bar\pi$, the prime-to-$p$ torsion lift $H_R$ of the reduction of a rational point $R$ at the chosen orientation satisfies $[\pi]H_R=H_R$. Take $M_p=K(E[\pi-1])$. Its degree is at most $N(\pi-1)=\#E(\mathbf F_p)=O(p)$ by the CM scalar action. This order is prime to $p$ for all large $p$ by rational $3$-torsion and Hasse. Moreover $p$ does not divide the order of the **unit group** of $\mathcal O_K/(\pi-1)$. For a prime ideal factor $\mathfrak l$, $N\mathfrak l\le N(\pi-1)<2p$ for large $p$. Thus $p\mid N\mathfrak l-1$ would give $N\mathfrak l=p+1$. For large odd prime $p$ this is neither a rational prime nor the square of one: an equality $t^2=p+1$ gives $(t-1)(t+1)=p$. No residue-characteristic factor is $p$ either. The study place $\pi$ splits in this field since its Frobenius is the scalar $\pi$ on prime-to-$p$ torsion.

At inert $p$ the lift $H_R$ belongs to $E[p+1]$ because $a_p(E)=0$ and $\#E(\mathbf F_p)=p+1$. Take $M_p=K(E[p+1])$ of degree $O(p^2)$. Every rational prime $\ell\mid p+1$ is strictly less than $p-1$ for large $p$. Hence $p\nmid\ell^2-1$ and $p$ does not divide the unit-group order of $\mathcal O_K/(p+1)$. The place $(p)$ splits, since its Frobenius $[-p]$ is the identity on this full level. In either case the extension is abelian. The compositum with any fixed abelian marking still has prime-to-$p$ degree outside a finite set.

For ordinary $p$, choose one successful test in R2612 at one depth. The two source evaluations, after removing the common unit and the two target logarithms, use only the finite $\bar\pi$-orbits of $H_P,H_Q$. Keep the depth in this residue class modulo their period. The two coordinates use the $K$-rational functions $g,g^c$ at these same torsion arguments, with prefactors $1,\bar\pi$ from the primitive norm; the conjugate field of $M_p$ is unnecessary. Thus their determinant is one fixed nonzero $a_p\in M_p$ in this phase. At inert $p$ the entries are the chosen centered derivatives at $H_P,H_Q$. Their conjugates at this local quadratic place evaluate $g^c$ on the same $H_R$ since $H_R$ is rational over $\mathbf Q_p$. The difference of the two cross products equals the rational determinant times an unramified quadratic unit; take this algebraic difference for $a_p$. It is fixed at all depths. The orders of all conjugates of both source torsion points tend to infinity with $p$. Multipliers occurring in the phase are invertible on those orders (for the ordinary $\bar\pi$ action use $[\bar\pi]=[p]$ on these points). For any of the fixed nonzero dilations the resulting orders still tend to infinity. The prime-to-$p$ torsion reduction is injective, so no conjugate meets a fixed pole on reduction. This proves the asserted integrality.

## A trace lemma of uniform degree, and its sharpness

Let $M/K$ be **any** finite abelian extension with group $\Delta$, and $a\in M^\times$. Over $\overline K$ identify the étale algebra $M\otimes_K\overline K$ with the functions on the regular $\Delta$-set of embeddings. A nonzero vector on a character line is nonzero at every embedding, because the group acts transitively. The space spanned by all translates of $a$ is defined over $K$, and its character support is stable under $\operatorname{Gal}(\overline K/K)$. Fix any one character $\chi$ in its support, of order $n$. Every $\chi^u$ for a unit $u\bmod n$ is in the same orbit when $3\nmid n$, and at least all $u\equiv1\bmod3$ are allowed when $3\mid n$. Indeed $K=\mathbf Q(\mu_3)$; in the first case the two cyclotomic fields are disjoint by coprime conductors, and in the second case the congruence is exactly the restriction fixing $K$.

Choose six such unit exponents with sum zero modulo $n$. On the $3$-primary component use $1,1,-2,1,1,-2$. On the part prime to three use $1,-1,1,-1,1,-1$, and combine by the Chinese remainder theorem. The six indicated nonzero isotypic projections of $a$ have product a nonzero constant function, since their characters multiply to the trivial one. Its trace is nonzero. Each projection is a linear combination over $\overline K$ of actual translates of $a$. Expanding the product shows that for some six translates the trace of the product is nonzero already in $K$. When $3\nmid n$ one may just take $1,-1$. When $n$ is odd the triple $1,1,-2$ suffices. A trivial character in the support gives a nonzero single trace. This is a characteristic-zero assertion about actual traces; it does not assert unit valuation for a trace after reduction.

Six is the best possible uniform bound for arbitrary input to this lemma. Take $M=K(2^{1/6})$, cyclic of degree six: $X^6-2$ is Eisenstein at the inert prime $(2)$ and $K$ already contains $\mu_6$. For $a=2^{1/6}$ every conjugate is a sixth root of unity times $a$; a product of $k$ conjugates has zero trace for $1\le k<6$. This fixed abelian field lies in $K(E[m])$ for some $m$ by complex multiplication. It is therefore even contained in $K(E[\pi-1])$ for infinitely many ordinary study primes, by complete splitting in the fixed full torsion field, and the same trace example persists in the larger field by transitivity. This example addresses the general trace operation, not the extra restrictions on the specific coefficient $a_p$.

## The valuation budget

For any of the fixed rational functions used above, its absolute logarithmic height at any torsion point away from its poles is bounded by a constant independent of the order. For example bound the height for its pole divisor by a fixed multiple of an ample symmetric height plus $O(1)$, using the height machine and an ample difference; the symmetric canonical height of torsion vanishes. There are only finitely many tests. In the ordinary formula the additional scalar $\bar\pi$ has height at most $O(\log p)$, whereas the inert expression uses only fixed scalars. Heights of products and sums give $h(a_p)\ll\log p$ in the ordinary case and $h(a_p)\ll1$ in the inert case. All conjugates have the same absolute height. Writing $D=[M_p:K]$, the trace of the product of six in (1) consequently satisfies
$$
                  h(T_p)\le 6D h(a_p)+\log D .
$$
Any fixed normalization-unit factor can be absorbed in these estimates. Since $T_p\in K^\times$ is integral at the selected study prime, its valuation times $\log p$ is bounded by $[K:\mathbf Q]h(T_p)$, by the product formula. The field-degree bounds prove the claimed estimates.

The absolute Galois trace of the *product* can survive even if a separate trace in each factor vanishes. The degree here counts copies of the source determinant, each itself depending on two source evaluations of the original $G$ or its actual smoothing. Returning from this contraction to degree two in the original measure, or obtaining an appropriate unshifted nonzero projection, remains open.
