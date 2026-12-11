# R2132 — A single fixed-ramification tower in every nilpotence class forced by excess usual Selmer rank

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-single-fixed-ramification-tower-in-every-nilpotence-class-forced-by-excess-usual-selmer-rank.md)。以下保留全部证明正文。

# A single fixed-ramification tower in every nilpotence class forced by excess usual Selmer rank

Let $K=\mathbf Q(\sqrt{-3})$, $E:y^2=x^3+225$ and $p$ be a sufficiently large good prime, in either splitting type. Let $F$ be $\mathbf Q_p$ in a split CM orientation and $K_p$ in the inert orientation. Write $V=F(\psi)$ for the chosen CM character of $E$ over $K$, with $\epsilon=\psi\bar\psi$ the cyclotomic character. Let $S$ contain the places over $p$, the original bad places of $E$ and the archimedean places. It can be kept equal to this set throughout. Use Galois cohomology continuous over $F$. Write
$$
 D=\ker\!\left(H^1(G_{K,S},V)\longrightarrow\bigoplus_{v\in S_f}H^1(K_v,V)\right),\qquad d=\dim_F D.
$$
The original strict dimension calculation gives $d=1+r_p$, where $r_p$ is the $\mathbf Z_p$-corank of the usual $\Sha(E/\mathbf Q)[p^\infty]$. It is even. Away from $p$ the finite rational local condition for $V$ is zero: a Frobenius on inertia invariants after potential good reduction has weight one and has no fixed vector.

**Theorem.** There is a positively graded Lie algebra $\mathfrak g$ over $F$ with $d$ free generators of degree one and at most one defining homogeneous relation in each degree $j\ge2$. It comes with compatible continuous Galois representations
$$
  G_{K,S}\longrightarrow \exp(\mathfrak g_{\le n})\rtimes\psi(G_K)
                  \qquad(n\ge1).
$$
Here $\mathfrak g_{\le n}$ means the quotient by degrees greater than $n$. The torus character acts on degree $j$ by $\psi^j$. Degree one gives all the original strict coordinates in any fixed basis. At every place in $S_f$ these representations are conjugate to the diagonal character, with compatible conjugators in all truncations. The image over $K(\psi)=\overline K^{\ker\psi}$, and even the image over $K^{\rm ab}$, is Zariski dense in every $\exp(\mathfrak g_{\le n})$. The tower over $K(\psi)$ splits locally at every finite place. At each nilpotence class the groups are compact $p$-adic groups over $K(\psi)$, so these are genuine compatible extensions of fields.

If $r_p>0$, then $d\ge3$ and
$$
        \sum_{j\ge1}2^{-j}\dim_F\mathfrak g_j=\infty,\qquad
        \limsup_{j\to\infty}(\dim_F\mathfrak g_j)^{1/j}\ge2.
$$
In particular a strict upper exponential rate less than two for these marked, everywhere locally split towers at infinitely many study primes would prove finiteness of the corresponding usual primaries. No such upper bound follows from the construction.

## One obstruction coordinate at every weight

For $j\ge2$ put $M_j=F(\epsilon\psi^{-j})$, the Tate dual of $F(\psi^j)$. We first prove
$$
     H_f^1(K,M_j)=0,\qquad
     \dim_F H^1(G_{K,S},M_j)=
     \dim_F H^2_c(G_{K,S},F(\psi^j))=1.                         \tag{1}
$$
Use the classical CM theta newform $f_j$ obtained by inducing the $j$th power of the algebraic Hecke character of $E$. It has weight $j+1$ and is cuspidal because the character and its conjugate have different infinity types. With Kato's cohomological convention, the representation $V(f_j)$ restricted to $K$ has characters $\psi^{-j},\bar\psi^{-j}$ after a coefficient extension. This follows also by comparing its Frobenius polynomial at the unramified primes with that of the contragredient of the two-dimensional CM induction. Thus $M_j$ is a summand of $V(f_j)(1)$ over $K$. Kato's Theorem 14.2(1) gives a finite torsion Bloch–Kato Selmer group for this twist over the **finite abelian** field $K/\mathbf Q$, at every prime of the coefficient field: $1\le1\le j$ and $1\ne(j+1)/2$. Consequently the rational Bloch–Kato group is zero. This remains true for direct summands and descends from finite scalar extension. In degree two there is also the direct anticyclotomic-character vanishing theorem of Newton–Thorne, Theorem 5.7.

At $v\nmid p$ the singular part of $H^1(K_v,M_j)$ is zero. After an extension giving good reduction, an inertia class would yield a Frobenius invariant in $M_j(-1)=F(\psi^{-j})$, impossible by its nonzero weight. Restriction to that finite extension is injective rationally; the same inertia calculation gives the unramified condition before extension. At the places above $p$, neither $M_j$ nor its Tate dual has invariants. For $M_j$ its two labeled Hodge–Tate weights, with cyclotomic weight $-1$, are $j-1,-1$. For $\psi^j$ the weight-zero ordinary local slot, when present, is unramified with a Weil Frobenius eigenvalue of nonzero weight; all other cases follow from the nonzero Hodge–Tate weight. The local Euler formula and the crystalline Bloch–Kato dimension formula therefore give
$$
       \sum_{v\mid p}\dim_F H^1(K_v,M_j)=2,\qquad
       \sum_{v\mid p}\dim_F H_f^1(K_v,M_j)=1.
$$
This counts the two labeled embeddings also when the completion is inert. The zero global finite group now bounds the relaxed global dimension by one. The global Euler characteristic for one character over an imaginary quadratic field gives $h^1-h^2=1$ since $h^0=0$. Compact-support Poitou–Tate duality identifies the last two spaces of (1) as duals. This proves (1) for every $j$ at the same $p$.

## Simultaneous lifting with fixed local conjugators

Choose a basis $x_1,\ldots,x_d$ of $D$ and cocycles with these classes. The tuple defines the degree-one semidirect representation. At each $v\in S_f$ it has a conjugator to the diagonal since each restriction is a coboundary. Fix those conjugators. Use the truncations of the free graded Lie algebra on $d$ generators over $F$. In characteristic zero its finite nilpotent quotients give unipotent groups by the Baker–Campbell–Hausdorff formula.

Suppose that the representation and conjugators have been obtained through degree $j-1$. Retain all homogeneous relations imposed in smaller degrees and take their Lie ideal in the free algebra truncated at $j$. This gives a candidate extension of the previous unipotent group by a central vector space $W_j$, its remaining degree-$j$ piece. In the semidirect group the resulting Galois action on this kernel is scalar $\psi^j$.

Here are details of the obstruction with the local data. A linear splitting of the projection of the Lie algebras, followed by the exponential, gives a continuous section of the group projection. Lift the previous representation as a continuous map by this section. Its multiplication defect is a degree-two cocycle in $C^2(G_{K,S},W_j\otimes_F F(\psi^j))$. Locally lift each previous conjugator arbitrarily, and conjugate the diagonal representation by that lift. The difference from the chosen global map on the local group is a degree-one cochain with differential the restricted multiplication defect, using consistent signs. This pair defines a class in
$$
            W_j\otimes_F H^2_c(G_{K,S},F(\psi^j)).
$$
Changing the global continuous section changes this pair by a compact-support coboundary. Changing a local conjugator lift introduces a local kernel coboundary. Conversely, if the class is zero, a global degree-one cochain corrects the multiplication defect and local degree-zero cochains correct the lifted conjugators, giving a homomorphic lift with the required local conjugacy. This is the degree-two mapping-cone definition of compactly supported cohomology. Archimedean terms do not change it here with the usual Tate modification.

By (1) the obstruction is one vector of $W_j$ up to rescaling, including the possibility that it is zero. Add the homogeneous relation spanned by this vector if it is nonzero. Its projection as a compact obstruction is now zero, giving the required lift and lifted local conjugators. Adding the relation in the top central degree does not alter the already constructed lower representation. Proceed inductively. This produces one graded quotient of the free Lie algebra, one compatible sequence of representations and one fixed ramification set. In degree two this says explicitly that the whole center is a quotient of $\bigwedge^2 F^d$ by at most one line. In the inert case R1541 previously obtained a marked class-two layer paired against the fixed strict Mordell–Weil direction.

## Images and growth

On $G_{K^{\rm ab}}$ the abelian degree-one image spans $F^d$. Otherwise a nonzero $F$-linear combination of the $x_i$ would restrict to zero and come from $H^1(\operatorname{Gal}(K^{\rm ab}/K),V)$. That group is zero because it is the cohomology of an abelian group with a central element acting by a scalar different from one. In characteristic zero the Zariski closure of an additive subgroup is its linear span. The Lie algebra of the Zariski closure in each unipotent truncation thus surjects onto degree one. It equals the whole nilpotent Lie algebra: brackets of lifts of these generators span every successive graded term. This proves the density assertion.

The image of the compact Galois group is compact in each truncation. A compact subgroup of a unipotent group over a $p$-adic field is pro-$p$, by a faithful unipotent matrix representation, a stable bounded lattice, and the resulting unipotent reduction and congruence filtration. At $v\in S_f$ the restriction to $K(\psi)$ is trivial by the prescribed conjugators. At $v\notin S$ everything is unramified. In the local unramified group $\widehat{\mathbf Z}$ the map of its $\mathbf Z_p$ factor to $\psi(G_K)$ is injective: the Weil number $\psi(\operatorname{Fr}_v)$ is not a root of unity and its image in the principal local units generates an infinite procyclic pro-$p$ group. Thus the kernel of the character in the local unramified group is pro-prime-to-$p$. Its image in the unipotent group is trivial. This proves complete local splitting already over the single CM character field.

Write $e_j=\dim_F\mathfrak g_j$. Its graded enveloping algebra is the free associative algebra on $d$ generators modulo the images of the chosen homogeneous Lie relations, at most one per degree $j\ge2$. If its Hilbert series $H(t)$ converged at $t=1/2$, the Golod–Shafarevich inequality would imply
$$
  1\ \le\ H(1/2)\left(1-d/2+\sum_{j\ge2}r_j2^{-j}\right)
       \ \le\ H(1/2)(3/2-d/2),
$$
where $r_j\le1$ is the number of chosen relations. The right side is nonpositive for $d\ge3$. By the Poincaré–Birkhoff–Witt formula $H(t)=\prod_{j\ge1}(1-t^j)^{-e_j}$, convergence at $1/2$ is equivalent to convergence of $\sum_j e_j2^{-j}$. This proves the claimed growth, including the boundary case $d=3$. In degree one alone, $d=1$ gives the abelian one-generator Lie algebra. The remaining arithmetic question is to control towers carrying the actual Galois descent character $\psi$ and all the local splittings above.

## The usual class towers of finite division layers

Put $F_m=K(\psi\bmod p^m)$. If $r_p>0$, then for every positive integer $h$ and every sufficiently large $m$ the maximal everywhere unramified pro-$p$ group over $F_m$ has a finite quotient of derived length greater than $h$. The same holds over the full bare division fields $K(E[p^m])$. Thus a bound for the derived lengths of the Hilbert $p$-class towers along the original layers, even depending on $p$, suffices to exclude positive $r_p$.

First, a positively graded finitely generated solvable Lie algebra has dimension series finite at every real $0<t<1$. More generally start with a graded generating set whose series $X(t)$ is finite at all such $t$. Its derived ideal $I$ has abelianization generated as a module over the symmetric algebra of the original abelianization by the pairs of brackets of the generators: these brackets generate $I$ as an ideal, and the adjoint actions commute on $I/[I,I]$. Thus the series for $I/[I,I]$ is bounded at $t$ by $X(t)^2\prod_x(1-t^{\deg x})^{-1}<\infty$. Lift a homogeneous basis of $I/[I,I]$ to generators of $I$, which generate by induction on degree. Iterating over a finite derived series bounds the whole dimension series by the sum of finitely many convergent series. This contradicts the divergence at $1/2$ above. Thus for each $h$ some finite truncation has nonzero $h$th derived ideal.

The corresponding unipotent algebraic group has nontrivial $h$th derived subgroup by the characteristic-zero equivalence for nilpotent Lie algebras. Some iterated derived commutator word of depth $h$ has nonidentity value $w$ on the actual compact image of $G_{K^{\rm ab}}$: word evaluation is a morphism and the image is Zariski dense. Take a finite continuous quotient of the compact image of the whole semidirect representation retaining $w$. Such quotients separate elements since the image is compact linear over a local field. Denote its finite Galois extension by $M/K$. The groups $\operatorname{Gal}(MF_m/F_m)\subset\operatorname{Gal}(M/K)$ decrease and eventually stabilize to the image of $G_{K(\psi)}$, a $p$-group by unipotence and compactness. They retain $w$ as a derived word from $G_{K^{\rm ab}}$. Outside $S$ the finite extension is already unramified. At every $v\in S_f$ its local representation factors through $\psi|_{G_{K_v}}$, and a continuous map from this compact character image to a finite group factors through its reduction modulo a sufficiently large $p^m$. Thus these places split completely over $F_m$ for all sufficiently large $m$. This gives the desired finite quotient of the usual unramified group. With $K(E[p^m])$ the stabilized group remains a $p$-group and the same word survives, since all these fields lie in $K^{\rm ab}$.

K. Kato, *p-adic Hodge theory and values of zeta functions of modular forms*, Astérisque 295 (2004), Theorem 14.2(1), p. 235 [published text](https://www.numdam.org/article/AST_2004__295__117_0.pdf). J. Newton and J. A. Thorne, *Adjoint Selmer groups of automorphic Galois representations of unitary type*, J. Eur. Math. Soc. 25 (2023), 1919–1967, Theorem 5.7 [author manuscript](https://api.repository.cam.ac.uk/server/api/core/bitstreams/4e6ce1c0-5d19-4a4a-a6c8-77d9654029ab/content). The original marked class-two result is [R1541's source](../notes/2026-12-09-a-marked-heisenberg-quotient-of-the-unramified-tower-and-the-square-of-the-original-cm-character.md).
