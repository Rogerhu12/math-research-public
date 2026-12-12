# Fixed-prime openness over every rational surface torsion field

Let $L=K\mathbf Q(E[2],\mu_3)$, let $M/\mathbf Q$ be a fixed finite Galois extension, set $B=LM$ and use one good unmodified profile. Write
$$
 \mathcal R_2=\mathbf Q\big(D_{\rm tors}:D/\mathbf Q
                    \text{ abelian},\ \dim D\le 2\big),\qquad
 H=G_{B\mathbf Q^{\rm ab}},\quad H_*=G_{B\mathcal R_2}.
$$
The inclusion $H_*\subset H$ follows from the Weil pairing and Kronecker–Weber. Choose a finite nonempty set $\mathcal D$ of positive exponents. Use the three cyclic pairs for every $d\in\mathcal D$, with
$$
 A_{i,d}:\quad y^2=u(u-z_i^d)(u-z_{i+1}^d).
$$

**Theorem (proved).** For each fixed finite set $\mathcal P$ of primes at least five, for every sufficiently large actual exceptional $p$ and at every height, the image of $H_*$ on these Tate modules is open in
$$
           \prod_{l\in\mathcal P}\prod_{i,d}\mathrm{SL}_2(\mathbf Z_l).
$$
This includes primes at which the three projective residual representations for a fixed $d$ coincide up to conjugacy.

More precisely, write $K_l(k)$ for the kernel of reduction modulo $l^k$ in $\mathrm{SL}_2(\mathbf Z_l)$. At **any** $l\ge5$ suppose the individual images of $H$ are full and the joint image contains $\prod_{i,d}K_l(k)$ for $k\ge1$. Then the joint image of $H_*$ contains
$$
                          \prod_{i,d}K_l(4(k+1)).                  \tag{1}
$$
This is a bound relative to the input depth $k$, which can depend on the profile. The same proof applies to a single exponent with its own input depth.

By [the joint odd-level theorem](R2119-full-joint-odd-level-images-for-the-actual-two-root-elliptic-curves.md) the individual hypothesis holds for the prescribed fixed primes. By [geometric separation](R2119-geometric-separation-across-all-powers-of-the-three-two-root-curves.md) and the Lie algebra argument in §2 of [the rational elliptic torsion openness theorem](R2119-openness-of-the-actual-two-root-images-over-all-rational-elliptic-torsion.md), the joint image on $H$ is open at each such prime. That argument uses G. Faltings, *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern* (1983), the Tate-module isogeny theorem over a finite extension of $B$ and applies also at $l=5$. Thus it suffices to prove (1). The proof uses a group word which vanishes in every rational surface coordinate, including when the polarization is nonprincipal. Generated subgroups below are taken with closure.

## 1. A group of order nine on one target triple

Fix $l$ and one exponent $d$. By [the exact cubic model](R2119-an-exact-cubic-model-and-a-simple-rational-threefold-for-two-root-torsion.md), the three modules come from the three conjugates of one elliptic curve over a cubic field. Consequently $G_{\mathbf Q}$ acts on the direct sum through block permutations and integral invertible maps of the two-dimensional blocks. The permutation image contains a three-cycle. The restriction to $H$ is the actual triple. All other exponents have the same permutation of labels.

We claim that, after choosing bases, the projective residual image of $G_{\mathbf Q}$ on this triple contains
$$
             A=\langle\tau,h\rangle\simeq C_3^2
$$
where $\tau$ is the pure cyclic permutation and $h$ is the same element of order three on each block. Here projectivization kills scalars separately in the blocks. Write $S=\mathrm{PSL}_2(\mathbf F_l)$. The projective image of $H$ is subdirect in $S^3$. It is either the whole product or a diagonal copy after conjugating the individual bases. Indeed, by simplicity and Goursat a proper subdirect product identifies some two factors by an automorphism. Cyclic permutation then identifies all three, and every automorphism of $S$ is projective conjugation, as recalled in §1 of [the dimension theorem](R2119-a-sharp-rational-dimension-threshold-for-the-three-tate-towers.md).

Take a lift of the three-cycle of $3$-power order in the finite projective residual image, using a Sylow subgroup. In the diagonal case its three component matrices in $\mathrm{PGL}_2(\mathbf F_l)$ are equal because it normalizes the diagonal and the centralizer of $S$ is trivial. Their common value lies in $S$, as its cube has odd order and the quotient by $S$ has order two. Multiplication by a diagonal element removes it. In the full case one can transport bases around the cycle to make two component matrices trivial. The remaining one has $3$-power order by taking the cube of the lift, so belongs to $S$ and can likewise be removed. Finally $S$ contains elements of order three since $3\mid l^2-1$. This proves the claim.

Take a pro-$3$ Sylow subgroup $U$ of the inverse image of $A$ in $G_{\mathbf Q}$. It maps onto $A$. We use the ordinary profinite Sylow properties, obtained by finite Sylow theory and compactness over the finite quotients. All actions on the target congruence layers for this triple factor through $A$. For instance the layer in any positive depth is
$$
                  V=\mathfrak{sl}_2(\mathbf F_l)^3
$$
with $\tau$ permuting the summands and $h$ acting by the same adjoint action in each.

We need one further symmetry. The diagonal $S$ contains an element conjugating $h$ to its inverse. Indeed an order-three projective element lifts to an order-three matrix in $\mathrm{SL}_2(\mathbf F_l)$, with distinct reciprocal eigenvalues. In the split case use the determinant-one signed exchange of the eigenvectors. In the nonsplit case view the space as $\mathbf F_{l^2}$. Frobenius inverts the order-three multiplier and has determinant $-1$, so compose it with multiplication by an element of norm $-1$. The resulting diagonal projective element fixes $\tau$ by conjugation. Any lift of it to $G_{\mathbf Q}$ normalizes the inverse image of $A$. Its conjugate of $U$ can therefore be carried back to $U$ by an element of this inverse image. Since $A$ is abelian, the corrected lift $\alpha$ still acts on $A$ by
$$
                   \tau\longmapsto\tau,\qquad h\longmapsto h^{-1},
                   \qquad \alpha U\alpha^{-1}=U.                     \tag{2}
$$

## 2. Simultaneous lifting in the presence of infinitely many surfaces

Let $G$ be the image of $H$ in the product of the **entire** target and all rational $l$-adic Tate modules of abelian varieties of dimension at most two. It is normalized by $U$, since $H$ is normal in $G_{\mathbf Q}$. Let $P$ be the kernel in $G$ of simultaneous reduction modulo $l$ in all coordinates. This is a pro-$l$ group, being a closed subgroup of a product of pro-$l$ groups.

Write $a=k+1$. The target image of $P$ contains $\prod_{i,d}K_l(a)$. Indeed the exponent $m$ of $\mathrm{GL}_4(\mathbf F_l)$ kills the reductions in every coordinate, and $v_l(m)=1$ by the unipotent Jordan blocks of size at most four, since $l\ge5$. Every element of $K_l(k+1)$ is an $m$-th power in $K_l(k)$, by the matrix logarithm and exponential on these positive-depth groups. One may also lift successively through their layers using $(1+l^bX)^l\equiv1+l^{b+1}X\pmod{l^{b+2}}$ for $b\ge1$.

Let $P_a\subset P$ be the inverse image of $\prod_{i,d}K_l(a)$ in the target. The map from $P_a$ to the full depth-$a$ layer is surjective and $U$-equivariant. For any closed subgroup $U'\subset U$ it is still surjective on fixed points. Indeed write $N$ for its kernel. For an arbitrary lift $y$ of a fixed vector, the groups $U'$ and $yU'y^{-1}$ in $P_a\rtimes U'$ are both Sylow pro-$3$ subgroups of $N\rtimes U'$, since $N$ is pro-$l$. They are conjugate by an element of $N$ (remove the $U'$ component of a conjugator). Thus multiplying $y$ on the left by an element of $N$ gives a lift centralizing $U'$.

Let $\mathscr L$ be the four one-dimensional subspaces of the character group $\widehat A=\operatorname{Hom}(A,\mu_3)$, written additively over $\mathbf F_3$. For a line $J$ let $U_J\subset U$ be the inverse image of the kernel of either nonzero character in $J$. Fix $u_J\in U\setminus U_J$. We shall use elements
$$
          x_J=[u_J,y_J]=u_Jy_Ju_J^{-1}y_J^{-1},
          \qquad y_J\in P_a^{U_J}.                                  \tag{3}
$$
Each occurrence may use a different $y_J$. Restrict the depth-$a$ vector of $y_J$ to the chosen triple by requiring zero in all other exponents. Within that triple we may prescribe any vector of $V^{U_J}$ by the lifting just proved. The resulting depth-$a$ vectors of $x_J$ are precisely
$$
                   V_J=(u_J-1)V^{U_J}.
$$
Over a field containing the cube roots, $V_J$ is the sum of the two character spaces for the nonzero characters of $J$. This follows by diagonalizing $A$ in characteristic $l\ne3$. We use cube roots in characteristic zero for rational coordinates below and in characteristic $l$ for the target, identifying the two character groups by any identification of the groups of cube roots.

## 3. A commuting pair in every rational surface coordinate

On $\mathscr L$ the symmetry (2) fixes two lines separately and exchanges the other two. Partition the four lines into the pair of fixed lines and the exchanged pair. In each rational $l$-adic coordinate at least one of these two pairs has the following property. **All** elements of type (3) for one line of the pair commute in that coordinate with **all** those for the other. Which pair works can depend on the coordinate.

Choose any rational polarization. Over $\mathbf Q_l$ the alternating form is nondegenerate and the action is by similitudes. No assumption is needed on the rank of its reduction. The image of $U$ is a finite $3$-group since the first congruence kernel is pro-$l$. Remove the scalar square root of its multiplier, which is a character because the multiplier image has odd order. This makes the action symplectic and changes no conjugations. It is abelian. To see this, work over $\overline{\mathbf Q}_l$. A nonlinear irreducible of a finite $3$-group has dimension at least three (irreducible degrees divide the group order). No nontrivial irreducible of a group of odd order is self-dual. Indeed the average of its character on the squares is zero since squaring permutes the group. This average is the difference of the invariant dimensions in its symmetric and exterior squares, while for a self-dual irreducible their sum is one by Schur's lemma. Thus a nonlinear constituent and its dual would require dimension at least six.

The standard space therefore has weights $b,-b,c,-c$ for characters of $U$, with repetitions allowed (only $b,-b$ in dimension two). The pairing ensures this list, including even multiplicity of the trivial character. The only possible nonzero differences of weights up to sign are
$$
                         2b,\quad 2c,\quad b+c,\quad b-c.             \tag{4}
$$
A matrix centralizing $U_J$ can have entries only between weights whose difference is trivial on $U_J$. Every such difference is zero or one of the two inflated nonzero characters in $J$, since $U/U_J$ is cyclic of order three. If a line is missing from (4) the corresponding $y_J$ already commutes with all of $U$ in this coordinate, and $x_J$ is the identity there. This also disposes of dimension two.

Otherwise all four entries in (4) give the four distinct lines. In particular all four weights are distinct. For the line of $2b$, the only permitted off-diagonal entries of $y_J$ are between $b$ and $-b$. Thus $x_J$ acts on this two-dimensional block and is the identity on the block of $c,-c$. The reverse holds for the line of $2c$. These two types commute. Their unordered pair of lines is stable under $\alpha$. Indeed the normalized weight multiset is preserved by conjugation via $\alpha$, since the multiplier is invariant under conjugation and the odd-order square root is unique. This permutation of the weights respects opposite pairs, so the lines of $2b$ and $2c$ are permuted among themselves. As (2) acts on the four lines as a transposition, this stable pair must be either the two fixed lines or the two exchanged lines. This proves the assertion. Only the indicated matrix entries and commutators are used in the infinite product.

## 4. A nonzero word on the target

Over $\overline{\mathbf F}_l$ choose root vectors $E,F$ and $T=[E,F]$ of $\mathfrak{sl}_2$ in a basis diagonalizing the order-three projective element, so that $h$ acts by $\omega,\omega^{-1},1$ respectively, for a primitive cube root $\omega$. Index the three summands by $r\in\mathbf Z/3$, with $\tau$ shifting $r$ to $r+1$. Write $Z_j=(\omega^{-rj} Z)_r$ for $Z=E,F,T$. Then $[Z_j,W_e]=[Z,W]_{j+e}$. The four spaces of §2 after extension of scalars are
$$
        V_*=\langle T_1,T_{-1}\rangle,\qquad
        V_j=\langle E_j,F_{-j}\rangle\quad(j=0,1,2).
$$
The asterisk denotes a line here and is unrelated to the subgroup $H_*$.

Here (2) fixes $*,0$ and exchanges $1,2$. Thus the word
$$
                         [[x_*,x_0],[x_1,x_2]]                        \tag{5}
$$
with independent choices in (3) is trivial in every rational $l$-adic coordinate by §3. In the target it lies at depth $4a$. Its layer at that depth is the same bracket expression in the four depth-$a$ vectors. This follows from
$$
 [1+l^bX,1+l^cY]\equiv1+l^{b+c}(XY-YX)\pmod{l^{b+c+1}}
                         \quad (b,c\ge1).
$$

The span of these layer values contains all three vectors $E_j$ after extending scalars. Indeed the first inner bracket may use $T_{\pm1},E_0$ to give $2E_{\pm1}$. The second may use $E_1,F_{-2}$ or $F_{-1},E_2$ to give $T_{-1}$ or $-T_1$ respectively. Thus the outer bracket gives nonzero multiples of $E_{\pm1\pm1}$ with independent choices of the signs, which exhaust the three subscripts. The calculation over the algebraic closure is valid for the span of actual layer values over $\mathbf F_l$ because the expression is multilinear in four separate variables. Expanding each variable in a basis over the ground field proves this scalar-extension assertion even for $l\equiv-1\pmod3$.

## 5. Killing the other primes with the same word

We can realize each of these word values in $H_*$. Let $\widetilde P_a$ be the inverse image of $P_a$ in $H$, and choose a pro-$l$ Sylow subgroup of $\widetilde P_a$. It maps onto $P_a$ since the latter is pro-$l$. Lift the four elements $x_J$ independently to this one Sylow subgroup. No fixed-point condition is needed on the new lifts. At the prime $l$ their coordinates in $G$ are unchanged.

At any $t\ne l$ the image of this same Sylow subgroup in every rational abelian Tate module of rank at most four is abelian. Indeed a pro-$l$ subgroup injects upon reduction modulo $t$. In $\mathrm{GL}_4(\mathbf F_t)$ write $e=\operatorname{ord}_l(t)$. If $e>4$ there is no $l$-part. Otherwise the order formula gives valuation
$$
          \sum_{j=1}^4 v_l(t^j-1)=\lfloor4/e\rfloor v_l(t^e-1),
$$
as $l>4$. The product of $\lfloor4/e\rfloor$ copies of $\mathbf F_{t^e}^\times$ acting on separate $e$-dimensional blocks realizes the full $l$-part. Sylow subgroups are therefore abelian. This includes the smaller dimensions by adding trivial blocks. Both inner commutators of the lifted word are consequently trivial on these coordinates. Together with §3 this proves membership in $H_*$.

The image of $H_*$ at depth $4a$ is an $H$-stable subspace of the joint layer since $B\mathcal R_2$ is Galois over $\mathbf Q$. For the chosen exponent this subspace, after scalar extension, contains $E$ independently in each of the three summands by Fourier inversion on the $E_j$ of §4. All other exponents have zero entries in the constructed vectors. The individual residual images are full, and their adjoint modules are absolutely irreducible. Indeed stability under conjugation by the two elementary unipotent groups gives stability under the corresponding Lie brackets by interpolation of degree-two polynomials. This forces a nonzero stable subspace to be the entire simple Lie algebra. We obtain the full layer on this triple. Repeating with each exponent proves surjectivity on the joint layer over $\mathbf F_l$.

Taking successive $l$-th powers gives all later layers, and compactness gives (1). Finally, for a finite set of primes intersect the joint image with the product of the first congruence kernels. This costs finite index and leaves every projection open. A closed subgroup of a product of pro-$l$ groups for distinct primes is the product of its projections, by isolating each prime component of an element with powers and the Chinese remainder theorem. This proves the stated simultaneous openness.
