# The unique local sign obstruction on the original octahedral three-types

**Proved.** Suppose $E/\mathbf Q$ is non-CM, $J=j(E)$ is not a rational cube, and $p$ is a sufficiently large actual nonsplit-normalizer prime. Let $K$ be its rotation field, $\eta=\chi_{-3}$, $\alpha$ an odd character of conductor $p$ and order greater than two. Take **any** normalized weight-two newform $f$ of exact level $9p$ and character $\alpha\eta$. Write
$$
 R_\phi=\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}\phi,\qquad
 W=W(E[3])
$$
for a character of the actual Cartan $C=\mathbf F_{p^2}^\times$ extending $\alpha$ on scalars, pulled back over $K$, and either odd-central cuspidal spin of $\mathrm{GL}_2(\mathbf F_3)$ on the actual three-torsion. For each such $f$ at least one pair $(\phi,W)$ is detected, in the sense of a nonzero finite logarithm on the corresponding marking block. Every detected pair satisfies
$$
                 L(f\otimes R_\phi^\vee\otimes W^\vee,1)=0.        \tag{1}
$$
The four-dimensional Artin tensor is irreducible for **all** pairs. The global sign equals the sign at three. There it is negative precisely in the following two disjoint cases, stated in terms of $R_\phi$ and $W$ restricted to the decomposition group:

* both are tame irreducible;
* both are wild and their kernels on wild inertia agree.

In every other case (1) is a positive-sign zero of order at least two. The first alternative needs actual order four on inertia in $R_\phi$ and order eight on inertia in $W$. The wild kernels in the second alternative have index three. Neither the sign test nor (1) assumes good reduction up to twist at 3 or $p$. In particular if the actual $p$-inertia **at 3** acts through scalars then (1) is a genuine positive-sign obstruction for every $f$, whatever the behavior at $p$. These signs and assertions are about finite labels of the original curve; a negative sign does not give an excess zero.

## 1. Which representations can be detected?

Use [the two odd central types theorem, §§1–4](R2119-two-odd-central-types-and-a-positive-triple-product-zero-for-every-individual-form.md) with [the unconditional contact theorem](R2119-an-unavoidable-elliptic-contact-on-the-original-curve-without-neighbors.md). In particular $f$ is non-CM, the family has $(p+1)/3+O(1)$ forms, $R_\phi,W$ are irreducible and odd of respective determinants $\alpha,\eta$, and at least one actual detected pair has a finite Kummer class with nonzero localization at every auxiliary embedding. For any detected pair this last assertion follows from [transport of the logarithm](R2119-transporting-the-actual-detected-logarithm-to-every-ordinary-place.md) on its block. One can first take the blocks for the abstract product of the normalizer at $p$ with the three-marking group, and only then pull back to the joint image.

The resolvent and transitivity argument in [the octahedral theorem](R2119-many-positive-sign-octahedral-zeros-from-original-three-or-four-isogenies.md) gives projective three-image $S_4$. Indeed the pair partitions give the splitting field of $X^3-J$ and no rational three-line is allowed. On $G_K$ the projective image of $W$ therefore contains $A_4$. In particular it is irreducible and has no nontrivial self-twist: such a twist would be quadratic by determinants, and on its kernel the two eigenspaces of an intertwiner would give stable lines. The projective image there would still contain $A_4$. As $\phi^p\ne\phi$ by the odd center, the index-two induction of $\phi\otimes W|_{G_K}$ is irreducible, as asserted.

In unitary normalization all finite signs other than at 3 are positive since the first parameter is principal and the determinants multiply to one. In detail the tensor is a four-dimensional parameter plus its dual, with determinant of the first half at $-1$ a fourth power times two squares. At infinity there are four identical weight-two factors up to sign twist, giving $+1$. The same local duality argument applies at 3 if either Artin parameter is reducible there.

## 2. Local parameters at 3

Put $k=\mathbf Q_3$ and let $P$ be wild inertia. The remaining case has three irreducible Weil parameters
$$
             A=\mathrm{WD}(f)_3,\quad B=R_\phi^\vee|_{W_k},
                     \quad D=W^\vee|_{W_k}.
$$
Here $A$ is supercuspidal of conductor two by §1 of the two odd central types theorem, hence tame by the Artin conductor formula. All three determinants are tame. An irreducible tame two-dimensional parameter is induced from the unramified quadratic extension. Indeed it has two distinct tame weights exchanged by Frobenius, so their exponents on $\mathbf F_9^\times$ are $a,3a$ modulo eight, with $a\ne0,4$. The determinant on inertia is nontrivial exactly for odd $a$. Thus for $A$ and tame irreducible $D$ the exponents are odd, and for tame irreducible $B$ they are $2,6$. In particular the inertia orders in the first negative case are necessary.

The wild image of either Artin parameter, if nontrivial, is cyclic of order three. For $D$ this follows from $|\mathrm{GL}_2(\mathbf F_3)|=48$. For $B$ the prime 3 cannot be a pole by the original Tate criterion, and the inertia on prime-to-three torsion acts through the origin-preserving automorphisms of a good special fiber. In characteristic three that group has order at most twelve and 3-part at most three (J. Silverman, *The Arithmetic of Elliptic Curves*, 2nd ed., 2009, Appendix A, Prop. 1.2). In either case the two wild characters are inverse and distinct by the determinant. In an irreducible parameter the stabilizer of either wild weight has index two; the parameter is induced from a character on that subgroup. The quadratic field is determined by the unordered pair of weights, and equal wild kernels give the same pair since both quotient groups have order three.

If $D$ is wild its inducing field is $L=\mathbf Q_3(\sqrt{-3})$. In fact the nonidentity unipotents in the wild three-image have a unique fixed line, so its normalizer is the upper triangular group in a suitable basis. Conjugation on the order-three group by a triangular element is its diagonal ratio, equal over $\mathbf F_3$ to its determinant. That determinant is the mod-three cyclotomic character on $E[3]$. The finite spin is faithful on the unipotents, so the nontrivial coset exchanges the two wild weights. This also proves irreducibility of $D$ whenever it is wild.

## 3. Trilinear test at three

We use D. Prasad, [*Trilinear forms for representations of GL(2) and local $\epsilon$-factors*, Compositio Math. 75 (1990), Theorem 1.4 and §7, especially Proposition 7.2](https://www.numdam.org/item/CM_1990__75_1_1_0.pdf#page=30). The residue characteristic is odd. Write $X'$ for the division-algebra representation attached to $X$. The sign is negative exactly when $A'\otimes D'$ contains $(B')^\vee$. For Weil induction from a quadratic field use the parametrization in §§7–8 of that paper: the central character is the inducing character restricted to $k^\times$ times the quadratic field character.

For conductor two the representation on the division algebra has dimension two and kills the first principal units. On the residue units $\mathbf F_9^\times$ its weights are the two tame exponents of §2. A division uniformizer exchanges their lines and its square is central (choose square 3). These statements also follow from the unramified character formula in §7 at conductor two: off the scalar residue classes the trace is the sum of the two weights, with the scalar values fixed by the central character. The weights and central character determine the representation by the exchange description. For three tame factors let $a,c$ be the odd exponents for $A,D$. Of the two pairs generated by $a+c,a+3c$ exactly one is $2,6$: these sums differ by two modulo four. Its two weight spaces form the required constituent, since the central character is already that of $(B')^\vee$. If precisely one Artin factor is wild the sign is positive: a tensor of two conductor-two factors is trivial on the first principal units, and an irreducible wild factor has larger conductor.

Suppose both are wild and write $D=\operatorname{Ind}_L\gamma$. By Proposition 7.2, since $A$ has strictly smaller conductor, $A'\otimes D'$ is the sum of the representations parametrized by $\gamma\mu$ for the two weights $\mu$ of $A'$ on $L^\times$. They are precisely **both** tame extensions of $\det A$ from $k^\times$ to $L^\times$. Indeed $L/k$ is ramified, so residue units are scalar and principal units act trivially. A uniformizer of $L$ belongs to the odd-valuation coset on the division algebra, interchanges the two residue lines of $A'$, and its two eigenvalues are opposite. This gives both possibilities, since $L^\times/(k^\times U_L^1)$ has order two.

The occurrence in question thus requires the same wild weights in $B^\vee$ as in $D$. Conversely if these weights agree, the stabilizer argument gives $B^\vee=\operatorname{Ind}_L\nu$ with $\nu$ chosen to agree with $\gamma$ on $P$. Therefore $\nu/\gamma$ is tame and restricts to $\det A$ on $k^\times$ by the determinant identity (the two field characters cancel). It is one of the two $\mu$ just found. This proves sufficiency and completes the sign test.

## 4. Central vanishing when the sign is positive

For a negative sign the functional equation gives (1). Holomorphy at the center follows also by tensor transfer of the dihedral and octahedral weight-one forms and Rankin–Selberg against $f$ (the infinity types exclude a pole). For a positive sign we detail the common-level point.

The two weight-one forms for the duals exist by theta series and solvable Artin modularity, as in [the spin recombination theorem, §3](R2119-recombining-the-true-dihedral-inductions-in-the-eisenstein-noncube-case.md). There is no real multiplication for the octahedral factor. The dihedral factor has only its imaginary inducing field unless its projective image is the four-group. In that event choose an element nontrivial on the unique real quadratic subfield of the projective field; multiply it by complex conjugation if necessary to make the octahedral image nonscalar too. The first image stays nonscalar. Otherwise use complex conjugation. As in [the level $3p$ theorem, §3](R2119-all-individual-principal-systems-of-level-three-p-on-original-rational-cubes.md), Chebotarev, the density-zero trace theorem and the Deligne norm argument now give an auxiliary prime $\ell$ of good ordinary reduction for a suitable embedding of $f$, with both weight-one forms regular and the real multiplication condition satisfied.

Apply Bertolini–Seveso–Venerucci, [*Reciprocity laws for balanced diagonal classes*, Astérisque 434 (2022), Theorem B and §§8–9.1](https://www.math.mcgill.ca/darmon/pub/Articles/Research/70.DR3/asterisque.pdf#page=89). Assumptions 1.1, 1.2 and 1.7 are exactly the regularity/real multiplication, balanced determinant and finite sign checks above, and an auxiliary good weight-two prime is nonexceptional. Here one must use the **existence** assertion, not the explicit common-level test vector under Assumption 6.3. In [§9.1, proof of (γ)](https://www.math.mcgill.ca/darmon/pub/Articles/Research/70.DR3/asterisque.pdf#page=162) existence follows from the local signs and Harris–Kudla; we allow the test vectors at the common bad primes to vary. We impose no squarefreeness on the common conductor.

If the central value were nonzero, the four stabilizations of the weight-one pair would span the singular local quotient for
$$
                  V_\ell(A_f)_f\otimes R_\phi^\vee\otimes W^\vee .
$$
Indeed the proof in §3 of the level $3p$ theorem now applies verbatim after the existence step: Corollary 8.2 and (192)–(193) put the four nonzero dual exponentials on the four independent tensor lines even in case of repeated product eigenvalues. Old multiplicities are contracted on a nonzero component for each choice. Away from $\ell$ there is no local $H^1$ by local duality and finiteness of local $\ell$-primary torsion after splitting the Artin factors. The determinant identity identifies the tensor with its Kummer dual. Global reciprocity and the perfect local finite/singular pairing therefore force the finite class of §1 to have zero localization, a contradiction. This proves (1); self-duality and the positive sign give even order.
