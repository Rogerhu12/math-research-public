# Rank zero with common ramification in the actual cubic principal series

**Theorem (proved).** Let $K$ be imaginary quadratic, inert at $2$ and $p>37$. Let $\theta$ be a primitive cubic ring class character of conductor $pc$ with $(c,2p)=1$. Write $L/\mathbf Q$ for the $S_3$-extension it cuts out, $\rho=\operatorname{Ind}_{K}^{\mathbf Q}\theta$, and $g$ for the weight-one theta newform of this irreducible odd Artin representation. Let $F$ be a normalized newform of weight two, trivial nebentypus, exact level $2p^2$, with regular principal series at $p$ of inertia characters $\alpha,\alpha^{-1}$ on $\mathbf F_p^\times$, $\alpha^2\ne1$. Then
$$
           L(F\times\rho,1)\ne0
      \quad\Longrightarrow\quad
           A_F(L)\otimes\mathbf Q=A_F(K)\otimes\mathbf Q .            \tag{1}
$$
Only one embedding of the indicated newform is required. These are the factors and the actual cubic character required when the binary and rotation characters have product **ramified** at $p$ and unramified at two. The argument concerns $A_F$ itself with its Hecke field. It uses the general Selmer theorem and does not use the coprime-conductor elliptic-curve corollary.

## 1. The common Euler factor

At $p$ the ramified cubic is nontrivial on $\mathbf F_{p^2}^\times/\mathbf F_p^\times$. Thus $3\mid p+1$, and on inertia the two characters of $\rho$ have order three. Those of $F$ have orders dividing $p-1$. There is no trivial tensor constituent on inertia. The primitive local tensor factor is one. So is the factor in the series of [Kings–Loeffler–Zerbes, §2.7](https://arxiv.org/pdf/1503.02888#page=12), since the Dirichlet correction omits $p$ and $a_{p^j}(F)=0$ for all $j>0$.

The only common prime in the two levels is $p$: the Artin conductor is $|\operatorname{disc}K|(pc)^2$. At a prime bad for just one form, its Euler polynomial has degree at most one. The coefficientwise Dirichlet series there equals the tensor local series, by taking the unramified Euler series with argument multiplied by the one ramified parameter (zero in degree zero). Thus the interpolated complex value in §2.7 at $s=1$ with trivial character equals the value in (1).

## 2. A suitable auxiliary coefficient place

The local type at two is Steinberg up to unramified twist, so $F$ cannot be CM: its nonzero monodromy operator is impossible for induction from a character. Let $H$ be the abelian field cut out by all inner twists of $F$. It is unramified off $2p$, since both conjugate representations are unramified there and a ramifying twisting character would be nontrivial on their inertia. The only nontrivial abelian subextension of $L/\mathbf Q$ is $K$. As $|\operatorname{disc}K|$ is prime to $2p$, $H\cap L=\mathbf Q$.

Use [Studnia, Research in Number Theory 12 (2026), 59, Propositions 1.5 and 2.1](https://doi.org/10.1007/s40993-026-00718-1). Enlarge the coefficient field to include the Artin eigenvalues. For all but finitely many coefficient places $\lambda$ of residue characteristic $q$, the joint image over $H(\mu_{q^\infty})$ contains a direct product
$$
        \mathrm{SL}_2(\mathcal O_{0,\lambda})\times S_3 .
$$
Here $\mathcal O_{0,\lambda}$ denotes the local integer ring for the field fixed by the inner twists, in the chosen basis. The second factor is the entire Artin image because of disjointness. This does not assume that the newform has no inner twists.

First fix any such place of characteristic greater than five. The residual product contains the identity paired with a transposition. Chebotarev in that fixed finite image supplies infinitely many rational primes $q$ with $a_q(F)\ne0$ (it reduces to two at the fixed place) and $\rho(\mathrm{Frob}_q)$ a transposition. Discard the finitely many bad primes, in particular the primes ramifying in the coefficient field and those below exceptional places of the product assertion. For each remaining sufficiently large $q$ at least one $\lambda\mid q$ makes $a_q(F)$ a unit. Otherwise $q$ divides this algebraic integer in the coefficient field and its absolute norm is at least $q^{[E:\mathbf Q]}$ for that field $E$, contradicting Deligne's upper bound $(2\sqrt q)^{[E:\mathbf Q]}$. Fix such a new $\lambda$. The form $F$ is ordinary and distinguished (one unramified character and a character with cyclotomic inertia). The two roots for $g$ are $1,-1$, so $g$ is also ordinary and distinguished. Both representations are residually absolutely irreducible.

## 3. Direct application of the Selmer theorem

Use the published [Kings–Loeffler–Zerbes, Cambridge J. Math. 5 (2017), §§11.1–11.7](https://www.intlpress.com/site/pub/files/_fulltext/journals/cjm/2017/0005/0001/CJM-2017-0005-0001-a001.pdf), with auxiliary prime $q$, weights $(2,1)$, and the trivial critical specialization $j=0$. Use their lattice $T=M_{\mathcal O}(F)^*\otimes M_{\mathcal O}(g)^*$, so that the weight-two factor is the Tate-module realization and the rational Artin factor is self-dual. Hypothesis 11.1.1 was checked in §2. The product image gives all three parts of Hypothesis 11.1.2 already on the smaller group over $H(\mu_{q^\infty})$:

* The tensor of the two residual natural representations of the direct factors is absolutely irreducible.
* Pair a unipotent matrix with upper-right entry one and a transposition. On the $+1$ eigenspace for the latter the coinvariants are free of rank one. On the other eigenspace the difference from the identity is invertible since $q$ is odd.
* Pair $-I$ with the identity for the action by $-1$.

These tests persist under dual bases and coefficient extension. The unequal weights give Hyp(NEZ) as in §11.7. For an explicit interpolation check let $a$ be the unit root for $F$ at $q$, so its other root is $q/a$. At $s=1$ the numerator Euler factors in Theorem 2.7.4 multiply to $(1-a^{-2})^2$, and the denominator factors to $(1-a^{-2})(1-qa^{-2})$. The first factor is nonzero since $|a|_{\mathbf C}=\sqrt q$, the second since $a$ is a $q$-adic unit. By §1 and (1)'s hypothesis the interpolated value is nonzero.

Now Theorem 11.6.6(ii) kills the degree-one Selmer-complex group with their ordinary local conditions. Proposition 11.7.2 compares it with the Bloch–Kato conditions up to finite groups. Upon inverting $q$ one gets
$$
                   H^1_f(\mathbf Q,V_{F,\lambda}\otimes\rho)=0 .
$$
Here one can use Proposition 11.2.9 for the degree-one interpretation, or the defining exact triangle: the degree-zero local terms in the Bloch–Kato complexes map onto the local invariants. We have not imposed the extra level coprimality in Theorem 11.7.4.

Finally, over $L$ take Kummer classes of $A_F(L)$ and project to the chosen Hecke place. They satisfy the finite local conditions by the [abelian variety Kummer comparison of Bloch–Kato, Example 3.11](https://math.stanford.edu/~conrad/BSDseminar/refs/BKTamagawa.pdf#page=29). Tensoring with the split Artin representation there and taking $S_3$-invariants gives a subspace of the displayed Selmer group. Indeed restriction and corestriction for the finite extension after inverting $q$ give descent, including on restriction to inertia away from $q$ and after tensoring with the crystalline period ring at $q$. The Hecke-field vector space
$$
                \operatorname{Hom}_{\mathbf Q[S_3]}
                           (\rho_{\mathbf Q}, A_F(L)\otimes\mathbf Q)
$$
therefore vanishes after scalar extension at this one place, hence vanishes. We used the rational standard representation of $S_3$ here. Only the trivial and sign representations remain, both fixed over $K$, proving (1).
