# R2401 — The genuine initial toric polynomial is the Selmer obstruction determinant on all deep split supports

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-genuine-initial-toric-polynomial-is-the-selmer-obstruction-determinant-on-all-deep-split-supports.md)。以下保留全部证明正文。

# The genuine initial toric polynomial is the Selmer obstruction determinant on all deep split supports

Use $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, a sufficiently large original prime $r$ in the density-one set of [the converse theorem](../notes/2026-12-12-a-converse-to-the-first-obstruction-test-and-simultaneous-central-nonvanishing-at-all-liftable-tame-orders.md), $V=E[r]$ and $S=\operatorname{Sel}_r(E/\mathbf Q)$ of dimension $s=2k<r-2$. Write $U$ for the direct sum of additive order-$r$ character lines at all regular primes $t$, namely good primes with $6r\mid t-1$ and $r\nmid\#E(\mathbf F_t)$. Write $U_2$ for the subspace supported on $r^2\mid t-1$. We work with polynomials on each finite support, compatible on common coordinate subspaces.

Let $H$ be the degree-$s$ initial form of the actual integer quaternionic period after reduction modulo $r$ and normalization by $\prod_t(a_t-2)^{-1}$ on the support. This is defined on $U$ by [the minimum-degree theorem](../notes/2026-12-12-the-minimum-degree-of-the-genuine-joint-toric-period-equals-the-full-original-selmer-dimension.md) and the genuine conductor trace. Equivalently $H(u)$ is the coefficient of $T^s$ on the cyclic specialization with the character labels of $u$, with the same normalization. Fix a basis of $S$.

**Theorem.** The first obstruction $D_u$ in the minimum-degree theorem is a linear function of $u$ with values in the alternating matrices on $S$. Its restriction to $U_2$ is onto. There is a single $c\in\mathbf F_r^\times$ with
$$
                       H(u)=c\det D_u \qquad(u\in U_2).           \tag{1}
$$
This is a polynomial identity, including all mixed coefficients. On all of $U$ there is a homogeneous polynomial $Q$ of degree $k$ satisfying
$$
         H(u)=\operatorname{Pf}(D_u)\, Q(u),\qquad
         Q|_{U_2}=c\operatorname{Pf}(D_u)|_{U_2}.                 \tag{2}
$$
On a finite-dimensional subspace of $U_2$ mapping onto the full matrix space the fraction of all vectors with nonzero initial form is exactly
$$
                        \prod_{i=1}^k(1-r^{1-2i}).               \tag{3}
$$
The translation stabilizer of $H|_{U_2}$ equals $\ker(D|_{U_2})$, of codimension $s(s-1)/2$. In particular codimension one, or proportion $1-1/r$ in (3), would force the original entire usual $r$-primary group to be zero. This does not establish either condition for infinitely many $r$.

## A simultaneous local lift proves linearity

Orient the permutation coordinates by a chosen reflection and use the same additive exponent convention on every support. For each $u$ the two-step extension $W_u$ has action
$$
        g(x,y)=(gx,gy+u(g)Jgx),\qquad J=[\sqrt{-3}].
$$
Its bottom copy is $V$ and the first coordinate is the top. We recall that a local class is allowed when its inclusion into the residual permutation module by $\tau^{r-2}$ satisfies the usual Kummer condition, where $\tau=J(\sigma-\sigma^{-1})$ for the cyclic shift $\sigma$. The preimage on the bottom and the image on top are both the ordinary finite conditions for $V$.

Fix finitely many independent character coordinates. Over $K$ use their common elementary abelian extension with group $G$, and over $\mathbf Q$ its reflection field. The norm to $E$ of the corresponding restriction of scalars is locally onto. At conductor primes the base local group is $r$-divisible. At unramified places use the connected reduction and formal traces, and multiplication by the degree on fixed component quotients. At $3$ inertia is a reflection with normalizer itself, since inversion on $G$ has no nontrivial fixed element. Thus there is a degree-one factor as at infinity. This proves the assertion also at the study prime.

For a local class of an $x\in S$ take one local point above its representing point by this norm and use its Kummer cocycle in $V\otimes\mathbf F_r[G]$. Its augmentation can be arranged to be the fixed literal cocycle for $x$ by subtracting a coboundary. Modulo the square of the augmentation ideal, each cyclic projection has top $x$ and bottom the linear evaluation of its degree-one component against $u$, followed by $J$. These projected lifts are allowed: the map to the cyclic permutation module comes from the intermediate norm, and the subsequent quotient and inclusion compose to the endomorphism $\tau^{r-2}$. Thus in the reciprocity formula for $D_u$ one can take the local cochains linear in $u$, including at $r$ and the old bad primes. Away from a finite set take unramified representatives. Global solutions of $dy=-u\cup Jx$ can also be chosen linearly by solving on a basis. This proves linearity, with value zero at zero.

## Alternation with the actual two-step local conditions

On the permutation module take the product Weil pairing, additively written. The endomorphism $\tau$ is self-adjoint because the two factors are skew-adjoint and commute. Pairing one lift from $W_u$ to the permutation module with $\tau^{r-2}$ times another gives a perfect alternating pairing on $W_u$: the radical upstairs is exactly the second power of the augmentation ideal times the module. The bottom is isotropic and the two cross terms are the same nonzero scalar times the Weil pairing in the coordinates above. Indeed the coefficient of the diagonal sum from $(\sigma-1)^{r-1}$ is one and $J^{r-2}J^{-1}$ is a scalar. The constant-letter self term vanishes since $(\sigma-\sigma^{-1})^{r-2}$ has zero constant coefficient in the group basis, by oddness.

The allowed local condition is isotropic for the induced cup pairing. For any two classes first lift their top classes through the cyclic local norm and project the resulting Kummer classes. These projected classes pair to zero by the upstairs Kummer isotropy and the endomorphism description. Any correction with zero top comes from a bottom finite class, by the preimage property in the minimum-degree theorem. It pairs trivially with all allowed classes by the cross-term formula and finite self-duality. This proves isotropy.

Take global two-step cocycle lifts of $x,t\in S$, with no local conditions imposed on their bottoms. The sum of the local pairings is zero by reciprocity. Subtract at each place the pairing of the two allowed local lifts. The bottom-bottom term vanishes and the two cross terms give the same nonzero factor times $D_u(x,t)+D_u(t,x)$, since the degree-one cup pairing with the alternating Weil form is symmetric on cohomology. This proves alternation at odd $r$.

## Recovering the polynomial

The deep single-prime prescription in the converse theorem realizes each alternating matrix up to scaling, hence gives surjectivity by linearity. Fix a finite-dimensional subspace $U_0\subset U_2$ mapping isomorphically onto the matrices. On every finite enlargement inside $U_2$ use the matrix entries as coordinates together with coordinates on a complement in the kernel. By the converse theorem $H$ is nonzero precisely at nonsingular matrices. Indeed the degree-$s$ coefficient is nonzero exactly at valuation $s$, since all lower coefficients vanish modulo $r$ and $s<r-1$. The [sharp finite-field Pfaffian theorem](../notes/2026-12-12-sharp-pfaffian-rigidity-for-functions-supported-on-the-singular-alternating-locus.md) gives (1) on the enlargement. The constant is fixed by any one nonsingular direction in $U_0$.

Enlarge $U_0$ now by arbitrary regular directions. Nonzero $H$ still forces a successful period of valuation $s$ and hence invertibility of $D_u$, by the forward implication which needs no liftability. The divisibility part of the finite-field theorem gives (2). Quotients on overlapping spaces containing $U_0$ coincide by cancellation of a nonzero polynomial. Restriction gives the identity on arbitrary supports.

The fraction in (3) follows by dividing $|\mathrm{GL}_{2k}(\mathbf F_r)|/|\mathrm{Sp}_{2k}(\mathbf F_r)|$ by $r^{k(2k-1)}$, or by successively choosing symplectic pairs. Finally, a nonzero alternating translation can be put into block normal form with first block a nonzero two-by-two alternating block. Choose a singular matrix with first block zero and the other blocks invertible before and after the translation, avoiding at most two scalars per block. The translate is nonsingular, proving the stabilizer assertion by surjectivity. All conclusions concern the normalized genuine toric polynomial. The square identity outside $U_2$ is not needed for (2) and is not assumed.
