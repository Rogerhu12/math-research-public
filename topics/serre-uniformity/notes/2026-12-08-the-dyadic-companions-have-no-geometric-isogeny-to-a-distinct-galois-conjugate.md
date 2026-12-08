# The dyadic companions have no geometric isogeny to a distinct Galois conjugate

Let \(K=\mathbf Q(\sqrt2,\sqrt3)\) and \(B/K\) be one of the fixed non-CM elliptic curves that survives the [ordered two-division field test](./2026-12-08-the-exact-dyadic-level-and-both-quadratic-division-fields-of-the-second-frey-curve.md). Write \(B^*\) for its quotient by its unique nonzero rational point of order two. The two fields, in this orientation, are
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
