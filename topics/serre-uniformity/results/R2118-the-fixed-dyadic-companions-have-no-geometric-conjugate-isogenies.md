# R2118: the fixed dyadic companions are geometrically distinct from all their conjugates

Every companion in this theorem is an actual fixed non-CM curve surviving [the exact level and ordered two-division field test](R2118-the-exact-dyadic-level-and-the-ordered-two-division-fields.md). The result is uniform over that finite list and over the original marked indices and pole supports. It excludes the base-change obstruction to the large tensor-image hypothesis of Hilbert modular deformation theory.

The full source was read at immutable commit 45d331115734495813d9becaf95ffc75c24739cf, blob a9d9926ef7392a9144df288ea8073841c09e1e48: [source note](../notes/2026-12-08-the-dyadic-companions-have-no-geometric-isogeny-to-a-distinct-galois-conjugate.md).


Let \(K=\mathbf Q(\sqrt2,\sqrt3)\) and \(B/K\) be one of the fixed non-CM elliptic curves that survives the [ordered two-division field test](../notes/2026-12-08-the-exact-dyadic-level-and-both-quadratic-division-fields-of-the-second-frey-curve.md). Write \(B^*\) for its quotient by its unique nonzero rational point of order two. The two fields, in this orientation, are
\[
 K(B[2])=K(\sqrt\eta),\quad K(B^*[2])=K(\sqrt\alpha),\qquad
       \eta=2-\sqrt2+\sqrt6,\quad \alpha=1-\sqrt2-\sqrt6 .
\]
They are quadratic and independent. For every nontrivial \(\sigma\in\operatorname{Gal}(K/\mathbf Q)\), the curves \(B^\sigma\) and \(B\) are **not isogenous even over \(\overline{\mathbf Q}\)**. This applies uniformly to the fixed companions at large original primes of a genuinely marked eighth-level point, regardless of the index and positive-contact support.

Suppose two non-CM curves \(B_1,B_2\) over \(K\) are geometrically isogenous. Their geometric homomorphism group is a free group of rank one, so Galois acts on a primitive generator by a sign. After a quadratic twist of \(B_2\) this generator gives a \(K\)-isogeny \(\phi\). Such a twist does not change either of the two mod-two fields: \([-1]\) acts trivially on two-torsion and the chosen two-isogeny quotient commutes with twisting. The kernel of a primitive characteristic-zero isogeny is cyclic, since a noncyclic finite subgroup of an elliptic curve contains \(B_1[\ell]\) for some prime \(\ell\), in which case the morphism factors through \([\ell]\) and was not primitive.

Assume \(B_1\) and its rational two-isogeny quotient both have exactly one nonidentity \(K\)-rational two-torsion point. It then has no \(K\)-stable cyclic four-isogeny. Indeed the unique order-two subgroup of such a kernel must be the unique rational one. Its image on the quotient must be a rational subgroup of order two distinct from the kernel of the dual: the inverse image of the dual kernel is the noncyclic \(B_1[2]\). The quotient has no such second subgroup. Thus the two-part of the degree of \(\phi\) is either one or two. A \(K\)-isogeny of odd degree identifies the two-torsion representations and preserves the corresponding two-isogenous pair, by functoriality of the quotient by its rational two-torsion. A factor of degree two interchanges that pair. Therefore geometric isogeny forces preservation of the *unordered* pair of fields.

It remains to check their stabilizer over \(\mathbf Q\). The unique dyadic valuation \(v\) of \(K\) has \(v(\eta)=5\) and \(v(\alpha)=0\). It is invariant under the Galois group. No Galois conjugation can exchange their two squareclasses. Changing the sign of \(\sqrt3\) alone gives
\[
                 \alpha\,\sigma(\alpha)=-(1+\sqrt2)^2.
\]
Changing the sign of \(\sqrt2\) alone gives
\[
                 \alpha\,\sigma(\alpha)=-(2+\sqrt3)^2 .
\]
Neither is a square in a totally real field. Finally, changing both signs fixes \(\sqrt6\) and gives
\[
                 \eta\,\sigma(\eta)=4(2+\sqrt6).
\]
This element is negative at the real embeddings where \(\sqrt6\) is negative. Thus every nonidentity conjugation changes at least one of the two fields, as required.

In particular the parallel-weight-two eigenform of \(B\) is not a twist of base change from any proper subfield of \(K\). For detail, each such subfield is fixed by some nonidentity \(\sigma\). Base change up to twist would make the characteristic-zero compatible representation of \(B^\sigma\) a twist of that of \(B\). The ratio character has square one since the two actual elliptic curves have equal cyclotomic determinant. (For a Hecke-character twist the same assertion follows from comparing their central characters.) After restriction to the resulting extension of degree at most two their rational Tate modules would be isomorphic. Faltings' isogeny theorem would then give precisely the geometric isogeny just excluded. No reduction of the whole original curve to a proper subfield or conditional modularity conjecture enters this criterion.


## The precise large-image consequence

Let \(f_B\) be the parallel-weight-two Hilbert eigenform attached to one of these fixed curves. Modularity was already established in [the auxiliary Frey theorem](R2118-an-auxiliary-frey-curve-with-binary-tetrahedral-dyadic-inertia.md). The curve is non-CM, so \(f_B\) is not a theta series. The theorem just proved excludes every twist of base change from a proper subfield of the Galois field \(K/\mathbf Q\). Consequently, Dimitrov, [*On Ihara's lemma for Hilbert modular varieties*, Remark 1.2](https://arxiv.org/abs/math/0503134), gives, for all but finitely many primes \(p\), the condition
\[
 (\mathrm{LI}_{\mathrm{Ind}}):
 \quad
 \left.\bigotimes_{\sigma\in\operatorname{Gal}(K/\mathbf Q)}
              \overline\rho_{B,p}^{\,\sigma}\right|_{G_K}
 \ \text{is irreducible and its image order is divisible by }p.
\]
There are finitely many \(B\), so one may choose a common absolute threshold for this conclusion. This is a statement about the fixed companion representations. It is not obtained by declaring the variable original curve to have a large image.

The relevant deformation theorem is Dimitrov's Theorem 6.6, with the deformation conditions of Definitions 4.2--4.5. The present result pays its large-image condition. Applying that theorem to the actual \(p^h\)-torsion additionally requires verifying its finite-coefficient crystalline condition, the prescribed determinant, minimal ramification at every other place, and the appropriate localized Hecke algebra. Those steps are separate from this geometric-isogeny lemma.

## Exact arithmetic audit

Write \(\sigma_2,\sigma_3\) for the sign changes of \(\sqrt2,\sqrt3\). Multiplication in the rational basis \(1,\sqrt2,\sqrt3,\sqrt6\) gives
\[
\begin{array}{c|cc}
 \sigma &\alpha\,\sigma(\alpha)&\eta\,\sigma(\eta)\\ \hline
 \sigma_2&-7-4\sqrt3&-4+4\sqrt3\\
 \sigma_3&-3-2\sqrt2&-4\sqrt2\\
 \sigma_2\sigma_3&5-2\sqrt6&8+4\sqrt6 .
\end{array}
\]
The three entries used in the proof are respectively the negative squares
\(-(2+\sqrt3)^2\), \(-(1+\sqrt2)^2\), and \(4(2+\sqrt6)\), which has a negative real conjugate. The root executed all six products with reduced rational coefficients and arbitrary precision integers. The dyadic parity distinguishing the two fields is invariant under all four automorphisms because the dyadic prime of \(K\) is unique.

The cyclic-kernel argument concerns a primitive generator of the geometric homomorphism group. It does not assert that an arbitrary isogeny is cyclic. Quadratic twisting to define that generator over \(K\) leaves both two-torsion fields unchanged. Odd-degree factors preserve their ordered pair, and the only possible even factor switches it. Thus the squareclass calculation tests a necessary condition for a genuine geometric isogeny, including those initially defined over a larger field.

This root audit and the primary large-image statement retain the finite exceptional primes and do not assert that all fixed dyadic companions have been eliminated. The remaining original quantifiers are in [open.md](../open.md).
