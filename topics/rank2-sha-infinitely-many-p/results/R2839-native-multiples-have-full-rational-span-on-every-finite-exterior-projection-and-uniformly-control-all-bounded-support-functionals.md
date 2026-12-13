# R2839 — Native multiples have full rational span on every finite exterior projection and uniformly control all bounded-support functionals

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-native-multiples-have-full-rational-span-on-every-finite-exterior-projection-and-uniformly-control-all-bounded-support-functionals.md)。以下保留全部证明正文。

# Native multiples have full rational span on every finite exterior projection and uniformly control all bounded-support functionals

Let $K=\mathbf Q(\sqrt{-3})$ and keep the genuine $Q_n,G_n$ and the strong prime $q$ of [the native local image](../notes/2026-12-12-two-consecutive-original-shells-generate-the-entire-native-local-image-and-a-nearly-linear-index-for-global-relations.md). Fix $k\ge1$ and write
$$
   \Gamma=\langle G_n:q^k\mid n\rangle,\qquad
   \mathcal Q=\langle Q_n:n\ge1\rangle .
$$
For each split exterior rational prime $l$ take one of the two valuations $v_\beta$, and use the same choice throughout. On norm-one elements the other valuation is its negative. Values at $q$ itself are zero on $\mathcal Q$.

**Theorem.** For every finite set $S$ of exterior directions, $\operatorname{div}_S\Gamma$ has finite index in $\operatorname{div}_S\mathcal Q$, where $\operatorname{div}_S x=(v_\beta x)_{l\in S}$. More generally, if $z_l\in\mathbf C$ and
$$
                    \sum_l |z_l|/\sqrt l<\infty ,
$$
then the additive functional $\chi(x)=\sum_l z_l v_\beta x$ on norm-one elements satisfies
$$
                      \chi(\Gamma)=0\quad\Longrightarrow\quad\chi(\mathcal Q)=0.       \tag{1}
$$
The sum defining $\chi(x)$ at any particular global element is finite.

For each $s\ge1$ there is a single positive integer $D(q,k,s)$ with the following stronger integral property, uniform in the primes in the support. Let $C$ be any abelian group and take at most $s$ elements $z_l\in C$ at distinct exterior directions, all others being zero. If $\chi$ kills $\Gamma$, then
$$
                            D(q,k,s)\,\chi(\mathcal Q)=0 .                            \tag{2}
$$
Thus for $C=\mathbf F_t$ and $t\nmid D(q,k,s)$ such a functional kills every original product. Over $\mathbf Z/t^h$, (2) bounds its entire image on the original products independently of $h$ and of where the support is placed. The native residue logarithm at a prime dividing $q-1$ is a character on units, with no given bounded-support presentation by exterior valuations.

## The two weight-one cuspidal factors

Write $M=720$. The integral old table is skew under simultaneous conjugation and under exchange of the two slots. In each slot its invariant projection under the old fifth norm-one rotations vanishes. For the first slot this is [the two angular frequencies](../notes/2026-12-11-two-angular-characters-of-the-entire-ordinary-table-and-its-exact-possible-valuation-strata.md), also used in [the singly depleted weight-two construction](../notes/2026-12-12-the-original-tame-self-pairing-as-a-good-prime-hecke-coefficient-of-a-weight-two-form-at-every-depth.md). The second slot follows by skew exchange. For $l\nmid M$, replacing $b$ by $\beta^j b$ in the old weight preserves both assertions. The functions $w(a,\beta^jb)$ belong to a fixed finite set of tensors, since they depend only on the old residue of $\beta^j$.

They can each be written as a finite sum of separated functions with zero invariant projection in each respective variable: apply the two projections onto the complements to an elementary-tensor decomposition. The unary norm theta series of each separated factor is a holomorphic cusp form of weight one at a common fixed tame level. In the finite Weil representation the fifth rotation commutes with modular transformations and fixes the zero vector, so the zero coefficient at every cusp vanishes. The level and the fixed finite set of cusp forms are independent of $l,j$.

Put $X=e^{2\pi iz}$ and define $F_\chi=\sum_{n\ge1}\chi(Q_n)X^n$. Counting powers of $\beta$ in the second coordinate gives an exact expansion in terms
$$
               z_l\, f(z)g(l^j z),\qquad j\ge1,                                    \tag{3}
$$
with boundedly many terms and bounded coefficients per $l,j$ from the finite list just described. This follows by writing $b=\beta^j b'$ separately for each power dividing $b$, with norm $l^j N(b')$. The individual weight-two terms have levels dividing a fixed old level times $l^j$ at $\Gamma_0(l^j)$, and in particular are spherical at $q$ whenever $l\ne q$. Enlarge the fixed old level to $\Gamma_1(N)$ as needed.

For weight two use the norm $\|F\|=\sup_{z\in\mathfrak H}(\operatorname{Im}z)|F(z)|$. Both weight-one cusp forms have bounded invariant supremum, and hence
$$
                       \|f(z)g(l^jz)\|\le C\,l^{-j/2}.                              \tag{4}
$$
The hypothesis in (1) proves absolute convergence in this norm; coefficients also agree termwise since their original sums are finite. Thus $F_\chi$ belongs to the norm completion of classical forms at finite levels away from $q$. This is where cuspidality in both slots is used.

## A repeated $U_q$-root at an unramified prime

Let $U=U_q$ act on expansions by selecting the terms with index divisible by $q$ and let $Vf(z)=f(qz)$. On holomorphic period-one functions $Uf(z)=q^{-1}\sum_{i\bmod q}f((z+i)/q)$ is bounded for the invariant norm. The multiplicative transform defining $G_n$ uses the coefficients $2(\mu*\mu)$. For $q\nmid m$ and $r\ge\max(k,2)$, invert the cofactor convolution in $\chi(G_{q^r m})=0$ by $\mathbf1*\mathbf1$ to obtain
$$
          \chi(Q_{q^r m})-2\chi(Q_{q^{r-1}m})+\chi(Q_{q^{r-2}m})=0 .
$$
This uses the values $1,-2,1$ of $\mu*\mu$ at $1,q,q^2$, and zero at higher $q$-powers. Applying the identity also at $r+v_q(n)$ gives an identity of functions
$$
                           U^{a}(U-1)^2 F_\chi=0,\qquad a=\max(k,2)-2 .               \tag{5}
$$

We explain passage to fixed finite levels because the level at the exterior primes in (3) is unbounded. For an old level $L$ prime to $q$ in the directed set of finite refinements of the tame level, normalized trace to $L$ is an averaging projection $P_L$ on the union of the spaces away from $q$. To define it on any form, pass to a common refinement before tracing. Trace is transitive and acts identically on forms already at level $L$. Its norm is at most one, since weight-two slash by a determinant-one matrix preserves the invariant supremum. The same construction retaining $\Gamma_0(q)$ at $q$ gives $P_{L,q}$. Normalized traces away from $q$ commute with $U$ on the $q$-stabilized spaces and with both degeneracy maps. This is the product double-coset identity: the averaging idempotent acts at the primes of the refinement and the $q$-operators act at $q$. Equivalently, on finite levels use representatives for the prime-to-$q$ trace with prescribed identity residue modulo any required power of $q$, by the Chinese remainder theorem for congruence subgroups. Both sides extend by boundedness. Consequently (5) holds for the classical $P_L F_\chi$. The images of the projections are finite-dimensional spaces of cusp forms and are closed in the norm. As the levels increase $P_L F_\chi\to F_\chi$, since any fixed finite partial sum is eventually fixed and the projections are contractions.

At finite level let $D_q$ be the diamond at $q$ and $T=T_q$ the ordinary unramified Hecke operator. The two degeneracies on the entire lower-level cusp space are linearly independent as a pair of maps: $f+Vg=0$ with $f,g$ in the lower level implies $f=g=0$. For example decompose into primitive newforms and their old translates. The indices of the lower-level translates are prime to $q$, whereas those for the second map are each multiplied by $q$, two disjoint lists in the usual newform basis. This applies componentwise in the old nebentypus. On their sum the weight-two formulas give the matrix
$$
                  U=\begin{pmatrix}T&1\\-qD_q&0\end{pmatrix}.
$$
It is invertible in characteristic zero. Hence (5), applied to a spherical form $F=P_LF_\chi$, gives $(U-1)^2(F,0)=0$. Its second coordinate is $qD_q(2-T)F$, so $TF=2F$. The first coordinate is $((T-1)^2-qD_q)F$. It follows that $(1-qD_q)F=0$. The diamond has finite order, and $q>1$, so $F=0$. Passing to the limit proves (1). The factor $1-qD_q$ explains the change in the argument at a coefficient prime dividing $q-1$ and trivial diamond.

For finite $S$, annihilators of the two projected groups in $\mathbf C^S$ now agree, so their rational spans agree. Their elements are integral, and $\Gamma\subset\mathcal Q$. The claimed finite index follows.

## Uniform bounded support over arbitrary abelian groups

Use the indices $b_l$ and the fixed integer $D$ of [the elimination by exact native multiples](../notes/2026-12-12-eliminating-exterior-prime-directions-by-genuine-multiples-up-to-a-set-smaller-than-every-logarithmic-density-bound.md), enlarging $D$ once to contain $4E_{c_y,y^{d_y}}(a_y)$ for every active type, including $d_y>1$. Discard directions whose valuations vanish on all the original products. There is a threshold $B=B(q,k,s)$ such that for any list of at most $s$ different directions of index greater than $B$, the first one in index order can be separated from the others by an element of $\Gamma$. Its valuation at the first direction is a nonzero divisor of $D$, and its valuations at the other listed directions are zero. For this assertion the group generated by $v_q(n)=k$ alone suffices.

Here are the details for the uniformity, including the sparse indices $c l^d$ with $d>1$. Start the bounded-shift construction (3) of the elimination with the least index on the list. Only other indices on this list need to be removed. Whenever a listed index enters the ensuing interval, add its difference to the prescribed competitors and kill the difference by an inert factor of exact valuation one. There are at most $s-1$ additions. The bounds on all offsets are independent of the list, since at each step its previous bounded offsets and the old and $q$-classes have finitely many possibilities. For sufficiently large indices the sole contributing summand at each listed index is its first $E_{c_y,y^{d_y}}$; the gap to the next summand tends to infinity also when $d_y>1$. Distinct large prime variables have distinct indices. This proves the assertion. In particular a functional with at most $s$ coefficients, all beyond $B$, annihilating $\Gamma$, has each coefficient killed by $D^s$. Isolate the first coefficient, multiply the functional by $D$, then continue with the shorter support.

Let $S_0$ contain the finite active directions of index at most $B$. Given $S_i$, by the rational result already proved choose finitely many elements of $\Gamma$ whose restrictions to $S_i$ span $\operatorname{div}_{S_i}\mathcal Q$ over $\mathbf Q$. Their integral span contains $m_i\operatorname{div}_{S_i}\mathcal Q$ for some positive integer $m_i$. Adjoin their entire finite supports to form $S_{i+1}$. Make $s+1$ such enlargements. For any functional as in (2), at least one difference $S_{i+1}\setminus S_i$ is disjoint from its support. Its restriction to $S_i$ alone then kills those test elements: the remaining coefficients are outside all of their supports. Thus $m_i\chi|_{S_i}$ kills all of $\mathcal Q$. The complementary part of $m_i\chi$ still kills $\Gamma$, has at most $s$ coefficients, and is supported beyond $S_0$. The preceding separation kills its coefficients after multiplying by $D^s$. Taking $D(q,k,s)=D^s\prod_{i=0}^s m_i$ proves (2).

This locates the finite-direction obstruction in the original multiplicative group. The integer in (2) can depend on $q,k,s$, and a native discrete logarithm can use an unbounded number of exterior directions as its modulus or precision changes. A global bound on the index of a fixed group inside $\Gamma$ does not follow from the equalities of its finite projections.
