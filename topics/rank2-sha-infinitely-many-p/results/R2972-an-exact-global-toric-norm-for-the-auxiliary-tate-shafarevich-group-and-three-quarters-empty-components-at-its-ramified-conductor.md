# R2972 — An exact global toric norm for the auxiliary Tate–Shafarevich group and three quarters empty components at its ramified conductor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-an-exact-global-toric-norm-for-the-auxiliary-tate-shafarevich-group-and-three-quarters-empty-components-at-its-ramified-conductor.md)。以下保留全部证明正文。

# An exact global toric norm for the auxiliary Tate–Shafarevich group and three quarters empty components at its ramified conductor

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and $2/3<\beta<0.6759$. Take the $\gg_\beta X/\log X$ split primes $q\asymp_\beta X$ of [the logarithmically sharpened angular bound](../notes/2026-12-12-a-logarithmically-sharpened-three-quarter-bound-for-the-entire-auxiliary-primary-on-a-positive-proportion-of-split-conductors.md). Put $p=P^+(q-1)>X^\beta$ and $n=p-1$. Let $F/K$ be the cyclic angular field of degree $p$ and conductor $q$, $L$ a reflection subfield of $F/\mathbf Q$, and $B=\ker(\operatorname{Res}_{L/\mathbf Q}E\to E)$. Let $a$ be the actual unaveraged integral toric polynomial of [the toric cardinality formula](../notes/2026-12-12-the-actual-toric-augmentation-order-gives-the-cardinality-of-the-entire-auxiliary-primary-group.md), with the same fixed test vector and period convention, and put
$$
             N=\big|N_{\mathbf Q(\mu_p)/\mathbf Q}a(\zeta_p)\big|.
$$
All assertions concern sufficiently large retained primes. Here $p$ is the angular order, whereas $q$ is the ramified conductor.

**Theorem.** There is a fixed positive algebraic number $D_E$ for which
$$
             \#\Sha(B/K)=D_E^nN^2.                                      \tag{1}
$$
In particular a single finite set $S$ works for the equality
$$
       v_\ell\#\Sha(B/\mathbf Q)=v_\ell N\qquad(\ell\notin S)             \tag{2}
$$
for every retained pair, including both $\ell=p$ and $\ell=q$. All these usual groups are finite. The period correction at the two ramified places in (1) is exactly $q^{-n}$.

Put $H=K(\mu_p)^+$. The usual $\Sha(B/\mathbf Q)[q^\infty]$ is the orthogonal sum of its $n$ components at the places of $H$ over $q$. The proportion of these components that vanish is at least
$$
              \frac34+\frac{\log\log q-O_\beta(1)}{4\log q}.             \tag{3}
$$
The same proportion have zero full $q^\infty$-Selmer component. More generally, for any finite set of primes $T$ outside $S$, writing $s_p=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$ and $m_q$ for the number of nonzero $q$-components, one has, when $T$ omits $p,q$,
$$
  s_p\log p+2m_q\log q+
      \sum_{\ell\in T}v_\ell\#\Sha(B/\mathbf Q)\log\ell
       \le \frac{n}{2}\{\log q-\log\log q+O_\beta(1)\}.                 \tag{4}
$$

## The global point and component factors

The field $F/\mathbf Q$ is dihedral of order $2p$, cyclic over $K$, unramified outside the primes over $q$ relative to $K$, and totally tamely ramified at both of them. The two split local unit factors map to the angular quotient with inverse characters, each surjectively. At a nonsplit rational prime away from $q$ the unique prime of $K$ splits completely in $F/K$. Indeed its Frobenius in this unramified abelian extension is fixed by conjugation and simultaneously inverted, so is trivial. This argument includes primes ramified in $K/\mathbf Q$.

Choose two fixed distinct good inert rational primes, for example 11 and 17. Reduction at places of $F$ above them bounds the entire order of $E(F)_{\rm tors}$ uniformly. The residue fields are the fixed quadratic residue fields, and each reduction is injective on torsion of residue-prime-to order. Thus $\operatorname{Gal}(F/K)$ of prime order $p$ acts trivially on this bounded group for all sufficiently large $p$. In particular $E(F)_{\rm tors}=E(K)_{\rm tors}$ and this group has order prime to $p$.

Let $J$ be the integral augmentation lattice of the cyclic permutation module $\mathbf Z[C_p]$. Over $K$, $B$ is the twist of $E\otimes J$ by that cyclic action. Its dual has the dual lattice $J^\vee$, the quotient by the diagonal. Over $F$ both are integrally isomorphic to $E^n$. For $U=E(F)_{\rm tors}$ both $(U\otimes J)^{C_p}$ and $(U\otimes J^\vee)^{C_p}$ vanish. The diagonal projector $p^{-1}\sum s^i$ is defined on $U[C_p]$ and splits it into its constant part and its complementary part, the latter with no invariants. The angular nonvanishing gives analytic rank zero over $K$. The CM rank-zero theorem therefore shows
$$
                        B(K)=B^\vee(K)=0.
$$
For its application $B_K$ has endomorphism order $\mathcal O_K[\zeta_p]=\mathcal O_{K(\mu_p)}$: over $F$ the endomorphism algebra is $M_n(K)$, the centralizer of the cyclic action is $K(\mu_p)$, and the displayed maximal order already acts. The rank-zero theorem also proves finiteness of the entire usual group and the ordinary BSD cardinality formula. See [Burungale and Flach, Theorem 1.2 and Corollary 6](https://arxiv.org/pdf/2206.09874).

All bad primes of $E$ lie over $2,3,5$. They are nonsplit in $K$, so at their places $B$ is locally $E^n$. At good places away from $q$ it acquires good reduction over an unramified extension, hence has good reduction. At either place above $q$, let $W=\operatorname{Res}_{F/K}E$ locally. Its Néron model is the Weil restriction of the good Néron model along the local integer rings, by the Néron mapping property and smoothness of Weil restriction. Its special fiber is connected: evaluation on the residue field is onto the good elliptic special fiber, and reduction through the successive powers of the nilpotent ideal in $\mathcal O_F/q\mathcal O_F$ has vector-group kernels by smoothness. The diagonal and augmentation give mutually inverse isogenies up to multiplication by $p$ between $W$ and $E\times B$. Thus the geometric component group of $B$ is $p$-primary. For this prime, which differs from $q$, the component calculation of the toric cardinality formula identifies its geometric $p$-primary group with $E[p]$ with ordinary residue Frobenius action. Explicitly the torsion of inertia cohomology comes from
$$
                H^1(C_p,T_pE\otimes J)
                       = (T_pE\otimes J)/(s-1)\simeq E[p].
$$
The subgroup of inertia fixing $F$ acts trivially and its first cohomology with lattice coefficients is torsion-free. The residue Frobenius acts trivially on $C_p$, since $p\mid q-1$, and on its augmentation coinvariants. Its fixed subgroup on $E[p]$ is zero for the retained pairs. Indeed $p\mid\#E(\mathbf F_q)$ would give $a_q\equiv 2\bmod p$, hence $a_q=2$ by $p\gg\sqrt q$. The CM Frobenius in $\mathcal O_K$ would then be $1+k\sqrt{-3}$, giving $q=1+3k^2$ and $p^2\mid q-1$, impossible. Consequently the two rational Tamagawa numbers are one, and the entire Tamagawa product of $B/K$ is $C_E^n$ with $C_E=\prod_v c_v(E/K)$.

## The ramified integral period

Use the integral basis $e_i-e_p$ of $J$. A chosen invariant differential on $E$ gives a split exterior form on $B_F\simeq E^n$. It descends to $K$ because the determinant of the cyclic action on $J$ is one. In this form the complex volume is the product volume on the integral homology of $E^n$. In the ratio with $\Omega(E/K)^n$, the discriminant of $K$ cancels. At each unramified finite place the descended form has exactly the determinant index of the product form, by unramified base change for Néron models, including when the chosen differential is not minimal.

At a place $v\mid q$ compare first the complete permutation lattice for $W$. Relative to a minimal elliptic differential there its integral Lie lattice is $\mathcal O_{F_w}$ as an $\mathcal O_{K_v}$-module. The map into the split product is the matrix of the $p$ embeddings on an integral basis. The square of its determinant generates the discriminant of the extension, of valuation $p-1$ for a totally tamely ramified extension of degree $p$. Thus the split top form evaluated on a minimal Lie basis has $K_v$-normalized valuation $n/2$. Removing the diagonal leaves exactly the same excess valuation: the diagonal together with $e_i-e_p$ has index $p$, a $q$-unit, and the product isogeny induces an isomorphism on the integral Lie lattices since its composite with the return map is $[p]$. The contribution with this descended form to the normalized period is therefore $q^{-n/2}$ at each $v\mid q$. In particular the sign can be read from the local measure: a form $q^{n/2}$ times a minimal generator multiplies the measure by $q^{-n/2}$. This proves the exact equality
$$
                         \Omega(B/K)=q^{-n}\Omega(E/K)^n.              \tag{5}
$$

Write $c>0$ for the fixed algebraic constant in the normalized toric identity
$$
      L(E/K,\chi,1)/\Omega(E/K)=c\,|a(\chi)|^2/q\qquad(\chi\ne1).
$$
Artin formalism gives $L(B/K,1)$ as the product over all nontrivial angular characters. The product on the right is $c^n N^2/q^n$. Substitution of (5), the point groups and the Tamagawa factors in the rank-zero BSD theorem proves (1) with $D_E=c/C_E$. Enlarge $S$ to contain $2,3$ and all rational primes below any nonunit valuation of $D_E$. At every other prime restriction for the quadratic extension splits $\Sha(B/K)[\ell^\infty]$ into the rational groups for $B$ and its quadratic twist by $-3$. They are isomorphic on these primaries since componentwise CM multiplication by $\sqrt{-3}$ gives an isogeny of $3$-power degree to the twist. This gives (2).

## Self-dual components and the joint bound

Complex conjugation acts on $\mathcal O_K[\zeta_p]$ by conjugation on $K$ and inversion on $\zeta_p$. Hence $\mathcal O_H$ acts over $\mathbf Q$, with $[H:\mathbf Q]=n$. The product principal polarization on the Weil restriction induces on $B$ a polarization of $p$-power degree. Its Rosati action is complex conjugation on $\mathcal O_K$ and inversion on the cyclic generator, so $\mathcal O_H$ acts self-adjointly. The prime $q$ splits completely in $K(\mu_p)$, giving $n$ integral orthogonal idempotents of $\mathcal O_H\otimes\mathbf Z_q$. They split the finite usual primary group with its perfect alternating Cassels–Tate pairing. Perfection on each summand follows from self-adjointness and their sum being the identity. Thus any nonzero summand has order at least $q^2$. Since the rational Mordell–Weil group is zero the full $q^\infty$-Selmer group is the same as the corresponding primary group.

The [geometric mean estimate](../notes/2026-12-12-joint-fractional-moments-of-opposite-tame-central-values-and-logarithmic-decay-of-the-true-toric-mean.md) gives
$$
               1\le N\le\big(C_\beta\sqrt{q/\log q}\big)^n.
$$
Equations (2) and $2m_q\le v_q N$ give (3). The known polarization-kernel inequality $s_p\le v_p N$ for these pairs, unique factorization of the positive integer $N$, and the same upper bound give (4). In particular an additional nonzero component or any other large-primary divisor consumes part of the same bound available for $s_p$. The original $\Sha(E/\mathbf Q)[q^\infty]$ lies in the diagonal character of the permutation variety. The estimate (3) counts components of its complementary augmentation variety. Further arithmetic input is needed to control that diagonal or to force $s_p=2$ for infinitely many $p$.
