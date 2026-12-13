# R3258 — Every even principal Pfaffian in the true-point table from central values at one native level, and isometric realization of the original finite Sha factors

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-every-even-principal-pfaffian-in-the-true-point-table-from-central-values-at-one-native-level-and-isometric-realization-of-the-original-finite-sha-factors.md)。以下保留全部证明正文。

# Every even principal Pfaffian in the true-point table from central values at one native level, and isometric realization of the original finite Sha factors

Fix $E:y^2=x^3+225$ (or its optimal representative), a sufficiently large split prime $p$, and $a\ge2$. Use $D_a=\mathbf Z/p^a\mathbf Z$, $S_a=\operatorname{Sel}_{p^a}(E/\mathbf Q)$, and $s=\dim_{\mathbf F_p}S_1$. Take the marked positive primes $Q=\{v_1,\ldots,v_s\}$ and the alternating matrix $A$ over $D_a$ of the [one-place Cassels–Tate formula](../notes/2026-12-13-the-full-weil-chatelet-kernel-in-a-classical-modular-subvariety-and-a-one-prime-formula-for-each-original-cassels-tate-coordinate.md). All $v_i$ are inert in the CM field and $v_p(v_i+1)=a$. There are $2^s$ genuine newforms **all of exactly the same native level** $N\prod_{v\in Q}v$. The private primes used to construct the point classes in the table do not occur in this common level.

Index these forms by $I\subseteq\{1,\ldots,s\}$ so that $g_I$ has $U_{v_i}=-1$ exactly at $i\in I$. Choose the coefficient place with completion $\mathbf Q_p$ supplied by the signed deformation construction. Write $G_I$ for its full usual discrete Selmer group at that place, $A_I$ for the principal submatrix on $I$, and
$$
   \nu_I=v_p\big(L(g_I,1)/\Omega_{g_I}^{+,\rm can}\big),\qquad v_p(0)=+\infty.
$$
We have
$$
              G_I[p^a]\simeq\ker(A_I:D_a^{I}\to D_a^{I}) .                 \tag{1}
$$
In particular, for every even $I$ the following equality holds, including the empty set:
$$
    \min\left(a,\frac{\nu_I-(s-|I|)a}{2}\right)
           =v_{p,a}\big(\operatorname{Pf}(A_I)\big),                       \tag{2}
$$
where $v_{p,a}(u)$ is the valuation in $D_a$, with value $a$ on zero, and $\operatorname{Pf}(\varnothing)=1$. The difference $(s-|I|)a$ is the sum of the rational Tamagawa valuations in the **native** form. In particular $\nu_{\varnothing}=sa$.

For a pair $i\ne j$ put $t_{ij}=v_{p,a}(A_{ji})$. Then
$$
 t_{ij}=\min\left(a,\frac{\nu_{\{i,j\}}-(s-2)a}{2}\right).
                                                                            \tag{3}
$$
For original mixed-order generators $\xi_i,\xi_j$ of depths $b_i,b_j$ with $b_i+b_j\le a$, the additive order in $\mathbf Q_p/\mathbf Z_p$ of their *classical* Cassels–Tate value is
$$
       p^{\,\max(0,b_i+b_j-t_{ij})}.                                      \tag{4}
$$
In particular these orders are recoverable entirely from central special values on one native level, with a zero central value in (3) giving $t_{ij}=a$. All periods and all assertions concerning groups of a newform refer to its specified coefficient place.

At a fixed $p$ write $F$ for the quotient of the original usual $\Sha(E)[p^\infty]$ by its maximal divisible subgroup, equipped with its perfect classical alternating pairing. For every orthogonal sum $F'$ of hyperbolic cyclic pairs of $F$, at sufficiently large depth the **same** native level supports a rank-zero form and a rank-one form whose *entire* primary Sha groups have pairing isometric to $F'$. This includes $F'=F$ and the zero group. On a newform use its perfect determinant self-duality at the coefficient place, normalized to transport to the original Weil pairing at depth $a$. Changing that normalization scales its form by a unit. No finite point conditions above depth $a$ on the old curve are needed in the comparison of pairings.

## Local conditions for the sign branches

The [all-sign lifting construction](../notes/2026-12-13-simultaneous-rank-one-modular-visibility-over-the-rationals-of-the-entire-original-usual-sha-at-any-finite-depth.md) has a block diagonal tangent system with a nonsingular two by two block for each paired set of positions. The choice of the markers for the [private-level construction](../notes/2026-12-13-simultaneous-higher-level-visibility-of-the-entire-original-truncated-sha-inside-classical-modular-jacobians-and-one-compatible-tower.md) imposed this property also on the pair of *both positive* candidates $(v_x,v_y)$ in each block. It gives exact nonzero monodromy at depth $a$ on each coordinate for all four target signs. We can therefore use only the $v$ candidates at the common native level and impose any choice of signs there. The resulting characteristic-zero representations are genuinely Steinberg everywhere on $Q$ and congruent to $T_pE$ modulo $p^a$. Differences in rational $U_v$ distinguish the forms even up to Galois orbit. The integral determinant identification on a rank-two lattice is unique up to a unit, and can be scaled to match that on $V_a=E[p^a]$.

Away from $Q$ the usual finite conditions on $V_a$ for $g_I$ equal those of $E$, by the weight-two finite-flat condition at $p$, the fixed old inertia and the good local calculations in the lifting construction. At each $v_j$ the finite condition for $g_I$ is the original finite line when $j\in I$ and the unique transverse isotropic singular line when $j\notin I$. By the linked point-table theorem, the full relaxed group has basis $z_i$, the actual Kummer classes of auxiliary rank-one newform points. A combination $\sum x_i z_i$ has old finite coordinate $h_j x_j$ at $v_j$, with $h_j$ a unit, and singular coordinate $h_j^{-1}(Ax)_j$. Thus $j\notin I$ requires $x_j=0$, and $j\in I$ requires $(Ax)_j=0$. Global residual irreducibility identifies the finite-depth usual Selmer with $G_I[p^a]$. This proves (1).

For the analytic input use the [integral main-conjecture transfer](../notes/2026-12-13-deep-congruences-transfer-the-integral-cyclotomic-main-conjecture-from-the-original-cm-curve-to-every-simultaneously-raised-ordinary-form.md) and the [rank-zero specialization](../notes/2026-12-13-the-minimum-absolute-central-value-valuation-of-genuine-steinberg-lifts-is-the-entire-original-truncated-selmer-length.md). The common residual unit root of these forms is nonanomalous at sufficiently large split $p$ for the fixed curve. The depth $a\ge2$ exceeds its cyclotomic $\mu$-invariant as in the transfer theorem. At $v_j$ with positive sign the monodromy has depth exactly $a$ and rational component valuation $a$. At negative sign Frobenius acts by $-1$ on the geometric component group; its rational group has no odd-primary part. Equivalently this is the nonsplit Steinberg component calculation. Old Tamagawa valuations vanish at sufficiently large $p$. Consequently
$$
       \nu_I=(s-|I|)a+\ell_{\mathbf Z_p}G_I,                               \tag{5}
$$
allowing infinite length and valuation. In particular finite $G_I$ implies nonzero complex central value. The residual absolutely irreducible lattice identifies the selected local Bloch–Kato group with the usual primary group of the modular abelian variety together with its point subgroup. The canonical plus period normalization is the one in the transfer and specialization.

## The Pfaffians and the two-prime coordinates

Over the principal ideal ring $D_a$, an alternating matrix of even size has a congruence normal form consisting of blocks
$$
      \begin{pmatrix}0&p^{t_k}\\-p^{t_k}&0\end{pmatrix},\qquad
                                0\le t_k\le a.
$$
Here $t_k=a$ denotes a zero block. One can split off successively an entry of smallest valuation by simultaneous elementary row and column operations, and group the remaining zero rows in pairs. Thus its kernel has two cyclic factors of length $t_k$ for each block; the truncated valuation of its Pfaffian is $\min(a,\sum t_k)$.

If all $t_k<a$, the full discrete $G_I$ cannot have an element of order $p^a$, by (1). It is exactly its displayed finite truncation, of length $2\sum t_k$. If some $t_k=a$, its truncation already has length at least $2a$. Equation (5) proves (2) in both cases. For two indices the single skew entry is the Pfaffian up to sign. Whenever $t_{ij}<a$, the entire specialized group is $(\mathbf Z/p^{t_{ij}}\mathbf Z)^2$, the form has analytic rank zero, and its normalized central valuation is $(s-2)a+2t_{ij}$. When $t_{ij}=a$ a nonzero central value has valuation at least $sa$. Formula (4) follows from the classical value $A_{ji}/p^{b_i+b_j}$ of the point-table theorem.

For example, for four indices the three numbers $t_{ij}+t_{kl}$, $t_{ik}+t_{jl}$, $t_{il}+t_{jk}$ bound the right side of (2) below by their minimum capped at $a$. If the smallest sum is unique and below $a$, it is the exact value. This is the ordinary four by four Pfaffian identity and the nonarchimedean triangle inequality; it relates central valuations of genuine two-change and four-change forms at this one level.

## Realizing the original paired finite factors

Let $p^e$ kill $F$ and take $a>2e$, still with $a\ge2$. Split the cofinite-type original Selmer group abstractly into its divisible subgroup and finite remainder. One may take the finite generators to lift a chosen hyperbolic decomposition of $F$: the original rational-point group tensored with $\mathbf Q_p/\mathbf Z_p$ is divisible, so it and the other divisible directions split off as abstract primary groups. The finite quotient carries the perfect alternating pairing, since the point and divisible Sha groups pair trivially. Use elementary generators with actual finite lengths $b_i$ for these pairs and depth $a$ for all divisible directions. Every finite hyperbolic pair has two generators of the same length, whose pairing has that full order. The generators of different pairs are orthogonal.

Let $I$ be the union of the chosen finite pairs defining $F'$. For each $i\in I$ with partner $i'$ we have $v_{p,a}(A_{i'i})=b_i$ by (4) at the level of the actual pairing. For $k\in I$ other than $i,i'$, orthogonality gives $A_{ki}\in p^{b_i+b_k}D_a$. All entries of column $i$ are divisible by $p^{b_i}$. After dividing each such column by $p^{b_i}$, choose any lifts of the divided elements to $D_a$. The resulting square matrix reduces modulo $p$ to a product of a permutation matrix for the partners and a diagonal matrix of units. It is invertible. It follows from (1) that the full $G_I$ has genuine cyclic factors generated at depth $a$ by $p^{a-b_i}z_i$, of respective lengths $b_i<a$. Equation (5) makes $g_I$ analytic rank zero, so these are all of its primary Sha. Their native Kummer representatives at their own depths are the reductions of $z_i$.

Choose one index $h$ of a divisible direction, which exists by the rank-two point group. Its column in $A$ is zero, by the kernel computation of the point-table theorem, and its row is zero by alternation. Thus
$$
      G_{I\cup\{h\}}[p^a]\simeq D_a\ \oplus\
                                     \bigoplus_{i\in I}\mathbf Z/p^{b_i}\mathbf Z.
$$
The corank of $G_{I\cup\{h\}}$ is at most one. It is odd: the perfect alternating determinant self-duality pairs all elementary factors of the finite quotient by the maximal divisible group by [Flach's theorem](https://doi.org/10.1515/crll.1990.412.113), and the displayed group has odd residual dimension. Hence the corank is one, and the finite remainder has exactly the displayed shorter lengths. The [ordinary rank-one converse used for the rank-one factors](../notes/2026-12-13-simultaneous-rank-one-modular-visibility-over-the-rationals-of-the-entire-original-usual-sha-at-any-finite-depth.md) applies with this same residual representation, semistability at the added primes and the negative global sign (an odd number of negative signs with an even total number of inert places). In that argument the augmentation-rank-one calculation after inverting $p$ depends only on the corank, so the finite remainder does not affect it. It yields analytic rank one and Mordell–Weil rank one over the coefficient field. Therefore the whole primary Sha is finite and has precisely the orders in $F'$.

It remains to compare the pairings and the actual short generators. In **either** branch the original reduction of $z_i$ to $V_{b_i}$ satisfies the new local conditions for $i\in I$. For two such indices, take its global lift $z_i$ through depth $b_i+b_j\le a$ in the common coefficient modules, exactly as in the point-table theorem. Outside $Q$ it already belongs to the new finite conditions. At a positive place it also does, since there it is singular. At negative places the new condition equals the old one at these depths. At any such place other than $v_j$ the second reduced class vanishes, including $v_h$ on the rank-one branch. Thus the defining Cassels–Tate expression for the new group has the identical single local contribution $A_{ji}/p^{b_i+b_j}$. It is exactly the entry of the original classical pairing after the indicated determinant normalization. In particular the subgroup generated by these short classes has perfect pairing isometric to $F'$. On passing to Sha none of its nonzero elements can map to zero, since point classes are in the radical of the Selmer pairing. Its order is already the entire finite group's order in both branches, proving the asserted isometry. The construction controls all original finite elementary pairs at each fixed study prime; it still permits an additional divisible part on the original curve.
