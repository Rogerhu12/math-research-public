# Unramified division fields from the specified rational contacts after adjoining at most two division points

Let $E/\mathbf Q$ be non-CM, $p$ a sufficiently large actual exceptional prime, $K$ its Cartan sign field, $\varepsilon$ its quadratic character, $J=j(E)$, $H=h(J)$, $V=E[p]$ and $L=\mathbf Q(E[p])$. Thus $K\subset L$ and $[L:\mathbf Q]\le 2(p^2-1)$. Use the **same** [exact $2p$ graph](R2119-the-exact-genus-three-jacobian-spectrum-from-the-actual-two-p-graph.md) for its different rational principal polarizations. For each retained rational bitangent take the actual vertical point
$$
 S_i=[2]f'_i(D_i)\in E^{\delta_i}(\mathbf Q),\qquad
 \delta_i=\tau_i\rho_i\varepsilon .
$$
Here $D_i$ is the difference of its two contacts, $\tau_i$ is the Torelli character, and $\rho_i$ is the permutation sign of the contacts. Use the polarizations of [the archimedean calculation](R2119-the-first-archimedean-term-of-the-actual-rational-contact-from-its-gauss-fibre.md) if $J$ is integral. For nonintegral $J$ use those in [the first local term theorem](R2119-the-exact-first-local-term-of-the-rational-contact-at-every-true-pole.md). When using both calculations discard the union of the two exception sets. There is no assumption on the number of poles or on the class number of $K$.

Write $V_\delta=V\otimes\delta$ for the quadratic twist as a Galois module and $\mathbf Q(\delta)$ for the field cut out by the character. Let $d$ be the rank of the contact classes modulo $p$ in the direct sum of the **ambient** rational Mordell–Weil groups modulo $p$, one per distinct $\delta$. We allow any subfamily.

**Theorem (proved).** Choose a basis of the contact classes from the family. In the presence of the [real sign theorem](R2119-the-real-sign-of-the-actual-contact-and-separation-of-the-two-matched-twist-families.md) or of a true pole inert in $K$, retain the entire basis. Otherwise one can retain at least half of it. Denote the retained size by $d_0$. Among the retained contacts there is a set $I$ of at most two indices with the following property. Form the single field
$$
 B=L\big(\mathbf Q(\delta_i),[p]^{-1} S_i : i\in I\big),
                  \qquad [B:\mathbf Q]\le 8(p^2-1)p^4.           \tag{1}
$$
Here $[p]^{-1}S_i$ means any division point on its stated rational twist. This field is Galois over $\mathbf Q$. In particular the common base has degree $O(p^6)$ regardless of the total number of twisting characters.

For each remaining character $\delta$ let $r_\delta$ count its remaining basis points, $B_\delta=B\mathbf Q(\delta)$, and let $B_*$ be the compositum of these fields with $B$. Let $\mathcal S$ consist of infinity, $p$, and all true poles of $J$. For any field $T$ let $\operatorname{Cl}_{\mathcal S}(T)$ denote the ideal class group modulo the classes of the finite primes over $\mathcal S$. There are Galois-equivariant quotients
$$
 \begin{aligned}
 \operatorname{Cl}_{\mathcal S}(B_\delta)/p
            &\twoheadrightarrow V_\delta^{\,r_\delta},\\
 \operatorname{Cl}_{\mathcal S}(B_*)/p
            &\twoheadrightarrow
              \bigoplus_{\delta}V_\delta^{\,r_\delta},
         &\sum_\delta r_\delta&=d_0-|I|.                          \tag{2}
 \end{aligned}
$$
Every field $B_\delta$ has degree at most two over the **same** $B$. If $B_\delta\ne B$, the first quotient is already obtained on the kernel of the norm to $\operatorname{Cl}_{\mathcal S}(B)$. The simultaneous relative kernel gives all the summands with $B_\delta\ne B$. The division extensions giving (2) are everywhere unramified and split completely above $\mathcal S$. One may further include in $\mathcal S$ every rational prime $q\ne p$ with $q\not\equiv\pm1\bmod p$, in the sense that the Artin quotients kill the primes above all such $q$.

In particular, for integral $J$ the simultaneous quotient has $\mathbf F_p$-dimension at least $p^{1/2-o(1)}$. The same conclusion holds for nonintegral $J$ whenever a fixed positive proportion of the height lies on at most $p^{3/2-\eta}$ rational places for a fixed $\eta>0$, by [the pole threshold theorem](R2119-a-three-halves-pole-threshold-for-the-residual-rank-of-the-actual-contacts.md). In the general nonintegral case (2) holds with the actual residual rank, even when that rank is small.

The previous [everywhere-unramified common division-field construction](R2119-everywhere-unramified-common-division-fields-and-relative-class-group-quotients.md) chooses auxiliary specializations in a rational pencil and prescribes local divisibilities by approximation. Here the points are prescribed in advance by the unique rational bitangents. The field in (1) removes the need to impose a local condition at $p$ on any of them.

## 1. The paired classes and their independence

Write $\chi_i=\delta_i\varepsilon$. The point $S_i$ has an actual matched point $T_i\in E^{\chi_i}(\mathbf Q)$ whose mod-$p$ Kummer class maps to that of $S_i$ under the fixed graph isomorphism. Indeed choose any geometric lift $R_i$ of $D_i$ through the full twisted product isogeny $\pi^{\chi_i}$, with $D_i$ viewed on $A^{\chi_i}$. Then
$$
          [2p]R_i=(X_{i,1},X_{i,2},Y_i),
                  \qquad Y_i=f'_i(D_i),
$$
is rational on the product of the three indicated twists. Take $T_i=[2]X_{i,2}$ and $S_i=[2]Y_i$. The cocycle of $R_i$ takes values in the graph $(0,t,U t)$ on $2p$-torsion. Applying $[4]$ to that cocycle gives the two $p$-division cocycles in the last two slots related by $U_p$. This works also after restriction to a decomposition group. Over fields trivializing the signs and $V$, either division field therefore determines the other.

The residual image in the normalizer has rotation subgroup of projective order at least $(p+1)/3$, as in [the adelic Kummer calculation, §1](R2119-the-entire-adelic-kummer-defect-is-bounded-by-the-actual-cartan-depth.md). The two eigenspaces for rotations over $\overline{\mathbf F}_p$ are distinct and interchanged by any reflection. Hence $V$ is absolutely irreducible, with endomorphisms only the scalars. Its only possible self-twists are $1,\varepsilon$. To check this, restrict to $G_K$. If a quadratic character interchanged the two eigencharacters, their ratio would have order at most two, contrary to the projective rotation order. Otherwise it fixes them and is trivial on $G_K$. The self-twist by $\varepsilon$ is realized by $U_p$.

For a family without any $\delta,\delta\varepsilon$ pair, the modules attached to distinct characters are consequently nonisomorphic. The real sign theorem guarantees this disjointness when $\log|J|_\infty\ge cp$ with its stated exclusions. In particular this applies to all integral $J$. At an inert true pole all the $\delta_i$ restrict to the same character $\psi_q\varepsilon$, where $\psi_q$ is the local splitting sign, by [the rational line theorem](R2119-the-rational-bitangent-at-every-pole-and-a-small-third-coordinate-for-any-lift.md). This also gives disjointness. In the remaining case, in each pair $\delta,\delta\varepsilon$ keep the character with the larger number of basis members. This proves the claimed size $d_0$.

Let $M$ be $L$ with the retained character fields adjoined. Its degree over $\mathbf Q$ is prime to $p$. Inflation-restriction therefore preserves independence of the Kummer classes for each character upon restriction to $G_M$. Since $G_M$ acts trivially on the coefficient modules, the restrictions are homomorphisms, and the image of the joint homomorphism is
$$
                     \bigoplus_{i\text{ retained}} V_{\delta_i}.
                                                                    \tag{3}
$$
Indeed its image is stable for the action of $\operatorname{Gal}(M/\mathbf Q)$ by the cocycle identity. A proper submodule of this semisimple module would be killed by a nonzero map to a simple summand. By the preceding endomorphism and nonisomorphism calculations such a map is a scalar relation among the classes of just one character, which is impossible. This proves (3).

## 2. Removing the local classes at p

For any local quadratic character $\alpha$ of $\mathbf Q_p$,
$$
                  \dim_{\mathbf F_p} E^\alpha(\mathbf Q_p)/
                                   p E^\alpha(\mathbf Q_p)=1.       \tag{4}
$$
Indeed the rational $p$-torsion is zero. If a vector were fixed by the local group, an element with determinant different from $\pm1$ would have distinct rational eigenvalues $1,\det$. Such an element exists by local surjectivity of the cyclotomic determinant. It cannot lie in a nonsplit Cartan, and an element of the other coset has trace zero, which also excludes it. Twisting by a scalar sign preserves both statements. Finally the local group of points is compact and contains an open subgroup isomorphic to $\mathbf Z_p$ by the elliptic formal logarithm on a sufficiently deep neighborhood of zero. Multiplication by $p$ on the finite quotient has kernel and cokernel of equal size. Applying the kernel-cokernel sequence and using vanishing of the $p$-torsion gives (4).

There are four local quadratic characters since $p$ is odd. The Cartan character at $p$ is the nontrivial unramified one because $p$ is inert in $K$. Group these four characters into two pairs $\{\alpha,\alpha\varepsilon_p\}$. Fix one local twist $E^\alpha$ in each pair. For a retained vertical point in that pair take either $S_i$ or $T_i$, so as to have a point on $E^\alpha$ after a local twisting identification. The Kummer class of this point determines that of $S_i$ by §1. In each pair where any of these local points has nonzero class choose one such index for $I$. By (4) its class spans all the local classes in that pair.

Adjoin to $L$ the fields and division points in (1). All conjugates of each division point are obtained by translation by the $p$-torsion of its own rational twist, already defined over the base with its sign adjoined. This proves normality and the bound
$$
              [B:\mathbf Q]\le 2(p^2-1)2^{|I|}p^{2|I|}.
$$
At a place of $B_\delta$ over $p$ all chosen local representatives of that pair are now divisible by $p$. Indeed the representative for the chosen index becomes divisible by construction and by the matched isomorphism, and all the others are scalar multiples of it modulo local $p$-multiples before extension. Switching between the two slots is again legitimate by §1. Equivalently, restrict the local Kummer classes to the local field of $B_\delta$ and use the isomorphism $U_p$ whenever the slot was changed. Thus every remaining vertical class vanishes over its stated field locally at $p$. This holds at every place above $p$, either by the same argument in the chosen embedding or by normality.

## 3. The other places

At a true pole $q\ne p$ the exact first local term gives a representative of $S_i$ in the principal units of the split Tate curve. Multiplication by $p$ on this subgroup is a bijection, by Hensel's lemma. The unique preimage there descends to $\mathbf Q_q$ on the original local twist. In fact its conjugates remain in the principal-unit subgroup, since the twisting action is ordinary Galois action possibly followed by inversion. This also proves divisibility when the local Tate form is nonsplit. Hence the division fields split completely there over a base containing the twisted $p$-torsion.

At a finite prime $q\ne p$ of potential good reduction, the original curve has good reduction over $L$ locally. Indeed the image of inertia on $T_p E$ is finite, and after adjoining $E[p]$ it lies in the torsion-free principal congruence group. Apply Néron–Ogg–Shafarevich. Over $B_\delta$ the indicated twist is trivialized, so all division extensions there are unramified. More explicitly the point extends to the proper abelian scheme and its inverse image under $[p]$ is finite étale over the local valuation ring.

For the additional splitting statement, at $q\ne p$ a local point group has finite index open pro-$q$ subgroup, so is $p$-divisible if it has no rational $p$-torsion, by the same kernel-cokernel count as in (4). A fixed vector on the twisted $p$-torsion would force an element lifting Frobenius of determinant $q$ to have eigenvalues $1,q$. The nonsplit normalizer argument above requires $q\equiv\pm1\bmod p$. This proves the additional assertion. In fact any $q\ne p$ of additive potentially good reduction on the given twist has the same splitting property. Inertia there has determinant one, and a fixed nonzero vector would make each inertia element unipotent, hence the identity in the prime-to-$p$ normalizer. As above finite inertia would then already vanish on $T_p$, contrary to additive reduction.

## 4. The class groups

We have $B_*=MB$. In (3), restriction from $G_M$ to $G_{B_*}$ imposes just that the coordinates indexed by $I$ vanish, since it fixes those division points. Therefore the extension obtained by adjoining the remaining division points over $B_*$ has the full direct-sum translation group in (2). The extension for a single character over $B_\delta$ also has the full stated group, since it does already after extension of the base to $B_*$. The fields of the division points are Galois over $\mathbf Q$ for the same reason as in §2, and conjugation acts on the translation groups by their displayed Galois modules.

By §§2–3, these extensions are unramified everywhere and split above $\mathcal S$ (there is no ramification at infinity in an odd-order extension). Artin reciprocity gives the equivariant quotients (2). If $B_\delta\ne B$ take the involution $\sigma$ over $B$. It acts by negation on the translation module, so the class $c-\sigma c$ belongs to the relative norm kernel and maps to twice the image of $c$. This proves the relative assertion because $p$ is odd. For the simultaneous version choose any one desired summand in a character nontrivial on $G_B$. Lift an arbitrary target there with zero in all other summands, and use an automorphism over $B$ negating that character. This gives surjectivity onto the asserted sum by addition. The argument does not require independent quadratic characters over $B$.

The integral assertion follows now from [the matched rank theorem](R2119-half-power-rank-at-every-actual-curve-and-matched-classes-of-both-real-signs.md). The separate fields in (2) can vary and have no asserted uniform discriminant bound. In particular the theorem does not give this rank over a single extension of bounded degree over $B$.
