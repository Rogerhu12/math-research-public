# R1666 — A single coefficient ring bounds the total auxiliary length

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-the-sum-of-all-single-conductor-lengths-and-a-terminal-derivative-in-one-fixed-coefficient-ring.md)。以下保留全部证明正文。

# The sum of all single-conductor lengths and a terminal derivative in one fixed coefficient ring

**Proved.** Let $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-11})$ and take an initial pair $i,p$ as in [the no-loss flag](../notes/2026-12-10-a-no-loss-heegner-flag-in-every-residual-dimension-and-an-upper-bound-from-one-initial-trace.md). Put $n=d-2=\dim\Sha(E/\mathbf Q)[p]>0$. Keep the **same** single trace kernel $H=H_i$ and the same ring $\mathcal O=\mathbf Z_p[\zeta_p]$ throughout. Write $w=\sigma_i-\sigma_i^{-1}$ and let $b<(p-1)/2$ be the order of the nontorsion initial trace $R_i$. Let $e_1,\ldots,e_n$ be the lengths of the actual usual group $C=\Sha(H/F)[p^\infty]$ over $\mathcal O$. They are even and at most $b$ by [the single-conductor theorem](../notes/2026-12-10-the-full-finite-group-of-the-single-trace-kernel-at-order-two-and-the-vanishing-test-for-its-asymmetric-cubic.md). Then
$$
              \boxed{\qquad n\le \tfrac12\sum_{\alpha=1}^n e_\alpha
                                   \le b .\qquad}                     \tag{1}
$$
Moreover one can keep the initial conductor and add $n$ new distinct conductor primes so that the integral product of their first derivatives applied to the full trace has $w$-order at most $b-\frac12\sum e_\alpha$ in the old trace kernel upstairs. In particular equality on the right of (1) implies that a genuine ordinary $(d-1)$-prime Kolyvagin class at this $p$ is nonzero modulo $p$. It thus suffices for the [exact original length formula](../notes/2026-12-10-all-original-primary-lengths-from-the-actual-heegner-derivatives-in-arbitrary-residual-dimension.md). This criterion uses the total length, not just the largest elementary divisor.

## Products in the fixed old lattice

Set $M=p-1-b>b$ and $R=\mathcal O/(w^M)$. All new primes are inert in $F$ and in the CM field, with $p\parallel\ell+1$, primitive negative point value, and their degree-$p$ ring class fields split at the bad and study places. Each also splits in the other fields over $F$, including $D_i$. For a finite set $J$ of new primes let $L_J$ be the compositum of their single-prime fields over $F$, and $U_J$ the full trace of the conductor $\ell_i\prod_{j\in J}\ell_j$ point to $D_i L_J$. Every coordinate norm is zero. Write
$$
                 P_J=\prod_{j\in J}D_1^{(j)} U_J
                           \ \in H(L_J)^\wedge_p,\qquad
                 D_1^{(j)}=\sum_{h=0}^{p-1}h\sigma_j^h .
$$
In particular $P_\varnothing=R_i$. Let $\delta_J$ be the $w$-order of this point. Use $+\infty$ for zero. There is no $p$-torsion since the extensions are abelian over $F$ and the CM residual representation is absolutely irreducible over $F$. All calculations in the completed lattices at finite Kummer level can equivalently be performed with ordinary representatives after clearing prime-to-$p$ indices.

Use the Selmer group $\mathcal S_m(J)$ for $H[w^m]$ with its usual conditions except at $J$, where we use the kernel of restriction to the local degree-$p$ ramified field. For $m\le p-1$ at a new prime the coefficient module is constant, free of rank two over $\mathcal O/(w^m)$: the old field splits and the elliptic residual representation is trivial locally. The two local conditions are complementary finite and transverse free planes over this ring. They are self-annihilating for the isogeny duality using the skew identification $H^\vee\to H$. Indeed the finite and transverse cocycles each factor through one cyclic direction, the cup of two such degree-one classes in that same direction vanishes for odd $p$, and each has half the local order. They pair perfectly with one another. Their identifications at $m=1$ are the switched conditions used in the flag.

For any $a\le\delta_J$, $a+m\le p-1$, the $w^m$-Kummer class of $P_J/w^a$ descends uniquely to a class in $\mathcal S_m(J)$. Here and below taking $a=0$ allows $P_J=0$. For each $j\in J$ use the correcting cocycle with value
$$
       \phi(\sigma_j)=\frac p{w^{m+a}}
                    \prod_{h\in J\setminus\{j\}}D_1^{(h)} U_J .
$$
These are integral because $p$ has order $p-1$ on the old lattice. They have zero coordinate norms and satisfy the commuting relations: applying $\sigma_k-1$ for another coordinate replaces the corresponding derivative by $p$ in either order. The $w^m$ multiple of the correction is the coboundary of $P_J/w^a$. Thus subtracting it from the coboundary of a division point gives the descent. Restriction on these coefficient classes is injective by the absence of residual invariants. Away from $J$ the class is finite by splitting at the initial and fixed places and unramified descent at the other good places. At a member of $J$, the $p$-part of the reduction of the split sum-zero group is $(\mathcal O/p)^2$; the corresponding derivative reduces to multiplication by $p(p-1)/2$ and hence to zero. Thus $P_J/w^a$ is locally divisible by $w^m$ upstairs and the class is transverse. This also proves the assertion with any of the other new coordinates present: they split at the place in question.

## A fresh prime and the exact transverse order

Suppose $\delta=\delta_J\le b$ and put $Q=P_J/w^\delta$. Its descended Kummer class at level $M$ has order $w^M$, since its image at level one is nonzero by primitivity upstairs. Choose a fresh prime $j$ detecting this residual class in its finite localization. In particular the local reduction of $Q$ on the split old product is primitive over $\mathcal O/p$. The evaluation can be taken at a chosen prime of $L_J$ above $j$; injectivity of the comparison between the residual Kummer class and reduction modulo $w$ here is just the split local point Kummer sequence. The point $P_J$ specializes to $w^\delta$ times a primitive vector.

Put $J'=J\cup\{j\}$. For the descent of $P_{J'}/w^a$ at precision $m$, the singular value at $j$ in the displayed descent calculation is, up to an invertible orientation,
$$
                -g_j\operatorname{Fr}_{\ell_j}
                            \operatorname{red}_j(pP_J/w^{m+a}),
           \qquad g_j=(\ell_j+1)/p .
$$
This uses the integral operator $p/w^{m+a}$ **before** reduction. The marked Heegner specialization is taken on the entire vector of old translates, so the other derivatives commute with the comparison. A compatible choice of markings suffices; the Kummer descent gives the same order at every compatible choice. The Frobenius in the residue comparison is invertible and acts coordinatewise, or with an invertible permutation preserving the uniformizer filtration. Thus the length of the singular value is
$$
                           \max(0,m+a-\delta).                        \tag{2}
$$
Indeed its reduction has order $p-1-m-a+\delta$ in a free module over $\mathcal O/p$, with zero if that order is at least $p-1$. The local coboundary of a division contributes no inertia value since the division can be taken upstairs and inertia fixes reduction there.

Taking $a=0$ and $m=\delta+1$ shows $\delta'=\delta_{J'}\le\delta$. Otherwise the Kummer class would be zero upstairs, hence zero downstairs, contradicting (2). Now take $a=\delta'$ and $m=M$. With $\Delta=\delta-\delta'$ we obtain an element of the new transverse image of length $M-\Delta$, where $M>b\ge\Delta$.

Let $I$ be the old finite image at $j$ of $\mathcal S_M(J)$ and $I'$ the new transverse image of $\mathcal S_M(J')$. Denote length over $\mathcal O$ by $\ell$. These images annihilate one another by global reciprocity and self-duality of all common local conditions. They lie in perfectly paired planes of length $2M$. We have
$$
              \ell I'\ge M-\Delta,\qquad
              \ell I\le 2M-\ell I'\le M+\Delta .
$$
Both localization kernels are the same strict group. Consequently
$$
            \ell\mathcal S_M(J)-\ell\mathcal S_M(J')
                  =\ell I-\ell I'\le2\Delta .                        \tag{3}
$$
No equality assertion about an unknown intermediate Selmer group or the exact fiber of the relaxed image is needed.

## Ending with one residual line

Start with residual dimensions $(d-1,0)$ for $\mathcal S_1(\varnothing)$. At each step choose $j$ detecting the primitive residual class just constructed and giving nonzero finite image on **each** nonzero residual sign group, also keeping $T_-$ primitive. The class to be detected has at least one nonzero sign projection. These are finitely many nonzero tests on the positive and negative residual translation spaces; at most four proper hyperplanes need be avoided. The Chebotarev and commutator-free first-level argument of the flag applies even to classes transverse at the earlier primes. It also imposes the exact valuation one of $\ell_j+1$ and splitting at the fixed places. The two sign dimensions therefore evolve by lowering the positive one by one and replacing the negative dimension $0$ by $1$ or $1$ by $0$, by the finite/transverse switch in the hyperbolic plane. After $n$ steps they are $(1,0)$.

At each step the $w$-kernel of $\mathcal S_M(J)$ identifies with $\mathcal S_1(J)$. Indeed globally the coefficient sequence is exact on the required kernels by absence of invariants. At the ordinary places the pullback of the finite condition is the finite condition by the Kummer sequence for the point group of $H$. At the transverse places the local representation is constant, so pullback of the restriction kernel also gives exactly the restriction kernel. Thus at the terminal step $\mathcal S_M(J)$ has length exactly $M$, by the primitive class already constructed and the single residual dimension. Initially its length is $M+\sum e_\alpha$ by the actual point rank one and $e_\alpha\le b<M$. Summing (3) gives
$$
                \sum e_\alpha\le 2(b-\delta_J).
$$
This proves (1) and the derivative bound. If equality holds in the upper bound of (1) then $\delta_J=0$. The residual $w$-Kummer class of $P_J$ restricts over $D_i L_J$ to the ordinary Kummer class of $D_1^{(i)}P_J$, up to a nonzero scalar. This is exactly the full product of first derivatives, as the prime-to-$p$ trace cosets are included. By Kummer injectivity it is nonzero. The resulting tuple has $1+n=d-1$ primes, as required.
