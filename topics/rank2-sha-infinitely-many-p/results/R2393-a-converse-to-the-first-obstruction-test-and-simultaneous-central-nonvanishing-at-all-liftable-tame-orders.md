# R2393 — A converse to the first obstruction test and simultaneous central nonvanishing at all liftable tame orders

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-converse-to-the-first-obstruction-test-and-simultaneous-central-nonvanishing-at-all-liftable-tame-orders.md)。以下保留全部证明正文。

# A converse to the first obstruction test and simultaneous central nonvanishing at all liftable tame orders

Fix $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and a sufficiently large prime $r$ admitting one short regular auxiliary $q$ as in [the cardinality formula](../notes/2026-12-12-the-actual-toric-augmentation-order-gives-the-cardinality-of-the-entire-auxiliary-primary-group.md), with $q<r^2$. This is a relative density-one condition. Put $s=\dim_{\mathbf F_r}\operatorname{Sel}_r(E/\mathbf Q)$, an even integer with $2\le s<r-2$. For a primitive angular character $u$ of order $r$ on regular split primes use the first obstruction $D_u$ on the full original group constructed in [the minimum-degree theorem](../notes/2026-12-12-the-minimum-degree-of-the-genuine-joint-toric-period-equals-the-full-original-selmer-dimension.md). The local regularity is $6r\mid t-1$ and $r\nmid\#E(\mathbf F_t)$.

**Theorem.** Suppose every prime $t$ in the conductor of $u$ satisfies $r^2\mid t-1$. Then
$$
        D_u\ \text{invertible}
        \quad\Longleftrightarrow\quad
        v_{\zeta_r-1}(\Theta(u))=s ,                               \tag{1}
$$
where $\Theta$ is the unaveraged integral toric period at its actual conductor. The value at zero has infinite valuation. In the affirmative case, for **every** primitive regular squarefree-conductor lift $\theta$ of order $r^m$, $m\ge1$, with $\theta^{r^{m-1}}=u$, one has
$$
          v_{\zeta_{r^m}-1}\Theta(\theta)=s .                     \tag{2}
$$
Additional regular primes are allowed in the lift. Both individual central values on every primitive orbit are nonzero. On the corresponding reflection field the entire residual Selmer group is the restriction of the original one, and the top norm kernel has finite usual $\Sha$ with elementary $r$-primary group of dimension $s$.

For any fixed $b\ge2$ there is a positive-density supply of single primes $t\equiv1\bmod r^b$ satisfying (1) affirmatively. One may prescribe an arbitrary invertible alternating matrix in a fixed basis for the obstruction up to normalization of the local generator. In particular this supply does not require the auxiliaries to be short. The density may depend on both $r$ and $b$.

## The reverse implication from a different primitive orbit

If the period has valuation $s$, the [Selmer filtration](../notes/2026-12-12-one-finite-primary-group-calculates-the-entire-selmer-filtration-of-a-dihedral-tame-extension.md) gives a space of dimension $s$ with kernel of its nilpotent operator already of dimension $s$. The two-step calculation in the minimum-degree theorem then gives invertibility.

Conversely, assume $D_u$ invertible. Even without knowing anything about this central value, the residual Selmer group on the degree-$r$ reflection field is killed by $\tau=J(\sigma-\sigma^{-1})$ as proved in the minimum-degree theorem. Its kernel is the original Selmer group by ordinary restriction, local norm descent and quadratic invariants as in the filtration theorem. These descent statements only require regularity and absence of residual torsion. Thus its dimension is $s$.

The CRT description of the ring class group gives an order-$r^2$ character $\psi$ of exactly the same conductor with $\psi^r=u$. The unit index is prime to $r$. Its conductor avoids the short $q$ because $q<r^2$. Apply [uniform primitive nonvanishing](../notes/2026-12-12-uniform-primitive-nonvanishing-above-arbitrary-regular-tame-layers-and-their-exact-primary-orders.md) with this $\psi$ and the short direction $\chi$ at $q$. Choose any successful $\psi\chi^a$. Its top primitive norm kernel has primary length $d<r(r-1)$, and the associated reflection Selmer space has paired block lengths $b_i$ with
$$
        d=2\sum_i b_i,\qquad s=2\sum_i1,\qquad
        s=2\sum_i\min(r,b_i).
$$
Indeed the bottom field and the degree-$r$ field have the same residual dimension by the preceding paragraph. All $b_i=1$, so the **order-$r^2$** primitive period has valuation $s$.

To pass back to $u$, label the full conductor classes by exponents of $\psi\chi^a$ in $\zeta_{r^2}$ and write the resulting integral polynomial in $T=X-1$. Since $s<r-1$, reduction modulo $(r,T^{s+1})$ has exact initial degree $s$. Reducing the labels modulo $r$ gives precisely the character $u$ on the same class set, with the extra $q$ forgotten. This leaves that truncated polynomial unchanged since $(1+T)^r=1$ there. Removing $q$ by the conductor trace multiplies the smaller sum by a factor of augmentation $a_q-2$ modulo $r$, a unit. Thus the primitive period for $u$ itself has valuation $s$. The argument does not infer nonvanishing from algebraic rank zero alone.

For every higher lift in (2), reduce its labels in exactly the same truncated algebra. Each extra conductor factor projects by a trace with unit augmentation. The first surviving degree is again $s$, below the cyclotomic ramification degree. The primitive BSD calculation in uniform primitive nonvanishing applies directly: its proof after the valuation calculation uses only regularity, primitivity and the bound on this valuation. The filtration theorem now gives the claimed Selmer equality and the individual nonvanishings follow from the split toric formula. In fact this upward argument works for any direction of valuation $s$.

## Single-prime prescription with deep splitting

In the governing-cochain construction of the minimum-degree theorem enlarge the field of prescribed radicals by $\mu_{r^b}$. Over the residual division field the added Galois group is still an abelian $r$-group on which the scalar $-1$ acts trivially. The scalar lifts to an element of order two in the enlarged group above its order-two subgroup. It acts trivially on $\mu_{r^b}$ because it fixes $\mu_r$, and fixes the radicals by the same order-two argument. Joint Selmer evaluations are still surjective on the kernel, by disjointness of the scalar eigenspaces. The successive evaluation correction and commutators there prescribe an arbitrary alternating matrix while keeping the Frobenius on roots of unity unchanged.

For clarity, use just the fresh character in that argument, with zero old character. The split two-step extension at zero has zero obstruction: the split permutation set with reflection inversion has its constant basis letter fixed, and the projection to the constant coefficient has this local and global Kummer section. Equivalently take $y=0$ in the two-step coordinates; the inclusion by $\tau^{r-2}$ applied to this letter is a homomorphism over the base field, giving the required Kummer lift. Thus the increment computed by reciprocity is the whole obstruction at the fresh prime. The chosen scalar gives $\#E(\mathbf F_t)\not\equiv0\bmod r$ and the cyclotomic condition gives $r^b\mid t-1$. Chebotarev realizes each such prescription at positive density. Taking an invertible alternating matrix proves the last assertion.

These simultaneous results test the first obstruction in both directions at liftable conductors. They do not imply a uniform bound of two on the size of the matrix as $r$ varies.
