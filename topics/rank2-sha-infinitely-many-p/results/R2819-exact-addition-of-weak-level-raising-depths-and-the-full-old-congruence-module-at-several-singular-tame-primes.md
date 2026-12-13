# R2819 — Exact addition of weak level-raising depths and the full old congruence module at several singular tame primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-exact-addition-of-weak-level-raising-depths-and-the-full-old-congruence-module-at-several-singular-tame-primes.md)。以下保留全部证明正文。

# Exact addition of weak level-raising depths and the full old congruence module at several singular tame primes

Let $B=E_{2025}$ with primitive conductor $N_B$ and normalized rational newform $f_B$. Use distinct fine primes $q_i$, $1\le i\le k$, $Q=\prod_iq_i$, $a_i=a_{q_i}(B)$ and $D_i=(q_i+1)^2-a_i^2$. Let $t$ be sufficiently large, $t\nmid N_BQ$, with a fixed exceptional set independent of the $q_i$ and their number. Put
$$
          b_{i,\epsilon}=q_i+1+\epsilon a_i,\qquad
          d_\epsilon=\sum_i v_t(b_{i,\epsilon_i})
                   \quad(\epsilon\in\{+1,-1\}^k).
$$
All $b_{i,\pm}$ are positive integers. Take $L=H^1(X_0(N_BQ)(\mathbf C),\mathbf Z_t)$ with its perfect cup pairing. Let $M$ be the image of all $2^k$ degeneracies of the rank-two integral $B$-isotypic lattice at its primitive level. Then $M$ is saturated and
$$
 \boxed{\quad
    L/(M+M^\perp)
      \ \simeq\ \bigoplus_{\epsilon\in\{\pm1\}^k}
                  \left(\mathbf Z_t/t^{d_\epsilon}\mathbf Z_t\right)^2 .
       \quad}                                                            \tag{1}
$$
The summands are the eigenspaces for the normalized Fricke operators at the $q_i$, with the signs indicated. In particular the exponent of the whole quotient has valuation $\sum_i\max_{\delta=\pm1}v_t(b_{i,\delta})$. If $t\mid\gcd_i(q_i-1)$ this equals $\sum_i v_t(D_i)$.

Let $Y_\epsilon$ be the characteristic-zero sign-$\epsilon$ space spanned by packets new at **at least one** of these primes. Use the image on $Y_\epsilon$ of the good integral Hecke algebra at $N_BQ$, generated away from $N_BQt$. For $d_\epsilon>0$ there exists a homomorphism
$$
                \mathbb T(Y_\epsilon)\longrightarrow
                           \mathbf Z/t^{d_\epsilon}\mathbf Z
$$
sending every good $T_s$ to $a_s(B)$. This depth is exact: no such homomorphism to $\mathbf Z/t^{d_\epsilon+1}$ exists. One may also include the modular Hecke index $t$ in this statement. The weak eigencharacter can combine packets new at different subsets. Its modulus can exceed the maximum depth of every individual one-prime test, without the construction giving one classical eigenform or a system new at every $q_i$.

## The primitive lattice and its dual

At the fixed level $N_B$ the rational $B$-projector preserves the integral cohomology and splits it orthogonally after finitely many exclusions, by semisimplicity and self-duality of the rational trivial-character system. Its integral image $L_B$ has rank two and perfect cup pairing. Here primitivity of the level gives multiplicity one in the holomorphic space. Exclude the finite old congruences with other distinct primitive systems. The representation $B[t]$ is absolutely irreducible for all sufficiently large $t$ by CM inertia and conjugation.

Let $I:L_B^{\,2^k}\to L$ be the composite of the two degeneracy pullbacks at all the $q_i$. Its reduction modulo $t$ is injective. Indeed at each intermediate level $N_B\prod_{j<i}q_j$, the kernel for the two Jacobian pullbacks is the antidiagonal Shimura subgroup by [Ribet, *Congruence relations between modular forms*, Theorem 4.3](https://math.berkeley.edu/~ribet/Articles/icm.pdf). Its $t$-torsion is Eisenstein, since it is of multiplicative type with constant character group, so cannot contain a copy of the absolutely irreducible non-Eisenstein system $B[t]$. Equivalently the two cohomology pullbacks jointly inject after localization there, using the Jacobian Kummer description in weight two and the harmless common Tate twist. This argument applies at each intermediate level even when $t$ divides the order of its group of diamonds. The composite therefore stays injective modulo $t$. In particular $M=I(L_B^{\,2^k})$ is saturated in $L$.

The pull-push matrix for one prime $q_i$ has diagonal entries $q_i+1$ and off-diagonal entries $T_{q_i}$. Pullback and trace at distinct primes commute with the other good correspondences. Hence
$$
             I^*I=\bigotimes_{i=1}^k
                  \begin{pmatrix}q_i+1&a_i\\a_i&q_i+1\end{pmatrix}
$$
on the copies of $L_B$. One can check inductively: the new pull-push matrix acts on each preceding degeneracy by the same $a_i$, so tensors the preceding Gram form with the displayed local matrix. Here $I^*$ is the adjoint for the perfect pairings on $L$ and on the direct sum of the $L_B$. Since $I$ is saturated, $I^*:L\to L_B^{\,2^k}$ is surjective. Its kernel is $M^\perp$. The quotient in (1) is therefore the cokernel of $I^*I$. Taking the two eigenvectors $(1,\pm1)$ at every prime is an integral change of basis at odd $t$, and the local Fricke operator swaps the two degeneracies. The tensor of these eigenvectors has eigenvalue $\prod_i b_{i,\epsilon_i}$. This proves (1) with its sign and multiplicity assertions.

## The exact depth on the characteristic-zero partly new quotient

The cohomological quotient $H=L/(M+M^\perp)$ is a quotient of the projected lattice $e_BL$ modulo $M$, where now $e_B$ is the rational projector to the full $B$ degeneracy span at level $N_BQ$. It is also a quotient of $(1-e_B)L$ modulo $M^\perp$; both identifications follow by projection from $L$. The good Hecke action on $H$ is consequently scalar through the eigenvalues of $B$ and also factors through its good Hecke action on the rational complement. More precisely localize at the residual $B$ system. All other fully old eigensystems have already been separated at the fixed primitive level, independently of $Q$. Thus within this localization every packet in the complement is new at some $q_i$. Restriction to any Fricke sign is integral, since $2$ is invertible and these commuting involutions preserve the lattice and commute with the good operators. The sign-$\epsilon$ part of $H$ has annihilator $t^{d_\epsilon}$ by (1). It follows that the scalar $B$-character modulo $t^{d_\epsilon}$ factors through $\mathbb T(Y_\epsilon)$. Including $T_t$ also preserves the cohomology lattice and the two projected rational spaces, so the same argument applies in that algebra.

For the reverse bound use the $t$-adically integral tame Frobenius operators $\Theta_i$ of [the multilevel branch theorem](../notes/2026-12-12-a-multilevel-branch-discriminant-and-one-bounded-hecke-array-for-the-genuine-diagonals-at-several-moving-conductors.md). Integrality here only needs $t\ne q_i$, by approximation with primes outside $N_BQt$. On a packet of sign $\epsilon_i$ new at $q_i$, its value is $-\epsilon_i(q_i+1)$. Thus
$$
                         \prod_i(\Theta_i+\epsilon_i(q_i+1))
$$
vanishes on $Y_\epsilon$. Its value on $B$ is $\prod_i(a_i+\epsilon_i(q_i+1))$, with valuation exactly $d_\epsilon$. Any deeper common character on the good algebra would contradict these two values. This proves exactness, including the case $d_\epsilon=0$ where even a residual common character is excluded.

## The common unsigned projector and its scalar denominator

At the angular level $\Gamma_1(N)\cap\Gamma_0(Q)$ write $e_Q$ for the rational projector to all degeneracies of the fixed old $K$-CM systems, with $K=\mathbf Q(\sqrt{-3})$. If $t\mid\gcd_i(q_i-1)$ and $t$ avoids the fixed exclusions, its exact denominator ideal in the good $\mathbf Z_t$-Hecke order, with or without $T_t$, is
$$
                      \left(\prod_iD_i\right)\mathbf Z_t .                 \tag{2}
$$
The [common product projection](../notes/2026-12-12-a-multilevel-branch-discriminant-and-one-bounded-hecke-array-for-the-genuine-diagonals-at-several-moving-conductors.md) gives the upper bound. For the lower bound restrict to $X_0(N_BQ)$: pullback from this curve to the angular level is saturated at $t$ by push-pull, since the index of this change of fixed old level is independent of $Q$. Inside the residual $B$ summand, $e_Q$ restricts to $e_B$ because no other fixed old system is congruent for large $t$. Integrality of $u e_B$ forces $u$ to annihilate $e_B L/M$, whose exponent is given by (1). Since $t\mid q_i-1$, at most one local sign is singular at each $q_i$, proving (2). This explains the factors from the other singular rows in the common unsigned projection. On any signed sector with every $b_{i,\epsilon_i}$ a unit, (1) instead gives integral separation of the $B$ degeneracy lattice there.

One fixed $C$ also gives $C(\prod_iD_i)e_Q$ in the **global** good Hecke $\mathbf Z$-order, without inverting the moving $q_i$. At all coefficient primes outside $Q$ use the product in the multilevel theorem with the fixed old polynomial $P$ acting as $C$ on the old $K$-CM packets and zero on other fixed old systems. For the coefficient prime $q_i$ itself observe that the residual ordinary unramified constituent of every fully old $K$-CM packet has Frobenius value $a_i\bmod q_i$. This is nonzero by ordinary splitting, and distinct from $\pm1$: on the fine ray the CM generator is $1\bmod720$, so $a_i\equiv2\bmod720$, and $|a_i|\le2\sqrt{q_i}<q_i-1$. In contrast every $q_i$-new packet has unramified constituent $\pm1\bmod q_i$ by the ordinary local theorem, with the other constituent ramified by the mod-$q_i$ cyclotomic character. Consequently the good $q_i$-adic idempotent $J_i$ for the residual ideals of the fully old $K$-CM systems kills every $q_i$-new packet. All other moving Frobenius operators $\Theta_j$, $j\ne i$, are good-order integral at $q_i$ by Chebotarev. The local integral expression
$$
                D_i J_i P\prod_{j\ne i}((q_j+1)^2-\Theta_j^2)
$$
has the desired values on all packets: every packet new at a moving prime is killed and the fixed old polynomial removes the unwanted fully old ones. Exclude the finitely many fixed indices used in $P$ from the moving primes as usual. Intersecting the integral orders at all coefficient primes yields the stated global claim. Neither the additive depth of a weak level-raising congruence nor its exponent in (1) gives nonvanishing of the original angular coefficient at a new study prime.
