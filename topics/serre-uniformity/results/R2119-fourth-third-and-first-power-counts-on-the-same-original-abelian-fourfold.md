# Fourth, third and first power counts on the same original abelian fourfold

**Proved.** Let $D/\mathbf Q$ be the single unpolarized fourfold of [the exact rational principal spectrum](R2119-the-exact-rational-principal-spectrum-on-a-fourfold-with-no-geometric-jacobians.md) from an actual sufficiently large exceptional prime $p$ of a non-CM $E/\mathbf Q$. Write $K$ for the actual imaginary quadratic Cartan field. Counting geometric polarized isomorphism classes of principal polarizations on $D_{\overline{\mathbf Q}}$, one has:

| Condition | Number |
|---|---|
| All classes, each with a representative over the same $K$ | $\asymp p^4$ |
| The coarse moduli point is rational over $\mathbf Q$ | $\asymp p^3$ |
| The polarized object has a model over $\mathbf R$, allowing arbitrary forms of the underlying variety | $\asymp p$ |

The same orders hold on restricting to geometrically indecomposable polarizations. Moreover $\gg p^3$ of the rational coarse points have no real model, are geometrically indecomposable and are **not** geometric Jacobians of smooth curves. All implicit constants are absolute. The last row is an upper bound even if one can change the rational model separately for every polarizing class.

## 1. A symmetric matrix model for every polarization

Use $\eta^2=d$ and $c=d^{-1}$ as in the cited theorem. Over $K$ identify the source with $E^4$ by trivializing the twists. For the starting graph $H_X$ put
$$
              J_*=\begin{pmatrix}0& X^t\\ X&0\end{pmatrix},
                 \qquad J_*^t=J_*,\quad J_*^2=cI .
$$
Let $\lambda$ be one square root of $d$ in $\mathbf F_{p^2}$. On the $\lambda$-line of $\eta$ in $E[p]$ the multiplicity plane of $H_X$ is $\{(v,\lambda Xv)\}$, the $\lambda^{-1}$-eigenspace of $J_*$. The opposite line has the other plane. More generally define $H_J$ by this prescription for any
$$
                           J^t=J,\qquad J^2=cI                   \tag{1}
$$
in dimension four over $\mathbf F_p$. The two eigenspaces are conjugate and perpendicular for the standard dot product. Hence $H_J$ is defined over the finite base field as a subspace, is $G_K$-stable and is maximal isotropic: the two elliptic lines pair only with each other, and the two corresponding multiplicity planes pair to zero. The polarized quotient has pullback $pI$. The marking $H_J$ determines $J$ since both eigenspaces have prescribed eigenvalues. Galois conjugation outside $K$ on the $E^4$ presentation sends $H_J$ to $H_{-J}$.

Each $J$ is conjugate to $J_*$ under $\mathrm{GL}_4(\mathbf F_p)$ since $T^2-c$ is irreducible. The centralizer of $J_*$ is $\mathrm{GL}_2(\mathbf F_{p^2})$ with surjective determinant over $\mathbf F_p$ by the norm. Thus a conjugating matrix can be chosen of determinant one and lifted to $\mathrm{SL}_4(\mathbf Z)$. It transports $H_X$ to $H_J$, proving the common unpolarized $K$-model.

Conversely every geometric principal polarization on the original quotient pulls back to $pM$ with $M$ a positive unimodular symmetric integral matrix: the proof by killing the graph in §2 of the cited theorem needs no rationality for divisibility by $p$. Every such quaternary matrix is integrally equivalent to $I$. Indeed the Euclidean lattice has covolume one and the radius-$\sqrt2$ ball has volume $2\pi^2>16$. Minkowski applied to a slightly smaller ball gives an integral norm-one vector. Split it off and repeat, since the analogous volumes exceed $2^n$ also for $n=2,3$. The change of coordinates sends the two planes to an ordered pair of complementary conjugate planes, necessarily perpendicular by isotropy. They yield a symmetric $J$ as in (1). Equivalence of polarizations is exactly signed permutation conjugacy: the integral homomorphism calculation in §1 of the cited theorem is preserved by the integral coordinate changes, so a polarized isomorphism lifts to an integral orthogonal matrix. The signed permutation group has order $384$.

## 2. All classes and coarse rationality

Over an algebraic closure of $\mathbf F_p$, the variety (1) with eigenspaces of dimension two is the open set of nondegenerate planes in the Grassmannian $\operatorname{Gr}(2,4)$. A plane determines its orthogonal complement and hence the operator, with either fixed choice of the first eigenvalue. This is geometrically irreducible of dimension four and bounded degree: equivalently use (1) and $\operatorname{tr}J=0$ in the fixed affine space of symmetric matrices, since $p>37$. Every rational solution of (1) has these dimensions. The elementary bounded-degree point bound gives $O(p^4)$ solutions. Here and below one may use the affine degree bound $\#V(\mathbf F_p)\le\deg(V)p^{\dim V}$, by induction slicing an irreducible component along a nonconstant coordinate and summing degrees of the slices by Bézout.

For the lower bound take the orbit of $J_*$ under the finite orthogonal group of the dot product, of order $\asymp p^6$. Its stabilizer consists of linear maps over $\mathbf F_{p^2}=\mathbf F_p[J_*]$ preserving a nonsingular symmetric binary form over that field. In fact the dot product is balanced for this field action by symmetry. Its values on $(ax,y)$, as $a$ varies in the field, recover a field-valued form by the nondegenerate trace pairing. Orthogonal centralizers preserve that form and conversely. The stabilizer has size at most $2(p^2+1)$ by the binary orthogonal group orders. This gives $\gg p^4$ classes even after division by $384$. The finite group orders used here follow from the usual orthogonal formulas $|\mathrm O_2^\pm(Q)|=2(Q\mp1)$ and $|\mathrm O_4^+(p)|=2p^2(p^2-1)^2$; the four-dimensional identity form is split.

A rational coarse point requires and suffices that some signed permutation $W$ satisfy
$$
                            WJ=-JW .                              \tag{2}
$$
For any one $W$ this is a proper closed restriction on the four-dimensional variety. Otherwise $W$ would anticommute over the algebraic closure with every diagonal operator having two entries of each sign times $\sqrt c$. For each ordered pair of coordinates there is such an operator with equal signs there. The corresponding entry of $W$ would vanish, impossible. Thus all such classes number $O(p^3)$.

For a matching lower bound take $R$ equal to simultaneous quarter turns on the two coordinate pairs. Write $\mathbf F_p^4=S^2$ with $S=\mathbf F_p[i]$ in the sense $\mathbf F_p[T]/(T^2+1)$, possibly split, and with conjugation $i\mapsto-i$. The standard dot product is the real part of the standard hermitian form and $R$ acts by $i$. Take $z\in S^\times$ of norm $c$ and put
$$
                            J_0(v)=z\bar v .
$$
This is symmetric for the dot product, has square $cI$, and anticommutes with $R$. Conjugate it by the unitary group of the hermitian form. This group has order $\asymp p^4$: in the split case it is $\mathrm{GL}_2(\mathbf F_p)$, in the field case its order is $p(p+1)(p^2-1)$ by counting orthonormal bases. The stabilizer consists of matrices equal to their conjugates, i.e. the binary orthogonal group over $\mathbf F_p$, of order $\le2(p+1)$. Thus $\gg p^3$ solutions have (2) with the same $R$.

## 3. Real models and geometric decompositions

A real descent isomorphism lifts to a signed permutation $W$ as above. The source elliptic curve is defined over $\mathbf R$, so the conjugate matrix is the same integral matrix. The descent identity forces $W^2=I$. Conversely this gives descent. The two eigenspaces of $W$ modulo $p$ have dimension two each, since $J$ interchanges them by (2). They are perpendicular and nondegenerate. Relative to them a symmetric $J$ has only off-diagonal blocks $L,L^\dagger$ satisfying $L^\dagger L=cI$. The solutions, when nonempty, form a torsor for a binary orthogonal group and number at most $2(p+1)$. Summing over $W$ proves the claimed real upper bound. The rational principal polarizations of the cited theorem give the linear lower bound with geometric indecomposability.

Any geometric factor projection is an integral symmetric idempotent, thus a diagonal zero-one matrix. It must preserve both eigenspaces of $J$, or equivalently commute with it. A proper coordinate block preserved by $J$ must have even dimension since $c$ is nonsquare, hence there are only three unordered cuts into two pairs. Each symmetric two-dimensional block with square $cI$ has the form $\left(\begin{smallmatrix}a&b\\b&-a\end{smallmatrix}\right)$ with $a^2+b^2=c$. This gives at most $3(p+1)^2$ decomposable matrices in the full list, negligible in both larger families.

## 4. Excluding smooth Jacobians in the cubic family

For a matrix from the orbit of $J_0$ the signed permutation $R$ gives an isomorphism of the polarized complex conjugate to the original whose composition with its conjugate is $-1$. For a nonhyperelliptic Jacobian this is impossible by strong Torelli: up to sign the isomorphism is induced by an isomorphism of curves, and its conjugate composite would induce $[-1]$, which no automorphism of a nonhyperelliptic curve induces. This is the same Torelli implication as in [the binary obstruction](R2119-the-exact-rational-principal-spectrum-on-a-fourfold-with-no-geometric-jacobians.md).

Even for the full set (1), a hyperelliptic Jacobian is impossible. The polarized quotient over $K$ would descend the hyperelliptic curve to $K$ by strong Torelli and effective descent, since the polarized automorphisms are exactly the curve automorphisms in this case. Equivalently the Galois action on the ten branch points is intrinsic. By the odd-degree graph quotient its binary module over $K$ is $E[2]^4$. The action of $G_K$ on $E[2]$ contains a three-cycle since the rational binary image is transitive (a rational two-isogeny is excluded as in the cited construction), and restriction to a quadratic field cannot remove a subgroup of order three. Such an element has order three on the full binary module and no nonzero fixed vector. But the action of permutations of the ten branch points on even subsets modulo complement is faithful, as can be checked on two-element subsets. An order-three permutation of ten letters has at least one fixed letter and at least four orbits. Its invariant even subsets modulo complement have dimension at least two, by imposing the parity equation on unions of orbits and factoring out the full set. This contradicts the binary action. Removing the decomposable and real-model classes from the cubic family proves the last assertion.
