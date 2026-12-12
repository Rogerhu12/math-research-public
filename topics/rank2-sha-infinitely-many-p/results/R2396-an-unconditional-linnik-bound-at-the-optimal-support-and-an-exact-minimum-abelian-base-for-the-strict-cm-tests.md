# R2396 — An unconditional Linnik bound at the optimal support and an exact minimum abelian base for the strict CM tests

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-an-unconditional-linnik-bound-at-the-optimal-support-and-an-exact-minimum-abelian-base-for-the-strict-cm-tests.md)。以下保留全部证明正文。

# An unconditional Linnik bound at the optimal support and an exact minimum abelian base for the strict CM tests

Use $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and the notation of [R2392](../notes/2026-12-12-exact-rational-prime-support-and-reduction-order-cost-for-detecting-every-strict-cm-class.md). Fix any nonempty finite set $P$ of good split primes $p>37$, depths $m_p\ge1$, and a schedule of the $d_p=\dim D_{p,1}$ active slots in $2t$ possible positions at each $p$, where $t=\max_p\lceil d_p/2\rceil$. At the $j$th rational auxiliary prime, let $a_{jp}\in\{0,1,2\}$ count the prescribed active slots at $p$. Write
$$
       n_j=\prod_{p\in P}(p-1)^{a_{jp}},\qquad
       M_j=\prod_{p\in P}p^{\,a_{jp}m_p+2}.
$$
The distinct rational primes attaining *both* minima in R2392 can be chosen with the unconditional individual size bounds
$$
                      \log\ell_j\ \ll_E\ n_j\log(2M_j).                 \tag{1}
$$
For instance at one study prime the cost for one active slot is $\ell\le p^{O_E(p(m+1))}$, and for both it is $\ell\le p^{O_E(p^2(m+1))}$. These are polynomial in the complete modulus $p^m$ at fixed $p$. They hold at the minimal number of rational places, with the sharp valuations of the actual rational point counts, and for any prescribed basis of projective residual rows in the active slots. The class number of a strict evaluation field and its absolute discriminant do not occur.

There is an exact field degree behind (1). For each $j$ a finite Galois test field $J_j/K$ records the required linear phases and the residual evaluations on the whole strict groups in the active slots. There exists an abelian subgroup of its Galois group meeting the prescribed Frobenius conjugacy class with index $n_j$, and every abelian subgroup meeting that conjugacy class has index at least $n_j$. The fixed field at equality is the compositum of the *residual* linear fields for just the active slots. It is independent of the depths $m_p$.

## The abelian base and its optimality

Suppress $j$. Distinguish the two orientations at each $p$ and regard a conjugate-slot evaluation at $v$ as the original-slot evaluation at $v^c$. For an active orientation $i$ above $p$, take its residual division field $F_{i,1}$ and the elementary abelian extension $U_i/F_{i,1}$ cut out by all the residual strict evaluations. Over $K$ the resulting action is affine with linear scalar $\psi_i\bmod p$ on the translation group $D_{p,1}^*$. In particular one can represent an element on each residual factor as $(u,e)$ with $u\in D_{p,1}^*$ and $e\in\mathbf F_p^\times$ after choosing cocycle representatives. All restricted evaluations occur by the finite duality argument in R2392. The extension $U_i/F_{i,1}$ is unramified everywhere, because the classes are strict at the old and study places and unramified elsewhere.

Let $B$ be the compositum of the active $F_{i,1}$, and $U$ the compositum of the corresponding $U_i$. Let $L$ be the compositum of the active linear fields to depth $m_p+1$ and the inactive linear fields to depth $1$. Put $J=UL$. The independent inertia factors at every study place show that $[B:K]=n$ as stated. Over $B$ the extension $U/B$ is abelian unramified, and $L/B$ is abelian as a subextension of the abelian $L/K$. Thus $J/B$ is abelian. The joint residual rows on the active coordinates remain unrestricted over $L$, by the two-scalar separation and duality of R2392. Equivalently $U\cap L=B$: the full translation product is the commutator subgroup of $\operatorname{Gal}(U/K)$, since the tame scalars act nontrivially on each summand, and $L/K$ is abelian.

Specify $g\in\operatorname{Gal}(J/K)$ by choosing active linear coordinates $1+p^{m_p}\bmod p^{m_p+1}$, inactive linear coordinates $-1\bmod p$, and the required nonzero row vectors on the active coordinates. Then $g$ fixes $B$. The image of $g$ in the active residual affine factor is $(u_i,1)$ with $u_i\ne0$. An element $(w,e)$ commuting with $(u_i,1)$ must satisfy $e u_i=u_i$, so $e=1$. Consequently the centralizer of $g$ fixes every active residual division field. Conjugating $g$ only rescales the nonzero rows, so the same statement holds on its entire conjugacy class. Every abelian subgroup meeting the class lies in $\operatorname{Gal}(J/B)$; the latter group itself is abelian and contains $g$. This proves the exact minimum index. It concerns the specified test field and the abelian-subgroup method.

## Conductors over the residual base

Let $D_B=|\operatorname{disc}(B)|$ and let $Q$ be the largest absolute norm of the conductor of a one-dimensional character of $\operatorname{Gal}(J/B)$. All such characters are products of characters from $U/B$ and $L/B$; this follows either from their disjointness or by extending a character from a subgroup of a product of finite abelian groups. The first characters are unramified, so the conductor is precisely that of the second character. Characters of $L/B$ extend to characters of $L/K$ when regarded on $\operatorname{Gal}(L/B)\subset\operatorname{Gal}(L/K)$; restriction in class field theory is composition with the idele norm.

Choose a fixed integral ideal $\mathfrak b$ of $K$ supported above the bad primes that bounds the old conductor of every character of all the linear CM division fields. To see this, take the fixed conductor of the algebraic CM Hecke character of $E/K$, together with its conjugate. Their restrictions to the old local units have fixed finite images and are trivial on the principal units of those fixed conductors. Every finite character obtained from this action has the same bound, including products at different study primes. At a study place the connected scalar on inertia is the local-unit character modulo the indicated power, up to choice of reciprocity convention; the opposite scalar is unramified. Thus the conductor of every $K$-character of $L/K$ divides
$$
       \mathfrak b\prod_{i\ {\rm active}}\mathfrak p_i^{m_p+1}
                      \prod_{i\ {\rm inactive}}\mathfrak p_i.
$$
Local norms send units congruent to $1$ modulo the extended ideal to units congruent to $1$ modulo the original ideal. For example take the determinant of multiplication on the integral lattice. Hence the pullback conductor over $B$ divides the extension of this modulus. It follows that
$$
       \log Q\le n\log\!\left(N\mathfrak b\prod_p p^{\,a_pm_p+2}\right).
                                                                         \tag{2}
$$
The analogous residual conductor bound for $B/K$, with only the active places occurring, and the conductor-discriminant formula imply
$$
              D_B\le \left(|D_K|N\mathfrak b\prod_p p^{a_p}\right)^n.
                                                                         \tag{3}
$$
Here the fixed old modulus can be enlarged once with no effect on (1).

In fact the maximum of the $p$-part of the absolute conductor norm is exactly
$$
               p^{\,n\{a_pm_p+(2-a_p)+a_p/(p-1)\}}.                    \tag{4}
$$
These maxima at all study primes are achievable simultaneously by one character. At an active place $B/K$ has tame inertia of order $p-1$, all its other factors being unramified there. A character of conductor exponent $m_p+1\ge2$ has last upper break $m_p$. After this tame base change the last upper break is $(p-1)m_p$, by the upper numbering change of base for a subgroup, and the conductor exponent is $1+(p-1)m_p$. The residue degrees over this place sum to $n/(p-1)$. At an inactive place $B/K$ is unramified and the largest linear conductor exponent is $1$. A character of exact conductor at each place can be formed on the independent cyclic scalar factors of $L/K$, choosing primitive wild characters at the active places and nontrivial tame characters at the inactive places. Other coordinates are unramified there and cannot lower any of these conductors. This gives (4); the elementary upper bound (2) suffices for (1).

## Finding all the actual rational primes

Apply [Thorner–Zaman, An explicit bound for the least prime ideal in the Chebotarev density theorem, Theorem 1.1 and equation (1-3)](https://doi.org/10.2140/ant.2017.11.1135) to $J/K$, the conjugacy class of $g$, and the abelian subgroup $\operatorname{Gal}(J/B)$. Their unconditional bound gives an unramified prime ideal of $K$ of absolute residue degree one, with rational norm $\ell$ satisfying
$$
            \ell\ll D_B^{694}Q^{521}
                         +D_B^{232}Q^{367}(2n)^{290(2n)}.               \tag{5}
$$
The implied constant is absolute and effective. Because $n\le\prod p^{a_p}$, (2)–(3) give (1). Every study prime is excluded by ramification of its residual connected linear field. At each old place all active strict classes have zero localization, so a nonzero active row with trivial residual linear coordinate is impossible there. Each scheduled $j$ has an active row: a prime $p_*$ realizing the maximum defining $t$ uses $d_{p_*}=2t$ or $2t-1$ slots, and hence at least one in every position. The degree-one prime ideals of this statement cannot lie over the ramified rational prime of $K$, which belongs to the old set. The resulting rational primes therefore split in $K$.

Assign the prescribed active basis vectors of R2392 and apply (5) separately at each $j$. The rational primes obtained are automatically distinct. Indeed two different positions between them use at least three basis vectors at $p_*$ when $t\ge2$. A single rational prime has only two available $K$-places and provides at most two lines in $D_{p_*,1}^*$. Interchanging the orientations and rescaling the vectors cannot give three independent lines. For $t=1$ there is no distinctness condition. This proves all assertions, with no exclusion-product dependence on earlier choices of primes.

At a single $p$, if more auxiliary rational primes are allowed, one can put each active row at a separate prime and use $n=p-1$ in every individual least-prime estimate. Distinctness in this alternative also holds by using the phase with precisely one active orientation at each prime: such a prime supplies only one active row line. Formula (1) is an upper bound for finding actual congruence tests of prescribed rank. To deduce finiteness of the original usual primary group at infinitely many $p$ one still needs an upper bound on the number of independent rows that extend to all depths at infinitely many $p$.
