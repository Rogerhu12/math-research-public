# R2302 — Three integral strict marks force exponentially many central ideal classes in each small weight

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-three-integral-strict-marks-force-exponentially-many-central-ideal-classes-in-each-small-weight.md)。以下保留全部证明正文。

# Three integral strict marks force exponentially many central ideal classes in each small weight

The rational tower and its asymptotic growth were proved in [R2132](../results/R2132-a-single-fixed-ramification-tower-in-every-nilpotence-class-forced-by-excess-usual-selmer-rank.md). Here we require simultaneous integral realizations modulo every $p^m$ over the matching finite division field in a growing weight range. We also give an individual lower bound in each degree and the unit norm calculation on a cyclic field.

Use $K,E,\pi,\psi$ and the study primes of R2299. Write $F=K(E[\pi])$, $F[m]=K(E[\pi^m])$ for $m\ge1$, and $F_\infty=\bigcup_m F[m]$. Fix $a>1/2$. Take any prime in the relative-density-one set of [R2299](../notes/2026-12-12-a-growing-range-of-vanishing-ordinary-and-one-prime-class-groups-in-every-cm-division-layer.md), and set $b=\lfloor\sqrt p/(\log p)^a\rfloor$. Take $p$ sufficiently large that $2\le b<p-1$. All the assertions hold separately in either orientation. Let $\beta=\psi\bmod p$, $\Delta=\operatorname{Gal}(F/K)$, $k=\mathbf F_p$. Tame weights on groups use the action on the groups themselves.

Suppose there are three integral classes in $H^1(K,\mathbf Z_p(\psi))$ strict at the finite places over $2,3,5,p$ and unramified elsewhere, with independent reductions in $H^1(K,k(\beta))$. These are original marks, with no choice of auxiliary ramification. In particular one may take a primitive triple in the integral strict group when its rank is at least three. Reduction of this group into residual cohomology is injective modulo $p$ when the strict local conditions are saturated; alternatively the independent-reduction condition stated here suffices. For the study primes the global and specified local residual $H^0$ of the first slot vanish, giving this saturation from the multiplication-by-$p$ sequence. The fixed curve's integral strict rank is $1+r$ in the notation of R2152 and R2232, where $r$ is the divisible corank in the ordinary primary problem.

**Theorem.** For every $2\le c\le b$ and every $m\ge1$ there is an everywhere unramified finite Galois extension over $F[m]$, completely split above the connected place $\mathfrak p$, whose Galois group is the reduction modulo $p^m$ of a single integral nilpotent Lie lattice with the Baker–Campbell–Hausdorff group law. The scalar action in degree $j$ is $\psi^j$, the degree-one quotient is given by the specified triple, and the free $\mathbf Z_p$-ranks $l_j$ of the central filtration satisfy
$$
      l_1=3,\qquad l_j\ \ge\ 2w_j(2)
       =\frac{2}{j}\sum_{d\mid j}\mu(d)2^{j/d}
        \quad(2\le j\le c).                                      \tag{1}
$$
The extensions may be chosen compatibly in $c,m$. In particular, in the field through degree $j-1$ at level $m$, the complete ordinary $p$-class group has a tame $\beta^j$ quotient isomorphic to $(\mathbf Z/p^m)^{l_j}$. This holds in each indicated degree at the same prime, while the $\beta^j$ component of the class group of $F[m]$ itself is zero. Over $F_\infty$ the corresponding nilpotent Galois group is the full integral group. The conclusion involves finite unramified extensions at every finite level.

## Cohomology with one allowed place

Write $G$ for the maximal pro-$p$ Galois group over $F$ unramified outside its single prime $v\mid\mathfrak p$. The extension is stable over $K$; write $\mathcal G$ for its Galois group over $K$, and choose a complement for $\Delta$. The maximal extension defining $G$ contains $F_\infty$, so the full character $\psi$ factors through $\mathcal G$. The given integral cocycles also factor through this quotient after adjoining the character: on $G_F$ their combined representation has pro-$p$ image, and relative inertia away from $v$ acts trivially. At the exceptional old places use strictness together with the fact that the character's relative wild tower is unramified there. The same applies at the opposite $p$-place.

For $2\le j\le b$ we have
$$
 H^i(\mathcal G,k(\beta^j))=0\qquad(i=0,1,2).                    \tag{2}
$$
For $i=0$ use the tame scalar. For $i=1$ use R2299, which gives zero for the entire $e_j$ component of $G^{\rm ab}$. For $i=2$ recall the Shafarevich–Koch injection from the kernel of localization of $H^2(G,k)$ into the dual of
$$
 \{z\in F^\times:\operatorname{ord}_w(z)\equiv0\bmod p
            \text{ for all finite }w,\ z\in F_v^{\times p}\}/F^{\times p}.
$$
This natural injection is equivariant under automorphisms preserving $v$ and also applies to the maximal pro-$p$ quotient. The local $H^2(F_v,k)$ vanishes because $F_v$ has no $\mu_p$. The $e_j$ part of the displayed Kummer group is zero: the map given by the fractional ideal whose $p$-th power is $(z)$ has target $\mathrm{Cl}(F)[p]$, and its kernel consists of global units modulo powers. R2299 gives zero for that class component and an isomorphism on the $e_j$ global and local unit lattices, hence injectivity also modulo $p$. The $e_{-j}$ component of $H^2(G,k)$ vanishes by duality. Taking $\Delta$-invariants after twisting gives (2), since its order is prime to $p$. See [Hajir–Maire–Ramakrishna, *On the Shafarevich group of restricted ramification extensions of number fields in the tame case*, introduction, injection (1) and its pro-$p$ variant](https://arxiv.org/abs/1909.03689).

Successive coefficient sequences give the same vanishing for $\mathbf Z/p^t(\psi^j)$ for all $t$. In particular a central lifting problem with a finite free lattice of scalar degree $j$ has a solution at every precision, compatible in precision, and no $H^1$ ambiguity after normalizing the lift to have the standard scalar restriction on the chosen tame complement. Indeed two lifts over a fixed lower one differ by a 1-cocycle. A coboundary preserving that restriction must come from an element fixed by $\Delta$, hence vanishes. Finite-precision solutions are normalized by central conjugation using $H^1(\Delta,-)=0$, and their uniqueness makes their reductions compatible.

## The unrestricted lift and its local restriction

Let $\mathfrak f_{\le b}$ be the free graded Lie algebra on the three marked basis vectors over $\mathbf Z_p$, truncated after degree $b$. Each degree is free. For any quotient by a saturated graded Lie ideal, write $\exp(\mathfrak l)$ for its BCH group. All denominators in the truncated group law are units since $b<p$. The group $\mathbf Z_p^\times$ acts by the $j$-th power of its scalar in degree $j$. Normalize the degree-one cocycle on the tame complement and lift degree by degree using (2). Explicitly pull back the extension from degree $j-1$ to degree $j$ along the already constructed cocycle with scalar part $\psi$. Its obstruction has coefficients in $\mathfrak f_j\otimes\mathbf Z/p^t(\psi^j)$. The full finite-precision vanishing and normalized uniqueness above, followed by the inverse limit in $t$, give a homomorphism
$$
        \mathcal G\longrightarrow
           \exp(\mathfrak f_{\le b})\rtimes\mathbf Z_p^\times
$$
with scalar part $\psi$. In particular this first lift allows ramification at just $v$ over $F$.

Over $F_\infty$ the image fills the unipotent factor. The given first reduction is surjective onto $k^3$ on $G_F$ by the prime-to-$p$ descent and independence hypothesis. It is still surjective on $G_{F_\infty}$: any loss would give a common nonzero tame quotient of $k^3$ of weight one and of the procyclic group $\operatorname{Gal}(F_\infty/F)$ of weight zero. In this argument the absolute groups may be replaced by their images in $\mathcal G$. The Frattini quotient of $\exp(\mathfrak f_{\le b})$ is the degree-one space modulo $p$. Indeed commutators have the Lie bracket as leading term, so generate all degrees at least two successively, and $p$-th powers give $p$ times degree one. A closed subgroup surjecting on the Frattini quotient is the whole group. This proves the assertion, also after any Lie lattice quotient.

We now impose the actual local splitting condition. Work in increasing degrees, beginning with strictness at $K_{\mathfrak p}=\mathbf Q_p$ in degree one. Suppose the local representation is conjugate to its pure scalar part through degree $j-1$ after the previously chosen homogeneous relations. Lift such a local conjugator one degree further. Its residual unipotent cocycle is central, with class in
$$
            \mathfrak l_j\otimes
                       H^1(K_{\mathfrak p},\mathbf Z_p(\psi^j)).   \tag{3}
$$
Here $\mathfrak l_j$ is the free quotient lattice at that stage. The second factor in (3) is free of rank one. Indeed at the connected place $\beta$ restricts on inertia to the mod-$p$ cyclotomic character. Both $H^0(k(\beta^j))$ and the local dual invariant $H^0(k(1)\otimes k(\beta^{-j}))$ vanish when $2\le j\le b$. Local duality, the Euler characteristic formula over $\mathbf Q_p$, and the coefficient sequences give a one-dimensional residual $H^1$ and a free rank-one integral $H^1$. Thus the local class has a single vector coefficient. Lift this vector to a homogeneous rational Lie relation of degree $j$ in the original free Lie algebra, take the rational graded ideal generated jointly with the earlier relations, and intersect it with the original integral lattice in every degree. A zero vector adds no relation. This intersection is saturated and gives a quotient in which the local class (3) vanishes. Central conjugation there makes the local representation pure scalar through degree $j$. Nothing in the lower degrees changes. Induction constructs an integral quotient $\mathfrak l$ with the required local splitting, whose rational graded ideal has at most one homogeneous generator in each degree $2,\dots,b$.

For any $c\le b$, truncate this simultaneous quotient and reduce the representation modulo $p^m$. On $G_{F[m]}$ its scalar part is trivial. The image equals the whole reduced unipotent group since it already does so on $G_{F_\infty}$. The local representation at $\mathfrak p$ over $K$ is conjugate to its pure scalar part integrally, hence becomes trivial over the local completion of $F[m]$ after reduction. Away from $\mathfrak p$ the extension was already unramified over $F$. This proves the asserted everywhere unramified property at the finite level. The fixed fields obtained from degree and coefficient projections are compatible. The kernel of truncating from $j$ to $j-1$ is additive, central and free of rank $l_j$ over $\mathbf Z/p^m$. Class field theory gives the asserted quotient of the ordinary class group in the preceding field. A tame complement acts there in degree $j$ by the stated power.

## The dimension in every individual degree

We prove the following characteristic-zero statement for any fixed horizon $b$. For a free Lie algebra on three generators, quotient by at most one homogeneous relation in each degree $2,\ldots,b$. Its dimensions in individual degrees $j\le b$ are at least the numbers in (1).

Use the affine parameter space of all tuples of such relations in the homogeneous pieces of the free Lie algebra, allowing zero. In any fixed degree, the rank of the part of the generated Lie ideal is the rank of a matrix whose entries are polynomial in those parameters: use all iterated brackets with the three generators having that degree. Therefore the generic Lie quotient dimension is a lower bound at every specialization. We compute these generic dimensions using the enveloping algebra.

For any tuple, the associative Golod–Shafarevich Hilbert series inequality through degree $b$ gives
$$
        (1-3t+t^2+t^3+\cdots)H(t)\ \ge\ 1
                         \quad\text{coefficientwise through degree }b.
$$
One may count one relation even in degrees where the chosen relation is zero. This inequality also follows from the graded generator–relation sequence of the associative tensor algebra modulo the relations. The inverse of the multiplier has nonnegative coefficients:
$$
                   H_*(t)=\frac{1-t}{(1-2t)^2}.
$$
Multiplication by this inverse shows $H(t)\ge H_*(t)$ through degree $b$ for every specialization, including the generic tuple.

There is a tuple realizing equality. With degree-lex order $x>z>y$ choose the relation $[x,(\operatorname{ad}z)^{j-2}y]$ in each degree $2\le j\le b$. Its leading associative word is $xz^{j-2}y$. None of these words contains a different one and no nonempty proper suffix of one is a prefix of another. Consequently the rules replacing each leading word by its lower terms terminate and have no critical overlaps. The words avoiding the leading words give a basis. Their numbers $h_n$ obey $h_n=3h_{n-1}-\sum_{i=2}^n h_{n-i}$ through $n=b$. Indeed in an extension by one letter the disallowed suffix has unique length $i$, and each prior admissible prefix of length $n-i$ gives exactly one such word: any other new forbidden word would overlap the indicated suffix. Thus this specialization has series $H_*$ in the stated degrees. The generic enveloping dimensions are at most these specialized dimensions by the same polynomial-matrix argument for the associative ideal. Hence the generic series equals $H_*$ through $b$.

The Poincaré–Birkhoff–Witt product for the generic quotient now gives
$$
   \prod_{j\le b}(1-t^j)^{-l_j^{\rm gen}}
             \equiv (1-t)/(1-2t)^2 \pmod {t^{b+1}} .
$$
Taking the logarithmic derivative yields $\sum_{j\mid n}j\,l_j^{\rm gen}=2^{n+1}-1$ for $n\le b$. Inverting divisors gives $l_1^{\rm gen}=3$ and $l_n^{\rm gen}=2w_n(2)$ for $n\ge2$. The Lie upper-semicontinuity already proved gives (1) for the actual local relations. Saturation changes no rational dimension. This argument gives bounds in every degree without extracting a Lie bound directly from a coefficientwise inequality for its enveloping algebra.

## Reverse differences and genuine unit norms in a cyclic marked field

There is also a direct integral calculation on each original nonzero residual strict line $x$. Let $M_x/F$ be its unramified cyclic field of degree $p$, let $C=\langle\sigma\rangle$ be its group, $P=\mathrm{Cl}(M_x)[p^\infty]$, and $U_L=\mathcal O_L^\times$. In $\mathbf Z_p[C]$ take $t=e_1(\sigma-1)$ for the conjugation action of $\Delta$ on the group ring. Then $t$ is an exact tame eigenvector of weight one and generates the augmentation ideal. Indeed modulo $(\sigma-1)^2$ it equals $\sigma-1$ since $\delta\sigma\delta^{-1}=\sigma^{\beta(\delta)}$ and this quotient is killed by $p$. Writing $t=(\sigma-1)u$, one can choose $u\equiv1\bmod(\sigma-1)$, hence a unit in the local group ring. In particular its kernel on $P$ is $P^C$.

The norm identifies $P/tP$ with $\ker(\mathrm{Cl}(F)[p^\infty]\to C)$ as in R2256. Consequently for $2\le j\le b$
$$
                     e_jP=t e_{j-1}P=t^{\,j-1}e_1P.              \tag{4}
$$
For $3\le j\le b$ the exact length formula is
$$
  \ell_{\mathbf Z_p}(e_{j-1}P)-\ell_{\mathbf Z_p}(e_jP)
              =\dim_k e_j(U_F/N_{M_x/F}U_{M_x})\in\{0,1\}.       \tag{5}
$$
In fact (4) identifies the left side with the length of $e_{j-1}P^C$. Invariant ideals are extended since the extension is unramified. The ambiguous class sequence from principal and fractional ideals identifies $P^C$ modulo the extended base classes with the $p$-primary part of the kernel of $H^2(C,U_{M_x})\to H^2(C,M_x^\times)$. Every base unit is locally an element norm at all places and hence globally an element norm by the cyclic norm theorem. The kernel is therefore the unit norm quotient, with the $\beta^{-1}$ twist from evaluating the extension-class cocycle at the $p$-th power of a lift of $\sigma$. The extended base group has zero $e_{j-1}$ by R2299. This proves (5), since the $e_j$ unit lattice of $F$ has rank one and the unit norm quotient is killed by $p$. Its generator can be taken from a genuine Robert unit whose projected residue spans that unit component by R2299. For the ordinary-ideal construction of this comparison and the direction of the twist see [R2256](../notes/2026-12-12-a-forced-cubic-class-above-a-vanishing-cubic-block-and-its-single-elliptic-unit.md).

Thus the number of distinct weights $3\le j\le b$ for which that elliptic unit fails to be a true unit norm is exactly $\ell(e_2P)-\ell(e_bP)$. Equations (1) and (4) concern different fields: (1) forces new small-weight ideal classes when the preceding nilpotent stages are retained, while (4) transports all ordinary classes back to weight one on a single marked cyclic field. An upper bound in those preceding fields, or a bound for the weight-one source in (4) detecting the original strict rank, is still needed for the usual-primary finiteness assertion.
