# The actual two-root Tate modules over all rational elliptic torsion fields

Use one good unmodified profile, $L=K\mathbf Q(E[2],\mu_3)$ and the two-root curves of [the joint odd-level theorem](R2119-full-joint-odd-level-images-for-the-actual-two-root-elliptic-curves.md) and [the isogeny triangle theorem](R2119-the-three-conjugate-two-root-curves-are-never-geometrically-isogenous.md). Let $M/\mathbf Q$ be any fixed finite Galois extension, $B=LM$, and write
$$
 A_{i,d}:\quad y^2=u(u-z_i^d)(u-z_{i+1}^d),\qquad
 \mathcal R=\mathbf Q\big(D_{\rm tors}:D/\mathbf Q\text{ an elliptic curve}\big).
$$
The index $i$ runs through the three cyclic pairs and $d$ through any fixed finite set $\mathcal D$ of distinct positive integers. Fix a finite set $\mathcal P$ of primes at least seven.

**Theorem (proved).** For all sufficiently large actual exceptional primes $p$, at every height, the image of $G_{B\mathcal R}$ on these Tate modules is open in
$$
                   \prod_{l\in\mathcal P}\prod_{i,d}
                                     \mathrm{SL}_2(\mathbf Z_l).
$$
Adjoining the torsion towers of *all* rational elliptic curves therefore costs only finite index on this specified finite product. There is no uniform bound on that index asserted here. The base $B$ used in the number-field arguments is finite, though it may vary with the original curve. The Weil pairing gives $\mathbf Q^{\rm ab}\subset\mathcal R$ by Kronecker–Weber, so the determinant is trivial over $B\mathcal R$.

## 1. Input over the finite field of definition

By the joint odd-level theorem the individual images over $B\mathbf Q^{\rm ab}$ are $\mathrm{SL}_2(\mathbf Z_l)$ for every $l$ under consideration. By [the separation across powers](R2119-geometric-separation-across-all-powers-of-the-three-two-root-curves.md) the whole list consists of pairwise geometrically nonisogenous non-CM curves, none geometrically isogenous to an elliptic curve over $\mathbf Q$. These are the only arithmetic inputs concerning the profiles.

## 2. Lie algebra preliminaries over a finite number field

For a finite collection of elliptic curves over $B$, write $H=G_{B\mathbf Q^{\rm ab}}$ and take their joint $l$-adic image on $H$. All uses of Lie algebras below concern closed subgroups of finite products of matrix groups over $\mathbf Q_l$. We use the closed subgroup theorem for $l$-adic Lie groups, or equivalently the local matrix logarithm description. In particular an image under a coordinate projection of a compact group has Lie algebra the projection of its Lie algebra. A full Lie algebra implies openness, a zero Lie algebra implies finiteness, and the Lie algebra of a normal subgroup is an ideal.

Suppose each individual image is $\mathrm{SL}_2(\mathbf Z_l)$. A Lie subalgebra projecting onto all the simple factors $\mathfrak{sl}_2(\mathbf Q_l)$ is a sum of diagonal copies, allowing Lie automorphisms on individual factors. Indeed induct on the factors. The kernel of projection away from the last factor is an ideal of that factor, hence either the whole factor or zero. In the latter case we have the graph of a surjection from the previous sum of simple factors, necessarily an isomorphism on one summand and zero on the others since their images commute.

If two factors are linked by one diagonal copy, their Tate representations are conjugate on an open subgroup of $H$. To see this, every Lie automorphism of split $\mathfrak{sl}_2$ is inner by a matrix in $\mathrm{GL}_2(\mathbf Q_l)$. One can diagonalize the image of $\operatorname{diag}(1,-1)$ using its adjoint eigenvalues $0,2,-2$, then rescale the two opposite root vectors by reciprocal factors. Apply the matrix logarithm sufficiently near the identity to pass from the graph of this automorphism to conjugacy there.

This gives a geometric isogeny. Indeed take inside $H$ the intersection of the kernels of the two representations modulo $l^a$ for $a$ large enough. This subgroup is normal in $G_B$, and the representations there are conjugate with scalar commutant since its projection is open. Conjugating by $G_B$ shows that on $G_B$ the representations, after the same basis change, differ by a scalar character. The character is quadratic or trivial since the determinants are the same cyclotomic character. Faltings' isogeny theorem (G. Faltings, *Endlichkeitssätze für abelsche Varietäten über Zahlkörpern*, 1983, with correction 1984) over the corresponding finite extension of $B$ gives the required isogeny. This argument applies Faltings only over a number field.

Consequently for our whole list the Lie algebra of the joint image over $H$ is the full direct sum for each $l$, by §1. The following steps show that none of these summands can disappear over $B\mathcal R$.

## 3. Which rational elliptic curves can contribute a prescribed residual quotient?

Fix one of our curves and one $l\ge7$. Write $\rho:H\to\mathrm{SL}_2(\mathbf Z_l)$ for its surjective representation, $\bar\rho^{\rm proj}$ for its projective reduction with image $S=\mathrm{PSL}_2(\mathbf F_l)$, and $K_0=\ker\bar\rho^{\rm proj}$. For every rational elliptic curve $D$ write $\psi_{D,t}$ for its $t$-adic representation restricted to $H$, for any prime $t$.

Only finitely many geometric isomorphism classes of rational elliptic curves $D$ satisfy
$$
                 \ker\bar\psi_{D,l}^{\rm proj}=K_0 .                 \tag{1}
$$
Indeed on $H$ their projective images are subgroups of $S$, and (1) forces order $|S|$. There are only finitely many homomorphisms with this kernel. Each extends in at most one way to a homomorphism $G_{\mathbf Q}\to\mathrm{PGL}_2(\mathbf F_l)$ in the given basis, since $H$ is normal there and the centralizer of $S$ is trivial. A centralizer element must preserve each fixed point of a nontrivial unipotent, so every point of the projective line. Pass to a finite number field containing $\mu_l$ and killing the finitely many resulting projective representations. Over this field the residual action is scalar with determinant one, hence can be killed by a quadratic twist. The full modular curve $X(l)$ then has a rational point over this fixed number field for every corresponding invariant, by choosing a basis with prescribed pairing. Its genus is $1+(l^2-1)(l-6)/24>1$ by the level index and cusp count. Faltings' finiteness theorem for curves of genus greater than one in the same paper gives only finitely many such invariants. These curves are non-CM since (1) gives a nonsolvable residual image for $l\ge7$, whereas a CM representation becomes abelian over an extension of degree at most two. Rational models of the same geometric invariant therefore differ by quadratic twist, trivial on $H$.

Every coordinate in (1) has full $l$-adic image on $H$. Projective surjectivity implies residual surjectivity since $\mathrm{SL}_2(\mathbf F_l)$ is perfect and a subgroup missing the order-two center would have index two. A lift $U=I+E_{12}+lX$ of a standard upper unipotent satisfies
$$
                         U^l\equiv I+l E_{12}\pmod{l^2}.
$$
Indeed the first-order error sum, after removing $l$, is a sum of polynomials of degree at most two in the summation index over $\mathbf F_l$, hence zero. The conjugates of $E_{12}$ span the trace-zero matrices. More generally the adjoint representation on $V=\mathfrak{sl}_2(\mathbf F_l)$ is irreducible with kernel the center of $\mathrm{SL}_2(\mathbf F_l)$. A stable subspace is closed under brackets with the two elementary root vectors by interpolating their degree-two conjugation polynomials, hence is an ideal of the simple Lie algebra. This proves surjectivity modulo $l^2$, and successive $l$th powers lift all later layers as in the joint odd-level theorem.

## 4. Excluding a hidden infinite tower

Write $H_{\rm all}=G_{B\mathcal R}$, the intersection in $H$ of the kernels of all rational elliptic torsion coordinates, and let $H_0$ be the intersection of just the kernels of $\psi_{D,l}$ for the curves in (1). By §3 this last intersection uses only a finite list. Suppose $\rho(H_{\rm all})$ is not open. As a closed normal subgroup of $\mathrm{SL}_2(\mathbf Z_l)$ it then has zero Lie algebra by simplicity, hence is finite and central. Indeed the centralizer of each member is open by normality and finiteness, and the centralizer of an open subgroup consists of scalars. Thus the projective $l$-adic representation factors through the rational torsion image $H/H_{\rm all}$.

First $\bar\rho^{\rm proj}$ must factor through the projective residual representation of one rational curve at $l$. The map to $S$ factors through finitely many finite prime-power coordinates by continuity. A surjection from a subdirect product onto a nonabelian simple group factors through one coordinate. For two coordinates the kernels of the projections commute, so their normal images cannot both be nontrivial. Induction proves the assertion. In a coordinate at $t$ the solvable congruence kernel and the center have trivial image, leaving a subgroup of $\mathrm{PSL}_2(\mathbf F_t)$. If $t$ divides its order then it either fixes a point or contains two groups of order $t$ with distinct fixed points. In the first case it is solvable, and in the second case it is the full projective special linear group by the two opposite elementary subgroups since $t$ is prime. Its simple quotient $S$ then requires $t=l$ by the group orders and simplicity for primes at least five.

For clarity, a subgroup of order $h$ prime to $t$ in $\mathrm{PGL}_2(\overline{\mathbf F}_t)$ cannot map onto $S$ either. Every nonidentity element fixes exactly two points and each nontrivial point stabilizer is cyclic (conjugate to a subgroup of the affine group with trivial translation kernel). Counting the fixed points by the orbits with nontrivial stabilizer orders $m_j$ gives
$$
                    \sum_j(1-1/m_j)=2-2/h .
$$
For $h>1$ either two orbits have stabilizer $h$, or there are three, with orders $(2,2,m)$ giving a cyclic subgroup of index two, or $(2,3,m)$ for $3\le m\le5$, giving $h\le60$. All these cases exclude a quotient $S$ of order at least $168$. This proves the factorization, and equality of orders at $l$ forces (1). In particular $H_0\subset K_0$.

We claim that the entire projective $l$-adic representation is trivial on $H_0$. Otherwise take the least positive depth $a$ of a nontrivial projective element there, meaning the smallest $a\ge1$ such that some element is scalar modulo $l^a$ but not modulo $l^{a+1}$. Removing the unique central sign making each element the identity modulo $l$ gives from the depth-$a$ layer a nonzero $H$-equivariant map
$$
                        H_0\longrightarrow V
$$
for the conjugation action of $H$ on the left and the adjoint action through $\rho$ on the right. This map is additive on products and surjective by the irreducibility in §3. It vanishes on $H_{\rm all}$.

Thus this map factors through the restriction to $H_0$ of finitely many rational prime-power coordinates. This follows from compactness, since the kernel of their full product on $H_0$ is $H_{\rm all}$ and the target is finite. Intersect $H_0$ successively with the kernels of the chosen finite coordinates. All intermediate groups are normal in $H$, so their images in $V$ are either $V$ or zero. At the first drop the quotient gives an $H$-equivariant surjection onto $V$ from a subgroup of one finite coordinate. If its prime $t\ne l$, this is impossible. The $l$-Sylow subgroups of $\mathrm{SL}_2(\mathbf Z/t^b)$ are cyclic for these distinct primes with $l$ odd, since the congruence kernel is a $t$-group and the $l$-part of $t(t-1)(t+1)$ is contained in the split or nonsplit torus. They cannot have an elementary abelian quotient of order $l^3$.

In a coordinate at $l$, the kernel of its projective reduction acts on this subgroup by conjugation through an $l$-group, since matrices scalar modulo $l$ are central signs times the congruence kernel. Its action on $V$ is therefore trivial. It is a normal $l$-subgroup of the acting group and has a nonzero fixed vector in characteristic $l$, whose fixed space must be all of $V$ by irreducibility. Faithfulness of the projective adjoint action now puts the coordinate's projective residual kernel inside $K_0$. Equality follows by comparing indices with $|S|$, and this coordinate is one of those in (1). But it vanishes on $H_0$ at every level by definition. This contradiction proves the claim.

The projective $l$-adic representation would now factor through the finite product of the rational $l$-adic towers in (1). On Lie algebras, the joint image of these rational curves and our curve projects onto each simple factor. Its projection away from our factor has finite kernel since the projective representation factors through that projection. Thus the last factor is linked diagonally to one rational factor by §2. This contradicts the geometric nonisogeny of §1. We conclude that $\rho(H_{\rm all})$ is open.

## 5. The product

For a fixed $l$ the joint image on $H$ has the full direct-sum Lie algebra by §2. The Lie algebra of the image on $H_{\rm all}$ is an ideal projecting onto each summand by §4. Hence it is the full Lie algebra, giving openness at $l$ jointly. For finitely many different primes, intersect the final image with the product of the depth-one congruence kernels. This costs finite index, so its projection to each prime is still open there. A closed subgroup of this product of pro-$l$ groups is the product of its projections, by isolating each component of any element via Chinese remaindering the exponents of its powers. This proves the theorem.
