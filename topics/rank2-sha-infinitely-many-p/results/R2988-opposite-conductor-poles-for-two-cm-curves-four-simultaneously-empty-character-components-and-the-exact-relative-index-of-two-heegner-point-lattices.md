# R2988 — Opposite conductor poles for two CM curves, four simultaneously empty character components and the exact relative index of two Heegner point lattices

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-opposite-conductor-poles-for-two-cm-curves-four-simultaneously-empty-character-components-and-the-exact-relative-index-of-two-heegner-point-lattices.md)。以下保留全部证明正文。

# Opposite conductor poles for two CM curves, four simultaneously empty character components and the exact relative index of two Heegner point lattices

Write $A:y^2=x^3+225$, $B:y^2=x^3+2025$, $C:y^2=x^3+25$, and $K=\mathbf Q(\sqrt{-3})$. Fix the same CM type on all three curves. For $2/3<\beta<0.6759$ there are $\gg_\beta X/\log X$ split primes $q\asymp_\beta X$ with $p=P^+(q-1)>X^\beta$ for which the following statements hold. Use the angular extension $F/K$ of order $p$, its group $\Delta$, its reflection field $L/\mathbf Q$, and $n=p-1$. For $W=A,C$ put $J_W=\ker(\operatorname{Res}_{L/\mathbf Q}W\to W)$. The groups $\Sha(J_W/\mathbf Q)$ are finite. For each nontrivial angular character $\chi$ write $h_W(\chi)$ for the $\mathbf Z_q$-length of the individual component of $\Sha(J_W/\mathbf Q)$ at the corresponding place of $K(\mu_p)^+$, with the labeling of [the single conductor pole formula](../notes/2026-12-13-the-exact-ramified-tame-pole-of-each-individual-cm-value-and-of-every-low-degree-moment-of-the-true-one-sided-period-product.md). All these lengths are even.

Let $U,U'$ be the actual two Heegner point traces on $B(F)$ of [the fixed-scalar comparison](../notes/2026-12-12-a-fixed-scalar-and-one-translate-identify-the-bounded-cubic-brandt-table-with-the-two-actual-heegner-traces-on-every-prime-order-orbit.md), where $U=\Theta U'$ over $K[\Delta]$, and let $T_B,T_C$ be its genuine cubic and spherical Brandt tables respectively. Fix a place of $K$ over $q$ and compatible character evaluations everywhere. For every $\chi\ne1$,
$$
 \begin{aligned}
       2v_q T_B(\chi)&=h_A(\chi)+h_C(\chi^{-1}),\\
       2v_q T_C(\chi)&=h_C(\chi)+h_C(\chi^{-1}),\\
       2v_q\Theta(\chi)&=h_A(\chi)-h_C(\chi).
 \end{aligned}                                                         \tag{1}
$$
In particular the last equality gives a signed index of two actual Mordell–Weil lattices at the *ramified conductor*, with neither source assumed locally primitive. At the chosen CM orientation put $U_\chi=e_\chi U$ and $U'_\chi=e_\chi U'$ in $B(F)\otimes\mathbf Q_q$, where $e_\chi$ includes this CM factor and the angular projector. Then
$$
        \mathbf Z_q U_\chi
               =q^{(h_A(\chi)-h_C(\chi))/2}\,\mathbf Z_q U'_\chi
                                                                        \tag{2}
$$
inside their common nonzero rational line.

There exists a constant implicit in
$$
                  \epsilon_q=\frac{\log\log q-O_\beta(1)}{\log q}
$$
that works for both curves simultaneously. At least $n(1+\epsilon_q)/2$ of the individual characters have $h_A(\chi)=h_C(\chi)=0$ and hence equal point lattices. At least the same number have $h_A(\chi)=h_C(\chi^{-1})=0$, at which $T_B(\chi)$ is a $q$-unit. At least $n\epsilon_q$ individual characters have all four components
$$
             h_A(\chi),\ h_A(\chi^{-1}),\
             h_C(\chi),\ h_C(\chi^{-1})                                 \tag{3}
$$
zero. At each of these characters both Brandt tables and the actual point quotient are units in both directions. Thus there are $\gg_\beta p\log\log q/\log q$ simultaneous true unit directions for all three objects at each retained conductor.

## The same short-conductor family

We detail why the estimates for $A$ apply to $C$ on a common set of primes. The rank-zero value $L_K(\psi_C,1)$ is nonzero by the fixed cubic comparison. Thus the untwisted sign for $C$ is positive, as for $A$. The three possible bad rational primes are $2,3,5$ for both curves and all three are bad: their discriminant valuations in the displayed short models are positive and less than twelve for each curve. The associated type-one characters have the same restriction $\psi_W((m))=\varepsilon_K(m)m$ on positive rational integers prime to 30, by the CM induction with trivial rational nebentypus. At nonsplit old primes the added odd-order angular character is locally trivial. At $q$ the two ramified new factors have inverse unit characters trivial on $-1$, so their epsilon factors preserve the sign. The primitive nontrivial angular twists therefore all retain sign $+1$ and have nonnegative central values by the same self-dual nonnegativity theorem as in [the angular moment estimate](../notes/2026-12-12-power-saving-fourier-moments-of-the-actual-central-values-on-large-prime-order-angular-orbits.md).

The proof there uses the diagonal Gaussian-cutoff sum with $\psi_W((m))=\varepsilon_K(m)m$, the modulus identity $|\psi_W((v))|=|v|$, and the projective ratio condition on short primitive $(u,v)$. The latter only depends on $K,q,p$. The off-diagonal absolute estimates and their excluded power-saving set are unchanged up to fixed constants when the Gaussian constant for the fixed level is replaced by that for $C$. One may also discard the union of the two power-saving exceptional sets. The limiting first moment at $u=1$ is positive; at least one central value for each curve is nonzero. Critical-value Galois equivariance on the full order-$p$ orbit, with $K\cap\mathbf Q(\zeta_p)=\mathbf Q$, gives nonvanishing at every nontrivial character. The geometric mean proof of [the joint fractional moment estimate](../notes/2026-12-12-joint-fractional-moments-of-opposite-tame-central-values-and-logarithmic-decay-of-the-true-toric-mean.md) uses the same Fourier estimate, $|\psi_W(\mathfrak l)/l|=l^{-1/2}$, and the prime ideal theorem for the fixed nontrivial angular character $\psi_W^2/N$. These apply to $C$ as well, giving its logarithmic saving with a fixed constant. There remain $\gg_\beta X/\log X$ common primes by the large-factor input of the angular estimate.

For the integral calculations the old bad places are nonsplit and split completely over $K$ in the angular field. The uniform torsion argument with the two inert primes 11 and 17 applies to either curve. The good CM Frobenius argument excludes $p\mid\#W(\mathbf F_q)$ for each of $A,B,C$ on these pairs: it would force trace two as $p\gg\sqrt q$, then $q=1+3k^2$ and $p^2\mid q-1$. The conductor-$q$ component groups of both augmentation varieties therefore have rational cardinality one. Their endomorphism rings over $K$ are $\mathcal O_{K(\mu_p)}$, and their Lie and Betti angular lattices are the same integral lattices tensored with those of the respective elliptic curve. The period and rank-zero CM BSD arguments of [the global norm formula](../notes/2026-12-13-an-exact-global-toric-norm-for-the-auxiliary-tate-shafarevich-group-and-three-quarters-empty-components-at-its-ramified-conductor.md) now apply to $J_C$. The genuine integral spherical toric table for $C$, including its fixed normalization, is constructed in the fixed-scalar comparison cited above. Its nonzero trivial evaluation does not enter the primitive norm. Consequently for each $W$ we have
$$
  \sum_{\chi\ne1}h_W(\chi)\le\frac n2(1-\epsilon_q),\qquad
  \#\{\chi:h_W(\chi)>0\}\le\frac n4(1-\epsilon_q).                      \tag{4}
$$

## The opposite jumps and the two actual traces

Let $\mathcal L_W(\chi)=L_K(\psi_W\chi,1)/\Omega_W$, with fixed CM periods. The integral single-component proof applies to both $W$, giving
$$
        v_q\mathcal L_W(\chi)=h_W(\chi)-d_\chi/p,\qquad
                   d_\chi+d_{\chi^{-1}}=p.
$$
The jump is determined by the cyclic action on the Lie lattice of $F_w/K_v$; both elliptic Lie generators are minimal at $q$ and use the same CM orientation. Thus the actual product $\mathcal L_A(\chi)\mathcal L_C(\chi^{-1})$ has valuation $h_A(\chi)+h_C(\chi^{-1})-1$. In particular on the simultaneous empty directions its pole is exactly $q^{-1}$. The same calculation for the two opposite $C$ values gives $h_C(\chi)+h_C(\chi^{-1})-1$.

For the cubic table the true Waldspurger identity has left side $T_B(\chi)T_B^\dagger(\chi)$, with $\dagger$ conjugating the old coefficients and inverting group labels. Its right side is a fixed nonzero algebraic constant times $q\mathcal L_A(\chi)\mathcal L_C(\chi^{-1})$. Here the old cubic character satisfies $\psi_B\Omega=\psi_A$ and $\psi_B\Omega^{-1}=\psi_C$. The corresponding identity for $T_C$ uses $q\mathcal L_C(\chi)\mathcal L_C(\chi^{-1})$. Both are exact for the unaveraged tables, with the single factor $q$ from the split downward spherical test. The reflection laws are $T_B^\dagger=\pm[g_B]T_B$ and $T_C^\dagger=[g_C]T_C$. Evaluation shows that the two factors on the left of each identity have the same $q$-valuation, even when conjugation on the old coefficients interchanges two places. The displayed group-ring reflection reidentifies them at the chosen place, up to a root of unity. These formulas and their fixed constants are from [the bounded cubic table](../notes/2026-12-12-one-bounded-cubic-brandt-table-and-the-exact-prime-support-of-a-single-multiplicative-angular-residue.md) and the fixed-scalar comparison. They give the first two equalities of (1).

For the point identity, the short-conductor regularity above ensures that the two-source theorem applies; the primitive part of $U'$ is nonzero on every character by its free point module. Its fixed-scalar identity gives $T_B=\pm d[g]T_C\Theta$ on the primitive part, where $d\in K^\times$ is fixed. Both tables are nonzero on all primitive characters. Taking valuations proves the last identity of (1). Over $\mathbf Z_q$ the angular idempotents are integral since $q\ne p$ and $q\equiv1\bmod p$; the two CM idempotents are also integral here. In each component $U_\chi=\Theta(\chi)U'_\chi$ up to the common fixed normalization of the source points. This proves (2). In the direct sum of all primitive components at this CM orientation, if $\Lambda,\Lambda'$ denote the sums of the two displayed point lattices, then in particular
$$
   \log_q|(\Lambda+\Lambda')/(\Lambda\cap\Lambda')|
      =\frac12\sum_{\chi\ne1}|h_A(\chi)-h_C(\chi)|
      \le\frac n2(1-\epsilon_q).
$$
This compares the actual generated lattices and makes no saturation assumption on their ambient Mordell–Weil group.

Finally (4) and the union bound exclude at most $n(1-\epsilon_q)/2$ characters for either specified pair of zero conditions. For all four in (3) the excluded count is at most $n(1-\epsilon_q)$, since inversion is a permutation. The logarithmic saving supplies the positive remainder for the four conditions. These statements retain the given character labels at the ramified conductor. Their indices compare new angular components there; they do not supply the original first-augmentation nonvanishing at the order prime $p$.
