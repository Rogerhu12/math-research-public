# The four-torsion sign for both sources of the adjacent trace

**Proved.** Let $\alpha$ be a marked slope and $\beta=(\alpha-1)/(\alpha+1)$. Use the [rational trace](R2119-a-common-quadratic-torus-for-the-unsquared-oriented-theta-quotients.md) $w_\alpha$. At an integral prime $q\ne p$ outside a fixed finite set, take the special-fibre projector with lower entry $F$ for **either** of these events after good reduction.

* The graph $B_\alpha$ splits with $F|_{E[2]}=0$.
* The graph $B_\beta$ splits with even $\operatorname{Tr} F$.

In both cases
$$
                    w_\alpha\equiv (-1)^{\operatorname{Tr} F/2}
                                                          \pmod q.       \tag{1}
$$
The sign is independent of the chosen complementary factor. In particular, for each $i=0,2$, the depth of even splittings with $\operatorname{Tr} F\equiv i\bmod4$ on a typical graph, weighted by $\log q$, is at least $(1/12-o(1))H$, $H=h(J)$. This holds with the deletions and the two disjoint nearly linear matchings of [the two-sign theorem](R2119-both-signs-of-the-rational-trace-force-large-adjacent-even-contact-supports.md), now specified by the two congruences.

## 1. The multiplier of a change trivial modulo two

Work on a symplectically marked complex surface with ordered symplectic planes $V_1,V_2$. Write a symplectic matrix $h\equiv I\bmod2$ in **plane** blocks as $I+2R\bmod4$. For the cyclic quotient $s$ of the cited rational trace proof, the change of marking gives
$$
                         s\longmapsto (-1)^{\operatorname{tr}R_{21}}s.
                                                                         \tag{2}
$$
The trace uses the fixed identification of the two planes. Indeed on the level-two kernel the multiplier factors modulo four by the level-four invariance proved there. Modulo four multiplication adds the $R$'s. In the ordering by real and imaginary generators the general infinitesimal symplectic matrix has blocks $U,V,W,-U^t$ with $V,W$ symmetric. These can be checked separately. Translation of the period matrix by $2V$ contributes the phase $i^{e^t V e}$ to the characteristic $[e;f]$, cancelling by the two identical lists of $e$'s. Inversion reduces the lower translation to this check, interchanging the lists or the axes of the characteristics, without a residual multiplier. Both of these infinitesimal matrices have trace-zero cross-plane block.

For the diagonal blocks use the change $\Omega\mapsto A\Omega A^t$ with $A\equiv I+2U\bmod4$. Such a unimodular integral lift exists by elementary off-diagonal shears and diagonal sign changes. The characteristic becomes $[A^t e; A^{-1} f]$. Reduction to the binary representatives contributes $(-1)^{e^t U f}$. In the two cyclic products together the only nonzero contributions are $U_{12}$ and $U_{21}$, exactly the trace of the cross-plane block in the other ordering. This proves (2). It makes no difference whether the change or its inverse is used, or whether one uses the dual symplectic basis via the common elliptic pairing.

## 2. A product and a swap

In a product whose binary planes are the original ones, order the factors to match the planes. A symplectic basis adapted to the product can be taken congruent to the given one modulo two by independent basis changes of the factors. In the adapted basis $s=1$ by factorization. If $h=I+2R\bmod4$ carries the adapted coordinates into the given ones, the projection is $e=h\operatorname{diag}(I,0)h^{-1}$, so $e_{21}=2R_{21}\bmod4$. Consequently the sign of $s$ in the given basis is $(-1)^{\operatorname{tr}(e_{21})/2}$.

There is an analogous assertion for a polarized involution $v$ integrally symplectically conjugate to the plane swap $S$, reducing to $S$ modulo two. We claim that the conjugator can be chosen trivial modulo two. Indeed the reduction of any conjugator centralizes $S$. Its plane blocks are $A,B;B,A$, and $A+B$ is symplectic by restriction to the diagonal and the symplectic equations $A^t J_2 A+B^t J_2 B=J_2$, $A^t J_2 B+B^t J_2 A=0$, where $J_2$ is the alternating plane matrix. By a simultaneous elliptic lift normalize $A+B=I$. Then $B$ has trace zero by the second equation. These normalized centralizers multiply by adding $B$. They all lift to integral symplectic matrices commuting with $S$: $B=I$ comes from $S$, the upper elementary off-diagonal matrix comes from translation by the symmetric two-by-two all-ones matrix, and the lower one from conjugating it by simultaneous inversion. These span the trace-zero space. This proves the claim by right multiplication by a lift of the inverse.

Write $v=hSh^{-1}$ with this choice of $h$. In the adapted basis the period matrix is fixed by swapping coordinates and hence $s=1$ whenever the six constants are nonzero. Now $v_{11}=2(R_{12}-R_{21})\bmod4$ in plane blocks. The infinitesimal symplectic equation gives $R_{12}=-R_{21}^\dagger$ over the binary field, where the adjoint is the two-by-two adjugate. Thus $v_{11}=2(\operatorname{tr}R_{21})I\bmod4$. If $v_{11}=aI\bmod4$, the sign is $(-1)^{a/2}$.

## 3. Transport between the two graphs

In either event lift the elliptic reduction with $F$ to characteristic zero by Deuring lifting of a generator of the optimal order on its quadratic line, as in [the matching proof, §3](R2119-two-disjoint-nearly-square-root-matchings-for-every-original-exceptional-point.md). Transport the torsion markings at $4p$ and the two graph constructions. The degree and torsion identities retain the specified splitting on the lift. In the period markings the original planes at four are adjusted by the same elliptic matrix on both axes, as explained in the rational trace proof. Thus ordinary traces of the plane blocks below are unchanged. For the first event $e_{21}=F/p$ in the original coordinates, and its trace modulo four is $\operatorname{Tr}F/p$. This gives (1) by §2 since $p$ is odd.

For the second event set $M=\left(\begin{smallmatrix}1&1\\-1&1\end{smallmatrix}\right)$ and let $e$ be the factor projection on $B_\beta$. Transfer $2e-1$ to $B_\alpha$ via the degree-four isogeny induced by $M$. This is an integral polarized involution $v$, conjugate over the integral symplectic lattice to the plane swap. In fact $B_\alpha$ is obtained from the product $C_1\times C_2=B_\beta$ by quotienting by a graph of an isomorphism of binary planes, by the [even-trace criterion](R2119-the-even-trace-test-on-two-adjacent-graphs-for-every-fourfold-decomposition.md). Identify their symplectic lattices with the same plane lattice $\Lambda$ so that the binary isomorphism becomes the identity. The quotient lattice consists of $(x,y)\in(\frac12\Lambda)^2$ with $x-y\in\Lambda$, with doubled product pairing. The map $(x,y)\mapsto(x+y,x-y)$ identifies it symplectically with $\Lambda^2$, taking the sign change on the second factor to the swap.

In the original coordinates put $X=2k-p$. Direct transport gives
$$
  v=\frac1{2p}M^t
      \begin{pmatrix}X&2F^\dagger\\2F&-X\end{pmatrix}M
    =\frac1p\begin{pmatrix}
         -\operatorname{Tr}F&X+F^\dagger-F\\
         X+F-F^\dagger&\operatorname{Tr}F
                  \end{pmatrix}.
$$
This is $S$ modulo two, with first diagonal scalar $-\operatorname{Tr}F/p$. The swap calculation proves the claimed sign on the lift. In both cases the six constants are nonzero by the binary product types and $T_\alpha=T_\beta$.

Finally the value on the lift specializes to that of the original good model. Indeed $s^8$ is a ratio of theta eighth powers, all units in a good frame at these marked special points outside the fixed vertical primes, by [the height proof](R2119-the-two-separate-arithmetic-height-identities-on-the-original-graph-surfaces.md). On a smooth level-four chart away from two (with the chosen component), $s$ is therefore a regular unit there by normality, since it is a modular function on that chart. This also applies to its inverse. The two lifts have identical marked reduction. Hence (1) follows, and the stated height and matching assertions follow by applying the two-sign theorem to the inverse adjacency.
