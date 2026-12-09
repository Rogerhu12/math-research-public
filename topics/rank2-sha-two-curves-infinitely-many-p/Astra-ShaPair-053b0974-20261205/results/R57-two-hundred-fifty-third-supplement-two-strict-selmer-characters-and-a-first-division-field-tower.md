# R57.253 — Two original strict Selmer characters and an unramified tower over the first division field

For the fixed abelian surface \(A=E_{137}\times E_{219}\), put \(F_p=\mathbf Q(i)(A[p])\). Let \(H_p\) be the Galois group of the maximal everywhere-unramified pro-\(p\) extension of \(F_p\) in which every place above \(2,3,73,137,p\) splits completely.

**Theorem.** For every sufficiently large rational prime \(p\), if either original usual \(\mathrm{Sha}[p^\infty]\) is infinite, then \(H_p\) is infinite. In particular, finiteness of \(H_p\) would imply finiteness of both original whole primary groups at that prime. This is a necessary arithmetic consequence, not an independent upper bound for \(H_p\); no infinitude of primes with finite \(H_p\) is proved.

The proof first keeps the two one-dimensional CM characters in the first one-sided division field at split primes. It then treats the inert primes, with their two-dimensional residue coefficient field, and passes to the common normal field \(F_p\). The entire usual original Selmer conditions are retained. The weighted group-algebra estimate is proved directly below.

Write E for the congruent-number curve with parameter 137, E' for the one with parameter 219, K=Q(i), and δ for the quadratic character of K cut out by √30003. Over K the two curves have CM by the full Gaussian ring and their π-adic characters are ψ and ψδ. Here p=π barπ is a good rational prime splitting in K, with the choice of π used consistently for both curves. Put S equal to all places of K above 2,3,73,137,p, with the modified complex places understood. Put

    L=K(E[π],√30003)=K(E[π],E'[π]).

Let H be the Galois group over L of its maximal everywhere unramified pro-p extension in which all places over the finite S split completely. For every sufficiently large split p, if either of the two original usual p-primary Tate–Shafarevich groups is infinite, then H is infinite. The proof shows that the arithmetic generator and relation bounds make the weighted Golod–Shafarevich inequality for a finite group impossible. There is no passage up the π-power division tower. The first layer L is Galois over K, and choosing π does not require an assertion of normality over Q. Finiteness of H at infinitely many split p would yield simultaneous finiteness of the two original primary groups on that set. We do not establish such an arithmetic upper bound. All arguments below use residual cohomology in the actual two weight-one characters. No uniformity in critical values of increasing weights is needed.

## The two generators' characters

Put k=F_p, χ=ψ mod π. For sufficiently large p, Δ=Gal(L/K) is k^× × {±1}, with coordinates χ and δ. At π the CM connected p-divisible group has cyclotomic inertia on its Tate line, since its ordinary étale complement is unramified and the total determinant is cyclotomic. At barπ the chosen line is unramified, whereas the mod-p cyclotomic character is surjective on inertia. Finally δ ramifies at 73, where E has good reduction. These facts give both independence and the degrees asserted. In particular the cyclotomic mod-p character is not a character of Δ.

For a character φ of Δ let d_φ be the dimension of the group of classes in H¹(G_{K,S},k(φ)) restricting to zero in the full H¹ at every finite v in S. Write b and b' for the rational p-Tate dimensions of the usual Sha of E and E' over Q, respectively. Then for all sufficiently large split p

    d_χ ≥ 1+b,     d_(χδ) ≥ 1+b'.

Indeed Ind_K^Q Q_p(ψ) is the actual Tate module tensored with Q_p of E over Q: restriction splits into two lines and conjugation interchanges them. Shapiro for global and all local conditions takes the usual finite condition to the usual condition. The rational usual ground Selmer dimension is 2+b by the Kummer sequence and the known rational rank two. At p its finite local image has dimension one, attained by any nontorsion rational point since the local points modulo torsion have a one-dimensional nonzero elliptic logarithm. Away from p the rational finite subgroup is zero (potentially good reduction and Frobenius of nonzero weight). Hence the rational strict dimension over K is 1+b. The same calculation applies to E'. Usual Sha is p-cofinitely generated, and for these elliptic curves its corank is even by the usual p-parity theorem of Dokchitser–Dokchitser, Theorem 1.4, as already used in R57.157 and checked directly below. Thus infinitude gives b≥2. The argument uses parity of **corank**, not just the pairing on Sha modulo its divisible subgroup.

For passage to integral classes, local invariants of k(χ),k(χδ) at S are zero for large p. At each fixed old prime pass to a fixed local extension where E and E' have good reduction. A power of the corresponding good Frobenius eigenvalue is a fixed algebraic integer of complex absolute value greater than one, so congruence of that power to one eliminates only finitely many rational p. At π use full inertia, and at barπ the unit Frobenius eigenvalue is a Gaussian generator β of norm p, possibly with a Gaussian unit or twist sign according to the convention. The congruence β≡u modulo the chosen Gaussian prime for u in μ₄ is impossible for large p: p would divide N(β−u)=p+1−2 Re(β bar u), which differs from p by a nonzero odd integer of absolute value less than p. This works also after multiplying by the sign of δ. Vanishing of local residual invariants makes local integral H¹ p-torsion free. The strict kernel in integral H¹ is saturated and is a lattice in the strict rational group; reduction of global H¹ modulo p injects into H¹ with residual coefficients. This proves the lower bounds.

## A relation estimate with the strict local condition

The union of the fields defining H is Galois over K. Write J for its group over K, with extension 1→H→J→Δ→1. A decomposition subgroup at v in S maps isomorphically onto its image Δ_v in Δ by the splitting requirement over L. Its order is prime to p. Inflation and class field theory identify

    d_φ = dim Hom(H,k(φ))^Δ = dim H¹(J,k(φ)).

For example, to see the descent without any choice of a splitting of J→Δ, a strictly locally trivial cocycle gives an abelian p-extension over L unramified outside S and split at S; conversely each Δ-equivariant character of H extends to a global cocycle because H¹ and H² of Δ in such coefficients vanish. At S the inflation from Δ_v has zero H¹.

Let r_φ=dim H²(H,k(φ))^Δ=dim H²(J,k(φ)), with continuous cohomology. There is an injection

    H²(J,k(φ)) → H²_c(G_{K,S},k(φ)).

Here compact cohomology uses the mapping cone of restriction to all the full local complexes at S, shifted by minus one. To define the map, first use the same cone on J and the subgroups Δ_v. Positive-degree cohomology of each Δ_v vanishes, so degree two of this relative complex is canonically H²(J,k(φ)). Pull back along the global and decomposition quotient maps. For injectivity take an extension of J by k(φ) representing a class in its kernel. Each Δ_v has a splitting, unique up to conjugation by the abelian kernel, since H¹ and H² vanish there. A relative nullhomotopy is a continuous lift from G_{K,S} into the extension whose restriction at every v is, up to kernel conjugacy, the prescribed splitting of Δ_v. This description follows directly by writing the extension by a normalized two-cocycle and its splitting by a one-cochain; the local zero-cochains record the conjugacies. Passing to G_L, such a lift has pro-p image in the preimage of H, is unramified outside S, and is trivial on each full decomposition group over S. The kernel of G_{K,S}→J is contained in G_L, and by maximality of H this kernel maps to one. The lift therefore descends to a splitting over J. Continuous cocycles here give profinite extensions, the kernel being finite. This proves injectivity including the full local splitting requirement.

Global duality gives H²_c(G_{K,S},k(φ)) dual to H¹(G_{K,S},k(φ)^*(1)). For a one-dimensional module over the imaginary quadratic field the Euler characteristic over G_{K,S} is −1. Poitou–Tate and local duality give the exact count

    h²_c(φ) = 1 + d_φ + Σ_(v finite in S) h⁰(K_v,φ) − h⁰(K,φ) + h⁰(K,φ^*(1)).

Indeed the kernel in the localization of H² of the dual is the dual of the strict H¹(φ), and its image has dimension equal to the sum of the local H⁰(φ) dimensions minus h⁰(K,φ). Modified complex terms are zero. The last global H⁰ term vanishes because inertia at barπ acts trivially on φ and nontrivially on k(1). Consequently

    r_φ ≤ d_φ + 1 + s_φ,       s_φ=Σ_(v finite in S) h⁰(K_v,φ).

This uniform bound includes all characters, including the trivial one, and does not assume any fine Selmer conjecture.

## The weighted inequality directly in a hypothetical finite group algebra

Assume for contradiction that H is finite. Schur–Zassenhaus gives a complement to H in J (if H is finite this is an extension of finite groups). Use it to let Δ act on A=k[H]. The augmentation ideal I is nilpotent. The multiplicity of φ in I/I² is d_φ since its k-dual tested against k(φ) gives the above equivariant Hom. Choose an eigenbasis and equivariant lifts x_i in I, which exist by semisimplicity of k[Δ]. These generate A as an algebra, by nilpotence of I. Every character is uniquely χ^j δ^e, 1≤j≤p−1, e=0 or 1. Give a generator of type φ weight w(φ)=j. Filter A decreasingly by the spaces spanned by words of weight ≥n. This is a finite multiplicative filtration because I is nilpotent and the weights are positive and bounded by p−1. Let a(t) denote its polynomial of associated graded dimensions, with a(0)=1.

Use the free left A-module M on the eigenvectors X_i of the same types, with weights w_i, mapping X_i to x_i in I. Filter by the weights with the shifts w_i. The map M→I is strict and surjective because each nonconstant word has a last letter. Let B be its kernel with the induced filtration. Then

    Hilb(B;t)=1 + a(t)(Σ_i t^{w_i}−1).

Furthermore B⊂IM, since the x_i are independent modulo I². The multiplicity of φ in B/IB equals r_φ. Indeed this is the relation space of the minimal projective resolution of k over the finite local algebra A: appending a free module induced from B/IB to M→A→k gives its third term, and the induced maps on applying Hom_A(−,k) are zero. This construction is equivariant by the chosen complement and Maschke; Ext²_A(k,k(φ)) computes group cohomology. Choose equivariant lifts y_j of these minimal generators. They generate B as a left module by nilpotence.

Each y of type χ^jδ^e can be expressed as a sum of eigenwords followed by X_i, with at least one preceding letter because B⊂IM. Projection by the Δ-idempotent onto its own type removes words of other types. The total weight of surviving terms is positive and is congruent to j modulo p−1. In particular y has filtration at least b(φ)=j if j≥2, and at least b(φ)=p if j=1, since weight one words would have length one. This last improvement is needed.

The module map ⊕_y A[-b(type y)]→B is a surjection preserving decreasing filtrations. It need not be strict. At every degree n the cumulative dimension below n of B is at most that of the source because the induced maps modulo filtration n are surjective. Multiplying these inequalities by (1−t)t^{n−1} and summing gives Hilb(B;t) ≤ a(t) Σ_φ r_φ t^{b(φ)} for every 0<t<1. Together with the exact expression this gives the necessary condition for finiteness

    1 ≤ a(t) [1−Σ_φ d_φ t^{w(φ)} + Σ_φ r_φ t^{b(φ)}].          (1)

This establishes the needed weighted Golod–Shafarevich test without a discarded term from a non-strict filtered presentation. For a general finitely generated pro-p H the usual completed group algebra has the same Golod–Shafarevich test, but finite H and (1) suffice here.

Write d₁=d_χ+d_(χδ), let s_total be the number of finite places in S (an absolute constant), and put s_bar for the local terms from barπ. The bracket in (1) is at most

    1−d₁(t−t^p)+2t^p + 2Σ_{j=2}^{p−1}t^j
      + Σ_{j,e} s_(χ^jδ^e) t^{b(χ^jδ^e)} .                         (2)

All unknown quantities d_φ for j≥2 cancel character by character. For every fixed D, at all sufficiently large p the local H⁰ at fixed old places is zero for every j≤D and both signs. Take a common finite local extension giving good reduction and trivializing δ; none of the positive powers of its fixed norm-greater-than-one Frobenius eigenvalues equals one in characteristic zero. At π use full cyclotomic inertia for j<p−1. It follows that the local errors excluding barπ are at most 2 s_total t^{D+1}/(1−t). One may enlarge the finite excluded set for any fixed D.

It remains to control barπ deterministically. Write β=a+Bi for the unit Frobenius eigenvalue of E at the selected embedding, so Nβ=p and 2a=a_p(E). The curve has full rational two-torsion and good reduction, hence p+1−2a is divisible by four and a is odd. Let r be the order of its residue and m=r/gcd(r,2), the order modulo the subgroup {±1}. Residual invariants at barπ of type χ^jδ^e require m|j. We claim m≥4 for all sufficiently large p. The norm argument above excludes m=1,2, as all fourth roots of unity lift to Gaussian units. If m=3, the residue is a primitive third or sixth root, hence annihilated by X²+X+1 or X²−X+1. Its residue equals 2a, since its conjugate is zero at the selected embedding. Consequently p divides 4a²±2a+1. This integer is positive and less than 5p for large p since |a|≤√p. It is 3 modulo 4, since a is odd, whereas p is 1 modulo 4. Its positive quotient by p must therefore be 3. Substitution of p=a²+B² gives (a±1)²=3B², forcing B=0 over the integers and contradicting primality of the split norm. This proves the claim.

If either b or b' is positive, d₁≥4. Set t=2/5. The constant and geometric terms in (2), using d₁≥4, are bounded by

    1−4t+2t²/(1−t)+6t^p = −1/15 + 6t^p.

The entire barπ contribution, including both signs, is at most 2t^m/(1−t^m) ≤ 2t⁴/(1−t⁴) = 32/609 < 1/15. Choose D so that 2 s_total t^{D+1}/(1−t) is strictly less than half the remaining margin, then take p sufficiently large with 6t^p less than its other half. Formula (2) is negative. This contradicts (1). All exclusions are now finite, and no varying-order estimate or density exception is involved.

The abelianizations considered in the enlarged mother R1551 already locate strict Selmer classes in a tame division-field class group and identify its first augmentation quotient after a separate cyclic base change. Here the group is the full nonabelian S-split unramified pro-p group of the very first field L/K and the inequality uses both weight-one characters. Neither the finite abelian class group of each number field nor p-rationality of K provides finiteness of H for infinitely many p. This distinction matters even though the ground field K has class number one.


## Inert primes and the common normal first division field

The argument of the first-level equivariant tower proof covers the inert good primes as well. Let p≡3 (mod 4) be sufficiently large and k=F_(p²). Use the residual Gaussian CM character χ:G_K→k× on E₁₃₇[p], and δ=χ₃₀₀₀₃|G_K. The field is L=K(E₁₃₇[p],√30003), with Δ=k× × C₂. The formal CM group at the unique p-place of K has height one as an O_(K,p)-module (height two as a Z_p-formal group); its local unit inertia acts surjectively on E[p] by all k×. One can also deduce the surjection from CM reciprocity on local units at a prime of good reduction; in residue degree two the two embeddings only transpose χ and χ^p. The character δ is independent by its ramification at 73, where E₁₃₇ has good reduction. The determinant on the underlying F_p-plane is χ^(p+1), hence the residual cyclotomic character on G_K is χ^(p+1). In particular L contains μ_p. All roots of unity needed for the Δ-idempotents lie in k.

The same generator and relation counts hold with k as coefficient field. Indeed Ind_K^Q V_χ is V_p E⊗Q_(p²), where V_χ denotes the one-dimensional CM line over the unramified quadratic coefficient field. Local and global Shapiro with scalar extension identify the usual ground finite dimension with 2+b and the local image dimension with one over that coefficient field. Local H⁰ of the two residual degree-one characters vanishes at p by full inertia, and at fixed old places for all large p by the same fixed good Frobenius eigenvalues. Reduction of the integral strict lattice therefore gives d₁≥2+b+b'. There is no assumption of ordinary reduction in this argument.

Use weights j=1,…,p²−1 for the two characters χ^jδ^e and give the minimal relations of type j=1 weight at least p². Equation (1) of the split proof follows identically using k[H]. The compact relative injection is unchanged. The term h⁰(K,φ*(1)) in the Poitou–Tate formula now contributes one additional possible relation, for the single character φ=χ^(p+1), of weight p+1. At the unique study place, local H⁰ is zero for every j<p²−1 by inertia. At fixed old places, for each fixed D all local H⁰ vanish for j≤D outside finitely many p. There is no second study place. With t=2/5, if either b or b' is positive, the finite-group bracket is at most

    −1/15 + 6 t^(p²) + t^(p+1) + 2 |S_fin| t^(D+1)/(1−t).

Taking D fixed large and p sufficiently large rules out finiteness. As for the split theorem, b and b' are even by usual p-parity.

There is a single canonical formulation for all sufficiently large rational study primes. For the fixed abelian surface A=E₁₃₇×E₂₁₉ take F=K(A[p]). This field is normal over Q. In the inert case F=L: the kernels of χ and χδ intersect in the kernel of (χ,δ), and over K the other residual embedding is the p-th power of the same character. In the split case F is obtained from the one-sided division field L by including the conjugate Gaussian characters, so [F:L] is prime to p. Any unramified pro-p tower supplied over L is disjoint from F over L; base change preserves its infinitude and the requirement of complete splitting at S. In particular, if either original primary group is infinite then the usual S-split unramified pro-p group over F is infinite, for every sufficiently large prime of either study type. No new affirmative upper bound for F is part of this deduction.


## Primary input and scope of the review

The parity input in both study types is [T. Dokchitser and V. Dokchitser, *On the Birch–Swinnerton-Dyer quotients modulo squares*, Ann. of Math. 172 (2010), Theorem 1.4](https://annals.math.princeton.edu/wp-content/uploads/annals-v172-n1-p11-p.pdf#page=3). This theorem concerns the usual \(p^\infty\)-Selmer corank over \(\mathbf Q\) for every prime; it does not assume finite Sha. Its distinction from the paper's conditional statement about the Mordell–Weil rank is essential. The original rank two and root number \(+1\), already used in R57.157, therefore make each original Sha corank even. No ordinary-only pairing theorem has been transferred to supersingular primes.

The first-layer group here is different from the finite abelian class-group quotients in the mother topic's R1551 and from the growing division fields of the separate strict semiabelian construction. The proof uses the full nonabelian group, the actual local splitting requirements, the relative compact-cohomology injection, and the finite group algebra with its complete character action. The local error at the second ordinary place is bounded by a direct Frobenius calculation, so the final claim has only finitely many excluded primes, with no omitted density-zero set.

Root read the complete split proof and inert addendum, checked the relative extension argument and the non-strict filtered-module inequality, and read the published parity theorem directly. The integer \(B\) in the Gaussian Frobenius calculation is unrelated to the Sha coranks \(b,b'\). Both original completion standards remain open: the finiteness of each number field's ideal class group does not imply finiteness of its maximal unramified pro-\(p\) group, and no source of infinitely many finite \(H_p\) has been established.
