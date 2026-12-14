# R3896 — One adelic commutator-subgroup element fixes the original division points and reads all crossed Kato derivatives in primitive coordinates

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-adelic-commutator-fixes-the-original-division-points-and-reads-all-crossed-kato-derivatives-in-primitive-coordinates.md)。以下保留全部证明正文。

# One adelic commutator-subgroup element fixes the original division points and reads all crossed Kato derivatives in primitive coordinates

Use the fixed [original and reference CM triples](../notes/2026-12-14-one-nonzero-four-centre-diagonal-reference-removes-the-varying-congruence-period-from-the-entire-native-kato-regulator.md), with their common reversed constituent $Y$ and the [integral local comparison](../notes/2026-12-14-integral-local-reciprocity-and-a-primitive-rank-zero-diagonal-class-in-the-fixed-original-crossed-family.md). Let $K=\mathbf Q(\sqrt{-3})$ and $E=E_{225}$. The study set can still have positive rational density after imposing that $p$ split in a fixed cyclotomic coefficient field containing the finite-character values of both triples. Indeed the old, $\epsilon$ and coefficient splitting fields may be put in the Chebotarev base before requiring $\theta(\mathfrak p)\ne1$. The $\ell$-primary $\theta$-extension of $K$ is anticyclotomic and nontrivial; any intersection with a cyclotomic extension of $\mathbf Q$ over $K$ is trivial because conjugation acts oppositely on odd-order quotients. More generally after adjoining the old and $\epsilon$ fields, which are unramified at $\ell$, the inertia at the two split places of $\ell$ in their compositum with the cyclotomic field is conjugation-invariant on its cyclotomic factor, and acts trivially on the other factors. It cannot give a nontrivial quotient of the anticyclotomic $\theta$-field: the two local inertia generators with identical cyclotomic images are exchanged by conjugation while their images in that quotient are inverses. The inertia at either place generates the $\theta$-group since it is totally ramified there. Equivalently take the two conjugate inertia elements at $\ell$ and their difference before applying Chebotarev. Thus one can keep a nontrivial $\theta$-value. All ramified, exceptional trace and coefficient primes in the earlier integral theorem are excluded as there.

At a prime in this set the fixed $Y$-character is defined over $\mathbf Z_p$ in its chosen slot. Use an integral frame in its coefficient extension in which the primitive reference local homomorphism takes values in $\mathbf Z_p$. Such a frame always exists. The integral local $H^1$ on the underlying $\mathbf Z_p$ character is free of rank one and commutes with extension of coefficient integers by the local perfect-complex calculation in the integral comparison. Hence the primitive reference is a unit multiple of a $\mathbf Z_p$-generator; absorb that unit into the frame. This also covers normalizations of the classes over a larger coefficient ring. The frame choice is made separately at each $p$ and preserves integral ideals.

**Theorem.** For any choice $b_p\in\mathbf Z_p$ at each retained prime, there is one element $\sigma$ of the closed commutator subgroup of $G_K$ such that

1. $\sigma$ fixes the full adelic torsion of $E$ and all division points of each point of $E(\mathbf Q)$;
2. the reference central class evaluated on $\sigma$ in its integral frame is exactly $b_p$, simultaneously at all the retained primes;
3. in the same evaluation the whole actual crossed family on the constant slice and its derivative satisfy
$$
     \Delta_p(0,T)(\sigma)=b_p Q_p(T)U_p(T),\qquad
     \Delta_p'(0)(\sigma)=b_p Q_p'(0)U_p(0),
      \qquad U_p(T)\in\mathcal W[[T]]^\times.                        \tag{1}
$$

In particular $b_p=1$ reads exactly the original first-derivative ideals on a single Galois element which has zero original point displacements at all primes. The construction at $p$ acts trivially on the entire two-variable Hida cocycles and coefficient modules of both triples at every *other* retained prime. Thus it gives a simultaneous choice at all finite truncations of all the weight variables as well as at the centres.

## A local element with one prescribed coordinate

Fix the split place $v\mid p$ where the reversed $Y$-line is relaxed. There its rank-one character $\rho$ is unramified and its Frobenius value has $\rho({\rm Fr}_v)-1\in\mathbf Z_p^\times$, by the exceptional trace exclusion. The reference class generates the integral local $H^1(K_v,T_Y)$ by the integral theorem. Its restriction to wild inertia has a unit in its image. Indeed modulo $p$ the unramified $H^1$ is zero since the Frobenius difference is a unit, and the prime-to-$p$ tame inertia has no homomorphisms to the additive residue field. On inertia the coefficient action is trivial, so the value of the cocycle is an actual homomorphism independent of its representative. Choose a wild inertia element $g$ giving a unit.

Put $h=[{\rm Fr}_v,g]$, using an arithmetic Frobenius lift. It remains in wild inertia and fixes every CM torsion point: over $K$ their Galois action is abelian. Its $Y$-reading is the old reading multiplied by $\rho({\rm Fr}_v)-1$, a unit. This is the ordinary cocycle conjugation formula since $g$ acts trivially on $T_Y$. Choose $\tau$ in inertia with full $p$-adic cyclotomic value $-1$, possible over $K_v=\mathbf Q_p$. The element
$$
                            k=h\,\tau h\tau^{-1}                       \tag{2}
$$
is in wild inertia and in the closed commutator subgroup. Its $Y$-reading is twice that of $h$, still a unit.

For a rational point $P$ the displacement of $h$ on the $p$-division points of $P$ is a translation in the connected CM line. To check this integrally, $\#E(\mathbf F_p)$ is a unit by the trace exclusion. Multiply $P$ by this number to enter the formal group and take formal division points there. Since $h$ fixes the full torsion, changing compatible divisions cannot alter its value; multiplication by this integer is invertible on $T_pE$. The connected inertia character is the cyclotomic character times an unramified character, so $\tau$ acts on every such translation by $-1$. Also $\tau$ fixes $P$. The two translations in (2) therefore cancel integrally at every level. This works for all rational $P$ simultaneously, including torsion. At any prime $r\ne p$, good reduction makes all the $r$-divisions of $P$ unramified at $v$, by finite étaleness over the abelian scheme after pullback by the local section. Thus $k$ fixes every adelic division of $P$.

The closed procyclic subgroup generated by $k$ is still contained in wild inertia. Its image under the reference homomorphism is compact and contains a $p$-adic unit and its integer multiples, hence is all of $\mathbf Z_p$. Select $k_p$ in this subgroup giving precisely $b_p$. This argument only requires one integral frame at the stated place; it does not assert independence of all coefficient embeddings at a prime not splitting those coefficients.

## The entire other-prime classes and the infinite product

At every retained study prime $r\ne p$ each of the two Hida coefficient modules is unramified at $v$: all its tame levels belong to a fixed finite set, and its universal characters ramify only above $r$ and the fixed tame set. The big diagonal cocycles satisfy the unramified restrictions outside that set and $r$ by the balanced Selmer construction. In particular their restrictions to inertia are coboundaries on a trivial inertia module and are therefore identically zero. The same conclusion follows by reading the global cochains on $G_{K,\Sigma_r}$. It holds over the complete big coefficient rings, so every finite quotient of their parameters and every derivative at $r$ sees zero displacement from $k_p$. This is stronger than a check on the rank-zero bottom classes alone.

Enumerate the retained rational primes and form the ordered product of the chosen $k_p$ in $G_K$. It converges: any finite Galois extension of $K$ is ramified at only finitely many finite primes, so almost every factor maps to the identity in its quotient. Call the limit $\sigma$. It is a member of the closed commutator subgroup, hence fixes all of $K^{\rm ab}$. On the coefficient modules of the CM triples restricted to $G_K$, all four constituents are characters, including their formal deformations, so every $k_p$ and $\sigma$ have trivial linear action. Evaluation of a cohomology class on this subgroup is independent of its representative and additive in products. Passing to finite coefficient and weight truncations before taking inverse limits, the single surviving factor at study prime $p$ therefore gives the specified $b_p$ and all the equalities (1).

The independent assignment is for the reference. Once the genuine local normalization is fixed, (1) leaves the first derivative of the original quotient inside the corresponding reading at every $p$. Freedom to prescribe reference coordinates supplies no constraint on which of these native derivatives vanish.
