# R2884 — Complete regular original-point modules from exact split Hecke differences with prescribed nonzero CM trace ends

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-complete-regular-original-point-modules-from-exact-split-hecke-differences-with-prescribed-nonzero-cm-trace-ends.md)。以下保留全部证明正文。

# Complete regular original-point modules from exact split Hecke differences with prescribed nonzero CM trace ends

Let $A:y^2=x^3+225$ and $K=\mathbf Q(\sqrt{-3})$. Use the same fixed congruence cover $Y$ of the switched cubic Brandt curve, the rational rank-two cubic twist $A_d$, and an Abel-parametrization $\phi$ of the original $A$ over a fixed finite abelian extension of $K$ as in [the deep-cover theorem](../notes/2026-12-12-a-fixed-congruence-cover-of-the-switched-brandt-curve-carrying-the-original-elliptic-curve-through-a-rational-rank-two-cubic-twist-and-faithful-consecutive-cm-orbits.md). Choose the Jacobian homomorphism in the Hecke eigenspace of $A_d$ there; at each good prime $q$ its composition with $T_q$ is multiplication by $a_q(A_d)$ on the target. This is the actual Jacquet–Langlands quotient, followed by the old cubic isomorphism to $A$. Abel origins can be chosen arbitrarily in each relevant component and fixed once.

Given an integer $r\ge1$ and any fixed finite list of $\mathcal O_K$-independent old points (which can include the original pair $P_2,\sqrt{-3}P_1$), we may enlarge the fixed old abelian field $H/K$ and select $r+1$ fixed original $K$-CM points $y_0,\ldots,y_r$ on one component of $Y$. Then the differences
$$
                           D_i=\phi(y_i)-\phi(y_0),\quad 1\le i\le r,
$$
are $\mathcal O_K$-independent together with all the indicated old points. Here the previously prescribed points are defined in a finite abelian extension of $K$. A source of the $D_i$ is just one fixed split-prime-power CM tower on the curve: by [Buium–Poonen, Theorem 2.5](https://www-math.mit.edu/~poonen/papers/global.pdf), the intersection of the CM image with any finite-rank subgroup of the target is finite. There are infinitely many original $K$-CM points of increasing conductor in the component (one may choose the fixed split prime to preserve component norm). A nonconstant curve morphism has finite fibers, so one can select the $y_i$ successively outside the finite-rank groups generated so far, also including $\phi(y_0)$. Alternatively the large single-orbit independence in the deep-cover theorem gives such a finite selection. Take a fixed conductor $c>1$ supporting all these points with their old markings. Enlarge $H$ to contain $K_c$, their coordinates, the old component and cubic-isomorphism fields. One may take it normal over $\mathbf Q$. These choices are independent of every following angular letter and study prime.

Fix a sufficiently large study prime $\ell$ and any good prime $q$ splitting completely in $H$ with $\ell^b\parallel q-1$, $b>0$, and $\ell\nmid\#A(\mathbf F_q)$. It is allowed to require regularity for the other original companion at the same time. Then the degree $\ell^b$ original split angular extension $L/H$ inside $HK_{cq}$ contains actual points $Z_1,\ldots,Z_r$ with
$$
            \operatorname{Tr}_{L/H} Z_i=(a_q(A)-2) D_i.                \tag{1}
$$
The common integer in (1) is an $\ell$-adic unit. Writing $C=\operatorname{Gal}(L/H)$, one obtains a free copy of
$$
                     (\mathcal O_K/\ell)[C]^r                         \tag{2}
$$
inside $A(L)/\ell A(L)$ from the $Z_i$. Both CM slots are retained at split $\ell$. The fixed lines inside this regular submodule are precisely the traces in (1) and these span the indicated $D_i$ modulo $\ell$. The other prescribed old points, including the original pair, stay independent from (2). The resulting complete set of $r\ell^b$ conjugates, together with that other old list, has full joint $\ell$-adic Kummer translation image over $L(A[\ell^\infty])$. The size bound $\ell\gg\log q$ for a *single* CM point of the initially fixed old marking in [the residual height-chain construction](../notes/2026-12-12-a-residual-original-point-chain-beyond-half-the-faithful-angle-at-the-same-study-prime-with-simultaneous-two-slot-bounds-and-short-regular-conductors.md) is unnecessary for this difference of two marked orbits; the selection of the nonzero fixed trace ends is the additional input.

## The integral trace on the pair

At each $y_i$ choose any one downward $q$-neighbor $y_{i,q}$. The split local torus acts freely transitively on the $q-1$ downward lines. In the ring-class realization projective neat old markings remove nonscalar unit stabilizers; one can in particular choose the starting conductors greater than one, with only scalar global units. The full relative local order is then $q-1$ in the class field of conductor $cq$ over $K_c$. The last group is inertia at a chosen split prime over $q$; adjoining $H$ unramified there does not shrink it. The same group $G$ acts on every starting packet via its common local unit ratio. The other two members of the full $T_q$-sphere are horizontal. They are the two old torus translates by the split prime ideals of norm $q$, and are the original $y_i$ itself because $q$ splits completely in all the old marked fields. The $q$-correspondence preserves the component here by the same fixed splitting condition.

For $\phi(y_{i,q})-\phi(y_{0,q})$ the two Abel origins cancel before applying the Hecke operator to the degree-zero divisor. Summing the entire $q+1$ sphere gives $a_q(A_d)D_i$. Removing the two horizontal members gives exactly
$$
              \sum_{g\in G}g(\phi(y_{i,q})-\phi(y_{0,q}))
                                  =(a_q(A_d)-2)D_i.
$$
The cubic isomorphism field is old, so here $a_q(A_d)=a_q(A)$. The last scalar is congruent to $-\#A(\mathbf F_q)$ modulo $\ell$, proving it is a unit. Let $G'$ be the prime-to-$\ell$ subgroup of $G$, set $L=(HK_{cq})^{G'}$, and put
$$
                 Z_i=\sum_{g\in G'}g(\phi(y_{i,q})-\phi(y_{0,q})).
$$
This gives (1) with actual points and no division by the large trace degree.

## The full group algebra and the genuine Kummer rows

The chosen $D_i$ together with the other fixed old list are primitive and independent modulo $\ell$ in $A(H)$ at every sufficiently large $\ell$, by finite generation. This holds in each CM slot when $\ell$ splits. As in the residual height-chain construction, it also holds after extending to $L$. For detail, over the fixed CM torsion field $H(A[\ell^\infty])$ the translations for the old independent rows are full by the central $-1$ Kummer restriction argument and the full CM Cartan at large $\ell$. Their commutators with $-1$ contain every translation. Since $L/H$ and the CM torsion field are abelian over $H$, adjoining $L$ cannot remove those translations, hence cannot introduce any residual dependence.

Work in either residue field $k$ of the coefficient algebra. Consider the map $k[C]^r\to (A(L)/\ell)_k$ defined by the $Z_i$. For any generator $\sigma$ of $C$, $k[C]=k[T]/T^{\ell^b}$ with $T=\sigma-1$ and $N_C=\sum_{g\in C}g=T^{\ell^b-1}$. Every nonzero submodule of $k[C]^r$ contains a nonzero element killed by $T$, obtained by multiplying any nonzero element by a maximal nonvanishing power of $T$. Such elements are combinations of the $r$ norm vectors. Their images are independent by (1). Consequently the kernel is zero. The fixed subspace of the image is exactly the span of these same norm vectors, giving the independence assertion for the remaining old points. This argument applies unchanged for the inert residue field.

In particular all $r\ell^b$ conjugates are independent in the appropriate residual slots. Over $L$, still unramified at $\ell$, the good local CM reciprocity at the study places gives the full Cartan action on its own Tate module. The restriction injection to the torsion kernel, residual linear independence and Nakayama as in the residual height-chain theorem now give the full product of Tate-module translations for the conjugates and the fixed original pair. Formula (1) is an exact relationship with the additional $D_i$, so those $r$ endpoints are represented by the traces and should not be counted again as separate independent rows. At the level of compact $\ell$-adic point lattices the conjugates generate a saturated free regular submodule: independence modulo $\ell$ in the finite-rank torsion-free lattice gives saturation over the discrete valuation ring in each slot.

## Arbitrary finite products and compatible point norms

The construction works simultaneously for any set of distinct good regular letters as above at this $\ell$, and all its finite subsets $S$. The old $H,c,D_i$ stay fixed. Let $F_S/H$ be the compositum of the native $\ell$-parts at the letters in $S$ and
$$
                         G_S=\prod_{q\in S} C_{\ell^{b_q}}.
$$
The relative local tori inject as a product: the fixed old CM order has only scalar global units, and each new angular kernel is inertia at its own conductor prime while the other extensions are unramified there. The same observation works after the unramified old base change. Take the same chosen local downward direction at each letter for every subset, using commuting local adelic coordinates. The prime-to-$\ell$ traces of the pair differences give actual $Z_{i,S}\in A(F_S)$, with $Z_{i,\varnothing}=D_i$.

For $q\in S$ the genuine split Hecke distribution is
$$
  \operatorname{Tr}_{F_S/F_{S\setminus\{q\}}}Z_{i,S}
      =\big(a_q(A)-[\rho_{q,S\setminus\{q\}}]
                   -[\rho_{q,S\setminus\{q\}}]^{-1}\big)
                        Z_{i,S\setminus\{q\}}.                       \tag{3}
$$
The proof is the same two removed horizontal lines on the lower CM point. Their labels now give the Frobenius at the two conjugate split ideals above $q$ in the other angular factors. These labels are inverse by anticyclotomicity; the old field is split at $q$. A common conductor and fixed local ideles can be used for all the starting points, so the two Frobenius translations act on their difference by the same group elements. Summing the prime-to-$\ell$ fibers at all letters gives (3) with the quotient labels. No mutual splitting of the new primes in each other's fields is required. Applying total trace in the lower group gives
$$
               \operatorname{Tr}_{F_S/H}Z_{i,S}
                       =\prod_{q\in S}(a_q(A)-2)D_i.                 \tag{4}
$$
For the product group the common annihilator of all the $\sigma_q-1$ in $k[G_S]^r$ is again spanned by the $r$ total group norms. This follows either from the truncated polynomial presentation in all the separate variables or by noting that an invariant in the regular representation has constant coefficients on the whole group. A nonzero submodule contains an invariant since the augmentation ideal is nilpotent. Thus the proof of (2) applies to (4), giving $r$ full free regular modules, their specified fixed ends, and full joint Tate translations on the $r|G_S|$ conjugates together with the remaining old rows.

One obtains actual compatible elements after compact $\ell$-adic completion of the point groups. Lift $\rho_{q,S\setminus\{q\}}$ to $G_S$ with trivial own coordinate and call the resulting operator in (3) $U_{q,S}$. Its augmentation $a_q(A)-2$ is a unit at $\ell$, hence $U_{q,S}$ is a unit in each component of $(\mathcal O_K\otimes\mathbf Z_\ell)[G_S]$. The chosen lifts are compatible under projection deleting any other letter. Set
$$
                   Z^*_{i,S}=\left(\prod_{q\in S}U_{q,S}^{-1}\right)
                                    Z_{i,S}\quad\text{in }A(F_S)\otimes\mathbf Z_\ell
$$
with coefficients interpreted in the CM-completed point module. By trace equivariance and (3), deleting any letter by trace sends $Z^*_{i,S}$ exactly to $Z^*_{i,S\setminus\{q\}}$. This gives simultaneous universal norm families over the directed system of finite products, based at the fixed nonzero $D_i$. Before introducing these inverse units, the $Z_{i,S}$ of (3) and (4) are ordinary algebraic points.

The trace ends here are deliberately chosen nonconstant CM differences, independent from the fixed original rational rows. The argument does not replace their traces by a prescribed rational basis vector on $A/\mathbf Q$. This distinction matters for the remaining usual-primary upper bound.
