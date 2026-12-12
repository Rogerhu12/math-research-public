# R2554 — One tame generator and independent prescribed Heegner derivatives over arbitrarily many quadratic fields at the same conductor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-tame-generator-and-independent-prescribed-heegner-derivatives-over-arbitrarily-many-quadratic-fields-at-the-same-conductor.md)。以下保留全部证明正文。

# One tame generator and independent prescribed Heegner derivatives over arbitrarily many quadratic fields at the same conductor

Use $E:y^2=x^3-17x$, $K=\mathbf Q(i)$, $M=E(\mathbf Q)/E(\mathbf Q)_{\rm tors}$, and the finite set $\mathcal P$ of all split good ordinary primes below $30000$ from [the simultaneous point congruences](../notes/2026-12-12-one-integral-heegner-derivative-realizing-every-rational-point-direction-at-all-known-ordinary-study-primes-below-thirty-thousand.md). We keep one rational modular parametrization. Let $F_1,\dots,F_t$ be **any finite list of distinct imaginary quadratic fields** split at $2,17$ and at all $p\in\mathcal P$, with $L'(E^{F_j},1)\ne0$. There are arbitrarily long such lists. For example [Bump, Friedberg and Hoffstein, main theorem (i)](https://wstein.org/papers/bib/bump-friedberg-hoffstein-nonvanishing.pdf) allows all those splitting conditions and additional primes inert in specified previous fields to be required split in the new field. Let $g_{j,p}$ be the least divisibility of a nonzero raw one-conductor class for $F_j$ as defined in the cited point congruences.

Give each $p$ a depth $A_p>\max_jg_{j,p}$, a primitive $u_p\in M/p^{A_p}$, and put $S_p=\mathbf Z/p^{A_p}$. Give each pair $j,p$ an **arbitrary** coefficient
$$
                                b_{j,p}\in p^{g_{j,p}}S_p.
$$
Zero and nonprimitive coefficients are allowed independently, including the choice zero for only some fields. For a positive density of rational primes $q$, the following hold together.

* The prime $q$ is inert in $K$ and every $F_j$, and $v_p(q+1)=A_p$ for all $p$.
* Fix one place over $q$. All the local relative ring class groups at $q$ identify with the same group $\mathbf F_{q^2}^\times/\mathbf F_q^\times$. There is **one generator of this group** whose images $\sigma_j$ in the $t$ ring class groups satisfy
$$
         Y_{j,q}(\sigma_j)\equiv b_{j,p}u_p
                     \pmod {p^{A_p}E(F_j[q])}\qquad(1\le j\le t,\ p\in\mathcal P). \tag{1}
$$
Here $Y_{j,q}$ is the full Hilbert sum of the integral derivative of the actual $P_j[q]$. Both the conductor and the marking are shared. Within each $p$ the prescribed rational line is common to the fields; the coefficients along it are independent.

In particular put $G_p=\max_jg_{j,p}$, $B=\prod_pp^{G_p}$ and $m=\prod_pp^{A_p}$. For a primitive point $U\in E(\mathbf Q)$ modulo torsion, one then has **the same fixed rational point in all the fields**:
$$
                 Y_{j,q}(\sigma_j)-BU\in m E(F_j[q])\qquad(1\le j\le t).         \tag{2}
$$
The integer $B$ depends on the list of fields and is independent of all depths and of $U$. One good prime $\lambda$, fixed before the depths $A_p$ above any chosen thresholds $J_p\ge G_p+1$, can faithfully read the rational plane modulo every $p^{J_p}$ in one and the same $E(\mathbf F_{\lambda^2})$ for every $j$ and all these $q\ne\lambda$.

Write $g'_{j,p}=v_p(b_{j,p})$ if $b_{j,p}\ne0$, and $g'_{j,p}=A_p$ if it is zero. In the compositum of the $F_j[q]$ the combined rational span of the individual ring class orbits of the actual points $P_j[q]$ has rank at least
$$
                        \sum_{j=1}^t\sum_{p\in\mathcal P}
                                    (p^{A_p-g'_{j,p}}-1).                         \tag{3}
$$
This adds contributions from different quadratic inducing fields at the identical prime conductor. The characters counted in it all have nonzero central Heegner derivatives. Taking $b_{j,p}=\prod_\ell\ell^{g_{j,\ell}}$ realizes the least losses individually across the entire list.

For one field and one study prime, [the earlier alternating Mordell–Weil theorem](../notes/2026-12-09-one-alternating-mordell-weil-formula-for-all-prime-conductor-heegner-classes.md) gives the full native class in its rational plane, with a common alternating scalar in the conductor variable, even for finite nonzero primary. Its skew reciprocity identity is the one-field precursor of (7) below. Here the independent negative inputs belong to different quadratic fields, and all their values are prescribed for a common local generator.

## The joint Kummer rows

Let $F_*=\prod_j F_j$ denote the compositum, and put $C=KF_*$. The prime two splits completely in $F_*$, so $K\cap F_*=\mathbf Q$. The point classes $P_1,P_2$ of a rational basis of $M$ and a primitive anti-invariant point $R_j$ from each rank-one twist have saturated combined span at each odd $p$ in $E(C)$, modulo torsion. In fact the $R_j$ have distinct quadratic characters $\eta_j$ of the multiquadratic group, and the rational points have trivial character. The character idempotents are integral at odd $p$. In each component restriction from the relevant quadratic field is saturated at $p$ by the prime-to-$p$ extension degree and trace; the anti-invariant generator is primitive by descent from the twist. More explicitly, if an integral linear combination is divisible by $p^a$ in $E(C)$ modulo torsion, the group-ring idempotents first separate its rational and individual quadratic components in the completed point lattice. Trace back to $\mathbf Q$ or $F_j$ then shows divisibility in each source. Any rational basis or anti-invariant generator representatives can be used.

For each $p$ use the torsion through $p^{A_p+1}$ and the $p^{A_p}$-divisors of all these points. Over $C$ the two ordinary inertia axes generate the full split Cartan, since $p$ splits completely in $C$. Over the resulting torsion field the translation image is the complete group of homomorphisms from the $t+2$ point coordinates to $E[p^{A_p}]$. Indeed central $-1$ proves injectivity of Kummer restriction by Sah's lemma; each single CM coordinate of this restriction is still injective since an automorphism fixing $F_*$ and exchanging the two CM lines fixes all the points. Perfect duality makes each projected translation image the whole dual, and the axially acting Cartan separates the coordinates. For each $p$, the normal closure of all inertia subgroups at $p$ maps onto the full Cartan; commutators with translations then also fill the kernel, proving it is the entire group. The extensions for all the other study primes are unramified there. This gives joint disjointness over $C$, as in the one-field proof.

Actual complex conjugation is nontrivial on every $F_j$ and on $K$, regardless of multiplicative relations among their quadratic characters. As in the one-field proof, start above complex conjugation with the torsion action $(1,1-p^{A_p})c$ modulo $p^{A_p+1}$. On the $p^{A_p}$-torsion this is $c$, with a positive and a negative eigenline. At $g^2$, where $g$ is a chosen Frobenius over $\mathbf Q$, the translation effect on evaluation of an $\epsilon$-signed point is $(1+\epsilon c)t(P)$. Thus one can prescribe an arbitrary positive row on $M/p^{A_p}$ and **separately** an arbitrary negative value on each $R_j$. Chebotarev imposes these together at the asserted exact $v_p(q+1)$ with the $q$ inert in all the listed quadratic fields. The resulting tuples of values use one choice of the place and the two generators of the torsion eigenlines for each $p$.

For the fixed probe, use complex conjugation on $F_*$ times identity on $K$ (possible since their intersection is trivial), corrected to identity on all $E[p^{J_p}]$. Evaluation at the square of an element of this coset has change $2t(P_i)$ on either rational basis point, freely in both coordinates of $E[p^{J_p}]$. Choose the two vectors to form a basis for every $p$. Chebotarev gives a single $\lambda$ for which $M/p^{J_p}\to E(\mathbf F_{\lambda^2})/p^{J_p}$ is an isomorphism for all $p$. Here $\lambda$ is inert in every $F_j$, and the prime $(\lambda)$ splits completely in each $F_j[q]$ because its generator is rational and prime to $q$.

## Comparing the integral coefficients using a common tame parameter

For each $p$ extend $u_p$ to a basis $u_p,v_p$ of $M/p^{A_p}$. Put $B_j=\prod_p p^{g_{j,p}}$. Apply the one-field construction separately to $F_j$ with output direction $v_p$ at all $p$. Choose the primes $d_j$ distinct, at depth $A_p$ for each $p$, and fix the markings guaranteed by that theorem. For the raw descended class it gives exactly
$$
                     x_{d_j,j,p}=B_jv_p\quad\hbox{in }M/p^{A_p}.                \tag{4}
$$
In that construction the positive finite row at $d_j$ is surjective with kernel $S_pv_p$ and the negative finite value of $R_j$ is primitive. In particular the positive finite value of $u_p$ is primitive there. These local properties survive all unit changes in the relative generator.

We use the local Tate invariant in $S_p$ by identifying $(p^{-A_p}\mathbf Z)/\mathbf Z$ with $S_p$. At an inert auxiliary prime $l$ let $\chi_l$ be the finite-to-tame-value automorphism in [Howard, Proposition 1.7.4](https://arxiv.org/pdf/1202.6340). Given finite evaluations $z,z'$ (Frobenius at the prime of $F_j$), let $H_l(z,z')$ be the pairing of the transverse class taking value $\chi_l z$ on the selected tame generator with the finite class taking value $z'$. For one choice of generator of the relative ring class group, either lift to tame inertia gives the same transverse evaluation: the unramified ambiguity of an extension to a transverse class does not affect its pairing with a finite class. More explicitly the singular class is the tame homomorphism on the $p$-primary inertia, determined by its value on that generator, and the finite subspace is self-orthogonal. On opposite rational Frobenius torsion eigenlines $H_l$ is a perfect bilinear pairing. This follows from local Tate duality, the perfect Weil pairing between those lines, and the Frobenius-equivariant automorphism $\chi_l$.

At $d_j$ use the fixed marking and write
$$
                  h_{j,p}=H_{d_j}(\mathrm{ev}_{d_j}u_p,
                                         \mathrm{ev}_{d_j}R_j)\in S_p^\times .     \tag{5}
$$
Its unit property is exactly the two primitivity statements above. Fix generators $e_p^+,e_p^-$ of the two eigenspaces of $c$ on the global torsion module. Prescribe the positive evaluation at $q$ to kill $u_p$ and take $v_p$ to $e_p^+$. For each $j$ prescribe $\mathrm{ev}_qR_j=t_{j,p}e_p^-$ where
$$
                           -B_jt_{j,p}=h_{j,p} b_{j,p}\quad\text{in }S_p.          \tag{6}
$$
This has a solution, since $v_p(B_j)=g_{j,p}$. In particular it allows $t_{j,p}=0$ if $b_{j,p}=0$. The joint row argument realizes all of these conditions for a positive density of $q$, avoiding all $d_j$.

At one place above such a $q$, the completions of every $F_j$ are the same unramified quadratic extension of $\mathbf Q_q$. The local ring class quotient of units is the residue quotient $\mathbf F_{q^2}^\times/\mathbf F_q^\times$, of order $q+1$. Each full global relative group has that same order and is the image of local inertia by ring class reciprocity, since all fields have units $\{\pm1\}$. Use the same local generator for now in all the relative groups. In each local comparison the Frobenius for the finite evaluation is the same square $g^2$, and the endomorphism $\chi_q$ is the same, being defined from $E,q$, reduction and rational Frobenius on the identical local field. The value
$$
                               c_{q,p}=H_q(e_p^+,e_p^-)\in S_p^\times
$$
is therefore **common to all $F_j$**. In particular any unit ambiguity from choosing a tame generator is common. The prime-to-$p$ part of the generator does not affect its $p$-primary tame value.

With this initial marking, the raw class $x_{q,j,p}$ lies in the rational point plane by vanishing of $\Sha(E/\mathbf Q)[p^\infty]$ and its positive sign. Strictness at $q$ gives $x_{q,j,p}=a_{j,p}u_p$ for some $a_{j,p}\in S_p$. Apply global reciprocity over $F_j$ to the raw two-conductor class at $d_jq$ and the point $R_j$. They are ordinary self-orthogonal off these primes. Howard's two comparisons at the transverse primes now give an equality of invariants in $S_p$:
$$
 h_{j,p}a_{j,p}+
 H_q(\mathrm{ev}_q(B_jv_p),\mathrm{ev}_qR_j)
              =h_{j,p}a_{j,p}+c_{q,p}B_jt_{j,p}=0.                               \tag{7}
$$
Here the generators for $d_j,q$ are exactly those used in (4)–(5) and in $c_{q,p}$. The relation compares raw classes; there is no untracked global normalization of the canonical Kolyvagin system. Both terms use the same order of arguments of the Tate pairing. By (5)–(7), $a_{j,p}=c_{q,p}b_{j,p}$ for every $j$.

Reindexing a cyclic derivative under $\sigma\mapsto\sigma^w$ multiplies it by $w^{-1}$ modulo $q+1$, for $w$ coprime to $q+1$. Take $w\equiv c_{q,p}\bmod p^{A_p}$ for all $p$, and $w\equiv1$ at the other prime divisors of $q+1$. This single change of the common local generator removes all the $c_{q,p}$ in (7). Restrict the raw classes to the respective $F_j[q]$: their Kummer points are exactly the complete derivatives, and this gives (1). The Chinese remainder theorem then gives (2) using the same $U$ and $B$ at every $j$.

## Why ranks add across the quadratic fields

For each $j,p$ with $b_{j,p}\ne0$, the single-inertia cyclotomic polynomial argument of the point congruences applied at depth $g'_{j,p}+1$ supplies pure $p$-power characters with at least $A_p-g'_{j,p}$ distinct inertia-order exponents. Their rational conjugates contribute at least $p^{A_p-g'_{j,p}}-1$ independent eigenvectors, all of exact ring conductor $q$. It suffices to show these contributions remain disjoint on passing to the common compositum of the fields.

Let $L$ be the compositum of all the $F_j[q]$ and let $D=\mathrm{Gal}(L/F_*)$. It is abelian, since its restriction embeds into the product of the individual abelian ring class groups over the $F_j$. For each $j$ its image in $\mathrm{Gal}(F_j[q]/F_j)$ has index a power of two: the intersection with $F_*$ over $F_j$ has $2$-power degree. Consequently restriction to $D$ preserves the order and distinguishes all pure $p$-power characters for that $j$. For a character $\chi$ of this kind and $s\in\mathrm{Gal}(F_*/\mathbf Q)$, conjugation on the restriction satisfies
$$
                                (\chi|_D)^s=(\chi|_D)^{\eta_j(s)}.
$$
Indeed the ring class extension over $\mathbf Q$ is generalized dihedral with its abelian subgroup over $F_j$; conjugation by an element of that subgroup is trivial, and a lift of the other coset acts by inversion. For different $j,j'$ there is $s$ with $\eta_j(s)\ne\eta_{j'}(s)$. A common nontrivial restricted character would then equal its inverse, impossible at odd order. Different $p$ are already distinguished by their orders. Thus the eigenvectors counted for the various fields lie in disjoint sets of $D$-eigenspaces inside the actual Mordell–Weil space over $L$, proving (3). The analytic assertion follows for each individual nonzero projection by the ring class Gross–Zagier theorem as in the one-field result.

These simultaneous prescriptions use one finite list of distinct study primes, of the size covered by the theorem of Coates, Liang and Sujatha. Neither the number of quadratic fields nor the depth of the common point congruence measures the number of distinct study primes.
