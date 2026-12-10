# The quartic Artin contraction and the fixed Chow–Heegner points of the thirteen-test triple

Consider the two curves $E_B:y^2=x^3+B$ with $B=37,81289=37\cdot13^3$. Let $K=\mathbf Q(\sqrt{-3})$ and let $\mathcal N$ denote the ideal norm. We use the characters of [the balanced triple on these two curves](2026-12-10-a-balanced-triple-with-both-original-thirteen-test-curves-and-two-nonzero-weight-four-central-values.md). Thus $b=\varphi_{37}$ or $\varphi_{37}r$, $r=\chi_{13}\circ\mathcal N$, and $\kappa$ is the quartic ring class character of conductor $13$ with $\kappa^c=\kappa^{-1}$ and $\kappa^2=r$. The three weight-two forms are attached to $b\kappa$, $\mu$ and $\eta\kappa^{-1}$. We use $H^1$ conventions in which the norm character is the Tate factor of weight two. All the finite characters and all correspondences in the first two sections are fixed independently of the study prime.

## The Artin part of the two auxiliary forms

Let $\mathrm{AI}$ denote induction from $K$ to $\mathbf Q$. Using $\mu\eta=U$ and $\mu\eta^c=\mathcal N$, the tensor of the last two forms has the decomposition
$$
 \mathrm{AI}(\mu)\otimes\mathrm{AI}(\eta\kappa^{-1})
   =\mathrm{AI}(U\kappa^{-1})\ \oplus\
                      \mathcal N\,\mathrm{AI}(\kappa).
 \tag{1}
$$
Indeed, on $G_K$ the two mixed Hodge types have characters $\mathcal N\kappa$ and $\mathcal N\kappa^{-1}$. Conjugation exchanges them. The other pair has Hodge types $(2,0)$ and $(0,2)$. After untwisting by $\mathcal N$, the second summand is the representation on the two algebraic contraction directions. Its fixed splitting field is the ring class field $H$ of conductor $13$. The ring class number equals $(13-1)/3=4$, and $\kappa$ has order four, so $\operatorname{Gal}(H/K)=C_4$ and complex conjugation acts by inversion. Tensoring the Artin summand in (1) with the first form gives
$$
 \mathrm{AI}(b\kappa)\otimes\mathrm{AI}(\kappa)
      =\mathrm{AI}(b\kappa^2)\oplus\mathrm{AI}(b)
      =\mathrm{AI}(br)\oplus\mathrm{AI}(b).
 \tag{2}
$$
Both prescribed elliptic targets occur with multiplicity one. The finite Artin representation on the two contraction directions is common to them.

Here is an algebraic realization of these directions. After passing to one fixed finite Galois extension, the modular abelian varieties of the three CM forms are isogenous to powers of an elliptic curve with CM by $K$. For this assertion take a field containing $K$ on which the finite ratios of the relevant Hecke characters to the character of a CM elliptic curve are trivial, including the finitely many coefficient conjugates. The restrictions of the Tate modules are sums of the two conjugate CM lines. The isogeny theorem for abelian varieties gives the claimed isogenies after clearing denominators. Further enlarging this field permits algebraic modular maps, isogenies and base points to be chosen together. The field needed for the individual maps can be larger than the splitting field $H$ of (1).

For two isogenous geometric elliptic factors the Poincaré pairing on their first cohomology kills equal CM types and pairs opposite types perfectly. The two CM projectors are algebraic correspondences with coefficients in $K$, formed from the identity and a nonrational CM endomorphism. Applying them before the pairing separates the two mixed lines. Their arithmetic actions are exactly those computed on $G_K$ in (1). The resulting maps after tensoring with the first form give the two elliptic factors of (2). More explicitly, over the splitting field the individual contractions and the maps from the retained elliptic factor to $E_B$ span the required Hom spaces. Taking the finite Galois average onto the equivariant Hom space descends the two rational directions with algebraic coefficients. This is valid since all the maps are algebraic, the span maps onto its cohomological image, and taking invariants of a finite group in characteristic zero is exact. It allows fixed denominators and requires no varying-prime choice of eigenvectors. We use these explicit correspondences on cycles and do not require a conservativity assertion for a category of motives.

## The point attached to a diagonal

The actual point produced by each geometric Poincaré contraction admits the following divisor formula. Let $C$ be a smooth projective model of the fixed modular curve with a chosen geometric base point $e$. Let $f,g:C\to E_0$ and $h:C\to E_B$ be based maps obtained from the three modular factors and geometric isogenies. Thus $f(e)=g(e)=h(e)=0$. Allow fixed algebraic linear combinations of such maps at the correspondence level. Write $L=\mathcal O_{E_0}([0])$ and set
$$
 D_{f,g}=(f+g)^*L\otimes(f^*L)^{-1}\otimes(g^*L)^{-1}
                   \quad\text{in }\operatorname{Pic}(C).
$$
The fiber constant in the rigidification of the Poincaré bundle does not affect this divisor class. Let $\Delta_e$ be the seven-term modified diagonal of $C^3$. Pair the $f,g$ factors using $m^*L\otimes\operatorname{pr}_1^*L^{-1}\otimes\operatorname{pr}_2^*L^{-1}$, where $m$ is addition, and push the remaining factor by $h$. The resulting degree-zero divisor class on $E_B$ is
$$
              h_*D_{f,g}-(\deg D_{f,g})[0].
 \tag{3}
$$
On the full diagonal the pulled-back bundle is $D_{f,g}$. On the partial diagonal with the third entry equal to $e$ this gives $(\deg D_{f,g})[0]$ with negative sign. On all five remaining components one of the inputs to the Poincaré bundle is zero, and the rigidification gives the trivial line bundle. This proves (3), including its degree correction. It applies to correspondences by linearity and to rational isogenies after clearing a fixed denominator.

Apply the isogenies, CM projectors and finite trace of (1)–(2) to (3). For each target this gives an element
$$
                   Y_B\in E_B(\mathbf Q)\otimes_{\mathbf Z}\overline{\mathbf Q}.
 \tag{4}
$$
The coefficient field here is a constant coefficient field for cycle correspondences. The invariant part of $E_B(F)\otimes\overline{\mathbf Q}$ for a finite Galois field of definition $F$ is $E_B(\mathbf Q)\otimes\overline{\mathbf Q}$ by the trace projector. For any other fixed homologically trivial codimension-two cycle on the same factors the algebraic contraction still gives a divisor of degree zero on $E_B$. Formula (3) specifies that divisor for the modified diagonal.

At a good study prime, choose an embedding of the finite coefficient field into $\overline{\mathbf Q}_p$. Compatibility of étale Abel–Jacobi with algebraic correspondences identifies the elliptic image of the Abel–Jacobi class with the Kummer class of (4). In codimension one this description follows directly by taking the boundary of the compatible multiplication-by-$p^n$ sequences on the Picard variety. The finite traces commute with those sequences. Thus a fixed projected diagonal supplies a fixed Mordell–Weil linear combination and its local elliptic logarithm.

## Independence on the two rational targets

For every good $p$, the elliptic logarithm is injective on $E_B(\mathbf Q)\otimes\overline{\mathbf Q}$, using the same embedding of algebraic coefficients. There is also a joint assertion. Transport the second curve to the first using the usual quadratic-twist isomorphism
$$
   \iota:E_{81289}\longrightarrow E_{37},\qquad
   (x,y)\longmapsto\bigl(x/13,\ y/(13\sqrt{13})\bigr).
$$
For $\omega_B=dx/(2y)$ one has $\iota^*\omega_{37}=\sqrt{13}\,\omega_{81289}$. For any independent rational points $P_i$ modulo torsion on $E_{37}$ and $Q_j$ modulo torsion on $E_{81289}$, all the numbers
$$
        \log_{\omega_{37},p} P_i,\quad
        \sqrt{13}\,\log_{\omega_{81289},p} Q_j
 \tag{5}
$$
are jointly linearly independent over the embedded $\overline{\mathbf Q}$.

Indeed, the points $P_i,\iota Q_j$ on $E_{37}$ are jointly independent over $K$ modulo torsion. The involution of $K(\sqrt{13})/K$ preserves the CM action, fixes the $P_i$ and negates the $\iota Q_j$, so it separates the two parts of any putative relation. On each individual curve the independence of rational points over $\mathbf Q$ implies independence over $K$. Subtraction of a relation and its complex conjugate first kills the imaginary coefficients and rational independence then kills the real coefficients. The twist isomorphism commutes with the geometric $K$-action.

Let $d$ be the total number of points. The resulting point of $E_{37}^d$ generates a Zariski-dense cyclic subgroup. A proper connected abelian subvariety containing a multiple of this point would give a nonzero homomorphism $E_{37}^d\to E_{37}$ annihilating that multiple, by complete reducibility. Such a homomorphism is a row over $K$, contradicting independence. If an algebraic linear relation among (5) held, the logarithm of this point would belong to a proper algebraic Lie hyperplane. It is a nonzero logarithm since each component comes from a nontorsion point. The $p$-adic analytic subgroup theorem then puts a positive multiple of the point in an abelian subvariety with Lie algebra in this hyperplane, a contradiction. In dimension one the assertion also follows directly from the finite torsion kernel of the logarithm on a fixed local field. See [Fuchs–Pham, Theorem 2.2](https://arxiv.org/pdf/1502.00768) and [Burungale–Skinner–Wan, §3, Theorem 3.1, for the abelian variety formulation](https://doi.org/10.1007/s40316-026-00278-x).

In particular a fixed rationally descended projection in (4) can have a strict Kummer class, meaning that its rational local restriction at $p$ vanishes, only when (4) itself is zero. Even an algebraic linear cancellation between the two local target logarithms in (5) requires the two fixed rational-point projections to vanish separately. This conclusion applies for good split and inert $p$ and allows different embeddings of the fixed coefficient field.

For comparison, if $P,Q$ are independent rational points on one target, the class
$$
       (\log_p Q)P-(\log_p P)Q
$$
in its Mordell–Weil group tensored with $\mathbf Q_p$ is nonzero and strict. Its two coefficients have transcendental ratio by (5). Identifying a derived arithmetic class with a nonzero multiple of this class requires an actual reciprocity identity. The criterion for generalized Kato classes at ordinary primes requires the auxiliary nonvanishings in (1.5) and the hypotheses of Theorem A, with nonvanishing of the specialized class as input for the upper bound. The converse starts from the two-dimensional usual Selmer group. See [Castella, Theorem B and §1.3](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf). In the fixed balanced triple here both elliptic factors corresponding to (2) have vanishing complex central values. The full triple has central order at least five, whereas the arithmetic Gross–Kudla–Schoen height formula concerns its first derivative. See [Yuan–Zhang–Zhang, §1.3](https://web.math.princeton.edu/~shouwu/publications/triple2023.pdf).

The remaining global assertion for the thirteen-translation test is nonvanishing of an original signed endpoint at infinitely many study primes, which would suffice for usual primary finiteness by [the two-curve signed Selmer comparison](2026-12-10-the-signed-selmer-orders-of-the-two-curves-in-the-full-thirteen-translation-test.md). Formulas (1)–(5) compute the finite Artin contraction and the fixed-point contribution against which a proposed varying-prime reciprocity law can be checked.
